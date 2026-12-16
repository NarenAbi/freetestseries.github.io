// Hand-drawn figures for the Communication Systems notebook (uses the shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, PI = Math.PI, sqrt = Math.sqrt, abs = Math.abs, log = Math.log;

  // ---------------- local helpers ----------------
  function box(g, x, y, w, h, label, c = "blue", size = 12) { g.rect(x, y, w, h, c, { fill: "#fff", fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 4, label, c, size, "middle", "700"); return g; }
  function mult(g, x, y, c = "red") { g.circle(x, y, 24, c, { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, "×", c, 16, "middle", "700"); return g; }
  function sum(g, x, y, c = "red") { g.circle(x, y, 24, c, { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, "Σ", c, 14, "middle", "700"); return g; }
  function spike(g, x, y0, h, c = "blue", lab, ls = 11) { g.arrow(x, y0, x, y0 - h, c, { strokeWidth: 2 }); if (lab) g.text(x, y0 - h - 5, lab, c, ls); return g; }
  function tri(g, x1, x2, y0, h, c = "blue", rise = true) { g.poly(rise ? [[x1, y0], [x2, y0 - h], [x2, y0]] : [[x1, y0], [x1, y0 - h], [x2, y0]], c, { fill: c === "blue" ? "#cfdcff" : c === "red" ? "#ffd2cc" : c === "green" ? "#c9f0e5" : "#eadcff", fillStyle: "hachure", hachureGap: 5 }); return g; }
  function wave(g, f, x0, x1, ym, amp, c = "blue", n = 160) { g.fn(f, 0, 1, t => x0 + t * (x1 - x0), v => ym - v * amp, c, n, { strokeWidth: 1.5 }); return g; }
  function bits(g, x0, y, w, arr, c = "grey") { arr.forEach((b, i) => g.text(x0 + w * (i + .5), y, String(b), c, 12, "middle", "700")); return g; }

  NB.add({
    cscover() { const g = mk(440, 190);
      g.line(70, 110, 70, 40, "grey", { strokeWidth: 2 }); g.line(55, 110, 70, 40, "grey").line(85, 110, 70, 40, "grey"); [20, 32, 44].forEach((r, i) => g.curve([[70 + r * .7, 40 - r * .7], [70 + r, 40], [70 + r * .7, 40 + r * .7]], ["red", "orange", "green"][i], { strokeWidth: 1.6 }));
      wave(g, t => (1 + .6 * sin(2 * PI * 2 * t)) * sin(2 * PI * 22 * t), 140, 300, 75, 30, "blue", 300);
      wave(g, t => sin(2 * PI * (14 * t + 1.6 * sin(2 * PI * 2 * t) / (2 * PI) * 2 * PI / 2)), 140, 300, 150, 22, "purple", 300);
      g.text(320, 80, "AM", "blue", 16, "start", "700"); g.text(320, 155, "FM", "purple", 16, "start", "700");
      g.text(390, 80, "0101", "red", 15, "middle", "700"); g.text(390, 155, "PCM", "red", 15, "middle", "700");
      g.text(220, 185, "send · modulate · receive", "black", 13, "middle"); return g.svg; },

    // ---------------- Ch1 ----------------
    csblock() { const g = mk(450, 150);
      const B = [["Source", "green"], ["Transmitter", "blue"], ["Channel", "red"], ["Receiver", "blue"], ["User", "green"]];
      B.forEach(([s, c], i) => { box(g, 8 + i * 89, 40, 74, 38, s, c, 11.5); if (i < 4) g.arrow(82 + i * 89, 59, 97 + i * 89, 59, "black"); });
      g.arrow(223, 128, 223, 80, "purple"); g.text(223, 142, "noise, distortion, interference", "purple", 12);
      g.text(45, 30, "message", "grey", 11).text(134, 30, "modulate", "grey", 11).text(312, 30, "demodulate", "grey", 11); return g.svg; },
    csmodwave() { const g = mk(450, 205); const X0 = 70, X1 = 440;
      const rows = [["message", t => sin(2 * PI * 2 * t), "green"], ["carrier", t => sin(2 * PI * 22 * t), "grey"], ["AM", t => (1 + .7 * sin(2 * PI * 2 * t)) * sin(2 * PI * 22 * t) / 1.7, "blue"], ["FM", t => sin(2 * PI * 22 * t + 2.6 * (-cos(2 * PI * 2 * t))), "purple"]];
      rows.forEach(([l, f, c], i) => { const y = 25 + i * 50; g.text(X0 - 8, y + 5, l, c, 12.5, "end", "700"); g.line(X0, y, X1, y, "grey", { strokeWidth: .6 }); wave(g, f, X0, X1, y, 18, c, 400); });
      return g.svg; },
    csprop() { const g = mk(450, 175);
      g.curve([[10, 160], [225, 128], [440, 160]], "green", { strokeWidth: 2.4 }); g.text(225, 168, "earth", "green", 12);
      g.curve([[10, 30], [225, 8], [440, 30]], "purple", { strokeWidth: 1.4, strokeLineDash: [6, 5] }); g.text(225, 22, "ionosphere (F layer)", "purple", 12);
      g.line(40, 155, 40, 125, "black", { strokeWidth: 2 }); g.line(410, 155, 410, 125, "black", { strokeWidth: 2 });
      g.curve([[40, 140], [120, 128], [200, 132]], "orange", { strokeWidth: 1.8 }); g.text(120, 120, "ground wave", "orange", 11.5);
      g.path([[40, 125], [225, 14], [410, 125]], "red"); g.text(300, 70, "sky wave (HF)", "red", 11.5, "start");
      g.arrow(40, 126, 120, 105, "blue"); g.text(150, 98, "space / LOS (VHF+)", "blue", 11.5); return g.svg; },

    // ---------------- Ch2 ----------------
    cssinc() { const g = mk(450, 150);
      g.axes(20, 115, 150, 90, "t", ""); g.path([[30, 115], [70, 115], [70, 45], [130, 45], [130, 115], [165, 115]], "blue"); g.text(100, 38, "rect, width τ", "blue", 12); g.text(100, 135, "time", "grey", 11);
      g.arrow(205, 115, 440, 115).arrow(322, 130, 322, 20); const X = f => 322 + f * 38, Y = v => 115 - v * 85;
      g.fn(f => abs(f) < 1e-6 ? 1 : sin(PI * f) / (PI * f), -3, 3, X, Y, "red", 140);
      g.text(X(1), 146, "1/τ", "red", 11).text(X(-1), 146, "−1/τ", "red", 11); g.text(400, 50, "τ sinc fτ", "red", 13, "middle", "700"); g.text(436, 132, "f", "grey", 12, "end"); return g.svg; },

    // ---------------- Ch3 AM ----------------
    csam() { const g = mk(450, 170); const X0 = 70, X1 = 440, ym = 85, A = 40, mu = .6;
      g.line(X0, ym, X1, ym, "grey", { strokeWidth: .6 });
      wave(g, t => (1 + mu * sin(2 * PI * 2 * t)) * sin(2 * PI * 30 * t), X0, X1, ym, A, "blue", 600);
      wave(g, t => 1 + mu * sin(2 * PI * 2 * t), X0, X1, ym, A, "red"); wave(g, t => -(1 + mu * sin(2 * PI * 2 * t)), X0, X1, ym, A, "red");
      g.dash(X0, ym - A * (1 + mu), 150, ym - A * (1 + mu), "green"); g.dash(X0, ym - A * (1 - mu), 150, ym - A * (1 - mu), "green");
      g.text(X0 - 6, ym - A * (1 + mu) + 4, "V<tspan font-size='10' dy='3'>max</tspan>", "green", 13, "end"); g.text(X0 - 6, ym - A * (1 - mu) + 4, "V<tspan font-size='10' dy='3'>min</tspan>", "green", 13, "end");
      g.text(225, 165, "envelope (red) = A<tspan font-size='10' dy='3'>c</tspan>[1 + μ m(t)] follows the message", "black", 12.5); return g.svg; },
    csamspec() { const g = mk(450, 165); g.arrow(15, 118, 440, 118).arrow(225, 135, 225, 15);
      const half = (s) => { const c = 225 + s * 120; spike(g, c, 118, 85, "red", s > 0 ? "A<tspan font-size='9' dy='3'>c</tspan>/2" : ""); tri(g, c, c + 45, 118, 40, "blue", false); tri(g, c - 45, c, 118, 40, "green", true); g.text(c, 134, s > 0 ? "f<tspan font-size='9' dy='3'>c</tspan>" : "−f<tspan font-size='9' dy='3'>c</tspan>", "black", 12); };
      half(1); half(-1); g.text(368, 70, "USB", "blue", 11.5, "middle", "700"); g.text(322, 70, "LSB", "green", 11.5, "middle", "700");
      g.arrow(300, 152, 390, 152, "purple"); g.arrow(390, 152, 300, 152, "purple"); g.text(398, 156, "2W", "purple", 12, "start"); return g.svg; },
    csover() { const g = mk(450, 175); const one = (x0, mu, lab, c) => { const ym = 75, A = 24; g.line(x0, ym, x0 + 135, ym, "grey", { strokeWidth: .5 });
        wave(g, t => (1 + mu * sin(2 * PI * 1.5 * t)) * sin(2 * PI * 22 * t), x0, x0 + 135, ym, A, c, 400); wave(g, t => Math.max(0, 1 + mu * sin(2 * PI * 1.5 * t)), x0, x0 + 135, ym, A, "red"); g.text(x0 + 67, 168, lab, c, 12, "middle", "700"); };
      one(8, .5, "μ < 1 under", "blue"); one(157, 1, "μ = 1 (100 %)", "green"); one(306, 1.6, "μ > 1 over → distortion", "purple"); return g.svg; },
    cstrap() { const g = mk(440, 150); g.poly([[150, 20], [290, 50], [290, 100], [150, 130]], "blue", { fill: "#cfdcff", fillStyle: "hachure", hachureGap: 6 });
      g.arrow(125, 75, 125, 22, "red"); g.arrow(125, 75, 125, 128, "red"); g.text(118, 80, "L₁ = 2V<tspan font-size='9' dy='3'>max</tspan>", "red", 12, "end");
      g.arrow(315, 75, 315, 52, "green"); g.arrow(315, 75, 315, 98, "green"); g.text(322, 80, "L₂ = 2V<tspan font-size='9' dy='3'>min</tspan>", "green", 12, "start");
      g.text(220, 146, "μ = (L₁ − L₂)/(L₁ + L₂) · triangle → μ = 1", "black", 12.5); return g.svg; },
    cssqlaw() { const g = mk(450, 115); g.text(10, 35, "m(t)", "green", 12, "start"); g.text(10, 85, "A<tspan font-size='9' dy='3'>c</tspan> cos ω<tspan font-size='9' dy='3'>c</tspan>t", "red", 12, "start");
      g.arrow(55, 32, 95, 55, "green").arrow(75, 82, 95, 62, "red"); sum(g, 108, 58); g.arrow(120, 58, 160, 58); box(g, 160, 38, 100, 40, "non-linear", "purple", 12); g.text(210, 95, "a v + b v²", "purple", 11.5);
      g.arrow(260, 58, 290, 58); box(g, 290, 38, 80, 40, "BPF f<tspan font-size='9' dy='3'>c</tspan>, 2W", "blue", 11); g.arrow(370, 58, 405, 58); g.text(425, 62, "AM", "blue", 13, "middle", "700"); return g.svg; },
    csenv() { const g = mk(450, 165);
      g.text(15, 45, "AM in", "blue", 12, "start"); g.line(15, 55, 60, 55); g.poly([[60, 45], [60, 65], [78, 55]], "red", { fill: "#fff", fillStyle: "solid" }); g.line(78, 45, 78, 65, "red", { strokeWidth: 2 }); g.line(78, 55, 140, 55);
      g.cap(120, 55, 120, 120, "blue"); g.res(165, 55, 165, 120); g.line(140, 55, 165, 55).line(15, 120, 165, 120); g.text(130, 90, "C", "blue", 12, "end").text(176, 92, "R", "black", 12, "start");
      g.arrow(165, 55, 195, 55); g.text(205, 58, "out", "black", 12, "start");
      const X0 = 235, X1 = 440, ym = 85; wave(g, t => (1 + .6 * sin(2 * PI * 1.2 * t)) * sin(2 * PI * 18 * t), X0, X1, ym, 32, "blue", 300);
      const pts = []; let v = 1.1; for (let i = 0; i <= 300; i++) { const t = i / 300, s = (1 + .6 * sin(2 * PI * 1.2 * t)) * sin(2 * PI * 18 * t); v = Math.max(s, v * .985); pts.push([X0 + t * (X1 - X0), ym - v * 32]); } g.path(pts, "red", { strokeWidth: 1.8 });
      g.text(337, 160, "RC follows the peaks (red)", "red", 12); return g.svg; },

    // ---------------- Ch4 ----------------
    csfamily() { const g = mk(450, 160); const row = (y, lab, c, parts) => { g.line(70, y, 300, y, "grey", { strokeWidth: .8 }); g.text(62, y - 3, lab, c, 12, "end", "700"); parts(y); };
      row(38, "DSB-FC", "blue", y => { tri(g, 150, 210, y, 22, "green"); spike(g, 210, y, 32, "red"); tri(g, 210, 270, y, 22, "blue", false); });
      row(78, "DSB-SC", "green", y => { tri(g, 150, 210, y, 22, "green"); tri(g, 210, 270, y, 22, "blue", false); });
      row(118, "SSB", "purple", y => { tri(g, 210, 270, y, 22, "blue", false); });
      row(155, "VSB", "orange", y => { g.poly([[190, y], [210, y - 6], [270, y - 22], [270, y]], "orange", { fill: "#ffe3c2", fillStyle: "hachure", hachureGap: 5 }); });
      g.text(375, 34, "2W, carrier wasted", "blue", 11.5).text(375, 74, "2W, coherent", "green", 11.5).text(375, 114, "W (least)", "purple", 11.5).text(375, 151, "W + vestige", "orange", 11.5); return g.svg; },
    csbal() { const g = mk(450, 150); g.text(8, 32, "m(t)", "green", 12, "start"); g.text(8, 120, "−m(t)", "green", 12, "start");
      box(g, 60, 15, 95, 36, "AM mod. 1", "blue", 11.5); box(g, 60, 100, 95, 36, "AM mod. 2", "blue", 11.5); g.arrow(40, 33, 60, 33, "green").arrow(45, 118, 60, 118, "green");
      g.text(108, 78, "A<tspan font-size='9' dy='3'>c</tspan> cos ω<tspan font-size='9' dy='3'>c</tspan>t", "red", 12); g.arrow(108, 65, 108, 51, "red").arrow(108, 85, 108, 100, "red");
      g.arrow(155, 33, 210, 68, "blue").arrow(155, 118, 210, 82, "blue"); sum(g, 222, 75); g.text(205, 62, "+", "black", 13).text(205, 98, "−", "black", 15);
      g.arrow(234, 75, 285, 75); g.text(360, 70, "2k<tspan font-size='9' dy='3'>a</tspan>A<tspan font-size='9' dy='3'>c</tspan> m(t) cos ω<tspan font-size='9' dy='3'>c</tspan>t", "blue", 12.5); g.text(360, 92, "carrier cancels → DSB-SC", "red", 11.5); return g.svg; },
    csring() { const g = mk(450, 170); const C = [225, 85], d = 50;
      const P = { T: [C[0], C[1] - d], R: [C[0] + d, C[1]], B: [C[0], C[1] + d], L: [C[0] - d, C[1]] };
      [["L", "T", "red", "D₁"], ["T", "R", "blue", "D₃"], ["R", "B", "red", "D₂"], ["B", "L", "blue", "D₄"]].forEach(([a, b, c, l]) => { const [x1, y1] = P[a], [x2, y2] = P[b]; g.line(x1, y1, x2, y2, c, { strokeWidth: 2 }); const mx = (x1 + x2) / 2, my = (y1 + y2) / 2; g.dot(mx, my, c); g.text(mx + (mx > C[0] ? 12 : -12), my + (my > C[1] ? 14 : -6), l, c, 12, mx > C[0] ? "start" : "end"); });
      g.ind(110, 35, 110, 135, "green"); g.line(110, 35, 175, 35).line(175, 35, P.L[0], P.L[1]).line(110, 135, 175, 135).line(175, 135, P.B[0], P.B[1]);
      g.ind(340, 35, 340, 135, "purple"); g.line(P.T[0], P.T[1], 275, 35).line(275, 35, 340, 35).line(P.R[0], P.R[1], 275, 135).line(275, 135, 340, 135);
      g.text(70, 90, "m(t)", "green", 13, "middle", "700"); g.text(400, 90, "DSB-SC", "purple", 13, "middle", "700"); g.text(225, 162, "square-wave carrier fed between the centre-taps", "red", 12); return g.svg; },
    cscostas() { const g = mk(450, 175); g.text(5, 92, "DSB-SC", "blue", 12, "start"); g.line(55, 88, 80, 88).line(80, 30, 80, 145).arrow(80, 30, 110, 30).arrow(80, 145, 110, 145);
      mult(g, 122, 30); mult(g, 122, 145); box(g, 150, 14, 60, 32, "LPF", "blue"); box(g, 150, 129, 60, 32, "LPF", "blue"); g.line(134, 30, 150, 30).line(134, 145, 150, 145);
      g.arrow(210, 30, 330, 30); g.text(395, 34, "output m(t)", "green", 12, "middle", "700"); g.text(260, 22, "I: ½m cos φ", "green", 11); g.text(260, 160, "Q: ½m sin φ", "orange", 11);
      g.line(210, 145, 300, 145); g.line(300, 145, 300, 100).line(300, 30, 300, 75); mult(g, 300, 88, "purple"); box(g, 230, 72, 50, 32, "LPF", "purple", 11); g.arrow(288, 88, 280, 88, "purple");
      box(g, 100, 72, 50, 32, "VCO", "red"); g.arrow(230, 88, 150, 88, "purple"); g.arrow(125, 72, 125, 42, "red"); g.text(132, 60, "cos", "red", 10.5, "start"); g.arrow(125, 104, 125, 133, "red"); g.text(132, 122, "−90° → sin", "red", 10.5, "start"); return g.svg; },
    csssb() { const g = mk(450, 165); g.text(8, 85, "m(t)", "green", 12, "start"); g.line(42, 82, 60, 82).line(60, 30, 60, 135).arrow(60, 30, 168, 30, "green");
      box(g, 80, 118, 70, 32, "−90° (m̂)", "purple", 11); g.line(60, 135, 80, 135); g.arrow(150, 135, 168, 135, "purple"); mult(g, 180, 30); mult(g, 180, 135);
      box(g, 155, 67, 50, 30, "osc", "red", 11); g.arrow(180, 67, 180, 42, "red"); g.text(188, 58, "cos", "red", 10.5, "start"); box(g, 215, 67, 48, 30, "−90°", "red", 11); g.line(205, 82, 215, 82, "red"); g.arrow(239, 97, 239, 120, "red").line(239, 120, 192, 135, "red"); g.text(250, 132, "sin", "red", 10.5, "start");
      g.arrow(192, 30, 300, 75).arrow(192, 135, 300, 90); sum(g, 312, 82); g.text(292, 64, "+", "black", 13).text(292, 110, "∓", "black", 13); g.arrow(324, 82, 360, 82); g.text(400, 78, "SSB", "blue", 14, "middle", "700"); g.text(400, 98, "− USB, + LSB", "blue", 11); return g.svg; },
    csvsb() { const g = mk(450, 155); g.arrow(20, 110, 440, 110); const fc = 200;
      g.poly([[fc - 40, 110], [fc + 40, 30], [fc + 200, 30], [fc + 200, 110]], "orange", { fill: "#ffe3c2", fillStyle: "hachure", hachureGap: 6 });
      g.line(fc, 30, fc, 115, "red"); g.text(fc, 128, "f<tspan font-size='9' dy='3'>c</tspan>", "red", 12); g.dash(20, 70, fc, 70); g.text(30, 64, "0.5", "red", 11, "start");
      g.text(fc - 40, 128, "f<tspan font-size='9' dy='3'>c</tspan> − f<tspan font-size='9' dy='3'>v</tspan>", "grey", 11); g.text(fc + 40, 128, "f<tspan font-size='9' dy='3'>c</tspan> + f<tspan font-size='9' dy='3'>v</tspan>", "grey", 11);
      g.text(310, 60, "full USB", "blue", 12, "middle", "700"); g.text(140, 48, "vestige of LSB", "orange", 12); g.text(310, 150, "odd symmetry about f<tspan font-size='9' dy='3'>c</tspan>", "black", 11.5); return g.svg; },

    // ---------------- Ch5 FM ----------------
    csfm() { const g = mk(450, 150); const X0 = 25, X1 = 435;
      g.line(X0, 35, X1, 35, "grey", { strokeWidth: .5 }); wave(g, t => sin(2 * PI * 1.5 * t), X0, X1, 35, 22, "green", 200); g.text(X1, 18, "m(t)", "green", 12, "end");
      g.line(X0, 105, X1, 105, "grey", { strokeWidth: .5 }); wave(g, t => sin(2 * PI * 20 * t - 5 * cos(2 * PI * 1.5 * t)), X0, X1, 105, 28, "purple", 700);
      g.text(225, 146, "crowded where m(t) is high, spread where m(t) is low · amplitude constant", "black", 11.5); return g.svg; },
    csfmpm() { const g = mk(450, 115);
      g.text(10, 32, "m(t)", "green", 12, "start"); box(g, 50, 15, 80, 32, "∫ dt", "orange"); g.arrow(38, 31, 50, 31); g.arrow(130, 31, 160, 31); box(g, 160, 15, 110, 32, "phase mod.", "blue", 11.5); g.arrow(270, 31, 300, 31); g.text(310, 35, "= FM", "purple", 13, "start", "700");
      g.text(10, 87, "m(t)", "green", 12, "start"); box(g, 50, 70, 80, 32, "d/dt", "orange"); g.arrow(38, 86, 50, 86); g.arrow(130, 86, 160, 86); box(g, 160, 70, 110, 32, "freq. mod.", "blue", 11.5); g.arrow(270, 86, 300, 86); g.text(310, 90, "= PM", "red", 13, "start", "700"); return g.svg; },
    csphasor() { const g = mk(450, 140);
      const draw = (x, y, c, lab, kind) => { g.arrow(x, y, x + 110, y, "red", { strokeWidth: 2 }); g.text(x + 55, y + 18, "carrier", "red", 11);
        if (kind === "am") { g.arrow(x + 110, y, x + 140, y - 20, c).arrow(x + 110, y, x + 140, y + 20, c); g.arrow(x, y, x + 160, y, "black", { strokeWidth: 1 }); }
        else { g.arrow(x + 110, y, x + 130, y - 30, c).arrow(x + 130, y - 30, x + 110, y - 60, c); g.dash(x + 110, y, x + 110, y - 60, "black"); g.arrow(x, y, x + 110, y - 60, "black", { strokeWidth: 1 }); }
        g.text(x + 80, y - 75 + (kind === "am" ? 45 : 0), lab, c, 12, "middle", "700"); };
      draw(20, 95, "blue", "AM: sum in line → |A| changes", "am"); draw(250, 110, "purple", "NBFM: sum at 90° → phase changes", "fm"); return g.svg; },
    csbessel() { const g = mk(450, 175); const X = b => 40 + b * 36, Y = v => 85 - v * 62;
      g.arrow(40, 85, 440, 85).arrow(40, 118, 40, 10); g.text(436, 102, "β", "black", 14, "end");
      const J = (n, x) => { let s = 0; for (let k = 0; k < 30; k++) { let t = Math.pow(-1, k) * Math.pow(x / 2, 2 * k + n); for (let i = 1; i <= k; i++) t /= i; for (let i = 1; i <= k + n; i++) t /= i; s += t; } return s; };
      [[0, "red"], [1, "blue"], [2, "green"], [3, "purple"]].forEach(([n, c]) => { g.fn(b => J(n, b), 0, 10.5, X, Y, c, 120); });
      g.text(X(.3), Y(1) + 2, "J₀", "red", 13, "start", "700"); g.text(X(1.8), Y(.58) - 5, "J₁", "blue", 13, "middle", "700"); g.text(X(3.1), Y(.49) - 5, "J₂", "green", 13, "middle", "700"); g.text(X(4.3), Y(.43) - 5, "J₃", "purple", 13, "middle", "700");
      [2.405, 5.52, 8.654].forEach(b => { g.dot(X(b), 85, "red"); g.text(X(b), 132, String(b), "red", 11.5, "middle", "700"); g.dash(X(b), 88, X(b), 120, "red"); }); g.text(240, 160, "carrier nulls: J₀(β) = 0", "red", 12.5); return g.svg; },
    csarm() { const g = mk(450, 160);
      g.text(5, 34, "m(t)", "green", 12, "start"); box(g, 40, 15, 42, 32, "∫", "orange"); g.arrow(30, 31, 40, 31); g.arrow(82, 31, 100, 31); box(g, 100, 15, 82, 32, "NBFM", "blue", 12); g.text(141, 62, "crystal f₁, β ≈ 0.2", "blue", 10.5);
      g.arrow(182, 31, 200, 31); box(g, 200, 15, 66, 32, "× n₁", "purple", 12); g.arrow(266, 31, 284, 31); mult(g, 296, 31); g.text(304, 62, "mixer", "red", 11, "start"); g.arrow(308, 31, 326, 31); box(g, 326, 15, 66, 32, "× n₂", "purple", 12); g.arrow(392, 31, 407, 31); g.text(409, 35, "WBFM", "purple", 10, "start", "700");
      box(g, 270, 80, 52, 30, "osc f₂", "red", 10.5); g.arrow(296, 80, 296, 43, "red");
      g.text(225, 132, "f<tspan font-size='9' dy='3'>c</tspan> = n₂(n₁f₁ − f₂) · Δf = n₁n₂Δf₁", "black", 13, "middle", "700"); g.text(225, 152, "multipliers raise Δf, mixer brings f<tspan font-size='9' dy='3'>c</tspan> back", "grey", 11.5); return g.svg; },

    // ---------------- Ch6 ----------------
    csscurve() { const g = mk(440, 150); g.arrow(30, 75, 420, 75).arrow(220, 140, 220, 10); g.text(418, 92, "f", "black", 13, "end"); g.text(212, 18, "V<tspan font-size='9' dy='3'>out</tspan>", "black", 13, "end");
      g.fn(x => 1.6 * x * exp(-x * x / 1.4), -3.4, 3.4, x => 220 + x * 55, v => 75 - v * 55, "blue", 120);
      g.text(226, 92, "f<tspan font-size='9' dy='3'>c</tspan>", "red", 12, "start"); g.dash(165, 75, 165, 30, "grey"); g.dash(275, 75, 275, 120, "grey"); g.text(330, 40, "linear part ±Δf", "green", 12); g.text(330, 130, "discriminator S-curve", "blue", 12); return g.svg; },
    csslope() { const g = mk(440, 150); g.axes(30, 125, 390, 110, "f", "|H|");
      g.fn(f => 1 / sqrt(1 + 25 * (f - 1) * (f - 1)), .2, 1.8, f => 30 + f * 210, v => 125 - v * 95, "blue", 100);
      g.line(30 + .72 * 210, 125, 30 + .72 * 210, 60, "red"); g.text(30 + .72 * 210, 140, "f<tspan font-size='9' dy='3'>c</tspan>", "red", 12); g.text(240, 22, "f<tspan font-size='9' dy='3'>0</tspan> (tank)", "blue", 12);
      g.text(60, 40, "work on the slope", "green", 12, "start"); g.text(340, 40, "FM → AM, then diode", "purple", 12); return g.svg; },
    csfoster() { const g = mk(440, 120);
      const pa = (x, y, c, lab) => { g.arrow(160, 80, 160 + x, 80 - y, c, { strokeWidth: 2 }); g.text(160 + x + (x > 0 ? 5 : -5), 80 - y, lab, c, 11.5, x > 0 ? "start" : "end"); };
      g.arrow(160, 80, 160, 20, "red", { strokeWidth: 2 }); g.text(166, 18, "V<tspan font-size='9' dy='3'>p</tspan>", "red", 12, "start");
      pa(50, 0, "blue", "½V<tspan font-size='9' dy='3'>s</tspan>"); pa(-50, 0, "blue", "−½V<tspan font-size='9' dy='3'>s</tspan>"); g.dash(160, 20, 210, 80, "purple"); g.dash(160, 20, 110, 80, "purple");
      g.text(160, 110, "at f<tspan font-size='9' dy='3'>c</tspan>: V<tspan font-size='9' dy='3'>D1</tspan> = V<tspan font-size='9' dy='3'>D2</tspan> → 0", "black", 12);
      g.text(330, 40, "f > f<tspan font-size='9' dy='3'>c</tspan>: V<tspan font-size='9' dy='3'>s</tspan> rotates → V<tspan font-size='9' dy='3'>D1</tspan> > V<tspan font-size='9' dy='3'>D2</tspan>", "green", 11.5); g.text(330, 70, "f < f<tspan font-size='9' dy='3'>c</tspan>: opposite → −out", "orange", 11.5); return g.svg; },
    cspll() { const g = mk(450, 130); g.text(5, 44, "FM in", "blue", 12, "start"); g.arrow(48, 40, 75, 40); box(g, 75, 22, 90, 36, "phase det.", "red", 11.5); g.arrow(165, 40, 195, 40); box(g, 195, 22, 80, 36, "loop filter", "purple", 11); g.arrow(275, 40, 330, 40); g.text(390, 44, "message out", "green", 12, "middle", "700");
      g.line(305, 40, 305, 95); g.arrow(305, 95, 255, 95); box(g, 175, 78, 80, 36, "VCO", "blue", 12); g.line(175, 95, 120, 95); g.arrow(120, 95, 120, 58); g.text(310, 72, "v ∝ Δf", "green", 11, "start"); return g.svg; },
    cspre() { const g = mk(440, 160); const X = f => 40 + log(f / 100) / log(10) * 120, Y = d => 85 - d * 3;
      g.arrow(40, 85, 425, 85).arrow(40, 150, 40, 15); g.text(422, 100, "f (log)", "black", 12, "end"); g.text(35, 22, "dB", "black", 12, "end");
      g.fn(f => 10 * log(1 + Math.pow(f / 2122, 2)) / log(10), 100, 18000, X, Y, "red", 80); g.fn(f => -10 * log(1 + Math.pow(f / 2122, 2)) / log(10), 100, 18000, X, Y, "blue", 80);
      g.dash(X(2122), 30, X(2122), 140, "grey"); g.text(X(2122), 156, "2122 Hz (75 µs)", "grey", 11); g.text(318, 32, "pre-emphasis (Tx)", "red", 12, "start"); g.text(318, 146, "de-emphasis (Rx)", "blue", 12, "start"); g.text(150, 75, "flat overall", "green", 12); return g.svg; },

    // ---------------- Ch7 ----------------
    cssuperhet() { const g = mk(450, 160); const B = [["RF amp", "blue"], ["mixer", "red"], ["IF amp", "purple"], ["detector", "orange"], ["AF amp", "green"]];
      g.line(14, 20, 14, 60, "black", { strokeWidth: 2 }); g.line(4, 20, 14, 35).line(24, 20, 14, 35); g.line(14, 60, 22, 60);
      B.forEach(([s, c], i) => { box(g, 22 + i * 82, 42, 66, 36, s, c, 11.5); if (i < 4) g.arrow(88 + i * 82, 60, 104 + i * 82, 60); });
      g.arrow(432, 60, 446, 60); box(g, 104, 110, 66, 32, "LO", "red", 12); g.arrow(137, 110, 137, 78, "red"); g.dash(55, 78, 55, 126, "grey"); g.dash(55, 126, 104, 126, "grey"); g.text(60, 150, "ganged tuning", "grey", 11, "start");
      g.text(219, 32, "fixed IF", "purple", 11); g.text(301, 100, "AGC", "orange", 11.5, "middle", "700"); g.dash(301, 78, 301, 86, "orange"); g.dash(301, 102, 301, 125, "orange"); g.dash(301, 125, 220, 125, "orange"); g.arrow(220, 125, 220, 80, "orange"); return g.svg; },
    csamtx() { const g = mk(450, 145); const B = [["crystal osc", "red"], ["buffer", "blue"], ["× / driver", "purple"], ["class-C PA", "orange"]];
      B.forEach(([s, c], i) => { box(g, 10 + i * 100, 25, 82, 36, s, c, 11); if (i < 3) g.arrow(92 + i * 100, 43, 110 + i * 100, 43); }); g.arrow(392, 43, 425, 43); g.line(430, 15, 430, 60, "black", { strokeWidth: 2 }); g.line(420, 15, 430, 30).line(440, 15, 430, 30);
      g.text(20, 118, "mic", "green", 12, "start"); g.arrow(48, 114, 70, 114); box(g, 70, 96, 90, 36, "AF amps", "green", 11.5); g.arrow(160, 114, 200, 114); box(g, 200, 96, 120, 36, "modulator (class-B)", "green", 11); g.line(320, 114, 351, 114); g.arrow(351, 114, 351, 61, "green"); g.text(360, 90, "collector supply", "green", 10.5, "start"); return g.svg; },
    csimage() { const g = mk(450, 140); g.arrow(15, 105, 440, 105); const X = f => 40 + f * 0.17;
      spike(g, X(1000), 105, 70, "blue"); g.text(X(1000) - 6, 98, "f<tspan font-size='9' dy='3'>s</tspan>", "blue", 13, "end", "700"); spike(g, X(1455), 105, 85, "red"); g.text(X(1455) + 6, 28, "f<tspan font-size='9' dy='3'>LO</tspan> = f<tspan font-size='9' dy='3'>s</tspan> + IF", "red", 12, "start"); spike(g, X(1910), 105, 55, "purple"); g.text(X(1910) + 6, 52, "image f<tspan font-size='9' dy='3'>si</tspan>", "purple", 12, "start"); g.text(X(1910) + 6, 70, "= f<tspan font-size='9' dy='3'>s</tspan> + 2IF", "purple", 12, "start");
      g.arrow(X(1000), 118, X(1455), 118, "green"); g.text((X(1000) + X(1455)) / 2, 134, "IF", "green", 12); g.arrow(X(1910), 118, X(1455), 118, "green"); g.text((X(1910) + X(1455)) / 2, 134, "IF", "green", 12);
      g.curve([[X(820), 104], [X(1000), 22], [X(1180), 104]], "orange", { strokeWidth: 1.2, strokeLineDash: [5, 4] }); g.text(X(700), 70, "RF tuning", "orange", 11.5); return g.svg; },
    csagc() { const g = mk(440, 160); g.axes(40, 135, 380, 120, "input signal", ""); g.text(46, 20, "output", "black", 13, "start");
      g.path([[40, 135], [400, 30]], "grey"); g.text(355, 28, "no AGC", "grey", 11.5, "end");
      g.fn(x => 1 - exp(-x / 70), 0, 360, x => 40 + x, v => 135 - v * 75, "blue", 60); g.text(330, 85, "simple AGC", "blue", 11.5);
      g.path([[40, 135], [140, 75], [400, 62]], "red"); g.text(165, 122, "delayed AGC (red)", "red", 11.5, "start"); g.dash(140, 75, 140, 135, "red"); g.text(140, 150, "threshold", "red", 11); return g.svg; },

    // ---------------- Ch8 Noise ----------------
    csnoisepsd() { const g = mk(440, 140); g.axes(40, 110, 380, 95, "f", "S(f)");
      g.line(40, 60, 410, 60, "blue", { strokeWidth: 2.2 }); g.text(230, 52, "white noise: N₀/2 everywhere", "blue", 12);
      g.fn(f => .25 + 1 / f, .35, 4.5, f => 40 + f * 80, v => 110 - v * 25, "red", 60); g.text(75, 25, "flicker ∝ 1/f", "red", 12, "start"); g.text(230, 132, "all frequencies equally → noise power = N₀B", "black", 11.5); return g.svg; },
    csnoiseband() { const g = mk(450, 110); g.arrow(20, 70, 440, 70); const seg = (x1, x2, c, l) => { g.rect(x1, 45, x2 - x1, 22, c, { fill: "#fff", fillStyle: "solid", roughness: .5 }); g.text((x1 + x2) / 2, 61, l, c, 11.5, "middle", "700"); };
      seg(25, 120, "red", "flicker 1/f"); seg(120, 340, "blue", "flat: thermal + shot"); seg(340, 430, "purple", "transit-time ↑"); g.text(120, 88, "~1 kHz", "grey", 11); g.text(340, 88, "~ GHz", "grey", 11); g.text(225, 104, "noise vs frequency (log scale)", "black", 11.5); return g.svg; },
    csfriis() { const g = mk(450, 110); [["F₁, G₁", "blue"], ["F₂, G₂", "purple"], ["F₃, G₃", "green"]].forEach(([s, c], i) => { box(g, 50 + i * 120, 30, 80, 38, s, c, 12); g.arrow(130 + i * 120, 49, 170 + i * 120, 49); }); g.arrow(15, 49, 50, 49); g.text(15, 40, "in", "grey", 11, "start");
      g.text(225, 95, "F = F₁ + (F₂ − 1)/G₁ + (F₃ − 1)/G₁G₂", "red", 13, "middle", "700"); g.text(90, 22, "LNA first!", "red", 11); return g.svg; },

    // ---------------- Ch9 Sampling ----------------
    cssample() { const g = mk(450, 160); g.axes(20, 120, 190, 105, "t", ""); const f = t => .55 + .3 * sin(2 * PI * t / 3) + .15 * sin(2 * PI * t / 1.3);
      g.fn(f, 0, 7, t => 20 + t * 25, v => 120 - v * 100, "blue", 80); for (let k = 1; k <= 6; k++) { const x = 20 + k * 25; g.line(x, 120, x, 120 - f(k) * 100, "red", { strokeWidth: 2 }); g.dot(x, 120 - f(k) * 100, "red"); }
      g.text(115, 145, "samples every T<tspan font-size='9' dy='3'>s</tspan>", "red", 11.5);
      g.arrow(235, 120, 440, 120); [-1, 0, 1].forEach(k => { const c = 337 + k * 70; g.poly([[c - 28, 120], [c, 70], [c + 28, 120]], k ? "purple" : "blue", { fill: k ? "#eadcff" : "#cfdcff", fillStyle: "hachure", hachureGap: 5 }); g.text(c, 136, k ? (k > 0 ? "f<tspan font-size='9' dy='3'>s</tspan>" : "−f<tspan font-size='9' dy='3'>s</tspan>") : "0", "black", 11); });
      g.text(337, 40, "copies at nf<tspan font-size='9' dy='3'>s</tspan> (f<tspan font-size='9' dy='3'>s</tspan> ≥ 2W: no overlap)", "black", 11.5); return g.svg; },
    csalias() { const g = mk(450, 135); g.arrow(20, 100, 440, 100); [0, 1, 2].forEach(k => { const c = 80 + k * 130; g.poly([[c - 80, 100], [c, 40], [c + 80, 100]], "blue", { fill: "#cfdcff", fillStyle: "hachure", hachureGap: 6 }); g.text(c, 116, k ? k + "f<tspan font-size='9' dy='3'>s</tspan>" : "0", "black", 11); });
      [145, 275].forEach(x => g.poly([[x - 15, 100], [x, 73], [x + 15, 100]], "red", { fill: "#ff9e95", fillStyle: "solid" })); g.text(225, 30, "f<tspan font-size='9' dy='3'>s</tspan> < 2W → overlap = aliasing (red)", "red", 12.5); return g.svg; },
    cspwm() { const g = mk(450, 170); const X0 = 30, X1 = 430, T = 8; const m = t => .5 + .35 * sin(2 * PI * t / 8);
      g.line(X0, 70, X1, 70, "grey", { strokeWidth: .5 }); for (let k = 0; k < T; k++) { const x = X0 + k * 50; g.path([[x, 70], [x + 50, 20]], "grey", { strokeWidth: 1 }); g.line(x + 50, 20, x + 50, 70, "grey", { strokeWidth: .8 }); }
      g.fn(t => m(t), 0, 8, t => X0 + t * 50, v => 70 - v * 50, "green", 80); g.text(X1, 15, "message vs sawtooth", "green", 11, "end");
      for (let k = 0; k < T; k++) { const x = X0 + k * 50, w = m(k + .5) * 50; g.path([[x, 150], [x, 115], [x + w, 115], [x + w, 150]], "blue"); g.line(x + w, 150, x + 50, 150, "blue"); } g.text(X0, 108, "PWM", "blue", 12, "start", "700"); return g.svg; },

    // ---------------- Ch10 PCM ----------------
    cspcm() { const g = mk(450, 125); const B = [["LPF", "green"], ["sampler", "blue"], ["quantiser", "purple"], ["encoder", "red"]];
      g.text(5, 46, "m(t)", "green", 12, "start"); B.forEach(([s, c], i) => { box(g, 40 + i * 92, 25, 74, 36, s, c, 11.5); g.arrow(114 + i * 92, 43, 132 + i * 92, 43); }); g.text(430, 47, "0110…", "red", 12, "middle", "700");
      g.dash(132, 70, 296, 70, "purple"); g.text(214, 86, "ADC", "purple", 12, "middle", "700"); g.text(225, 115, "sample → round to 2<tspan font-size='9' dy='-5'>n</tspan> levels → n-bit code · R<tspan font-size='9' dy='3'>b</tspan> = nf<tspan font-size='9' dy='3'>s</tspan>", "black", 12); return g.svg; },
    csquant() { const g = mk(450, 160); const st = (x0, mid, lab) => { const cx = x0 + 100, cy = 80, s = 18; g.arrow(x0, cy, x0 + 200, cy, "grey").arrow(cx, 150, cx, 10, "grey");
        const pts = []; for (let x = -4.5; x <= 4.5; x += .02) { const y = mid ? Math.round(x) : Math.floor(x) + .5; pts.push([cx + x * s, cy - Math.max(-3.5, Math.min(3.5, y)) * s]); } g.path(pts, "blue", { roughness: .2 }); g.dash(cx - 80, cy + 80 * .87, cx + 80, cy - 80 * .87, "grey"); g.text(cx, 158, lab, "purple", 12, "middle", "700"); };
      st(10, true, "mid-tread (0 is a level)"); st(240, false, "mid-rise (0 is a riser)"); return g.svg; },
    cscompand() { const g = mk(440, 160); g.axes(40, 140, 260, 125, "|x|", "|y|"); const X = x => 40 + x * 240, Y = y => 140 - y * 120;
      [[255, "red"], [5, "orange"], [0.0001, "blue"]].forEach(([mu, c]) => g.fn(x => log(1 + mu * x) / log(1 + mu), 0, 1, X, Y, c, 80));
      
      g.text(312, 30, "compressor", "black", 13, "start", "700"); g.text(312, 50, "small inputs get", "green", 11.5, "start"); g.text(312, 66, "more levels", "green", 11.5, "start"); g.text(312, 90, "µ = 255 (red)", "red", 11.5, "start"); g.text(312, 106, "µ = 5 (orange)", "orange", 11.5, "start"); g.text(312, 122, "µ = 0 uniform (blue)", "blue", 11.5, "start"); g.text(312, 146, "A = 87.6 (India)", "purple", 11.5, "start"); return g.svg; },
    csdm() { const g = mk(450, 170); const X0 = 30, n = 34, dx = 11.5, D = 9; const m = t => 85 - 55 * sin(2 * PI * t / 34) * (t < 17 ? 1.6 : .15);
      g.fn(m, 0, n, t => X0 + t * dx, v => v, "green", 120); let y = 85; const pts = [[X0, y]], b = [];
      for (let k = 0; k < n; k++) { const up = m(k) < y; y += up ? -D : D; b.push(up ? 1 : 0); pts.push([X0 + k * dx, y], [X0 + (k + 1) * dx, y]); }
      g.path(pts, "blue", { roughness: .2, strokeWidth: 1.6 }); g.text(95, 125, "slope overload", "red", 12); g.text(330, 50, "granular noise", "purple", 12); g.text(225, 165, "staircase ±Δ every T<tspan font-size='9' dy='3'>s</tspan> · 1 bit per step", "black", 12); return g.svg; },

    // ---------------- Ch11 ----------------
    csline() { const g = mk(450, 218); const B = [1, 0, 1, 1, 0, 0, 1, 0], X0 = 95, w = 42, H = 12;
      bits(g, X0, 12, w, B, "black"); for (let i = 0; i <= B.length; i++) g.dash(X0 + i * w, 18, X0 + i * w, 212, "grey");
      const row = (y, lab, c, fn) => { g.text(X0 - 8, y + 4, lab, c, 11.5, "end", "700"); g.line(X0, y, X0 + B.length * w, y, "grey", { strokeWidth: .4 }); const pts = []; let last = 1; B.forEach((b, i) => { const seg = fn(b, i, () => last, v => last = v); seg.forEach(([t, v]) => pts.push([X0 + (i + t) * w, y - v * H])); }); g.path(pts, c, { roughness: .2 }); };
      row(38, "unipolar NRZ", "blue", b => [[0, b], [1, b]]);
      row(78, "polar NRZ", "green", b => [[0, b ? 1 : -1], [1, b ? 1 : -1]]);
      row(118, "unipolar RZ", "orange", b => b ? [[0, 1], [.5, 1], [.5, 0], [1, 0]] : [[0, 0], [1, 0]]);
      row(158, "AMI", "purple", (b, i, get, set) => { if (!b) return [[0, 0], [1, 0]]; const v = -get(); set(v); return [[0, v], [.5, v], [.5, 0], [1, 0]]; });
      row(195, "Manchester", "red", b => b ? [[0, 1], [.5, 1], [.5, -1], [1, -1]] : [[0, -1], [.5, -1], [.5, 1], [1, 1]]); return g.svg; },
    csrc() { const g = mk(450, 150); g.axes(30, 120, 400, 105, "f", "P(f)"); const X = f => 30 + f * 300, Y = v => 120 - v * 90;
      const rc = a => f => { const f1 = .5 * (1 - a), f2 = .5 * (1 + a); return f <= f1 ? 1 : f >= f2 ? 0 : .5 * (1 + cos(PI * (f - f1) / a)); };
      g.path([[X(0), Y(1)], [X(.5), Y(1)], [X(.5), Y(0)]], "blue"); g.fn(rc(.5), 0, 1, X, Y, "green", 80); g.fn(rc(1), 0, 1.05, X, Y, "red", 80);
      g.text(X(.5), 136, "R<tspan font-size='9' dy='3'>b</tspan>/2", "black", 11); g.text(X(1), 136, "R<tspan font-size='9' dy='3'>b</tspan>", "black", 11); g.text(X(.33), Y(1) - 6, "α = 0 (ideal)", "blue", 11.5); g.text(X(.85), Y(.4), "α = 0.5", "green", 11.5, "start"); g.text(X(.98), Y(.25), "α = 1", "red", 11.5, "start"); return g.svg; },
    cseye() { const g = mk(440, 150); const X0 = 40, W = 260;
      for (let k = 0; k < 8; k++) { const a = [1, -1][k % 2], b = [1, -1][(k >> 1) % 2], j = (k % 3 - 1) * .06; g.fn(t => (a + b) / 2 + (b - a) / 2 * sin(PI * (t - .5)) * (1 + j), 0, 1, t => X0 + t * W, v => 75 - v * 45, "blue", 50, { strokeWidth: 1, roughness: .3 }); }
      g.arrow(X0 + W / 2, 75, X0 + W / 2, 35, "red").arrow(X0 + W / 2, 75, X0 + W / 2, 115, "red"); g.text(X0 + W + 12, 70, "eye opening", "red", 12, "start"); g.text(X0 + W + 12, 88, "= noise margin", "red", 12, "start");
      g.text(X0 + W / 2, 145, "best sampling instant", "green", 11.5); g.dash(X0 + W / 2, 120, X0 + W / 2, 132, "green"); return g.svg; },
    csdigmod() { const g = mk(450, 200); const B = [1, 0, 1, 1, 0], X0 = 70, w = 74, X1 = X0 + w * B.length;
      bits(g, X0, 12, w, B, "black"); for (let i = 0; i <= B.length; i++) g.dash(X0 + i * w, 18, X0 + i * w, 195, "grey");
      const b = t => B[Math.min(B.length - 1, Math.floor(t * B.length))];
      const row = (y, lab, c, f) => { g.text(X0 - 8, y + 4, lab, c, 12, "end", "700"); wave(g, f, X0, X1, y, 18, c, 500); };
      row(45, "ASK", "blue", t => b(t) * sin(2 * PI * 12 * t)); row(100, "FSK", "green", t => sin(2 * PI * (b(t) ? 17 : 8) * t)); row(155, "PSK", "red", t => (b(t) ? 1 : -1) * sin(2 * PI * 12 * t)); return g.svg; },
    csconst() { const g = mk(450, 150); const pl = (cx, lab, pts, c) => { g.arrow(cx - 60, 70, cx + 60, 70, "grey").arrow(cx, 130, cx, 10, "grey"); pts.forEach(([x, y]) => g.dot(cx + x, 70 - y, c)); g.text(cx, 147, lab, c, 12, "middle", "700"); };
      pl(70, "BPSK", [[-40, 0], [40, 0]], "blue"); pl(220, "QPSK", [[30, 30], [-30, 30], [-30, -30], [30, -30]], "green");
      const q = []; [-45, -15, 15, 45].forEach(x => [-45, -15, 15, 45].forEach(y => q.push([x, y]))); pl(370, "16-QAM", q, "red"); return g.svg; },
    csber() { const g = mk(440, 160); const X = d => 45 + d * 26, Y = p => 20 + (-Math.log10(p)) * 22;
      g.arrow(45, 20, 425, 20).arrow(45, 20, 45, 155); g.text(420, 14, "E<tspan font-size='9' dy='3'>b</tspan>/N₀ (dB)", "black", 11, "end"); g.text(40, 155, "P<tspan font-size='9' dy='3'>e</tspan>↓", "black", 11, "end");
      const Q = x => .5 * erfc(x / Math.SQRT2); function erfc(x) { const t = 1 / (1 + .3275911 * x); return t * (.254829592 + t * (-.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429)))) * exp(-x * x); }
      const curve = (f, c, lab, dl) => { g.fn(d => Math.max(1e-6, f(Math.pow(10, d / 10))), 0, 14, X, p => Y(p), c, 80); g.text(X(dl[0]), Y(dl[1]), lab, c, 11.5, "start", "700"); };
      const curve2 = (f, c) => g.fn(d => Math.max(1e-6, f(Math.pow(10, d / 10))), 0, 14, X, p => Y(p), c, 80);
      [[e => Q(sqrt(2 * e)), "blue", "BPSK / QPSK (best)"], [e => .5 * exp(-e), "green", "DPSK"], [e => Q(sqrt(e)), "purple", "coherent FSK"], [e => .5 * exp(-e / 2), "red", "non-coherent FSK"]].forEach(([f, c, l], i) => { curve2(f, c); g.text(60, 98 + i * 16, l, c, 11.5, "start", "700"); }); return g.svg; },

    // ---------------- Ch12 ----------------
    csentropy() { const g = mk(440, 150); g.axes(60, 125, 330, 110, "p", "H(p)"); const X = p => 60 + p * 300, Y = h => 125 - h * 95;
      g.fn(p => p <= 0 || p >= 1 ? 0 : -p * Math.log2(p) - (1 - p) * Math.log2(1 - p), 0, 1, X, Y, "blue", 100); g.dash(X(.5), Y(1), X(.5), 125, "red"); g.text(X(.5), 140, "½", "red", 12); g.text(X(.5), Y(1) - 6, "1 bit (max)", "red", 12);
      g.text(X(1), 140, "1", "black", 12); g.text(300, 34, "binary entropy", "blue", 12, "start", "700"); return g.svg; },
    csvenn() { const g = mk(440, 175); g.circle(172, 82, 150, "blue"); g.circle(268, 82, 150, "red");
      g.text(135, 87, "H(X|Y)", "blue", 12.5, "middle", "700"); g.text(305, 87, "H(Y|X)", "red", 12.5, "middle", "700"); g.text(220, 87, "I(X;Y)", "purple", 12, "middle", "700"); g.text(220, 172, "whole area = H(X, Y)", "black", 12); g.text(80, 20, "H(X)", "blue", 13); g.text(360, 20, "H(Y)", "red", 13); return g.svg; },
    csbsc() { const g = mk(450, 140); const bsc = (x0) => { g.dot(x0, 30, "blue").dot(x0, 110, "blue").dot(x0 + 120, 30, "red").dot(x0 + 120, 110, "red"); g.text(x0 - 10, 35, "0", "blue", 13, "end").text(x0 - 10, 115, "1", "blue", 13, "end").text(x0 + 130, 35, "0", "red", 13, "start").text(x0 + 130, 115, "1", "red", 13, "start"); };
      bsc(30); g.arrow(30, 30, 150, 30, "green").arrow(30, 110, 150, 110, "green").arrow(30, 30, 150, 110, "orange").arrow(30, 110, 150, 30, "orange"); g.text(90, 22, "1 − p", "green", 11.5).text(90, 125, "1 − p", "green", 11.5).text(70, 62, "p", "orange", 12); g.text(90, 138, "BSC", "black", 12, "middle", "700");
      g.dot(245, 30, "blue").dot(245, 110, "blue").dot(355, 20, "red").dot(355, 70, "purple").dot(355, 120, "red"); g.text(365, 25, "0", "red", 13, "start").text(365, 75, "e (erased)", "purple", 12, "start").text(365, 125, "1", "red", 13, "start");
      g.arrow(245, 30, 355, 20, "green").arrow(245, 30, 355, 70, "orange").arrow(245, 110, 355, 120, "green").arrow(245, 110, 355, 70, "orange"); g.text(300, 138, "BEC", "black", 12, "middle", "700"); return g.svg; },
    csshannon() { const g = mk(440, 140); g.axes(50, 115, 360, 100, "B", "C"); g.fn(b => b * log(1 + 1 / b) / log(2), .02, 8, b => 50 + b * 42, c => 115 - c * 62, "blue", 100);
      g.dash(50, 115 - 1.443 * 62, 410, 115 - 1.443 * 62, "red"); g.text(60, 115 - 1.443 * 62 - 6, "C<tspan font-size='9' dy='3'>∞</tspan> = 1.44 S/N₀", "red", 12, "start"); g.text(250, 132, "more bandwidth → C saturates", "blue", 12); return g.svg; },
    cshuff() { const g = mk(450, 160); const S = [["A", .4], ["B", .2], ["C", .2], ["D", .1], ["E", .1]];
      S.forEach(([s, p], i) => { g.text(20, 25 + i * 28, s + " " + p, "black", 12, "start", "700"); g.dot(80, 21 + i * 28, "blue"); });
      const node = (x, y, lab, c = "purple") => { g.dot(x, y, c); g.text(x + 6, y - 6, lab, c, 11, "start"); };
      node(140, 119, "0.2"); g.line(80, 105, 140, 119, "grey").line(80, 133, 140, 119, "grey"); node(200, 91, "0.4"); g.line(80, 77, 200, 91, "grey").line(140, 119, 200, 91, "grey");
      node(260, 63, "0.6"); g.line(80, 49, 260, 63, "grey").line(200, 91, 260, 63, "grey"); node(320, 40, "1.0", "red"); g.line(80, 21, 320, 40, "grey").line(260, 63, 320, 40, "grey");
      g.text(390, 40, "A 1 · B 01", "blue", 11.5).text(390, 60, "C 000 · D 0010", "blue", 11.5).text(390, 80, "E 0011", "blue", 11.5); g.text(390, 112, "L̄ = 2.2", "green", 12, "middle", "700").text(390, 132, "H = 2.12 → η 96 %", "green", 12); return g.svg; },

    // ---------------- Ch13 ----------------
    csfdm() { const g = mk(450, 130); g.arrow(15, 100, 440, 100); const c = ["blue", "green", "purple", "orange"];
      c.forEach((col, i) => { const x = 50 + i * 95; tri(g, x, x + 75, 100, 55, col, false); g.text(x + 37, 118, "ch " + (i + 1), col, 11.5); });
      g.text(225, 22, "each channel its own frequency slot, all at the same time", "black", 12); g.text(225, 40, "gaps between slots = guard bands", "grey", 11.5); return g.svg; },
    cstdm() { const g = mk(450, 160); ["m₁", "m₂", "m₃", "m₄"].forEach((m, i) => { g.text(12, 30 + i * 32, m, ["blue", "green", "purple", "orange"][i], 13, "start", "700"); g.line(35, 26 + i * 32, 78, 26 + i * 32, "grey"); g.dot(80, 26 + i * 32, "black"); });
      g.circle(110, 74, 76, "red"); g.arrow(110, 74, 82, 50, "red", { strokeWidth: 2 }); g.text(110, 135, "commutator", "red", 11.5);
      g.line(148, 74, 200, 74, "black", { strokeWidth: 2 }); const cols = ["blue", "green", "purple", "orange"]; for (let k = 0; k < 8; k++) { const x = 205 + k * 28; g.rect(x, 55, 24, 38, cols[k % 4], { fill: "#fff", fillStyle: "solid", roughness: .5 }); g.text(x + 12, 79, String(k % 4 + 1), cols[k % 4], 12, "middle", "700"); }
      g.text(320, 112, "one frame = one sample from each", "black", 11.5); g.text(320, 132, "needs frame sync", "red", 11.5); return g.svg; },

    // ---------------- Ch14 PLCC ----------------
    csplcc() { const g = mk(450, 185);
      g.line(10, 30, 440, 30, "black", { strokeWidth: 2.4 }); g.text(225, 22, "EHV line (carrier 50–500 kHz rides on 50 Hz)", "black", 11.5);
      const end = (x, dir) => { const xt = x + dir * 40; g.circle(x, 30, 26, "red", { fill: "#fff", fillStyle: "solid" }); g.text(x, 34, "LT", "red", 11, "middle", "700"); g.line(x - dir * 13, 30, x - dir * 30, 30, "grey"); g.text(dir > 0 ? 6 : 444, 50, "to bus", "grey", 10.5, dir > 0 ? "start" : "end");
        g.cap(xt, 30, xt, 85, "blue"); g.text(xt + dir * 14, 62, "CC", "blue", 11, dir > 0 ? "start" : "end"); box(g, xt - 25, 85, 50, 28, "LMU", "purple", 11); g.line(xt, 113, xt, 135, "green"); g.text(xt + dir * 6, 128, "coax", "green", 10.5, dir > 0 ? "start" : "end"); box(g, xt - 38, 135, 76, 30, "PLC term.", "orange", 10.5); };
      end(60, 1); end(390, -1); g.text(225, 120, "LT = line (wave) trap: series", "red", 11.5); g.text(225, 138, "CC = coupling capacitor: shunt", "blue", 11.5); g.text(225, 156, "LMU = matching + drain coil", "purple", 11.5); return g.svg; },
    cslinetrap() { const g = mk(450, 150); g.line(10, 40, 110, 40, "black", { strokeWidth: 2 }).line(250, 40, 330, 40, "black", { strokeWidth: 2 });
      g.ind(110, 40, 250, 40, "red"); g.line(130, 40, 130, 80).line(230, 40, 230, 80).cap(130, 80, 230, 80, "blue"); g.text(180, 24, "main coil L", "red", 11.5); g.text(180, 105, "tuning C", "blue", 11.5); g.text(60, 30, "line", "black", 11).text(290, 30, "bus", "black", 11);
      g.axes(345, 130, 95, 100, "f", "|Z|"); g.fn(f => f < .3 ? .05 + f * .3 : Math.min(1, .2 + (f - .3) * 4), 0, 1, f => 345 + f * 90, z => 130 - z * 85, "purple", 50); g.text(395, 18, "blocks carrier", "purple", 10.5); g.text(350, 145, "50 Hz: ~0", "green", 10.5, "start"); return g.svg; },
    cscouple() { const g = mk(450, 130); const lines = x0 => ["R", "Y", "B"].forEach((p, i) => { g.line(x0, 25 + i * 18, x0 + 180, 25 + i * 18, "black", { strokeWidth: 1.6 }); g.text(x0 - 6, 29 + i * 18, p, ["red", "orange", "blue"][i], 11, "end", "700"); });
      lines(25); g.cap(110, 61, 110, 100, "blue"); g.line(110, 25 + 36, 110, 61, "blue"); g.line(98, 112, 122, 112, "green", { strokeWidth: 2 }); g.text(115, 126, "phase-to-earth", "blue", 12, "middle", "700");
      lines(255); g.cap(320, 61, 320, 92, "purple").cap(370, 43, 370, 92, "purple"); box(g, 312, 92, 66, 18, "LMU", "purple", 10); g.text(345, 126, "phase-to-phase", "purple", 12, "middle", "700"); return g.svg; },

    csfs() { const g = mk(440, 110); g.text(220, 40, "AM · FM · PCM · C = B log₂(1 + S/N)", "blue", 17, "middle", "700"); g.text(220, 72, "μ, β, n, H, F — five letters, whole subject", "red", 13); g.text(220, 98, "redraw each spectrum once", "green", 12); return g.svg; }
  });
})();
