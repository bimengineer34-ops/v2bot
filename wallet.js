const API = "http://127.0.0.1:8000";

async function loadWallet() {
    const res = await fetch(`${API}/api/wallet`);
    const data = await res.json();

    document.getElementById("wallet_balance").innerText = data.equity + "$";

    const t = document.getElementById("positions_table");
    t.innerHTML = "";

    data.positions.forEach(p => {
        const pnlClass = p.pnl >= 0 ? "pos" : "neg";
        t.innerHTML += `
            <tr>
                <td>${p.symbol}</td>
                <td>${p.side}</td>
                <td>${p.size}</td>
                <td class="${pnlClass}">${p.pnl}$</td>
            </tr>
        `;
    });
}

loadWallet();
