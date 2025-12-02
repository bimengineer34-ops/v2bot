// DASHBOARD LOADER
document.addEventListener("DOMContentLoaded", () => {
    loadSummary();
});

// -------------------------------------------------------
// SUMMARY DATA LOAD
// -------------------------------------------------------
async function loadSummary() {
    try {
        const res = await fetch("http://127.0.0.1:8000/api/summary");
        const data = await res.json();

        // -------------------------------
        // WALLET AREA
        // -------------------------------
        document.getElementById("equity_value").innerText = data.equity.toFixed(2) + " USDT";
        document.getElementById("equity_change").innerText = data.equity_change_pct + "%";

        // -------------------------------
        // CARDS (Coin List)
        // -------------------------------
        const cardsDiv = document.getElementById("coin_cards");
        cardsDiv.innerHTML = "";

        data.cards.forEach(c => {
            cardsDiv.innerHTML += `
                <div class="coin-card">
                    <h3>${c.name}</h3>
                    <p class="price">${c.price.toFixed(2)}</p>
                    <p class="chg ${c.change_pct >= 0 ? "up" : "down"}">
                        ${c.change_pct.toFixed(2)}%
                    </p>
                </div>
            `;
        });

        // -------------------------------
        // STRONG BUY SIGNALS
        // -------------------------------
        const strongDiv = document.getElementById("strong_signals");
        strongDiv.innerHTML = "";

        if (data.strong_buys.length === 0) {
            strongDiv.innerHTML = "<p>Strong Buy sinyali yok</p>";
        } else {
            data.strong_buys.forEach(s => {
                strongDiv.innerHTML += `<p class="strong-item">⭐ ${s}</p>`;
            });
        }

        // -------------------------------
        // NEWS AREA
        // -------------------------------
        const newsUL = document.getElementById("news_list");
        newsUL.innerHTML = "";
        
        data.news.forEach(n => {
            newsUL.innerHTML += `
                <li class="news-item">
                    <h4>${n.title}</h4>
                    <p>${n.content}</p>
                </li>
            `;
        });

        // -------------------------------
        // CHART AREA
        // -------------------------------
        drawChart(data.chart.labels, data.chart.prices);

    } catch (err) {
        console.error("SUMMARY ERROR:", err);
    }
}


// -------------------------------------------------------
// CHART USING CHART.JS
// -------------------------------------------------------
let chart;

function drawChart(labels, prices) {

    const ctx = document.getElementById("btc_chart");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [{
                label: "BTC/USDT",
                data: prices,
                borderWidth: 2,
                borderColor: "#4CAF50",
                tension: 0.25
            }]
        },
        options: {
            responsive: true,
        }
    });
}
