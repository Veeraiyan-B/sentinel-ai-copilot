# Sentinel AI Frontend Dashboard

This is a vanilla HTML/CSS/JavaScript dashboard. It is intentionally simple so the hackathon demo does not depend on a heavy frontend build chain.

## Local run

1. Start backend:

```bash
cd backend
uvicorn main:app --reload
```

2. Serve frontend from a second terminal:

```bash
cd frontend
python -m http.server 5173
```

3. Open:

```text
http://127.0.0.1:5173
```

## Configure backend URL

Edit `config.js`:

```javascript
window.SENTINEL_CONFIG = {
  API_BASE_URL: "https://YOUR-BACKEND.azurewebsites.net"
};
```

## Demo buttons

- Refresh Dashboard
- Reset Demo State
- Run 15-minute Monitoring Cycle
- Load Alerts Preview
- Approve Reviewed Action

## Azure Static Web Apps

Deploy the `frontend` folder to Azure Static Web Apps. Set `app_location` to `/frontend` and `output_location` to `/` because there is no build step.
