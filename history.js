document.addEventListener("DOMContentLoaded", loadHistory);

async function loadHistory() {
    const r = await fetch("http://127.0.0.1:8000/api/history");
    const data = await r.json();

    let ul = document.getElementById("history_list");
    ul.innerHTML = "";

    data.forEach(h => {
        ul.innerHTML += `
            <li>${h.time} — ${h.symbol} — ${h.type} — ${h.pnl}</li>
        `;
    });
}
