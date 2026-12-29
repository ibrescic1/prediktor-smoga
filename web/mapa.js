const STANICE = {
    visoko: ["Visoko", 43.9900, 18.1800, "right"],
    kakanj: ["Kakanj", 44.1240, 18.1150, "top"],
    vogosca: ["Vogošća", 43.9000, 18.3420, "left"],
    bjelave: ["Bjelave", 43.8675, 18.4231, "right"],
    otoka: ["Otoka", 43.8484, 18.3637, "bottom"],
    ilidza: ["Ilidža", 43.8301, 18.3111, "left"],
};

function boja(pm25) {
    if (pm25 <= 5) return "#50f0e6";
    if (pm25 <= 15) return "#50ccaa";
    if (pm25 <= 50) return "#f0e641";
    if (pm25 <= 90) return "#ff5050";
    if (pm25 <= 140) return "#960032";
    return "#7d2181";
}

async function oboji(krug, naziv, ime) {
    const odgovor = await fetch("/prognoza/" + naziv);
    const podaci = await odgovor.json();
    const pm25 = podaci.prognoza[0].pm25;
    const sat = podaci.prognoza[0].vrijeme.split(" ")[1];
    krug.setStyle({ fillColor: boja(pm25) });
    krug.setTooltipContent(ime + ": " + pm25 + "<br>u " + sat);
}

const mapa = L.map("mapa");

L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 18,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
}).addTo(mapa);

const tacke = [];
for (const naziv in STANICE) {
    const [ime, sirina, duzina, strana] = STANICE[naziv];
    tacke.push([sirina, duzina]);

const krug = L.circleMarker([sirina, duzina], { radius: 12, color: "#333", weight: 2, fillColor: "#ccc", fillOpacity: 0.9 });    
krug.bindTooltip(ime, { permanent: true, direction: strana });
    krug.on("click", () => {
        izbor.value = naziv;
        izbor.dispatchEvent(new Event("change"));
    });
    krug.addTo(mapa);
    oboji(krug, naziv, ime);
}

mapa.fitBounds(tacke, { padding: [40, 40] });