from __future__ import annotations

from app.engine.risk_score_engine import score_case
from app.models.case_model import EnterpriseCase


class SignalExtractionAgent:
    """Extracts explainable signals from structured case context."""

    def extract(self, case: EnterpriseCase) -> list[str]:
        return score_case(case).signals
