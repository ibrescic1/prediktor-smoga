const izbor = document.getElementById("stanica");
const lista = document.getElementById("lista");
let grafik = null;
let tacnost = null;


function nacrtaj(prognoza) {
    if (grafik) grafik.destroy();
    grafik = new Chart(document.getElementById("grafik"), {
        type: "line",
        data: {
            labels: prognoza.map(red => red.vrijeme),
            datasets: [{
                label: "PM2.5 (µg/m³)",
                data: prognoza.map(red => red.pm25),
                borderColor: "#2a78d6",
                backgroundColor: "#2a78d6",
                borderWidth: 2,
                pointRadius: 0,
                pointHoverRadius: 5,
            }],
        },
        options: {
            maintainAspectRatio: false,
            interaction: { mode: "index", intersect: false },
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false }, ticks: { maxTicksLimit: 8, maxRotation: 0, autoSkipPadding: 16 } },
                y: { beginAtZero: true, title: { display: true, text: "PM2.5 (µg/m³)" } },
            },
        },
    });
}

async function prikazi() {
    lista.innerHTML = "<li>Učitavam...</li>";
    const odgovor = await fetch("/prognoza/" + izbor.value);
    const podaci = await odgovor.json();
    nacrtaj(podaci.prognoza);

    lista.innerHTML = "";
    for (const red of podaci.prognoza) {
        const stavka = document.createElement("li");
        stavka.textContent = red.vrijeme + " → " + red.pm25 + " µg/m³";
        lista.appendChild(stavka);
    }
}


async function ucitajTacnost() {
    const odgovor = await fetch("/tacnost");
    tacnost = await odgovor.json();
    prikaziTacnost();
    prikaziCams();
}

function prikaziTacnost() {
    if (!tacnost) return;
    const s = tacnost.po_stanici[izbor.value] || {};
    const z = s.zadnje;
    if (!z) {
        document.getElementById("primjer").textContent = "";
        document.getElementById("tacnost").textContent = "Za ovu stanicu još nema dovoljno provjerenih prognoza.";
        return;
    }
    document.getElementById("primjer").textContent =
        "Za " + z.vrijeme + " predvidio je " + z.predvidio + ", a bilo je " + z.bilo + " µg/m³ (prognoza 6 sati ranije).";
    document.getElementById("tacnost").textContent =
        "Za ovu stanicu model u prosjeku griješi " + s.model + " µg/m³, a prosta prognoza \"ostaje kao sada\" " +
        s.ostaje_kao_sada + " µg/m³. Za sve stanice zajedno: " + tacnost.model + " prema " +
        tacnost.ostaje_kao_sada + " (" + tacnost.broj_prognoza + " provjerenih prognoza).";
}

function prikaziCams() {
    const tijelo = document.getElementById("cams");
    for (const red of tacnost.cams.po_satima) {
        const tr = document.createElement("tr");
        for (const tekst of [red.sati, red.model.toFixed(1), red.cams.toFixed(1)]) {
            const td = document.createElement("td");
            td.textContent = tekst;
            tr.appendChild(td);
        }
        tijelo.appendChild(tr);
    }
}

izbor.addEventListener("change", prikazi);
izbor.addEventListener("change", prikaziTacnost);
prikazi();
ucitajTacnost();
