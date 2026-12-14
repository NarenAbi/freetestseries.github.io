// Hand-drawn figures for the Electromagnetic Fields notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, PI = Math.PI, sqrt = Math.sqrt;
  const sub = (s, rest = "") => `<tspan font-size='10' dy='3'>${s}</tspan><tspan dy='-3'>${rest}</tspan>`;
  const sup = (s, rest = "") => `<tspan font-size='10' dy='-6'>${s}</tspan><tspan dy='6'>${rest}</tspan>`;

  // ---------------- local helpers ----------------
  function charge(g, x, y, s = "+", c = "red", d = 26) { g.circle(x, y, d, c, { fill: c === "red" ? "rgba(214,58,47,.15)" : "rgba(29,61,143,.15)", fillStyle: "solid" }); g.text(x, y + 6, s, c, 18, "middle", "700"); return g; }
  function radial(g, x, y, r1, r2, n, c = "red", out = true, a0 = 0) {
    for (let i = 0; i < n; i++) { const a = a0 + 2 * PI * i / n, X1 = x + r1 * cos(a), Y1 = y + r1 * sin(a), X2 = x + r2 * cos(a), Y2 = y + r2 * sin(a);
      out ? g.arrow(X1, Y1, X2, Y2, c, { strokeWidth: 1.3 }) : g.arrow(X2, Y2, X1, Y1, c, { strokeWidth: 1.3 }); }
    return g;
  }
  function dotIn(g, x, y, c = "blue") { g.circle(x, y, 18, c); g.dot(x, y, c); return g; } // out of page
  function crossIn(g, x, y, c = "blue") { g.circle(x, y, 18, c); g.line(x - 5, y - 5, x + 5, y + 5, c).line(x - 5, y + 5, x + 5, y - 5, c); return g; } // into page
  function arcA(g, cx, cy, r, a1, a2, c = "green", arrowEnd = true) { // arc drawn by points (angles in radians, y up)
    const p = []; for (let i = 0; i <= 30; i++) { const a = a1 + (a2 - a1) * i / 30; p.push([cx + r * cos(a), cy - r * sin(a)]); }
    g.path(p, c, { strokeWidth: 1.6 });
    if (arrowEnd) { const a = a2, d = Math.sign(a2 - a1); const tx = cx + r * cos(a), ty = cy - r * sin(a); const ux = -sin(a) * d, uy = -cos(a) * d;
      g.line(tx, ty, tx - 8 * ux + 5 * uy, ty - 8 * uy - 5 * ux, c).line(tx, ty, tx - 8 * ux - 5 * uy, ty - 8 * uy + 5 * ux, c); }
    return g;
  }
  function coil(g, x, y, w, n, h, c = "orange") { const s = w / n; for (let i = 0; i < n; i++) g.svg.appendChild(g.rc.ellipse(x + s * i + s / 2, y, s, h, { stroke: INK[c] || c, strokeWidth: 1.5, roughness: .5 })); return g; }

  NB.add({
    emcover() { const g = mk(440, 190);
      charge(g, 90, 95, "+"); radial(g, 90, 95, 18, 62, 12, "red");
      g.text(90, 182, "E = Q / 4πε₀r²", "red", 15, "middle", "700");
      g.line(250, 20, 250, 165, "blue", { strokeWidth: 3 }); g.arrow(250, 60, 250, 30, "blue", { strokeWidth: 2.4 }); g.text(258, 30, "I", "blue", 16, "start", "700");
      [24, 44, 64].forEach((r, i) => { g.svg.appendChild(g.rc.ellipse(250, 110, 2 * r, r * .7, { stroke: INK.green, strokeWidth: 1.4, roughness: .5, seed: 40 + i })); });
      g.arrow(250 + 64 - 2, 110 + 4, 250 + 60, 110 + 12, "green"); g.text(330, 102, "H", "green", 16, "start", "700");
      g.text(340, 150, "∮H·dl = I", "green", 15, "start", "700"); g.text(340, 175, "∇·D = ρ", "purple", 15, "start", "700"); return g.svg; },

    // ---------------- Ch1 ----------------
    coords() { const g = mk(450, 170);
      // cartesian
      g.arrow(70, 115, 70, 25).arrow(70, 115, 135, 135).arrow(70, 115, 20, 140); g.text(72, 20, "z", "black", 13, "start").text(140, 140, "y", "black", 13, "start").text(14, 148, "x", "black", 13);
      g.dot(105, 70, "red"); g.dash(105, 70, 105, 132); g.text(112, 66, "P(x,y,z)", "red", 12, "start"); g.text(75, 165, "Cartesian", "blue", 13, "middle", "700");
      // cylindrical
      g.svg.appendChild(g.rc.ellipse(225, 120, 90, 26, { stroke: INK.grey, strokeWidth: 1.2, roughness: .4 })); g.svg.appendChild(g.rc.ellipse(225, 50, 90, 26, { stroke: INK.grey, strokeWidth: 1.2, roughness: .4 }));
      g.line(180, 50, 180, 120, "grey").line(270, 50, 270, 120, "grey"); g.arrow(225, 120, 225, 22); g.text(230, 22, "z", "black", 13, "start");
      g.line(225, 120, 262, 128, "red"); g.text(242, 142, "ρ", "red", 13); g.dot(262, 80, "red"); g.dash(262, 80, 262, 128); g.text(268, 76, "(ρ,φ,z)", "red", 12, "start"); g.text(225, 165, "Cylindrical", "blue", 13, "middle", "700");
      // spherical
      g.circle(375, 85, 110, "grey"); g.arrow(375, 85, 375, 22); g.text(380, 22, "z", "black", 13, "start"); g.line(375, 85, 410, 45, "red"); g.dot(410, 45, "red");
      g.text(398, 70, "r", "red", 13); arcA(g, 375, 85, 20, PI / 2, PI / 4, "purple", false); g.text(386, 60, "θ", "purple", 12); g.text(416, 40, "(r,θ,φ)", "red", 12, "start"); g.text(375, 165, "Spherical", "blue", 13, "middle", "700"); return g.svg; },
    dotcross() { const g = mk(440, 150);
      g.arrow(40, 120, 150, 120, "blue").arrow(40, 120, 110, 50, "red"); g.text(155, 125, "B", "blue", 14, "start").text(114, 46, "A", "red", 14, "start");
      g.dash(110, 50, 110, 120); g.text(75, 142, "A·B = AB cos θ (scalar)", "black", 12); arcA(g, 40, 120, 25, 0, PI / 4, "purple", false); g.text(72, 112, "θ", "purple", 12);
      g.arrow(270, 120, 380, 120, "red").arrow(270, 120, 320, 80, "blue").arrow(270, 120, 270, 25, "green", { strokeWidth: 2.2 });
      g.text(385, 125, "A", "red", 14, "start").text(326, 78, "B", "blue", 14, "start").text(276, 25, "A × B", "green", 14, "start", "700");
      g.text(330, 142, "|A×B| = AB sin θ, ⊥ to both", "black", 12); return g.svg; },
    divcurl() { const g = mk(450, 140);
      charge(g, 60, 65, "+", "red", 20); radial(g, 60, 65, 14, 48, 8, "red"); g.text(60, 132, "∇·A > 0 source", "red", 12);
      charge(g, 175, 65, "−", "blue", 20); radial(g, 175, 65, 14, 48, 8, "blue", false); g.text(175, 132, "∇·A < 0 sink", "blue", 12);
      arcA(g, 300, 65, 34, PI * .1, PI * 1.9, "green"); arcA(g, 300, 65, 18, PI * .2, PI * 1.8, "green"); g.text(300, 132, "∇×A ≠ 0 circulation", "green", 12);
      [40, 65, 90].forEach(y => g.arrow(375, y, 440, y, "purple", { strokeWidth: 1.4 })); g.text(408, 132, "uniform: both 0", "purple", 12); return g.svg; },

    // ---------------- Ch2 ----------------
    coulombF() { const g = mk(440, 130);
      charge(g, 110, 40, "+"); charge(g, 250, 40, "+"); g.arrow(96, 40, 50, 40, "purple", { strokeWidth: 2.2 }); g.arrow(264, 40, 310, 40, "purple", { strokeWidth: 2.2 });
      g.text(180, 30, "like charges repel", "black", 12); g.dash(124, 50, 236, 50); g.text(180, 64, "r", "black", 13);
      charge(g, 110, 100, "+"); charge(g, 250, 100, "−", "blue"); g.arrow(124, 100, 166, 100, "purple", { strokeWidth: 2.2 }); g.arrow(236, 100, 194, 100, "purple", { strokeWidth: 2.2 });
      g.text(180, 124, "unlike charges attract", "black", 12); g.text(390, 75, "F ∝ Q₁Q₂/r²", "red", 15, "middle", "700"); return g.svg; },
    Edist() { const g = mk(450, 170);
      // line charge
      g.line(40, 15, 40, 140, "red", { strokeWidth: 3 }); for (let y = 25; y < 140; y += 18) g.text(30, y + 4, "+", "red", 12);
      [40, 75, 110].forEach(y => g.arrow(46, y, 105, y, "purple")); g.text(75, 162, "line: ρ_L/2πε₀ρ".replace("ρ_L", "ρ" + sub("L")), "purple", 12);
      // ring
      g.svg.appendChild(g.rc.ellipse(195, 80, 30, 100, { stroke: INK.red, strokeWidth: 2, roughness: .4 })); g.arrow(195, 80, 280, 80, "black", { strokeWidth: 1 }); g.text(284, 84, "z", "black", 12, "start");
      g.dot(250, 80, "purple"); g.arrow(250, 80, 275, 66, "purple"); g.text(245, 162, "ring: 0 at centre", "purple", 12);
      // sheet
      g.poly([[350, 20], [380, 5], [380, 135], [350, 150]], "red", { fill: "rgba(214,58,47,.12)", fillStyle: "solid" });
      [45, 80, 115].forEach(y => { g.arrow(382, y - 8, 430, y - 8, "purple"); g.arrow(348, y, 305, y, "purple"); }); g.text(368, 162, "sheet: ρ" + sub("s") + "/2ε₀ (const)", "purple", 12); return g.svg; },
    Eplots() { const g = mk(450, 140); const one = (x, f, label, c) => { g.axes(x, 110, 125, 95, "r", "E"); g.fn(f, .15, 1, t => x + t * 120, v => 110 - Math.min(v, 1.05) * 85, c); g.text(x + 62, 132, label, c, 12, "middle", "700"); };
      one(20, t => .04 / (t * t), "point ∝ 1/r²", "red"); one(170, t => .2 / t, "line ∝ 1/ρ", "blue"); one(320, t => .55, "sheet: constant", "green"); return g.svg; },
    dipole() { const g = mk(440, 175); const A = [170, 85], B = [270, 85];
      [26, 48, 72].forEach(h => [-1, 1].forEach(s => { const p = []; for (let i = 0; i <= 40; i++) { const t = i / 40, x = A[0] + 12 + (B[0] - A[0] - 24) * t; p.push([x, 85 + s * (h * Math.sin(PI * t) + 4)]); }
        g.curve(p, "red", { strokeWidth: 1.3 }); g.arrow(218, 85 + s * (h + 4), 226, 85 + s * (h + 4), "red", { strokeWidth: 1.3 }); }));
      g.arrow(A[0] - 13, 85, A[0] - 45, 85, "red", { strokeWidth: 1.3 }).arrow(B[0] + 45, 85, B[0] + 13, 85, "red", { strokeWidth: 1.3 });
      charge(g, A[0], A[1], "+", "red", 22); charge(g, B[0], B[1], "−", "blue", 22);
      g.arrow(245, 168, 195, 168, "purple", { strokeWidth: 2 }); g.text(258, 172, "p = Qd (from − to +)", "purple", 12, "start");
      g.text(375, 60, "V ∝ 1/r²", "purple", 14, "middle", "700").text(375, 85, "E ∝ 1/r³", "purple", 14, "middle", "700"); return g.svg; },

    // ---------------- Ch3 ----------------
    gauss3() { const g = mk(450, 160);
      charge(g, 75, 75, "+", "red", 18); g.circle(75, 75, 100, "green", { strokeLineDash: [6, 5] }); radial(g, 75, 75, 12, 58, 8, "red"); g.text(75, 152, "point → sphere", "green", 12, "middle", "700");
      g.line(225, 15, 225, 135, "red", { strokeWidth: 3 }); g.svg.appendChild(g.rc.ellipse(225, 30, 70, 18, { stroke: INK.green, strokeWidth: 1.4, roughness: .4 })); g.svg.appendChild(g.rc.ellipse(225, 120, 70, 18, { stroke: INK.green, strokeWidth: 1.4, roughness: .4 }));
      g.line(190, 30, 190, 120, "green").line(260, 30, 260, 120, "green"); g.arrow(262, 75, 292, 75, "red"); g.text(225, 152, "line → cylinder", "green", 12, "middle", "700");
      g.line(320, 75, 440, 75, "red", { strokeWidth: 3 }); g.rect(360, 45, 40, 60, "green", { strokeLineDash: [6, 5] }); g.arrow(380, 45, 380, 18, "red").arrow(380, 105, 380, 132, "red"); g.text(380, 152, "sheet → pillbox", "green", 12, "middle", "700"); return g.svg; },
    sphereE() { const g = mk(450, 150);
      g.axes(30, 115, 180, 95, "r", "E"); g.dash(95, 115, 95, 35); g.text(95, 132, "a", "black", 13);
      g.fn(t => t, 0, 1, t => 30 + t * 65, v => 115 - v * 70, "red"); g.fn(t => 1 / (t * t), 1, 2.6, t => 30 + t * 65, v => 115 - v * 70, "red");
      g.text(120, 22, "uniform volume charge", "red", 12, "middle", "700"); g.text(60, 60, "∝ r", "red", 12).text(160, 80, "∝ 1/r²", "red", 12);
      g.axes(255, 115, 180, 95, "r", "E"); g.dash(320, 115, 320, 35); g.text(320, 132, "a", "black", 13);
      g.line(255, 113, 320, 113, "blue", { strokeWidth: 2.4 }); g.fn(t => 1 / (t * t), 1, 2.6, t => 255 + t * 65, v => 115 - v * 70, "blue");
      g.text(345, 22, "conducting sphere / shell", "blue", 12, "middle", "700"); g.text(287, 104, "E = 0", "blue", 12); return g.svg; },

    // ---------------- Ch4 ----------------
    equip() { const g = mk(440, 160);
      charge(g, 110, 80, "+", "red", 20); [40, 70, 100, 130].forEach(d => g.circle(110, 80, d, "green", { strokeLineDash: [5, 5] })); radial(g, 110, 80, 13, 74, 8, "red", true, PI / 8);
      g.text(110, 158, "equipotentials ⊥ field lines", "green", 12);
      g.axes(250, 130, 180, 110, "r", "V"); g.dash(310, 130, 310, 40); g.text(310, 147, "a", "black", 13); g.line(250, 50, 310, 50, "blue", { strokeWidth: 2.4 });
      g.fn(t => 1 / t, 1, 3, t => 250 + t * 60, v => 130 - v * 80, "blue"); g.text(278, 42, "const", "blue", 12); g.text(380, 100, "∝ 1/r", "blue", 12); g.text(345, 158, "conducting sphere", "blue", 12); return g.svg; },
    work() { const g = mk(440, 120);
      [30, 60, 90].forEach(y => g.arrow(20, y, 200, y, "red", { strokeWidth: 1.3 })); g.text(110, 112, "uniform E", "red", 12);
      g.dot(160, 60, "blue"); g.dot(60, 60, "blue"); g.text(160, 50, "A", "blue", 13).text(60, 50, "B", "blue", 13);
      g.text(320, 40, "Against E → W > 0", "black", 13).text(320, 65, "Along E → W < 0", "black", 13).text(320, 90, "⊥ E (equipotential) → W = 0", "green", 13); return g.svg; },

    // ---------------- Ch5 ----------------
    conductor() { const g = mk(440, 150);
      [35, 75, 115].forEach(y => { g.arrow(10, y, 120, y, "red"); g.arrow(320, y, 430, y, "red"); });
      g.rect(140, 25, 160, 100, "blue", { fill: "rgba(29,61,143,.07)", fillStyle: "solid" });
      for (let y = 35; y < 120; y += 18) { g.text(150, y + 4, "−", "blue", 15); g.text(290, y + 4, "+", "red", 15); }
      g.text(220, 70, "E = 0, ρ" + sub("v") + " = 0", "blue", 14, "middle", "700"); g.text(220, 92, "V = constant", "blue", 13); g.text(220, 145, "charges sit on the surface; E ⊥ surface", "black", 12); return g.svg; },

    // ---------------- Ch6 ----------------
    refract() { const g = mk(440, 170);
      g.line(20, 85, 250, 85, "black", { strokeWidth: 2 }); g.text(30, 40, "ε₁", "blue", 16, "start").text(30, 130, "ε₂", "blue", 16, "start");
      g.dash(140, 10, 140, 160); g.arrow(80, 20, 140, 85, "red", { strokeWidth: 2.2 }); g.arrow(140, 85, 175, 160, "red", { strokeWidth: 2.2 });
      g.text(120, 40, "θ₁", "purple", 13); g.text(162, 132, "θ₂", "purple", 13);
      g.text(345, 50, "E" + sub("1t") + " = E" + sub("2t"), "green", 14, "middle", "700").text(345, 78, "D" + sub("1n") + " − D" + sub("2n") + " = ρ" + sub("s"), "green", 14, "middle", "700");
      g.text(345, 110, "tan θ₁ / tan θ₂ = ε₁ / ε₂", "red", 14, "middle", "700").text(345, 135, "(θ from the normal)", "grey", 12); return g.svg; },
    image() { const g = mk(440, 170);
      g.line(30, 85, 260, 85, "black", { strokeWidth: 2.4 }); for (let x = 34; x < 260; x += 14) g.line(x, 85, x - 8, 93, "grey");
      charge(g, 145, 30, "+"); charge(g, 145, 140, "−", "blue"); g.dash(145, 43, 145, 127); g.text(156, 60, "h", "black", 13, "start").text(156, 115, "h", "black", 13, "start");
      g.text(205, 78, "grounded plane, V = 0", "black", 11); g.text(145, 166, "image −Q (below)", "blue", 12);
      g.text(355, 60, "Field above plane =", "black", 13).text(355, 82, "field of Q and −Q", "black", 13).text(355, 112, "F = Q²/4πε(2h)²", "red", 14, "middle", "700").text(355, 135, "(attraction)", "grey", 12); return g.svg; },

    // ---------------- Ch8 ----------------
    pplate() { const g = mk(450, 160);
      g.line(30, 30, 160, 30, "red", { strokeWidth: 3 }).line(30, 110, 160, 110, "blue", { strokeWidth: 3 }); for (let x = 40; x < 160; x += 20) g.arrow(x, 34, x, 106, "red", { strokeWidth: 1.1 });
      g.text(95, 24, "+Q", "red", 13).text(95, 128, "−Q", "blue", 13); g.text(172, 74, "d", "black", 14, "start"); g.text(95, 152, "C = εA/d", "purple", 14, "middle", "700");
      // series dielectrics
      g.rect(220, 30, 90, 40, "green", { fill: "rgba(19,134,111,.12)", fillStyle: "solid" }); g.rect(220, 70, 90, 40, "orange", { fill: "rgba(224,123,0,.12)", fillStyle: "solid" });
      g.text(265, 55, "ε₁, d₁", "green", 12).text(265, 95, "ε₂, d₂", "orange", 12); g.text(265, 130, "layers: series", "black", 12);
      g.rect(340, 30, 45, 80, "green", { fill: "rgba(19,134,111,.12)", fillStyle: "solid" }); g.rect(385, 30, 45, 80, "orange", { fill: "rgba(224,123,0,.12)", fillStyle: "solid" });
      g.text(362, 74, "ε₁A₁", "green", 11).text(407, 74, "ε₂A₂", "orange", 11); g.text(385, 130, "side by side: parallel", "black", 12); return g.svg; },
    coaxsph() { const g = mk(450, 160);
      g.circle(100, 75, 120, "blue", { strokeWidth: 2.4 }); g.circle(100, 75, 40, "red", { strokeWidth: 2.4, fill: "rgba(214,58,47,.15)", fillStyle: "solid" });
      radial(g, 100, 75, 22, 58, 8, "purple"); g.line(100, 75, 120, 75, "black"); g.text(108, 70, "a", "black", 12); g.line(100, 75, 100, 135, "black"); g.text(106, 120, "b", "black", 12, "start");
      g.text(100, 155, "coaxial: 2πεL / ln(b/a)", "purple", 13, "middle", "700");
      g.circle(330, 75, 120, "blue", { strokeWidth: 2.4 }); g.circle(330, 75, 50, "red", { strokeWidth: 2.4, fill: "rgba(214,58,47,.15)", fillStyle: "solid" });
      radial(g, 330, 75, 27, 58, 8, "purple"); g.text(330, 155, "spherical: 4πεab / (b − a)", "purple", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch9 ----------------
    biot() { const g = mk(440, 170);
      g.line(70, 10, 70, 160, "blue", { strokeWidth: 3 }); g.arrow(70, 130, 70, 100, "blue", { strokeWidth: 2.4 }); g.text(58, 118, "I", "blue", 14, "end", "700");
      g.line(70, 70, 70, 95, "red", { strokeWidth: 4 }); g.text(58, 86, "dl", "red", 13, "end");
      g.dot(220, 40, "purple"); g.arrow(70, 82, 218, 42, "purple"); g.text(150, 50, "R", "purple", 14); arcA(g, 70, 82, 30, PI / 2, .26, "green", false); g.text(98, 62, "α", "green", 13);
      crossIn(g, 220, 40, "orange"); g.text(232, 30, "dH (into page)", "orange", 12, "start");
      g.text(330, 105, "dH = I dl sin α / 4πR²", "red", 14, "middle", "700"); g.text(330, 130, "direction: dl × a" + sub("R"), "black", 12); return g.svg; },
    finwire() { const g = mk(440, 160);
      g.line(70, 20, 70, 145, "blue", { strokeWidth: 3 }); g.arrow(70, 120, 70, 90, "blue", { strokeWidth: 2.4 }); g.text(58, 100, "I", "blue", 14, "end", "700");
      g.dot(190, 85, "purple"); g.dash(70, 85, 190, 85); g.text(130, 100, "ρ", "black", 13); g.line(190, 85, 70, 20, "green").line(190, 85, 70, 145, "green");
      g.text(166, 68, "α₁", "red", 13).text(166, 110, "α₂", "red", 13);
      g.text(320, 60, "H = (I/4πρ)(sin α₁ + sin α₂)", "red", 13, "middle", "700"); g.text(320, 85, "α from the perpendicular", "grey", 12); g.text(320, 112, "infinite: I/2πρ", "blue", 13).text(320, 134, "semi-infinite: I/4πρ", "blue", 13); return g.svg; },
    loopaxis() { const g = mk(440, 160);
      g.svg.appendChild(g.rc.ellipse(90, 80, 40, 110, { stroke: INK.blue, strokeWidth: 2.4, roughness: .4 })); g.arrow(98, 33, 106, 42, "blue"); g.text(108, 30, "I", "blue", 13, "start");
      g.arrow(90, 80, 230, 80, "black", { strokeWidth: 1 }); g.text(234, 84, "z", "black", 12, "start"); g.arrow(180, 80, 220, 80, "green", { strokeWidth: 2.6 }); g.text(200, 70, "H", "green", 14, "middle", "700");
      g.line(90, 80, 90, 25, "red"); g.text(82, 55, "a", "red", 12, "end");
      g.text(335, 55, "H = Ia² / 2(a² + z²)" + sup("3/2"), "red", 13, "middle", "700"); g.text(335, 85, "centre (z = 0): I/2a", "blue", 13).text(335, 110, "N turns: NI/2a", "blue", 13).text(335, 135, "arc of angle θ: Iθ/4πa", "blue", 13); return g.svg; },

    // ---------------- Ch10 ----------------
    amperian() { const g = mk(440, 150);
      dotIn(g, 90, 75, "blue"); g.text(90, 100, "I", "blue", 13); g.circle(90, 75, 100, "green", { strokeLineDash: [6, 5] }); arcA(g, 90, 75, 50, PI * .3, PI * .7, "green"); g.text(90, 18, "H", "green", 14, "middle", "700");
      g.text(90, 145, "H·2πρ = I", "green", 13, "middle", "700");
      g.axes(250, 120, 180, 95, "ρ", "H"); g.dash(305, 120, 305, 40); g.text(305, 137, "a", "black", 13);
      g.fn(t => t, 0, 1, t => 250 + t * 55, v => 120 - v * 75, "red"); g.fn(t => 1 / t, 1, 3.1, t => 250 + t * 55, v => 120 - v * 75, "red");
      g.text(268, 70, "∝ ρ", "red", 12).text(390, 85, "∝ 1/ρ", "red", 12); g.text(340, 22, "solid wire, radius a", "red", 12, "middle", "700"); return g.svg; },
    soltor() { const g = mk(450, 150);
      coil(g, 20, 70, 170, 10, 60); g.arrow(40, 70, 170, 70, "green", { strokeWidth: 2.4 }); g.text(105, 62, "H = nI (inside)", "green", 13, "middle", "700"); g.text(105, 125, "long solenoid, n = N/l", "black", 12);
      g.circle(340, 70, 120, "orange", { strokeWidth: 3 }); g.circle(340, 70, 60, "orange", { strokeWidth: 3 }); for (let i = 0; i < 14; i++) { const a = 2 * PI * i / 14; g.line(340 + 28 * cos(a), 70 + 28 * sin(a), 340 + 62 * cos(a), 70 + 62 * sin(a), "orange", { strokeWidth: 1 }); }
      arcA(g, 340, 70, 45, PI * .65, PI * .35, "green"); g.text(340, 145, "toroid: H = NI/2πρ, 0 outside", "black", 12); return g.svg; },
    coaxH() { const g = mk(440, 140);
      g.axes(40, 110, 260, 90, "ρ", "H"); const a = 1, b = 2.4, c = 2.9, X = t => 40 + t * 70, Y = v => 110 - v * 75;
      g.fn(t => t, 0, a, X, Y, "red"); g.fn(t => 1 / t, a, b, X, Y, "red"); g.fn(t => (1 / t) * (c * c - t * t) / (c * c - b * b), b, c, X, Y, "red"); g.line(X(c), 110, X(3.6), 110, "red", { strokeWidth: 2.4 });
      [["a", a], ["b", b], ["c", c]].forEach(([l, v]) => { g.dash(X(v), 110, X(v), 30); g.text(X(v), 127, l, "black", 13); });
      g.text(370, 55, "coaxial cable", "red", 13, "middle", "700").text(370, 80, "H = 0 outside", "black", 12).text(370, 100, "(net current 0)", "grey", 12); return g.svg; },

    // ---------------- Ch11 ----------------
    fleming() { const g = mk(450, 175);
      const hand = (x, t, a, b, c) => { g.text(x + 30, 16, t, "black", 13, "middle", "700");
        g.arrow(x, 120, x, 45, "red", { strokeWidth: 2.4 }).arrow(x, 120, x + 85, 120, "blue", { strokeWidth: 2.4 }).arrow(x, 120, x + 50, 85, "green", { strokeWidth: 2.4 });
        g.text(x - 6, 52, a, "red", 12, "end").text(x + 55, 140, b, "blue", 12, "middle").text(x + 56, 82, c, "green", 12, "start"); };
      hand(95, "LEFT hand · motor", "Thumb: F", "Forefinger: B", "Middle: I"); hand(305, "RIGHT hand · generator", "Thumb: u", "Forefinger: B", "Middle: e");
      g.text(225, 168, "all three mutually perpendicular", "grey", 12); return g.svg; },
    parwires() { const g = mk(440, 140);
      dotIn(g, 60, 70, "blue"); dotIn(g, 140, 70, "blue"); g.arrow(72, 70, 92, 70, "purple", { strokeWidth: 2.4 }).arrow(128, 70, 108, 70, "purple", { strokeWidth: 2.4 }); g.text(100, 115, "same direction: attract", "black", 12);
      dotIn(g, 260, 70, "blue"); crossIn(g, 340, 70, "red"); g.arrow(248, 70, 222, 70, "purple", { strokeWidth: 2.4 }).arrow(352, 70, 378, 70, "purple", { strokeWidth: 2.4 }); g.text(300, 115, "opposite: repel", "black", 12);
      g.text(220, 22, "F/L = μ₀ I₁ I₂ / 2πd", "red", 15, "middle", "700"); return g.svg; },
    circmotion() { const g = mk(440, 150);
      for (let x = 30; x < 220; x += 30) for (let y = 20; y < 140; y += 30) crossIn(g, x, y, "grey");
      g.circle(125, 80, 100, "red", { strokeWidth: 2 }); g.dot(175, 80, "blue"); g.arrow(175, 80, 175, 45, "blue", { strokeWidth: 2.2 }); g.text(182, 50, "u", "blue", 13, "start"); g.arrow(175, 80, 145, 80, "purple", { strokeWidth: 2.2 }); g.text(150, 72, "F", "purple", 13);
      g.text(335, 50, "r = mu / QB", "red", 15, "middle", "700").text(335, 78, "ω = QB / m", "red", 15, "middle", "700").text(335, 108, "F ⊥ u → no work, KE const", "black", 12); return g.svg; },
    torque() { const g = mk(440, 140);
      [30, 70, 110].forEach(y => g.arrow(20, y, 220, y, "grey", { strokeWidth: 1.1 })); g.text(220, 135, "B", "grey", 13);
      g.rect(80, 40, 80, 60, "blue", { strokeWidth: 2.4 }); g.arrow(120, 70, 120, 20, "purple", { strokeWidth: 2.4 }); g.text(126, 22, "m (normal)", "purple", 12, "start");
      g.text(335, 45, "T = m × B", "red", 15, "middle", "700").text(335, 72, "|T| = N I A B sin θ", "red", 14, "middle", "700").text(335, 100, "θ: normal ↔ B", "grey", 12).text(335, 122, "max when loop plane ∥ B", "black", 12); return g.svg; },

    // ---------------- Ch12 ----------------
    BHmat() { const g = mk(440, 150);
      g.axes(40, 120, 200, 105, "H", "B"); g.fn(t => 1 - exp(-4 * t), 0, 1, t => 40 + t * 190, v => 120 - v * 90, "red"); g.line(40, 120, 230, 90, "blue"); g.line(40, 120, 230, 96, "green", { strokeLineDash: [6, 4] });
      g.text(110, 22, "ferro (μ" + sub("r") + " ≫ 1, saturates)", "red", 12).text(205, 82, "para", "blue", 12).text(205, 112, "dia", "green", 12);
      g.text(340, 55, "μ" + sub("r") + " = 1 + χ" + sub("m"), "purple", 15, "middle", "700").text(340, 85, "dia: χ" + sub("m") + " < 0", "green", 13).text(340, 108, "para: χ" + sub("m") + " small > 0", "blue", 13).text(340, 131, "ferro: χ" + sub("m") + " ≫ 1", "red", 13); return g.svg; },
    hyst() { const g = mk(450, 170);
      const loop = (cx, wx, c, label) => { const X = h => cx + h, Y = b => 85 - b;
        const up = [], dn = []; for (let i = 0; i <= 40; i++) { const h = -wx * 2 + 4 * wx * i / 40; up.push([X(h), Y(60 * Math.tanh((h - wx * .6) / (wx * .55)))]); dn.push([X(-h), Y(-60 * Math.tanh((h - wx * .6) / (wx * .55)))]); }
        g.curve(up, c).curve(dn, c); g.text(cx, 165, label, c, 12, "middle", "700"); };
      g.arrow(10, 85, 210, 85, "grey").arrow(110, 160, 110, 10, "grey"); g.text(208, 100, "H", "grey", 12).text(118, 14, "B", "grey", 12, "start");
      loop(110, 22, "red", "hard: wide (magnets)"); g.text(122, 44, "B" + sub("r"), "red", 12, "start"); g.text(66, 100, "−H" + sub("c"), "red", 12);
      g.arrow(240, 85, 440, 85, "grey").arrow(340, 160, 340, 10, "grey"); loop(340, 8, "blue", "soft: narrow (cores)");
      g.text(390, 30, "area = loss/cycle", "purple", 12); return g.svg; },
    magcirc() { const g = mk(440, 170);
      g.rect(30, 20, 190, 130, "grey", { strokeWidth: 2 }); g.rect(65, 55, 120, 60, "grey", { strokeWidth: 2 });
      g.svg.appendChild(g.rc.rectangle(30, 20, 35, 130, { fill: "rgba(138,143,158,.25)", fillStyle: "hachure", hachureGap: 6, stroke: "none", seed: 77 }));
      g.svg.appendChild(g.rc.rectangle(185, 20, 35, 52, { fill: "rgba(138,143,158,.25)", fillStyle: "hachure", hachureGap: 6, stroke: "none", seed: 78 }));
      g.svg.appendChild(g.rc.rectangle(185, 82, 35, 68, { fill: "rgba(138,143,158,.25)", fillStyle: "hachure", hachureGap: 6, stroke: "none", seed: 79 }));
      g.line(183, 72, 222, 72, "black", { strokeWidth: 2 }).line(183, 82, 222, 82, "black", { strokeWidth: 2 }); g.text(230, 81, "air gap l" + sub("g"), "black", 12, "start");
      for (let y = 40; y < 135; y += 12) g.line(22, y, 73, y + 6, "orange", { strokeWidth: 1.6 }); g.text(16, 92, "N", "orange", 14, "end", "700");
      g.arrow(125, 37, 160, 37, "green", { strokeWidth: 2.2 }); g.text(125, 31, "φ", "green", 14);
      g.text(345, 105, "F = NI = φ (S" + sub("i") + " + S" + sub("g") + ")", "red", 13, "middle", "700").text(345, 130, "S = l / μ₀μ" + sub("r") + "A", "red", 13, "middle", "700").text(345, 152, "gap needs most of the AT", "grey", 12); return g.svg; },
    analogy() { const g = mk(440, 120);
      g.vsrc(50, 25, 100, "V").line(50, 25, 120, 25).res(120, 25, 200, 25).line(200, 25, 200, 100).line(200, 100, 50, 100); g.text(160, 15, "R", "blue", 13); g.arrow(80, 40, 110, 40, "red"); g.text(95, 56, "I", "red", 13); g.text(125, 118, "V = I R", "black", 13);
      g.circle(290, 62, 30, "orange"); g.text(290, 67, "NI", "orange", 12); g.line(290, 25, 290, 47).line(290, 77, 290, 100).line(290, 25, 340, 25).res(340, 25, 410, 25, "green").line(410, 25, 410, 100).line(410, 100, 290, 100);
      g.text(375, 15, "S", "green", 13); g.arrow(310, 40, 335, 40, "green"); g.text(322, 56, "φ", "green", 13); g.text(350, 118, "F = φ S", "black", 13); return g.svg; },

    // ---------------- Ch13 ----------------
    faraday() { const g = mk(440, 150);
      coil(g, 170, 70, 120, 7, 70); g.line(170, 70, 170, 125).line(290, 70, 290, 125).line(170, 125, 205, 125).line(255, 125, 290, 125); g.circle(230, 125, 40, "blue"); g.text(230, 130, "G", "blue", 14, "middle", "700");
      g.rect(40, 55, 90, 30, "red", { fill: "rgba(214,58,47,.15)", fillStyle: "solid" }); g.text(62, 76, "N", "red", 15, "middle", "700").text(110, 76, "S", "blue", 15, "middle", "700"); g.arrow(60, 40, 110, 40, "purple", { strokeWidth: 2.2 }); g.text(85, 32, "move in", "purple", 12);
      g.text(370, 50, "e = −N dφ/dt", "red", 15, "middle", "700").text(370, 78, "Lenz: induced current", "black", 12).text(370, 96, "opposes the change", "black", 12).text(370, 120, "(near end becomes N)", "grey", 12); return g.svg; },
    motional() { const g = mk(440, 150);
      for (let x = 50; x < 260; x += 34) for (let y = 30; y < 130; y += 32) dotIn(g, x, y, "grey");
      g.line(20, 20, 280, 20, "black", { strokeWidth: 2.4 }).line(20, 130, 280, 130, "black", { strokeWidth: 2.4 }).res(20, 20, 20, 130, "black");
      g.line(200, 15, 200, 135, "red", { strokeWidth: 4 }); g.arrow(205, 75, 250, 75, "purple", { strokeWidth: 2.4 }); g.text(256, 80, "u", "purple", 14, "start"); g.text(192, 148, "rod l", "red", 12);
      g.text(360, 55, "e = B l u", "red", 16, "middle", "700").text(360, 82, "= ∮(u × B)·dl", "black", 13).text(360, 108, "dynamically induced", "grey", 12); return g.svg; },
    coupled() { const g = mk(450, 150);
      g.ind(40, 30, 40, 110, "blue"); g.ind(120, 30, 120, 110, "blue"); g.dot(28, 38, "red"); g.dot(108, 38, "red"); g.text(80, 70, "M", "purple", 14);
      g.text(10, 75, "L₁", "blue", 13, "start").text(132, 75, "L₂", "blue", 13, "start"); g.text(80, 140, "dots: same polarity ends", "black", 12);
      g.text(315, 35, "aiding: L₁ + L₂ + 2M", "red", 13, "middle", "700").text(315, 60, "opposing: L₁ + L₂ − 2M", "blue", 13, "middle", "700").text(315, 88, "M = (L" + sub("aid") + " − L" + sub("opp") + ")/4", "purple", 13, "middle", "700").text(315, 116, "M = k√(L₁L₂), 0 ≤ k ≤ 1", "green", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch14 ----------------
    dispcur() { const g = mk(440, 150);
      g.vsrc(60, 30, 120, "v").line(60, 30, 150, 30).line(150, 30, 150, 60).line(150, 90, 150, 120).line(150, 120, 60, 120);
      g.line(120, 60, 180, 60, "red", { strokeWidth: 3 }).line(120, 90, 180, 90, "blue", { strokeWidth: 3 }); [130, 150, 170].forEach(x => g.arrow(x, 63, x, 87, "purple", { strokeWidth: 1.2 }));
      g.text(186, 80, "I" + sub("d") + " = C dv/dt", "purple", 12, "start"); g.arrow(80, 22, 115, 22, "red"); g.text(98, 14, "I" + sub("c"), "red", 12);
      g.text(350, 50, "J" + sub("d") + " = ∂D/∂t", "purple", 15, "middle", "700").text(350, 80, "∇×H = J + ∂D/∂t", "red", 14, "middle", "700").text(350, 108, "I" + sub("c") + " in wire = I" + sub("d") + " in gap", "black", 12); return g.svg; },
    emwave() { const g = mk(440, 160);
      g.arrow(30, 90, 420, 90, "black", { strokeWidth: 1.2 }); g.text(418, 106, "z (travel)", "black", 12, "end");
      g.fn(t => sin(t), 0, 4 * PI, t => 40 + t * 28, v => 90 - v * 55, "red", 120); g.fn(t => sin(t), 0, 4 * PI, t => 40 + t * 28 + 0, v => 90 + v * 25, "blue", 120, { strokeLineDash: [5, 4] });
      g.text(80, 26, "E (x)", "red", 13, "middle", "700").text(118, 132, "H (y)", "blue", 13, "middle", "700");
      g.text(330, 30, "E ⊥ H ⊥ direction", "purple", 13, "middle", "700").text(330, 150, "E/H = η₀ = 120π ≈ 377 Ω", "purple", 13, "middle", "700"); return g.svg; },
    skin() { const g = mk(440, 140);
      g.axes(40, 115, 200, 95, "depth", "J"); g.fn(t => exp(-t), 0, 4, t => 40 + t * 47, v => 115 - v * 85, "red"); g.dash(87, 115, 87, 84); g.dash(40, 84, 87, 84); g.text(87, 132, "δ", "red", 14); g.text(30, 88, "0.37", "red", 11, "end");
      g.text(335, 45, "δ = 1/√(π f μ σ)", "red", 15, "middle", "700").text(335, 75, "f ↑ → δ ↓", "blue", 13).text(335, 100, "Cu: 8.5 mm at 60 Hz", "black", 12).text(335, 120, "66 µm at 1 MHz", "black", 12); return g.svg; }
  });
})();
