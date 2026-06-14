from __future__ import annotations

from app.models.case_model import (
    BusinessImpactSummary,
    EnterpriseCase,
    OwnerRecommendation,
    RiskAnalysis,
    RiskMovement,
    ScoreComponent,
)

REQUIRED_FIELDS = [
    "caseId",
    "customer",
    "emailCount",
    "sentiment",
    "lastResponseHours",
    "ticketAgeHours",
    "delayDays",
    "slaBreachHours",
    "ownerAssigned",
]


def risk_level(score: int) -> str:
    if score >= 90:
        return "Critical"
    if score >= 70:
        return "High"
    if score >= 40:
        return "Medium"
    return "Low"


def data_completeness(case: EnterpriseCase) -> int:
    raw = case.model_dump()
    present = 0
    for field in REQUIRED_FIELDS:
        value = raw.get(field)
        if value is not None and value != "":
            present += 1
    return round((present / len(REQUIRED_FIELDS)) * 100)


def prediction_confidence(case: EnterpriseCase) -> int:
    completeness = data_completeness(case)
    source_bonus = min(len(set(case.sourceSystems)) * 3, 12)
    return min(95, round(completeness * 0.8 + source_bonus))


def score_case(case: EnterpriseCase) -> RiskAnalysis:
    breakdown: list[ScoreComponent] = []

    def add(signal: str, weight: int, source: str, evidence: str) -> None:
        breakdown.append(ScoreComponent(signal=signal, weight=weight, source=source, evidence=evidence))

    if case.emailCount >= 3:
        add(
            "Repeated customer follow-up",
            15,
            "Outlook",
            f"{case.emailCount} customer emails/follow-ups detected",
        )

    if case.sentiment == "negative":
        add("Negative customer sentiment", 17, "Outlook/Teams", "Customer tone is negative")
    elif case.sentiment == "escalated":
        add(
            "Escalated customer sentiment",
            20,
            "Outlook/Teams",
            "Customer tone indicates escalation or leadership involvement",
        )

    if case.delayDays >= 3:
        add("Operational delay above threshold", 17, "ERP", f"Delay is {case.delayDays} days")
    elif case.delayDays >= 1:
        add("Operational delay detected", 8, "ERP", f"Delay is {case.delayDays} day(s)")

    if case.lastResponseHours >= 24:
        add(
            "No customer response within 24 hours",
            13,
            "Outlook/Ticketing",
            f"Last response was {case.lastResponseHours} hours ago",
        )

    if case.ticketAgeHours >= 48:
        add("Ticket open longer than 48 hours", 12, "Ticketing", f"Ticket age is {case.ticketAgeHours} hours")

    if case.slaBreachHours <= 12:
        add("SLA breach window is near", 8, "SLA System", f"SLA breach expected in {case.slaBreachHours} hours")

    if not case.ownerAssigned:
        add("No owner assigned", 5, "Ticketing/ERP", "No accountable owner assigned to the case")

    raw_score = sum(item.weight for item in breakdown)
    score = min(raw_score, 100)
    level = risk_level(score)
    confidence = prediction_confidence(case)
    signals = [item.signal for item in breakdown]
    alert_required = score >= 70
    previous_score = case.previousRiskScore
    previous_level = risk_level(previous_score) if previous_score is not None else None
    crossed_threshold = previous_score is not None and previous_score < 70 <= score
    risk_delta = score - previous_score if previous_score is not None else None

    recommendation = build_recommendation(case, score, level)
    alert_reason = None
    if alert_required:
        if risk_delta is not None:
            alert_reason = f"Risk moved from {previous_score} to {score} and is now {level}."
        else:
            alert_reason = f"Risk crossed {level} threshold with score {score}."

    movement = RiskMovement(
        previousScore=previous_score,
        currentScore=score,
        delta=risk_delta,
        previousLevel=previous_level,  # type: ignore[arg-type]
        currentLevel=level,  # type: ignore[arg-type]
        crossedAlertThreshold=crossed_threshold,
        whatChanged=build_what_changed(case, score, level, breakdown, risk_delta),
    )
    business_impact = build_business_impact(case, level)
    owner_recommendation = build_owner_recommendation(case, level)

    return RiskAnalysis(
        caseId=case.caseId,
        customer=case.customer,
        riskScore=score,
        riskLevel=level,  # type: ignore[arg-type]
        confidence=confidence,
        dataCompleteness=data_completeness(case),
        scoreBreakdown=breakdown,
        signals=signals,
        recommendation=recommendation,
        humanApprovalRequired=True,
        alertRequired=alert_required,
        alertReason=alert_reason,
        riskMovement=movement,
        businessImpactSummary=business_impact,
        ownerRecommendation=owner_recommendation,
        timeline=case.timeline,
        metadata={
            "scoringVersion": "business-value-rule-engine-v2",
            "previousRiskScore": case.previousRiskScore,
            "latestEvent": case.latestEvent,
            "businessImpact": case.businessImpact,
            "sourceSystems": case.sourceSystems,
        },
    )


