from __future__ import annotations

import json
from pathlib import Path
from statistics import mean
from typing import Any

from app.engine.risk_score_engine import score_case
from app.models.case_model import EnterpriseCase

EVALUATION_FILE = Path(__file__).resolve().parents[1] / "data" / "evaluation_cases.json"


class BusinessValueService:
    """Customer-facing business metrics for the presentation layer.

    These metrics convert risk analysis into business language: impact, avoided escalations,
    owner accountability, and evaluation confidence.
    """

    def outcome_metrics(self, cases: list[EnterpriseCase]) -> dict[str, Any]:
        analyses = [score_case(case) for case in cases]
        high_or_critical = [row for row in analyses if row.riskLevel in {"High", "Critical"}]
        critical = [row for row in analyses if row.riskLevel == "Critical"]
        revenue_at_risk = sum(row.businessImpactSummary.revenueAtRisk for row in high_or_critical)
        confidence_values = [row.confidence for row in analyses]
        # Projection for demo: every approved High/Critical alert is an avoided-escalation candidate.
        escalation_prevented_candidates = sum(1 for row in high_or_critical if row.humanApprovalRequired)
        return {
            "casesMonitored": len(cases),
            "highOrCriticalDetected": len(high_or_critical),
            "criticalDetected": len(critical),
            "pendingHumanApprovals": sum(1 for row in analyses if row.alertRequired),
            "revenueAtRiskINR": revenue_at_risk,
            "averageConfidence": round(mean(confidence_values), 1) if confidence_values else 0,
            "escalationPreventedCandidates": escalation_prevented_candidates,
            "businessValueStatement": (
                "Sentinel AI prioritizes the riskiest customer cases, highlights why risk changed, "
                "and creates a governed Teams action before SLA or customer escalation damage occurs."
            ),
        }

    def evaluation_summary(self) -> dict[str, Any]:
        if not EVALUATION_FILE.exists():
            return {"caseCount": 0, "message": "No evaluation dataset found."}
        rows = json.loads(EVALUATION_FILE.read_text(encoding="utf-8"))
        results = []
        correct = 0
        false_positive = 0
        false_negative = 0
        for row in rows:
            expected = row.pop("expectedRiskLevel")
            case = EnterpriseCase(**row)
            analysis = score_case(case)
            actual = analysis.riskLevel
            ok = actual == expected
            correct += 1 if ok else 0
            if expected in {"Low", "Medium"} and actual in {"High", "Critical"}:
                false_positive += 1
            if expected in {"High", "Critical"} and actual in {"Low", "Medium"}:
                false_negative += 1
            results.append(
                {
                    "caseId": case.caseId,
                    "expectedRiskLevel": expected,
                    "actualRiskLevel": actual,
                    "riskScore": analysis.riskScore,
                    "correct": ok,
                }
            )
        total = len(results)
        return {
            "caseCount": total,
            "correct": correct,
            "accuracyPercent": round((correct / total) * 100, 1) if total else 0,
            "falsePositives": false_positive,
            "falseNegatives": false_negative,
            "message": "Rule-engine evaluation on representative synthetic enterprise cases for hackathon validation.",
            "results": results,
        }
