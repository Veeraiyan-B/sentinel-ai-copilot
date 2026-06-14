# Sentinel AI Backend

FastAPI backend for the Sentinel AI predictive escalation agent. v0.6 adds risk movement, business impact, owner due-time recommendations, feedback loop, and evaluation summary.

## Local run

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
http://127.0.0.1:8000/dashboard
http://127.0.0.1:8000/presentation
```

## Important endpoints

```text
GET  /health
GET  /api/dashboard-summary?role=Manager
GET  /api/business-value?role=Manager
GET  /api/evaluation/summary?role=Manager
POST /api/demo/reset-state?role=Admin
POST /api/run-monitoring-cycle?role=Manager
GET  /api/alerts/preview?role=Manager
POST /api/actions/approve?role=Manager
POST /api/feedback?role=Manager
GET  /api/audit-logs?role=Auditor
GET  /api/integrations/status?role=Manager
POST /api/graph/webhook
POST /api/graph/delta-sync/preview?role=Manager
```

## Docker run

```bash
docker build -t sentinel-ai-backend ./backend
docker run -p 8000:8000 sentinel-ai-backend
```

## v0.7 routes

```text
GET  /judge
GET  /api/submission/readiness?role=Manager
POST /api/remediation/preview?role=Manager
POST /api/realtime/simulate-event?role=Manager
```

### Remediation preview sample

```bash
curl -X POST "http://127.0.0.1:8000/api/remediation/preview?role=Manager" \
  -H "Content-Type: application/json" \
  -d '{"caseId":"BKG-10291","profile":"manager_recovery"}'
```

### Real-time event simulation sample

```bash
curl -X POST "http://127.0.0.1:8000/api/realtime/simulate-event?role=Manager" \
  -H "Content-Type: application/json" \
  -d '{"caseId":"PRJ-20444","eventType":"leadership_escalation"}'
```
