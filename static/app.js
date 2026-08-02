const API = "/api";

async function getJSON(path) {
  const res = await fetch(path);
  if (!res.ok) throw new Error(`${path} -> ${res.status}`);
  return res.json();
}

function correlationColor(value) {
  // -1 -> red, 0 -> white, 1 -> green
  const t = (value + 1) / 2;
  const r = t < 0.5 ? 255 : Math.round(255 - (t - 0.5) * 2 * 255 * 0.5);
  const g = t > 0.5 ? 255 : Math.round(255 - (0.5 - t) * 2 * 255 * 0.5);
  const b = 240;
  return `rgb(${r},${g},${b})`;
}

let histChart, scatterChart;

async function renderSummary() {
  const summary = await getJSON(`${API}/summary`);
  const tbody = document.querySelector("#summary-table tbody");
  tbody.innerHTML = "";
  for (const [name, stat] of Object.entries(summary.features)) {
    const tr = document.createElement("tr");
    tr.innerHTML = `<td>${name}</td><td>${stat.mean}</td><td>${stat.std}</td><td>${stat.min}</td><td>${stat.median}</td><td>${stat.max}</td>`;
    tbody.appendChild(tr);
  }
}

async function renderCorrelation() {
  const corr = await getJSON(`${API}/correlation`);
  const table = document.getElementById("corr-table");
  table.innerHTML = "";
  const header = document.createElement("tr");
  header.appendChild(document.createElement("th"));
  corr.features.forEach((f) => {
    const th = document.createElement("th");
    th.textContent = f;
    header.appendChild(th);
  });
  table.appendChild(header);

  corr.matrix.forEach((row, i) => {
    const tr = document.createElement("tr");
    const rowLabel = document.createElement("td");
    rowLabel.textContent = corr.features[i];
    rowLabel.style.textAlign = "left";
    rowLabel.style.fontWeight = "500";
    tr.appendChild(rowLabel);
    row.forEach((value) => {
      const td = document.createElement("td");
      td.textContent = value.toFixed(2);
      td.style.background = correlationColor(value);
      tr.appendChild(td);
    });
    table.appendChild(tr);
  });
}

async function renderHistogram(feature) {
  const data = await getJSON(`${API}/histogram?feature=${feature}&bins=20`);
  const labels = data.bin_edges.slice(0, -1).map((e, i) => `${e.toFixed(1)}–${data.bin_edges[i + 1].toFixed(1)}`);
  if (histChart) histChart.destroy();
  histChart = new Chart(document.getElementById("hist-chart"), {
    type: "bar",
    data: { labels, datasets: [{ label: feature, data: data.counts, backgroundColor: "#2f5233" }] },
    options: { plugins: { legend: { display: false } }, scales: { x: { ticks: { maxRotation: 60, minRotation: 60 } } } },
  });
}

async function renderScatter(x, y) {
  const data = await getJSON(`${API}/scatter?x=${x}&y=${y}&sample=500`);
  if (scatterChart) scatterChart.destroy();
  scatterChart = new Chart(document.getElementById("scatter-chart"), {
    type: "scatter",
    data: {
      datasets: [
        {
          label: `${y} vs. ${x}`,
          data: data.points,
          backgroundColor: "rgba(47, 82, 51, 0.5)",
          pointRadius: 2,
        },
      ],
    },
    options: {
      scales: {
        x: { title: { display: true, text: x } },
        y: { title: { display: true, text: y } },
      },
    },
  });
}

async function init() {
  const features = await getJSON(`${API}/features`);

  const histSelect = document.getElementById("hist-feature");
  const scatterX = document.getElementById("scatter-x");
  const scatterY = document.getElementById("scatter-y");

  features.forEach((f) => {
    histSelect.appendChild(new Option(f, f));
    scatterX.appendChild(new Option(f, f));
    scatterY.appendChild(new Option(f, f));
  });

  histSelect.value = "MedHouseVal";
  scatterX.value = "MedInc";
  scatterY.value = "MedHouseVal";

  await renderSummary();
  await renderCorrelation();
  await renderHistogram(histSelect.value);
  await renderScatter(scatterX.value, scatterY.value);

  histSelect.addEventListener("change", () => renderHistogram(histSelect.value));
  scatterX.addEventListener("change", () => renderScatter(scatterX.value, scatterY.value));
  scatterY.addEventListener("change", () => renderScatter(scatterX.value, scatterY.value));
}

init();
