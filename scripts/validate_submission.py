from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "backend/main.py",
    "backend/static/dashboard.html",
    "backend/static/presentation.html",
    "backend/static/submission.html",
    "backend/static/judge.html",
    "backend/static/final.html",
    "backend/app/api/routes.py",
    "backend/app/services/submission_service.py",
    "backend/app/services/final_submission_service.py",
    "m365-agent/openapi/sentinel-ai-actions.openapi.json",
    "m365-agent/openapi-sentinel.yaml",
    "m365-agent/cards/sentinel-alert-card-template.json",
    "m365-agent/appPackage/manifest.json",
    "docs/DEMO_SCRIPT.md",
    "docs/MICROSOFT_CHALLENGE_FINAL_RESPONSE.md",
    "docs/V0_8_MICROSOFT_FINAL_SUBMISSION_EDITION.md",
    "docs/FINAL_SUBMISSION_FORM_ANSWERS.md",
    "docs/SECURITY_AND_RESPONSIBLE_AI.md",
    "docs/DEMO_VIDEO_SCRIPT_3_MIN.md",
    "docs/MICROSOFT_LIVE_INTEGRATION_CHECKLIST.md",
    "infra/azure/README.md",
    "submission/HACKATHON_SUBMISSION.md",
]

missing = [path for path in REQUIRED if not (ROOT / path).exists()]
result = {
    "version": "0.8 Microsoft Final Submission Edition",
    "requiredFiles": len(REQUIRED),
    "missing": missing,
    "passed": not missing,
    "message": "Final submission package validation passed" if not missing else "Final submission package has missing files",
    "recommendedFinalManualChecks": [
        "Run backend tests from backend: python -m pytest -q",
        "Open /final and /dashboard locally",
        "Confirm reset + monitoring cycle gives 2 alerts",
        "Add screenshots to README or docs",
        "Record 3-minute demo video",
        "Push to public GitHub repository",
        "Do not commit tenant secrets",
    ],
}
print(json.dumps(result, indent=2))
raise SystemExit(0 if not missing else 1)
