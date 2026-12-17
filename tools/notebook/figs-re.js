// Hand-drawn figures for the Renewable Energy notebook (uses the shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, PI = Math.PI, sqrt = Math.sqrt, log = Math.log, log10 = Math.log10;
  const sub = s => "<tspan font-size='9' dy='3'>" + s + "</tspan><tspan dy='-3'></tspan>";

  function box(g, x, y, w, h, label, c = "blue", size = 12) { g.rect(x, y, w, h, c, { fill: "#fff", fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 4, label, c, size, "middle", "700"); return g; }
  function sun(g, x, y, r = 16, c = "orange") { g.circle(x, y, 2 * r, c, { fill: "#ffe7b8", fillStyle: "solid" }); for (let i = 0; i < 8; i++) { const a = i * PI / 4; g.line(x + (r + 4) * cos(a), y + (r + 4) * sin(a), x + (r + 11) * cos(a), y + (r + 11) * sin(a), c, { strokeWidth: 1.6 }); } return g; }
  // diode: anode (x1,y1) -> cathode (x2,y2), horizontal or vertical, triangle in the middle
  function diode(g, x1, y1, x2, y2, c = "black") {
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2, s = 8;
    if (y1 === y2) { const d = x2 > x1 ? 1 : -1; g.line(x1, y1, mx - d * s, y1, c).line(mx + d * s, y1, x2, y2, c); g.poly([[mx - d * s, my - s], [mx - d * s, my + s], [mx + d * s, my]], c, { fill: "#fff", fillStyle: "solid" }); g.line(mx + d * s, my - s, mx + d * s, my + s, c, { strokeWidth: 2 }); }
    else { const d = y2 > y1 ? 1 : -1; g.line(x1, y1, x1, my - d * s, c).line(x1, my + d * s, x2, y2, c); g.poly([[mx - s, my - d * s], [mx + s, my - d * s], [mx, my + d * s]], c, { fill: "#fff", fillStyle: "solid" }); g.line(mx - s, my + d * s, mx + s, my + d * s, c, { strokeWidth: 2 }); }
    return g;
  }
  function panel(g, x, y, w, h, c = "blue", shade) { g.rect(x, y, w, h, c, { fill: shade ? "#c9ccd6" : "#dbe6fb", fillStyle: "solid", roughness: .5 }); for (let i = 1; i < 3; i++) g.line(x + i * w / 3, y, x + i * w / 3, y + h, c, { strokeWidth: .8 }); g.line(x, y + h / 2, x + w, y + h / 2, c, { strokeWidth: .8 }); return g; }
  // ideal PV cell curve, V in 0..Voc, returns I (normalised Isc=1)
  const ivc = (V, Voc = 1, a = 0.065) => Math.max(0, 1 - (exp(V / (Voc * a)) - 1) / (exp(1 / a) - 1));

  NB.add({
    recover() { const g = mk(440, 180);
      sun(g, 50, 45, 20);
      g.poly([[100, 140], [170, 110], [210, 140], [140, 170]], "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.line(135, 125, 175, 155, "blue", { strokeWidth: .8 }); g.line(118, 133, 190, 125, "blue", { strokeWidth: .8 });
      g.arrow(70, 65, 130, 115, "orange", { strokeWidth: 1.8 }); g.text(155, 100, "PV", "blue", 13, "middle", "700");
      g.line(280, 170, 280, 70, "grey", { strokeWidth: 3 }); g.circle(280, 66, 10, "grey", { fill: "#fff", fillStyle: "solid" });
      g.line(280, 66, 280, 14, "green", { strokeWidth: 2.4 }); g.line(280, 66, 235, 92, "green", { strokeWidth: 2.4 }); g.line(280, 66, 325, 92, "green", { strokeWidth: 2.4 });
      g.text(280, 0 + 178, "", "black"); g.curve([[225, 40], [245, 34], [262, 40]], "grey", { strokeWidth: 1.2 }); g.curve([[220, 55], [240, 49], [255, 55]], "grey", { strokeWidth: 1.2 });
      g.rect(360, 95, 60, 70, "red", { fill: "#fdecec", fillStyle: "solid" }); g.rect(378, 86, 24, 9, "red", { fill: "#fff", fillStyle: "solid" });
      g.rect(368, 140, 44, 18, "red", { fill: "#f6b6b6", fillStyle: "solid" }); g.rect(368, 120, 44, 18, "red", { fill: "#f6b6b6", fillStyle: "solid" }); g.text(390, 112, "+ −", "red", 13, "middle", "700");
      g.text(390, 80, "storage", "red", 12, "middle", "700"); g.text(330, 30, "wind", "green", 13, "middle", "700");
      return g.svg; },

    // ---------------- Ch1 ----------------
    retree() { const g = mk(450, 170);
      box(g, 165, 8, 120, 28, "Energy sources", "purple", 13);
      g.line(225, 36, 225, 48, "black"); g.line(110, 48, 340, 48, "black"); g.arrow(110, 48, 110, 60, "black"); g.arrow(340, 48, 340, 60, "black");
      box(g, 40, 60, 140, 28, "Renewable", "green", 13); box(g, 270, 60, 140, 28, "Non-renewable", "red", 13);
      ["solar · wind", "hydro · biomass", "tidal · wave · OTEC", "geothermal"].forEach((s, i) => g.text(110, 108 + i * 17, s, "green", 12, "middle"));
      ["coal · oil", "natural gas", "nuclear (U, Th)", "(fossil = old biomass)"].forEach((s, i) => g.text(340, 108 + i * 17, s, i === 3 ? "grey" : "red", 12, "middle"));
      return g.svg; },

    // ---------------- Ch2 ----------------
    respectrum() { const g = mk(450, 185);
      const X = l => 45 + (l - .2) / 2.4 * 390, c2 = 14388, T = 5800;
      const B = l => 1 / (Math.pow(l, 5) * (exp(c2 / (l * T)) - 1)); const Bm = B(.5);
      const dip = l => 1 - .55 * exp(-Math.pow((l - .94) / .03, 2)) - .7 * exp(-Math.pow((l - 1.13) / .04, 2)) - .95 * exp(-Math.pow((l - 1.4) / .06, 2)) - .95 * exp(-Math.pow((l - 1.88) / .08, 2)) - .3 * exp(-Math.pow((l - .76) / .01, 2));
      g.rect(X(.2), 22, X(.38) - X(.2), 130, "purple", { fill: "rgba(122,47,181,.08)", fillStyle: "solid", stroke: "none" });
      g.rect(X(.38), 22, X(.78) - X(.38), 130, "green", { fill: "rgba(14,124,90,.10)", fillStyle: "solid", stroke: "none" });
      g.axes(45, 152, 395, 140, "λ (μm)", "G");
      g.fn(B, .25, 2.6, X, v => 152 - v / Bm * 118, "orange", 140, { strokeWidth: 2 });
      g.fn(l => B(l) * .72 * Math.max(.02, dip(l)) * (l < .32 ? (l - .28) / .04 : 1), .29, 2.6, X, v => 152 - Math.max(0, v) / Bm * 118, "blue", 260, { strokeWidth: 1.8 });
      g.text(X(.29), 40, "UV", "purple", 11, "middle", "700"); g.text(X(.58), 34, "visible", "green", 12, "middle", "700"); g.text(X(1.5), 40, "infrared →", "red", 12, "middle", "700");
      g.dash(X(.5), 152, X(.5), 30, "grey"); g.text(X(.5) + 4, 168, "0.5", "black", 11, "start");
      g.text(300, 80, "AM0 (outside)", "orange", 12, "start", "700"); g.text(300, 98, "AM1.5 (ground)", "blue", 12, "start", "700"); g.text(300, 116, "dips: H₂O, CO₂, O₃", "grey", 11, "start");
      [1, 2].forEach(l => g.text(X(l), 168, String(l), "black", 11, "middle"));
      return g.svg; },
    rebeam() { const g = mk(450, 175);
      sun(g, 40, 32, 16); g.line(10, 150, 440, 150, "black", { strokeWidth: 1.6 });
      g.curve([[190, 50], [210, 32], [240, 40], [262, 30], [285, 48], [270, 62], [205, 62], [190, 50]], "grey", { fill: "#eef0f5", fillStyle: "solid" });
      g.arrow(58, 48, 160, 148, "red", { strokeWidth: 2.2 }); g.text(92, 112, "beam", "red", 13, "middle", "700");
      g.arrow(64, 40, 195, 46, "orange", { strokeWidth: 1.4 });
      [[215, 64, 205, 145], [240, 64, 250, 145], [262, 62, 290, 145]].forEach(p => g.arrow(p[0], p[1], p[2], p[3], "blue", { strokeWidth: 1.6 })); g.text(300, 100, "diffuse", "blue", 13, "start", "700");
      g.poly([[360, 150], [420, 100], [428, 108], [368, 158]], "purple", { fill: "#e7dcf5", fillStyle: "solid" }); g.text(410, 88, "tilted panel", "purple", 11, "middle", "700");
      g.arrow(320, 150, 372, 132, "green", { strokeWidth: 1.6 }); g.text(330, 168, "reflected (albedo)", "green", 11, "middle", "700");
      g.text(110, 168, "global = beam + diffuse", "black", 12, "middle", "700");
      return g.svg; },
    reairmass() { const g = mk(450, 160);
      g.line(20, 140, 430, 140, "black", { strokeWidth: 1.6 }); g.dash(20, 40, 430, 40, "blue"); g.text(425, 32, "top of atmosphere", "blue", 11, "end");
      g.arrow(150, 10, 150, 138, "red", { strokeWidth: 2 }); g.text(156, 70, "AM1", "red", 12, "start", "700");
      g.arrow(330, 15, 150, 138, "orange", { strokeWidth: 2 }); g.text(270, 70, "AM = 1/cos θ" + sub("z"), "orange", 12, "start", "700");
      g.curve([[150, 105], [160, 103], [170, 108]], "purple", { strokeWidth: 1.4 }); g.text(165, 98, "θ" + sub("z"), "purple", 12, "start", "700");
      g.text(70, 25, "AM0 — space", "green", 12, "middle", "700"); g.text(360, 158, "AM1.5 ↔ θz = 48.2°", "black", 11, "middle");
      return g.svg; },

    // ---------------- Ch3 ----------------
    reangles() { const g = mk(450, 185);
      const cx = 200, cy = 150; g.fn(t => t, 0, PI, t => cx + 140 * cos(t), t => cy - 128 * sin(t), "grey", 50, { strokeWidth: 1.2 }); g.dash(cx - 150, cy, cx + 150, cy, "grey");
      g.path([[cx, cy], [cx, cy - 128]], "black", { strokeWidth: 1.4 }); g.text(cx + 8, cy - 118, "zenith", "black", 12, "start", "700");
      g.text(cx + 155, cy + 4, "S", "black", 12, "start", "700"); g.text(cx - 160, cy + 4, "N", "black", 12, "end", "700");
      const sx = cx + 95, sy = cy - 80; sun(g, sx, sy, 10);
      g.line(cx, cy, sx, sy, "orange", { strokeWidth: 2 }); g.dash(sx, sy, sx, cy + 18, "grey"); g.line(cx, cy, sx, cy + 18, "green", { strokeWidth: 1.6 });
      g.curve([[cx, cy - 45], [cx + 18, cy - 42], [cx + 30, cy - 34]], "purple"); g.text(cx + 12, cy - 52, "θ" + sub("z"), "purple", 13, "middle", "700");
      g.curve([[cx + 44, cy + 6], [cx + 46, cy - 14], [cx + 40, cy - 32]], "red"); g.text(cx + 58, cy - 14, "α", "red", 14, "middle", "700");
      g.curve([[cx + 60, cy], [cx + 62, cy + 6], [cx + 58, cy + 10]], "green"); g.text(cx + 80, cy + 28, "γ" + sub("s"), "green", 13, "middle", "700");
      g.text(380, 40, "α = 90° − θz", "red", 12, "middle", "700"); g.text(380, 60, "γs from south", "green", 12, "middle"); g.text(380, 80, "ω = 15°/hour", "blue", 12, "middle", "700");
      return g.svg; },
    redecl() { const g = mk(450, 170);
      const X = n => 50 + n / 365 * 380, Y = d => 85 - d * 2.6;
      g.arrow(40, 85, 440, 85).arrow(50, 160, 50, 10); g.text(436, 100, "day n", "black", 12, "end"); g.text(56, 16, "δ", "black", 14, "start", "700");
      g.fn(n => 23.45 * sin(2 * PI * (284 + n) / 365), 0, 365, X, Y, "blue", 120);
      g.dash(50, Y(23.45), 430, Y(23.45), "grey"); g.dash(50, Y(-23.45), 430, Y(-23.45), "grey");
      g.text(46, Y(23.45) + 4, "+23.45°", "red", 11, "end"); g.text(46, Y(-23.45) + 4, "−23.45°", "red", 11, "end");
      [[80, "21 Mar", 0], [172, "21 Jun", 23.45], [265, "22 Sep", 0], [356, "22 Dec", -23.45]].forEach(p => { g.dot(X(p[0]), Y(p[2]), "red"); g.text(X(p[0]) + (p[2] === 0 ? 6 : 0), Y(p[2]) + (p[2] > 0 ? -10 : p[2] < 0 ? 18 : 18), p[1], "purple", 11, p[2] === 0 ? "start" : "middle", "700"); });
      return g.svg; },

    // ---------------- Ch4 ----------------
    repyrano() { const g = mk(450, 170);
      g.rect(90, 120, 160, 26, "grey", { fill: "#eef0f5", fillStyle: "solid" }); g.rect(110, 108, 120, 12, "grey", { fill: "#fff", fillStyle: "solid" });
      g.rect(135, 101, 70, 8, "black", { fill: "#222", fillStyle: "solid" }); g.text(170, 98, "", "black");
      g.curve([[120, 108], [130, 66], [170, 55], [210, 66], [220, 108]], "blue", { strokeWidth: 1.8 }); g.curve([[132, 108], [140, 78], [170, 70], [200, 78], [208, 108]], "blue", { strokeWidth: 1.4 });
      g.arrow(80, 30, 145, 92, "orange", { strokeWidth: 1.6 }); g.arrow(170, 12, 170, 95, "orange", { strokeWidth: 1.6 }); g.arrow(270, 40, 195, 95, "blue", { strokeWidth: 1.4 }); g.arrow(40, 80, 132, 100, "blue", { strokeWidth: 1.4 });
      g.text(300, 60, "glass domes", "blue", 12, "start", "700"); g.line(298, 57, 212, 72, "blue", { strokeWidth: .8 });
      g.text(300, 100, "black thermopile", "black", 12, "start", "700"); g.line(298, 97, 206, 104, "black", { strokeWidth: .8 });
      g.text(300, 140, "→ mV ∝ global G", "red", 12, "start", "700");
      g.text(110, 162, "sees whole sky (2π sr)", "green", 11, "middle");
      return g.svg; },
    repyrhelio() { const g = mk(450, 150);
      sun(g, 400, 30, 16);
      g.poly([[90, 120], [330, 48], [336, 64], [98, 136]], "grey", { fill: "#eef0f5", fillStyle: "solid" });
      g.rect(78, 118, 22, 22, "black", { fill: "#222", fillStyle: "solid" }); g.text(70, 150 - 2, "detector", "black", 11, "middle", "700");
      g.arrow(378, 40, 300, 62, "red", { strokeWidth: 2 }); g.text(330, 92, "beam only", "red", 12, "middle", "700");
      g.dash(336, 56, 400, 30, "grey"); g.text(250, 40, "aperture ≈ 5.7°", "purple", 12, "middle", "700");
      g.line(200, 92, 200, 140, "green", { strokeWidth: 2.4 }); g.text(210, 140, "sun tracker", "green", 11, "start", "700");
      return g.svg; },

    // ---------------- Ch5 ----------------
    refpc() { const g = mk(450, 170);
      g.rect(40, 50, 300, 100, "grey", { roughness: .5 });
      g.line(40, 62, 340, 62, "blue", { strokeWidth: 2.4 }); g.text(348, 64, "glass cover", "blue", 11, "start", "700");
      g.line(40, 96, 340, 96, "black", { strokeWidth: 3.5 }); g.text(348, 98, "black absorber", "black", 11, "start", "700");
      for (let i = 0; i < 6; i++) g.circle(65 + i * 50, 104, 14, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(348, 114, "riser tubes", "red", 11, "start", "700");
      g.rect(42, 116, 296, 32, "orange", { fill: "rgba(201,106,0,.18)", fillStyle: "hachure", hachureGap: 6, roughness: .6 }); g.text(348, 136, "insulation", "orange", 11, "start", "700");
      g.arrow(90, 6, 120, 92, "orange", { strokeWidth: 1.8 }); g.arrow(150, 6, 180, 92, "orange", { strokeWidth: 1.8 }); g.text(70, 14, "sun", "orange", 12, "end", "700");
      g.arrow(260, 92, 250, 66, "red", { strokeWidth: 1.4 }); g.arrow(250, 64, 240, 90, "red", { strokeWidth: 1.4 }); g.text(260, 40, "IR trapped (greenhouse)", "red", 11, "start");
      g.text(205, 164, "selective coating: high α, low ε", "green", 12, "middle", "700");
      return g.svg; },
    reconc() { const g = mk(450, 165);
      g.fn(x => x * x, -1, 1, x => 75 + x * 55, y => 125 - y * 70, "blue", 40); g.circle(75, 100, 10, "red", { fill: "#fdecec", fillStyle: "solid" });
      g.arrow(40, 10, 40, 100, "orange"); g.arrow(110, 10, 110, 100, "orange"); g.text(75, 150, "parabolic trough", "blue", 12, "middle", "700"); g.text(75, 164, "line focus", "grey", 10, "middle");
      g.fn(x => x * x, -1, 1, x => 225 + x * 55, y => 128 - y * 60, "purple", 40); g.line(225, 128, 225, 106, "grey"); g.rect(214, 94, 22, 14, "red", { fill: "#fdecec", fillStyle: "solid" }); g.arrow(185, 10, 185, 80, "orange"); g.arrow(265, 10, 265, 80, "orange");
      g.text(225, 150, "parabolic dish", "purple", 12, "middle", "700"); g.text(225, 164, "point focus + Stirling", "grey", 10, "middle");
      g.rect(378, 40, 14, 95, "grey", { fill: "#eef0f5", fillStyle: "solid" }); g.rect(372, 28, 26, 16, "red", { fill: "#fdecec", fillStyle: "solid" });
      [[320, 128], [340, 132], [420, 132], [438, 128]].forEach(p => { g.line(p[0] - 8, p[1] - 6, p[0] + 8, p[1] + 2, "blue", { strokeWidth: 2.4 }); g.dash(p[0], p[1] - 3, 385, 38, "orange"); });
      g.text(385, 150, "power tower", "red", 12, "middle", "700"); g.text(385, 164, "heliostats", "grey", 10, "middle");
      return g.svg; },

    // ---------------- Ch6 ----------------
    repn() { const g = mk(450, 180);
      g.rect(60, 30, 230, 8, "blue", { fill: "#9db8ef", fillStyle: "solid" }); g.text(300, 37, "anti-reflection coat", "blue", 10, "start");
      [80, 140, 200, 260].forEach(x => g.rect(x, 22, 10, 8, "grey", { fill: "#8a8f9e", fillStyle: "solid" })); g.text(300, 22, "grid fingers (−)", "grey", 10, "start");
      g.rect(60, 38, 230, 28, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(175, 56, "n⁺ emitter", "red", 12, "middle", "700");
      g.rect(60, 66, 230, 14, "purple", { fill: "#e7dcf5", fillStyle: "solid" }); g.text(300, 77, "depletion (E field)", "purple", 10, "start");
      g.rect(60, 80, 230, 62, "blue", { fill: "#e3ecfb", fillStyle: "solid" }); g.text(175, 125, "p-type base", "blue", 12, "middle", "700");
      g.rect(60, 142, 230, 10, "grey", { fill: "#8a8f9e", fillStyle: "solid" }); g.text(300, 152, "back contact (+)", "grey", 10, "start");
      g.arrow(96, 4, 104, 92, "orange", { strokeWidth: 2 }); g.text(90, 12, "hν", "orange", 12, "end", "700");
      g.circle(110, 98, 9, "red", { fill: "#fff", fillStyle: "solid" }); g.text(110, 102, "−", "red", 11, "middle", "700"); g.arrow(114, 92, 118, 44, "red", { strokeWidth: 1.4 });
      g.circle(126, 106, 9, "blue", { fill: "#fff", fillStyle: "solid" }); g.text(126, 110, "+", "blue", 11, "middle", "700"); g.arrow(128, 112, 132, 138, "blue", { strokeWidth: 1.4 });
      g.line(40, 26, 40, 168, "black"); g.line(40, 26, 60, 26, "black"); g.line(40, 168, 175, 168, "black"); g.line(175, 152, 175, 168, "black");
      g.rect(30, 80, 20, 40, "green", { fill: "#fff", fillStyle: "solid" }); g.text(14, 104, "load", "green", 11, "middle", "700");
      return g.svg; },
    reeqckt() { const g = mk(450, 172);
      g.isrc(60, 130, 40, "I" + sub("L")); g.line(60, 40, 360, 40, "black"); g.line(60, 130, 360, 130, "black");
      diode(g, 140, 130, 140, 40, "black"); g.text(122, 90, "D", "black", 13, "end", "700"); g.text(122, 108, "I" + sub("0"), "grey", 11, "end");
      g.res(210, 40, 210, 130, "purple"); g.text(225, 90, "R" + sub("sh"), "purple", 13, "start", "700");
      g.line(250, 40, 260, 40, "white"); g.res(260, 40, 330, 40, "red"); g.text(295, 28, "R" + sub("s"), "red", 13, "middle", "700");
      g.dot(360, 40, "black"); g.dot(360, 130, "black"); g.text(376, 44, "+", "black", 14, "start", "700"); g.text(376, 134, "−", "black", 14, "start", "700"); g.text(392, 90, "V", "black", 14, "middle", "700");
      g.arrow(338, 30, 356, 30, "green"); g.text(346, 22, "I", "green", 12, "middle", "700");
      g.text(230, 162, "ideal: R" + sub("s") + " = 0, R" + sub("sh") + " = ∞", "green", 12, "middle", "700");
      return g.svg; },
    reiv() { const g = mk(450, 185);
      const X = v => 50 + v * 330, Yi = i => 160 - i * 120, Yp = p => 160 - p * 160;
      g.axes(50, 160, 390, 150, "V", "I, P");
      const iv = v => ivc(v, 1, .09); let vm = 0; for (let v = 0; v < 1; v += .001) if (v * iv(v) > vm * iv(vm)) vm = v; const im = iv(vm); g.rect(50, Yi(im), X(vm) - 50, 160 - Yi(im), "green", { fill: "rgba(14,124,90,.12)", fillStyle: "solid", roughness: .3 });
      g.fn(v => iv(v), 0, 1, X, Yi, "blue", 120, { strokeWidth: 2.2 });
      g.fn(v => v * iv(v), 0, 1, X, Yp, "red", 120, { strokeWidth: 2 });
      g.dash(50, Yi(1), X(1), Yi(1), "grey"); g.dash(X(1), Yi(1), X(1), 160, "grey");
      g.dot(X(vm), Yi(im), "purple"); g.text(X(vm) - 6, Yi(im) - 8, "MPP", "purple", 12, "end", "700");
      g.dot(X(vm), Yp(vm * im), "red"); g.dash(X(vm), Yp(vm * im), X(vm), 160, "red");
      g.text(44, Yi(1) + 4, "I" + sub("sc"), "blue", 12, "end", "700"); g.text(X(1), 176, "V" + sub("oc"), "blue", 12, "middle", "700"); g.text(X(vm), 176, "V" + sub("m"), "purple", 12, "middle", "700");
      g.text(44, Yi(im) + 4, "I" + sub("m"), "purple", 11, "end"); g.text(140, Yi(.5), "FF = green / dashed box", "green", 11, "middle", "700");
      g.text(X(.55), Yp(.55 * iv(.55)) - 8, "P–V", "red", 12, "middle", "700"); g.text(X(.3), Yi(1) - 6, "I–V", "blue", 12, "middle", "700");
      return g.svg; },
    regt() { const g = mk(450, 170);
      const A = (x0, lab) => { g.axes(x0, 140, 185, 125, "V", "I"); g.text(x0 + 90, 165, lab, "black", 12, "middle", "700"); };
      A(30, "irradiance ↑ → I" + sub("sc") + " ↑"); A(250, "temperature ↑ → V" + sub("oc") + " ↓");
      [[1, "1000"], [.6, "600"], [.3, "300"]].forEach((p, k) => { const voc = 1 + .05 * log(p[0]); g.fn(v => p[0] * ivc(v, voc), 0, voc, v => 30 + v * 160, i => 140 - i * 100, ["blue", "green", "orange"][k], 80); g.text(26, 140 - p[0] * 100 + 4, p[1], ["blue", "green", "orange"][k], 10, "end"); });
      [[1, "25 °C", "blue"], [.88, "50 °C", "orange"], [.76, "75 °C", "red"]].forEach((p, k) => { g.fn(v => (1 + .02 * k) * ivc(v, p[0]), 0, p[0], v => 250 + v * 160, i => 140 - i * 100, p[2], 80); g.text(262, 82 + k * 16, p[1], p[2], 11, "start", "700"); });
      g.text(95, 30, "W/m²", "grey", 10, "middle");
      return g.svg; },

    // ---------------- Ch7 ----------------
    recma() { const g = mk(450, 150);
      panel(g, 30, 60, 34, 34, "blue"); g.text(47, 115, "cell", "blue", 12, "middle", "700"); g.text(47, 130, "0.5–0.6 V", "grey", 10, "middle");
      g.arrow(74, 77, 104, 77, "black");
      g.rect(112, 40, 96, 72, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); for (let i = 1; i < 4; i++) g.line(112 + i * 24, 40, 112 + i * 24, 112, "blue", { strokeWidth: .8 }); for (let j = 1; j < 3; j++) g.line(112, 40 + j * 24, 208, 40 + j * 24, "blue", { strokeWidth: .8 });
      g.text(160, 130, "module (36/60/72 cells)", "blue", 11, "middle", "700");
      g.arrow(218, 77, 248, 77, "black");
      for (let r = 0; r < 2; r++) for (let c = 0; c < 3; c++) panel(g, 258 + c * 60, 30 + r * 52, 54, 46, "blue");
      g.text(345, 146, "array (strings in parallel)", "blue", 11, "middle", "700");
      return g.svg; },
    rebypass() { const g = mk(450, 175);
      const xs = [40, 140, 240]; xs.forEach((x, k) => { panel(g, x, 40, 70, 40, "blue", k === 1); g.line(x + 3, 80, x + 3, 104, "red"); g.line(x + 67, 80, x + 67, 104, "red"); diode(g, x + 3, 104, x + 67, 104, "red"); });
      g.line(110, 60, 140, 60, "black"); g.line(210, 60, 240, 60, "black"); g.line(310, 60, 330, 60, "black");
      
      g.text(175, 32, "shaded", "grey", 11, "middle", "700"); g.text(175, 130, "conducts", "red", 11, "middle", "700");
      g.text(75, 130, "bypass diode", "red", 11, "middle", "700"); g.line(40, 60, 34, 60, "black"); g.line(34, 60, 34, 160, "black"); g.line(34, 160, 410, 160, "black");
      diode(g, 330, 60, 400, 60, "green"); g.text(365, 46, "blocking", "green", 11, "middle", "700");
      g.rect(395, 70, 40, 60, "purple", { fill: "#e7dcf5", fillStyle: "solid" }); g.text(415, 104, "batt", "purple", 11, "middle", "700"); g.line(400, 60, 415, 60, "black"); g.line(415, 60, 415, 70, "black"); g.line(415, 130, 415, 160, "black");
      return g.svg; },

    // ---------------- Ch8 ----------------
    restand() { const g = mk(450, 150);
      panel(g, 10, 50, 60, 40, "blue"); g.text(40, 105, "PV array", "blue", 11, "middle", "700");
      g.arrow(72, 70, 98, 70, "black"); box(g, 100, 52, 90, 36, "charge ctrl", "green", 11);
      g.arrow(145, 88, 145, 108, "black"); box(g, 105, 108, 80, 32, "battery", "red", 11);
      g.arrow(192, 70, 222, 70, "black"); box(g, 224, 52, 80, 36, "inverter", "purple", 11);
      g.arrow(306, 70, 336, 70, "black"); box(g, 338, 52, 90, 36, "AC loads", "orange", 11);
      g.arrow(192, 82, 250, 120, "black"); box(g, 252, 108, 80, 32, "DC loads", "orange", 11);
      g.text(225, 28, "stand-alone (off-grid)", "black", 13, "middle", "700");
      return g.svg; },
    regrid() { const g = mk(450, 125);
      panel(g, 10, 40, 60, 40, "blue"); g.arrow(72, 60, 96, 60, "black"); box(g, 98, 42, 108, 36, "MPPT + inverter", "purple", 11);
      g.arrow(208, 60, 232, 60, "black"); box(g, 234, 42, 84, 36, "net meter ⇄", "green", 11);
      g.line(320, 60, 345, 60, "black"); g.arrow(345, 52, 380, 52, "red"); g.arrow(380, 68, 345, 68, "blue"); g.text(410, 64, "grid", "black", 13, "middle", "700");
      g.arrow(276, 78, 276, 100, "black"); box(g, 236, 100, 80, 22, "home loads", "orange", 10);
      g.text(150, 26, "grid-connected: no battery, anti-islanding", "black", 12, "middle", "700");
      return g.svg; },

    // ---------------- Ch9 ----------------
    reloadline() { const g = mk(450, 180);
      const X = v => 50 + v * 320, Y = i => 155 - i * 115; g.axes(50, 155, 380, 145, "V", "I");
      g.fn(v => ivc(v), 0, 1, X, Y, "blue", 100, { strokeWidth: 2.2 });
      const vm = .83, im = ivc(vm);
      g.line(50, 155, X(vm * 1.25), Y(im * 1.25), "green", { strokeWidth: 1.8 }); g.dot(X(vm), Y(im), "green"); g.text(X(vm) + 8, Y(im) - 6, "R" + sub("opt") + " → MPP", "green", 12, "start", "700");
      g.line(50, 155, X(.35), Y(1.1), "red", { strokeWidth: 1.4 }); const v1 = .31; g.dot(X(v1), Y(ivc(v1)), "red"); g.text(X(.35) + 4, Y(1.1), "small R", "red", 11, "start");
      g.line(50, 155, X(1.05), Y(.28), "orange", { strokeWidth: 1.4 }); g.dot(X(.965), Y(ivc(.965)), "orange"); g.text(X(1.05), Y(.28) + 16, "large R", "orange", 11, "end");
      g.text(250, 172, "load line slope = 1/R", "black", 11, "middle");
      return g.svg; },
    repo() { const g = mk(450, 180);
      const X = v => 50 + v * 340, Y = p => 150 - p * 150; g.axes(50, 150, 385, 140, "V", "P");
      const P = v => v * ivc(v); g.fn(P, 0, 1, X, Y, "red", 120, { strokeWidth: 2.2 });
      const vm = .83; g.dot(X(vm), Y(P(vm)), "purple"); g.text(X(vm) - 10, Y(P(vm)) - 8, "MPP: dP/dV = 0", "purple", 11, "end", "700");
      [.35, .5, .62].forEach(v => g.dot(X(v), Y(P(v)), "blue")); g.arrow(X(.38), Y(P(.38)) - 10, X(.6), Y(P(.6)) - 12, "blue", { strokeWidth: 1.6 });
      g.text(X(.3), 60, "dP/dV > 0 → V ↑", "blue", 12, "middle", "700");
      g.text(445, 20, "dP/dV < 0 → V ↓", "orange", 12, "end", "700");
      g.text(230, 170, "P&O: ΔP > 0 keep direction · ΔP < 0 reverse", "green", 11, "middle", "700");
      return g.svg; },

    // ---------------- Ch10 ----------------
    rehydro() { const g = mk(450, 175);
      g.curve([[10, 30], [60, 35], [110, 32]], "blue", { strokeWidth: 3 }); g.rect(105, 22, 10, 22, "grey", { fill: "#8a8f9e", fillStyle: "solid" }); g.text(110, 16, "weir", "grey", 11, "middle", "700");
      g.line(115, 38, 250, 46, "blue", { strokeWidth: 2.4 }); g.text(185, 34, "channel", "blue", 11, "middle", "700");
      g.rect(250, 38, 36, 22, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.text(268, 30, "forebay", "blue", 11, "middle", "700");
      g.line(270, 60, 380, 140, "purple", { strokeWidth: 4 }); g.text(300, 108, "penstock", "purple", 11, "end", "700");
      g.rect(370, 130, 50, 30, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(395, 150, "PH", "red", 12, "middle", "700"); g.text(395, 124, "turbine + gen", "red", 10, "middle");
      g.curve([[420, 158], [435, 165], [448, 168]], "blue", { strokeWidth: 2.4 }); g.text(436, 178 - 4, "", "black");
      g.line(10, 166, 440, 166, "green", { strokeWidth: .8 });
      g.arrow(225, 50, 225, 146, "black"); g.arrow(225, 146, 225, 50, "black"); g.text(218, 100, "H", "black", 14, "end", "700");
      g.text(110, 130, "P = 9.81 Q H η kW", "black", 13, "middle", "700"); g.text(110, 150, "tailrace → back to stream", "grey", 10, "middle");
      return g.svg; },
    returbsel() { const g = mk(450, 180);
      g.axes(50, 160, 390, 150, "flow Q (log)", "head H (log)");
      g.circle(120, 45, 0, "white"); g.poly([[60, 20], [190, 20], [170, 70], [60, 75]], "blue", { fill: "rgba(36,89,196,.12)", fillStyle: "solid" }); g.text(115, 50, "Pelton", "blue", 13, "middle", "700");
      g.poly([[150, 55], [300, 45], [330, 110], [190, 120]], "green", { fill: "rgba(14,124,90,.12)", fillStyle: "solid" }); g.text(245, 85, "Francis", "green", 13, "middle", "700");
      g.poly([[280, 110], [430, 100], [430, 150], [290, 152]], "red", { fill: "rgba(197,48,48,.12)", fillStyle: "solid" }); g.text(365, 132, "Kaplan / propeller", "red", 12, "middle", "700");
      g.poly([[70, 90], [175, 85], [185, 140], [70, 148]], "purple", { fill: "rgba(122,47,181,.10)", fillStyle: "solid" }); g.text(125, 112, "cross-flow", "purple", 12, "middle", "700"); g.text(125, 128, "Turgo", "orange", 11, "middle", "700");
      return g.svg; },

    // ---------------- Ch11 ----------------
    rebetz() { const g = mk(450, 170);
      g.curve([[40, 60], [150, 55], [220, 45], [300, 30], [420, 22]], "grey"); g.curve([[40, 110], [150, 115], [220, 125], [300, 140], [420, 148]], "grey");
      g.line(220, 35, 220, 135, "black", { strokeWidth: 4 }); g.text(220, 160, "rotor (A)", "black", 12, "middle", "700");
      g.arrow(50, 85, 110, 85, "blue", { strokeWidth: 2.4 }); g.text(80, 75, "v₁", "blue", 14, "middle", "700");
      g.arrow(190, 85, 235, 85, "green", { strokeWidth: 2 }); g.text(165, 75, "v = 2v₁/3", "green", 12, "middle", "700");
      g.arrow(340, 85, 370, 85, "red", { strokeWidth: 1.6 }); g.text(360, 75, "v₂ = v₁/3", "red", 12, "middle", "700");
      g.text(330, 120, "C" + sub("p,max") + " = 16/27", "purple", 13, "middle", "700"); g.text(80, 140, "P = ½ρAv³", "black", 13, "middle", "700");
      return g.svg; },
    recplambda() { const g = mk(450, 185);
      const X = l => 50 + l * 37, Y = c => 160 - c * 230; g.axes(50, 160, 385, 150, "λ", "C" + sub("p"));
      g.dash(50, Y(.593), 430, Y(.593), "red"); g.text(430, Y(.593) - 4, "Betz 0.593", "red", 11, "end", "700");
      const bell = (pk, l0, w) => l => Math.max(0, pk * (1 - Math.pow((l - l0) / w, 2)));
      g.fn(bell(.18, 1, .95), .05, 1.95, X, Y, "orange", 40); g.line(X(1.4), Y(.1), X(3.5), Y(.05), "orange", { strokeWidth: .8 }); g.text(X(3.6), Y(.05) + 4, "Savonius", "orange", 10, "start", "700");
      g.fn(bell(.3, 1.3, 1.25), .06, 2.55, X, Y, "purple", 40); g.text(X(2.3), Y(.27), "multi-blade", "purple", 10, "start", "700");
      g.fn(bell(.36, 5.5, 3), 2.5, 8.5, X, Y, "green", 50); g.text(X(4.2), Y(.37) - 4, "Darrieus", "green", 10, "middle", "700");
      g.fn(bell(.47, 7, 4.2), 2.8, 9.9, X, Y, "blue", 60); g.text(X(7), Y(.47) - 6, "3-blade HAWT", "blue", 11, "middle", "700");
      [2, 4, 6, 8, 10].forEach(l => g.text(X(l), 175, String(l), "black", 10, "middle"));
      return g.svg; },
    reweibull() { const g = mk(450, 170);
      const X = v => 50 + v * 15.5, Y = f => 150 - f * 1000; g.axes(50, 150, 385, 140, "v (m/s)", "f(v)");
      const W = (k, c) => v => (k / c) * Math.pow(v / c, k - 1) * exp(-Math.pow(v / c, k));
      [[1.5, "orange"], [2, "blue"], [3, "green"]].forEach(p => g.fn(W(p[0], 8), .05, 24, X, Y, p[1], 120));
      g.text(X(10.5), Y(.09), "k = 2 (Rayleigh)", "blue", 11, "start", "700"); g.text(X(9.6), Y(.125), "k = 3", "green", 11, "start", "700"); g.text(X(3), Y(.115) - 4, "k = 1.5", "orange", 11, "end", "700");
      [5, 10, 15, 20].forEach(v => g.text(X(v), 165, String(v), "black", 10, "middle"));
      return g.svg; },

    // ---------------- Ch12 ----------------
    rehawt() { const g = mk(450, 190);
      g.line(250, 186, 250, 100, "grey", { strokeWidth: 5 }); g.rect(236, 92, 28, 8, "orange", { fill: "#ffe7b8", fillStyle: "solid" }); g.text(280, 104, "yaw drive", "orange", 10, "start", "700");
      g.rect(120, 50, 230, 42, "grey", { fill: "#f4f5f8", fillStyle: "solid" }); g.text(200, 46, "nacelle", "grey", 11, "middle", "700");
      g.circle(108, 71, 26, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.line(108, 71, 96, 8, "blue", { strokeWidth: 3 }); g.line(108, 71, 96, 150, "blue", { strokeWidth: 3 }); g.text(70, 20, "blade", "blue", 11, "middle", "700"); g.text(80, 100, "hub", "blue", 10, "end");
      g.line(121, 71, 150, 71, "black", { strokeWidth: 3 }); g.text(136, 62, "LS", "black", 9, "middle");
      box(g, 150, 58, 46, 26, "gear", "purple", 11); g.line(196, 71, 214, 71, "black", { strokeWidth: 2 }); g.rect(204, 62, 6, 18, "red", { fill: "#c53030", fillStyle: "solid" }); g.text(207, 100, "brake", "red", 9, "middle");
      box(g, 214, 58, 50, 26, "gen", "green", 11); box(g, 272, 58, 66, 26, "control", "black", 10);
      g.line(330, 50, 330, 30, "black"); g.line(320, 30, 340, 30, "black"); g.circle(320, 28, 6, "black"); g.circle(340, 28, 6, "black"); g.text(360, 26, "anemometer", "black", 10, "start"); g.poly([[300, 32], [312, 26], [312, 38]], "black"); g.line(300, 32, 300, 50, "black"); g.text(360, 40, "+ wind vane", "black", 10, "start");
      g.text(250, 178 - 2, "", "black"); g.text(270, 160, "tower", "grey", 11, "start", "700");
      g.arrow(20, 70, 70, 70, "blue", { strokeWidth: 2 }); g.text(30, 60, "wind", "blue", 11, "middle");
      return g.svg; },
    revawt() { const g = mk(450, 170);
      g.fn(t => t, 0, PI, t => 73 + 22 * cos(t), t => 80 - 22 * sin(t), "orange", 30, { strokeWidth: 2.6 }); g.fn(t => t, PI, 2 * PI, t => 97 + 22 * cos(t), t => 80 - 22 * sin(t), "orange", 30, { strokeWidth: 2.6 }); g.dot(85, 80, "black");
      g.text(85, 140, "Savonius (top view)", "orange", 11, "middle", "700"); g.text(85, 156, "drag · self-starting", "grey", 10, "middle");
      g.line(225, 20, 225, 135, "black", { strokeWidth: 2 }); g.curve([[225, 25], [180, 60], [180, 95], [225, 130]], "green", { strokeWidth: 2.4 }); g.curve([[225, 25], [270, 60], [270, 95], [225, 130]], "green", { strokeWidth: 2.4 });
      g.text(225, 150, "Darrieus", "green", 11, "middle", "700"); g.text(225, 165, "lift · not self-starting", "grey", 10, "middle");
      g.line(370, 20, 370, 135, "black", { strokeWidth: 2 }); g.line(330, 50, 410, 50, "grey"); g.line(330, 110, 410, 110, "grey"); g.line(330, 35, 330, 125, "purple", { strokeWidth: 3 }); g.line(410, 35, 410, 125, "purple", { strokeWidth: 3 });
      g.text(370, 150, "H-rotor / Giromill", "purple", 11, "middle", "700"); g.text(370, 165, "no yaw needed", "grey", 10, "middle");
      return g.svg; },
    repowercurve() { const g = mk(450, 180);
      const X = v => 50 + v * 13.5, Y = p => 150 - p * 115; g.axes(50, 150, 390, 140, "v", "P");
      const vi = 3.5, vr = 12, vo = 25;
      g.fn(v => Math.pow((v - vi) / (vr - vi), 2.2), vi, vr, X, Y, "blue", 60, { strokeWidth: 2.2 }); g.line(X(vr), Y(1), X(vo), Y(1), "blue", { strokeWidth: 2.2 }); g.line(X(vo), Y(1), X(vo), Y(0), "blue", { strokeWidth: 1.6 });
      g.fn(v => Math.pow((v - vi) / (vr - vi), 2.2), vr, 14.3, X, Y, "grey", 20, { strokeLineDash: [4, 4] }); g.text(X(14.4), Y(1.32), "P ∝ v³", "grey", 10, "start");
      [[vi, "cut-in"], [vr, "rated"], [vo, "cut-out"]].forEach(p => { g.dash(X(p[0]), 150, X(p[0]), Y(1.05), "red"); g.text(X(p[0]), 166, p[1], "red", 10, "middle", "700"); });
      g.text(X(1.7), Y(.2), "I", "purple", 12, "middle", "700"); g.text(X(8), Y(.6), "II · MPPT", "purple", 11, "middle", "700"); g.text(X(18.5), Y(.88), "III · pitch limit", "purple", 11, "middle", "700"); g.text(X(26.5), Y(.2), "IV", "purple", 12, "middle", "700");
      return g.svg; },

    // ---------------- Ch13 ----------------
    redfig() { const g = mk(450, 175);
      g.line(30, 40, 30, 120, "blue", { strokeWidth: 3 }); g.circle(30, 80, 14, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.line(37, 80, 70, 80, "black", { strokeWidth: 3 });
      box(g, 70, 64, 50, 32, "gear", "purple", 11); g.line(120, 80, 150, 80, "black", { strokeWidth: 3 });
      g.circle(180, 80, 60, "green", { fill: "#e3f3ec", fillStyle: "solid" }); g.text(180, 84, "DFIG", "green", 12, "middle", "700");
      g.line(180, 50, 180, 30, "black"); g.line(180, 30, 400, 30, "black"); g.text(290, 22, "stator → grid (≈ 70 %)", "black", 11, "middle", "700");
      g.line(180, 110, 180, 140, "black"); box(g, 200, 125, 50, 30, "RSC", "red", 11); g.line(180, 140, 200, 140, "black");
      g.line(250, 140, 270, 140, "black"); g.cap(270, 140, 290, 140, "black"); g.line(290, 140, 300, 140, "black"); box(g, 300, 125, 50, 30, "GSC", "red", 11);
      g.line(350, 140, 400, 140, "black"); g.line(400, 140, 400, 30, "black"); g.text(275, 168, "rotor converter ≈ 25–30 %", "red", 11, "middle", "700");
      g.text(425, 90, "grid", "black", 13, "middle", "700"); g.text(415, 34, "", "black");
      return g.svg; },

    // ---------------- Ch14 ----------------
    rebiogas() { const g = mk(450, 180);
      g.line(10, 60, 440, 60, "green", { strokeWidth: 1.4 });
      g.rect(140, 60, 170, 110, "grey", { fill: "#f1ebe2", fillStyle: "solid" }); g.rect(140, 95, 170, 75, "orange", { fill: "rgba(201,106,0,.22)", fillStyle: "solid", roughness: .6 }); g.text(225, 140, "slurry (dung + water)", "orange", 11, "middle", "700");
      
      g.rect(160, 40, 130, 68, "blue", { fill: "rgba(36,89,196,.12)", fillStyle: "solid" }); g.text(225, 78, "biogas", "blue", 12, "middle", "700"); g.text(150, 26, "floating drum →", "blue", 11, "end", "700");
      g.line(225, 40, 225, 12, "red", { strokeWidth: 2 }); g.arrow(225, 12, 270, 12, "red"); g.text(278, 16, "gas to stove", "red", 10, "start", "700");
      g.rect(40, 45, 50, 25, "black", { fill: "#fff", fillStyle: "solid" }); g.text(65, 38, "inlet", "black", 10, "middle", "700"); g.line(80, 70, 160, 160, "black", { strokeWidth: 2 });
      g.rect(360, 50, 60, 25, "black", { fill: "#fff", fillStyle: "solid" }); g.text(390, 44, "outlet", "black", 10, "middle", "700"); g.line(290, 160, 370, 75, "black", { strokeWidth: 2 });
      g.text(225, 178, "KVIC floating-drum digester (anaerobic)", "purple", 11, "middle", "700");
      return g.svg; },
    retidal() { const g = mk(450, 165);
      g.rect(200, 30, 26, 120, "grey", { fill: "#8a8f9e", fillStyle: "solid" }); g.text(213, 22, "dam", "grey", 11, "middle", "700");
      g.circle(213, 128, 18, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(213, 132, "T", "red", 10, "middle", "700");
      g.rect(20, 50, 180, 100, "blue", { fill: "rgba(36,89,196,.18)", fillStyle: "solid", stroke: "none" }); g.text(100, 100, "sea (high tide)", "blue", 12, "middle", "700");
      g.rect(226, 110, 200, 40, "blue", { fill: "rgba(36,89,196,.12)", fillStyle: "solid", stroke: "none" }); g.text(330, 135, "basin (low)", "blue", 12, "middle", "700");
      g.line(20, 50, 200, 50, "blue", { strokeWidth: 2 }); g.line(226, 110, 430, 110, "blue", { strokeWidth: 2 });
      g.arrow(380, 52, 380, 108, "purple"); g.arrow(380, 108, 380, 52, "purple"); g.dash(226, 50, 395, 50, "grey"); g.text(392, 84, "R", "purple", 14, "start", "700");
      g.arrow(160, 128, 196, 128, "green", { strokeWidth: 2 }); g.text(330, 165 - 2, "E = ½ρgAR² per tide", "black", 12, "middle", "700");
      return g.svg; },

    // ---------------- Ch15 ----------------
    refc() { const g = mk(450, 188);
      g.rect(110, 40, 40, 110, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(130, 165, "anode (−)", "red", 11, "middle", "700");
      g.rect(150, 40, 70, 110, "purple", { fill: "#e7dcf5", fillStyle: "solid" }); g.text(185, 182, "electrolyte", "purple", 11, "middle", "700");
      g.rect(220, 40, 40, 110, "blue", { fill: "#e3ecfb", fillStyle: "solid" }); g.text(240, 165, "cathode (+)", "blue", 11, "middle", "700");
      g.arrow(30, 80, 108, 80, "red", { strokeWidth: 2 }); g.text(45, 72, "H₂ in", "red", 12, "middle", "700");
      g.arrow(340, 80, 262, 80, "blue", { strokeWidth: 2 }); g.text(320, 72, "O₂ (air)", "blue", 12, "middle", "700");
      g.arrow(262, 125, 340, 140, "green", { strokeWidth: 2 }); g.text(355, 150, "H₂O + heat", "green", 12, "start", "700");
      g.arrow(156, 100, 214, 100, "purple", { strokeWidth: 1.8 }); g.text(185, 92, "H⁺", "purple", 13, "middle", "700");
      g.line(130, 40, 130, 14, "black"); g.line(130, 14, 240, 14, "black"); g.line(240, 14, 240, 40, "black"); g.rect(168, 6, 34, 16, "orange", { fill: "#fff", fillStyle: "solid" }); g.text(185, 18, "load", "orange", 10, "middle", "700");
      g.arrow(140, 10, 162, 10, "black"); g.text(150, 4 + 2, "", "black"); g.text(110, 10, "e⁻", "black", 12, "end", "700");
      return g.svg; },
    republar() { const g = mk(450, 180);
      const X = i => 50 + i * 360, Y = v => 160 - v * 115; g.axes(50, 160, 390, 150, "current density", "V");
      g.dash(50, Y(1.23), 420, Y(1.23), "grey"); g.text(46, Y(1.23) + 4, "1.23", "grey", 10, "end");
      const V = i => 1.0 - .09 * log(1 + i * 60) - .25 * i - .05 * exp((i - .82) * 22);
      g.fn(V, 0, .9, X, Y, "blue", 120, { strokeWidth: 2.2 }); g.text(46, Y(1.0) + 4, "1.0", "blue", 10, "end");
      g.fn(i => i * Math.max(0, V(i)) * 1.6, 0, .9, X, Y, "red", 100); g.text(X(.65), Y(.56), "power", "red", 11, "middle", "700");
      g.text(X(.06), Y(.62), "activation", "purple", 11, "start", "700"); g.text(X(.42), Y(.78) - 4, "ohmic (normal)", "green", 11, "middle", "700"); g.text(X(.86), Y(.3), "concentration", "orange", 11, "end", "700");
      g.dash(X(.12), 160, X(.12), Y(1.2), "purple"); g.dash(X(.78), 160, X(.78), Y(1.2), "orange");
      return g.svg; },

    // ---------------- Ch16 ----------------
    releadacid() { const g = mk(450, 175);
      g.rect(90, 50, 200, 115, "black", { fill: "#fff", fillStyle: "solid" }); g.rect(92, 72, 196, 91, "orange", { fill: "rgba(201,106,0,.12)", fillStyle: "solid", stroke: "none" });
      [120, 180, 240].forEach(x => g.rect(x, 62, 14, 92, "red", { fill: "#8b3a1a", fillStyle: "solid" }));
      [150, 210].forEach(x => g.rect(x, 62, 14, 92, "grey", { fill: "#8a8f9e", fillStyle: "solid" }));
      g.line(127, 56, 247, 56, "red", { strokeWidth: 2.4 }); [127, 187, 247].forEach(x => g.line(x, 56, x, 62, "red", { strokeWidth: 2 })); g.line(127, 56, 127, 28, "red", { strokeWidth: 3 }); g.text(127, 22, "+", "red", 16, "middle", "700");
      g.line(157, 44, 217, 44, "black", { strokeWidth: 2.4 }); [157, 217].forEach(x => g.line(x, 44, x, 62, "black", { strokeWidth: 2 })); g.line(217, 44, 217, 28, "black", { strokeWidth: 3 }); g.text(217, 22, "−", "black", 16, "middle", "700");
      g.rect(266, 42, 14, 8, "purple", { fill: "#e7dcf5", fillStyle: "solid" });
      g.text(320, 50, "vent plug", "purple", 11, "start", "700"); g.line(318, 47, 282, 46, "purple", { strokeWidth: .8 });
      g.text(320, 90, "PbO₂ (+)", "red", 12, "start", "700"); g.text(320, 110, "spongy Pb (−)", "grey", 12, "start", "700"); g.text(320, 130, "dil. H₂SO₄", "orange", 12, "start", "700"); g.text(320, 150, "2 V / cell", "blue", 12, "start", "700");
      return g.svg; },
    redischarge() { const g = mk(450, 170);
      const X = t => 50 + t * 34, Y = v => 150 - (v - 1.6) * 230; g.axes(50, 150, 390, 140, "time (h)", "V/cell");
      g.dash(50, Y(1.75), 430, Y(1.75), "red"); g.text(215, Y(1.75) - 4, "cut-off 1.75 V", "red", 10, "start", "700");
      [[10, 2.06, "C/10", "blue"], [5, 2.0, "C/5", "green"], [1, 1.9, "1C", "orange"]].forEach(p => { const T = p[0] === 10 ? 10.3 : p[0] === 5 ? 4.6 : .8; g.fn(t => p[1] - .08 * t / T - .2 * Math.pow(t / T, 8), 0, T, X, Y, p[3], 80); g.text(X(T) + 4, Y(1.72) + 14, p[2], p[3], 11, "middle", "700"); });
      g.text(230, 30, "higher current → lower V, less Ah", "purple", 11, "middle", "700");
      return g.svg; },

    // ---------------- Ch17 ----------------
    reedlc() { const g = mk(450, 175);
      g.rect(40, 30, 18, 120, "grey", { fill: "#8a8f9e", fillStyle: "solid" }); g.rect(392, 30, 18, 120, "grey", { fill: "#8a8f9e", fillStyle: "solid" }); g.text(49, 22, "+", "red", 15, "middle", "700"); g.text(401, 22, "−", "blue", 15, "middle", "700");
      g.rect(58, 30, 90, 120, "black", { fill: "rgba(30,30,30,.12)", fillStyle: "cross-hatch", hachureGap: 8 }); g.rect(302, 30, 90, 120, "black", { fill: "rgba(30,30,30,.12)", fillStyle: "cross-hatch", hachureGap: 8 });
      g.text(103, 166, "activated carbon", "black", 10, "middle", "700"); g.text(347, 166, "activated carbon", "black", 10, "middle", "700");
      g.dash(225, 30, 225, 150, "purple"); g.text(225, 22, "separator", "purple", 10, "middle", "700");
      for (let k = 0; k < 6; k++) { const y = 42 + k * 19; g.text(144, y + 4, "+", "red", 12, "middle", "700"); g.circle(160, y, 13, "blue"); g.text(160, y + 4, "−", "blue", 11, "middle", "700"); g.text(306, y + 4, "−", "blue", 12, "middle", "700"); g.circle(290, y, 13, "red"); g.text(290, y + 4, "+", "red", 11, "middle", "700"); }
      g.text(195, 100, "double", "green", 10, "middle", "700"); g.text(195, 112, "layer ~1 nm", "green", 10, "middle", "700");
      return g.svg; },
    reragone() { const g = mk(450, 185);
      const X = e => 60 + log10(e / .01) / 5 * 360, Y = p => 160 - log10(p / 1) / 5 * 140; g.axes(60, 160, 380, 150, "Wh/kg", "W/kg"); g.text(250, 22, "log–log scales", "grey", 10, "middle");
      const blob = (x1, x2, y1, y2, c, lab) => { g.poly([[X(x1), Y(y1)], [X(x2), Y(y1) - 10], [X(x2), Y(y2)], [X(x1), Y(y2) + 10]], c, { fill: "rgba(0,0,0,.04)", fillStyle: "solid" }); g.text((X(x1) + X(x2)) / 2, (Y(y1) + Y(y2)) / 2 + 4, lab, c, 11, "middle", "700"); };
      blob(.01, .1, 20000, 90000, "purple", "capacitor"); blob(1, 10, 1000, 15000, "red", "supercap");
      blob(25, 45, 50, 400, "orange", "lead-acid"); blob(90, 250, 200, 2000, "blue", "Li-ion"); blob(300, 1000, 3, 300, "green", "fuel cell");
      [.01, 1, 100].forEach(e => g.text(X(e), 175, String(e), "black", 10, "middle"));
      return g.svg; },

    // ---------------- Ch18 ----------------
    resmart() { const g = mk(450, 180);
      g.circle(225, 92, 92, "purple", { fill: "#efe6fa", fillStyle: "solid" }); g.text(225, 88, "control &", "purple", 11, "middle", "700"); g.text(225, 102, "communication", "purple", 11, "middle", "700");
      const nodes = [[70, 30, "power plant", "black"], [225, 18, "wind farm", "green"], [380, 30, "solar PV", "orange"], [70, 155, "homes · smart meter", "blue"], [225, 168, "EV · V2G", "red"], [380, 155, "storage", "purple"]];
      nodes.forEach(n => { g.text(n[0], n[1], n[2], n[3], 12, "middle", "700"); const dx = 225 - n[0], dy = 92 - n[1], L = sqrt(dx * dx + dy * dy); g.arrow(n[0] + dx / L * 26, n[1] + dy / L * 14, 225 - dx / L * 50, 92 - dy / L * 50, n[3], { strokeWidth: 1.4 }); g.arrow(225 - dx / L * 52, 92 - dy / L * 52, n[0] + dx / L * 30, n[1] + dy / L * 16, n[3], { strokeWidth: 1 }); });
      return g.svg; },
    remicro() { const g = mk(450, 165);
      g.text(30, 40, "grid", "black", 13, "middle", "700"); g.line(50, 36, 110, 36, "black", { strokeWidth: 2 });
      box(g, 110, 20, 70, 32, "PCC switch", "red", 10); g.line(180, 36, 225, 36, "black", { strokeWidth: 2 }); g.line(225, 36, 225, 140, "blue", { strokeWidth: 4 }); g.text(236, 152, "microgrid bus", "blue", 11, "start", "700");
      [[40, "PV", "orange"], [72, "wind", "green"], [104, "battery", "purple"]].forEach(p => { g.line(225, p[0] + 16, 260, p[0] + 16, "black"); box(g, 260, p[0], 70, 30, p[1], p[2], 11); });
      [[60, "diesel", "grey"], [100, "loads", "black"]].forEach(p => { g.line(225, p[0] + 15, 190, p[0] + 15, "black"); box(g, 120, p[0], 70, 30, p[1], p[2], 11); });
      box(g, 350, 72, 90, 30, "MG controller", "red", 10);
      g.text(80, 150, "grid-connected ⇄ islanded", "red", 11, "middle", "700");
      return g.svg; },

    refs() { const g = mk(450, 150);
      sun(g, 45, 40, 18); g.text(45, 90, "1367 W/m²", "orange", 12, "middle", "700");
      box(g, 100, 18, 150, 34, "η = P" + sub("m") + "/(G A)", "blue", 13); box(g, 270, 18, 165, 34, "P = ½ ρ A v³ C" + sub("p"), "green", 13);
      box(g, 100, 64, 150, 34, "P = 9.81 Q H η", "purple", 13); box(g, 270, 64, 165, 34, "E = ½ C V²", "red", 13);
      box(g, 100, 110, 150, 34, "FF = V" + sub("m") + "I" + sub("m") + "/V" + sub("oc") + "I" + sub("sc"), "blue", 12); box(g, 270, 110, 165, 34, "Betz 16/27 = 0.593", "orange", 13);
      return g.svg; }
  });
})();
