from __future__ import annotations

from typing import Any, Literal
from pydantic import BaseModel, Field


Sentiment = Literal["positive", "neutral", "negative", "escalated"]
RiskLevel = Literal["Low", "Medium", "High", "Critical"]


class TimelineEvent(BaseModel):
    time: str = Field(..., examples=["10:15 AM"])
    event: str = Field(..., examples=["Customer sent third follow-up."])
    source: str = Field(default="Enterprise Signal", examples=["Outlook"])


class EnterpriseCase(BaseModel):
    caseId: str = Field(..., examples=["BKG-10291"])
    customer: str = Field(..., examples=["OceanEdge Logistics"])
    customerTier: str = Field(default="Standard", examples=["Gold"])
    emailCount: int = Field(default=0, ge=0)
    sentiment: Sentiment = "neutral"
    lastResponseHours: int = Field(default=0, ge=0)
    ticketAgeHours: int = Field(default=0, ge=0)
    delayDays: int = Field(default=0, ge=0)
    slaBreachHours: int = Field(default=9999, ge=0)
    ownerAssigned: bool = True
    sourceSystems: list[str] = Field(default_factory=list)
    latestEvent: str | None = None
    businessImpact: str | None = None
    previousRiskScore: int | None = Field(default=None, ge=0, le=100)

    # v0.6 customer-value fields. These make the output useful to business users, not only engineers.
    revenueAtRisk: int = Field(default=0, ge=0, examples=[850000])
    currentOwner: str | None = Field(default=None, examples=["Unassigned"])
    recommendedOwnerRole: str | None = Field(default=None, examples=["Operations Manager"])
    customerUpdateDueHours: int | None = Field(default=None, ge=0, examples=[2])
    actionDueHours: int | None = Field(default=None, ge=0, examples=[2])
    escalationPath: str | None = Field(default=None, examples=["Operations Manager -> VP Operations"])
    newSignalsSinceLastScan: list[str] = Field(default_factory=list)
    timeline: list[TimelineEvent] = Field(default_factory=list)


class ScoreComponent(BaseModel):
    signal: str
    weight: int
    source: str
    evidence: str


class OwnerRecommendation(BaseModel):
    ownerRole: str
    actionDue: str
    customerUpdateDue: str
    escalationPath: str


class BusinessImpactSummary(BaseModel):
    customerTier: str
    revenueAtRisk: int
    slaBreachRisk: str
    impactStatement: str
    ignoredOutcome: str


class RiskMovement(BaseModel):
    previousScore: int | None
    currentScore: int
    delta: int | None
    previousLevel: RiskLevel | None
    currentLevel: RiskLevel
    crossedAlertThreshold: bool
    whatChanged: list[str]


class RiskAnalysis(BaseModel):
    caseId: str
    customer: str
    riskScore: int
    riskLevel: RiskLevel
    confidence: int
    dataCompleteness: int
    scoreBreakdown: list[ScoreComponent]
    signals: list[str]
    recommendation: str
    humanApprovalRequired: bool = True
    alertRequired: bool
    alertReason: str | None = None
    riskMovement: RiskMovement
    businessImpactSummary: BusinessImpactSummary
    ownerRecommendation: OwnerRecommendation
    timeline: list[TimelineEvent] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
