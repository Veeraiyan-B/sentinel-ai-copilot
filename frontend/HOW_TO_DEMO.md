# Demo Dashboard — How to Run It and Record Your Video

You had three problems. Here is the short version of the fix:

1. **Buttons didn't work** → because the old page was looking for a backend on
   your computer that wasn't running. The new dashboard
   (`frontend/demo-dashboard.html`) fixes this: if no backend is found, it runs
   on built-in demo data and **every button works**. No backend, no hosting, no
   payment needed to record your demo.
2. **UI wasn't friendly** → rebuilt: cleaner layout, clear steps, click-a-case
   detail, responsive on phone and laptop.
3. **Azure asked for payment** → you do NOT need Azure to demo. See below.

---

## Fastest path: record your demo with ZERO setup

1. Unzip the project.
2. Go to the `frontend` folder.
3. **Double-click `demo-dashboard.html`** — it opens in your browser.
4. Top-right of the page it will say "Demo data" (that's expected and fine).
5. Every button now works. Record your screen. Done.

That's it. No Python, no Azure, no Cloudflare needed for the video.

---

## The demo story (what to click, what to say)

Follow the 5 steps shown on the page. Suggested 2-3 minute script:

1. **Open the page.** Say: "This is Sentinel AI — it watches customer signals
   across Microsoft 365 and predicts which cases will escalate."
   Point at the KPI cards: 5 cases monitored, 2 high/critical, revenue at risk.

2. **Click "Run monitoring scan".** Say: "Every cycle it re-scores all cases."
   The Risk movement panel fills in. Point at GreenField Pharma jumping up.
   Say: "It shows what *changed* since the last scan — not just a static score."

3. **Click a case row** (pick GreenField Pharma or OceanEdge). The detail popup
   opens. Say: "It explains *why* — the signals that drove the score: follow-ups,
   SLA window, no owner assigned. This is explainable, not a black box."

4. **Click "Preview Teams alerts".** Say: "For high-risk cases it prepares a
   Teams alert with the recommended owner and action."
   Click **"Approve & log"** on one. Say: "A human approves — nothing auto-sends
   to a customer."

5. **Click "Show audit log".** Say: "Every scan, alert and approval is logged —
   who did what, when. Full audit trail for governance."

6. **Click "Reset demo"** if you want to record a clean second take.

---

## When you ARE ready to host (later, optional)

You don't need this for the demo, but here's the honest map:

- **Azure free tier asked for a card.** That's normal — Azure wants a card on
  file even for free tier (it won't charge if you stay on F1 + Cosmos free tier).
  If you don't want to add a card, you have two options below.
- **Frontend hosting (free, easy):** Cloudflare Pages or GitHub Pages can host
  `demo-dashboard.html` for free, no card. You get a public URL for the page.
- **Backend hosting (needed only for live Microsoft data):** the backend needs
  a Python host. Free-ish options: Render.com free tier, Railway, or Azure once
  you add a card. Until then, the dashboard runs on demo data, which is enough
  for a demo and even for explaining the full flow.

### To connect the dashboard to a live backend later
Open `demo-dashboard.html`, find this line near the bottom:

    const BACKEND_URL = window.SENTINEL_BACKEND || "http://127.0.0.1:8000";

Change the URL to your deployed backend, e.g.:

    const BACKEND_URL = window.SENTINEL_BACKEND || "https://your-backend.onrender.com";

Save, reload. If it reaches the backend, the top-right turns green ("Live") and
it uses real data automatically. If not, it stays on demo data. Nothing breaks.

---

## To run the REAL backend on your own computer (optional)

If you want the dashboard talking to the real Python backend locally:

    cd backend
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn main:app --reload

Leave that window open. Then open `demo-dashboard.html` — it will detect the
backend at `http://127.0.0.1:8000` and turn green. All buttons now use real data.
