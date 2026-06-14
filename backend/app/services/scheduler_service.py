from __future__ import annotations

import json
from pathlib import Path

from app.agents.action_agent import ActionAgent
from app.engine.risk_score_engine import score_case
from app.models.case_model import EnterpriseCase
from app.services.audit_service import AuditService

STATE_FILE = Path(__file__).resolve().parents[1] / "data" / "state_store.json"


class MonitoringService:
    """MVP near-real-time monitoring cycle.

    Run this every 15 minutes in production using:
    - Azure Functions timer trigger, or
    - container scheduler, or
    - background worker.
    Production event-driven mode uses Microsoft Graph webhooks, with delta query as fallback.
    """

    def __init__(self) -> None:
        self.audit = AuditService()
        self.action_agent = ActionAgent()

    def run_cycle(self, cases: list[EnterpriseCase], actor: str, role: str) -> dict:
        state = self._load_state()
        alerts = []
        analyses = []
        movements = []

        for case in cases:
            previous = state.get(case.caseId, {})
            previous_score = int(previous.get("lastRiskScore", case.previousRiskScore or 0))
            previous_level = previous.get("lastRiskLevel", "Low")

            # Use monitoring state as the previous scan baseline so the same alert is not repeated.
            case_for_scan = case.model_copy(update={"previousRiskScore": previous_score})
            analysis = score_case(case_for_scan)
            analyses.append(analysis.model_dump())
            movements.append(
                {
                    "caseId": case.caseId,
                    "customer": case.customer,
                    "previousRiskScore": previous_score,
                    "newRiskScore": analysis.riskScore,
                    "delta": analysis.riskScore - previous_score,
                    "previousRiskLevel": previous_level,
                    "newRiskLevel": analysis.riskLevel,
                    "whatChanged": analysis.riskMovement.whatChanged,
                }
            )

            crossed_threshold = previous_score < 70 <= analysis.riskScore
            became_critical = previous_level != "Critical" and analysis.riskLevel == "Critical"

            if analysis.alertRequired and (crossed_threshold or became_critical):
                action = self.action_agent.build_action(analysis)
                alerts.append(
                    {
                        "caseId": case.caseId,
                        "customer": case.customer,
                        "previousRiskScore": previous_score,
                        "newRiskScore": analysis.riskScore,
                        "riskDelta": analysis.riskScore - previous_score,
                        "whatChanged": analysis.riskMovement.whatChanged,
                        "businessImpact": analysis.businessImpactSummary.model_dump(),
                        "ownerRecommendation": analysis.ownerRecommendation.model_dump(),
                        "action": action,
                    }
                )
                self.audit.write(
                    actor=actor,
                    role=role,
                    action="HIGH_RISK_ALERT_GENERATED",
                    case_id=case.caseId,
                    result="Teams alert card prepared",
                    details={
                        "previousRiskScore": previous_score,
                        "newRiskScore": analysis.riskScore,
                        "riskDelta": analysis.riskScore - previous_score,
                        "riskLevel": analysis.riskLevel,
                        "whatChanged": analysis.riskMovement.whatChanged,
                        "businessImpact": analysis.businessImpactSummary.model_dump(),
                    },
                )

            state[case.caseId] = {"lastRiskScore": analysis.riskScore, "lastRiskLevel": analysis.riskLevel}

        self._save_state(state)
        self.audit.write(
            actor=actor,
            role=role,
            action="MONITORING_CYCLE_COMPLETED",
            case_id=None,
            result=f"Analyzed {len(cases)} cases and generated {len(alerts)} alerts",
        )
        return {
            "mode": "MVP_NEAR_REAL_TIME_15_MINUTE_SCAN",
            "definition": "Runs every 15 minutes, compares previous and current risk, and alerts only when High/Critical threshold is crossed.",
            "productionUpgrade": "Microsoft Graph webhook for event-driven triggers with delta query fallback.",
            "casesAnalyzed": len(cases),
            "alertsGenerated": len(alerts),
            "alerts": alerts,
            "riskMovements": movements,
            "analyses": analyses,
        }

    def _load_state(self) -> dict:
        if not STATE_FILE.exists():
            return {}
        with STATE_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _save_state(self, state: dict) -> None:
        with STATE_FILE.open("w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)
