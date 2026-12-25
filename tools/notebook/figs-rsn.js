// Hand-drawn figures for the GS Reasoning notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const PI = Math.PI, cos = Math.cos, sin = Math.sin;
  const col = (c) => INK[c] || c;
  function ell(g, x, y, w, h, c = "black", e) { g.svg.appendChild(g.rc.ellipse(x, y, w, h, Object.assign({ stroke: col(c), strokeWidth: 1.6, roughness: .7, seed: 13 }, e || {}))); return g; }
  function box(g, x, y, w, h, label, c = "blue", size = 13, fill = "#fff") { g.rect(x, y, w, h, c, { fill, fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 5, label, c, size, "middle", "700"); return g; }
  function dieFace(g, x, y, s, n, c = "blue") {
    g.rect(x, y, s, s, c, { fill: "#fff", fillStyle: "solid", roughness: .5 });
    const P = { 1: [[.5, .5]], 2: [[.25, .25], [.75, .75]], 3: [[.25, .25], [.5, .5], [.75, .75]], 4: [[.25, .25], [.75, .25], [.25, .75], [.75, .75]], 5: [[.25, .25], [.75, .25], [.5, .5], [.25, .75], [.75, .75]], 6: [[.25, .22], [.75, .22], [.25, .5], [.75, .5], [.25, .78], [.75, .78]] }[n];
    P.forEach(([a, b]) => g.svg.appendChild(g.rc.circle(x + a * s, y + b * s, s * .16, { stroke: col(c), fill: col(c), fillStyle: "solid", roughness: .2, seed: 5 })));
    return g;
  }

  NB.add({
    rscover() { const g = mk(440, 170);
      dieFace(g, 20, 30, 56, 5, "red"); dieFace(g, 56, 70, 56, 3, "blue");
      // compass
      g.circle(200, 75, 90, "green", { fill: "#d9f3ea", fillStyle: "solid" }); g.arrow(200, 75, 200, 38, "red", { strokeWidth: 2 }); g.line(200, 75, 200, 112, "black");
      g.text(200, 26, "N", "red", 14, "middle", "700"); g.text(252, 80, "E", "green", 13, "middle", "700"); g.text(148, 80, "W", "green", 13, "middle", "700"); g.text(200, 134, "S", "green", 13, "middle", "700");
      // clock
      g.circle(330, 75, 90, "purple", { fill: "#fff", fillStyle: "solid" }); for (let i = 0; i < 12; i++) { const a = i * PI / 6; g.line(330 + 38 * sin(a), 75 - 38 * cos(a), 330 + 44 * sin(a), 75 - 44 * cos(a), "purple"); }
      g.line(330, 75, 330, 40, "purple", { strokeWidth: 2.2 }); g.line(330, 75, 352, 88, "orange", { strokeWidth: 3 });
      g.text(220, 165, "2, 5, 10, 17, 26 …", "blue", 15, "middle", "700"); g.text(410, 150, "A=1", "red", 13, "middle", "700"); g.text(410, 166, "Z=26", "red", 13, "middle", "700");
      g.svg.setAttribute("width", 330); g.svg.setAttribute("height", 128); return g.svg; },

    rsseries() { const g = mk(450, 120);
      const t = [4, 5, 9, 18, 34, 59];
      t.forEach((v, i) => { const x = 40 + i * 72; box(g, x - 22, 14, 44, 30, i === 5 ? "?" : String(v), i === 5 ? "red" : "blue", 15, i === 5 ? "#fdecec" : "#fff"); });
      [1, 4, 9, 16, 25].forEach((d, i) => { const x = 76 + i * 72; g.line(x - 30, 48, x, 66, "grey"); g.line(x + 30, 48, x, 66, "grey"); g.text(x, 84, "+" + d, i === 4 ? "red" : "green", 14, "middle", "700"); });
      g.text(225, 110, "differences are squares 1, 4, 9, 16 → next +25 → 59", "purple", 13, "middle", "700");
      return g.svg; },

    rsalpha() { const g = mk(450, 110);
      const L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
      for (let i = 0; i < 26; i++) { const x = 8 + i * 16.8, ej = (i + 1) % 5 === 0;
        g.rect(x, 18, 16, 24, ej ? "red" : "blue", { fill: ej ? "#fdecec" : "#fff", fillStyle: "solid", roughness: .4 });
        g.text(x + 8, 35, L[i], ej ? "red" : "blue", 12, "middle", "700");
        if (ej || i === 0 || i === 25) g.text(x + 8, 58, String(i + 1), "red", 11, "middle", "700"); }
      g.text(225, 82, "E J O T Y = 5, 10, 15, 20, 25", "red", 14, "middle", "700");
      g.text(225, 102, "opposite pairs add to 27:  A–Z  B–Y  C–X  …  M–N", "green", 12, "middle", "700");
      return g.svg; },

    rscode() { const g = mk(450, 120);
      const w = "HOME", c = "IQPI";
      for (let i = 0; i < 4; i++) { const x = 70 + i * 90;
        box(g, x - 20, 12, 40, 30, w[i], "blue", 16); box(g, x - 20, 78, 40, 30, c[i], "green", 16, "#d9f3ea");
        g.arrow(x, 44, x, 76, "orange"); g.text(x + 22, 64, "+" + (i + 1), "orange", 13, "start", "700"); }
      return g.svg; },

    rsanalogy() { const g = mk(450, 70);
      box(g, 10, 18, 90, 30, "bee", "orange", 14, "#ffe7c2"); g.arrow(102, 33, 128, 33, "grey"); box(g, 130, 18, 80, 30, "hive", "orange", 14, "#ffe7c2");
      g.text(225, 40, "::", "black", 22, "middle", "700");
      box(g, 240, 18, 80, 30, "lion", "purple", 14, "#efe1fa"); g.arrow(322, 33, 348, 33, "grey"); box(g, 350, 18, 80, 30, "den", "purple", 14, "#efe1fa");
      g.text(225, 66, "same relation: lives in", "blue", 12, "middle", "700");
      return g.svg; },

    rsmath() { const g = mk(450, 100);
      g.text(225, 26, "23  −  6  ×  4  +  40", "blue", 18, "middle", "700");
      ["−→+", "×→÷", "+→×"].forEach((s, i) => g.text(125 + i * 100, 52, s, "orange", 13, "middle", "700"));
      g.text(225, 82, "23  +  6  ÷  4  ×  40  =  23 + 60  =  83", "green", 17, "middle", "700");
      return g.svg; },

    rsfamily() { const g = mk(450, 170);
      const M = (x, y, t, c = "blue") => { g.rect(x - 16, y - 14, 32, 28, c, { fill: "#dbe6fb", fillStyle: "solid", roughness: .5 }); g.text(x, y + 30, t, c, 12, "middle", "700"); };
      const F = (x, y, t, c = "red") => { g.circle(x, y, 30, c, { fill: "#fdecec", fillStyle: "solid", roughness: .5 }); g.text(x, y + 30, t, c, 12, "middle", "700"); };
      M(150, 28, "grandfather"); F(230, 28, "grandmother"); g.line(166, 26, 215, 26, "black"); g.line(166, 31, 215, 31, "black");
      g.line(190, 31, 190, 62, "black");
      M(190, 78, "father (only son)"); F(300, 78, "mother"); g.line(206, 76, 285, 76, "black"); g.line(206, 81, 285, 81, "black");
      g.line(245, 81, 245, 112, "black"); g.line(195, 112, 300, 112, "black"); g.line(195, 112, 195, 124, "black"); g.line(300, 112, 300, 124, "black");
      M(195, 138, "speaker"); F(300, 138, "sister");
      g.text(390, 40, "□ male", "blue", 12, "middle", "700"); g.text(390, 58, "○ female", "red", 12, "middle", "700"); g.text(390, 76, "= married", "black", 12, "middle"); g.text(390, 94, "| next generation", "black", 12, "middle");
      return g.svg; },

    rscompass() { const g = mk(450, 170);
      const cx = 110, cy = 85;
      [[0, "N"], [90, "E"], [180, "S"], [270, "W"]].forEach(([d, s]) => { const a = d * PI / 180; g.arrow(cx, cy, cx + 62 * sin(a), cy - 62 * cos(a), d === 0 ? "red" : "blue", { strokeWidth: 1.8 }); g.text(cx + 76 * sin(a), cy - 76 * cos(a) + 5, s, d === 0 ? "red" : "blue", 15, "middle", "700"); });
      [[45, "NE"], [135, "SE"], [225, "SW"], [315, "NW"]].forEach(([d, s]) => { const a = d * PI / 180; g.dash(cx, cy, cx + 44 * sin(a), cy - 44 * cos(a), "grey"); g.text(cx + 56 * sin(a), cy - 56 * cos(a) + 4, s, "grey", 11, "middle", "700"); });
      // path 4 E then 3 N
      g.arrow(260, 140, 400, 140, "green", { strokeWidth: 2 }); g.arrow(400, 140, 400, 40, "green", { strokeWidth: 2 }); g.dash(260, 140, 400, 40, "red");
      g.text(330, 160, "4 km E", "green", 12, "middle", "700"); g.text(436, 95, "3 km N", "green", 12, "middle", "700"); g.text(312, 82, "5 km", "red", 14, "middle", "700");
      g.dot(260, 140, "black"); g.text(252, 132, "start", "black", 11, "end");
      return g.svg; },

    rsrank() { const g = mk(450, 90);
      for (let i = 0; i < 23; i++) g.circle(18 + i * 18.5, 40, 14, i === 9 ? "red" : "blue", { fill: i === 9 ? "#f6b6b6" : "#fff", fillStyle: "solid", roughness: .3 });
      g.text(18 + 9 * 18.5, 18, "Priya", "red", 12, "middle", "700");
      g.text(100, 72, "10th from top →", "blue", 12, "middle", "700"); g.text(330, 72, "← 14th from bottom", "blue", 12, "middle", "700");
      g.text(225, 88, "10 + 14 − 1 = 23 students", "purple", 12, "middle", "700");
      return g.svg; },

    rsclock() { const g = mk(450, 150);
      const cx = 90, cy = 75, r = 60;
      g.circle(cx, cy, 2 * r, "purple", { fill: "#fff", fillStyle: "solid" });
      for (let i = 1; i <= 12; i++) { const a = i * PI / 6; g.text(cx + (r - 13) * sin(a), cy - (r - 13) * cos(a) + 4, String(i), "purple", 11, "middle", "700"); }
      const hA = (3 + 40 / 60) * PI / 6, mA = 40 * PI / 30;
      g.line(cx, cy, cx + 30 * sin(hA), cy - 30 * cos(hA), "orange", { strokeWidth: 3 }); g.line(cx, cy, cx + 46 * sin(mA), cy - 46 * cos(mA), "blue", { strokeWidth: 2.2 });
      g.text(cx, 148, "3:40 → |90 − 220| = 130°", "red", 12, "middle", "700");
      g.text(320, 30, "minute hand  6° / min", "blue", 14, "middle", "700"); g.text(320, 55, "hour hand  0.5° / min", "orange", 14, "middle", "700");
      g.text(320, 85, "angle = |30H − 5.5M|", "red", 16, "middle", "700"); g.text(320, 115, "mirror time = 11:60 − t", "green", 14, "middle", "700");
      return g.svg; },

    rsdice() { const g = mk(450, 150);
      const s = 34, x0 = 30, y0 = 8;
      [[1, 0, 2], [0, 1, 3], [1, 1, 1], [2, 1, 4], [1, 2, 5], [1, 3, 6]].forEach(([cx, cy, n]) => dieFace(g, x0 + cx * s, y0 + cy * s, s, n, "blue"));
      g.text(x0 + 1.5 * s, y0 + 4.4 * s, "net of a standard die", "blue", 11, "middle");
      g.text(300, 34, "opposite faces add to 7", "red", 15, "middle", "700");
      g.text(300, 60, "1 ↔ 6   ·   2 ↔ 5   ·   3 ↔ 4", "purple", 14, "middle", "700");
      g.text(300, 92, "in a row of 3 faces,", "green", 13, "middle", "700"); g.text(300, 110, "1st and 3rd are opposite", "green", 13, "middle", "700");
      g.text(300, 138, "faces seen together are never opposite", "orange", 12, "middle", "700");
      return g.svg; },

    rsmirror() { const g = mk(450, 120);
      g.text(110, 60, "BRAIN", "blue", 30, "middle", "700");
      g.dash(225, 12, 225, 100, "red"); g.text(225, 116, "mirror", "red", 12, "middle", "700");
      const t = document.createElementNS("http://www.w3.org/2000/svg", "text");
      t.setAttribute("x", -340); t.setAttribute("y", 60); t.setAttribute("transform", "scale(-1,1)"); t.setAttribute("text-anchor", "middle");
      t.setAttribute("font-size", 30); t.setAttribute("font-weight", 700); t.setAttribute("fill", col("green")); t.setAttribute("font-family", "Kalam, Yomogi, sans-serif"); t.textContent = "BRAIN"; g.svg.appendChild(t);
      g.text(110, 92, "real word", "blue", 12, "middle"); g.text(340, 92, "left ↔ right flipped", "green", 12, "middle");
      return g.svg; },

    rsvenn() { const g = mk(450, 178);
      ell(g, 120, 85, 210, 140, "purple", { fill: "#efe1fa", fillStyle: "solid" }); ell(g, 105, 95, 130, 90, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); ell(g, 95, 102, 60, 44, "red", { fill: "#fdecec", fillStyle: "solid" });
      g.text(95, 107, "cats", "red", 12, "middle", "700"); g.text(140, 82, "dogs", "blue", 12, "middle", "700"); g.text(120, 32, "birds", "purple", 12, "middle", "700");
      ell(g, 330, 85, 110, 90, "green"); ell(g, 390, 85, 110, 90, "orange");
      g.text(305, 89, "A", "green", 14, "middle", "700"); g.text(415, 89, "B", "orange", 14, "middle", "700"); g.text(360, 150, "Some A are B", "black", 12, "middle", "700");
      g.text(120, 174, "All cats are dogs, all dogs are birds", "black", 11, "middle");
      return g.svg; },

    rsfs() { const g = mk(440, 70);
      ["1,4,9", "ABC", "□○", "N E", "≥", "1↔6", "12", "A→B"].forEach((s, i) => { const c = ["blue", "red", "green", "orange", "purple", "blue", "red", "green"][i]; g.circle(30 + i * 54, 35, 44, c, { fill: "#fff", fillStyle: "solid" }); g.text(30 + i * 54, 40, s, c, 12, "middle", "700"); });
      return g.svg; }
  });
})();
