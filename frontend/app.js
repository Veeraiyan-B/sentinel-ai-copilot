const config = window.SENTINEL_CONFIG || {};
const API_BASE = config.API_BASE_URL || "http://127.0.0.1:8000";
const DEFAULT_ROLE = config.DEFAULT_ROLE || "Manager";
const DEFAULT_ACTOR = config.DEFAULT_ACTOR || "demo.manager@contoso.com";

const els = {
  backendStatus: document.getElementById("backendStatus"),
  backendUrl: document.getElementById("backendUrl"),
  roleSelect: document.getElementById("roleSelect"),
  actorInput: document.getElementById("actorInput"),
  totalCases: document.getElementById("totalCases"),
  highRisk: document.getElementById("highRisk"),
  criticalRisk: document.getElementById("criticalRisk"),
  pendingApprovals: document.getElementById("pendingApprovals"),
  riskBars: document.getElementById("riskBars"),
  riskTable: document.getElementById("riskTable"),
  monitoringOutput: document.getElementById("monitoringOutput"),
  alertsPreview: document.getElementById("alertsPreview"),
  differentiationList: document.getElementById("differentiationList"),
  approvalCaseId: document.getElementById("approvalCaseId"),
  approvalOutput: document.getElementById("approvalOutput")
};

els.roleSelect.value = DEFAULT_ROLE;
els.actorInput.value = DEFAULT_ACTOR;
els.backendUrl.textContent = API_BASE;

document.getElementById("refreshBtn").addEventListener("click", loadDashboard);
document.getElementById("resetBtn").addEventListener("click", resetState);
document.getElementById("monitorBtn").addEventListener("click", runMonitoringCycle);
document.getElementById("alertsBtn").addEventListener("click", loadAlertsPreview);
document.getElementById("approveBtn").addEventListener("click", approveAction);

function role() { return encodeURIComponent(els.roleSelect.value); }
function actor() { return encodeURIComponent(els.actorInput.value); }
function url(path) { return `${API_BASE}${path}`; }

async function fetchJson(path, options = {}) {
  const response = await fetch(url(path), {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options
  });
  const text = await response.text();
  let data;
  try { data = text ? JSON.parse(text) : {}; } catch { data = { raw: text }; }
  if (!response.ok) {
    throw new Error(data.detail || data.message || `HTTP ${response.status}`);
  }
  return data;
}

async function checkHealth() {
  try {
    const data = await fetchJson("/health");
    els.backendStatus.textContent = `${data.status} - ${data.version || "backend"}`;
    els.backendStatus.className = "status-pill ok";
  } catch (err) {
    els.backendStatus.textContent = "Backend unavailable";
    els.backendStatus.className = "status-pill fail";
  }
}

function safeList(items, limit = 3) {
  if (!items || !items.length) return "No signals";
  return items.slice(0, limit).join(", ");
}

function renderBars(counts) {
  const total = Object.values(counts).reduce((sum, item) => sum + item, 0) || 1;
  els.riskBars.innerHTML = Object.entries(counts).map(([level, count]) => {
    const width = Math.round((count / total) * 100);
    return `
      <div class="bar-card">
        <div class="bar-label"><span>${level}</span><strong>${count}</strong></div>
        <div class="bar-track"><div class="bar-fill" style="width:${width}%"></div></div>
      </div>
    `;
  }).join("");
}

function renderTable(rows) {
  els.riskTable.innerHTML = rows.map(row => `
    <tr>
      <td>${row.caseId}</td>
      <td>${row.customer}</td>
      <td><strong>${row.riskScore}</strong></td>
      <td><span class="level ${row.riskLevel}">${row.riskLevel}</span></td>
      <td>${row.confidence}%</td>
      <td>${safeList(row.signals)}</td>
      <td>${row.recommendation}</td>
    </tr>
  `).join("");
}

async function loadDashboard() {
  try {
    const data = await fetchJson(`/api/dashboard-summary?role=${role()}`);
    els.totalCases.textContent = data.totalCases;
    els.highRisk.textContent = data.riskCounts.High;
    els.criticalRisk.textContent = data.riskCounts.Critical;
    els.pendingApprovals.textContent = data.pendingApprovals;
    renderBars(data.riskCounts);
    renderTable(data.topRisks || []);
    els.differentiationList.innerHTML = (data.copilotDifferentiation || []).map(item => `<li>${item}</li>`).join("");
  } catch (err) {
    els.monitoringOutput.textContent = `Dashboard error: ${err.message}`;
  }
}

async function resetState() {
  try {
    const data = await fetchJson(`/api/demo/reset-state?actor=${actor()}&role=Admin`, { method: "POST" });
    els.monitoringOutput.textContent = JSON.stringify(data, null, 2);
    await loadDashboard();
  } catch (err) {
    els.monitoringOutput.textContent = `Reset error: ${err.message}\nTip: reset requires Admin role.`;
  }
}

async function runMonitoringCycle() {
  try {
    const data = await fetchJson(`/api/run-monitoring-cycle?actor=${actor()}&role=${role()}`, { method: "POST" });
    els.monitoringOutput.textContent = JSON.stringify(data, null, 2);
    await loadDashboard();
    await loadAlertsPreview();
  } catch (err) {
    els.monitoringOutput.textContent = `Monitoring error: ${err.message}`;
  }
}

async function loadAlertsPreview() {
  try {
    const data = await fetchJson(`/api/alerts/preview?role=${role()}`);
    if (!data.alerts || data.alerts.length === 0) {
      els.alertsPreview.innerHTML = "<p>No high-risk alerts found.</p>";
      return;
    }
    els.alertsPreview.innerHTML = data.alerts.map(item => {
      const card = item.action.payload || item.action.teamsAdaptiveCard || {};
      const body = card.body || [];
      const title = body.find(part => part.type === "TextBlock")?.text || "High Risk Alert";
      return `
        <div class="alert-card">
          <strong>${item.caseId}</strong>
          <h3>${title}</h3>
          <pre>${JSON.stringify(card, null, 2)}</pre>
        </div>
      `;
    }).join("");
  } catch (err) {
    els.alertsPreview.innerHTML = `<p>Alert preview error: ${err.message}</p>`;
  }
}

async function approveAction() {
  try {
    const payload = {
      caseId: els.approvalCaseId.value || "BKG-10291",
      decision: "approved",
      notes: "Reviewed and approved by manager from demo dashboard."
    };
    const data = await fetchJson(`/api/actions/approve?actor=${actor()}&role=${role()}`, {
      method: "POST",
      body: JSON.stringify(payload)
    });
    els.approvalOutput.textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    els.approvalOutput.textContent = `Approval error: ${err.message}`;
  }
}

checkHealth();
loadDashboard();