def build_what_changed(
    case: EnterpriseCase,
    score: int,
    level: str,
    breakdown: list[ScoreComponent],
    risk_delta: int | None,
) -> list[str]:
    changes: list[str] = []
    if case.newSignalsSinceLastScan:
        changes.extend(case.newSignalsSinceLastScan)
    if risk_delta is not None and risk_delta > 0:
        changes.insert(0, f"Risk increased by {risk_delta} points since the last scan")
    elif risk_delta is not None and risk_delta < 0:
        changes.insert(0, f"Risk reduced by {abs(risk_delta)} points since the last scan")
    elif risk_delta == 0:
        changes.insert(0, "Risk score stayed stable since the last scan")

    # Make the output useful even when no explicit new-signal list is available.
    if not changes:
        if breakdown:
            changes.append(f"Current risk is driven by {breakdown[0].signal.lower()}")
        else:
            changes.append("No new high-risk signal detected in the latest scan")

    if level in {"High", "Critical"} and not case.ownerAssigned:
        owner_msg = "Ownership gap still exists; no accountable owner is assigned"
        if owner_msg not in changes:
            changes.append(owner_msg)
    if case.slaBreachHours <= 12:
        sla_msg = f"SLA breach window is now {case.slaBreachHours} hours"
        if sla_msg not in changes:
            changes.append(sla_msg)
    return changes[:6]


def build_business_impact(case: EnterpriseCase, level: str) -> BusinessImpactSummary:
    if case.slaBreachHours <= 6:
        sla_risk = "Critical"
    elif case.slaBreachHours <= 12:
        sla_risk = "High"
    elif case.slaBreachHours <= 36:
        sla_risk = "Medium"
    else:
        sla_risk = "Low"

    revenue_text = f" and approximately INR {case.revenueAtRisk:,} revenue at risk" if case.revenueAtRisk else ""
    base_impact = case.businessImpact or "Potential customer experience impact"
    impact_statement = f"{base_impact} for {case.customerTier} customer{revenue_text}."
    if level == "Critical":
        ignored = "If ignored, escalation to leadership or SLA breach is likely in the current operating window."
    elif level == "High":
        ignored = "If ignored, the case may become an executive/customer escalation before the next business review."
    elif level == "Medium":
        ignored = "If ignored, risk can increase if response delay, ownership gap, or SLA pressure worsens."
    else:
        ignored = "Normal monitoring is enough unless new negative signals appear."

    return BusinessImpactSummary(
        customerTier=case.customerTier,
        revenueAtRisk=case.revenueAtRisk,
        slaBreachRisk=sla_risk,
        impactStatement=impact_statement,
        ignoredOutcome=ignored,
    )


def build_owner_recommendation(case: EnterpriseCase, level: str) -> OwnerRecommendation:
    role = case.recommendedOwnerRole
    if not role:
        if not case.ownerAssigned:
            role = "Operations Manager"
        elif level in {"High", "Critical"}:
            role = "Current Case Owner + Manager Review"
        else:
            role = "Current Case Owner"

    action_due = case.actionDueHours
    update_due = case.customerUpdateDueHours
    if action_due is None:
        action_due = 1 if level == "Critical" else 2 if level == "High" else 8
    if update_due is None:
        update_due = 1 if level == "Critical" else 4 if level == "High" else 24

    escalation_path = case.escalationPath or (
        "Operations Manager -> VP Operations" if level == "Critical" else "Case Owner -> Operations Manager"
    )
    return OwnerRecommendation(
        ownerRole=role,
        actionDue=f"Within {action_due} hour(s)",
        customerUpdateDue=f"Within {update_due} hour(s)",
        escalationPath=escalation_path,
    )


def build_recommendation(case: EnterpriseCase, score: int, level: str) -> str:
    owner = build_owner_recommendation(case, level)
    if level == "Critical":
        return (
            f"Escalate to {owner.ownerRole} immediately, assign an owner, send a reviewed customer update "
            f"{owner.customerUpdateDue.lower()}, and start SLA recovery actions."
        )
    if level == "High":
        if not case.ownerAssigned:
            return (
                f"Assign {owner.ownerRole} as accountable owner {owner.actionDue.lower()}, send a reviewed customer update "
                f"{owner.customerUpdateDue.lower()}, and monitor the case until risk falls below Medium."
            )
        return (
            f"Notify {owner.ownerRole}, send a reviewed customer update {owner.customerUpdateDue.lower()}, "
            "and confirm the recovery plan."
        )
    if level == "Medium":
        return "Monitor on dashboard, confirm ownership, and prepare customer update if risk increases."
    return "No immediate action required; continue normal monitoring."
