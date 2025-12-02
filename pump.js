const API = "http://127.0.0.1:8000";

async function loadPump() {
    const res = await fetch(`${API}/api/signals`);
    const data = await res.json();

    const t = document.getElementById("pump_table");
    t.innerHTML = "";

    data.pumps.forEach(p => {
        t.innerHTML += `
            <tr>
                <td>${p.symbol}</td>
                <td style="color:#4eff7a;">${p.change.toFixed(2)}%</td>
            </tr>
        `;
    });
}

loadPump();
setInterval(loadPump, 5000); // 5sn'de bir güncelle
