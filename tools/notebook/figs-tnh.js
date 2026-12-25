// Hand-drawn figures for the GS Tamil Nadu History & Culture notebook (shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const PI = Math.PI, cos = Math.cos, sin = Math.sin;
  const FILL = { blue: "#dbe6fb", red: "#fdecec", green: "#d9f3ea", orange: "#ffe7c2", purple: "#efe1fa", yellow: "#fff4c2", grey: "#eeeeee" };
  function box(g, x, y, w, h, label, c = "blue", size = 13, fill) { g.rect(x, y, w, h, c, { fill: fill || FILL[c] || "#fff", fillStyle: "solid", roughness: .6 }); String(label).split("\n").forEach((t, i, a) => g.text(x + w / 2, y + h / 2 + 5 + (i - (a.length - 1) / 2) * (size + 3), t, c, size, "middle", "700")); return g; }
  function chain(g, items, y, w, h, gap, x0, size = 12) { items.forEach(([t, c], i) => { const x = x0 + i * (w + gap); box(g, x, y, w, h, t, c, size); if (i < items.length - 1) g.arrow(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2, "grey"); }); }

  NB.add({
    tncover() { const g = mk(440, 130);
      // temple gopuram
      const cx = 70; [[0, 70], [18, 58], [34, 46], [50, 34], [64, 22]].forEach(([dy, hw], i) => g.rect(cx - hw, 108 - dy - 16, hw * 2, 16, "orange", { fill: i % 2 ? "#ffe7c2" : "#fff4c2", fillStyle: "solid", roughness: .5 }));
      g.poly([[cx - 22, 28], [cx + 22, 28], [cx, 8]], "red", { fill: "#fdecec", fillStyle: "solid" }); g.rect(cx - 10, 92, 20, 16, "red");
      // palm leaf (olai) with Tamil letters
      g.rect(150, 40, 150, 44, "green", { fill: "#fff4c2", fillStyle: "solid", roughness: .8 }); g.circle(166, 62, 8, "green"); g.circle(284, 62, 8, "green");
      g.text(225, 58, "அ ஆ இ ஈ", "green", 15, "middle", "700"); g.text(225, 76, "olai · Kural", "purple", 11, "middle", "700");
      // flame of freedom
      g.line(370, 110, 370, 60, "black", { strokeWidth: 3 }); g.poly([[370, 60], [356, 40], [366, 44], [370, 20], [376, 44], [386, 40]], "red", { fill: "#ffe7c2", fillStyle: "solid" });
      g.text(370, 126, "freedom", "red", 12, "middle", "700"); g.text(70, 126, "heritage", "orange", 12, "middle", "700"); g.text(225, 110, "Sangam → today", "blue", 12, "middle", "700");
      return g.svg; },

    tnsites() { const g = mk(450, 200);
      // rough outline of Tamil Nadu
      g.poly([[150, 12], [250, 16], [300, 40], [312, 90], [296, 132], [262, 170], [222, 192], [196, 180], [168, 140], [130, 108], [104, 70], [120, 30]], "blue", { fill: "#eef4ff", fillStyle: "solid", roughness: 1 });
      const L = [[262, 30, "Pallavaram", "purple", 1], [282, 66, "Arikamedu", "orange", 1], [278, 112, "Puhar", "blue", 1], [214, 176, "Adichanallur", "red", 1], [150, 72, "Kodumanal", "green", 0], [168, 96, "Karur (coins)", "orange", 0]];
      L.forEach(([x, y, t, c, r]) => { g.dot(x, y, c); const lx = r ? 322 : 86; g.dash(r ? x + 6 : x - 6, y, r ? lx - 4 : lx + 4, y, c); g.text(lx, y + 4, t, c, 12, r ? "start" : "end", "700"); });
      g.dot(228, 132, "red"); g.text(220, 136, "Keezhadi", "red", 12, "end", "700");
      g.text(8, 150, "Vaigai → Keezhadi", "red", 10, "start", "700"); g.text(8, 166, "Thamirabarani → Adichanallur", "red", 10, "start", "700"); g.text(8, 182, "Noyyal → Kodumanal", "green", 10, "start", "700");
      g.text(8, 14, "(sketch, not to scale)", "grey", 10, "start");
      return g.svg; },

    tntinai() { const g = mk(450, 170);
      const T = [["Kurinji", "hills", "Seyon", "green"], ["Mullai", "forest", "Mayon", "blue"], ["Marutham", "farmland", "Vendhan", "orange"], ["Neithal", "sea", "Varunan", "purple"], ["Palai", "dry land", "Kotravai", "red"]];
      T.forEach(([n, l, d, c], i) => { const x = 48 + i * 88; g.circle(x, 62, 72, c, { fill: FILL[c], fillStyle: "solid" }); g.text(x, 58, n, c, 13, "middle", "700"); g.text(x, 76, l, c, 11, "middle");
        g.arrow(x, 100, x, 118, "grey"); g.text(x, 136, d, c, 13, "middle", "700"); });
      g.text(225, 164, "Ainthinai — land → deity (Akam poetry)", "black", 12, "middle", "700");
      return g.svg; },

    tnbooks() { const g = mk(450, 168);
      box(g, 150, 8, 150, 30, "Sangam literature", "blue", 13);
      g.arrow(190, 40, 80, 62, "grey"); g.arrow(225, 40, 225, 62, "grey"); g.arrow(260, 40, 370, 62, "grey");
      box(g, 10, 64, 140, 46, "Melkanakku 18\n8 + 10", "green", 12); box(g, 160, 64, 130, 46, "Keezhkanakku 18\nethics · Kural", "orange", 12); box(g, 300, 64, 140, 46, "Grammar\nTholkappiyam", "purple", 12);
      g.text(45, 130, "Ettuthokai 8", "green", 11, "middle", "700"); g.text(118, 130, "Pathuppattu 10", "green", 11, "middle", "700");
      g.text(225, 130, "Kural · Naladiyar", "orange", 11, "middle", "700"); g.text(370, 130, "3 adhikarams · 27 iyals", "purple", 11, "middle", "700");
      g.text(225, 160, "then: twin epics — Silappathikaram & Manimekalai", "red", 12, "middle", "700");
      return g.svg; },

    tnkural() { const g = mk(450, 176);
      const P = [["Aram", 38, "green"], ["Porul", 70, "blue"], ["Inbam", 25, "red"]];
      let x = 20; const W = 410 / 133;
      P.forEach(([n, k, c]) => { const w = k * W; box(g, x, 30, w, 50, n + "\n" + k, c, 13); g.text(x + w / 2, 100, (k * 10) + " kurals", c, 12, "middle", "700"); x += w; });
      g.text(225, 18, "133 adhikarams × 10 = 1330 kurals", "black", 13, "middle", "700");
      g.text(225, 130, "two lines · seven cheers (4 + 3)", "purple", 12, "middle", "700");
      g.text(225, 152, "no god · no caste · no country named → for all humanity", "orange", 12, "middle", "700");
      g.text(225, 170, "Ulaga Podhumarai", "red", 13, "middle", "700");
      return g.svg; },

    tntemple() { const g = mk(450, 170);
      // Pallava rock-cut ratha
      g.rect(40, 80, 110, 60, "orange", { fill: "#ffe7c2", fillStyle: "solid" }); g.poly([[40, 80], [95, 40], [150, 80]], "orange", { fill: "#fff4c2", fillStyle: "solid" });
      g.rect(80, 104, 30, 36, "orange"); g.text(95, 158, "Pallava: rock-cut", "orange", 12, "middle", "700");
      // Chola vimana
      const cx = 330; [[0, 56], [18, 48], [36, 40], [54, 32], [72, 24], [90, 16]].forEach(([dy, hw], i) => g.rect(cx - hw, 140 - dy - 18, hw * 2, 18, "blue", { fill: i % 2 ? "#dbe6fb" : "#eef4ff", fillStyle: "solid", roughness: .5 }));
      g.circle(cx, 40, 22, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(cx, 158, "Chola: tall vimana", "blue", 12, "middle", "700");
      g.text(225, 30, "Thanjavur ≈ 66 m", "red", 12, "middle", "700"); g.arrow(270, 32, 308, 40, "red");
      g.text(225, 100, "vs", "black", 16, "middle", "700");
      return g.svg; },

    tnbhakti() { const g = mk(450, 160);
      box(g, 10, 12, 200, 40, "Saiva · 63 Nayanmars", "orange", 13); box(g, 240, 12, 200, 40, "Vaishnava · 12 Azhwars", "blue", 13);
      g.arrow(110, 54, 110, 78, "grey"); g.arrow(340, 54, 340, 78, "grey");
      box(g, 10, 80, 200, 44, "12 Thirumurai\nNambiyandar Nambi", "orange", 12); box(g, 240, 80, 200, 44, "4000 Divya Prabandham\nNathamuni", "blue", 12);
      g.text(110, 146, "Appar · Sambandar · Sundarar", "orange", 11, "middle", "700"); g.text(340, 146, "Nammazhvar · Andal · Thirumangai", "blue", 11, "middle", "700");
      return g.svg; },

    tnpen() { const g = mk(450, 150);
      const L = [["Sangam", "green"], ["Epics", "orange"], ["Bhakti", "blue"], ["Kambar", "purple"], ["Bharathi", "red"], ["Short story", "green"], ["Jnanpith", "orange"]];
      g.line(20, 70, 430, 70, "black", { strokeWidth: 2 });
      L.forEach(([t, c], i) => { const x = 40 + i * 62; g.circle(x, 70, 20, c, { fill: FILL[c], fillStyle: "solid" }); g.text(x, i % 2 ? 108 : 42, t, c, 11, "middle", "700"); });
      g.text(40, 136, "c. 300 BCE", "black", 11, "middle"); g.text(412, 136, "today", "black", 11, "middle");
      g.text(225, 136, "Tamil writing never stopped", "red", 12, "middle", "700");
      return g.svg; },

    tnrevolt() { const g = mk(450, 160);
      g.line(14, 80, 436, 80, "black", { strokeWidth: 2 });
      const E = [["1755", "Puli Thevar", "green"], ["1780", "Velu Nachiyar", "purple"], ["1799", "Kattabomman", "red"], ["1801", "Marudhu", "orange"], ["1805", "Chinnamalai", "blue"], ["1806", "Vellore", "red"]];
      E.forEach(([y, t, c], i) => { const x = 40 + i * 74; g.dot(x, 80, c); g.text(x, 62, y, c, 13, "middle", "700"); g.text(x, i % 2 ? 128 : 106, t, c, 11, "middle", "700"); });
      g.text(225, 22, "Before 1857 — the south rose first", "black", 13, "middle", "700");
      g.text(225, 154, "Kayathar · Tiruppathur · Sankagiri · Vellore fort", "grey", 11, "middle");
      return g.svg; },

    tnfree() { const g = mk(450, 150);
      g.text(225, 16, "Rajaji's salt march · April 1930", "red", 13, "middle", "700");
      chain(g, [["Trichy", "blue"], ["Thanjavur", "green"], ["Kumbakonam", "orange"], ["Thiruthurai-\npoondi", "purple"], ["Vedaranyam", "red"]], 36, 76, 44, 10, 12, 11);
      g.text(50, 104, "13 April", "blue", 11, "middle", "700"); g.text(392, 104, "30 April", "red", 11, "middle", "700");
      g.text(225, 128, "1852 Native Assn · 1906 VOC ship · 1911 Ashe · 1927 Neill statue", "purple", 11, "middle", "700");
      g.text(225, 146, "\"Kaththi indri raththam indri\" — Namakkal Kavignar", "green", 11, "middle", "700");
      return g.svg; },

    tnwomen() { const g = mk(450, 150);
      const W = [["Velu Nachiyar", "battle 1780", "purple"], ["Rukmini L.", "salt march", "red"], ["Muthulakshmi", "1st woman MLC", "blue"], ["Anjalai Ammal", "Neill statue", "orange"]];
      W.forEach(([n, f, c], i) => { const x = 58 + i * 112; g.circle(x, 52, 64, c, { fill: FILL[c], fillStyle: "solid" }); g.circle(x, 40, 18, c); g.line(x - 16, 70, x + 16, 70, c, { strokeWidth: 2 });
        g.text(x, 108, n, c, 12, "middle", "700"); g.text(x, 126, f, "black", 11, "middle"); });
      g.text(225, 146, "courage · sacrifice · reform", "red", 12, "middle", "700");
      return g.svg; },

    tnreform() { const g = mk(450, 150);
      const R = [["Vallalar", "hunger", "orange"], ["Vaikundar", "equality", "green"], ["Iyothee\nThassar", "Tamizhan", "blue"], ["Rettaimalai", "Adi Dravida", "purple"], ["M.C. Rajah", "MLC 1920", "red"]];
      R.forEach(([n, f, c], i) => { box(g, 8 + i * 88, 24, 82, 52, n, c, 12); g.text(49 + i * 88, 98, f, c, 11, "middle", "700"); });
      g.arrow(30, 118, 420, 118, "red", { strokeWidth: 2 }); g.text(225, 142, "dignity for all → Justice Party & Self-Respect", "red", 12, "middle", "700");
      return g.svg; },

    tnjustice() { const g = mk(450, 160);
      g.text(225, 16, "South Indian Liberal Federation · 1916", "blue", 13, "middle", "700");
      ["T.M. Nair", "Theagaraya Chetty", "C. Natesan"].forEach((t, i) => box(g, 14 + i * 146, 28, 132, 32, t, "green", 12));
      g.arrow(225, 62, 225, 80, "grey");
      chain(g, [["Justice\n(English)", "orange"], ["Dravidan\n(Tamil)", "orange"], ["Andhra\nPrakasika", "orange"]], 82, 110, 40, 30, 20, 11);
      g.text(225, 146, "1920 Subbarayalu → Panagal → 1944 Dravidar Kazhagam", "red", 12, "middle", "700");
      return g.svg; },

    tnperiyar() { const g = mk(450, 150);
      g.line(14, 70, 436, 70, "black", { strokeWidth: 2 });
      const P = [["1924", "Vaikom", "orange"], ["1925", "Kudi Arasu", "red"], ["1929", "Chengalpattu", "green"], ["1932", "Erode Plan", "blue"], ["1938", "'Periyar'", "purple"], ["1944", "DK", "red"], ["1971", "Salem", "green"]];
      P.forEach(([y, t, c], i) => { const x = 34 + i * 64; g.dot(x, 70, c); g.text(x, 52, y, c, 13, "middle", "700"); g.text(x, i % 2 ? 112 : 94, t, c, 11, "middle", "700"); });
      g.text(225, 140, "reason · self-respect · equality · women's rights", "red", 12, "middle", "700");
      return g.svg; },

    tnanna() { const g = mk(450, 150);
      box(g, 10, 20, 130, 44, "DMK\n17 Sep 1949", "red", 12);
      g.arrow(142, 42, 160, 42, "grey"); box(g, 162, 20, 126, 44, "CM\n6 Mar 1967", "blue", 12);
      g.arrow(290, 42, 308, 42, "grey"); box(g, 310, 20, 130, 44, "Tamil Nadu\n14 Jan 1969", "green", 12);
      g.text(100, 96, "self-respect marriages", "orange", 12, "middle", "700"); g.text(330, 96, "two-language policy (1968)", "purple", 12, "middle", "700");
      g.text(225, 132, "Kadamai · Kanniyam · Kattupadu", "red", 13, "middle", "700");
      return g.svg; },

    tnfs() { const g = mk(440, 70);
      ["1330", "1916", "1925", "1949", "1969", "1806", "1852", "2004"].forEach((s, i) => { const c = ["green", "blue", "red", "orange", "purple", "red", "blue", "green"][i]; g.circle(30 + i * 54, 35, 46, c, { fill: "#fff", fillStyle: "solid" }); g.text(30 + i * 54, 40, s, c, 12, "middle", "700"); });
      return g.svg; }
  });
})();
