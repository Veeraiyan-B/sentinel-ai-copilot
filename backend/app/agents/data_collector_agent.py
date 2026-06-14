from __future__ import annotations

import json
from pathlib import Path

from app.models.case_model import EnterpriseCase

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "sample_cases.json"


class DataCollectorAgent:
    """MVP collector.

    Production upgrade:
    - Microsoft Graph for Outlook/Teams/SharePoint signals
    - ERP/ticket APIs for operational status
    - Graph webhooks for event-driven updates
    - Delta query as fallback sync
    """

    def load_cases(self) -> list[EnterpriseCase]:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            rows = json.load(f)
        return [EnterpriseCase(**row) for row in rows]

    def get_case(self, case_id: str) -> EnterpriseCase | None:
        for case in self.load_cases():
            if case.caseId == case_id:
                return case
        return None
