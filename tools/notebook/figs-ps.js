// Hand-drawn figures for the Power Systems notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, PI = Math.PI, sqrt = Math.sqrt;

  // ---------------- local helpers ----------------
  function box(g, x, y, w, h, label, c = "blue", size = 12) { g.rect(x, y, w, h, c, { fill: "#fff", fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 4, label, c, size, "middle", "700"); return g; }
  function gen(g, x, y, label = "G", c = "red", d = 30) { g.circle(x, y, d, c, { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, label, c, 13, "middle", "700"); return g; }
  function tr(g, x, y, c = "blue") { g.circle(x - 7, y, 20, c); g.circle(x + 7, y, 20, c); return g; } // transformer symbol (two circles)
  function bus(g, x, y1, y2, c = "black") { g.line(x, y1, x, y2, c, { strokeWidth: 4, roughness: .3 }); return g; }
  function tower(g, x, y, h, c = "grey") { // lattice tower base at (x,y), height h
    const w = h * .28; g.line(x - w, y, x - 6, y - h, c).line(x + w, y, x + 6, y - h, c).line(x - 6, y - h, x + 6, y - h, c);
    for (let i = 1; i < 6; i++) { const t = i / 6, xl = x - w + (w - 6) * t, xr = x + w - (w - 6) * t, yy = y - h * t, t2 = (i - 1) / 6, xl2 = x - w + (w - 6) * t2, xr2 = x + w - (w - 6) * t2, yy2 = y - h * t2; g.line(xl2, yy2, xr, yy, c, { strokeWidth: 1 }).line(xr2, yy2, xl, yy, c, { strokeWidth: 1 }); }
    [.72, .9].forEach(t => g.line(x - h * .32, y - h * t, x + h * .32, y - h * t, c)); return g;
  }
  function ph(g, x0, y0, L, deg, c, lab, dx = 6, dy = -4) { const a = deg * PI / 180, x = x0 + L * cos(a), y = y0 - L * sin(a); g.arrow(x0, y0, x, y, c, { strokeWidth: 2 }); if (lab) g.text(x + dx, y + dy, lab, c, 13, "start", "700"); return [x, y]; }

  NB.add({
    pscover() { const g = mk(440, 190);
      tower(g, 80, 175, 140); tower(g, 360, 175, 140);
      [[35], [55], [70]].forEach(([y], i) => { const xL = [57, 103, 80][i], xR = [337, 383, 360][i]; g.curve([[xL, y], [220, y + 40], [xR, y]], ["red", "orange", "blue"][i], { strokeWidth: 1.8 }); });
      g.dash(220, 75, 220, 112, "green"); g.text(226, 100, "sag", "green", 13, "start", "700");
      g.text(220, 150, "G → T → D", "blue", 17, "middle", "700"); g.text(220, 172, "generate · transmit · protect", "black", 12, "middle"); return g.svg; },

    // ---------------- Ch1 ----------------
    psstruct() { const g = mk(450, 150);
      gen(g, 30, 60, "G"); g.text(30, 98, "11–33 kV", "red", 11);
      tr(g, 80, 60); g.text(80, 98, "step-up", "blue", 11); g.line(45, 60, 66, 60).line(94, 60, 200, 60, "black", { strokeWidth: 2.2 });
      g.text(150, 50, "400 / 220 kV", "purple", 12, "middle", "700"); g.text(150, 80, "primary transmission", "purple", 11);
      tr(g, 214, 60); g.line(228, 60, 290, 60); g.text(260, 50, "132/66 kV", "orange", 11.5, "middle", "700"); g.text(214, 98, "sub-tr.", "orange", 11);
      tr(g, 304, 60); g.line(318, 60, 370, 60); g.text(345, 50, "33/11 kV", "green", 11.5, "middle", "700"); g.text(304, 98, "primary dist.", "green", 11);
      tr(g, 384, 60); g.line(398, 60, 440, 60); g.text(420, 50, "415/230 V", "blue", 11, "middle", "700"); g.text(400, 98, "secondary dist.", "blue", 11);
      g.text(225, 135, "voltage stepped UP to cut I²R loss, stepped DOWN for safe use", "black", 12, "middle"); return g.svg; },
    pssld() { const g = mk(450, 150);
      gen(g, 30, 70, "G₁"); g.line(45, 70, 70, 70); tr(g, 84, 70); g.line(98, 70, 120, 70); bus(g, 120, 40, 100);
      g.line(120, 55, 330, 55).line(120, 85, 330, 85); g.text(225, 48, "line 1", "black", 12).text(225, 103, "line 2", "black", 12);
      bus(g, 330, 40, 100); g.line(330, 70, 352, 70); tr(g, 366, 70); g.line(380, 70, 405, 70); gen(g, 420, 70, "M");
      g.arrow(330, 95, 345, 125, "green"); g.text(350, 138, "load", "green", 12, "start");
      [[130, 55], [320, 55], [130, 85], [320, 85]].forEach(([x, y]) => g.rect(x - 5, y - 5, 10, 10, "red", { fill: "#fff", fillStyle: "solid", roughness: .3 }));
      g.text(225, 138, "□ = circuit breaker", "red", 12); return g.svg; },
    pspu() { const g = mk(440, 120);
      g.ind(30, 40, 150, 40, "blue"); g.text(90, 25, "Z₀₁ (HV side)", "blue", 13);
      g.ind(290, 40, 410, 40, "blue"); g.text(350, 25, "Z₀₂ (LV side)", "blue", 13);
      g.arrow(170, 40, 270, 40, "red"); g.text(220, 32, "÷ k² / × k²", "red", 12);
      g.text(220, 82, "ohms change with side … per-unit does NOT", "black", 13, "middle", "700");
      g.text(220, 104, "Z₀₁(pu) = Z₀₂(pu) → transformer = just a series pu reactance", "green", 12); return g.svg; },

    // ---------------- Ch2 Generation ----------------
    psthermal() { const g = mk(450, 175);
      box(g, 20, 20, 70, 36, "Boiler", "red"); box(g, 120, 20, 82, 36, "Super-heater", "orange", 11); box(g, 230, 20, 70, 36, "Turbine", "blue");
      gen(g, 360, 38, "G"); g.line(300, 38, 345, 38, "black", { strokeWidth: 2.4 });
      g.arrow(90, 38, 120, 38, "red").arrow(202, 38, 230, 38, "red"); box(g, 230, 100, 82, 36, "Condenser", "blue", 11);
      g.arrow(265, 56, 265, 100, "purple"); g.text(272, 82, "exhaust steam", "purple", 10.5, "start");
      box(g, 120, 100, 82, 36, "Feed pump", "green", 11); g.arrow(230, 118, 202, 118, "green"); box(g, 20, 100, 70, 36, "Economiser", "orange", 10);
      g.arrow(120, 118, 90, 118, "green").arrow(55, 100, 55, 56, "green");
      box(g, 340, 100, 90, 36, "Cooling tower", "grey", 10.5); g.line(312, 112, 340, 112, "grey").line(312, 126, 340, 126, "grey");
      g.text(225, 165, "Rankine cycle: water → steam → work → water", "black", 13, "middle", "700"); return g.svg; },
    pshydro() { const g = mk(450, 175);
      g.poly([[20, 40], [100, 40], [100, 160], [20, 160]], "blue", { fill: "#cfe0ff", fillStyle: "hachure", hachureGap: 6 }); g.text(60, 32, "reservoir", "blue", 12);
      g.poly([[100, 30], [118, 30], [130, 160], [100, 160]], "grey", { fill: "#bbb", fillStyle: "solid" }); g.text(115, 22, "dam", "grey", 12);
      g.line(118, 120, 200, 120, "blue", { strokeWidth: 2.4 }); g.line(200, 120, 200, 55, "blue", { strokeWidth: 2.4 }); g.rect(190, 35, 20, 22, "purple"); g.text(225, 40, "surge tank", "purple", 11, "start");
      g.line(200, 120, 330, 160, "blue", { strokeWidth: 3 }); g.text(260, 132, "penstock", "blue", 12, "middle", "700");
      g.circle(345, 160, 26, "red"); g.text(345, 145, "turbine", "red", 11); gen(g, 400, 120, "G"); g.line(345, 147, 345, 120).line(345, 120, 385, 120);
      g.arrow(360, 165, 430, 165, "blue"); g.text(395, 158, "tail race", "blue", 10.5);
      g.dash(60, 40, 440, 40, "grey"); g.dash(420, 40, 420, 160, "green"); g.text(424, 100, "H", "green", 15, "start", "700"); return g.svg; },
    psnuclear() { const g = mk(450, 165);
      g.rect(20, 20, 140, 130, "black"); g.text(90, 14, "reactor (pressure vessel)", "black", 11);
      [45, 75, 105, 135].forEach(x => g.line(x, 45, x, 140, "red", { strokeWidth: 3 })); [60, 90, 120].forEach(x => g.line(x, 22, x, 100, "grey", { strokeWidth: 3 }));
      g.text(45, 158, "fuel rods", "red", 11); g.text(120, 158, "control rods ↕", "grey", 11);
      g.text(90, 125, "moderator", "blue", 11);
      g.arrow(160, 50, 230, 50, "red"); g.text(195, 42, "hot coolant", "red", 10.5); box(g, 230, 30, 80, 40, "Heat exch.", "orange", 11);
      g.arrow(230, 85, 160, 85, "blue"); g.line(310, 85, 230, 85, "blue"); g.text(195, 100, "cold coolant", "blue", 10.5);
      g.arrow(310, 50, 350, 50, "purple"); box(g, 350, 30, 70, 40, "Turbine", "blue", 11); gen(g, 385, 110, "G"); g.line(385, 70, 385, 95);
      return g.svg; },
    pspv() { const g = mk(450, 170); const X = v => 40 + v * 320, Y = i => 135 - i * 100; g.axes(40, 135, 390, 125, "V", "I");
      g.fn(v => 1 - exp((v - 1) * 9) + exp(-9) * 0, 0, 1, X, Y, "blue", 80); g.text(X(0) + 4, Y(1) - 6, "I<tspan font-size='10' dy='3'>sc</tspan>", "blue", 13, "start");
      g.text(X(1) - 4, 150, "V<tspan font-size='10' dy='3'>oc</tspan>", "blue", 13);
      const vm = .78, im = 1 - exp((vm - 1) * 9); g.dot(X(vm), Y(im), "red"); g.dash(X(vm), Y(im), X(vm), 135, "red"); g.dash(40, Y(im), X(vm), Y(im), "red");
      g.text(X(vm) + 8, Y(im) - 6, "MPP (V<tspan font-size='9' dy='3'>m</tspan><tspan dy='-3'>, I</tspan><tspan font-size='9' dy='3'>m</tspan><tspan dy='-3'>)</tspan>", "red", 12, "start");
      g.fn(v => v * (1 - exp((v - 1) * 9)) * 1.25, 0, 1, X, Y, "green", 60); g.text(X(.45), Y(.62), "P = VI", "green", 12, "middle", "700");
      g.text(150, 158, "FF = V<tspan font-size='9' dy='3'>m</tspan><tspan dy='-3'>I</tspan><tspan font-size='9' dy='3'>m</tspan><tspan dy='-3'> / V</tspan><tspan font-size='9' dy='3'>oc</tspan><tspan dy='-3'>I</tspan><tspan font-size='9' dy='3'>sc</tspan>", "purple", 12.5, "start", "700"); return g.svg; },
    pswind() { const g = mk(450, 160); const X = v => 40 + v * 14.5, Y = p => 130 - p * 100; g.axes(40, 130, 400, 120, "v", "P");
      g.path([[X(0), Y(0)], [X(3.5), Y(0)]], "blue"); g.fn(v => Math.min(1, ((v - 3.5) / 8.5) ** 3), 3.5, 12, X, Y, "blue", 40); g.path([[X(12), Y(1)], [X(24), Y(1)]], "blue"); g.path([[X(24), Y(0)], [X(24), Y(0)]], "blue");
      g.dash(X(24), Y(1), X(24), 130, "red"); g.dash(X(12), Y(1), X(12), 130, "grey");
      g.text(X(3.5), 146, "cut-in", "green", 11); g.text(X(12), 146, "rated", "black", 11); g.text(X(24), 146, "cut-out", "red", 11);
      g.text(X(16), Y(1) - 8, "rated power (pitch control)", "blue", 11.5); g.text(X(7.5), Y(.5), "P ∝ v³", "purple", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch3 Load curves ----------------
    psload() { const g = mk(450, 170); const X = t => 40 + t * 15.5, Y = p => 140 - p * 1.1; g.axes(40, 140, 390, 130, "hours", "MW");
      const d = [40, 35, 32, 30, 32, 40, 55, 70, 78, 80, 82, 80, 75, 72, 70, 72, 80, 95, 100, 96, 85, 70, 55, 45, 40]; const pts = [];
      d.forEach((v, i) => { if (i) pts.push([X(i), Y(d[i - 1])]); pts.push([X(i), Y(v)]); }); g.path(pts, "blue");
      g.dash(40, Y(100), X(24), Y(100), "red"); g.text(X(24) + 2, Y(100) + 4, "max demand", "red", 11, "start");
      g.dash(40, Y(65), X(24), Y(65), "green"); g.text(X(24) + 2, Y(65) + 4, "average", "green", 11, "start");
      g.text(X(4), Y(30) + 16, "base load", "purple", 11); g.text(X(18.5), Y(100) - 8, "peak", "orange", 11);
      g.text(225, 162, "area under curve = energy (MWh); LF = avg/max", "black", 12); return g.svg; },

    // ---------------- Ch4 Conductors, sag, corona ----------------
    psacsr() { const g = mk(440, 150); const c0 = [110, 75], r = 11;
      const pos = [[0, 0]]; for (let k = 0; k < 6; k++) pos.push([2 * r * cos(k * PI / 3), 2 * r * sin(k * PI / 3)]); for (let k = 0; k < 12; k++) pos.push([4 * r * cos(k * PI / 6 + PI / 12) * .98, 4 * r * sin(k * PI / 6 + PI / 12) * .98]);
      pos.forEach(([x, y], i) => g.circle(c0[0] + x, c0[1] + y, 2 * r - 1, i < 7 ? "grey" : "blue", { fill: i < 7 ? "#ccc" : "#dbe6ff", fillStyle: "solid" }));
      g.text(110, 145, "ACSR 12/7 (Al/steel)", "black", 13, "middle", "700");
      g.text(250, 40, "steel core → strength", "grey", 13, "start", "700"); g.text(250, 64, "Al strands → current", "blue", 13, "start", "700");
      g.text(250, 92, "N = 3n² − 3n + 1", "red", 14, "start", "700"); g.text(250, 116, "D = (2n − 1) d", "red", 14, "start", "700"); g.text(250, 136, "n = layers (core = 1)", "black", 11, "start"); return g.svg; },
    pssag2() { const g = mk(450, 165); const L = 40, R = 410, top = 30, S = 80; const y = x => top + S * (1 - ((x - 225) / 185) ** 2);
      g.line(L, top - 6, L, 150, "grey", { strokeWidth: 3 }); g.line(R, top - 6, R, 150, "grey", { strokeWidth: 3 });
      g.fn(x => y(x), L, R, x => x, v => v, "blue", 60); g.dash(L, top, R, top, "grey");
      g.arrow(225, top, 225, top + S, "red"); g.text(232, top + S / 2, "sag S", "red", 14, "start", "700");
      g.arrow(225, 150, L, 150, "green").arrow(225, 150, R, 150, "green"); g.text(225, 145, "span l", "green", 13);
      g.arrow(225, top + S + 2, 270, top + S + 2, "purple"); g.text(272, top + S + 6, "T (lowest point)", "purple", 12, "start");
      g.text(225, 18, "S = w l² / 8T", "black", 16, "middle", "700"); return g.svg; },
    pssagu() { const g = mk(450, 165); const Ax = 50, Ay = 40, Bx = 400, By = 80, Ox = 170, Oy = 130;
      g.line(Ax, Ay - 8, Ax, 155, "grey", { strokeWidth: 3 }); g.line(Bx, By - 8, Bx, 155, "grey", { strokeWidth: 3 });
      g.curve([[Ax, Ay], [100, 105], [Ox, Oy], [280, 118], [Bx, By]], "blue"); g.dot(Ox, Oy, "red");
      g.dash(Ax, Ay, Ox + 40, Ay, "grey"); g.dash(Bx, By, Ox - 20, By, "grey");
      g.arrow(Ox, Oy, Ox, Ay, "red"); g.text(Ox - 6, (Ay + Oy) / 2, "S₁", "red", 13, "end", "700"); g.arrow(Ox + 30, Oy, Ox + 30, By, "orange"); g.text(Ox + 36, (By + Oy) / 2 + 4, "S₂", "orange", 13, "start", "700");
      g.arrow(Ox, 150, Ax, 150, "green"); g.text((Ax + Ox) / 2, 146, "x₁", "green", 13); g.arrow(Ox, 150, Bx, 150, "green"); g.text((Bx + Ox) / 2, 146, "x₂", "green", 13);
      g.text(300, 30, "x₁ = l/2 − Th/(wl)", "black", 13, "start", "700"); g.text(300, 50, "x₂ = l/2 + Th/(wl)", "black", 13, "start", "700"); g.text(Bx + 4, (By + 155) / 2, "h", "purple", 13, "start"); return g.svg; },
    pswindice() { const g = mk(440, 150);
      g.circle(90, 70, 70, "blue", { fill: "#e8f0ff", fillStyle: "hachure", hachureGap: 5 }); g.circle(90, 70, 26, "black", { fill: "#888", fillStyle: "solid" }); g.text(90, 125, "ice of thickness t", "blue", 12);
      g.arrow(30, 30, 75, 45, "green"); g.text(26, 24, "wind w<tspan font-size='9' dy='3'>w</tspan>", "green", 12, "start");
      g.arrow(260, 30, 260, 120, "blue"); g.text(254, 80, "w + w<tspan font-size='9' dy='3'>i</tspan>", "blue", 13, "end", "700");
      g.arrow(260, 120, 360, 120, "green"); g.text(310, 138, "w<tspan font-size='9' dy='3'>w</tspan>", "green", 13, "middle", "700");
      g.arrow(260, 30, 360, 120, "red"); g.text(318, 62, "w<tspan font-size='9' dy='3'>t</tspan>", "red", 14, "start", "700");
      g.text(270, 48, "θ", "purple", 14, "start"); g.text(380, 30, "sag S along w<tspan font-size='8' dy='3'>t</tspan>", "red", 11, "end"); return g.svg; },

    // ---------------- Ch5 Line parameters ----------------
    psgmd() { const g = mk(450, 150);
      const tri = [[80, 30], [30, 115], [130, 115]]; g.poly(tri, "grey"); tri.forEach(([x, y], i) => { g.circle(x, y, 16, ["red", "orange", "blue"][i], { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, "abc"[i], ["red", "orange", "blue"][i], 12, "middle", "700"); });
      g.text(42, 70, "D", "black", 13).text(118, 70, "D", "black", 13).text(80, 130, "D", "black", 13); g.text(80, 147, "equilateral: GMD = D", "green", 12);
      [[230, "a"], [310, "b"], [390, "c"]].forEach(([x, l], i) => { g.circle(x, 70, 16, ["red", "orange", "blue"][i], { fill: "#fff", fillStyle: "solid" }); g.text(x, 75, l, ["red", "orange", "blue"][i], 12, "middle", "700"); });
      g.arrow(240, 95, 300, 95, "black").arrow(320, 95, 380, 95, "black"); g.text(270, 112, "D", "black", 13); g.text(350, 112, "D", "black", 13);
      g.text(310, 135, "flat: GMD = ∛(D·D·2D) = 1.26 D", "green", 12); return g.svg; },
    pstranspose() { const g = mk(450, 130); const y = [30, 65, 100], c = ["red", "orange", "blue"];
      const seq = [[0, 1, 2], [2, 0, 1], [1, 2, 0]];
      for (let s = 0; s < 3; s++) { const x1 = 30 + s * 135, x2 = x1 + 110; seq[s].forEach((p, row) => { g.line(x1, y[row], x2, y[row], c[p], { strokeWidth: 2.2 }); g.text(x1 + 55, y[row] - 6, "abc"[p], c[p], 12, "middle", "700"); });
        if (s < 2) for (let row = 0; row < 3; row++) { const p = seq[s][row], nr = seq[s + 1].indexOf(p); g.line(x2, y[row], x2 + 25, y[nr], c[p], { strokeWidth: 2.2 }); } }
      g.text(225, 125, "each conductor occupies every position for 1/3 of the length", "black", 12); return g.svg; },
    psbundle() { const g = mk(440, 120);
      const sets = [[60, [[0, 0]], "1"], [160, [[-15, 0], [15, 0]], "2"], [270, [[-16, 10], [16, 10], [0, -16]], "3"], [380, [[-15, -15], [15, -15], [-15, 15], [15, 15]], "4"]];
      sets.forEach(([x, pts, n]) => { pts.forEach(([a, b]) => g.circle(x + a, 55 + b, 14, "blue", { fill: "#dbe6ff", fillStyle: "solid" })); g.text(x, 105, n + " per phase", "black", 12); });
      g.text(220, 15, "bundling ↑ GMR → L ↓, C ↑, corona ↓, SIL ↑", "red", 12.5, "middle", "700"); return g.svg; },
    psflux() { const g = mk(440, 130);
      g.circle(110, 65, 50, "blue", { fill: "#dbe6ff", fillStyle: "solid" }); [70, 100, 130].forEach(d => g.circle(110, 65, d, "grey"));
      g.text(110, 70, "r", "blue", 13); g.text(110, 125, "internal + external flux", "black", 12);
      g.text(240, 40, "L<tspan font-size='9' dy='3'>int</tspan><tspan dy='-3'> = µ/8π = 0.05 mH/km</tspan>", "red", 13, "start", "700");
      g.text(240, 68, "L = 2×10⁻⁷ ln(D/r′) H/m", "blue", 13, "start", "700"); g.text(240, 96, "r′ = 0.7788 r = r e<tspan font-size='9' dy='-5'>−1/4</tspan>", "green", 13, "start", "700"); return g.svg; },

    // ---------------- Ch6 Performance ----------------
    psshort() { const g = mk(450, 130);
      g.vsrc(40, 30, 110, "V<tspan font-size='9' dy='3'>S</tspan>"); g.line(40, 30, 80, 30).res(80, 30, 170, 30).ind(170, 30, 280, 30).line(280, 30, 330, 30).line(40, 110, 330, 110);
      g.text(125, 20, "R", "black", 13).text(225, 18, "X", "black", 13); g.rect(330, 25, 50, 90, "green", { roughness: .5 }); g.text(355, 74, "load", "green", 12);
      g.text(300, 70, "V<tspan font-size='9' dy='3'>R</tspan>", "blue", 14); g.arrow(60, 22, 75, 22, "red"); g.text(68, 14, "I", "red", 12); return g.svg; },
    psphasor() { const g = mk(450, 170); const O = [40, 140];
      const VR = ph(g, O[0], O[1], 240, 0, "blue", "V<tspan font-size='9' dy='3'>R</tspan>", -10, 18);
      ph(g, O[0], O[1], 150, -32, "red", "I", 4, 12);
      const a = -32 * PI / 180, IRx = 40 * cos(a), IRy = -40 * sin(a); g.arrow(VR[0], VR[1], VR[0] + IRx, VR[1] - IRy, "green"); const p2 = [VR[0] + IRx, VR[1] - IRy];
      const XL = 80, b = a + PI / 2; g.arrow(p2[0], p2[1], p2[0] + XL * cos(b), p2[1] - XL * sin(b), "purple"); const p3 = [p2[0] + XL * cos(b), p2[1] - XL * sin(b)];
      g.arrow(O[0], O[1], p3[0], p3[1], "orange", { strokeWidth: 2 }); g.text(p3[0] - 60, p3[1] - 4, "V<tspan font-size='9' dy='3'>S</tspan>", "orange", 14, "end", "700");
      g.text(VR[0] + 26, VR[1] + 8, "IR", "green", 12, "start"); g.text(p3[0] + 6, (p2[1] + p3[1]) / 2, "IX", "purple", 12, "start");
      g.text(70, 132, "φ<tspan font-size='9' dy='3'>R</tspan>", "red", 12, "start"); g.text(330, 30, "lagging pf", "black", 12, "middle", "700"); return g.svg; },
    pspi() { const g = mk(450, 140);
      g.line(30, 30, 110, 30).ind(110, 30, 230, 30).res(230, 30, 340, 30).line(340, 30, 420, 30).line(30, 115, 420, 115);
      g.cap(90, 30, 90, 115, "blue"); g.cap(360, 30, 360, 115, "blue"); g.text(100, 78, "Y/2", "blue", 13, "start"); g.text(370, 78, "Y/2", "blue", 13, "start");
      g.text(225, 18, "Z = R + jX", "black", 13); g.dot(30, 30).dot(420, 30).dot(30, 115).dot(420, 115);
      g.text(18, 78, "V<tspan font-size='9' dy='3'>S</tspan>", "red", 13, "end"); g.text(438, 78, "V<tspan font-size='9' dy='3'>R</tspan>", "red", 13);
      g.text(225, 136, "nominal π: A = D = 1 + YZ/2,  B = Z,  C = Y(1 + YZ/4)", "green", 12); return g.svg; },
    psT() { const g = mk(450, 140);
      g.line(30, 30, 50, 30).res(50, 30, 120, 30).ind(120, 30, 210, 30).line(210, 30, 240, 30).res(240, 30, 310, 30).ind(310, 30, 400, 30).line(400, 30, 420, 30).line(30, 115, 420, 115);
      g.cap(225, 30, 225, 115, "blue"); g.text(237, 78, "Y", "blue", 13, "start"); g.text(130, 18, "Z/2", "black", 13); g.text(320, 18, "Z/2", "black", 13);
      g.text(225, 136, "nominal T: A = D = 1 + YZ/2,  B = Z(1 + YZ/4),  C = Y", "green", 12); return g.svg; },
    psferranti() { const g = mk(450, 130); const O = [40, 90];
      g.arrow(O[0], O[1], 330, 90, "blue", { strokeWidth: 2 }); g.text(334, 94, "V<tspan font-size='9' dy='3'>R</tspan> (no load)", "blue", 13, "start", "700");
      g.arrow(O[0], O[1], O[0], 30, "red"); g.text(O[0] + 6, 36, "I<tspan font-size='9' dy='3'>C</tspan> (leads 90°)", "red", 12, "start");
      g.arrow(330, 90, 280, 90, "purple"); g.text(290, 80, "I<tspan font-size='9' dy='3'>C</tspan>X", "purple", 12);
      g.arrow(O[0], O[1], 280, 95, "orange"); g.text(170, 112, "V<tspan font-size='9' dy='3'>S</tspan> < V<tspan font-size='9' dy='3'>R</tspan>", "orange", 14, "middle", "700"); return g.svg; },
    pssil() { const g = mk(450, 165); const X = x => 40 + x * 360, Y = v => 140 - (v - .7) * 200; g.axes(40, 140, 400, 130, "distance from sending end", "|V|");
      g.dash(40, Y(1), X(1), Y(1), "grey"); g.text(36, Y(1) + 4, "1.0", "black", 11, "end");
      g.fn(x => 1, 0, 1, X, Y, "green"); g.text(X(1) + 2, Y(1) - 4, "= SIL (flat)", "green", 11, "end");
      g.fn(x => 1 + .18 * sin(PI * x / 2) ** 2 + .05 * x, 0, 1, X, Y, "red"); g.text(X(.98), Y(1.23) - 4, "no / light load (Ferranti)", "red", 11, "end");
      g.fn(x => 1 - .18 * x - .05 * x * x, 0, 1, X, Y, "blue"); g.text(X(.98), Y(.77) + 14, "load > SIL (heavy)", "blue", 11, "end"); return g.svg; },
    pspangle() { const g = mk(450, 160); const X = d => 40 + d * 2, Y = p => 135 - p * 105; g.axes(40, 135, 395, 125, "δ", "P");
      g.fn(d => sin(d * PI / 180), 0, 180, X, Y, "blue", 60); g.dash(X(90), 135, X(90), Y(1), "red"); g.text(X(90), 150, "90°", "red", 12); g.text(X(180), 150, "180°", "black", 12);
      g.text(X(90), Y(1) - 6, "P<tspan font-size='9' dy='3'>max</tspan><tspan dy='-3'> = V</tspan><tspan font-size='9' dy='3'>S</tspan><tspan dy='-3'>V</tspan><tspan font-size='9' dy='3'>R</tspan><tspan dy='-3'>/X</tspan>", "red", 13);
      g.text(X(40), Y(.4), "stable", "green", 12, "middle", "700"); g.text(X(140), Y(.4), "unstable", "red", 12, "middle", "700"); g.text(X(45), Y(.85), "dP/dδ > 0", "green", 11); g.text(X(140), Y(.85), "dP/dδ < 0", "red", 11); return g.svg; },
    pslong() { const g = mk(450, 120);
      g.line(30, 40, 420, 40).line(30, 100, 420, 100); for (let i = 0; i < 5; i++) { const x = 60 + i * 75; g.ind(x, 40, x + 45, 40, "blue"); g.cap(x + 55, 40, x + 55, 100, "green"); }
      g.text(225, 22, "z = r + jωL per km (series) · y = g + jωC per km (shunt)", "black", 12);
      g.text(225, 118, "distributed: γ = √(zy) = α + jβ,  Z<tspan font-size='9' dy='3'>C</tspan><tspan dy='-3'> = √(z/y)</tspan>", "red", 12.5, "middle", "700"); return g.svg; },

    // ---------------- Ch7 travelling waves ----------------
    pswave() { const g = mk(450, 165);
      g.line(30, 40, 230, 40, "black", { strokeWidth: 2.4 }); g.line(230, 40, 420, 40, "blue", { strokeWidth: 4 }); g.text(130, 30, "Z₁ (line)", "black", 12); g.text(325, 30, "Z₂", "blue", 12); g.dot(230, 40, "red"); g.text(230, 60, "junction", "red", 11);
      g.path([[50, 100], [60, 80], [140, 80]], "blue"); g.arrow(150, 90, 200, 90, "blue"); g.text(100, 72, "V<tspan font-size='9' dy='3'>i</tspan> →", "blue", 12);
      g.path([[260, 100], [270, 70], [360, 70]], "green"); g.arrow(370, 85, 410, 85, "green"); g.text(310, 62, "V<tspan font-size='9' dy='3'>t</tspan> = τV<tspan font-size='9' dy='3'>i</tspan>", "green", 12);
      g.path([[60, 145], [70, 125], [140, 125]], "purple"); g.arrow(200, 135, 150, 135, "purple"); g.text(100, 118, "← V<tspan font-size='9' dy='3'>r</tspan> = ρV<tspan font-size='9' dy='3'>i</tspan>", "purple", 12);
      g.text(320, 125, "ρ = (Z₂ − Z₁)/(Z₂ + Z₁)", "red", 12.5, "middle", "700"); g.text(320, 148, "τ = 1 + ρ = 2Z₂/(Z₂ + Z₁)", "red", 12.5, "middle", "700"); return g.svg; },

    // ---------------- Ch8 Voltage & pf control ----------------
    pspf() { const g = mk(450, 160); const O = [50, 30];
      g.arrow(O[0], O[1], 350, O[1], "blue", { strokeWidth: 2 }); g.text(354, O[1] + 4, "P (kW)", "blue", 13, "start", "700");
      g.line(350, O[1], 350, 140, "red", { strokeWidth: 2 }); g.text(356, 135, "Q₁", "red", 13, "start", "700"); g.line(O[0], O[1], 350, 140, "red"); g.text(180, 105, "S₁", "red", 13);
      g.line(350, 75, O[0], O[1], "green", { strokeWidth: 2 }); g.text(200, 45, "S₂", "green", 13); g.text(356, 70, "Q₂", "green", 13, "start", "700");
      g.arrow(380, 140, 380, 75, "purple"); g.text(386, 110, "Q<tspan font-size='9' dy='3'>C</tspan>", "purple", 14, "start", "700");
      g.text(90, 42, "φ₂", "green", 12, "start"); g.text(85, 62, "φ₁", "red", 12, "start");
      g.text(200, 155, "Q<tspan font-size='9' dy='3'>C</tspan><tspan dy='-3'> = P (tan φ₁ − tan φ₂)</tspan>", "black", 14, "middle", "700"); return g.svg; },
    psvcurve() { const g = mk(450, 150); const X = q => 225 + q * 150, Y = v => 125 - (v - .9) * 450; g.axes(40, 125, 395, 115, "reactive power", "V");
      g.dash(225, 125, 225, 20); g.text(225, 140, "Q = 0", "black", 12);
      g.arrow(225, Y(1), X(.8), Y(1.1), "blue"); g.text(X(.8), 24, "inject Q → V rises (capacitor)", "blue", 11.5, "end");
      g.arrow(225, Y(1), X(-.8), Y(.94), "red"); g.text(X(-.8), Y(.94) + 16, "absorb Q → V falls (reactor)", "red", 11.5, "start");
      g.text(60, 30, "ΔV ≈ XΔQ / V", "purple", 13, "start", "700"); return g.svg; },
    psseries() { const g = mk(450, 120);
      g.vsrc(40, 30, 100, "V<tspan font-size='9' dy='3'>S</tspan>"); g.line(40, 30, 70, 30).ind(70, 30, 200, 30).cap(200, 30, 260, 30).line(260, 30, 330, 30).line(40, 100, 330, 100).rect(330, 25, 50, 80, "green");
      g.text(135, 18, "X<tspan font-size='9' dy='3'>L</tspan>", "black", 13); g.text(230, 16, "X<tspan font-size='9' dy='3'>C</tspan>", "blue", 13);
      g.text(220, 72, "P<tspan font-size='9' dy='3'>max</tspan><tspan dy='-3'> = V</tspan><tspan font-size='9' dy='3'>S</tspan><tspan dy='-3'>V</tspan><tspan font-size='9' dy='3'>R</tspan><tspan dy='-3'>/(X</tspan><tspan font-size='9' dy='3'>L</tspan><tspan dy='-3'> − X</tspan><tspan font-size='9' dy='3'>C</tspan><tspan dy='-3'>)</tspan>", "red", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch9 Insulators & cables ----------------
    psstring() { const g = mk(450, 200);
      g.line(40, 20, 120, 20, "grey", { strokeWidth: 4 }); g.text(80, 12, "cross arm", "grey", 11);
      const ys = [40, 80, 120, 160]; for (let i = 0; i < 3; i++) { g.cap(80, ys[i], 80, ys[i + 1], "blue"); g.text(70, (ys[i] + ys[i + 1]) / 2 + 4, "C", "blue", 12, "end"); g.line(80, ys[i + 1], 140, ys[i + 1], "black"); g.cap(140, ys[i + 1], 140, 195, "red"); }
      g.line(80, 20, 80, 40); g.line(140, 80, 140, 160); g.text(150, 185, "mC… shunt to tower", "red", 11, "start"); g.dot(80, 160, "red"); g.text(80, 178, "line conductor", "black", 11);
      g.text(70, 60, "V₁", "purple", 12, "end"); g.text(68, 140, "V₃ (max)", "purple", 12, "end");
      g.text(310, 60, "here: C = disc (self) capacitance", "black", 11.5, "middle"); g.text(310, 80, "C₁ = shunt (pin–tower) = kC", "black", 11.5, "middle");
      g.text(310, 110, "V₂ = V₁(1 + k)", "blue", 13, "middle", "700"); g.text(310, 132, "V₃ = V₁(1 + 3k + k²)", "blue", 13, "middle", "700");
      g.text(310, 158, "η = V / (n × V<tspan font-size='9' dy='3'>bottom</tspan><tspan dy='-3'>)</tspan>", "red", 13, "middle", "700"); return g.svg; },
    psguard() { const g = mk(440, 140);
      g.line(30, 20, 120, 20, "grey", { strokeWidth: 4 }); [40, 65, 90, 115].forEach(y => { g.svg.appendChild(g.rc.ellipse(75, y, 70, 16, { stroke: INK.blue, strokeWidth: 1.6, roughness: .6 })); });
      g.line(75, 20, 75, 125); g.dot(75, 125, "red"); g.svg.appendChild(g.rc.ellipse(75, 118, 120, 30, { stroke: INK.red, strokeWidth: 2.2, roughness: .5 }));
      g.text(150, 128, "guard (grading) ring", "red", 12, "start", "700");
      g.text(300, 40, "ring at line potential", "black", 12, "middle"); g.text(300, 60, "→ line-to-pin capacitance", "black", 12, "middle"); g.text(300, 80, "cancels pin-to-tower charging", "black", 12, "middle"); g.text(300, 104, "→ more uniform voltage", "green", 12.5, "middle", "700"); return g.svg; },
    pscable() { const g = mk(450, 165); const c = [100, 85];
      [[140, "grey", "serving"], [124, "black", "armour"], [110, "orange", "bedding"], [96, "purple", "lead sheath"], [84, "blue", "insulation"]].forEach(([d, col]) => g.circle(c[0], c[1], d, col));
      g.circle(c[0], c[1], 36, "red", { fill: "#e9b9b0", fillStyle: "solid" }); g.text(c[0], c[1] + 4, "core", "red", 11);
      const labs = [["conductor (Cu/Al, stranded)", "red", 30], ["insulation (paper / PVC / XLPE)", "blue", 52], ["metallic sheath (lead / Al)", "purple", 74], ["bedding (jute / paper)", "orange", 96], ["armouring (steel wires)", "black", 118], ["serving (jute)", "grey", 140]];
      labs.forEach(([t, col, y]) => g.text(200, y, t, col, 12, "start", "700")); g.text(200, 160, "inside → outside", "black", 11, "start"); return g.svg; },
    psstress() { const g = mk(450, 160); const X = x => 40 + x * 330, Y = v => 135 - v * 105; g.axes(40, 135, 400, 125, "radius x", "g");
      g.dash(X(.2), 135, X(.2), 20); g.dash(X(1), 135, X(1), 20); g.text(X(.2), 150, "r (core)", "black", 12); g.text(X(1), 150, "R (sheath)", "black", 12);
      g.fn(x => .2 / x, .2, 1, X, Y, "blue"); g.text(X(.2) + 6, Y(1) + 4, "g<tspan font-size='9' dy='3'>max</tspan>", "red", 13, "start", "700"); g.text(X(1) - 6, Y(.2) - 8, "g<tspan font-size='9' dy='3'>min</tspan>", "green", 13, "end", "700");
      g.text(300, 50, "g = V / [x ln(R/r)]", "purple", 13.5, "middle", "700"); g.text(300, 72, "g ∝ 1/x", "purple", 12, "middle"); return g.svg; },
    psgrading() { const g = mk(450, 160); const X = x => 40 + x * 330, Y = v => 135 - v * 105; g.axes(40, 135, 400, 125, "x", "g");
      const segs = [[.2, .4], [.4, .65], [.65, 1]]; segs.forEach(([a, b], i) => { g.fn(x => a / x * .95, a, b, X, Y, ["red", "orange", "blue"][i]); g.dash(X(b), 135, X(b), Y(a / b * .95), "grey"); g.text((X(a) + X(b)) / 2, 150, ["ε₁", "ε₂", "ε₃"][i], ["red", "orange", "blue"][i], 13); });
      g.dash(40, Y(.95), X(1), Y(.95), "red"); g.text(X(1), Y(.95) - 6, "same g<tspan font-size='9' dy='3'>max</tspan><tspan dy='-3'> in each layer</tspan>", "red", 11.5, "end");
      g.text(300, 90, "ε₁ > ε₂ > ε₃ (highest ε near core)", "purple", 12, "middle", "700"); return g.svg; },
    ps3core() { const g = mk(450, 160); const c = [100, 85];
      g.circle(c[0], c[1], 150, "grey"); const P = [[100, 45], [65, 105], [135, 105]]; P.forEach(([x, y], i) => { g.circle(x, y, 34, ["red", "orange", "blue"][i], { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, "RYB"[i], ["red", "orange", "blue"][i], 12, "middle", "700"); });
      g.dash(100, 45, 65, 105, "purple"); g.dash(65, 105, 135, 105, "purple"); g.dash(135, 105, 100, 45, "purple");
      g.text(320, 150, "C<tspan font-size='9' dy='3'>c</tspan><tspan dy='-3'> core–core · C</tspan><tspan font-size='9' dy='3'>e</tspan><tspan dy='-3'> core–sheath</tspan>", "black", 11.5, "middle");
      g.text(320, 40, "C<tspan font-size='9' dy='3'>N</tspan><tspan dy='-3'> = C</tspan><tspan font-size='9' dy='3'>e</tspan><tspan dy='-3'> + 3C</tspan><tspan font-size='9' dy='3'>c</tspan>", "red", 15, "middle", "700");
      g.text(320, 70, "3 cores bunched to sheath: C₁ = 3C<tspan font-size='9' dy='3'>e</tspan>", "black", 11.5, "middle");
      g.text(320, 92, "2 cores + sheath vs 3rd: C₂ = 2C<tspan font-size='9' dy='3'>c</tspan><tspan dy='-3'> + C</tspan><tspan font-size='9' dy='3'>e</tspan>", "black", 11.5, "middle");
      g.text(320, 120, "I<tspan font-size='9' dy='3'>C</tspan><tspan dy='-3'> = V</tspan><tspan font-size='9' dy='3'>ph</tspan><tspan dy='-3'>ωC</tspan><tspan font-size='9' dy='3'>N</tspan>", "blue", 14, "middle", "700"); return g.svg; },

    // ---------------- Ch10 HVDC & FACTS ----------------
    pshvdc() { const g = mk(450, 165);
      const row = (y, lab, poles) => { g.text(18, y + 4, lab, "black", 12, "start", "700"); box(g, 95, y - 14, 46, 28, "R", "red"); box(g, 355, y - 14, 46, 28, "I", "blue");
        poles.forEach(([dy, c, s]) => { g.line(141, y + dy, 355, y + dy, c, { strokeWidth: 2.2 }); g.text(248, y + dy - 4, s, c, 11); }); };
      row(30, "mono", [[-6, "black", "1 conductor (−ve)"]]); g.dash(141, 40, 355, 40, "green"); g.text(248, 52, "earth / sea return", "green", 10.5);
      row(90, "bipolar", [[-8, "red", "+ pole"], [8, "blue", "− pole"]]); g.text(248, 116, "mid-points earthed; I<tspan font-size='8' dy='3'>earth</tspan><tspan dy='-3'> ≈ 0 normally</tspan>", "green", 10.5);
      row(145, "homopolar", [[-8, "blue", "−"], [8, "blue", "−"]]); g.text(420, 150, "earth return", "green", 10.5, "end"); return g.svg; },
    psbreak() { const g = mk(450, 160); const X = d => 40 + d * .4, Y = c => 140 - c * 1.1; g.axes(40, 140, 400, 130, "distance (km)", "cost");
      g.path([[X(0), Y(40)], [X(900), Y(100)]], "blue"); g.text(X(900), Y(100) - 6, "DC", "blue", 13, "end", "700");
      g.path([[X(0), Y(15)], [X(900), Y(118)]], "red"); g.text(X(900), Y(118) - 6, "AC", "red", 13, "end", "700");
      const xb = 25 / (103 / 900 - 60 / 900); g.dash(X(xb), 140, X(xb), Y(40 + 60 * xb / 900), "green"); g.text(X(xb), 155, "break-even ≈ 500–800 km (OH)", "green", 11.5);
      g.text(X(80), Y(32) + 20, "terminal cost", "black", 11, "start"); return g.svg; },

    // ---------------- Ch11 Distribution ----------------
    psradial() { const g = mk(450, 150);
      g.text(110, 18, "radial", "red", 13, "middle", "700"); box(g, 20, 60, 40, 30, "SS", "red"); g.line(60, 75, 200, 75, "black", { strokeWidth: 2.2 }); [90, 130, 170].forEach(x => { g.line(x, 75, x, 110).arrow(x, 110, x, 128, "green"); });
      g.text(110, 145, "one feed — fault ⇒ all beyond lose supply", "black", 10.5);
      g.text(340, 18, "ring main", "blue", 13, "middle", "700"); g.rect(270, 40, 140, 80, "black", { roughness: .7 }); box(g, 250, 65, 40, 30, "SS", "blue");
      [[320, 40], [380, 40], [410, 80], [340, 120]].forEach(([x, y]) => g.dot(x, y, "green")); g.text(340, 145, "two paths — more reliable", "black", 10.5); return g.svg; },
    psdist2() { const g = mk(450, 130);
      g.line(40, 50, 410, 50, "black", { strokeWidth: 2.4 }); g.text(40, 35, "V<tspan font-size='9' dy='3'>A</tspan>", "red", 14).text(410, 35, "V<tspan font-size='9' dy='3'>B</tspan>", "red", 14);
      [[120, "I₁"], [220, "I₂"], [320, "I₃"]].forEach(([x, l]) => { g.arrow(x, 50, x, 85, "green"); g.text(x, 100, l, "green", 13); });
      g.arrow(60, 62, 100, 62, "blue"); g.text(80, 76, "I<tspan font-size='9' dy='3'>A</tspan>", "blue", 12); g.arrow(390, 62, 350, 62, "blue"); g.text(370, 76, "I<tspan font-size='9' dy='3'>B</tspan>", "blue", 12);
      g.text(225, 122, "minimum voltage at the load fed from BOTH sides", "red", 12.5, "middle", "700"); return g.svg; },
    psuniform() { const g = mk(450, 170); const X = x => 40 + x * 360, Y = v => 40 + v * 90;
      g.line(40, 40, 400, 40, "black", { strokeWidth: 2.4 }); for (let i = 1; i < 12; i++) g.arrow(40 + i * 30, 40, 40 + i * 30, 52, "green");
      g.text(220, 28, "i A/m uniformly", "green", 12);
      g.fn(x => x * (2 - x) / 2 * .9, 0, 1, X, v => Y(v) + 20, "red"); g.text(X(1), Y(.45) + 34, "fed at A only: drop = IR/2", "red", 11.5, "end");
      g.fn(x => x * (1 - x) * 1.8 * .5, 0, 1, X, v => Y(v) + 20, "blue"); g.text(X(.3), Y(.45) + 48, "fed both ends: max drop = IR/8 (middle)", "blue", 11.5); return g.svg; },

    // ---------------- Ch12 Load flow ----------------
    psbus() { const g = mk(450, 140);
      const bx = [[70, "1 · slack"], [225, "2 · PV"], [380, "3 · PQ"]]; bx.forEach(([x, l]) => { bus(g, x, 40, 90); g.text(x, 110, l, "black", 12.5, "middle", "700"); });
      g.line(70, 55, 225, 55).line(225, 75, 380, 75).line(70, 85, 380, 85, "grey"); gen(g, 30, 65, "G"); g.line(45, 65, 70, 65); gen(g, 190, 25, "G"); g.line(205, 25, 225, 45);
      g.arrow(380, 60, 420, 60, "green"); g.text(424, 64, "load", "green", 11, "start");
      g.text(70, 130, "V, δ known", "red", 11); g.text(225, 130, "P, |V| known", "red", 11); g.text(380, 130, "P, Q known", "red", 11); return g.svg; },

    // ---------------- Ch13 Faults ----------------
    psseq() { const g = mk(450, 140);
      const sets = [[75, [90, -30, 210], "positive (abc)"], [225, [90, 210, -30], "negative (acb)"], [375, [90, 90, 90], "zero (in phase)"]];
      sets.forEach(([x, angs, lab]) => { angs.forEach((a, i) => { const off = lab.startsWith("zero") ? (i - 1) * 8 : 0; ph(g, x + off, 75, 45, a, ["red", "orange", "blue"][i], lab.startsWith("zero") ? "" : "abc"[i], 3, 4); }); g.text(x, 128, lab, "black", 12, "middle", "700"); });
      g.text(375, 22, "a b c", "black", 11); return g.svg; },
    psLG() { const g = mk(450, 175);
      const nets = [["+", 30, "Z₁", true], ["−", 70, "Z₂", false], ["0", 110, "Z₀ + 3Z<tspan font-size='8' dy='3'>n</tspan>", false]];
      g.line(60, 20, 60, 150, "black").line(60, 20, 330, 20).line(60, 150, 330, 150);
      g.vsrc(60, 40, 90, "E"); g.res(160, 20, 160, 150, "blue"); g.res(240, 20, 240, 150, "green"); g.res(320, 20, 320, 150, "purple");
      g.text(170, 90, "Z₁", "blue", 13, "start"); g.text(250, 90, "Z₂", "green", 13, "start"); g.text(330, 90, "Z₀+3Z<tspan font-size='8' dy='3'>n</tspan>", "purple", 12, "start");
      g.text(225, 168, "LG: all three in SERIES → I<tspan font-size='9' dy='3'>a1</tspan><tspan dy='-3'> = I</tspan><tspan font-size='9' dy='3'>a2</tspan><tspan dy='-3'> = I</tspan><tspan font-size='9' dy='3'>a0</tspan>", "red", 12.5, "middle", "700");
      g.dash(160, 20, 240, 20, "grey"); return g.svg; },
    psfaultnet() { const g = mk(450, 170);
      const col = (x, t, c, lab) => { g.text(x, 16, t, c, 13, "middle", "700"); g.line(x - 40, 30, x - 40, 140, "black").line(x + 40, 30, x + 40, 140, "black"); g.text(x, 160, lab, "black", 11); };
      col(75, "LG", "red", "+ − 0 in series"); col(225, "LL", "orange", "+ ‖ −  (no zero)"); col(375, "LLG", "blue", "+ then (− ‖ 0)");
      [[45, "Z₁"], [80, "Z₂"], [115, "Z₀"]].forEach(([y, l]) => box(g, 50, y - 10, 50, 20, l, "red", 11));
      box(g, 185, 75, 30, 20, "Z₁", "orange", 11); box(g, 235, 75, 30, 20, "Z₂", "orange", 11); g.line(200, 60, 250, 60, "orange").line(200, 110, 250, 110, "orange");
      box(g, 350, 45, 50, 20, "Z₁", "blue", 11); box(g, 340, 95, 30, 20, "Z₂", "blue", 11); box(g, 380, 95, 30, 20, "Z₀", "blue", 11); g.line(355, 80, 395, 80, "blue").line(355, 130, 395, 130, "blue"); return g.svg; },
    psdcoff() { const g = mk(450, 160); const X = t => 40 + t * 380, Y = i => 80 - i * 30; g.line(40, 80, 425, 80, "grey");
      g.fn(t => 2 * exp(-t * 3) * .7 + 0, 0, 1, X, Y, "red"); g.fn(t => -(1 + exp(-t * 2.5)) * cos(2 * PI * 8 * t) + .7 * 2 * exp(-t * 3) * .5 * 0 + 1.4 * exp(-t * 3), 0, 1, X, Y, "blue", 400);
      g.text(X(.5), 16, "first peak i<tspan font-size='9' dy='3'>mm</tspan><tspan dy='-3'> ≈ 2 × symmetrical peak</tspan>", "blue", 11.5, "start");
      g.text(X(.65), 150, "decaying DC offset (red) + sub-transient → transient → steady AC", "black", 11, "middle"); return g.svg; },
    psxdd() { const g = mk(450, 150); const X = t => 40 + t * 380, Y = i => 130 - i;
      g.axes(40, 130, 395, 120, "t", "I envelope"); g.fn(t => 30 + 30 * exp(-t * 3) + 45 * exp(-t * 18), 0, 1, X, Y, "blue");
      g.text(X(0) + 6, Y(105), "I″ = E/X″<tspan font-size='9' dy='3'>d</tspan>", "red", 12, "start", "700"); g.text(X(.25), Y(55) - 6, "I′ = E/X′<tspan font-size='9' dy='3'>d</tspan>", "orange", 12, "start", "700"); g.text(X(.8), Y(32) - 6, "I = E/X<tspan font-size='9' dy='3'>d</tspan>", "green", 12, "middle", "700");
      g.text(330, 30, "X″<tspan font-size='9' dy='3'>d</tspan><tspan dy='-3'> < X′</tspan><tspan font-size='9' dy='3'>d</tspan><tspan dy='-3'> < X</tspan><tspan font-size='9' dy='3'>d</tspan>", "purple", 13, "middle", "700"); return g.svg; },

    // ---------------- Ch14 Stability ----------------
    pseac() { const g = mk(450, 175); const X = d => 40 + d * 2.05, Y = p => 150 - p * 120; g.axes(40, 150, 395, 140, "δ", "P");
      const Pm = .5; g.fn(d => sin(d * PI / 180), 0, 180, X, Y, "blue", 60); g.text(X(70), Y(1) - 6, "pre/post-fault P<tspan font-size='9' dy='3'>max</tspan><tspan dy='-3'> sin δ</tspan>", "blue", 11.5);
      g.dash(40, Y(Pm), X(180), Y(Pm), "red"); g.text(X(180), Y(Pm) - 6, "P<tspan font-size='9' dy='3'>m</tspan>", "red", 13, "end", "700");
      const d0 = 30, dc = 75, dm = 180 - 30;
      g.poly([[X(d0), Y(0)], [X(d0), Y(Pm)], [X(dc), Y(Pm)], [X(dc), Y(0)]], "red", { fill: INK.red, fillStyle: "hachure", hachureGap: 6, roughness: .4 });
      const up = []; for (let d = dc; d <= dm; d += 5) up.push([X(d), Y(sin(d * PI / 180))]); up.push([X(dm), Y(Pm)]); up.push([X(dc), Y(Pm)]);
      g.poly(up, "green", { fill: INK.green, fillStyle: "hachure", hachureGap: 6, roughness: .4 });
      g.text(X(52), Y(.22), "A₁", "red", 15, "middle", "700"); g.text(X(112), Y(.72), "A₂", "green", 15, "middle", "700");
      [[d0, "δ₀"], [dc, "δ<tspan font-size='9' dy='3'>c</tspan>"], [dm, "δ<tspan font-size='9' dy='3'>max</tspan>"]].forEach(([d, l]) => g.text(X(d), 166, l, "black", 12));
      g.text(X(112), Y(.2), "P<tspan font-size='8' dy='3'>e</tspan><tspan dy='-3'> = 0 during fault (bus fault)</tspan>", "red", 10.5, "middle");
      g.text(330, 24, "stable if A₂ ≥ A₁", "purple", 13, "middle", "700"); return g.svg; },
    psswing() { const g = mk(450, 150); const X = t => 40 + t * 360, Y = d => 130 - d * .7; g.axes(40, 130, 395, 120, "t", "δ");
      g.fn(t => 30 + 40 * sin(PI * t * 3) * exp(-t * 2.5) + 20 * (1 - exp(-t * 8)), 0, 1, X, Y, "green", 100); g.text(X(.95), Y(50) - 8, "stable (oscillates, settles)", "green", 11.5, "end");
      g.fn(t => 30 + 120 * t * t * 1.5, 0, .7, X, Y, "red"); g.text(X(.5), Y(130), "unstable", "red", 12, "middle", "700"); return g.svg; },

    // ---------------- Ch15 Circuit breakers ----------------
    psrrrv() { const g = mk(450, 160); const X = t => 40 + t * 380, Y = v => 80 - v * 30;
      g.line(40, 80, 425, 80, "grey"); g.fn(t => -sin(2 * PI * 2 * t) * .4, 0, .25, X, Y, "blue"); g.fn(t => 1 - cos(2 * PI * 9 * (t - .25)) * exp(-(t - .25) * 6), .25, 1, X, Y, "red", 200);
      g.dash(X(.25), 20, X(.25), 140, "grey"); g.text(X(.25), 152, "current zero (arc out)", "black", 11);
      g.text(X(.33), Y(2) - 4, "restriking voltage (peak ≈ 2V<tspan font-size='9' dy='3'>m</tspan><tspan dy='-3'>)</tspan>", "red", 11.5, "start");
      g.text(X(.85), Y(1) + 26, "recovery voltage", "blue", 11.5); g.text(X(.07), Y(.5) - 6, "arc", "blue", 11);
      g.text(330, 150, "RRRV = 2V<tspan font-size='9' dy='3'>m</tspan><tspan dy='-3'>/π√(LC) (avg)</tspan>", "purple", 12, "middle", "700"); return g.svg; },
    psbreaking() { const g = mk(450, 155); const X = t => 40 + t * 380, Y = i => 75 - i * 22;
      g.line(40, 75, 425, 75, "grey"); g.fn(t => 1.2 * exp(-t * 4) + cos(2 * PI * 6 * t) * -1.2 * (1 + .3 * exp(-t * 3)) * -1, 0, 1, X, Y, "blue", 300);
      const tc = .55; g.dash(X(tc), 10, X(tc), 140, "red"); g.text(X(tc), 150, "contacts separate", "red", 11);
      g.text(X(.08), 18, "making current = 2.55 × I<tspan font-size='9' dy='3'>sym</tspan><tspan dy='-3'> (first peak)</tspan>", "purple", 11.5, "start");
      g.text(X(.8), 120, "I<tspan font-size='9' dy='3'>asym</tspan><tspan dy='-3'> = √(I</tspan><tspan font-size='9' dy='3'>sym</tspan><tspan dy='-3'>² + I</tspan><tspan font-size='9' dy='3'>dc</tspan><tspan dy='-3'>²)</tspan>", "green", 11.5, "middle"); return g.svg; },

    // ---------------- Ch16 Relays ----------------
    psidmt() { const g = mk(450, 165); const X = p => 40 + Math.log10(p) * 270, Y = t => 140 - Math.min(t, 12) * 10;
      g.axes(40, 140, 395, 130, "PSM (log)", "t"); [1.1, 2, 5, 10, 20].forEach(p => g.text(X(p), 155, String(p), "black", 10));
      g.fn(p => .14 / (p ** .02 - 1), 1.15, 20, X, Y, "blue", 80); g.fn(p => 13.5 / (p - 1), 1.12, 20, X, Y, "orange", 80); g.fn(p => 80 / (p * p - 1), 1.4, 20, X, Y, "red", 80);
      g.path([[X(1.1), Y(3)], [X(20), Y(3)]], "green");
      [["normal inverse (IDMT)", "blue"], ["very inverse", "orange"], ["extremely inverse", "red"], ["definite time", "green"]].forEach(([l, c], i) => { g.line(300, 22 + i * 16, 318, 22 + i * 16, c, { strokeWidth: 2.4 }); g.text(322, 26 + i * 16, l, c, 11, "start", "700"); }); return g.svg; },
    psrx() { const g = mk(450, 175);
      const ax = (cx) => { g.arrow(cx - 60, 110, cx + 65, 110, "black").arrow(cx, 165, cx, 20, "black"); g.text(cx + 62, 126, "R", "black", 12); g.text(cx - 6, 26, "X", "black", 12, "end"); };
      ax(80); g.circle(80, 110, 90, "blue"); g.text(80, 172, "impedance", "blue", 12, "middle", "700");
      ax(225); g.line(165, 75, 290, 75, "orange", { strokeWidth: 2.2 }); g.text(225, 172, "reactance", "orange", 12, "middle", "700"); g.text(290, 70, "X = const", "orange", 10, "end");
      ax(370); g.circle(370 + 22, 110 - 32, 78, "green"); g.text(370, 172, "mho (through origin)", "green", 12, "middle", "700");
      g.line(370, 110, 370 + 44, 110 - 64, "red", { strokeWidth: 1.4 }); g.text(410, 40, "line Z", "red", 10, "start"); return g.svg; },
    pszones() { const g = mk(450, 175);
      const B = [40, 180, 320, 430]; B.forEach((x, i) => { bus(g, x, 75, 115); g.text(x, 130, "ABCD"[i], "black", 13); }); g.line(40, 95, 430, 95);
      g.rect(46, 85, 8, 20, "red", { fill: "#fff", fillStyle: "solid" }); g.text(62, 112, "R<tspan font-size='9' dy='3'>A</tspan>", "red", 12, "start");
      g.path([[50, 70], [50, 62], [40 + .8 * 140, 62], [40 + .8 * 140, 70]], "red"); g.text(52, 56, "Z1: 80 % · instant", "red", 11, "start");
      g.path([[50, 140], [50, 148], [180 + .5 * 140, 148], [180 + .5 * 140, 140]], "orange"); g.text(52, 166, "Z2: 100 % + 50 % of next · ~0.3 s", "orange", 11, "start");
      g.path([[50, 40], [50, 30], [320 + .2 * 110, 30], [320 + .2 * 110, 40]], "blue"); g.text(52, 22, "Z3: 100 % + 100 % next + 20 % · ~1 s", "blue", 11, "start"); return g.svg; },
    psdiff() { const g = mk(450, 150);
      g.line(30, 40, 420, 40, "black", { strokeWidth: 2.4 }); box(g, 175, 25, 100, 30, "protected", "blue", 12);
      g.circle(90, 40, 22, "red"); g.circle(360, 40, 22, "red"); g.text(90, 20, "CT₁", "red", 11); g.text(360, 20, "CT₂", "red", 11);
      g.line(90, 51, 90, 90).line(360, 51, 360, 90).line(90, 90, 360, 90, "purple").line(90, 51, 90, 51); g.line(90, 120, 360, 120, "purple"); g.line(90, 90, 90, 120).line(360, 90, 360, 120);
      g.res(225, 90, 225, 120, "red"); g.text(235, 110, "OC (I₁ − I₂)", "red", 12, "start");
      g.text(225, 145, "external fault / load: I₁ = I₂ → no trip; internal fault → trip", "black", 11.5); return g.svg; },
    psbias() { const g = mk(450, 155); const X = i => 40 + i * 33, Y = d => 130 - d * 33; g.axes(40, 130, 395, 120, "through current (I₁+I₂)/2", "I₁−I₂");
      g.path([[X(0), Y(.4)], [X(2), Y(.4)], [X(10.5), Y(2.8)]], "red"); g.text(X(7), Y(2.4) - 14, "trip region", "red", 12, "middle", "700"); g.text(X(7), Y(.8), "restrain region", "green", 12, "middle", "700");
      g.text(X(10.5), Y(2.8) - 6, "slope = % bias", "purple", 11, "end"); return g.svg; },
    psbuch() { const g = mk(450, 140);
      g.rect(20, 60, 110, 70, "black"); g.text(75, 100, "main tank", "black", 12); g.line(130, 70, 330, 40, "blue", { strokeWidth: 3 }); g.rect(330, 20, 100, 40, "black"); g.text(380, 45, "conservator", "black", 11);
      g.rect(200, 40, 60, 40, "red", { fill: "#fff", fillStyle: "solid" }); g.text(230, 64, "B", "red", 14, "middle", "700"); g.text(230, 100, "Buchholz relay", "red", 12, "middle", "700");
      g.text(230, 120, "upper float → alarm (slow gas)", "orange", 11); g.text(230, 135, "lower flap → trip (oil surge)", "purple", 11); return g.svg; },
    pslavt() { const g = mk(450, 155); const X = t => 40 + t * 70, Y = v => 135 - v; g.axes(40, 135, 395, 125, "time (µs)", "kV");
      g.fn(t => 30 + 70 / (t + .5), .1, 5, X, Y, "blue"); g.text(X(4.9), Y(42) - 6, "equipment insulation (BIL)", "blue", 11, "end");
      g.fn(t => 15 + 55 / (t + .7), .1, 5, X, Y, "red"); g.text(X(4.9), Y(27) + 14, "lightning arrester", "red", 11, "end");
      g.text(X(1.6), Y(68), "protective margin", "green", 11.5, "start", "700"); g.arrow(X(1.5), Y(45), X(1.5), Y(64), "green"); return g.svg; },
    psla() { const g = mk(450, 150); const X = i => 40 + i * 180, Y = v => 130 - v * 100; g.axes(40, 130, 395, 120, "current", "V");
      g.fn(i => Math.min(1, Math.pow(i, .06) * .95), .001, 2, X, Y, "blue", 60); g.text(X(1.6), Y(1) - 6, "ZnO: almost flat V (gapless)", "blue", 11.5, "end");
      g.fn(i => .5 + .35 * Math.pow(i, .25), .02, 2, X, Y, "orange", 40); g.text(X(1.95), Y(.83) + 18, "SiC (needs series gap)", "orange", 11, "end"); return g.svg; },

    // ---------------- Ch17 Economic dispatch & LFC ----------------
    psic() { const g = mk(450, 150); const X = p => 40 + p * 3.4, Y = l => 130 - l * 4; g.axes(40, 130, 395, 120, "P (MW)", "dF/dP");
      g.fn(p => 5 + .12 * p, 10, 100, X, Y, "blue"); g.fn(p => 3 + .2 * p, 10, 100, X, Y, "red"); g.text(X(100), Y(17) - 4, "unit 1", "blue", 11, "end"); g.text(X(95), Y(22) - 4, "unit 2", "red", 11, "end");
      g.dash(40, Y(12), X(100), Y(12), "green"); g.text(X(100) + 2, Y(12) + 4, "λ", "green", 15, "start", "700");
      g.dash(X(58.3), 130, X(58.3), Y(12), "blue"); g.dash(X(45), 130, X(45), Y(12), "red"); g.text(X(58.3), 145, "P₁", "blue", 12); g.text(X(45), 145, "P₂", "red", 12); return g.svg; },
    psdroop() { const g = mk(450, 145); const X = p => 40 + p * 340, Y = v => 125 - v; g.axes(40, 125, 395, 115, "P (pu)", "f");
      g.path([[X(0), 35], [X(1), 75]], "blue"); g.dash(X(0), 75, X(1), 75, "grey"); g.dash(X(1), 75, X(1), 125, "grey"); g.text(X(1), 140, "1.0", "black", 11);
      g.text(36, 39, "f<tspan font-size='9' dy='3'>NL</tspan>", "blue", 12, "end"); g.text(36, 79, "f<tspan font-size='9' dy='3'>FL</tspan>", "blue", 12, "end");
      g.text(300, 30, "R = Δf / ΔP (droop, ~4–5 %)", "red", 12.5, "middle", "700"); g.text(300, 52, "Δf<tspan font-size='9' dy='3'>ss</tspan><tspan dy='-3'> = −ΔP</tspan><tspan font-size='9' dy='3'>L</tspan><tspan dy='-3'>/(D + 1/R)</tspan>", "purple", 12.5, "middle", "700"); return g.svg; }
  });
})();
