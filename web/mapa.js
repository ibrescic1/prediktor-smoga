const STANICE = {
    visoko: ["Visoko", 43.9900, 18.1800, "right"],
    vogosca: ["Vogošća", 43.9000, 18.3420, "top"],
    bjelave: ["Bjelave", 43.8675, 18.4231, "top"],
    otoka: ["Otoka", 43.8484, 18.3637, "bottom"],
    ilidza: ["Ilidža", 43.8301, 18.3111, "left"],
};

const mapa = L.map("mapa");

L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 18,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
}).addTo(mapa);

const tacke = [];
for (const naziv in STANICE) {
    const [ime, sirina, duzina, strana] = STANICE[naziv];
    tacke.push([sirina, duzina]);

    const krug = L.circleMarker([sirina, duzina], { radius: 10, color: "#2a78d6", fillOpacity: 0.7 });
    krug.bindTooltip(ime, { permanent: true, direction: strana });
    krug.on("click", () => {
        izbor.value = naziv;
        izbor.dispatchEvent(new Event("change"));
    });
    krug.addTo(mapa);
}

mapa.fitBounds(tacke, { padding: [40, 40] });