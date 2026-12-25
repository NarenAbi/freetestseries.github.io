// Hand-drawn figures for the GS Geography of India & General Science notebook (shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const FILL = { blue: "#dbe6fb", red: "#fdecec", green: "#d9f3ea", orange: "#ffe7c2", purple: "#efe1fa", yellow: "#fff4c2", grey: "#eeeeee" };
  const CC = ["blue", "green", "orange", "purple", "red"];
  function box(g, x, y, w, h, label, c = "blue", size = 13) { g.rect(x, y, w, h, c, { fill: FILL[c] || "#fff", fillStyle: "solid", roughness: .6 }); String(label).split("\n").forEach((t, i, a) => g.text(x + w / 2, y + h / 2 + 5 + (i - (a.length - 1) / 2) * (size + 3), t, c, size, "middle", "700")); return g; }
  function chain(g, items, y, w, h, gap, x0, size = 12) { items.forEach(([t, c], i) => { const x = x0 + i * (w + gap); box(g, x, y, w, h, t, c, size); if (i < items.length - 1) g.arrow(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2, "grey"); }); }
  function bubbles(g, items, y, r, title, foot, fs = 11) {
    const n = items.length, step = 420 / n;
    items.forEach(([t, c], i) => { const x = 15 + step / 2 + i * step; g.circle(x, y, r * 2, c, { fill: FILL[c], fillStyle: "solid" }); String(t).split("\n").forEach((s, k, a) => g.text(x, y + 4 + (k - (a.length - 1) / 2) * 14, s, c, fs, "middle", "700")); });
    if (title) g.text(225, 18, title, "black", 13, "middle", "700");
    if (foot) g.text(225, y + r + 26, foot, "red", 12, "middle", "700");
  }
  // rough India outline (scaled into a box at ox,oy, size s)
  const IND = [[40, 8], [56, 4], [66, 14], [62, 24], [74, 30], [96, 32], [110, 26], [118, 34], [104, 44], [96, 42], [90, 50], [80, 50], [74, 60], [64, 74], [56, 96], [50, 104], [44, 96], [38, 76], [30, 64], [16, 58], [8, 50], [16, 42], [26, 40], [30, 28], [36, 18]];
  function india(g, ox, oy, s, c = "blue") { g.poly(IND.map(([x, y]) => [ox + x * s, oy + y * s]), c, { fill: "#eef4ff", fillStyle: "solid", roughness: 1 }); }

  NB.add({
    gecover() { const g = mk(440, 130);
      india(g, 20, 6, 1.1);
      g.dash(20, 6 + 57 * 1.1 * 0 + 40, 150, 46, "red"); g.text(150, 42, "23½° N", "red", 10, "end", "700");
      // atom
      g.circle(240, 64, 22, "purple", { fill: "#efe1fa", fillStyle: "solid" }); g.circle(240, 64, 96, "purple"); g.circle(240, 64, 70, "orange"); g.dot(288, 64, "blue"); g.dot(214, 40, "green");
      g.text(240, 126, "atom", "purple", 11, "middle", "700");
      // leaf + flask
      g.poly([[330, 100], [350, 40], [400, 30], [390, 80]], "green", { fill: "#d9f3ea", fillStyle: "solid" }); g.line(330, 100, 395, 34, "green");
      g.text(368, 122, "life · matter", "green", 11, "middle", "700");
      return g.svg; },

    geloc() { const g = mk(450, 180);
      india(g, 90, 8, 1.45);
      g.dash(70, 66, 300, 66, "red"); g.text(306, 70, "Tropic of Cancer 23½° N", "red", 11, "start", "700");
      g.dash(90 + 62 * 1.45, 8, 90 + 62 * 1.45, 168, "purple"); g.text(90 + 62 * 1.45 + 4, 176, "82°30′ E", "purple", 11, "start", "700");
      g.text(20, 30, "8°4′–37°6′ N", "blue", 11, "start", "700"); g.text(20, 46, "68°7′–97°25′ E", "blue", 11, "start", "700");
      g.text(306, 110, "Arabian Sea ← · → Bay of Bengal", "green", 10, "start", "700"); g.text(306, 130, "7th by area", "orange", 11, "start", "700"); g.text(306, 148, "2.4% of world land", "orange", 11, "start", "700");
      return g.svg; },

    geriver() { const g = mk(450, 170);
      g.text(225, 18, "Two river systems", "black", 13, "middle", "700");
      box(g, 20, 30, 190, 60, "Himalayan\nperennial · snow-fed\nIndus · Ganga · Brahmaputra", "blue", 11);
      box(g, 240, 30, 190, 60, "Peninsular\nseasonal · rain-fed\nGodavari · Krishna · Kaveri", "orange", 11);
      g.line(60, 120, 110, 140, "blue", { strokeWidth: 2 }); g.line(160, 120, 110, 140, "blue", { strokeWidth: 2 }); g.text(60, 115, "Bhagirathi", "blue", 10, "middle"); g.text(160, 115, "Alaknanda", "blue", 10, "middle"); g.dot(110, 140, "red"); g.text(110, 158, "Devprayag → Ganga", "red", 11, "middle", "700");
      g.arrow(380, 120, 290, 140, "orange"); g.text(335, 115, "Narmada · Tapti", "orange", 11, "middle", "700"); g.text(335, 158, "west-flowing, rift valleys", "orange", 10, "middle");
      return g.svg; },

    gemon() { const g = mk(450, 170);
      india(g, 150, 8, 1.3);
      g.arrow(60, 160, 170, 110, "blue", { strokeWidth: 2.5 }); g.arrow(300, 170, 250, 110, "blue", { strokeWidth: 2.5 }); g.text(40, 150, "SW monsoon", "blue", 11, "start", "700"); g.text(30, 166, "June–Sept · 75%", "blue", 10, "start");
      g.arrow(380, 40, 250, 120, "red", { strokeWidth: 2.5 }); g.text(320, 30, "NE monsoon Oct–Dec", "red", 11, "start", "700"); g.text(340, 46, "→ Tamil Nadu", "red", 10, "start");
      g.text(30, 40, "Mawsynram — wettest", "green", 10, "start", "700"); g.text(30, 56, "W. Rajasthan — driest", "orange", 10, "start", "700");
      return g.svg; },

    gefor() { const g = mk(450, 160);
      const F = [["Evergreen\n>200 cm", "green", 60], ["Deciduous\n70–200", "orange", 50], ["Thorn\n<70 cm", "red", 34], ["Mangrove\ndelta", "blue", 40], ["Montane\nhills", "purple", 46]];
      F.forEach(([t, c, h], i) => { const x = 50 + i * 86; g.line(x, 120, x, 120 - h, "grey", { strokeWidth: 3 }); g.circle(x, 120 - h - 16, 40, c, { fill: FILL[c], fillStyle: "solid" }); String(t).split("\n").forEach((s, k) => g.text(x, 138 + k * 13, s, c, 11, "middle", "700")); });
      g.text(225, 18, "rain decides the forest", "black", 13, "middle", "700");
      return g.svg; },

    gesoil() { const g = mk(450, 160);
      const L = [["Topsoil · humus", "green", 26], ["Subsoil", "orange", 30], ["Weathered rock", "purple", 30], ["Bedrock", "grey", 26]];
      let y = 14; L.forEach(([t, c, h]) => { box(g, 30, y, 170, h, t, c, 11); y += h + 2; });
      g.text(320, 30, "Alluvial — most widespread", "blue", 11, "middle", "700"); g.text(320, 52, "Black (regur) — cotton", "black", 11, "middle", "700"); g.text(320, 74, "Red — iron oxide", "red", 11, "middle", "700"); g.text(320, 96, "Laterite — leached", "orange", 11, "middle", "700"); g.text(320, 118, "Arid — desert", "purple", 11, "middle", "700");
      g.text(225, 150, "Kharif June–Oct · Rabi Oct–Apr · Zaid Mar–June", "green", 11, "middle", "700");
      return g.svg; },

    gemin() { const g = mk(450, 150); bubbles(g, [["Coal\nJharia", "grey"], ["Iron\nBaba-\nbudan", "red"], ["Gold\nKolar", "orange"], ["Lignite\nNeyveli", "purple"], ["Wind\nMup-\npandal", "green"], ["Atom\nKudan-\nkulam", "blue"]], 70, 33, "Minerals & energy", "coal = the major energy source", 10); return g.svg; },

    gepop() { const g = mk(450, 160);
      g.text(225, 18, "Census 2011", "black", 13, "middle", "700");
      const B = [["121 cr", "people", "blue", 90], ["382", "per km²", "green", 70], ["943", "sex ratio", "red", 80], ["74%", "literacy", "orange", 75]];
      B.forEach(([v, l, c, h], i) => { const x = 50 + i * 100; g.rect(x, 130 - h, 60, h, c, { fill: FILL[c], fillStyle: "solid" }); g.text(x + 30, 124 - h, v, c, 13, "middle", "700"); g.text(x + 30, 148, l, c, 11, "middle", "700"); });
      return g.svg; },

    getrans() { const g = mk(450, 150); bubbles(g, [["Roads\nGQ", "orange"], ["Rail\n1853", "red"], ["NW-1\nGanga", "blue"], ["13 major\nports", "green"], ["Air\n1932", "purple"]], 68, 34, "Lifelines of India", "Southern Rly — Chennai · Central — Mumbai"); return g.svg; },

    getn() { const g = mk(450, 170);
      g.poly([[150, 16], [210, 10], [250, 30], [246, 70], [236, 110], [214, 146], [196, 162], [180, 150], [172, 118], [150, 96], [136, 70], [140, 40]], "orange", { fill: "#fff4c2", fillStyle: "solid", roughness: 1.1 });
      g.text(150, 62, "Nilgiris", "green", 10, "end", "700"); g.dot(148, 58, "green");
      g.text(256, 40, "Chennai", "blue", 10, "start", "700"); g.dot(248, 36, "blue"); g.text(250, 92, "Kaveri delta", "blue", 10, "start", "700");
      g.text(206, 166, "Kanyakumari", "red", 10, "start", "700");
      g.text(310, 60, "coast 906.9 km", "orange", 12, "start", "700"); g.text(310, 82, "NE monsoon Oct–Dec", "red", 12, "start", "700"); g.text(310, 104, "7 agro-climatic zones", "green", 12, "start", "700"); g.text(310, 126, "38 districts", "purple", 12, "start", "700");
      return g.svg; },

    gedis() { const g = mk(450, 150);
      chain(g, [["Mitigation", "blue"], ["Preparedness", "green"], ["Response", "red"], ["Recovery", "orange"]], 40, 90, 40, 20, 15, 12);
      g.text(225, 18, "Disaster management cycle", "black", 13, "middle", "700");
      g.text(225, 108, "DM Act 2005 · NDMA headed by the Prime Minister", "purple", 12, "middle", "700");
      g.text(225, 132, "Kyoto 1997 · Paris 2015 · net zero 2070", "green", 12, "middle", "700");
      return g.svg; },

    scsolar() { const g = mk(450, 130);
      g.circle(30, 64, 60, "orange", { fill: "#ffe7c2", fillStyle: "solid" }); g.text(30, 68, "Sun", "orange", 12, "middle", "700");
      const P = [["Me", 8], ["V", 12], ["E", 12], ["Ma", 10], ["J", 30], ["S", 26], ["U", 18], ["N", 18]];
      let x = 80; P.forEach(([n, d], i) => { const c = CC[i % 5]; g.circle(x + d / 2, 64, d, c, { fill: FILL[c], fillStyle: "solid" }); g.text(x + d / 2, 100, n, c, 11, "middle", "700"); x += d + 30; });
      g.text(225, 18, "Mercury → Neptune · Ceres in the asteroid belt", "purple", 11, "middle", "700");
      g.text(225, 122, "Ptolemy: geocentric · Copernicus: heliocentric", "blue", 11, "middle", "700");
      return g.svg; },

    scmech() { const g = mk(450, 150);
      box(g, 20, 30, 130, 50, "1st law\ninertia", "blue", 12); box(g, 160, 30, 130, 50, "2nd law\nF = ma", "green", 12); box(g, 300, 30, 130, 50, "3rd law\naction = reaction", "red", 12);
      g.text(85, 102, "seat belts", "blue", 11, "middle", "700"); g.text(225, 102, "impulse = F × t", "green", 11, "middle", "700"); g.text(365, 102, "rockets", "red", 11, "middle", "700");
      g.text(225, 136, "mass stays M on any planet · weight = mg changes", "purple", 12, "middle", "700");
      return g.svg; },

    sclight() { const g = mk(450, 150);
      g.poly([[120, 120], [180, 20], [240, 120]], "blue", { fill: "#eef4ff", fillStyle: "solid" });
      g.arrow(30, 90, 150, 76, "black", { strokeWidth: 2 }); g.text(30, 82, "white", "black", 11, "start", "700");
      ["red", "orange", "yellow", "green", "blue", "purple"].forEach((c, i) => g.line(212, 80, 330, 54 + i * 12, c === "yellow" ? "orange" : c, { strokeWidth: 2 }));
      g.text(340, 58, "red bends least", "red", 11, "start", "700"); g.text(340, 120, "violet bends most", "purple", 11, "start", "700");
      g.text(225, 142, "VIBGYOR · sky blue = scattering (Raman)", "blue", 11, "middle", "700");
      return g.svg; },

    scelec() { const g = mk(450, 150);
      g.rect(60, 30, 200, 90, "black", { roughness: .8 }); g.line(52, 66, 68, 66, "black", { strokeWidth: 2 }); g.line(55, 82, 65, 82, "black", { strokeWidth: 2 }); g.text(40, 78, "V", "red", 13, "end", "700");
      g.rect(140, 22, 50, 16, "orange", { fill: "#ffe7c2", fillStyle: "solid" }); g.text(165, 16, "R", "orange", 13, "middle", "700");
      g.arrow(260, 80, 260, 110, "blue"); g.text(268, 100, "I", "blue", 13, "start", "700");
      box(g, 300, 30, 130, 34, "V = I R", "red", 14); box(g, 300, 76, 130, 34, "P = V I", "green", 14);
      g.text(225, 142, "12 A at 120 V → 10 Ω · 5 Ω on 10 V → 2 A, 20 W", "purple", 11, "middle", "700");
      return g.svg; },

    scnuc() { const g = mk(450, 150);
      g.circle(70, 70, 50, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(70, 74, "U-235", "red", 11, "middle", "700");
      g.arrow(10, 70, 42, 70, "blue"); g.text(14, 62, "n", "blue", 11, "start", "700");
      g.arrow(98, 60, 150, 36, "grey"); g.arrow(98, 80, 150, 104, "grey");
      g.circle(170, 32, 34, "orange", { fill: "#ffe7c2", fillStyle: "solid" }); g.circle(170, 108, 34, "green", { fill: "#d9f3ea", fillStyle: "solid" });
      g.text(230, 74, "+ energy (E = mc²)", "purple", 12, "start", "700");
      g.text(225, 138, "fission · moderator · cadmium control rods", "blue", 12, "middle", "700");
      return g.svg; },

    scchem() { const g = mk(450, 140);
      g.line(30, 60, 420, 60, "black", { strokeWidth: 2 });
      for (let i = 0; i <= 14; i++) { const x = 30 + i * 27.8; g.line(x, 54, x, 66, "black"); g.text(x, 84, String(i), i < 7 ? "red" : i > 7 ? "blue" : "green", 11, "middle", "700"); }
      g.text(100, 40, "acid · blue litmus → red", "red", 12, "middle", "700"); g.text(225, 40, "neutral 7", "green", 12, "middle", "700"); g.text(350, 40, "base · red → blue", "blue", 12, "middle", "700");
      g.text(225, 116, "acid + base → salt + water", "purple", 13, "middle", "700");
      return g.svg; },

    scpetro() { const g = mk(450, 170);
      g.rect(40, 14, 70, 150, "grey", { fill: "#f5f5f5", fillStyle: "solid" });
      const F = [["LPG", "blue"], ["Petrol", "green"], ["Kerosene (jet)", "orange"], ["Diesel", "purple"], ["Lubricants · wax", "red"], ["Bitumen", "grey"]];
      F.forEach(([t, c], i) => { const y = 30 + i * 24; g.line(110, y, 150, y, c, { strokeWidth: 2 }); g.text(156, y + 4, t, c, 11, "start", "700"); });
      g.text(75, 100, "crude", "grey", 11, "middle", "700");
      g.text(350, 50, "fractional", "blue", 12, "middle", "700"); g.text(350, 66, "distillation", "blue", 12, "middle", "700");
      g.text(350, 110, "NPK · urea 46% N", "green", 12, "middle", "700"); g.text(350, 132, "Bordeaux = fungicide", "red", 12, "middle", "700");
      return g.svg; },

    sccell() { const g = mk(450, 160);
      g.circle(130, 80, 220, "green", { fill: "#f2fbf6", fillStyle: "solid" });
      g.circle(130, 80, 60, "purple", { fill: "#efe1fa", fillStyle: "solid" }); g.text(130, 84, "nucleus", "purple", 11, "middle", "700");
      g.circle(64, 60, 34, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(64, 34, "mitochondria", "red", 10, "middle", "700");
      g.circle(190, 112, 30, "green", { fill: "#d9f3ea", fillStyle: "solid" }); g.text(200, 146, "chloroplast", "green", 10, "middle", "700");
      g.dot(96, 118, "blue"); g.dot(170, 50, "blue"); g.text(150, 36, "ribosomes", "blue", 10, "start", "700");
      g.text(320, 50, "Monera · Protista", "blue", 12, "middle", "700"); g.text(320, 72, "Fungi · Plantae", "green", 12, "middle", "700"); g.text(320, 94, "Animalia", "orange", 12, "middle", "700"); g.text(320, 120, "Whittaker 1969", "purple", 11, "middle", "700");
      return g.svg; },

    scdna() { const g = mk(450, 160);
      for (let i = 0; i <= 12; i++) { const y = 12 + i * 11, a = i * 0.7, x1 = 90 + 40 * Math.sin(a), x2 = 90 - 40 * Math.sin(a); g.line(x1, y, x2, y, CC[i % 5], { strokeWidth: 1.5 }); g.dot(x1, y, "blue"); g.dot(x2, y, "red"); }
      g.text(90, 156, "Watson & Crick 1953", "purple", 11, "middle", "700");
      box(g, 200, 20, 220, 30, "Tall (TT) × dwarf (tt)", "green", 12); g.arrow(310, 52, 310, 66, "grey");
      box(g, 200, 68, 220, 30, "F1: all tall (Tt)", "orange", 12); g.arrow(310, 100, 310, 114, "grey");
      box(g, 200, 116, 220, 30, "F2: 3 tall : 1 dwarf", "red", 12);
      return g.svg; },

    scbody() { const g = mk(450, 160);
      // heart
      g.poly([[90, 60], [70, 40], [50, 50], [50, 76], [90, 120], [130, 76], [130, 50], [110, 40]], "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(90, 86, "4 chambers", "red", 11, "middle", "700");
      g.text(90, 146, "pulmonary artery = deoxygenated", "red", 10, "middle", "700");
      const V = [["A", "night blindness"], ["B1", "beriberi"], ["C", "scurvy"], ["D", "rickets"], ["K", "no clotting"]];
      V.forEach(([v, d], i) => { const y = 24 + i * 26, c = CC[i % 5]; g.circle(240, y, 24, c, { fill: FILL[c], fillStyle: "solid" }); g.text(240, y + 4, v, c, 11, "middle", "700"); g.text(262, y + 4, d, c, 11, "start", "700"); });
      return g.svg; },

    scdis() { const g = mk(450, 150); bubbles(g, [["Bacteria\nTB, cholera", "blue"], ["Virus\nAIDS, polio", "red"], ["Protozoa\nmalaria", "green"], ["Fungi\nringworm", "orange"], ["Worms\nfilaria", "purple"]], 66, 36, "Germs and diseases", "ELISA → HIV · Widal → typhoid · Mantoux → TB"); return g.svg; },

    sceco() { const g = mk(450, 150);
      chain(g, [["Grass", "green"], ["Grasshopper", "orange"], ["Frog", "blue"], ["Snake", "purple"], ["Eagle", "red"]], 40, 70, 34, 18, 10, 11);
      g.text(225, 18, "Food chain", "black", 13, "middle", "700");
      g.text(225, 104, "only 10% energy passes up each level (Lindeman)", "purple", 12, "middle", "700");
      g.text(225, 130, "Red Data Book — IUCN · hotspot: Western Ghats", "green", 11, "middle", "700");
      return g.svg; },

    gefs() { const g = mk(440, 70);
      ["82°30′", "906.9", "943", "1972", "V = IR", "pH 7", "46%", "ELISA"].forEach((s, i) => { const c = ["purple", "orange", "red", "green", "blue", "green", "orange", "red"][i]; g.circle(30 + i * 54, 35, 48, c, { fill: "#fff", fillStyle: "solid" }); g.text(30 + i * 54, 40, s, c, 10, "middle", "700"); });
      return g.svg; }
  });
})();
