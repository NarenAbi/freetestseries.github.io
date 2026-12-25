// Hand-drawn figures for the GS Economy & Tamil Nadu Development notebook (shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const PI = Math.PI, cos = Math.cos, sin = Math.sin;
  const col = (c) => INK[c] || c;
  const FILL = { blue: "#dbe6fb", red: "#fdecec", green: "#d9f3ea", orange: "#ffe7c2", purple: "#efe1fa", yellow: "#fff4c2", grey: "#eeeeee" };
  function box(g, x, y, w, h, label, c = "blue", size = 13, fill) { g.rect(x, y, w, h, c, { fill: fill || FILL[c] || "#fff", fillStyle: "solid", roughness: .6 }); String(label).split("\n").forEach((t, i, a) => g.text(x + w / 2, y + h / 2 + 5 + (i - (a.length - 1) / 2) * (size + 3), t, c, size, "middle", "700")); return g; }
  function wedge(g, cx, cy, r, a0, a1, c) { const pts = [[cx, cy]]; for (let k = 0; k <= 24; k++) { const a = a0 + (a1 - a0) * k / 24; pts.push([cx + r * cos(a), cy + r * sin(a)]); } g.poly(pts, c, { fill: FILL[c], fillStyle: "solid", roughness: .4 }); }
  function pie(g, cx, cy, r, parts) { let a = -PI / 2; parts.forEach(([v, c, t]) => { const b = a + v / 100 * 2 * PI; wedge(g, cx, cy, r, a, b, c); const m = (a + b) / 2; if (t) g.text(cx + r * .62 * cos(m), cy + r * .62 * sin(m) + 4, t, c, 12, "middle", "700"); a = b; }); }

  NB.add({
    ecocover() { const g = mk(440, 130);
      // rupee coin
      g.circle(60, 62, 96, "orange", { fill: "#ffe7c2", fillStyle: "solid" }); g.circle(60, 62, 76, "orange"); g.text(60, 76, "₹", "orange", 40, "middle", "700");
      // rising bars
      [30, 46, 60, 80].forEach((h, i) => box(g, 135 + i * 30, 110 - h, 22, h, "", ["green", "blue", "purple", "red"][i], 10));
      g.arrow(130, 98, 262, 26, "red", { strokeWidth: 2 }); g.text(196, 125, "GDP ↑", "red", 13, "middle", "700");
      // TN gear + leaf
      g.circle(350, 58, 92, "green", { fill: "#d9f3ea", fillStyle: "solid" }); for (let k = 0; k < 8; k++) { const a = k * PI / 4; g.line(350 + 46 * cos(a), 58 + 46 * sin(a), 350 + 56 * cos(a), 58 + 56 * sin(a), "green", { strokeWidth: 4 }); }
      g.text(350, 54, "Tamil", "green", 14, "middle", "700"); g.text(350, 72, "Nadu", "green", 14, "middle", "700"); g.text(350, 124, "welfare + growth", "purple", 12, "middle", "700");
      return g.svg; },

    ecosector() { const g = mk(450, 172);
      g.text(110, 18, "Share of workers", "blue", 13, "middle", "700"); pie(g, 110, 88, 62, [[45, "green", "Agri 45%"], [25, "orange", "Ind 25%"], [30, "blue", "Serv 30%"]]);
      g.text(340, 18, "Share of GDP", "blue", 13, "middle", "700"); pie(g, 340, 88, 62, [[18, "green", "18%"], [27, "orange", "27%"], [55, "blue", "55%"]]);
      g.text(225, 168, "farming: most jobs · services: biggest share of income (approx.)", "purple", 11, "middle", "700");
      return g.svg; },

    ecoplans() { const g = mk(450, 150);
      g.line(14, 70, 436, 70, "black", { strokeWidth: 2 });
      const P = [["1", "Agri", "green"], ["2", "Industry", "orange"], ["3", "Self-rel.", "blue"], ["4", "Stability", "purple"], ["5", "Garibi\nHatao", "red"], ["6", "Poverty", "green"], ["7", "Food·Work", "orange"], ["8", "HRD", "blue"], ["9", "Justice", "purple"], ["10", "8% GDP", "red"], ["11", "Inclusive", "green"], ["12", "Sustain.", "orange"]];
      P.forEach(([n, t, c], i) => { const x = 30 + i * 35.5; g.circle(x, 70, 24, c, { fill: FILL[c], fillStyle: "solid" }); g.text(x, 75, n, c, 12, "middle", "700"); t.split("\n").forEach((s, k) => g.text(x, (i % 2 ? 108 : 40) + k * 12 - (i % 2 ? 0 : 12), s, c, 10, "middle", "700")); });
      g.text(30, 136, "1951", "black", 11, "middle"); g.text(420, 136, "2017", "black", 11, "middle"); g.text(225, 140, "then NITI Aayog · 1 Jan 2015", "red", 12, "middle", "700");
      return g.svg; },

    ecobudget() { const g = mk(450, 150);
      box(g, 10, 14, 130, 34, "Revenue receipts", "green", 12); box(g, 10, 60, 130, 34, "Capital receipts", "blue", 12);
      g.arrow(142, 31, 180, 55, "grey"); g.arrow(142, 77, 180, 62, "grey"); box(g, 182, 40, 100, 36, "Total receipts", "purple", 12);
      g.arrow(284, 58, 312, 58, "grey"); box(g, 314, 40, 126, 36, "Total expenditure", "red", 12);
      g.text(75, 116, "tax + non-tax", "green", 11, "middle"); g.text(225, 116, "borrowing = fiscal deficit", "red", 13, "middle", "700");
      g.text(225, 140, "① revenue → ② capital → ③ total receipts → ④ expenditure", "black", 11, "middle", "700");
      return g.svg; },

    ecorbi() { const g = mk(450, 176);
      g.circle(80, 80, 120, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.text(80, 74, "RBI", "blue", 22, "middle", "700"); g.text(80, 96, "1935", "red", 14, "middle", "700");
      const T = [["Repo", "red"], ["CRR", "orange"], ["SLR", "green"], ["OMO", "purple"], ["Bank rate", "blue"]];
      T.forEach(([t, c], i) => { const y = 20 + i * 28; g.arrow(142, 80, 210, y + 6, c); box(g, 212, y - 8, 90, 26, t, c, 12); });
      g.text(380, 44, "raise them", "red", 13, "middle", "700"); g.text(380, 62, "→ inflation ↓", "red", 13, "middle", "700");
      g.text(380, 104, "cut them", "green", 13, "middle", "700"); g.text(380, 122, "→ growth ↑", "green", 13, "middle", "700");
      g.text(225, 172, "target: CPI 4 % (2 – 6 %)", "purple", 12, "middle", "700");
      return g.svg; },

    ecogst() { const g = mk(450, 160);
      box(g, 20, 20, 120, 46, "Tamil Nadu\nseller", "green", 12); box(g, 20, 100, 120, 46, "Tamil Nadu\nbuyer", "green", 12);
      g.arrow(80, 68, 80, 98, "green", { strokeWidth: 2 }); g.text(84, 88, "CGST + SGST", "green", 11, "start", "700");
      box(g, 300, 100, 130, 46, "Kerala\nbuyer", "orange", 12); g.arrow(142, 40, 300, 118, "red", { strokeWidth: 2 }); g.text(258, 66, "IGST", "red", 16, "middle", "700");
      g.text(258, 84, "(Integrated)", "red", 11, "middle"); box(g, 300, 16, 130, 40, "GST Council\nArt 279A", "purple", 12);
      g.text(225, 158, "1 July 2017 · 101st Amendment", "blue", 12, "middle", "700");
      return g.svg; },

    ecoagri() { const g = mk(450, 160);
      const R = [["Green", "grains", "green"], ["White", "milk", "grey"], ["Blue", "fish", "blue"], ["Yellow", "oilseeds", "orange"], ["Silver", "eggs", "purple"], ["Golden fibre", "jute", "orange"], ["Pink", "onion·prawn", "red"], ["Golden", "fruits·honey", "orange"]];
      g.circle(225, 80, 54, "green", { fill: "#d9f3ea", fillStyle: "solid" }); g.text(225, 76, "Colour", "green", 12, "middle", "700"); g.text(225, 92, "revolutions", "green", 12, "middle", "700");
      R.forEach(([a, b, c], i) => { const t = i * 2 * PI / 8 - PI / 2, x = 225 + 160 * cos(t), y = 80 + 62 * sin(t); g.line(225 + 30 * cos(t), 80 + 27 * sin(t), x - 30 * cos(t), y - 14 * sin(t), "grey"); g.text(x, y - 2, a, c === "grey" ? "black" : c, 12, "middle", "700"); g.text(x, y + 12, b, "black", 11, "middle"); });
      return g.svg; },

    ecojob() { const g = mk(450, 130);
      g.line(14, 60, 436, 60, "black", { strokeWidth: 2 });
      const E = [[1976, "IRDP", "green"], [1979, "TRYSEM", "blue"], [1980, "NREP", "orange"], [1983, "RLEGP", "purple"], [1989, "JRY", "red"], [1999, "SGSY", "green"], [2001, "SGRY", "blue"], [2006, "MGNREGA", "red"], [2011, "NRLM", "purple"]];
      E.forEach(([y, t, c], i) => { const x = 30 + i * 49; g.dot(x, 60, c); g.text(x, i % 2 ? 92 : 36, t, c, 11, "middle", "700"); g.text(x, i % 2 ? 106 : 22, String(y), "black", 10, "middle"); });
      g.text(225, 126, "MGNREGA: 100 days of guaranteed work per rural household", "red", 11, "middle", "700");
      return g.svg; },

    ecopop() { const g = mk(450, 160);
      g.axes(40, 125, 180, 110, "", "");
      [["India", 943, "blue"], ["TN", 996, "green"], ["Kerala", 1084, "purple"], ["Haryana", 879, "red"]].forEach(([n, v, c], i) => { const h = (v - 800) * .35; box(g, 55 + i * 42, 125 - h, 30, h, "", c, 10); g.text(70 + i * 42, 120 - h, String(v), c, 11, "middle", "700"); g.text(70 + i * 42, 140, n, c, 10, "middle", "700"); });
      g.text(130, 158, "sex ratio 2011 (F per 1000 M)", "black", 11, "middle", "700");
      g.text(340, 30, "Malthus", "red", 15, "middle", "700"); g.text(340, 56, "population: 1, 2, 4, 8 …", "red", 12, "middle", "700"); g.text(340, 78, "food: 1, 2, 3, 4 …", "green", 12, "middle", "700");
      g.text(340, 112, "NPP 2000 → stable by 2045", "purple", 12, "middle", "700"); g.text(340, 132, "TFR 2.1 = replacement", "blue", 12, "middle", "700");
      return g.svg; },

    ecohdi() { const g = mk(450, 150);
      const D = [["Health", "life expectancy", "red", 90], ["Education", "years of schooling", "blue", 225], ["Income", "GNI per capita", "green", 360]];
      D.forEach(([a, b, c, x]) => { g.circle(x, 58, 82, c, { fill: FILL[c], fillStyle: "solid" }); g.text(x, 56, a, c, 15, "middle", "700"); g.text(x, 74, b, "black", 10, "middle"); });
      g.line(132, 58, 183, 58, "grey"); g.line(267, 58, 318, 58, "grey");
      g.text(225, 122, "HDI · UNDP 1990 · Mahbub ul Haq & Amartya Sen", "purple", 13, "middle", "700"); g.text(225, 142, "Tamil Nadu HDI uses the UNDP model", "green", 12, "middle", "700");
      return g.svg; },

    ecores() { const g = mk(450, 160);
      pie(g, 110, 82, 70, [[30, "blue", "BC 30"], [20, "orange", "MBC 20"], [18, "purple", "SC 18"], [1, "red", ""], [31, "grey", "open 31"]]);
      g.text(170, 20, "ST 1", "red", 11, "start", "700");
      g.text(320, 40, "69 %", "red", 34, "middle", "700"); g.text(320, 68, "Tamil Nadu reservation", "black", 12, "middle", "700");
      g.text(320, 96, "76th Amendment, 1994", "blue", 12, "middle", "700"); g.text(320, 114, "→ Ninth Schedule", "blue", 12, "middle", "700");
      g.text(320, 142, "BC 26.5 + BCM 3.5 = 30", "green", 11, "middle", "700");
      return g.svg; },

    ecoschemes() { const g = mk(450, 150);
      g.line(14, 75, 436, 75, "black", { strokeWidth: 2 });
      const S = [["1956", "mid-day\nmeal", "green"], ["1962", "old age\npension", "blue"], ["1982", "noon\nmeal", "orange"], ["1992", "cradle\nbaby", "red"], ["2012", "CMCHIS", "purple"], ["2013", "Amma\nUnavagam", "green"], ["2022", "breakfast", "orange"], ["2023", "₹1,000\nwomen", "red"]];
      S.forEach(([y, t, c], i) => { const x = 36 + i * 54; g.circle(x, 75, 18, c, { fill: FILL[c], fillStyle: "solid" }); const up = i % 2 === 0; g.text(x, up ? 54 : 104, y, c, 12, "middle", "700"); t.split("\n").forEach((s, k) => g.text(x, (up ? 22 : 122) + k * 13, s, "black", 10, "middle")); });
      return g.svg; },

    ecotn() { const g = mk(450, 160);
      // rough outline of Tamil Nadu
      g.poly([[70, 12], [118, 18], [150, 30], [160, 62], [168, 98], [150, 124], [122, 146], [98, 156], [84, 138], [60, 112], [42, 84], [48, 52], [58, 30]], "green", { fill: "#d9f3ea", fillStyle: "hachure", hachureGap: 7, roughness: .8 });
      g.dot(152, 32, "red"); g.text(176, 34, "Chennai — autos, IT", "red", 11, "start", "700");
      g.dot(62, 78, "blue"); g.text(14, 72, "Coimbatore", "blue", 10, "start", "700");
      g.dot(118, 140, "orange"); g.text(178, 144, "Kamuthi solar · Kudankulam", "orange", 11, "start", "700");
      g.dot(92, 154, "purple"); g.text(178, 124, "Muppandal wind (Kanyakumari)", "purple", 11, "start", "700");
      g.dot(128, 64, "black"); g.text(178, 64, "Neyveli lignite", "black", 11, "start", "700");
      g.text(178, 92, "coast ~1,076 km · NE monsoon", "blue", 11, "start", "700");
      return g.svg; },

    ecofs() { const g = mk(440, 70);
      ["₹", "1950", "RBI", "280", "GST", "69%", "HDI", "TN"].forEach((s, i) => { const c = ["orange", "blue", "red", "green", "purple", "red", "blue", "green"][i]; g.circle(30 + i * 54, 35, 44, c, { fill: "#fff", fillStyle: "solid" }); g.text(30 + i * 54, 40, s, c, 12, "middle", "700"); });
      return g.svg; }
  });
})();
