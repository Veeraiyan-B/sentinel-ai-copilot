from app.engine.risk_score_engine import risk_level, score_case
from app.models.case_model import EnterpriseCase


def test_oceanedge_high_risk_score_is_explainable():
    case = EnterpriseCase(
        caseId="BKG-10291",
        customer="OceanEdge Logistics",
        customerTier="Gold",
        emailCount=3,
        sentiment="negative",
        lastResponseHours=32,
        ticketAgeHours=56,
        delayDays=4,
        slaBreachHours=8,
        ownerAssigned=False,
        sourceSystems=["Outlook", "ERP", "Ticketing"],
    )
    analysis = score_case(case)
    assert analysis.riskScore == 87
    assert analysis.riskLevel == "High"
    assert analysis.alertRequired is True
    assert "Repeated customer follow-up" in analysis.signals
    assert analysis.humanApprovalRequired is True


def test_low_risk_case_does_not_alert():
    case = EnterpriseCase(
        caseId="BKG-11820",
        customer="BlueHarbor Imports",
        emailCount=1,
        sentiment="positive",
        lastResponseHours=4,
        ticketAgeHours=10,
        delayDays=0,
        slaBreachHours=96,
        ownerAssigned=True,
        sourceSystems=["Outlook", "ERP"],
    )
    analysis = score_case(case)
    assert analysis.riskScore == 0
    assert analysis.riskLevel == "Low"
    assert analysis.alertRequired is False


def test_risk_level_thresholds():
    assert risk_level(39) == "Low"
    assert risk_level(40) == "Medium"
    assert risk_level(70) == "High"
    assert risk_level(90) == "Critical"
