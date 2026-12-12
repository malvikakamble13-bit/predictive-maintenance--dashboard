const $ = (id) => document.getElementById(id);
const labels = ["temperature", "vibration", "pressure", "rpm", "humidity"];
const maxValues = {temperature:120, vibration:12, pressure:15, rpm:3000, humidity:100};
const chartLabels = [];
const chartValues = [];
let riskChart;

function setupChart() {
  const canvas = $("riskChart");
  if (!canvas || typeof Chart === "undefined") return;
  riskChart = new Chart(canvas, {
    type: "line",
    data: { labels: chartLabels, datasets: [{
      label: "Failure probability", data: chartValues,
      borderColor: "#617be8", backgroundColor: "rgba(97,123,232,.10)",
      fill: true, tension: .35, pointRadius: 2, borderWidth: 2
    }]},
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        y: { min: 0, max: 100, ticks: { callback: value => value + "%" }, grid: { color: "#eef1f5" } },
        x: { grid: { display: false }, ticks: { maxTicksLimit: 6 } }
      }
    }
  });
}

function renderReading(data) {
  if (!data || !data.sensors) return;
  const probability = data.failure_probability * 100;
  $("probability").textContent = probability.toFixed(1) + "%";
  $("risk-level").textContent = data.risk_level;
  $("risk-caption").textContent = data.risk_level === "HIGH" ? "Immediate inspection recommended" :
    data.risk_level === "MEDIUM" ? "Monitor operating conditions" : "Operating within simulated range";
  $("risk-level").style.color = data.risk_level === "HIGH" ? "#d94b57" : data.risk_level === "MEDIUM" ? "#d18a35" : "#159b72";
  $("gauge-value").textContent = probability.toFixed(1) + "%";
  $("gauge").style.background = `conic-gradient(${probability >= 70 ? "#d94b57" : "#617be8"} ${probability * 3.6}deg, #edf0f5 0deg)`;
  $("last-updated").textContent = new Date(data.timestamp).toLocaleTimeString();
  labels.forEach(name => {
    const value = data.sensors[name];
    $(name).textContent = name === "rpm" ? Math.round(value).toLocaleString() : Number(value).toFixed(1);
    $(name + "-bar").style.width = Math.min(100, (value / maxValues[name]) * 100) + "%";
  });
  chartLabels.push(new Date(data.timestamp).toLocaleTimeString());
  chartValues.push(Number(probability.toFixed(1)));
  if (chartLabels.length > 25) { chartLabels.shift(); chartValues.shift(); }
  if (riskChart) riskChart.update("none");
}

async function refreshDashboard() {
  try {
    const [liveResponse, alertsResponse] = await Promise.all([
      fetch("/api/live"), fetch("/api/alerts")
    ]);
    if (!liveResponse.ok || !alertsResponse.ok) throw new Error("API request failed");
    const live = await liveResponse.json();
    const alerts = await alertsResponse.json();
    renderReading(live);
    $("alert-count").textContent = alerts.length;
    $("sidebar-alert-count").textContent = alerts.length;
    renderAlerts(alerts);
  } catch (error) {
    $("last-updated").textContent = "Connection retrying…";
    console.error("Dashboard refresh failed:", error);
  }
}

function renderAlerts(alerts) {
  const container = $("alert-list");
  if (!alerts.length) {
    container.innerHTML = '<div class="empty-state">No alerts recorded yet. Monitoring sensor readings…</div>';
    return;
  }
  container.innerHTML = alerts.slice(0, 6).map(alert => `
    <div class="alert-item">
      <div class="alert-symbol">!</div>
      <div class="alert-copy"><strong>${alert.message}</strong>
        <small>${new Date(alert.timestamp).toLocaleString()} · ${alert.status}</small></div>
      <div class="alert-prob">${(alert.failure_probability * 100).toFixed(1)}%</div>
    </div>`).join("");
}

setupChart();
refreshDashboard();
setInterval(refreshDashboard, 2000);
