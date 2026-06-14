from __future__ import annotations

from app.models.case_model import RiskAnalysis


class ExplanationAgent:
    """Creates a deterministic explanation for MVP.

    Production upgrade:
    - Use Azure OpenAI or Azure AI Foundry Agent Service for richer summaries.
    - Keep the structured score breakdown as the source of truth.
    - Never allow the LLM to invent signals not present in RiskAnalysis.
    """

    def explain(self, analysis: RiskAnalysis) -> str:
        if not analysis.scoreBreakdown:
            return "No major escalation signals were detected from the available enterprise data."

        top_signals = ", ".join(item.signal for item in analysis.scoreBreakdown[:3])
        delta = analysis.riskMovement.delta
        movement = ""
        if delta is not None:
            movement = f" Risk moved from {analysis.riskMovement.previousScore} to {analysis.riskScore} ({delta:+d})."
        change = ""
        if analysis.riskMovement.whatChanged:
            change = " Key change: " + analysis.riskMovement.whatChanged[0] + "."
        return (
            f"{analysis.customer} has {analysis.riskLevel.lower()} escalation risk "
            f"because Sentinel AI detected {top_signals}.{movement}{change} "
            f"Business impact: {analysis.businessImpactSummary.impactStatement} "
            f"Recommended action: {analysis.recommendation}"
        )
