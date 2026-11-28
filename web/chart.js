const ctx = document.getElementById("sensorChart").getContext("2d");

const sensorChart = new Chart(ctx, {
  type: "line",
  data: {
    labels: [],
    datasets: [
      {
        label: "Sıcaklık (°C)",
        data: [],
        borderColor: "#f97316",
        backgroundColor: "rgba(249, 115, 22, 0.15)",
        yAxisID: "y",
        tension: 0.25,
      },
      {
        label: "Nem (%)",
        data: [],
        borderColor: "#38bdf8",
        backgroundColor: "rgba(56, 189, 248, 0.15)",
        yAxisID: "y1",
        tension: 0.25,
      },
    ],
  },
  options: {
    responsive: true,
    interaction: { mode: "index", intersect: false },
    scales: {
      y: {
        type: "linear",
        position: "left",
        title: { display: true, text: "°C", color: "#f97316" },
      },
      y1: {
        type: "linear",
        position: "right",
        min: 0,
        max: 100,
        grid: { drawOnChartArea: false },
        title: { display: true, text: "%", color: "#38bdf8" },
      },
    },
  },
});

async function refreshDashboard() {
  try {
    const [latestRes, historyRes] = await Promise.all([
      fetch("/api/readings/latest"),
      fetch("/api/readings?limit=100"),
    ]);

    if (!latestRes.ok || !historyRes.ok) {
      throw new Error("API yanıt vermedi");
    }

    const latest = await latestRes.json();
    const history = await historyRes.json();

    // 1. Anlık kartları güncelle
    if (latest) {
      document.getElementById("temp-val").textContent = `${latest.temperature.toFixed(1)} °C`;
      document.getElementById("hum-val").textContent = `${latest.humidity.toFixed(1)} %`;
      document.getElementById("last-update").textContent = `Son güncelleme: ${latest.created_at}`;

      const alarmCard = document.getElementById("alarm-card");
      const alarmVal = document.getElementById("alarm-val");
      if (latest.is_alarm) {
        alarmCard.classList.add("alarm");
        alarmVal.textContent = "ALARM!";
      } else {
        alarmCard.classList.remove("alarm");
        alarmVal.textContent = "Normal";
      }
    }

    // 2. Grafiği güncelle (X ekseninde sadece HH:MM:SS göster)
    sensorChart.data.labels = history.map((r) => r.created_at.slice(11, 19));
    sensorChart.data.datasets[0].data = history.map((r) => r.temperature);
    sensorChart.data.datasets[1].data = history.map((r) => r.humidity);
    sensorChart.update();
  } catch (err) {
    console.error("Veri çekme hatası:", err);
  }
}

// Sayfa açılınca hemen çek, sonra her 5 saniyede bir tekrarla
refreshDashboard();
setInterval(refreshDashboard, 5000);