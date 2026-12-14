// Hand-drawn figures for the Measurements & Instrumentation notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, PI = Math.PI, sqrt = Math.sqrt;
  const sub = (s, rest = "") => `<tspan font-size='10' dy='3'>${s}</tspan><tspan dy='-3'>${rest}</tspan>`;

  // ---------------- local helpers ----------------
  function box(g, x, y, w, h, label, c = "blue", size = 12) { g.rect(x, y, w, h, c, { fill: "#fff", fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 4, label, c, size, "middle", "700"); return g; }
  function meter(g, x, y, label, c = "red", d = 28) { g.circle(x, y, d, c, { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, label, c, 13, "middle", "700"); return g; }
  function diode(g, x1, y1, x2, y2, c = "black") { // anode x1,y1 → cathode x2,y2
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, px = -uy, py = ux, mx = (x1 + x2) / 2, my = (y1 + y2) / 2, s = 8;
    g.line(x1, y1, x2, y2, c);
    g.poly([[mx - ux * s + px * s, my - uy * s + py * s], [mx - ux * s - px * s, my - uy * s - py * s], [mx + ux * s, my + uy * s]], c, { fill: INK[c] || c, fillStyle: "solid", roughness: .3 });
    g.line(mx + ux * s + px * s, my + uy * s + py * s, mx + ux * s - px * s, my + uy * s - py * s, c, { strokeWidth: 2.2 }); return g;
  }
  function bridge(g, cx, cy, s, labs, det = "D", src = "~") { // labs: [AB, BC, AD, DC] (top-left, top-right, bottom-left, bottom-right)
    const h = s * .78, A = [cx - s, cy], B = [cx, cy - h], C = [cx + s, cy], D = [cx, cy + h];
    const arms = [[A, B, -1, -1], [B, C, 1, -1], [A, D, -1, 1], [D, C, 1, 1]];
    arms.forEach(([P, Q, sx, sy], i) => { g.line(P[0], P[1], Q[0], Q[1], "black"); const mx = (P[0] + Q[0]) / 2, my = (P[1] + Q[1]) / 2;
      g.rect(mx - 10, my - 7, 20, 14, "blue", { fill: "#fff", fillStyle: "solid", roughness: .4 });
      g.text(mx + sx * 16, my + sy * 14 + 4, labs[i], "blue", 12, sx < 0 ? "end" : "start", "700"); });
    g.line(B[0], B[1], D[0], D[1], "grey"); meter(g, cx, cy, det, "red", 24);
    const yb = D[1] + 22; g.line(A[0], A[1], A[0], yb).line(A[0], yb, cx - 14, yb).line(cx + 14, yb, C[0], yb).line(C[0], yb, C[0], C[1]);
    g.circle(cx, yb, 26, "purple", { fill: "#fff", fillStyle: "solid" }); g.text(cx, yb + 5, src, "purple", 15, "middle", "700");
    [A, B, C, D].forEach(p => g.dot(p[0], p[1])); return g;
  }
  function coilV(g, x, y1, y2, c = "orange") { // vertical coil drawn as loops
    const n = 5, s = (y2 - y1) / n; for (let i = 0; i < n; i++) g.svg.appendChild(g.rc.ellipse(x, y1 + s * i + s / 2, 18, s, { stroke: INK[c] || c, strokeWidth: 1.5, roughness: .5 })); return g;
  }

  NB.add({
    mcover() { const g = mk(440, 190);
      // analog meter
      g.rect(20, 25, 150, 120, "blue", { roughness: .6 }); const cx = 95, cy = 125;
      for (let i = 0; i <= 10; i++) { const a = PI * (.85 - .7 * i / 10); g.line(cx + 70 * cos(a), cy - 70 * sin(a), cx + (i % 5 ? 62 : 56) * cos(a), cy - (i % 5 ? 62 : 56) * sin(a), "blue"); }
      g.line(cx, cy, cx + 62 * cos(PI * .38), cy - 62 * sin(PI * .38), "red", { strokeWidth: 2.4 }); g.dot(cx, cy, "red"); g.text(95, 165, "indicating meter", "blue", 13, "middle", "700");
      // bridge
      bridge(g, 300, 80, 62, ["P", "Q", "R", "S"], "G", "+");
      g.text(300, 185, "P / Q = R / S", "green", 15, "middle", "700"); return g.svg; },

    // ---------------- Ch1 ----------------
    accprec() { const g = mk(450, 130);
      const T = [["accurate + precise", [[0, 0], [3, -2], [-2, 3], [2, 2], [-3, -1]], 0, 0], ["precise, not accurate", [[0, 0], [3, -2], [-2, 3], [2, 2], [-3, -1]], 18, -14], ["accurate, not precise", [[-20, 8], [18, -14], [6, 22], [-14, -18], [16, 12]], 0, 0], ["neither", [[-20, 8], [10, -24], [22, 6], [-6, 20], [14, 18]], 14, -10]];
      T.forEach(([l, pts, ox, oy], i) => { const x = 58 + i * 111, y = 58; [44, 30, 14].forEach((r, k) => g.circle(x, y, 2 * r, k === 2 ? "red" : "grey")); pts.forEach(([a, b]) => g.dot(x + a + ox, y + b + oy, "blue")); g.text(x, 122, l, "black", 11.5, "middle", "700"); });
      return g.svg; },
    gauss() { const g = mk(440, 175); const X = t => 220 + t * 55, Y = v => 140 - v * 260; g.line(30, 140, 420, 140);
      g.fn(t => exp(-t * t / 2) / sqrt(2 * PI), -3.4, 3.4, X, Y, "blue", 80);
      [[-1, "−σ"], [1, "+σ"], [-2, "−2σ"], [2, "+2σ"], [-.6745, ""], [.6745, ""]].forEach(([t, l]) => { g.dash(X(t), 140, X(t), Y(exp(-t * t / 2) / sqrt(2 * PI)), t * t < 1 ? "red" : "grey"); if (l) g.text(X(t), 156, l, "black", 12); });
      g.text(220, 156, "x̄", "black", 13); g.text(220, 60, "68.3 %", "red", 13, "middle", "700");
      g.text(330, 50, "±0.6745σ → 50 %", "red", 12, "start"); g.text(330, 68, "±2σ → 95.5 %", "grey", 12, "start"); g.text(330, 86, "±3σ → 99.7 %", "grey", 12, "start");
      g.text(110, 40, "probable error", "red", 12, "middle"); g.text(110, 56, "r = 0.6745 σ", "red", 13, "middle", "700"); return g.svg; },
    statchar() { const g = mk(450, 165);
      g.axes(30, 140, 180, 125, "input", "out"); g.curve([[30, 140], [80, 110], [130, 70], [190, 30]], "blue"); g.curve([[30, 140], [90, 100], [150, 55], [190, 30]], "red");
      g.text(150, 100, "loading ↑", "blue", 11, "start"); g.text(70, 66, "unloading ↓", "red", 11, "middle"); g.text(110, 160, "hysteresis", "black", 13, "middle", "700");
      g.axes(260, 140, 180, 125, "input", "out"); g.path([[260, 140], [310, 140], [430, 40]], "blue"); g.text(285, 132, "dead", "red", 11); g.text(285, 120, "zone", "red", 11);
      g.dash(260, 140, 310, 140, "red"); g.text(350, 160, "threshold / dead zone", "black", 13, "middle", "700"); return g.svg; },
    order() { const g = mk(450, 160); const X = t => 40 + t * 60, Y = v => 130 - v * 95; g.axes(40, 130, 400, 120, "t", "out");
      g.dash(40, Y(1), 430, Y(1)); g.fn(t => 1 - exp(-t), 0, 6, X, Y, "blue"); g.dash(X(1), 130, X(1), Y(.632), "blue"); g.text(X(1), 146, "τ", "blue", 13); g.text(X(1) + 6, Y(.632) + 4, "63.2 %", "blue", 12, "start");
      g.fn(t => 1 - exp(-.6 * t) * (cos(2 * t) + .3 * sin(2 * t)), 0, 6.5, X, Y, "red", 90); g.text(300, 30, "2nd order (ζ < 1)", "red", 12, "start"); g.text(300, 92, "1st order: 1 − e^(−t/τ)", "blue", 12, "start"); return g.svg; },

    // ---------------- Ch2 ----------------
    damping() { const g = mk(450, 160); const X = t => 40 + t * 45, Y = v => 130 - v * 85; g.axes(40, 130, 400, 120, "t", "θ");
      g.dash(40, Y(1), 430, Y(1)); g.text(436, Y(1) + 4, "θf", "black", 12, "end");
      g.fn(t => 1 - exp(-.35 * t) * cos(2.2 * t), 0, 8.4, X, Y, "red", 120); g.fn(t => 1 - exp(-1.6 * t) * (1 + 1.6 * t), 0, 8.4, X, Y, "green"); g.fn(t => 1 - exp(-.35 * t), 0, 8.4, X, Y, "blue");
      g.text(105, 22, "under-damped (oscillates)", "red", 12, "start"); g.text(150, 72, "critical — fastest, no overshoot", "green", 12, "start"); g.text(255, 112, "over-damped (sluggish)", "blue", 12, "start"); return g.svg; },
    pmmc() { const g = mk(450, 190);
      g.poly([[40, 55], [130, 55], [130, 80], [118, 80], [118, 150], [130, 150], [130, 175], [40, 175]], "red", { fill: "rgba(214,58,47,.12)", fillStyle: "solid" }); g.text(78, 120, "N", "red", 20, "middle", "700");
      g.poly([[300, 55], [210, 55], [210, 80], [222, 80], [222, 150], [210, 150], [210, 175], [300, 175]], "blue", { fill: "rgba(29,61,143,.12)", fillStyle: "solid" }); g.text(262, 120, "S", "blue", 20, "middle", "700");
      g.circle(170, 115, 64, "grey", { fill: "rgba(138,143,158,.2)", fillStyle: "solid" }); g.text(170, 119, "core", "grey", 11);
      g.rect(136, 78, 68, 74, "orange"); g.text(131, 74, "⊗", "orange", 13); g.text(209, 162, "⊙", "orange", 13);
      g.line(170, 78, 170, 12, "black", { strokeWidth: 2 }); g.arrow(170, 18, 205, 12, "black"); g.text(176, 34, "pointer", "black", 11, "start");
      [[118, 115, 140, 115], [222, 115, 200, 115]].forEach(([a, b, c, d]) => g.arrow(a, b, c, d, "green"));
      g.text(320, 60, "permanent magnet", "red", 12, "start"); g.text(320, 80, "soft-iron core → radial,", "grey", 12, "start"); g.text(320, 96, "uniform B", "grey", 12, "start");
      g.text(320, 118, "coil on Al former", "orange", 12, "start"); g.text(320, 134, "(eddy-current damping)", "orange", 12, "start");
      g.text(320, 156, "spiral springs: control", "green", 12, "start"); g.text(320, 172, "+ lead in/out current", "green", 12, "start");
      g.text(170, 188, "Td = NBAI ,  θ = (NBA / K) I", "purple", 13, "middle", "700"); return g.svg; },
    shuntmult() { const g = mk(450, 160);
      // shunt
      g.line(20, 60, 60, 60); meter(g, 105, 60, "A"); g.line(60, 60, 91, 60).line(119, 60, 170, 60).line(210, 60, 170, 60);
      g.line(60, 60, 60, 115).line(170, 60, 170, 115); g.res(60, 115, 170, 115, "red"); g.text(115, 140, "R" + sub("sh") + " = R" + sub("m") + "/(m − 1)", "red", 13, "middle", "700");
      g.text(105, 30, "I" + sub("m") + ", R" + sub("m"), "black", 12); g.arrow(20, 50, 50, 50, "blue"); g.text(26, 44, "I", "blue", 12);
      g.text(115, 158, "ammeter: shunt in parallel, m = I/I" + sub("m"), "black", 11.5);
      // multiplier
      g.res(250, 60, 330, 60, "red"); g.line(330, 60, 356, 60); meter(g, 370, 60, "V"); g.line(384, 60, 430, 60);
      g.dot(250, 60); g.dot(430, 60); g.text(290, 40, "R" + sub("se"), "red", 13, "middle", "700"); g.text(340, 96, "R" + sub("se") + " = R" + sub("m") + "(m − 1)", "red", 13, "middle", "700");
      g.text(340, 116, "= V/I" + sub("m") + " − R" + sub("m"), "red", 13, "middle", "700"); g.text(340, 158, "voltmeter: multiplier in series, m = V/v", "black", 11.5); return g.svg; },
    ayrton() { const g = mk(440, 160);
      meter(g, 220, 35, "G"); g.line(100, 35, 206, 35).line(234, 35, 340, 35); g.line(100, 35, 100, 100).line(340, 35, 340, 100);
      g.res(100, 100, 180, 100, "red").res(180, 100, 260, 100, "red").res(260, 100, 340, 100, "red");
      g.text(140, 88, "R1", "red", 12).text(220, 88, "R2", "red", 12).text(300, 88, "R3", "red", 12);
      [[100, "1 (high I)"], [180, "2"], [260, "3 (low I)"]].forEach(([x, l]) => { g.dot(x, 100); g.line(x, 100, x, 130, "grey"); g.text(x, 146, l, "blue", 11.5); });
      g.dot(340, 100); g.line(340, 100, 340, 130); g.text(340, 146, "common", "blue", 11.5);
      g.text(220, 158, "universal (Ayrton) shunt: no open-shunt moment while switching", "green", 11.5); return g.svg; },

    // ---------------- Ch4 ----------------
    mitype() { const g = mk(450, 170);
      // repulsion
      g.circle(110, 80, 110, "orange"); g.circle(110, 80, 96, "orange"); g.text(110, 158, "repulsion type", "black", 13, "middle", "700");
      g.rect(68, 60, 12, 44, "blue", { fill: INK.blue, fillStyle: "solid" }); g.text(60, 55, "fixed vane", "blue", 11, "end");
      g.rect(88, 60, 12, 44, "red", { fill: INK.red, fillStyle: "solid" }); g.text(130, 120, "moving vane", "red", 11, "start");
      g.arrow(102, 82, 125, 82, "green"); g.line(110, 80, 110, 10, "black", { strokeWidth: 2 }); g.text(116, 18, "pointer", "black", 11, "start");
      g.text(110, 145, "like poles repel", "green", 11);
      // attraction
      g.rect(270, 70, 60, 60, "orange"); for (let i = 0; i < 5; i++) g.line(274 + i * 12, 70, 280 + i * 12, 130, "orange", { strokeWidth: 1 });
      g.poly([[330, 100], [390, 70], [395, 82], [340, 104]], "red", { fill: "rgba(214,58,47,.3)", fillStyle: "solid" }); g.dot(395, 76, "black"); g.line(395, 76, 420, 20, "black", { strokeWidth: 2 });
      g.text(358, 128, "iron disc pulled in", "red", 11, "start"); g.text(330, 158, "attraction type", "black", 13, "middle", "700"); return g.svg; },
    scales() { const g = mk(450, 130);
      const arc = (cx, f, l, c) => { for (let i = 0; i <= 10; i++) { const t = f(i / 10), a = PI * (.85 - .7 * t); g.line(cx + 80 * cos(a), 100 - 80 * sin(a), cx + 68 * cos(a), 100 - 68 * sin(a), c); if (i % 5 === 0) g.text(cx + 94 * cos(a), 104 - 94 * sin(a), String(i), c, 11); }
        g.text(cx, 124, l, c, 13, "middle", "700"); };
      arc(110, t => t, "PMMC: uniform (θ ∝ I)", "blue"); arc(340, t => t * t, "MI: cramped at start (θ ∝ I²)", "red"); return g.svg; },
    edm() { const g = mk(450, 160);
      g.rect(60, 40, 40, 80, "orange", { fill: "rgba(224,123,0,.15)", fillStyle: "solid" }); g.rect(200, 40, 40, 80, "orange", { fill: "rgba(224,123,0,.15)", fillStyle: "solid" });
      g.text(80, 136, "F", "orange", 14, "middle", "700"); g.text(220, 136, "F", "orange", 14, "middle", "700"); g.circle(150, 80, 56, "blue"); g.text(150, 85, "M", "blue", 15, "middle", "700");
      g.line(150, 52, 150, 10, "black", { strokeWidth: 2 }); g.text(150, 155, "air-cored: no iron", "grey", 11);
      g.text(270, 50, "F: fixed coils (current, I1)", "orange", 12, "start"); g.text(270, 72, "M: moving coil (pressure, I2)", "blue", 12, "start");
      g.text(270, 98, "Td ∝ I1 I2 cos φ · dM/dθ", "purple", 13, "start", "700"); g.text(270, 120, "air-friction damping", "green", 12, "start"); g.text(270, 140, "true RMS · AC = DC (transfer)", "red", 12, "start"); return g.svg; },
    rectmeter() { const g = mk(440, 170); const cx = 200, cy = 85, s = 60;
      const T = [cx, cy - s], R = [cx + s, cy], B = [cx, cy + s], L = [cx - s, cy];
      diode(g, L[0], L[1], T[0], T[1]); diode(g, B[0], B[1], R[0], R[1]); diode(g, L[0], L[1], B[0], B[1]); diode(g, T[0], T[1], R[0], R[1]);
      g.line(T[0], T[1], T[0], 10).line(T[0], 10, 60, 10).line(B[0], B[1], B[0], 162).line(B[0], 162, 60, 162); g.circle(60, 86, 34, "purple"); g.text(60, 91, "~", "purple", 18, "middle", "700"); g.line(60, 10, 60, 69).line(60, 103, 60, 162);
      g.line(L[0], L[1], cx - 14, cy, "red").line(cx + 14, cy, R[0], R[1], "red"); meter(g, cx, cy, "M", "red", 26);
      g.text(345, 125, "PMMC reads V" + sub("avg"), "red", 12); g.text(345, 30, "scale × 1.11 →", "blue", 12); g.text(345, 46, "shows RMS of sine", "blue", 12); return g.svg; },

    // ---------------- Ch5 ----------------
    pot() { const g = mk(450, 175);
      g.line(40, 30, 60, 30).line(70, 22, 70, 38, "black", { strokeWidth: 2.4 }).line(78, 26, 78, 34).line(78, 30, 130, 30); g.text(74, 16, "B (driver)", "black", 11);
      g.res(130, 30, 210, 30, "orange"); g.text(170, 16, "rheostat", "orange", 11); g.line(210, 30, 400, 30).line(400, 30, 400, 90).line(40, 30, 40, 90);
      g.line(40, 90, 400, 90, "blue", { strokeWidth: 3 }); g.text(40, 108, "A", "blue", 13); g.text(400, 108, "B", "blue", 13); g.text(220, 108, "slide wire (uniform)", "blue", 12);
      g.arrow(280, 140, 280, 94, "red"); g.text(288, 128, "jockey", "red", 11, "start");
      g.line(40, 90, 40, 160).line(40, 160, 100, 160).line(110, 152, 110, 168, "black", { strokeWidth: 2.4 }).line(118, 156, 118, 164).line(118, 160, 190, 160); g.text(112, 145, "Es / E", "black", 11);
      meter(g, 210, 160, "G"); g.line(224, 160, 280, 160).line(280, 160, 280, 140);
      g.text(320, 150, "balance: E = k·l", "green", 13, "start", "700"); g.text(320, 168, "no current drawn", "green", 12, "start"); return g.svg; },

    // ---------------- Ch6 ----------------
    wattconn() { const g = mk(450, 160);
      g.vsrc(40, 30, 130, "V"); g.line(40, 30, 120, 30); g.rect(120, 22, 70, 16, "red", { fill: "rgba(214,58,47,.15)", fillStyle: "solid" }); g.text(155, 15, "CC (series, thick)", "red", 11);
      g.line(190, 30, 380, 30).line(40, 130, 380, 130); g.res(380, 30, 380, 130, "black"); g.text(392, 84, "load", "black", 12, "start");
      g.dot(240, 30); g.line(240, 30, 240, 45); g.res(240, 45, 240, 80, "blue"); g.ind(240, 80, 240, 128, "blue"); g.dot(240, 130);
      g.text(252, 64, "R" + sub("p") + " (high)", "blue", 11, "start"); g.text(252, 108, "PC (shunt, fine)", "blue", 11, "start");
      g.text(225, 152, "CC carries load current · PC senses load voltage", "black", 11.5); return g.svg; },
    beta() { const g = mk(440, 175); const O = [50, 35], P = (r, d) => [O[0] + r * cos(d * PI / 180), O[1] + r * sin(d * PI / 180)];
      g.arrow(O[0], O[1], 330, O[1], "red"); g.text(336, O[1] + 5, "V", "red", 15, "start", "700");
      const ip = P(270, 14), i = P(150, 45); g.arrow(O[0], O[1], ip[0], ip[1], "green"); g.text(ip[0] + 6, ip[1] + 4, "I" + sub("p") + " (lags V by β)", "green", 12, "start");
      g.arrow(O[0], O[1], i[0], i[1], "blue"); g.text(i[0] - 6, i[1] + 16, "I (lags V by φ)", "blue", 12, "end");
      g.text(122, 50, "β", "green", 13); g.text(95, 72, "φ", "blue", 13); g.text(128, 108, "φ − β", "purple", 12);
      g.text(330, 145, "reading ∝ VI cos β cos(φ − β)", "purple", 13, "middle", "700"); g.text(330, 166, "lagging pf → wattmeter reads HIGH", "red", 12, "middle"); return g.svg; },
    twowatt() { const g = mk(450, 170);
      ["R", "Y", "B"].forEach((p, i) => { const y = 35 + i * 55; g.line(20, y, 330, y); g.text(14, y + 4, p, "black", 13, "end", "700"); });
      g.rect(330, 20, 90, 140, "black"); g.text(375, 85, "3-φ", "black", 13); g.text(375, 102, "load", "black", 13);
      g.rect(90, 27, 60, 16, "red", { fill: "#fff", fillStyle: "solid" }); g.text(120, 20, "W1 CC", "red", 11); g.rect(90, 137, 60, 16, "blue", { fill: "#fff", fillStyle: "solid" }); g.text(120, 172, "W2 CC", "blue", 11);
      g.line(200, 35, 200, 50, "red"); g.ind(200, 50, 200, 90, "red"); g.dot(200, 35, "red"); g.dot(200, 90, "red"); g.text(212, 68, "W1 PC (R–Y)", "red", 11, "start");
      g.line(250, 145, 250, 130, "blue"); g.ind(250, 130, 250, 90, "blue"); g.dot(250, 145, "blue"); g.dot(250, 90, "blue"); g.text(262, 120, "W2 PC (B–Y)", "blue", 11, "start"); return g.svg; },
    twowattpf() { const g = mk(450, 170); const X = d => 60 + d * 4, Y = v => 90 - v * 60; g.line(60, 90, 430, 90, "grey"); g.arrow(60, 160, 60, 20); g.text(66, 22, "reading", "black", 12, "start");
      g.fn(d => cos((30 - d) * PI / 180), 0, 90, X, Y, "red"); g.fn(d => cos((30 + d) * PI / 180), 0, 90, X, Y, "blue");
      [0, 30, 60, 90].forEach(d => { g.dash(X(d), 30, X(d), 150); g.text(X(d), 166, d + "°", "black", 11); });
      g.text(X(15), 22, "W1 = VI cos(30° − φ)", "red", 12, "start"); g.text(X(70), 132, "W2 = VI cos(30° + φ)", "blue", 12, "middle");
      g.text(X(60) + 4, 84, "W2 = 0 at pf 0.5", "blue", 11, "start"); g.text(430, 166, "φ →", "black", 12, "end"); return g.svg; },

    // ---------------- Ch7 ----------------
    emeter() { const g = mk(450, 200);
      g.svg.appendChild(g.rc.ellipse(200, 110, 250, 40, { stroke: INK.grey, strokeWidth: 1.8, fill: "rgba(138,143,158,.18)", fillStyle: "solid", roughness: .5 })); g.text(200, 115, "aluminium disc", "grey", 12);
      g.line(200, 90, 200, 20, "black", { strokeWidth: 2 }); box(g, 210, 10, 80, 24, "register", "black", 11);
      g.rect(140, 40, 70, 42, "blue", { fill: "rgba(29,61,143,.15)", fillStyle: "solid" }); g.text(175, 66, "shunt", "blue", 12); g.text(100, 50, "pressure coil", "blue", 11, "end"); g.text(100, 66, "(V, highly inductive)", "blue", 11, "end");
      g.rect(140, 138, 70, 40, "red", { fill: "rgba(214,58,47,.15)", fillStyle: "solid" }); g.text(175, 162, "series", "red", 12); g.text(100, 160, "current coil (I)", "red", 11, "end");
      g.rect(300, 92, 46, 36, "green", { fill: "rgba(19,134,111,.15)", fillStyle: "solid" }); g.text(360, 100, "brake magnet", "green", 12, "start"); g.text(360, 116, "T" + sub("B") + " ∝ speed", "green", 12, "start");
      g.text(225, 196, "Td ∝ VI cos φ = T" + sub("B") + " ∝ N  ⇒  revolutions ∝ energy", "purple", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch8 ----------------
    wheat() { const g = mk(440, 175); bridge(g, 220, 80, 120, ["P", "Q", "R (unknown)", "S"], "G", "+");
      g.text(390, 40, "balance:", "green", 12, "middle"); g.text(390, 58, "PS = QR", "green", 14, "middle", "700"); return g.svg; },
    maxhay() { const g = mk(450, 200);
      bridge(g, 112, 72, 88, ["Lx, Rx", "R3", "R2", "R4 ∥ C4"], "D", "~"); g.text(112, 196, "Maxwell L–C (1 < Q < 10)", "blue", 12, "middle", "700");
      bridge(g, 340, 72, 88, ["Lx, Rx", "R3", "R2", "R4 + C4"], "D", "~"); g.text(340, 196, "Hay's (Q > 10)", "red", 12, "middle", "700"); return g.svg; },
    schwien() { const g = mk(450, 200);
      bridge(g, 112, 72, 88, ["C1, r1", "R3", "C2", "R4 ∥ C4"], "D", "~"); g.text(112, 196, "Schering (C, tan δ)", "blue", 12, "middle", "700");
      bridge(g, 340, 72, 88, ["R1 + C1", "R3", "R2 ∥ C2", "R4"], "D", "~"); g.text(340, 196, "Wien (frequency)", "red", 12, "middle", "700"); return g.svg; },
    kelvin() { const g = mk(450, 200);
      g.line(40, 150, 60, 150); g.res(60, 150, 160, 150, "red"); g.text(110, 175, "R (unknown)", "red", 12, "middle", "700");
      g.line(160, 150, 175, 150); g.rect(175, 144, 50, 12, "black", { fill: INK.black, fillStyle: "solid" }); g.text(200, 175, "link r", "black", 11);
      g.line(225, 150, 240, 150); g.res(240, 150, 340, 150, "blue"); g.text(290, 175, "S (standard)", "blue", 12, "middle", "700"); g.line(340, 150, 380, 150);
      g.line(40, 150, 40, 30).line(380, 150, 380, 30); g.res(40, 30, 200, 30, "green"); g.res(200, 30, 380, 30, "green"); g.text(120, 20, "P", "green", 13).text(290, 20, "Q", "green", 13);
      g.dot(168, 150); g.dot(232, 150); g.res(168, 150, 200, 95, "purple"); g.res(200, 95, 232, 150, "purple"); g.text(164, 118, "p", "purple", 13, "end").text(236, 118, "q", "purple", 13, "start");
      g.line(200, 30, 200, 48); meter(g, 200, 62, "G"); g.line(200, 76, 200, 95); g.dot(200, 30); g.dot(200, 95);
      g.text(300, 72, "P/Q = p/q", "black", 12, "middle"); g.text(300, 96, "R = (P/Q) S", "red", 14, "middle", "700"); g.text(400, 192, "4-terminal", "grey", 11, "middle"); return g.svg; },
    qmeter() { const g = mk(450, 170);
      g.circle(50, 90, 36, "purple"); g.text(50, 95, "~ f", "purple", 13, "middle", "700"); g.line(50, 30, 50, 72).line(50, 108, 50, 150);
      g.line(50, 30, 140, 30).line(50, 150, 140, 150); g.res(140, 30, 140, 150, "red"); g.text(128, 94, "r" + sub("sh"), "red", 12, "end"); g.text(110, 170, "≈ 0.02 Ω", "red", 10);
      meter(g, 95, 90, "e", "grey", 22); g.dot(140, 30); g.dot(140, 150);
      g.line(140, 30, 190, 30); g.ind(190, 30, 270, 30, "blue"); g.res(270, 30, 330, 30, "blue"); g.text(240, 16, "coil L, R (test)", "blue", 12);
      g.line(330, 30, 370, 30); g.line(140, 150, 370, 150); g.cap(370, 30, 370, 150, "green"); g.arrow(352, 110, 388, 70, "green"); g.text(355, 128, "C (variable)", "green", 11, "end");
      g.line(370, 30, 420, 30).line(370, 150, 420, 150); meter(g, 420, 90, "V", "red"); g.line(420, 30, 420, 76).line(420, 104, 420, 150);
      g.text(250, 110, "resonance:", "black", 12); g.text(250, 128, "Q = Ec / e", "purple", 14, "middle", "700"); return g.svg; },

    // ---------------- Ch9 ----------------
    ohmm() { const g = mk(450, 175);
      // series
      g.line(20, 40, 60, 40).line(70, 32, 70, 48, "black", { strokeWidth: 2.4 }).line(78, 36, 78, 44).line(78, 40, 100, 40); g.res(100, 40, 160, 40, "orange"); g.text(130, 26, "R1", "orange", 11);
      g.line(160, 40, 175, 40); meter(g, 190, 40, "M"); g.line(204, 40, 214, 40).line(20, 40, 20, 100).line(214, 40, 214, 100); g.dot(20, 100); g.dot(214, 100); g.res(20, 100, 214, 100, "red"); g.text(117, 122, "Rx in series", "red", 12);
      g.svg.appendChild(g.rc.arc(117, 168, 150, 60, PI * 1.15, PI * 1.85, false, { stroke: INK.blue, strokeWidth: 1.6, roughness: .4 })); g.text(52, 160, "∞", "blue", 14, "middle", "700"); g.text(182, 160, "0", "blue", 14, "middle", "700"); g.text(117, 155, "series: 0 at right", "blue", 11);
      // shunt
      g.line(250, 40, 290, 40).line(300, 32, 300, 48, "black", { strokeWidth: 2.4 }).line(308, 36, 308, 44).line(308, 40, 330, 40); g.res(330, 40, 380, 40, "orange"); g.line(380, 40, 430, 40).line(250, 40, 250, 110).line(250, 110, 430, 110);
      g.line(400, 40, 400, 61); meter(g, 400, 75, "M"); g.line(400, 89, 400, 110); g.line(430, 40, 430, 55); g.res(430, 55, 430, 100, "red"); g.line(430, 100, 430, 110); g.text(424, 130, "Rx across meter", "red", 12, "end");
      g.svg.appendChild(g.rc.arc(340, 168, 150, 60, PI * 1.15, PI * 1.85, false, { stroke: INK.blue, strokeWidth: 1.6, roughness: .4 })); g.text(275, 160, "0", "blue", 14, "middle", "700"); g.text(405, 160, "∞", "blue", 14, "middle", "700"); g.text(340, 155, "shunt: 0 at left", "blue", 11); return g.svg; },
    loc() { const g = mk(440, 160); const X = t => 50 + t * 70, Y = v => 130 - v * 105; g.axes(50, 130, 370, 120, "t", "v");
      g.fn(t => exp(-t / 1.5), 0, 5, X, Y, "blue"); g.text(56, Y(1), "V", "blue", 13, "start"); g.dash(X(2), 130, X(2), Y(exp(-2 / 1.5)), "red"); g.text(X(2) + 6, Y(exp(-2 / 1.5)) - 4, "v after t", "red", 12, "start");
      g.text(260, 50, "v = V e^(−t/RC)", "blue", 13, "start", "700"); g.text(260, 72, "R = 0.4343 t / [C log₁₀(V/v)]", "red", 13, "start", "700"); return g.svg; },
    earth() { const g = mk(450, 185);
      g.line(20, 60, 430, 60, "green", { strokeWidth: 2 }); [[50, "E"], [230, "P"], [400, "C"]].forEach(([x, l]) => { g.line(x, 40, x, 90, "black", { strokeWidth: 3 }); g.text(x, 32, l, "red", 14, "middle", "700"); });
      g.text(140, 82, "← x →", "grey", 11); g.text(230, 104, "P moved along E–C", "grey", 11);
      const X = t => 50 + t * 350, Y = v => 175 - v * 60; g.line(50, 175, 400, 175, "grey");
      g.curve([[X(0), Y(0)], [X(.15), Y(.6)], [X(.35), Y(.88)], [X(.62), Y(.95)], [X(.8), Y(1.05)], [X(.92), Y(1.5)], [X(.98), Y(1.9)]], "blue");
      g.dash(X(.62), 175, X(.62), Y(.95), "red"); g.text(X(.62) + 6, Y(.95) - 6, "flat zone: 62 % of E–C", "red", 12, "start"); g.text(56, 130, "R = V/I", "blue", 12, "start"); return g.svg; },
    megger() { const g = mk(450, 160);
      g.circle(60, 80, 56, "purple"); g.text(60, 76, "hand", "purple", 11); g.text(60, 90, "DC gen", "purple", 11); g.line(60, 52, 60, 25).line(60, 108, 60, 135);
      g.line(60, 25, 380, 25).line(60, 135, 380, 135);
      g.res(130, 25, 130, 80, "blue"); coilV(g, 130, 84, 132, "blue"); g.text(142, 110, "pressure (control) coil", "blue", 11, "start");
      g.res(270, 25, 330, 25, "red"); g.text(300, 14, "R" + sub("c"), "red", 11); coilV(g, 380, 30, 80, "red"); g.text(392, 58, "current (deflecting) coil", "red", 11, "end");
      g.dot(380, 82); g.dot(380, 135); g.text(395, 100, "L", "black", 13, "start", "700"); g.text(395, 135, "E", "black", 13, "start", "700"); g.res(380, 82, 380, 132, "orange"); g.text(372, 112, "Rx", "orange", 13, "end", "700");
      g.text(250, 70, "crossed coils, no", "green", 12); g.text(250, 86, "control spring:", "green", 12); g.text(250, 102, "θ ∝ ratio → V-independent", "green", 12); return g.svg; },

    // ---------------- Ch10 ----------------
    ctpt() { const g = mk(450, 175);
      // CT
      g.line(20, 30, 200, 30, "black", { strokeWidth: 2.4 }); g.text(26, 22, "line (primary, 1–few turns)", "black", 11, "start");
      g.circle(110, 52, 40, "orange"); g.ind(70, 75, 150, 75, "red"); g.line(70, 75, 70, 130).line(150, 75, 150, 130); g.line(70, 130, 96, 130); meter(g, 110, 130, "A"); g.line(124, 130, 150, 130);
      g.text(110, 160, "CT: series, 5 A / 1 A sec.", "red", 12, "middle", "700"); g.text(110, 174, "never open secondary!", "red", 11, "middle");
      // PT
      g.line(250, 30, 430, 30, "black", { strokeWidth: 2.4 }).line(250, 50, 430, 50, "black", { strokeWidth: 2.4 }); g.dot(310, 30); g.dot(370, 50);
      g.line(310, 30, 310, 70).line(370, 50, 370, 70); g.ind(310, 70, 370, 70, "blue"); g.ind(310, 90, 370, 90, "blue"); g.line(310, 90, 310, 130).line(370, 90, 370, 130).line(310, 130, 326, 130); meter(g, 340, 130, "V", "blue"); g.line(354, 130, 370, 130);
      g.text(340, 160, "PT: across line, 110 V sec.", "blue", 12, "middle", "700"); g.text(340, 174, "never short secondary", "blue", 11, "middle"); return g.svg; },

    // ---------------- Ch11 ----------------
    dualslope() { const g = mk(450, 170); g.axes(40, 140, 400, 125, "t", "−Vo");
      g.path([[40, 140], [190, 55], [330, 140]], "red"); g.path([[40, 140], [190, 95], [260, 140]], "blue");
      g.dash(190, 30, 190, 140); g.text(115, 158, "T1 fixed (N1 counts)", "black", 12); g.text(260, 158, "T2 ∝ Vin", "green", 12, "middle", "700");
      g.text(100, 78, "slope ∝ Vin", "red", 12, "middle"); g.text(275, 80, "slope ∝ Vref (fixed)", "blue", 12, "start");
      g.text(320, 30, "Vin = Vref · T2 / T1", "purple", 14, "middle", "700"); return g.svg; },
    counter() { const g = mk(450, 175);
      g.fn(t => sin(t), 0, 6 * 2 * PI, t => 90 + t * 5.6, v => 30 - v * 14, "blue", 300); g.text(80, 34, "input", "blue", 12, "end");
      const sq = []; for (let k = 0; k < 6; k++) { const x0 = 90 + k * 2 * PI * 5.6; sq.push([x0, 80], [x0, 64], [x0 + PI * 5.6, 64], [x0 + PI * 5.6, 80], [x0 + 2 * PI * 5.6, 80]); } g.path(sq, "red", { strokeWidth: 1.6 }); g.text(80, 76, "Schmitt", "red", 12, "end");
      g.path([[90, 120], [130, 120], [130, 104], [330, 104], [330, 120], [430, 120]], "green"); g.text(80, 116, "gate T", "green", 12, "end"); g.text(230, 98, "gate open", "green", 11);
      g.text(250, 152, "f = N / T   (N pulses counted while gate open)", "purple", 13, "middle", "700"); g.text(250, 170, "error ±1 count → use period mode for low f", "black", 11.5); return g.svg; },
    r2r() { const g = mk(450, 160);
      const xs = [70, 160, 250, 340]; g.line(40, 40, 400, 40);
      xs.forEach((x, i) => { g.dot(x, 40); g.res(x, 40, x, 110, "red"); g.text(x + 8, 80, "2R", "red", 11, "start"); g.text(x, 128, "b" + i + (i === 3 ? " (MSB)" : i === 0 ? " (LSB)" : ""), "blue", 12, "middle", "700"); });
      [[70, 160], [160, 250], [250, 340]].forEach(([a, b]) => { g.res(a, 40, b, 40, "blue"); g.text((a + b) / 2, 30, "R", "blue", 11); });
      g.res(40, 40, 40, 110, "red"); g.line(40, 110, 40, 130); g.text(32, 80, "2R", "red", 11, "end"); g.text(40, 146, "gnd", "grey", 11);
      g.line(340, 40, 410, 40); g.text(415, 44, "Vo", "black", 13, "start", "700");
      g.text(230, 156, "only R and 2R values · Vo = Vref · D / 2ⁿ", "purple", 12.5, "middle", "700"); return g.svg; },
    das() { const g = mk(450, 110);
      const B = [["transducer", "orange"], ["signal cond.", "blue"], ["MUX", "purple"], ["S/H", "red"], ["ADC", "green"], ["µP / record", "black"]];
      B.forEach(([l, c], i) => { box(g, 6 + i * 74, 35, 64, 34, l, c, 10.5); if (i) g.arrow(i * 74 - 4, 52, i * 74 + 6, 52); });
      g.text(225, 98, "data acquisition chain (DAS)", "black", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch12 ----------------
    crt() { const g = mk(450, 175);
      g.path([[20, 70], [200, 70], [380, 20], [380, 150], [200, 100], [20, 100], [20, 70]], "grey"); g.line(380, 20, 380, 150, "green", { strokeWidth: 4 });
      [[38, "H/K"], [62, "G"], [88, "A1"], [112, "A2"], [136, "A3"]].forEach(([x, l]) => { g.line(x, 76, x, 94, "black", { strokeWidth: 2 }); g.text(x, 120, l, "black", 11); });
      g.line(160, 74, 185, 74, "red", { strokeWidth: 2 }).line(160, 96, 185, 96, "red", { strokeWidth: 2 }); g.text(172, 62, "Y", "red", 13, "middle", "700");
      g.line(212, 72, 212, 98, "blue", { strokeWidth: 2 }).line(236, 66, 236, 104, "blue", { strokeWidth: 2 }); g.text(224, 60, "X", "blue", 13, "middle", "700");
      g.path([[40, 85], [190, 85], [380, 55]], "purple", { strokeWidth: 1.4 }); g.dot(380, 55, "purple");
      g.text(90, 140, "electron gun", "black", 12); g.text(300, 160, "phosphor screen", "green", 12); g.text(300, 40, "aquadag", "grey", 11);
      g.text(70, 30, "G (−ve): intensity", "black", 11); g.text(70, 46, "A2: focus", "black", 11); return g.svg; },
    lissa() { const g = mk(450, 150);
      const L = (cx, ph, a, b, lab, c) => { const p = []; for (let i = 0; i <= 120; i++) { const t = 2 * PI * i / 120; p.push([cx + 30 * sin(a * t), 60 - 30 * sin(b * t + ph)]); } g.path(p, c, { strokeWidth: 1.8 }); g.rect(cx - 34, 26, 68, 68, "grey", { roughness: .3, strokeWidth: 1 }); g.text(cx, 116, lab, c, 11.5, "middle", "700"); };
      L(45, 0, 1, 1, "1:1, 0°", "blue"); L(130, PI / 4, 1, 1, "1:1, 45°", "blue"); L(215, PI / 2, 1, 1, "1:1, 90°", "blue"); L(300, PI, 1, 1, "1:1, 180°", "blue"); L(395, 0, 1, 2, "fy:fx = 2:1", "red");
      g.text(225, 142, "sin φ = Y-intercept / Y-max ;  fy/fx = horizontal tangencies / vertical tangencies", "black", 11); return g.svg; },
    sweep() { const g = mk(440, 130); const p = [[40, 100]]; for (let k = 0; k < 3; k++) { const x = 40 + k * 120; p.push([x + 100, 30], [x + 120, 100]); } g.path(p, "blue"); g.axes(40, 100, 390, 85, "t", "Vx");
      g.text(90, 50, "trace", "blue", 12); g.text(160, 118, "retrace (blanked)", "red", 12); return g.svg; },
    probe() { const g = mk(450, 140);
      g.line(20, 50, 80, 50); g.res(80, 50, 180, 50, "red"); g.line(80, 50, 80, 90).line(180, 50, 180, 90); g.cap(80, 90, 180, 90, "red"); g.text(130, 30, "R1 = 9 MΩ", "red", 12); g.text(130, 116, "C1 (adjust)", "red", 12);
      g.line(180, 50, 300, 50); g.dot(300, 50); g.line(300, 50, 300, 60); g.res(300, 60, 300, 120, "blue"); g.line(300, 50, 360, 50).line(360, 50, 360, 60); g.cap(360, 60, 360, 120, "blue"); g.line(300, 120, 360, 120);
      g.text(310, 136, "scope R2 = 1 MΩ ∥ C2", "blue", 11); g.text(420, 60, "10 : 1", "purple", 15, "middle", "700"); g.text(420, 84, "R1C1 = R2C2", "purple", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch13 ----------------
    potload() { const g = mk(440, 165); const X = x => 50 + x * 330, Y = v => 140 - v * 120; g.axes(50, 140, 360, 130, "x = xi/xt", "eo/ei");
      g.fn(x => x, 0, 1, X, Y, "green"); [[1, "blue"], [5, "red"]].forEach(([k, c]) => g.fn(x => x / (1 + k * x * (1 - x)), 0, 1, X, Y, c));
      g.text(X(.5) - 8, Y(.5) - 10, "ideal (Rm = ∞)", "green", 11, "end"); g.text(X(.75), Y(.5) + 8, "Rp/Rm = 1", "blue", 11, "start"); g.text(X(.6), Y(.24) + 12, "Rp/Rm = 5", "red", 11, "start");
      g.dash(X(2 / 3), 140, X(2 / 3), 30, "grey"); g.text(X(2 / 3), 24, "max error at x = 2/3", "black", 11); return g.svg; },
    lvdt() { const g = mk(450, 190);
      g.rect(30, 40, 60, 60, "red"); g.rect(100, 40, 60, 60, "blue"); g.rect(170, 40, 60, 60, "red"); g.text(60, 34, "S1", "red", 12); g.text(130, 34, "P", "blue", 12); g.text(200, 34, "S2", "red", 12);
      g.rect(80, 64, 100, 12, "grey", { fill: INK.grey, fillStyle: "solid" }); g.arrow(180, 70, 245, 70, "black"); g.text(250, 74, "core (Ni-Fe)", "grey", 11, "start");
      g.text(130, 122, "Eo = Es1 − Es2 (series opposition)", "purple", 12, "middle", "700");
      const X = x => 340 + x * 90, Y = v => 115 - v * 70; g.line(260, 115, 440, 115, "grey"); g.arrow(340, 180, 340, 40);
      g.path([[X(-1), Y(.85)], [X(-.8), Y(.8)], [X(0), Y(0)], [X(.8), Y(.8)], [X(1), Y(.85)]], "blue"); g.text(345, 40, "|Eo|", "blue", 12, "start");
      g.text(X(-.55), 150, "180°", "red", 12); g.text(X(.55), 150, "0°", "red", 12); g.text(340, 134, "null", "black", 11);
      g.text(X(.9), 168, "core →", "black", 11, "end"); g.text(350, 186, "linear range · phase gives direction", "green", 11, "middle"); return g.svg; },
    capx() { const g = mk(450, 130);
      const P = (x, l, f) => { g.line(x, 30, x + 80, 30, "blue", { strokeWidth: 3 }); f(x); g.text(x + 40, 120, l, "black", 11.5, "middle", "700"); };
      P(20, "vary d (∝ 1/d)", x => { g.line(x, 80, x + 80, 80, "blue", { strokeWidth: 3 }); g.arrow(x + 40, 90, x + 40, 106, "red"); g.arrow(x + 40, 76, x + 40, 50, "red"); });
      P(175, "vary A (linear)", x => { g.line(x + 30, 80, x + 110, 80, "blue", { strokeWidth: 3 }); g.arrow(x + 110, 92, x + 140, 92, "red"); });
      P(330, "vary ε (level)", x => { g.line(x, 80, x + 80, 80, "blue", { strokeWidth: 3 }); g.rect(x + 10, 42, 40, 30, "green", { fill: "rgba(19,134,111,.25)", fillStyle: "solid" }); g.arrow(x + 50, 57, x + 80, 57, "red"); });
      g.text(225, 14, "C = ε₀εr A / d", "purple", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch14 ----------------
    sgauge() { const g = mk(450, 140);
      g.rect(40, 20, 220, 90, "grey", { fill: "rgba(224,168,0,.12)", fillStyle: "solid" }); const p = [[60, 100]]; for (let i = 0; i < 8; i++) { const x = 70 + i * 20; p.push([x, 100], [x, 35], [x + 10, 35], [x + 10, 100]); } p.push([240, 100]); g.path(p, "red", { strokeWidth: 1.6 });
      g.rect(30, 92, 30, 18, "orange", { fill: INK.orange, fillStyle: "solid" }); g.rect(240, 92, 30, 18, "orange", { fill: INK.orange, fillStyle: "solid" }); g.arrow(150, 125, 230, 125, "blue"); g.arrow(150, 125, 70, 125, "blue"); g.text(150, 138, "gauge axis (sensitive)", "blue", 11);
      g.text(280, 40, "GF = (ΔR/R) / ε", "purple", 14, "start", "700"); g.text(280, 62, "= 1 + 2ν + (Δρ/ρ)/ε", "purple", 12, "start"); g.text(280, 88, "foil/wire GF ≈ 2", "green", 12, "start"); g.text(280, 106, "semiconductor 50–200", "red", 12, "start"); return g.svg; },

    // ---------------- Ch15 ----------------
    tcurves() { const g = mk(450, 170);
      const X = t => 40 + t * 1.6, Y = v => 140 - v * 50; g.axes(40, 140, 180, 125, "T", "R/R₀");
      g.fn(t => 1 + .00385 * t * 2.2, 0, 100, X, Y, "blue"); g.fn(t => 2.4 * exp(-.03 * t), 0, 100, X, Y, "red"); g.text(205, 30, "RTD (PTC, linear)", "blue", 11, "end"); g.text(150, 105, "NTC thermistor", "red", 11, "start");
      g.text(120, 162, "resistance thermometers", "black", 12, "middle", "700");
      g.axes(260, 140, 180, 125, "ΔT", "emf"); g.fn(t => .9 * t + .0025 * t * t, 0, 110, t => 260 + t * 1.6, v => 140 - v, "green"); g.text(270, 30, "thermocouple", "green", 11, "start"); g.text(270, 46, "(µV/°C, small)", "green", 11, "start");
      g.text(350, 162, "e = aΔT + bΔT²", "black", 12, "middle", "700"); return g.svg; },
    tcouple() { const g = mk(450, 130);
      g.curve([[60, 60], [150, 30], [240, 30], [330, 60]], "red"); g.curve([[60, 60], [150, 90], [240, 90], [330, 60]], "blue");
      g.dot(60, 60, "black"); g.dot(330, 60, "black"); g.text(52, 64, "hot T1", "red", 12, "end"); g.text(338, 64, "cold T2 (ref)", "blue", 12, "start");
      g.text(195, 22, "metal A", "red", 12); g.text(195, 108, "metal B", "blue", 12); meter(g, 195, 60, "mV", "purple", 30);
      g.text(225, 126, "Seebeck: emf ∝ (T1 − T2) — active transducer", "black", 12); return g.svg; },

    // ---------------- Ch16 ----------------
    pressure() { const g = mk(450, 175);
      // U tube
      g.line(40, 20, 40, 140, "black").line(70, 20, 70, 140, "black").line(110, 20, 110, 140, "black").line(140, 20, 140, 140, "black");
      g.svg.appendChild(g.rc.arc(90, 140, 100, 70, 0, PI, false, { stroke: INK.black, strokeWidth: 1.6, roughness: .4 })); g.svg.appendChild(g.rc.arc(90, 140, 40, 26, 0, PI, false, { stroke: INK.black, strokeWidth: 1.6, roughness: .4 }));
      g.rect(42, 100, 26, 40, "blue", { fill: "rgba(29,61,143,.35)", fillStyle: "solid", roughness: .3 }); g.rect(112, 60, 26, 80, "blue", { fill: "rgba(29,61,143,.35)", fillStyle: "solid", roughness: .3 });
      g.arrow(55, 10, 55, 40, "red"); g.text(55, 8, "p1", "red", 12); g.text(125, 8, "p2", "red", 12); g.dash(140, 60, 165, 60); g.dash(68, 100, 165, 100); g.arrow(160, 62, 160, 98, "green"); g.text(166, 84, "h", "green", 13, "start");
      g.text(90, 172, "Δp = ρgh", "purple", 13, "middle", "700");
      // Bourdon
      g.svg.appendChild(g.rc.arc(320, 95, 140, 140, PI * .6, PI * 2.1, false, { stroke: INK.orange, strokeWidth: 5, roughness: .4 })); g.line(300, 162, 300, 170, "black", { strokeWidth: 3 }); g.text(300, 172, "", "black");
      g.line(320, 95, 270, 55, "red", { strokeWidth: 2 }); g.dot(320, 95, "red"); g.text(320, 172, "Bourdon tube (C-type)", "orange", 12, "middle", "700"); g.text(400, 40, "tip moves", "black", 11, "start"); g.text(400, 56, "as p rises", "black", 11, "start"); return g.svg; },
    venturi() { const g = mk(450, 165);
      g.path([[20, 50], [110, 50], [190, 75], [240, 75], [420, 45]], "black"); g.path([[20, 130], [110, 130], [190, 105], [240, 105], [420, 135]], "black");
      [70, 90, 110].forEach(y => g.arrow(30, y, 90, y, "blue", { strokeWidth: 1.3 })); [82, 90, 98].forEach(y => g.arrow(195, y, 235, y, "red", { strokeWidth: 1.3 }));
      g.text(65, 150, "A1, v1, p1", "blue", 12); g.text(215, 150, "throat A2, v2↑, p2↓", "red", 12); g.text(340, 150, "long diffuser", "grey", 11);
      g.line(70, 50, 70, 15, "green").line(215, 75, 215, 15, "green"); g.dash(70, 25, 215, 25); g.text(142, 18, "Δp", "green", 13, "middle", "700");
      g.text(350, 22, "Q ∝ √Δp", "purple", 15, "middle", "700"); return g.svg; },

    // ---------------- Ch17 ----------------
    seismic() { const g = mk(450, 170); const X = u => 50 + u * 90, Y = v => 140 - v * 40; g.axes(50, 140, 380, 130, "u = ω/ωn", "Xo/Xi");
      [[.2, "red"], [.7, "green"]].forEach(([z, c]) => g.fn(u => Math.min(3, u * u / sqrt((1 - u * u) ** 2 + (2 * z * u) ** 2)), .02, 4, X, Y, c, 160));
      g.dash(50, Y(1), 430, Y(1)); g.text(436, Y(1) + 4, "1", "black", 12, "end"); g.dash(X(1), 140, X(1), 20); g.text(X(1), 156, "1", "black", 12);
      g.text(X(1.15), 26, "ζ = 0.2", "red", 12, "start"); g.text(X(2.6), Y(1) - 8, "ζ = 0.7", "green", 12, "middle");
      g.text(X(.3), 120, "accelerometer", "blue", 11, "middle", "700"); g.text(X(.3), 132, "(u ≪ 1)", "blue", 11, "middle"); g.text(X(3.2), 120, "vibrometer (u ≫ 1)", "blue", 11, "middle", "700"); return g.svg; },
    strobe() { const g = mk(440, 120);
      g.circle(90, 60, 90, "black"); g.line(90, 60, 90, 18, "red", { strokeWidth: 3 }); g.dot(90, 60);
      [0, 1, 2, 3, 4, 5].forEach(k => { const a = k * PI / 3; g.line(220, 60, 220 + 40 * cos(a), 60 + 40 * sin(a), "grey"); }); g.circle(220, 60, 90, "grey");
      g.text(90, 116, "one mark", "black", 11); g.text(220, 116, "toothed rotor (T teeth)", "black", 11);
      g.text(300, 40, "strobe: N = f (rpm) / m", "red", 12, "start", "700"); g.text(300, 64, "pickup: rps =", "blue", 12, "start", "700"); g.text(300, 82, "pulses/s ÷ T", "blue", 12, "start", "700"); return g.svg; }
  });
})();
