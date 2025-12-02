document.addEventListener("DOMContentLoaded", () => {
    loadDashboard();
});

// ====================================================
// DASHBOARD ANA FONKSİYON
// ====================================================
async function loadDashboard() {
    try {
        const res = await fetch("http://127.0.0.1:8000/api/summary");
        const data = await res.json();

        // ====================================
        // 1) EQUITY
        // ====================================
        document.getElementById("equity_text").innerText =
            `Toplam Varlık: ${data.equity} USDT  (%${data.equity_change_pct})`;

        // ====================================
        // 2) COIN CARDS
        // ====================================
        const cardsBox = document.getElementById("cards_box");
        cardsBox.innerHTML = "";

        data.cards.forEach(c => {
            cardsBox.innerHTML += `
                <div class="card">
                    <h3>${c.name}</h3>
                    <p class="price">${c.price.toFixed(2)}</p>
                    <p class="${c.change_pct > 0 ? 'green' : 'red'}">
                        ${c.change_pct.toFixed(2)}%
                    </p>
                </div>
            `;
        });

        // ====================================
        // 3) MAIN BTC CHART
        // ====================================
        drawMainChart(data.chart.labels, data.chart.prices);

        // ====================================
        // 4) STRONG BUYS TABLE
        // ====================================
        const strongBox = document.getElementById("strong_table");
        strongBox.innerHTML = "";

        if (data.strong_buys.length === 0) {
            strongBox.innerHTML = `
                <tr><td colspan="2">Güçlü sinyal bulunamadı</td></tr>
            `;
        } else {
            data.strong_buys.forEach(sym => {
                strongBox.innerHTML += `
                    <tr>
                        <td>${sym}</td>
                        <td>⭐ BUY</td>
                    </tr>
                `;
            });
        }

        // ====================================
        // 5) NEWS
        // ====================================
        const newsBox = document.getElementById("news_box");
        newsBox.innerHTML = "";

        data.news.forEach(n => {
            newsBox.innerHTML += `
                <div class="news-item">
                    <h4>${n.title}</h4>
                    <p>${n.content}</p>
                </div>
            `;
        });

        // ====================================
        // 6) AI COMMENT (şimdilik demo)
        // ====================================
        document.getElementById("ai_comment_box").innerText =
            "AI yorum fonksiyonu aktif fakat bu ekrana detaylı analiz eklemedik.";

        // ====================================
        // 7) AI SIGNAL (şimdilik demo)
        // ====================================
        document.getElementById("ai_signal_box").innerText =
            "AI sinyal modülü aktif – yakında burada gözükecek.";

    } catch (err) {
        console.error("Dashboard yükleme hatası:", err);
    }
}

// ====================================================
// CHART
// ====================================================
let chart;

function drawMainChart(labels, prices) {
    const ctx = document.getElementById("mainChart");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [{
                label: "BTC/USDT",
                data: prices,
                borderColor: "#4CAF50",
                borderWidth: 2,
                tension: 0.25
            }]
        }
    });
}
