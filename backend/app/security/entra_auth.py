from __future__ import annotations

from typing import Any

from fastapi import Header, HTTPException, Query, status

from app.config import Settings, get_settings
from app.security.rbac import ROLE_PERMISSIONS, require_permission

JWKS_URL_TEMPLATE = "https://login.microsoftonline.com/{tenant}/discovery/v2.0/keys"
ISSUER_TEMPLATE = "https://login.microsoftonline.com/{tenant}/v2.0"

# Maps Entra app-role values to the internal RBAC roles already used by the app.
# Configure matching app roles in the Entra app registration.
APP_ROLE_TO_INTERNAL = {
    "Sentinel.Admin": "Admin",
    "Sentinel.Manager": "Manager",
    "Sentinel.Operations": "OperationsUser",
    "Sentinel.Executive": "ExecutiveViewer",
    "Sentinel.Auditor": "Auditor",
}


class Principal:
    """Resolved caller identity. In mock mode this is built from the role query
    param (unchanged demo behavior). In live mode it is built from a validated
    Entra ID JWT."""

    def __init__(self, role: str, name: str, source: str, claims: dict[str, Any] | None = None) -> None:
        self.role = role
        self.name = name
        self.source = source  # "role-param" | "entra-jwt"
        self.claims = claims or {}

    def to_dict(self) -> dict[str, Any]:
        return {"role": self.role, "name": self.name, "authSource": self.source}


def _roles_from_claims(claims: dict[str, Any]) -> str:
    """Pick the highest-privilege internal role from token app roles."""
    token_roles = claims.get("roles", []) or []
    priority = ["Admin", "Manager", "OperationsUser", "ExecutiveViewer", "Auditor"]
    mapped = {APP_ROLE_TO_INTERNAL[r] for r in token_roles if r in APP_ROLE_TO_INTERNAL}
    for role in priority:
        if role in mapped:
            return role
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Token has no recognized Sentinel app role.",
    )


def _validate_entra_jwt(token: str, settings: Settings) -> dict[str, Any]:
    """Validate an Entra ID access token. Real signature + issuer + audience
    checks using the tenant JWKS. Imports are lazy so mock mode needs neither
    PyJWT nor network."""
    import jwt  # PyJWT, lazy
    from jwt import PyJWKClient  # lazy

    jwks_url = JWKS_URL_TEMPLATE.format(tenant=settings.tenant_id)
    issuer = ISSUER_TEMPLATE.format(tenant=settings.tenant_id)
    signing_key = PyJWKClient(jwks_url).get_signing_key_from_jwt(token)
    return jwt.decode(
        token,
        signing_key.key,
        algorithms=["RS256"],
        audience=settings.api_audience,
        issuer=issuer,
        options={"require": ["exp", "iss", "aud"]},
    )


def resolve_principal(
    role: str = Query(default="Manager"),
    authorization: str | None = Header(default=None),
    settings: Settings | None = None,
) -> Principal:
    """FastAPI dependency. Behavior depends on mode:

    - mock: trust the role query param (preserves the existing demo UX). Any
      value not in ROLE_PERMISSIONS is rejected.
    - live: require a Bearer token, validate it against Entra ID, and derive
      the role from app-role claims. The role query param is ignored.
    """
    settings = settings or get_settings()

    if settings.is_live:
        if not authorization or not authorization.lower().startswith("bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Live mode requires an Entra ID Bearer token.",
            )
        token = authorization.split(" ", 1)[1].strip()
        claims = _validate_entra_jwt(token, settings)
        internal_role = _roles_from_claims(claims)
        name = claims.get("preferred_username") or claims.get("name") or claims.get("oid", "entra-user")
        return Principal(role=internal_role, name=name, source="entra-jwt", claims=claims)

    # Mock mode: role-param demo behavior, but validate the role is known.
    if role not in ROLE_PERMISSIONS:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Unknown role '{role}'. Known roles: {sorted(ROLE_PERMISSIONS)}",
        )
    return Principal(role=role, name=f"{role.lower()}@demo.local", source="role-param")


def authorize(principal: Principal, permission: str) -> None:
    """Convenience wrapper so routes can authorize a resolved principal."""
    require_permission(principal.role, permission)
