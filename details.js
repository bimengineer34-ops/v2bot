const urlParams = new URLSearchParams(window.location.search);
const symbol = urlParams.get("symbol") || "BTCUSDT";

document.addEventListener("DOMContentLoaded", () => {
    loadCoinDetails(symbol);
});

async function loadCoinDetails(symbol) {
    try {
        const r = await fetch(`http://127.0.0.1:8000/api/details/${symbol}`);
        const data = await r.json();

        document.getElementById("coinTitle").innerText = data.symbol;
        drawChart(data.chart.labels, data.chart.prices);

        // ====================================
        // 1) AI SİNYAL KUTUSU
        // ====================================
        const signalBox = document.getElementById("ai_signal_box");
        signalBox.innerHTML = `
            <div style="font-size:24px; font-weight:bold;">
                ${data.signal.signal}
            </div>
            <p style="color:#aaa;">${data.signal.reason}</p>
            <p>RSI: ${data.signal.rsi.toFixed(2)} | MACD: ${data.signal.macd.toFixed(3)} | ADX: ${data.signal.adx.toFixed(2)}</p>
        `;

        // ====================================
        // 2) ÇOKLU ZAMAN DİLİMİ (MULTI-TF)
        // ====================================
        const multiTfBox = document.getElementById("tf_box");
        let multiTfHtml = "<table>";
        multiTfHtml += "<tr><th>TF</th><th>RSI</th><th>MACD</th><th>SİNYAL</th></tr>";

        for (const [tf, indicators] of Object.entries(data.multi_tf)) {
            // Basit bir sinyal yorumu
            const trend = indicators.macd > indicators.signal ? "🟢 BULL" : "🔴 BEAR";
            multiTfHtml += `
                <tr>
                    <td>${tf.replace('KLINE_INTERVAL_', '')}</td>
                    <td>${indicators.rsi.toFixed(2)}</td>
                    <td>${indicators.macd.toFixed(3)}</td>
                    <td>${trend}</td>
                </tr>
            `;
        }
        multiTfHtml += "</table>";
        multiTfBox.innerHTML = multiTfHtml;


        // ====================================
        // 3) DETAYLI AI ANALİZ
        // ====================================
        const aiAnalysisBox = document.getElementById("ai_comment_box");
        aiAnalysisBox.innerHTML = `<pre style="white-space:pre-wrap; font-family:inherit;">${data.detailed_ai_text}</pre>`;

        // ====================================
        // 4) FİYAT LİSTESİ (Sadece son 10)
        // ====================================
        const pricesTable = document.getElementById("prices_table");
        pricesTable.innerHTML = "";
        
        for (let i = data.chart.labels.length - 1; i >= data.chart.labels.length - 10; i--) {
             pricesTable.innerHTML += `
                <tr>
                    <td>${data.chart.labels[i]}</td>
                    <td>${data.chart.prices[i].toFixed(2)}</td>
                </tr>
            `;
        }


    } catch (err) {
        console.error("Detay yükleme hatası:", err);
        document.getElementById("coinTitle").innerText = `${symbol} (HATA)`;
        document.getElementById("ai_comment_box").innerText = "Veri yüklenemedi. Backend'i (Python) kontrol edin.";
    }
}


// --- CHART FUNCTON (details.js'e eklendi) ---
let chart;

function drawChart(labels, prices) {

    const ctx = document.getElementById("detailChart");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [{
                label: symbol + "/USDT",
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