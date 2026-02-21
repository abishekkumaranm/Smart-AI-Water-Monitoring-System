const ws = new WebSocket("ws://10.10.11.224:8000/ws");

const ctx = document.getElementById("tdsChart").getContext("2d");

const tdsData = {
    labels: [],
    datasets: [{
        label: "TDS Trend",
        data: [],
        borderColor: "#00ffff",
        borderWidth: 2,
        fill: false
    }]
};

const tdsChart = new Chart(ctx, {
    type: "line",
    data: tdsData,
    options: {
        responsive: true,
        animation: false
    }
});

ws.onmessage = function(event) {

    const data = JSON.parse(event.data);

    console.log("FRONTEND RECEIVED:", data);

    // Status
    document.getElementById("status").innerText = data.status;

    // Parameters
    document.getElementById("tds").innerText = data.tds + " ppm";
    document.getElementById("turbidity").innerText = data.turbidity + " NTU";
    document.getElementById("temperature").innerText = data.temperature + " °C";
    document.getElementById("ph").innerText = data.ph;

    // Risk Score
    document.getElementById("riskValue").innerText = Number(data.risk_score).toFixed(2) + "%";

    // Circular Gauge
    const circle = document.getElementById("gaugeCircle");
    const offset = 502 - (502 * Number(data.risk_score) / 100);
    circle.style.strokeDashoffset = offset;

    // Heatmap & Glow
    const heatmap = document.getElementById("heatmapBox");
    const card = document.getElementById("statusCard");

    card.classList.remove("safe-glow","warning-glow","critical-glow");

    if (data.risk_score < 30) {
        heatmap.innerText = "LOW RISK";
        heatmap.style.background = "#00ff88";
        card.classList.add("safe-glow");
    } 
    else if (data.risk_score < 70) {
        heatmap.innerText = "MEDIUM RISK";
        heatmap.style.background = "#ffcc00";
        card.classList.add("warning-glow");
    } 
    else {
        heatmap.innerText = "HIGH RISK";
        heatmap.style.background = "#ff0000";
        card.classList.add("critical-glow");
    }

    // 🔥 THIS WAS MISSING — Health Impact
    document.getElementById("diseases").innerText =
        data.diseases && data.diseases.length > 0
            ? data.diseases.join(", ")
            : "No health impact detected";

    // 🔥 THIS WAS MISSING — Recommendation
    document.getElementById("recommendation").innerText =
        data.recommendation
            ? data.recommendation
            : "Water quality is normal.";

    // Chart update
    const time = new Date().toLocaleTimeString();
    tdsData.labels.push(time);
    tdsData.datasets[0].data.push(data.tds);

    if (tdsData.labels.length > 20) {
        tdsData.labels.shift();
        tdsData.datasets[0].data.shift();
    }

    tdsChart.update();

    window.latestData = data;
};