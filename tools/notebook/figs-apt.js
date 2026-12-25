// Hand-drawn figures for the GS Aptitude notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const PI = Math.PI, cos = Math.cos, sin = Math.sin;
  const col = (c) => INK[c] || c;
  function ell(g, x, y, w, h, c = "black", e) { g.svg.appendChild(g.rc.ellipse(x, y, w, h, Object.assign({ stroke: col(c), strokeWidth: 1.6, roughness: .7, seed: 11 }, e || {}))); return g; }
  function box(g, x, y, w, h, label, c = "blue", size = 13, fill = "#fff") { g.rect(x, y, w, h, c, { fill, fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 5, label, c, size, "middle", "700"); return g; }

  NB.add({
    apcover() { const g = mk(440, 130);
      g.circle(62, 58, 84, "blue", { fill: "#fff", fillStyle: "solid" });
      const pts = [[62, 58]]; for (let k = 0; k <= 30; k++) { const a = -PI / 2 + k / 30 * 1.5 * PI; pts.push([62 + 42 * cos(a), 58 + 42 * sin(a)]); }
      g.poly(pts, "blue", { fill: "#9db8ef", fillStyle: "hachure", hachureGap: 5, roughness: .4 });
      g.text(62, 122, "75 % = 3/4", "blue", 13, "middle", "700");
      [0, 1, 2].forEach((i) => box(g, 150 + i * 28, 28, 28, 22, "", "green", 12, "#d9f3ea")); [0, 1, 2, 3, 4].forEach((i) => box(g, 150 + i * 28, 56, 28, 22, "", "orange", 12, "#ffe7c2"));
      g.text(220, 20, "3 : 5", "green", 14, "middle", "700");
      g.text(220, 104, "HCF × LCM = a × b", "red", 14, "middle", "700");
      ell(g, 375, 22, 64, 18, "purple"); g.line(343, 22, 343, 96, "purple"); g.line(407, 22, 407, 96, "purple"); ell(g, 375, 96, 64, 18, "purple");
      g.text(375, 64, "πr²h", "purple", 15, "middle", "700");
      return g.svg; },

    apbodmas() { const g = mk(450, 90);
      const steps = [["V", "bar", "purple"], ["B", "( ) { } [ ]", "red"], ["O", "of · powers", "orange"], ["D M", "÷ ×  left→right", "blue"], ["A S", "+ −  left→right", "green"]];
      steps.forEach(([k, s, c], i) => { const x = 8 + i * 88; box(g, x, 12, 74, 34, k, c, 17); g.text(x + 37, 66, s, c, 11, "middle"); if (i < 4) g.arrow(x + 76, 29, x + 86, 29, "grey"); });
      return g.svg; },

    appercent() { const g = mk(450, 150);
      const items = [["1/2", 50], ["1/4", 25], ["1/5", 20], ["1/8", 12.5], ["1/3", 33.3]];
      items.forEach(([f, p], i) => { const x = 50 + i * 88, y = 70, r = 34;
        g.circle(x, y, 2 * r, "grey", { fill: "#fff", fillStyle: "solid" });
        const n = 24, a0 = -PI / 2, a1 = a0 + 2 * PI * p / 100, pts = [[x, y]];
        for (let k = 0; k <= n; k++) { const a = a0 + (a1 - a0) * k / n; pts.push([x + r * cos(a), y + r * sin(a)]); }
        g.poly(pts, ["blue", "green", "orange", "purple", "red"][i], { fill: col(["blue", "green", "orange", "purple", "red"][i]), fillStyle: "hachure", hachureGap: 5, roughness: .4 });
        g.text(x, 124, f + " = " + (p === 33.3 ? "33 1/3" : p === 12.5 ? "12 1/2" : p) + " %", ["blue", "green", "orange", "purple", "red"][i], 13, "middle", "700"); });
      return g.svg; },

    aphcf() { const g = mk(450, 160);
      // Venn of prime factors 72 and 120
      ell(g, 170, 80, 200, 130, "blue"); ell(g, 280, 80, 200, 130, "red");
      g.text(110, 20, "72 = 2³·3²", "blue", 14, "middle", "700"); g.text(345, 20, "120 = 2³·3·5", "red", 14, "middle", "700");
      g.text(110, 88, "3", "blue", 18, "middle", "700"); g.text(225, 80, "2 · 2 · 2 · 3", "purple", 16, "middle", "700"); g.text(345, 88, "5", "red", 18, "middle", "700");
      g.text(225, 102, "HCF = 24", "purple", 13, "middle", "700");
      g.text(225, 156, "LCM = everything once = 2³·3²·5 = 360", "green", 13, "middle", "700");
      return g.svg; },

    apratio() { const g = mk(450, 130);
      g.text(40, 34, "A", "green", 15, "middle", "700"); g.text(40, 74, "B", "orange", 15, "middle", "700"); g.text(40, 114, "C", "purple", 15, "middle", "700");
      [[3, "green", "#d9f3ea", 16], [5, "orange", "#ffe7c2", 56], [7, "purple", "#efe1fa", 96]].forEach(([n, c, f, y]) => { for (let i = 0; i < n; i++) box(g, 60 + i * 40, y, 40, 28, "400", c, 11, f); });
      g.text(380, 74, "15 parts", "blue", 14, "middle", "700"); g.text(380, 94, "= ₹6000", "blue", 14, "middle", "700"); g.text(380, 114, "1 part = ₹400", "red", 13, "middle", "700");
      return g.svg; },

    apsi() { const g = mk(450, 160);
      g.axes(50, 135, 380, 120, "years", "₹");
      const P = 100, X = (t) => 50 + t * 70, Y = (v) => 135 - (v - 80) * 0.9;
      g.path([0, 1, 2, 3, 4, 5].map((t) => [X(t), Y(P + 10 * t)]), "blue", { strokeWidth: 2.2 });
      g.fn((t) => P * Math.pow(1.1, t), 0, 5, X, Y, "red", 40, { strokeWidth: 2.2 });
      g.dash(50, Y(100), 400, Y(100), "grey"); g.text(46, Y(100) + 4, "P", "black", 12, "end");
      g.text(X(5) + 4, Y(150) + 14, "SI: straight line", "blue", 12, "end", "700"); g.text(X(4.2), Y(161) - 8, "CI: curve", "red", 12, "end", "700");
      return g.svg; },

    apci() { const g = mk(450, 120);
      const vals = [["₹1000", "blue"], ["₹1100", "green"], ["₹1210", "orange"], ["₹1331", "red"]];
      vals.forEach(([v, c], i) => { box(g, 15 + i * 112, 40, 80, 34, v, c, 14); if (i < 3) { g.arrow(97 + i * 112, 57, 125 + i * 112, 57, "grey"); g.text(111 + i * 112, 34, "+10 %", "grey", 11, "middle"); } });
      ["start", "1 yr: +100", "2 yr: +110", "3 yr: +121"].forEach((s, i) => g.text(55 + i * 112, 98, s, "black", 11, "middle"));
      return g.svg; },

    apshapes() { const g = mk(450, 150);
      g.rect(10, 30, 90, 60, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.text(55, 66, "l × b", "blue", 13, "middle", "700"); g.text(55, 112, "rectangle", "blue", 12, "middle");
      g.poly([[120, 90], [200, 90], [150, 25]], "red", { fill: "#fdecec", fillStyle: "solid" }); g.dash(150, 25, 150, 90, "grey"); g.text(160, 115, "½ b h", "red", 13, "middle", "700");
      g.circle(255, 60, 66, "green", { fill: "#d9f3ea", fillStyle: "solid" }); g.line(255, 60, 288, 60, "green"); g.text(272, 54, "r", "green", 13, "middle", "700"); g.text(255, 115, "πr²", "green", 13, "middle", "700");
      g.poly([[310, 90], [440, 90], [410, 35], [340, 35]], "purple", { fill: "#efe1fa", fillStyle: "solid" }); g.dash(375, 35, 375, 90, "grey"); g.text(375, 115, "½(a + b)h", "purple", 13, "middle", "700");
      g.text(225, 142, "fence → perimeter   ·   floor / paint → area", "orange", 12, "middle", "700");
      return g.svg; },

    apsolids() { const g = mk(450, 160);
      // cube
      g.rect(15, 50, 60, 60, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.poly([[15, 50], [35, 32], [95, 32], [75, 50]], "blue", { fill: "#eef3fd", fillStyle: "solid" }); g.poly([[75, 50], [95, 32], [95, 92], [75, 110]], "blue", { fill: "#c3d4f6", fillStyle: "solid" });
      g.text(55, 135, "a³", "blue", 14, "middle", "700");
      // cylinder
      ell(g, 150, 40, 60, 18, "green"); g.line(120, 40, 120, 105, "green"); g.line(180, 40, 180, 105, "green"); ell(g, 150, 105, 60, 18, "green"); g.text(150, 135, "πr²h", "green", 14, "middle", "700");
      // cone
      g.line(225, 105, 255, 30, "red"); g.line(285, 105, 255, 30, "red"); ell(g, 255, 105, 60, 18, "red"); g.dash(255, 30, 255, 105, "grey"); g.text(255, 135, "(1/3)πr²h", "red", 14, "middle", "700");
      // sphere
      g.circle(350, 72, 70, "purple", { fill: "#efe1fa", fillStyle: "solid" }); ell(g, 350, 72, 70, 20, "purple", { strokeLineDash: [4, 4] }); g.text(350, 135, "(4/3)πr³", "purple", 14, "middle", "700");
      g.text(430, 72, "3 : 1 : 2", "orange", 13, "middle", "700"); g.text(430, 90, "(h = 2r)", "orange", 10, "middle");
      g.text(225, 156, "melt & recast → volume stays the same", "black", 12, "middle");
      return g.svg; },

    apwork() { const g = mk(450, 140);
      g.text(225, 20, "total work = LCM(10, 15) = 30 units", "purple", 14, "middle", "700");
      for (let i = 0; i < 30; i++) g.rect(15 + i * 14, 34, 14, 26, i % 5 < 3 ? "blue" : "green", { fill: i % 5 < 3 ? "#dbe6fb" : "#d9f3ea", fillStyle: "solid", roughness: .4 });
      g.text(110, 88, "A: 30 ÷ 10 = 3 units/day", "blue", 13, "middle", "700"); g.text(335, 88, "B: 30 ÷ 15 = 2 units/day", "green", 13, "middle", "700");
      g.text(225, 120, "together 5 units/day → 30 ÷ 5 = 6 days", "red", 14, "middle", "700");
      return g.svg; },

    apfs() { const g = mk(440, 70);
      ["%", "HCF", "a:b", "SI", "CI", "πr²", "V", "work"].forEach((s, i) => { const c = ["blue", "red", "green", "orange", "purple", "blue", "red", "green"][i]; g.circle(30 + i * 54, 35, 44, c, { fill: "#fff", fillStyle: "solid" }); g.text(30 + i * 54, 40, s, c, 13, "middle", "700"); });
      return g.svg; }
  });
})();
