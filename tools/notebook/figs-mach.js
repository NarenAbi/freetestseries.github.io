// Hand-drawn figures for the Electrical Machines notebook (uses the shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, PI = Math.PI, sqrt = Math.sqrt, abs = Math.abs, atan = Math.atan;
  const sub = s => "<tspan font-size='9' dy='3'>" + s + "</tspan><tspan dy='-3'></tspan>";

  function box(g, x, y, w, h, label, c = "blue", size = 12) { g.rect(x, y, w, h, c, { fill: "#fff", fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 4, label, c, size, "middle", "700"); return g; }
  function wave(g, f, x0, x1, ym, amp, c = "blue", n = 160) { g.fn(f, 0, 1, t => x0 + t * (x1 - x0), v => ym - v * amp, c, n, { strokeWidth: 1.8 }); return g; }
  function vec(g, x, y, L, ang, c, lab, dx = 6, dy = -4) { const x2 = x + L * cos(ang), y2 = y - L * sin(ang); g.arrow(x, y, x2, y2, c, { strokeWidth: 2 }); if (lab) g.text(x2 + dx, y2 + dy, lab, c, 12, "start", "700"); return [x2, y2]; }
  function coil(g, x, y, n, h, c = "red") { for (let i = 0; i < n; i++) g.curve([[x, y + i * h], [x + 9, y + i * h + h / 2], [x, y + (i + 1) * h]], c, { strokeWidth: 1.8 }); return g; }

  NB.add({
    mccover() { const g = mk(440, 180);
      g.rect(30, 40, 130, 110, "grey", { fill: "#eef0f5", fillStyle: "solid", roughness: .6 }); g.rect(60, 70, 70, 50, "grey", { fill: "#fff", fillStyle: "solid", roughness: .4 });
      for (let i = 0; i < 4; i++) { g.line(36, 52 + i * 18, 58, 52 + i * 18, "red", { strokeWidth: 3 }); g.line(132, 52 + i * 18, 154, 52 + i * 18, "blue", { strokeWidth: 3 }); }
      g.text(95, 168, "transformer", "purple", 13, "middle", "700");
      g.circle(320, 95, 120, "blue", { strokeWidth: 2.2 }); g.circle(320, 95, 72, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(320, 100, "rotor", "red", 12, "middle", "700");
      g.text(320, 32, "N", "blue", 14, "middle", "700"); g.text(320, 168, "S", "blue", 14, "middle", "700");
      g.curve([[255, 70], [320, 22], [385, 70]], "green", { strokeWidth: 1.6 }); g.arrow(380, 64, 386, 72, "green"); g.text(408, 40, "Ns", "green", 13, "middle", "700");
      return g.svg; },

    // ---------------- Ch1 ----------------
    mcmagckt() { const g = mk(450, 170);
      g.rect(60, 20, 200, 130, "grey", { fill: "#eef0f5", fillStyle: "solid", roughness: .5 }); g.rect(95, 50, 130, 70, "grey", { fill: "#fff", fillStyle: "solid", roughness: .4 });
      g.rect(225, 75, 35, 18, "white", { fill: "#fff", fillStyle: "solid", roughness: .1, stroke: "none" }); g.text(243, 112, "l" + sub("g"), "red", 12, "middle", "700");
      coil(g, 52, 40, 6, 14, "red"); g.text(30, 90, "N i", "red", 14, "middle", "700");
      g.dash(77, 35, 243, 35, "blue"); g.dash(77, 35, 77, 135, "blue"); g.dash(77, 135, 243, 135, "blue"); g.text(160, 30, "φ (mean path l" + sub("c") + ")", "blue", 12);
      box(g, 300, 30, 130, 34, "F = N i (AT)", "red", 12); box(g, 300, 72, 130, 34, "ℜ = l/(μ₀μᵣA)", "blue", 12); box(g, 300, 114, 130, 34, "φ = F / ℜ", "green", 12); return g.svg; },
    mcbh() { const g = mk(450, 170); g.axes(50, 145, 380, 130, "H", "B");
      g.curve([[50, 145], [80, 132], [140, 70], [190, 45], [260, 33], [420, 26]], "blue"); g.dash(50, 145, 230, 10, "grey");
      g.text(110, 120, "linear", "green", 12, "start", "700"); g.text(160, 58, "knee", "red", 12, "end", "700"); g.text(330, 20, "saturation", "purple", 12, "middle", "700"); g.text(250, 70, "air (μ₀) line", "grey", 11, "start"); return g.svg; },
    mchyst() { const g = mk(450, 175); g.axes(225, 165, 210, 155, "H", "B"); g.line(15, 88, 225, 88, "black"); g.line(225, 88, 225, 170, "black");
      g.curve([[355, 22], [300, 40], [240, 52], [190, 70], [150, 110], [95, 154]], "blue"); g.curve([[95, 154], [150, 136], [210, 124], [260, 106], [300, 66], [355, 22]], "red");
      g.dot(225, 50, "green"); g.text(232, 45, "+B" + sub("r"), "green", 12, "start", "700"); g.dot(178, 88, "purple"); g.text(172, 80, "−H" + sub("c"), "purple", 12, "end", "700");
      g.text(380, 120, "area ∝ hysteresis", "black", 12, "middle"); g.text(380, 138, "loss per cycle", "black", 12, "middle"); return g.svg; },
    mcenergy() { const g = mk(450, 165); g.axes(50, 145, 270, 130, "i", "λ");
      g.curve([[50, 145], [110, 80], [180, 50], [280, 35]], "blue"); g.line(280, 35, 280, 145, "grey"); g.line(50, 35, 280, 35, "grey");
      g.poly([[50, 145], [110, 80], [180, 50], [280, 35], [50, 35]], "green", { fill: "rgba(14,124,90,.15)", fillStyle: "solid" }); g.text(120, 55, "W" + sub("f") + " energy", "green", 12, "middle", "700");
      g.text(200, 110, "W'" + sub("f") + " co-energy", "red", 12, "middle", "700");
      g.text(335, 60, "W" + sub("f") + " + W'" + sub("f") + " = λ i", "black", 12, "start"); g.text(335, 85, "linear: W = ½Li²", "blue", 12, "start"); g.text(335, 110, "F = ½ i² dL/dx", "red", 12, "start", "700"); return g.svg; },

    // ---------------- Ch2 transformer ----------------
    mcxfmr() { const g = mk(450, 170);
      g.rect(120, 20, 210, 130, "grey", { fill: "#eef0f5", fillStyle: "solid", roughness: .5 }); g.rect(160, 55, 130, 60, "grey", { fill: "#fff", fillStyle: "solid", roughness: .4 });
      coil(g, 112, 40, 6, 15, "red"); coil(g, 322, 50, 4, 17, "blue");
      g.line(112, 40, 40, 40, "red"); g.line(112, 130, 40, 130, "red"); g.text(30, 92, "V" + sub("1"), "red", 14, "middle", "700"); g.text(85, 160, "N" + sub("1"), "red", 12, "middle", "700");
      g.line(322, 50, 410, 50, "blue"); g.line(322, 118, 410, 118, "blue"); g.text(425, 90, "V" + sub("2"), "blue", 14, "middle", "700"); g.text(360, 160, "N" + sub("2"), "blue", 12, "middle", "700");
      g.arrow(225, 38, 270, 38, "green"); g.text(225, 15, "mutual flux φ" + sub("m"), "green", 12, "middle", "700"); g.text(225, 90, "laminated", "grey", 11); g.text(225, 104, "CRGO core", "grey", 11); return g.svg; },
    mccoreshell() { const g = mk(450, 160);
      g.rect(20, 20, 170, 110, "grey", { fill: "#eef0f5", fillStyle: "solid" }); g.rect(55, 45, 100, 60, "grey", { fill: "#fff", fillStyle: "solid" });
      [[22, "red"], [155, "blue"]].forEach(([x, c]) => { g.rect(x - 8, 40, 46, 70, c, { roughness: .4 }); }); g.text(105, 150, "core type: winding surrounds core", "purple", 11.5, "middle", "700");
      g.rect(250, 20, 180, 110, "grey", { fill: "#eef0f5", fillStyle: "solid" }); g.rect(270, 40, 50, 70, "grey", { fill: "#fff", fillStyle: "solid" }); g.rect(360, 40, 50, 70, "grey", { fill: "#fff", fillStyle: "solid" });
      g.rect(312, 35, 56, 80, "red", { roughness: .4 }); g.rect(318, 45, 44, 60, "blue", { roughness: .4 }); g.text(340, 150, "shell type: core surrounds winding", "purple", 11.5, "middle", "700"); return g.svg; },
    mcnoload() { const g = mk(450, 175); const O = [150, 88];
      vec(g, ...O, 68, PI / 2, "red", "V" + sub("1") + " ≈ −E" + sub("1"), -64, 4);
      vec(g, ...O, 140, 0, "green", "φ", 4, 4); vec(g, ...O, 72, -PI / 2, "blue", "", 0, 0); g.text(158, 158, "E" + sub("1") + ", E" + sub("2") + " lag φ by 90°", "blue", 11.5, "start", "700");
      const a = 72 * PI / 180; const [x, y] = vec(g, ...O, 70, a, "purple", "I" + sub("0"), 6, 6);
      g.dash(x, y, x, O[1], "orange"); g.text(x + 4, O[1] + 14, "I" + sub("μ") + " (along φ)", "orange", 10.5, "start"); g.text(O[0] - 8, O[1] - 22, "I" + sub("w") + " (along V)", "orange", 10.5, "end");
      g.text(355, 40, "I" + sub("0") + " = 2–5 % of I" + sub("FL"), "black", 12); g.text(355, 62, "cos φ" + sub("0") + " ≈ 0.1–0.2", "black", 12); g.text(355, 84, "I" + sub("w") + " = I" + sub("0") + "cos φ" + sub("0"), "orange", 12); g.text(355, 106, "I" + sub("μ") + " = I" + sub("0") + "sin φ" + sub("0"), "orange", 12); return g.svg; },
    mcequiv() { const g = mk(450, 150); const T = 35, B = 125;
      g.res(20, T, 75, T, "red"); g.ind(75, T, 125, T, "red"); g.text(48, T - 12, "R" + sub("1"), "red", 12); g.text(100, T - 12, "X" + sub("1"), "red", 12);
      g.line(125, T, 225, T); g.line(150, T, 150, 55); g.line(195, T, 195, 55); g.res(150, 55, 150, 110, "orange"); g.ind(195, 55, 195, 110, "purple"); g.line(150, 110, 150, B); g.line(195, 110, 195, B);
      g.text(140, 85, "R" + sub("0"), "orange", 12, "end"); g.text(205, 85, "X" + sub("0"), "purple", 12, "start");
      g.ind(225, T, 275, T, "blue"); g.res(275, T, 330, T, "blue"); g.text(250, T - 12, "X'" + sub("2"), "blue", 12); g.text(302, T - 12, "R'" + sub("2"), "blue", 12);
      g.line(330, T, 360, T); g.line(20, B, 360, B); g.rect(360, T + 15, 40, B - T - 30, "green"); g.line(380, T, 380, T + 15, "green"); g.line(380, B - 15, 380, B, "green"); g.text(380, 84, "Z'" + sub("L"), "green", 12);
      g.text(12, 85, "V" + sub("1"), "red", 13, "end"); g.text(430, 84, "V'" + sub("2"), "blue", 13); g.text(172, 146, "shunt branch: core loss & magnetising", "black", 11); return g.svg; },
    mcphasorlag() { const g = mk(450, 175); const O = [50, 110];
      const [vx, vy] = vec(g, ...O, 230, 0, "blue", "V" + sub("2"), -10, -8);
      const pf = 37 * PI / 180; vec(g, ...O, 85, -pf, "green", "I" + sub("2"), 4, 12);
      const r = 26, x = 75; const p1 = [vx + r * cos(-pf), vy - r * sin(-pf)]; g.arrow(vx, vy, p1[0], p1[1], "orange", { strokeWidth: 2 });
      const p2 = [p1[0] + x * cos(PI / 2 - pf), p1[1] - x * sin(PI / 2 - pf)]; g.arrow(...p1, ...p2, "red", { strokeWidth: 2 }); g.arrow(...O, ...p2, "purple", { strokeWidth: 2 });
      g.text(p1[0] + 10, p1[1] + 14, "I R" + sub("eq"), "orange", 11, "start"); g.text(p2[0] + 6, (p1[1] + p2[1]) / 2, "jI X" + sub("eq"), "red", 11, "start"); g.text(p2[0] - 20, p2[1] - 8, "E" + sub("2") + " (V" + sub("1") + "/a)", "purple", 12, "end", "700");
      g.text(105, 122, "φ", "green", 12); g.text(330, 165, "lagging load → E > V", "black", 12, "middle"); return g.svg; },

    // ---------------- Ch3 tests ----------------
    mcoctest() { const g = mk(450, 145); g.vsrc(40, 35, 115, "", "red"); g.text(40, 135, "rated V", "red", 11);
      box(g, 80, 22, 38, 26, "A", "black", 12); box(g, 140, 22, 38, 26, "W", "purple", 12); g.line(40, 35, 80, 35); g.line(118, 35, 140, 35); g.line(178, 35, 230, 35); g.line(40, 115, 230, 115);
      box(g, 195, 62, 32, 26, "V", "black", 12); g.line(211, 35, 211, 62); g.line(211, 88, 211, 115);
      g.rect(230, 25, 90, 100, "grey"); g.text(275, 60, "LV", "red", 13, "middle", "700"); g.text(275, 80, "side", "red", 12); g.text(345, 70, "HV open", "blue", 12, "start", "700");
      g.text(345, 100, "W" + sub("0") + " = core loss", "green", 12, "start", "700"); return g.svg; },
    mcsctest() { const g = mk(450, 145); g.vsrc(40, 35, 115, "", "red"); g.text(40, 135, "5–10 % V", "red", 11);
      box(g, 80, 22, 38, 26, "A", "black", 12); box(g, 140, 22, 38, 26, "W", "purple", 12); g.line(40, 35, 80, 35); g.line(118, 35, 140, 35); g.line(178, 35, 230, 35); g.line(40, 115, 230, 115);
      box(g, 195, 62, 32, 26, "V", "black", 12); g.line(211, 35, 211, 62); g.line(211, 88, 211, 115);
      g.rect(230, 25, 90, 100, "grey"); g.text(275, 60, "HV", "blue", 13, "middle", "700"); g.text(275, 80, "side", "blue", 12); g.line(320, 45, 340, 45); g.line(340, 45, 340, 105); g.line(320, 105, 340, 105);
      g.text(350, 70, "LV shorted", "red", 12, "start", "700"); g.text(350, 100, "W" + sub("sc") + " = Cu loss", "green", 12, "start", "700"); return g.svg; },
    mceff() { const g = mk(450, 170); g.axes(45, 150, 390, 135, "load x", "η"); const X = x => 45 + x * 280, Y = e => 150 - (e - 0.86) / 0.14 * 125;
      g.fn(x => x / (x + 0.012 + 0.02 * x * x) , 0.04, 1.3, X, Y, "blue", 80); const xm = sqrt(0.012 / 0.02); g.dash(X(xm), 150, X(xm), Y(xm / (xm + 0.024)), "red"); g.text(X(xm), 165, "x = √(P" + sub("i") + "/P" + sub("cu,FL") + ")", "red", 11.5);
      g.text(X(xm) + 5, Y(xm / (xm + 0.024)) - 8, "η" + sub("max") + " : Cu loss = core loss", "red", 11.5, "start", "700"); g.text(X(1), 165, "1", "grey", 11); return g.svg; },
    mcreg() { const g = mk(450, 165); g.axes(225, 140, 205, 125, "lag pf", "%VR"); g.line(20, 140, 225, 140); g.text(30, 158, "lead", "black", 12, "start");
      g.curve([[40, 168], [90, 150], [150, 118], [225, 92], [300, 50], [345, 38], [425, 70]], "blue"); g.dash(345, 38, 345, 140, "red"); g.text(345, 30, "max: φ = θ" + sub("Z"), "red", 11.5, "middle", "700");
      g.dot(105, 140, "green"); g.text(105, 132, "VR = 0 (lead)", "green", 11.5, "middle", "700"); g.text(232, 88, "upf: VR = R" + sub("pu"), "purple", 11, "start"); return g.svg; },
    mcsep() { const g = mk(450, 150); g.axes(50, 130, 360, 110, "f", "W" + sub("i") + "/f"); g.line(50, 98, 380, 40, "blue"); g.dot(50, 98, "red");
      g.text(58, 112, "A (hysteresis const)", "red", 11.5, "start"); g.text(300, 40, "slope B (eddy)", "blue", 11.5, "end", "700"); g.text(225, 145, "V/f constant: W" + sub("i") + " = A f + B f²", "black", 12); return g.svg; },

    // ---------------- Ch4 three-phase ----------------
    mcclock() { const g = mk(450, 170); const draw = (cx, lab, ang, c) => { g.circle(cx, 80, 120, "grey"); for (let h = 0; h < 12; h++) { const a = PI / 2 - h * PI / 6; g.line(cx + 52 * cos(a), 80 - 52 * sin(a), cx + 59 * cos(a), 80 - 59 * sin(a), "grey"); }
        g.arrow(cx, 80, cx, 30, "red", { strokeWidth: 2.4 }); g.text(cx, 22, "HV (12)", "red", 11); const a = PI / 2 - ang * PI / 180; g.arrow(cx, 80, cx + 38 * cos(a), 80 - 38 * sin(a), "blue", { strokeWidth: 2.4 }); g.text(cx, 160, lab, c, 13, "middle", "700"); };
      draw(80, "Dy11: LV leads 30°", -30, "blue"); draw(225, "Dy1: LV lags 30°", 30, "purple"); draw(370, "Yy0 / Dd0", 0, "green"); return g.svg; },
    mcopendelta() { const g = mk(450, 150); g.poly([[60, 120], [180, 120], [120, 25]], "grey", { strokeLineDash: [5, 5] }); g.line(60, 120, 120, 25, "red", { strokeWidth: 3 }); g.line(120, 25, 180, 120, "blue", { strokeWidth: 3 });
      g.text(120, 140, "third unit removed", "grey", 11); g.text(330, 40, "S" + sub("V-V") + " = √3 V I = 57.7 % of Δ–Δ", "red", 12, "middle", "700"); g.text(330, 70, "utilisation = √3/2 = 86.6 %", "blue", 12, "middle", "700"); g.text(330, 100, "each unit pf: cos(30 ± φ)", "purple", 12, "middle"); return g.svg; },
    mcscott() { const g = mk(450, 165); g.line(40, 130, 200, 130, "blue", { strokeWidth: 3 }); g.line(120, 130, 120, 31, "red", { strokeWidth: 3 }); g.dot(40, 130, "black"); g.dot(200, 130, "black"); g.dot(120, 31, "black"); g.dot(120, 130, "green");
      g.text(32, 148, "B", "black", 13); g.text(208, 148, "C", "black", 13); g.text(120, 22, "A", "black", 13); g.text(160, 122, "main (N)", "blue", 11.5, "middle"); g.text(126, 80, "teaser (0.866 N)", "red", 11.5, "start");
      g.text(126, 100, "neutral at 1/3 of teaser", "green", 10.5, "start");
      g.text(340, 55, "3-φ → 2-φ", "purple", 14, "middle", "700"); g.text(340, 85, "outputs 90° apart", "purple", 12, "middle"); g.text(340, 110, "used for arc furnaces,", "black", 11.5, "middle"); g.text(340, 128, "2-φ traction loads", "black", 11.5, "middle"); return g.svg; },
    mcpeaky() { const g = mk(450, 160); g.line(20, 80, 430, 80, "grey");
      wave(g, t => sin(2 * PI * t), 30, 420, 80, 55, "blue"); wave(g, t => sin(2 * PI * t) + 0.45 * sin(6 * PI * t), 30, 420, 80, 45, "red");
      g.text(300, 25, "φ sinusoidal", "blue", 12, "start", "700"); g.text(60, 25, "i" + sub("μ") + " peaky (3rd harmonic)", "red", 12, "start", "700"); g.text(225, 155, "saturation → magnetising current rich in 3rd harmonic", "black", 11.5); return g.svg; },
    mcinrush() { const g = mk(450, 160); g.line(20, 130, 430, 130, "grey");
      g.fn(t => (1 + cos(2 * PI * 6 * t)) * 0.5 * exp(-3 * t) * (0.4 + 0.6 * (cos(2 * PI * 6 * t) > 0.3 ? 1 : 0.1)), 0, 1, t => 25 + t * 400, v => 130 - v * 110, "red", 300, { strokeWidth: 1.6 });
      g.text(160, 30, "inrush 6–8 × I" + sub("FL") + ", one-sided, decays", "red", 12, "start", "700"); g.text(160, 50, "rich in 2nd harmonic → harmonic restraint", "purple", 12, "start"); g.text(225, 152, "switching at V = 0 → flux doubling (2φ" + sub("m") + ")", "black", 11.5); return g.svg; },

    // ---------------- Ch5 ----------------
    mcpar() { const g = mk(450, 178); g.line(30, 30, 420, 30, "black", { strokeWidth: 2 }); g.line(30, 125, 420, 125, "black", { strokeWidth: 2 });
      [[110, "Z" + sub("A"), "red", "I" + sub("A")], [230, "Z" + sub("B"), "blue", "I" + sub("B")]].forEach(([x, z, c, i]) => { g.line(x, 30, x, 50); g.rect(x - 14, 50, 28, 50, c); g.text(x + 20, 80, z, c, 13, "start", "700"); g.line(x, 100, x, 125); g.arrow(x - 22, 55, x - 22, 95, c); g.text(x - 26, 80, i, c, 11, "end"); });
      g.line(350, 30, 350, 55); g.rect(332, 55, 36, 45, "green"); g.text(350, 82, "load", "green", 11.5); g.line(350, 100, 350, 125);
      g.text(225, 162, "S" + sub("A") + " = S" + sub("L") + "·Z" + sub("B") + "/(Z" + sub("A") + " + Z" + sub("B") + ")", "purple", 12, "middle", "700"); g.text(225, 20, "same E (ratio) → no circulating current", "black", 11.5); return g.svg; },
    mcauto() { const g = mk(450, 170); g.line(110, 20, 110, 150, "grey"); coil(g, 118, 20, 8, 16, "red");
      g.line(118, 20, 40, 20, "red"); g.line(118, 148, 40, 148, "black"); g.text(28, 88, "V" + sub("1"), "red", 14, "middle", "700"); g.arrow(60, 20, 90, 20, "red"); g.text(75, 14, "I" + sub("1"), "red", 11);
      g.line(124, 84, 200, 84, "blue"); g.line(118, 148, 200, 148, "black"); g.rect(200, 92, 30, 48, "green"); g.line(215, 84, 215, 92); g.text(240, 120, "V" + sub("2"), "blue", 13, "start", "700"); g.arrow(150, 84, 180, 84, "blue"); g.text(165, 78, "I" + sub("2"), "blue", 11);
      g.text(140, 120, "I" + sub("2") + "−I" + sub("1"), "purple", 11, "start");
      g.text(350, 40, "k = V" + sub("2") + "/V" + sub("1"), "black", 12, "middle", "700"); g.text(350, 65, "conducted = k S", "green", 12, "middle"); g.text(350, 88, "transformed = (1−k) S", "red", 12, "middle"); g.text(350, 111, "Cu saving = k × Cu" + sub("2W"), "blue", 12, "middle"); g.text(350, 134, "best when k → 1", "purple", 12, "middle", "700"); return g.svg; },

    // ---------------- Ch6 DC construction ----------------
    mcdcparts() { const g = mk(450, 190); const cx = 150, cy = 95;
      g.circle(cx, cy, 170, "grey", { strokeWidth: 6 });
      [[0, "N", "red"], [PI, "S", "blue"]].forEach(([a, l, c]) => { const x = cx + 62 * cos(a), y = cy; g.rect(x - 14, y - 26, 28, 52, c, { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, l, c, 14, "middle", "700"); });
      g.circle(cx, cy, 80, "green", { fill: "#effaf6", fillStyle: "solid" }); g.text(cx, cy + 4, "armature", "green", 11, "middle", "700");
      [PI / 2, -PI / 2].forEach(a => { g.rect(cx - 6, cy - 62 * sin(a) - 12, 12, 24, "purple", { fill: "#f2e9fb", fillStyle: "solid" }); }); g.text(cx + 12, cy - 50, "IP", "purple", 10.5, "start");
      ["yoke: steel, flux return path", "poles + shoes (laminated)", "field coils on poles", "armature: laminated Si-steel", "IP = interpoles", "commutator: Cu + mica", "brushes: carbon"].forEach((s, i) => g.text(250, 30 + i * 22, s, ["grey", "red", "red", "green", "purple", "orange", "black"][i], 11.5, "start"));
      return g.svg; },
    mcexcite() { const g = mk(450, 160); const arm = (x, y) => { g.circle(x, y, 30, "blue"); g.text(x, y + 4, "A", "blue", 12, "middle", "700"); };
      arm(55, 70); g.line(55, 55, 55, 30); g.line(55, 85, 55, 110); coil(g, 95, 45, 4, 12, "red"); g.text(55, 140, "separate", "black", 12, "middle", "700");
      arm(165, 70); g.line(165, 55, 165, 30); g.line(165, 85, 165, 110); g.line(165, 30, 200, 30); g.line(165, 110, 200, 110); g.line(200, 30, 200, 46, "red"); coil(g, 200, 46, 4, 12, "red"); g.line(200, 94, 200, 110, "red"); g.text(175, 140, "shunt", "black", 12, "middle", "700");
      arm(270, 80); g.line(270, 65, 270, 40); g.line(270, 95, 270, 120); g.line(270, 40, 300, 40); g.curve([[300, 40], [312, 32], [324, 40], [336, 32], [348, 40]], "red"); g.text(290, 140, "series", "black", 12, "middle", "700");
      g.text(400, 70, "compound:", "purple", 12, "middle", "700"); g.text(400, 90, "shunt + series", "purple", 11.5, "middle"); g.text(400, 112, "cum. φ" + sub("sh") + "+φ" + sub("se"), "green", 11, "middle"); g.text(400, 132, "diff. φ" + sub("sh") + "−φ" + sub("se"), "red", 11, "middle"); return g.svg; },
    mcwind() { const g = mk(450, 130); for (let i = 0; i < 8; i++) { g.rect(20 + i * 24, 30, 18, 70, "grey"); }
      g.path([[29, 30], [29, 18], [101, 18], [101, 30]], "red"); g.path([[29, 100], [53, 112]], "red"); g.text(115, 125, "lap: Y" + sub("c") + " = ±1, A = P", "red", 12, "middle", "700");
      for (let i = 0; i < 8; i++) { g.rect(240 + i * 24, 30, 18, 70, "grey"); }
      g.path([[249, 30], [249, 18], [321, 18], [321, 30]], "blue"); g.path([[321, 100], [345, 112], [393, 112], [393, 100]], "blue"); g.text(335, 125, "wave: Y" + sub("c") + " = (C ± 1)/(P/2), A = 2", "blue", 12, "middle", "700"); return g.svg; },

    // ---------------- Ch7 DC generator ----------------
    mcarmrxn() { const g = mk(450, 170); const O = [130, 90];
      g.dash(130, 15, 130, 165, "grey"); g.text(130, 12, "GNA", "grey", 11); vec(g, ...O, 90, 0, "red", "F" + sub("m"), 0, 16); vec(g, ...O, 70, -PI / 2 + 0.0001, "blue", "F" + sub("A"), 6, 4);
      const R = [O[0] + 90, O[1] + 70]; g.arrow(...O, ...R, "purple", { strokeWidth: 2.2 }); g.text(R[0] + 6, R[1], "F" + sub("R"), "purple", 12, "start", "700");
      g.dash(O[0] - 60, O[1] - 77, O[0] + 60, O[1] + 77, "green"); g.text(O[0] + 66, O[1] + 85, "new MNA", "green", 11, "start");
      g.text(345, 30, "cross-magnetising: distorts", "blue", 11.5, "middle", "700"); g.text(345, 50, "+ demagnetising (saturation)", "red", 11.5, "middle"); g.text(345, 76, "generator: MNA with rotation", "green", 11, "middle"); g.text(345, 94, "motor: against rotation", "green", 11, "middle"); g.text(345, 140, "cure: interpoles, compensating", "purple", 11, "middle"); g.text(345, 158, "winding, brush shift", "purple", 11, "middle"); return g.svg; },
    mccomm() { const g = mk(450, 165); g.axes(60, 85, 330, 70, "t", "i"); g.line(60, 85, 60, 160, "black");
      g.line(60, 40, 120, 40, "black"); g.line(300, 130, 390, 130, "black"); g.line(120, 40, 300, 130, "green", { strokeWidth: 2.2 }); g.curve([[120, 40], [200, 44], [260, 70], [300, 130]], "red"); g.curve([[120, 40], [150, 85], [210, 118], [300, 130]], "purple");
      g.text(50, 44, "+I" + sub("c"), "black", 11, "end"); g.text(50, 134, "−I" + sub("c"), "black", 11, "end"); g.dash(120, 20, 120, 140, "grey"); g.dash(300, 20, 300, 140, "grey"); g.text(210, 20, "T" + sub("c"), "grey", 12);
      g.text(310, 60, "linear (ideal)", "green", 11.5, "start", "700"); g.text(310, 78, "under (delayed) → spark", "red", 11.5, "start"); g.text(310, 96, "over", "purple", 11.5, "start"); g.text(225, 160, "reactance voltage = L · 2I" + sub("c") + "/T" + sub("c"), "black", 11.5); return g.svg; },
    mcocc() { const g = mk(450, 178); g.axes(50, 155, 380, 140, "I" + sub("f"), "E" + sub("0")); const Y = v => 155 - v;
      g.curve([[50, 140], [90, 110], [140, 62], [200, 40], [300, 28], [420, 22]], "blue"); g.dot(50, 140, "orange"); g.text(56, 168, "residual emf at I" + sub("f") + " = 0", "orange", 10.5, "start");
      g.line(50, 155, 220, 34, "green"); g.text(222, 30, "R" + sub("f"), "green", 11.5, "start", "700"); g.line(50, 155, 125, 40, "red"); g.text(150, 120, "R" + sub("c") + " = critical (tangent)", "red", 11.5, "start", "700");
      g.line(50, 155, 105, 22, "grey"); g.text(110, 22, "R > R" + sub("c") + ": no build-up", "grey", 10.5, "start"); g.dot(212, 40, "green"); g.text(320, 75, "OCC / magnetisation curve", "blue", 12, "middle", "700"); return g.svg; },
    mcgenext() { const g = mk(450, 175); g.axes(50, 155, 380, 140, "I" + sub("L"), "V");
      g.line(50, 45, 420, 45, "grey"); g.curve([[50, 50], [250, 62], [420, 74]], "blue"); g.curve([[50, 50], [200, 70], [300, 100], [340, 135], [300, 150]], "red"); g.curve([[50, 50], [250, 40], [420, 32]], "green"); g.curve([[50, 50], [250, 48], [420, 47]], "purple"); g.curve([[50, 50], [220, 70], [330, 120], [380, 152]], "orange");
      g.text(425, 78, "separate", "blue", 11, "end"); g.text(300, 145, "shunt (turns back)", "red", 11, "end"); g.text(425, 28, "over-compound", "green", 11, "end"); g.text(260, 42, "level", "purple", 11, "middle"); g.text(380, 168, "differential (welding)", "orange", 11, "end");
      g.text(110, 175, "", "black"); return g.svg; },
    mcseriesgen() { const g = mk(450, 150); g.axes(50, 135, 380, 120, "I", "V"); g.curve([[50, 135], [120, 80], [220, 45], [300, 50], [400, 100]], "red"); g.dash(260, 42, 260, 135, "grey");
      g.text(120, 125, "rising part: booster", "red", 12, "start", "700"); g.text(330, 70, "drooping: constant current", "purple", 11.5, "middle"); return g.svg; },

    // ---------------- Ch8 DC motor ----------------
    mcmotchar() { const g = mk(450, 190);
      g.axes(40, 150, 180, 130, "I" + sub("a"), "N"); g.line(40, 45, 210, 58, "blue"); g.curve([[55, 22], [80, 70], [130, 110], [210, 125]], "red"); g.curve([[40, 50], [120, 80], [210, 100]], "green");
      g.text(212, 52, "shunt", "blue", 10.5, "end"); g.text(160, 128, "series", "red", 10.5, "start"); g.text(150, 82, "cum.", "green", 10.5, "start");
      g.axes(260, 150, 180, 130, "I" + sub("a"), "T"); g.line(260, 150, 430, 70, "blue"); g.curve([[260, 150], [330, 130], [390, 80], [425, 25]], "red"); g.text(425, 66, "shunt T ∝ I" + sub("a"), "blue", 10.5, "end"); g.text(380, 30, "series T ∝ I" + sub("a") + "²", "red", 10.5, "end");
      g.text(225, 186, "series: never start on no load (N → ∞)", "red", 11.5, "middle", "700"); return g.svg; },
    mcstarter() { const g = mk(450, 165); g.line(20, 30, 70, 30, "red"); g.text(15, 34, "L", "red", 13, "end", "700");
      for (let i = 0; i < 5; i++) { g.rect(90 + i * 40, 55, 30, 14, "black"); g.dot(105 + i * 40, 80, "black"); } g.res(70, 62, 90, 62, "black"); g.text(185, 100, "R" + sub("st") + " cut out step by step", "black", 10.5, "middle");
      g.arrow(70, 30, 140, 75, "purple", { strokeWidth: 2.2 }); g.text(100, 30, "handle", "purple", 11, "start");
      box(g, 300, 30, 70, 30, "NVC", "blue", 12); box(g, 300, 90, 70, 30, "OLC", "red", 12); g.text(335, 76, "holds handle", "blue", 10.5, "middle");
      g.text(335, 136, "trips on overload", "red", 10.5, "middle"); g.text(225, 158, "3-point: NVC in field · 4-point: NVC across supply", "green", 11.5, "middle"); return g.svg; },
    mcspeed() { const g = mk(450, 165); g.axes(50, 140, 380, 120, "N", "T, P"); g.dash(220, 20, 220, 140, "grey"); g.text(220, 155, "base speed", "grey", 11.5);
      g.line(50, 60, 220, 60, "red", { strokeWidth: 2.4 }); g.curve([[220, 60], [300, 90], [410, 110]], "red"); g.line(50, 140, 220, 60, "blue", { strokeWidth: 2.4 }); g.line(220, 60, 410, 60, "blue", { strokeWidth: 2.4 });
      g.text(130, 52, "constant T (armature V)", "red", 11.5, "middle", "700"); g.text(315, 52, "constant P (field weakening)", "blue", 11.5, "middle", "700"); g.text(120, 120, "P rises", "blue", 11, "middle"); g.text(330, 115, "T falls", "red", 11, "middle"); return g.svg; },
    mcward() { const g = mk(450, 130); box(g, 20, 45, 70, 40, "3-φ IM", "grey", 11.5); g.line(90, 65, 120, 65, "black", { strokeWidth: 3 }); box(g, 120, 45, 60, 40, "G", "blue", 14); g.line(180, 55, 260, 55, "red"); g.line(180, 75, 260, 75, "red");
      box(g, 260, 45, 60, 40, "M", "green", 14); g.line(320, 65, 360, 65, "black", { strokeWidth: 3 }); box(g, 360, 45, 70, 40, "load", "purple", 11.5);
      g.text(150, 105, "vary I" + sub("fG") + " (± incl. reverse)", "blue", 11, "middle"); g.text(290, 105, "M field for above base", "green", 11, "middle"); g.text(225, 125, "smooth speed control both directions; costly (3 machines)", "black", 11.5); return g.svg; },
    mcdcflow() { const g = mk(450, 110); const st = ["input VI", "armature E" + sub("b") + "I" + sub("a"), "gross mech", "shaft output"];
      st.forEach((s, i) => box(g, 10 + i * 112, 25, 98, 34, s, ["red", "orange", "blue", "green"][i], 11)); for (let i = 0; i < 3; i++) g.arrow(108 + i * 112, 42, 122 + i * 112, 42, "black");
      g.text(115, 85, "− Cu loss (I²R)", "red", 11, "middle"); g.text(227, 85, "= E" + sub("b") + "I" + sub("a") + " = Tω", "blue", 11, "middle"); g.text(339, 85, "− iron + mech loss", "green", 11, "middle"); return g.svg; },

    // ---------------- Ch10 induction motor ----------------
    mcrmf() { const g = mk(450, 160); g.line(20, 80, 250, 80, "grey");
      [["red", 0], ["green", 2 * PI / 3], ["blue", 4 * PI / 3]].forEach(([c, p]) => wave(g, t => sin(2 * PI * t - p), 20, 250, 80, 55, c));
      g.circle(355, 80, 110, "purple"); g.arrow(355, 80, 355 + 50 * cos(.6), 80 - 50 * sin(.6), "purple", { strokeWidth: 2.4 }); g.text(355, 150, "1.5 φ" + sub("m") + " at N" + sub("s") + " = 120f/P", "purple", 12, "middle", "700");
      g.text(135, 150, "3 currents 120° apart", "black", 11.5, "middle"); return g.svg; },
    mcimeq() { const g = mk(450, 150); const T = 35, B = 125;
      g.res(20, T, 70, T, "red"); g.ind(70, T, 115, T, "red"); g.text(45, T - 12, "R" + sub("1"), "red", 12); g.text(92, T - 12, "X" + sub("1"), "red", 12);
      g.line(115, T, 210, T); g.line(140, T, 140, 55); g.line(180, T, 180, 55); g.res(140, 55, 140, 110, "orange"); g.ind(180, 55, 180, 110, "purple"); g.line(140, 110, 140, B); g.line(180, 110, 180, B); g.text(132, 85, "R" + sub("0"), "orange", 11, "end"); g.text(190, 85, "X" + sub("0"), "purple", 11, "start");
      g.ind(210, T, 255, T, "blue"); g.res(255, T, 310, T, "blue"); g.text(232, T - 12, "X'" + sub("2"), "blue", 12); g.text(282, T - 12, "R'" + sub("2"), "blue", 12);
      g.line(310, T, 350, T); g.res(350, T, 350, B, "green"); g.line(20, B, 350, B); g.text(362, 76, "R'" + sub("2") + "(1−s)/s", "green", 12, "start", "700"); g.text(362, 96, "= mechanical load", "green", 11, "start");
      g.text(12, 85, "V" + sub("1"), "red", 13, "end"); return g.svg; },
    mcimflow() { const g = mk(450, 115); const st = ["stator input", "air-gap P" + sub("g"), "gross mech P" + sub("m"), "shaft"];
      st.forEach((s, i) => box(g, 8 + i * 112, 20, 100, 34, s, ["red", "orange", "blue", "green"][i], 11)); for (let i = 0; i < 3; i++) g.arrow(108 + i * 112, 37, 120 + i * 112, 37, "black");
      g.text(114, 78, "− stator Cu + iron", "red", 10.5, "middle"); g.text(226, 78, "− rotor Cu = sP" + sub("g"), "orange", 10.5, "middle"); g.text(338, 78, "− friction & windage", "green", 10.5, "middle"); g.text(225, 104, "P" + sub("g") + " : P" + sub("rcu") + " : P" + sub("m") + " = 1 : s : (1 − s)", "purple", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch11 torque-slip ----------------
    mcts() { const g = mk(450, 185); const X = s => 225 - s * 100, Y = T => 95 - T * 30; g.line(15, 95, 435, 95, "black"); g.line(225, 10, 225, 180, "black");
      const T = s => 2 * 2.2 / (s / 0.2 + 0.2 / s); g.fn(T, 0.005, 2, X, Y, "blue", 120); g.fn(T, -2, -0.005, X, Y, "red", 120);
      g.text(218, 20, "T", "black", 13, "end"); g.text(225, 108, "s = 0 (N" + sub("s") + ")", "black", 10.5, "start"); g.dash(125, 95, 125, 30, "grey"); g.text(125, 110, "s = 1", "black", 10.5);
      g.text(175, 125, "motoring 0 < s < 1", "blue", 11, "middle", "700"); g.text(330, 170, "generating s < 0", "red", 11, "middle", "700"); g.text(65, 125, "braking s > 1", "purple", 11, "middle", "700");
      g.dot(X(0.2), Y(T(0.2)), "green"); g.text(260, 40, "T" + sub("max") + " at s" + sub("m") + " = R" + sub("2") + "/X" + sub("2"), "green", 11, "start", "700"); g.line(255, 38, X(0.2) + 5, Y(T(0.2)), "green"); return g.svg; },
    mctsr2() { const g = mk(450, 175); g.axes(40, 150, 390, 135, "slip s → 1", "T"); const X = s => 40 + s * 370, Y = T => 150 - T * 52;
      [[0.1, "blue"], [0.3, "green"], [0.6, "orange"], [1, "red"]].forEach(([sm, c]) => g.fn(s => 2 * 2.2 / (s / sm + sm / s) / 1.0, 0.004, 1, X, Y, c, 100));
      g.dash(40, Y(2.2), 410, Y(2.2), "grey"); g.text(410, Y(2.2) - 6, "T" + sub("max") + " same for all R" + sub("2"), "grey", 10.5, "end"); g.text(200, 165, "red: R" + sub("2") + " = X" + sub("2") + " → T" + sub("st") + " = T" + sub("max"), "red", 11, "middle", "700");
      g.text(X(0.1) + 24, 135, "small R" + sub("2"), "blue", 10.5, "start"); return g.svg; },
    mccircle() { const g = mk(450, 185); const O = [40, 165]; g.axes(40, 165, 395, 160, "", "V"); g.line(40, 165, 430, 165);
      const C = [240, 140], R = 135; g.fn(t => t, PI * 0.02, PI * 0.98, t => C[0] - R * cos(t), t => C[1] - R * sin(t), "blue", 80);
      const A = [C[0] - R * cos(0.25), C[1] - R * sin(0.25)]; g.dot(...A, "red"); g.text(A[0] - 8, A[1] - 4, "O' (no-load I" + sub("0") + ")", "red", 10.5, "end");
      const S = [C[0] - R * cos(2.1), C[1] - R * sin(2.1)]; g.dot(...S, "purple"); g.text(S[0] + 6, S[1] - 6, "A (short-circuit I" + sub("sc") + ")", "purple", 10.5, "start");
      g.arrow(...O, ...A, "red"); g.arrow(...O, ...S, "purple"); g.line(...A, ...S, "green"); g.text(260, 60, "output line", "green", 11, "middle");
      g.line(...A, C[0] + R, 160, "orange"); g.text(400, 145, "torque line", "orange", 10.5, "end"); g.text(150, 182, "diameter ∝ V/X; from no-load & blocked-rotor tests", "black", 11, "middle"); return g.svg; },

    // ---------------- Ch12 starting & speed ----------------
    mcstardelta() { const g = mk(450, 150); g.text(110, 20, "start: Y", "red", 13, "middle", "700"); g.line(110, 75, 110, 30, "red"); g.line(110, 75, 70, 115, "red"); g.line(110, 75, 150, 115, "red");
      g.text(110, 140, "V" + sub("ph") + " = V" + sub("L") + "/√3", "red", 12);
      g.text(330, 20, "run: Δ", "blue", 13, "middle", "700"); g.poly([[290, 115], [370, 115], [330, 35]], "blue"); g.text(330, 140, "V" + sub("ph") + " = V" + sub("L"), "blue", 12);
      g.text(225, 70, "I" + sub("st") + ", T" + sub("st") + " → 1/3", "purple", 13, "middle", "700"); g.arrow(180, 80, 270, 80, "purple"); return g.svg; },
    mccrawl() { const g = mk(450, 170); g.axes(40, 140, 390, 125, "N", "T"); const X = n => 40 + n * 370, Y = T => 140 - T * 40;
      const Tf = n => { const s = 1 - n; return 2 * 2 / (s / 0.15 + 0.15 / Math.max(s, 1e-3)); }; const T7 = n => { const s7 = 1 - 7 * n; return 0.6 * 2 / (s7 / 0.15 + 0.15 / (abs(s7) < 1e-3 ? 1e-3 : s7)); };
      g.fn(n => Tf(n) + T7(n), 0.01, 0.99, X, Y, "red", 200); g.fn(Tf, 0.01, 0.99, X, Y, "blue", 100); g.dash(X(1 / 7), 140, X(1 / 7), 30, "purple"); g.text(X(1 / 7), 160, "N" + sub("s") + "/7", "purple", 11.5);
      g.line(40, Y(0.6), 410, Y(0.6), "green"); g.text(410, Y(0.6) - 5, "load", "green", 11, "end"); g.text(150, 30, "dip by 7th space harmonic → crawling", "red", 11.5, "start", "700"); return g.svg; },
    mcdcage() { const g = mk(450, 165); g.rect(40, 20, 50, 120, "grey"); g.circle(65, 40, 22, "red", { fill: "rgba(193,39,45,.3)", fillStyle: "solid" }); g.rect(55, 80, 20, 50, "blue", { fill: "rgba(29,61,143,.3)", fillStyle: "solid" }); g.line(65, 51, 65, 80, "grey", { strokeWidth: 3 });
      g.text(100, 44, "outer: high R, low X", "red", 11, "start"); g.text(100, 108, "inner: low R, high X", "blue", 11, "start"); g.text(100, 76, "slit (leakage)", "grey", 10.5, "start");
      g.axes(260, 140, 180, 120, "s→1", "T"); const X = s => 260 + s * 170, Y = T => 140 - T * 45; g.fn(s => 2 / (s / 0.8 + 0.8 / s), 0.01, 1, X, Y, "red", 60); g.fn(s => 2 / (s / 0.12 + 0.12 / s), 0.01, 1, X, Y, "blue", 60); g.fn(s => 2 / (s / 0.8 + 0.8 / s) + 2 / (s / 0.12 + 0.12 / s), 0.01, 1, X, Y, "purple", 60);
      g.text(440, 30, "total", "purple", 11, "end", "700"); return g.svg; },
    mcvf() { const g = mk(450, 165); g.axes(30, 145, 410, 130, "N", "T"); [0.35, 0.6, 0.85].forEach((ns, i) => { const X = s => 30 + ns * 400 * (1 - s), Y = T => 145 - T * 40; g.fn(s => 2 * 2.5 / (s / 0.25 + 0.25 / s), 0.01, 1, X, Y, ["green", "blue", "red"][i], 80); });
      g.fn(s => 2 * 2.5 / (s / 0.25 + 0.25 / s) * 0.7, 0.01, 1, s => 30 + 1.05 * 400 * (1 - s) * 0.95, T => 145 - T * 40, "purple", 80);
      g.text(150, 20, "V/f constant: same T" + sub("max") + ", shifted N" + sub("s"), "blue", 11.5, "start", "700"); g.text(440, 40, "above f" + sub("rated") + ": T" + sub("max") + " ∝ 1/f²", "purple", 10.5, "end"); return g.svg; },

    // ---------------- Ch13 1-phase IM ----------------
    mcdrf() { const g = mk(450, 175); const X = s => 225 - (1 - s) * 190, Y = T => 90 - T * 30; g.line(20, 90, 430, 90, "black"); g.line(225, 15, 225, 170, "black");
      const T = s => 2 * 1.4 / (s / 0.3 + 0.3 / s); g.fn(T, 0.01, 1.99, X, Y, "blue", 120); g.fn(s => -T(2 - s), 0.01, 1.99, X, Y, "red", 120); g.fn(s => T(s) - T(2 - s), 0.01, 1.99, X, Y, "purple", 120);
      g.text(225, 104, "s = 1 (standstill)", "black", 10.5, "start"); g.text(345, 30, "forward T" + sub("f"), "blue", 11, "middle"); g.text(110, 160, "backward T" + sub("b"), "red", 11, "middle"); g.text(330, 70, "net", "purple", 11, "middle", "700"); g.text(225, 12, "net torque 0 at start → not self-starting", "black", 11.5); return g.svg; },
    mccapstart() { const g = mk(450, 165); g.line(30, 20, 200, 20, "red"); g.line(30, 145, 200, 145, "red"); g.text(20, 85, "V", "red", 13, "end", "700");
      g.line(80, 20, 80, 45); g.ind(80, 45, 80, 120, "blue"); g.line(80, 120, 80, 145); g.text(68, 85, "main", "blue", 11, "end");
      g.line(160, 20, 160, 30); g.cap(160, 30, 160, 65, "green"); g.line(160, 65, 160, 75); g.line(160, 75, 170, 85, "orange"); g.text(178, 82, "S", "orange", 11, "start"); g.ind(160, 90, 160, 135, "purple"); g.line(160, 135, 160, 145); g.text(172, 115, "aux", "purple", 11, "start");
      const O = [310, 140]; vec(g, ...O, 120, PI / 2, "red", "V", 6, 8); vec(g, ...O, 100, PI / 2 - 1.25, "blue", "I" + sub("m"), 4, 10); vec(g, ...O, 90, PI / 2 + 0.32, "purple", "I" + sub("a"), -26, 0);
      g.text(330, 160, "≈ 90° apart → starting torque", "black", 11, "middle"); return g.svg; },
    mcshaded() { const g = mk(450, 150); g.rect(80, 20, 160, 70, "grey", { fill: "#eef0f5", fillStyle: "solid" }); g.rect(200, 20, 40, 70, "red", { roughness: .4 }); g.text(220, 14, "Cu shading ring", "red", 11);
      g.curve([[60, 30], [70, 50], [60, 70]], "blue"); g.text(40, 55, "main", "blue", 11, "end"); g.arrow(110, 130, 220, 130, "purple", { strokeWidth: 2 }); g.text(160, 148, "rotates unshaded → shaded", "purple", 11);
      g.text(350, 45, "≤ 40 W, low T" + sub("st"), "black", 12, "middle"); g.text(350, 68, "low pf, low η", "black", 12, "middle"); g.text(350, 91, "fans, hair dryers,", "green", 12, "middle"); g.text(350, 110, "not reversible", "red", 12, "middle", "700"); return g.svg; },

    // ---------------- Ch14 synchronous ----------------
    mcrotors() { const g = mk(450, 160); g.circle(110, 80, 130, "grey"); [0, PI / 2, PI, 3 * PI / 2].forEach((a, i) => { const x = 110 + 40 * cos(a), y = 80 - 40 * sin(a); g.circle(x, y, 32, i % 2 ? "blue" : "red", { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, i % 2 ? "S" : "N", i % 2 ? "blue" : "red", 12, "middle", "700"); });
      g.text(110, 158, "salient: hydro, low N, many P", "red", 11.5, "middle", "700");
      g.circle(340, 80, 130, "grey"); g.circle(340, 80, 110, "blue", { fill: "#eef3ff", fillStyle: "solid" }); for (let i = -3; i <= 3; i++) if (abs(i) > 0) g.line(340 + i * 12, 40, 340 + i * 12, 55, "purple"); g.text(340, 85, "uniform gap", "blue", 11, "middle");
      g.text(340, 158, "cylindrical: turbo, 2–4 P, high N", "blue", 11.5, "middle", "700"); return g.svg; },
    mcpitch() { const g = mk(450, 130); g.line(30, 70, 200, 70, "grey"); g.text(110, 22, "pole pitch 180°", "grey", 11); g.path([[40, 40], [40, 30], [190, 30], [190, 40]], "grey");
      g.rect(40, 50, 12, 40, "blue"); g.rect(160, 50, 12, 40, "blue"); g.path([[46, 90], [46, 105], [166, 105], [166, 90]], "blue"); g.text(106, 122, "short-pitched by α", "blue", 11);
      g.text(320, 40, "k" + sub("p") + " = cos(α/2)", "red", 14, "middle", "700"); g.text(320, 70, "k" + sub("d") + " = sin(mγ/2) / m sin(γ/2)", "green", 13, "middle", "700"); g.text(320, 100, "nth: k" + sub("pn") + " = cos(nα/2)", "purple", 12, "middle"); return g.svg; },
    mcaltph() { const g = mk(450, 180); const O = [50, 160]; const [vx, vy] = vec(g, ...O, 220, 0, "blue", "V", -6, -8); const pf = 30 * PI / 180; vec(g, ...O, 110, -pf, "green", "I" + sub("a"), 4, 12);
      const p1 = [vx + 20 * cos(-pf), vy - 20 * sin(-pf)]; g.arrow(vx, vy, ...p1, "orange", { strokeWidth: 2 }); const p2 = [p1[0] + 120 * cos(PI / 2 - pf), p1[1] - 120 * sin(PI / 2 - pf)]; g.arrow(...p1, ...p2, "red", { strokeWidth: 2 }); g.arrow(...O, ...p2, "purple", { strokeWidth: 2.2 });
      g.text(p2[0] + 6, (p1[1] + p2[1]) / 2 + 20, "jI" + sub("a") + "X" + sub("s"), "red", 12, "start"); g.text(p2[0] - 10, p2[1] - 6, "E" + sub("f"), "purple", 13, "end", "700"); g.text(110, 140, "δ", "purple", 13, "middle", "700"); g.text(110, 175, "φ", "green", 12);
      g.text(120, 30, "E = V + I(R + jX" + sub("s") + ")", "black", 12, "middle", "700"); g.text(120, 52, "generator: E leads V", "purple", 11.5, "middle"); g.text(120, 72, "motor: E lags V", "purple", 11.5, "middle"); return g.svg; },
    mcar() { const g = mk(450, 120); const cols = [["upf", "cross-magnetising", "blue"], ["lag (zpf)", "demagnetising", "red"], ["lead (zpf)", "magnetising", "green"]];
      cols.forEach(([a, b, c], i) => { box(g, 15 + i * 145, 20, 130, 34, "alternator " + a, c, 11); g.text(80 + i * 145, 78, b, c, 12, "middle", "700"); });
      g.text(225, 108, "motor: lag → magnetising, lead → demagnetising (opposite)", "purple", 11.5); return g.svg; },

    // ---------------- Ch15 regulation & parallel ----------------
    mcoccscc() { const g = mk(450, 175); g.axes(45, 155, 385, 140, "I" + sub("f"), "E, I" + sub("sc")); g.curve([[45, 150], [110, 90], [170, 58], [260, 40], [420, 30]], "blue"); g.line(45, 155, 400, 60, "red"); g.dash(45, 155, 210, 25, "grey");
      g.text(420, 26, "OCC", "blue", 12, "end", "700"); g.text(400, 76, "SCC (straight)", "red", 12, "end", "700"); g.text(150, 50, "air-gap line", "grey", 10.5, "end");
      g.dash(140, 155, 140, 70, "purple"); g.dash(220, 155, 220, 108, "purple"); g.text(140, 170, "I" + sub("f") + " rated V", "purple", 10.5); g.text(225, 170, "I" + sub("f") + " rated I", "purple", 10.5, "start"); g.text(300, 120, "SCR = I" + sub("f1") + "/I" + sub("f2") + " = 1/X" + sub("d(pu)"), "black", 11.5, "middle", "700"); return g.svg; },
    mcpangle() { const g = mk(450, 170); g.axes(40, 145, 390, 130, "δ", "P"); const X = d => 40 + d / PI * 370, Y = P => 145 - P * 80;
      g.fn(d => sin(d), 0, PI, X, Y, "blue", 80); g.fn(d => sin(d) + 0.3 * sin(2 * d), 0, PI, X, Y, "red", 80); g.fn(d => 0.3 * sin(2 * d), 0, PI, X, Y, "green", 80);
      g.dash(X(PI / 2), 145, X(PI / 2), 18, "grey"); g.text(X(PI / 2), 160, "90°", "grey", 11); g.text(X(PI), 160, "180°", "grey", 11);
      g.text(X(PI / 2) + 4, 30, "cylindrical: EV sin δ / X" + sub("s"), "blue", 11, "start"); g.text(X(0.62), 18, "salient total (peak < 90°)", "red", 11, "middle", "700"); g.text(X(2.6), 132, "reluctance", "green", 10.5, "middle"); return g.svg; },
    mcextalt() { const g = mk(450, 160); g.axes(45, 140, 385, 125, "I" + sub("a"), "V"); g.line(45, 70, 420, 70, "grey");
      g.curve([[45, 70], [250, 40], [420, 20]], "green"); g.curve([[45, 70], [250, 78], [420, 90]], "blue"); g.curve([[45, 70], [250, 105], [420, 135]], "red");
      g.text(425, 18, "lead", "green", 11.5, "end", "700"); g.text(425, 86, "upf", "blue", 11.5, "end", "700"); g.text(425, 130, "lag", "red", 11.5, "end", "700"); g.text(225, 155, "constant I" + sub("f") + " and speed", "black", 11.5); return g.svg; },
    mclamps() { const g = mk(450, 140); [["R", 30], ["Y", 70], ["B", 110]].forEach(([p, y]) => { g.line(30, y, 140, y, "red"); g.line(310, y, 420, y, "blue"); g.circle(225, y, 22, "orange"); g.line(140, y, 214, y); g.line(236, y, 310, y); g.text(20, y + 4, p, "red", 11, "end"); });
      g.text(85, 132, "bus-bar", "red", 11.5); g.text(365, 132, "incoming alternator", "blue", 11.5); g.text(225, 132, "all dark → close switch", "orange", 11.5, "middle", "700"); return g.svg; },

    // ---------------- Ch16 synchronous motor ----------------
    mcvcurve() { const g = mk(450, 175); g.axes(40, 155, 390, 140, "I" + sub("f"), "I" + sub("a")); [0, 25, 50].forEach((d, i) => g.curve([[60, 50 - d], [150, 110 - d * .6], [210, 140 - d * .8], [270, 110 - d * .6], [380, 50 - d]], ["blue", "green", "red"][i]));
      g.dash(210, 155, 210, 20, "purple"); g.text(210, 14, "upf locus", "purple", 11, "middle"); g.text(100, 168, "under-excited: lag", "red", 11, "middle"); g.text(320, 168, "over-excited: lead", "green", 11, "middle");
      g.text(415, 40, "load ↑", "red", 11, "end"); g.curve([[60, 140], [210, 40], [380, 140]], "grey"); g.text(380, 135, "pf (inverted V)", "grey", 10.5, "end"); return g.svg; },
    mchunt() { const g = mk(450, 145); g.axes(40, 125, 390, 105, "t", "δ"); g.dash(40, 70, 425, 70, "grey"); g.text(425, 64, "new δ", "grey", 11, "end"); g.fn(t => 1 - exp(-1.8 * t) * cos(9 * t), 0, 1.8, t => 40 + t * 210, v => 125 - v * 55, "red", 160);
      g.text(300, 30, "sudden load → δ swings", "red", 11.5, "start"); g.text(300, 48, "damper bars damp it", "green", 11.5, "start", "700"); return g.svg; },

    // ---------------- Ch17 special machines ----------------
    mcstep() { const g = mk(450, 170); const cx = 110, cy = 85; g.circle(cx, cy, 150, "grey");
      for (let i = 0; i < 6; i++) { const a = i * PI / 3; g.rect(cx + 58 * cos(a) - 9, cy - 58 * sin(a) - 9, 18, 18, ["red", "green", "blue"][i % 3], { fill: "#fff", fillStyle: "solid" }); }
      g.circle(cx, cy, 60, "purple", { fill: "#f2e9fb", fillStyle: "solid" }); for (let i = 0; i < 4; i++) { const a = i * PI / 2 + PI / 12; g.line(cx + 30 * cos(a), cy - 30 * sin(a), cx + 42 * cos(a), cy - 42 * sin(a), "purple", { strokeWidth: 7 }); }
      g.text(cx, 168, "VR: 6 stator, 4 rotor teeth", "black", 11);
      g.text(320, 40, "β = 360°/(m N" + sub("r") + ")", "red", 13, "middle", "700"); g.text(320, 66, "= (N" + sub("s") + " − N" + sub("r") + ")360°/(N" + sub("s") + "N" + sub("r") + ")", "red", 12, "middle"); g.text(320, 92, "3-φ, 4 teeth → 30°", "blue", 12, "middle"); g.text(320, 118, "steps/rev = 360/β", "green", 12, "middle"); g.text(320, 144, "speed = βf/360 rps", "purple", 12, "middle"); return g.svg; },
    mcstepchar() { const g = mk(450, 160); g.axes(40, 140, 390, 125, "pulse rate", "T"); g.curve([[40, 50], [150, 60], [240, 95], [300, 140]], "blue"); g.curve([[40, 40], [200, 45], [330, 80], [420, 140]], "red");
      g.text(150, 120, "pull-in (start range)", "blue", 11, "middle", "700"); g.text(330, 60, "pull-out (slew range)", "red", 11, "start", "700"); g.text(40, 32, "holding T", "grey", 10.5, "start"); return g.svg; },
    mcunivts() { const g = mk(450, 160); g.axes(40, 140, 390, 125, "T", "N"); g.curve([[55, 20], [120, 60], [220, 95], [400, 120]], "red"); g.curve([[55, 30], [120, 70], [220, 100], [400, 122]], "blue");
      g.text(130, 50, "dc", "red", 11.5, "start"); g.text(170, 130, "ac (lower: reactance drop)", "blue", 11.5, "start"); g.text(420, 30, "> 3000–20 000 rpm", "purple", 11, "end"); return g.svg; },
    mcservo() { const g = mk(450, 150); g.axes(40, 130, 390, 115, "N", "T"); [0, 1, 2].forEach(i => g.line(40, 30 + i * 30, 300 - i * 70, 130, ["red", "green", "blue"][i]));
      g.text(300, 30, "2-φ ac servo: high R" + sub("2") + "/X" + sub("2"), "black", 11.5, "start"); g.text(300, 50, "negative slope = damping", "purple", 11.5, "start"); g.text(150, 145, "control voltage ↓", "black", 11); return g.svg; },

    // ---------------- formula sheet ----------------
    mcfs() { const g = mk(450, 120); box(g, 10, 20, 100, 34, "E = 4.44 fNφ", "red", 11.5); box(g, 120, 20, 100, 34, "E = PφZN/60A", "blue", 11); box(g, 230, 20, 100, 34, "N" + sub("s") + " = 120f/P", "green", 12); box(g, 340, 20, 100, 34, "P = EV sinδ/X", "purple", 11);
      box(g, 10, 70, 100, 34, "η" + sub("max") + ": P" + sub("cu") + " = P" + sub("i"), "orange", 11); box(g, 120, 70, 100, 34, "T ∝ φ I" + sub("a"), "blue", 12); box(g, 230, 70, 100, 34, "s" + sub("m") + " = R" + sub("2") + "/X" + sub("2"), "green", 12); box(g, 340, 70, 100, 34, "β = 360/mN" + sub("r"), "red", 11); return g.svg; }
  });
})();
