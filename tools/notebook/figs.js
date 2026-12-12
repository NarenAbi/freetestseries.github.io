// Hand-drawn figures for the notebook pages (shared helpers + Electrical Circuits figures) (rough.js, fixed seeds so every build looks the same).
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const INK = { blue: "#1d3d8f", red: "#d63a2f", green: "#13866f", purple: "#7a2fb5", orange: "#e07b00", black: "#2b2b2b", grey: "#8a8f9e", yellow: "#e0a800" };
  let seed = 7;
  function mk(w, h) {
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", `0 0 ${w} ${h}`); svg.setAttribute("width", w); svg.setAttribute("height", h);
    const rc = rough.svg(svg);
    const o = (c, extra) => Object.assign({ stroke: INK[c] || c, strokeWidth: 1.6, roughness: 0.9, bowing: 0.6, seed: seed++ }, extra || {});
    const g = {
      svg, rc,
      line(x1, y1, x2, y2, c = "black", e) { svg.appendChild(rc.line(x1, y1, x2, y2, o(c, e))); return g; },
      path(pts, c = "blue", e) { svg.appendChild(rc.linearPath(pts, o(c, Object.assign({ strokeWidth: 2.2, roughness: 0.5 }, e)))); return g; },
      curve(pts, c = "blue", e) { svg.appendChild(rc.curve(pts, o(c, Object.assign({ strokeWidth: 2.2, roughness: 0.4 }, e)))); return g; },
      dash(x1, y1, x2, y2, c = "grey") { svg.appendChild(rc.line(x1, y1, x2, y2, o(c, { strokeWidth: 1.1, strokeLineDash: [5, 5], roughness: 0.4 }))); return g; },
      circle(x, y, d, c = "black", e) { svg.appendChild(rc.circle(x, y, d, o(c, e))); return g; },
      rect(x, y, w, h, c = "black", e) { svg.appendChild(rc.rectangle(x, y, w, h, o(c, e))); return g; },
      poly(pts, c = "black", e) { svg.appendChild(rc.polygon(pts, o(c, e))); return g; },
      arrow(x1, y1, x2, y2, c = "black", e) {
        g.line(x1, y1, x2, y2, c, e);
        const a = Math.atan2(y2 - y1, x2 - x1), L = 9;
        g.line(x2, y2, x2 - L * Math.cos(a - .45), y2 - L * Math.sin(a - .45), c, e);
        g.line(x2, y2, x2 - L * Math.cos(a + .45), y2 - L * Math.sin(a + .45), c, e);
        return g;
      },
      text(x, y, s, c = "black", size = 15, anchor = "middle", extra = "") {
        const t = document.createElementNS(NS, "text");
        t.setAttribute("x", x); t.setAttribute("y", y); t.setAttribute("fill", INK[c] || c);
        t.setAttribute("font-size", size); t.setAttribute("text-anchor", anchor);
        t.setAttribute("font-family", "Kalam, Yomogi, 'Noto Sans Math', Caveat, sans-serif");
        if (extra) t.setAttribute("font-weight", extra);
        t.innerHTML = s; svg.appendChild(t); return g;
      },
      dot(x, y, c = "black") { svg.appendChild(rc.circle(x, y, 6, o(c, { fill: INK[c] || c, fillStyle: "solid", roughness: 0.2 }))); return g; },
      // ---- circuit symbols (horizontal or vertical) ----
      res(x1, y1, x2, y2, c = "black") {
        const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, px = -uy, py = ux;
        const z = 30, s = (L - z) / 2, pts = [[x1, y1], [x1 + ux * s, y1 + uy * s]];
        for (let i = 1; i <= 6; i++) { const t = s + (z * (i - .5)) / 6, k = i % 2 ? 6 : -6; pts.push([x1 + ux * t + px * k, y1 + uy * t + py * k]); }
        pts.push([x1 + ux * (s + z), y1 + uy * (s + z)], [x2, y2]);
        svg.appendChild(rc.linearPath(pts, o(c, { roughness: 0.3 }))); return g;
      },
      ind(x1, y1, x2, y2, c = "black") {
        const horiz = Math.abs(y2 - y1) < 1, L = horiz ? x2 - x1 : y2 - y1, s = (L - 36) / 2;
        if (horiz) { g.line(x1, y1, x1 + s, y1, c); for (let i = 0; i < 4; i++) svg.appendChild(rc.arc(x1 + s + 4.5 + i * 9, y1, 9, 12, Math.PI, 2 * Math.PI, false, o(c, { roughness: 0.3 }))); g.line(x1 + s + 36, y1, x2, y2, c); }
        else { g.line(x1, y1, x1, y1 + s, c); for (let i = 0; i < 4; i++) svg.appendChild(rc.arc(x1, y1 + s + 4.5 + i * 9, 12, 9, -Math.PI / 2, Math.PI / 2, false, o(c, { roughness: 0.3 }))); g.line(x1, y1 + s + 36, x2, y2, c); }
        return g;
      },
      cap(x1, y1, x2, y2, c = "black") {
        const horiz = Math.abs(y2 - y1) < 1;
        if (horiz) { const m = (x1 + x2) / 2; g.line(x1, y1, m - 4, y1, c).line(m - 4, y1 - 11, m - 4, y1 + 11, c, { strokeWidth: 2.2 }).line(m + 4, y1 - 11, m + 4, y1 + 11, c, { strokeWidth: 2.2 }).line(m + 4, y1, x2, y2, c); }
        else { const m = (y1 + y2) / 2; g.line(x1, y1, x1, m - 4, c).line(x1 - 11, m - 4, x1 + 11, m - 4, c, { strokeWidth: 2.2 }).line(x1 - 11, m + 4, x1 + 11, m + 4, c, { strokeWidth: 2.2 }).line(x1, m + 4, x2, y2, c); }
        return g;
      },
      vsrc(x, y1, y2, label, c = "red") { // vertical voltage source, + on top
        const m = (y1 + y2) / 2; g.line(x, y1, x, m - 15).circle(x, m, 30, c).line(x, m + 15, x, y2);
        g.text(x, m - 2, "+", c, 14).text(x, m + 11, "−", c, 14); if (label) g.text(x - 22, m + 5, label, c, 14, "end"); return g;
      },
      isrc(x, y1, y2, label, c = "red") { // vertical current source, arrow up
        const m = (y1 + y2) / 2; g.line(x, y1, x, m - 15).circle(x, m, 30, c).line(x, m + 15, x, y2).arrow(x, m + 9, x, m - 9, c);
        if (label) g.text(x - 22, m + 5, label, c, 14, "end"); return g;
      },
      axes(x0, y0, w, h, xl, yl, c = "black") {
        g.arrow(x0, y0, x0 + w, y0, c).arrow(x0, y0, x0, y0 - h, c);
        if (xl) g.text(x0 + w + 2, y0 + 17, xl, c, 14, "end"); if (yl) g.text(x0 - 6, y0 - h + 4, yl, c, 14, "end"); return g;
      },
      fn(f, a, b, X, Y, c = "blue", n = 60, e) { const p = []; for (let i = 0; i <= n; i++) { const t = a + (b - a) * i / n; p.push([X(t), Y(f(t))]); } return g.path(p, c, e); }
    };
    return g;
  }
  const exp = Math.exp, sin = Math.sin, PI = Math.PI;

  const FIGS = {
    cover() { const g = mk(440, 190);
      g.vsrc(50, 40, 160, "E").line(50, 40, 80, 40).res(80, 40, 180, 40).ind(180, 40, 290, 40).line(290, 40, 360, 40).cap(360, 40, 360, 160).line(360, 160, 50, 160);
      g.text(130, 26, "R", "blue", 16).text(235, 22, "L", "green", 16).text(382, 104, "C", "purple", 16, "start");
      g.arrow(110, 70, 160, 70, "red").text(135, 92, "i(t)", "red", 15);
      g.fn(t => Math.sin(t), 0, 4 * Math.PI, t => 120 + t * 14, v => 125 - v * 18, "orange", 80, { strokeWidth: 1.6 }); return g.svg; },
    // Ch1 ------------------------------------------------------------------------------
    iq() { const g = mk(440, 170); g.axes(40, 140, 170, 120, "t", "i");
      g.svg.appendChild(g.rc.rectangle(40, 70, 130, 70, { stroke: "#1d3d8f", fill: "rgba(29,61,143,.18)", fillStyle: "hachure", hachureGap: 7, seed: seed++, roughness: .6 }));
      g.text(105, 110, "area = q", "blue", 15); g.text(110, 164, "DC: q = I·t", "black", 13);
      g.axes(260, 140, 170, 120, "t", "q"); g.fn(t => t * t, 0, 1, t => 260 + t * 150, v => 140 - v * 110, "purple");
      g.text(350, 60, "slope = i", "purple", 15); g.line(330, 112, 390, 68, "orange"); g.text(345, 164, "i = dq/dt", "black", 13); return g.svg; },
    coulomb() { const g = mk(440, 150); g.axes(60, 125, 300, 105, "r", "F");
      g.fn(r => 1 / (r * r), .55, 3, r => 60 + r * 95, v => 125 - v * 30, "red");
      g.text(250, 55, "F ∝ 1/r²", "red", 17); g.text(250, 78, "double r → F/4", "black", 14); return g.svg; },
    // Ch2 ------------------------------------------------------------------------------
    rt() { const g = mk(440, 175); g.arrow(20, 140, 425, 140).arrow(170, 160, 170, 18);
      g.path([[30, 140], [410, 30]], "orange"); g.dot(30, 140, "red"); g.text(30, 160, "−234.5 °C", "red", 13); g.text(178, 160, "0 °C", "black", 13);
      g.dash(170, 97, 30, 97); g.text(165, 92, "R₀", "black", 14, "end"); g.text(420, 158, "t", "black", 14, "end"); g.text(178, 26, "R", "black", 14, "start");
      g.text(330, 85, "copper: straight line", "orange", 14); return g.svg; },
    vi3() { const g = mk(450, 160);
      const box = (x, label, f, c) => { g.arrow(x - 60, 80, x + 62, 80, "grey").arrow(x, 145, x, 15, "grey"); g.fn(f, -1, 1, t => x + t * 55, v => 80 - v * 55, c); g.text(x, 158, label, c, 13); };
      box(75, "resistor: linear", t => t, "blue"); box(225, "lamp: non-linear, bilateral", t => .9 * Math.sign(t) * Math.pow(Math.abs(t), .55), "purple");
      box(375, "diode: non-linear, unilateral", t => t < .35 ? -.02 : Math.min(1.1, (t - .35) * (t - .35) * 4.5), "red"); return g.svg; },
    sources() { const g = mk(440, 160); g.axes(50, 130, 160, 110, "I", "V"); g.line(50, 55, 205, 55, "blue"); g.path([[50, 55], [200, 105]], "red");
      g.text(150, 47, "ideal: V = E", "blue", 13); g.text(140, 120, "practical: V = E − Ir", "red", 13);
      g.axes(270, 130, 160, 110, "V", "I"); g.line(270, 60, 425, 60, "blue"); g.path([[270, 60], [420, 100]], "red");
      g.text(370, 52, "ideal: I = Is", "blue", 13); g.text(355, 120, "practical", "red", 13); return g.svg; },
    // Ch3 ------------------------------------------------------------------------------
    seriesPar() { const g = mk(450, 150);
      g.vsrc(30, 30, 120, "E"); g.line(30, 30, 50, 30).res(50, 30, 110, 30).res(110, 30, 170, 30).res(170, 30, 200, 30).line(200, 30, 200, 120).line(200, 120, 30, 120);
      g.text(80, 18, "R₁", "black", 13).text(140, 18, "R₂", "black", 13).text(115, 142, "series: same I", "blue", 14);
      g.vsrc(250, 30, 120, "E"); g.line(250, 30, 430, 30).line(250, 120, 430, 120); [310, 370, 430].forEach((x, i) => { g.res(x, 30, x, 120); g.text(x + 8, 80, "R" + "₁₂₃"[i], "black", 13, "start"); });
      g.text(340, 142, "parallel: same V", "green", 14); return g.svg; },
    starDelta() { const g = mk(450, 170);
      const A = [110, 25], B = [35, 150], C = [185, 150];
      g.res(A[0], A[1], B[0], B[1]).res(B[0], B[1], C[0], C[1]).res(C[0], C[1], A[0], A[1]);
      g.text(55, 80, "R_ab".replace("_ab", "<tspan font-size='10' dy='3'>ab</tspan>"), "black", 14).text(165, 80, "R<tspan font-size='10' dy='3'>ca</tspan>", "black", 14).text(110, 168, "R<tspan font-size='10' dy='3'>bc</tspan>", "black", 14);
      g.text(110, 18, "a", "red", 14).text(22, 160, "b", "red", 14).text(198, 160, "c", "red", 14).text(110, 115, "Δ", "purple", 22);
      g.arrow(215, 88, 245, 88, "purple").arrow(245, 98, 215, 98, "purple");
      const O = [345, 105]; g.res(345, 25, O[0], O[1]).res(275, 150, O[0], O[1]).res(415, 150, O[0], O[1]); g.dot(O[0], O[1]);
      g.text(345, 18, "a", "red", 14).text(265, 162, "b", "red", 14).text(425, 162, "c", "red", 14).text(372, 60, "R<tspan font-size='10' dy='3'>a</tspan>", "black", 14).text(296, 118, "R<tspan font-size='10' dy='3'>b</tspan>", "black", 14).text(400, 118, "R<tspan font-size='10' dy='3'>c</tspan>", "black", 14);
      g.text(345, 168, "Y", "purple", 18); return g.svg; },
    bridge() { const g = mk(440, 170); const T = [220, 15], L = [120, 85], R = [320, 85], Bt = [220, 155];
      g.res(T[0], T[1], L[0], L[1]).res(T[0], T[1], R[0], R[1]).res(L[0], L[1], Bt[0], Bt[1]).res(R[0], R[1], Bt[0], Bt[1]);
      g.line(L[0], L[1], 195, 85, "green").circle(220, 85, 26, "green").line(245, 85, R[0], R[1], "green").text(220, 91, "G", "green", 15);
      g.text(155, 40, "P", "black", 15).text(285, 40, "Q", "black", 15).text(155, 140, "R", "black", 15).text(285, 140, "S", "black", 15);
      g.text(400, 70, "balanced:", "red", 15).text(400, 95, "P/Q = R/S", "red", 17).text(400, 118, "I<tspan font-size='10' dy='3'>G</tspan> = 0", "red", 15); return g.svg; },
    srcTrans() { const g = mk(440, 140); g.vsrc(40, 25, 115, "E").line(40, 25, 60, 25).res(60, 25, 150, 25).line(150, 25, 160, 25).line(40, 115, 160, 115);
      g.dot(160, 25).dot(160, 115).text(105, 15, "R", "black", 14).text(222, 75, "⇔", "purple", 28);
      g.isrc(290, 25, 115, "E/R").line(290, 25, 410, 25).line(290, 115, 410, 115).res(350, 25, 350, 115).dot(410, 25).dot(410, 115).text(362, 75, "R", "black", 14, "start"); return g.svg; },
    // Ch5 ------------------------------------------------------------------------------
    thevenin() { const g = mk(450, 150); g.rect(20, 25, 120, 100, "grey", { fill: "rgba(138,143,158,.12)", fillStyle: "solid" }); g.text(80, 70, "linear", "grey", 14).text(80, 90, "network", "grey", 14);
      g.line(140, 45, 170, 45).line(140, 105, 170, 105).dot(170, 45).dot(170, 105).text(180, 50, "a", "black", 13, "start").text(180, 110, "b", "black", 13, "start");
      g.arrow(200, 75, 235, 75, "purple");
      g.vsrc(275, 30, 120, "V<tspan font-size='10' dy='3'>th</tspan>").line(275, 30, 300, 30).res(300, 30, 370, 30).line(370, 30, 410, 30).res(410, 30, 410, 120).line(410, 120, 275, 120);
      g.text(335, 20, "R<tspan font-size='10' dy='3'>th</tspan>", "black", 14).text(420, 80, "R<tspan font-size='10' dy='3'>L</tspan>", "blue", 14, "start"); return g.svg; },
    mpt() { const g = mk(440, 170); g.axes(45, 140, 380, 125, "R<tspan font-size='10' dy='3'>L</tspan>", "");
      g.fn(x => 4 * x / ((1 + x) * (1 + x)), 0, 4, x => 45 + x * 90, v => 140 - v * 105, "blue"); g.fn(x => x / (1 + x), 0, 4, x => 45 + x * 90, v => 140 - v * 105, "green");
      g.dash(135, 140, 135, 35).dash(45, 87, 135, 87); g.text(135, 160, "R<tspan font-size='10' dy='3'>L</tspan> = R<tspan font-size='10' dy='3'>th</tspan>", "red", 13);
      g.text(40, 91, "50%", "green", 13, "end").text(185, 30, "P<tspan font-size='10' dy='3'>max</tspan>", "blue", 14).text(380, 40, "η", "green", 16).text(380, 75, "P", "blue", 16); return g.svg; },
    // Ch6 ------------------------------------------------------------------------------
    rc() { const g = mk(450, 170); g.axes(45, 140, 390, 125, "t", ""); const X = t => 45 + t * 70, Y = v => 140 - v * 110;
      g.fn(t => 1 - exp(-t), 0, 5.3, X, Y, "blue"); g.fn(t => exp(-t), 0, 5.3, X, Y, "red");
      g.dash(X(1), 140, X(1), Y(.632)).dash(45, Y(.632), X(1), Y(.632)).dash(45, Y(.368), X(1), Y(.368)).dash(X(5), 140, X(5), Y(1));
      g.text(40, Y(.632) + 4, "0.632", "blue", 12, "end").text(40, Y(.368) + 4, "0.368", "red", 12, "end").text(X(1), 158, "τ", "black", 15).text(X(5), 158, "5τ", "black", 15);
      g.text(300, 35, "charging  v<tspan font-size='10' dy='3'>C</tspan>", "blue", 14).text(260, 128, "discharging", "red", 14); return g.svg; },
    rl() { const g = mk(450, 165); const X = t => 45 + t * 33, Y = v => 135 - v * 105;
      g.axes(45, 135, 190, 120, "t", "i"); g.fn(t => 1 - exp(-t), 0, 5.2, X, Y, "blue"); g.dash(45, Y(1), 220, Y(1)); g.text(150, 22, "V/R", "blue", 13); g.text(140, 158, "i rises", "blue", 13);
      const X2 = t => 255 + t * 33; g.axes(255, 135, 190, 120, "t", "v<tspan font-size='10' dy='3'>L</tspan>"); g.fn(t => exp(-t), 0, 5.2, X2, Y, "red"); g.text(270, 25, "V", "red", 13); g.text(350, 158, "v<tspan font-size='10' dy='3'>L</tspan> decays", "red", 13); return g.svg; },
    // Ch7 ------------------------------------------------------------------------------
    damping() { const g = mk(450, 175); const X = t => 40 + t * 37, Y = v => 145 - v * 85; g.axes(40, 145, 395, 135, "t", "v<tspan font-size='10' dy='3'>C</tspan>");
      g.dash(40, Y(1), 430, Y(1)); g.fn(t => 1 - exp(-.5 * t) * (Math.cos(1.6 * t) + .31 * sin(1.6 * t)), 0, 10, X, Y, "red", 120);
      g.fn(t => 1 - (1 + t) * exp(-t), 0, 10, X, Y, "green"); g.fn(t => 1 - 1.17 * exp(-.38 * t) + .17 * exp(-2.62 * t), 0, 10, X, Y, "blue");
      g.text(130, 22, "underdamped ζ<1", "red", 13).text(330, 92, "critical ζ=1", "green", 13).text(330, 132, "overdamped ζ>1", "blue", 13); return g.svg; },
    // Ch8 ------------------------------------------------------------------------------
    sine() { const g = mk(450, 180); const X = t => 40 + t * 380 / (2 * PI), Y = v => 90 - v * 70; g.arrow(30, 90, 435, 90).arrow(40, 170, 40, 10);
      g.fn(sin, 0, 2 * PI, X, Y, "blue", 80); g.dash(40, Y(1), X(PI / 2), Y(1)); g.dash(40, Y(.707), 230, Y(.707)); g.dash(40, Y(.637), 230, Y(.637));
      g.text(36, Y(1) + 4, "V<tspan font-size='10' dy='3'>m</tspan>", "black", 13, "end").text(236, Y(.707) - 1, "0.707V<tspan font-size='10' dy='3'>m</tspan> (rms)", "green", 12, "start").text(236, Y(.637) + 11, "0.637V<tspan font-size='10' dy='3'>m</tspan> (avg)", "orange", 12, "start");
      g.line(X(0), 160, X(2 * PI), 160, "purple").text(X(PI), 175, "one cycle: T = 1/f", "purple", 13); g.text(432, 108, "ωt", "black", 13, "end"); return g.svg; },
    phase() { const g = mk(450, 150); const X = t => 40 + t * 380 / (2.4 * PI), Y = v => 75 - v * 55; g.arrow(30, 75, 435, 75).arrow(40, 140, 40, 10);
      g.fn(t => sin(t), 0, 2.4 * PI, X, Y, "blue", 80); g.fn(t => sin(t - PI / 3), 0, 2.4 * PI, X, Y, "red", 80);
      g.dash(X(PI / 2), 75, X(PI / 2), 18).dash(X(PI / 2 + PI / 3), 75, X(PI / 2 + PI / 3), 18); g.arrow(X(PI / 2), 14, X(PI / 2 + PI / 3), 14, "purple");
      g.text(X(PI / 2) + 30, 10, "φ", "purple", 14).text(110, 140, "v₁ leads v₂ (peaks first)", "blue", 13).text(330, 140, "v₂ lags", "red", 13); return g.svg; },
    // Ch9 ------------------------------------------------------------------------------
    phasorRLC() { const g = mk(450, 172);
      const one = (x, label, a, c) => { const O = [x + 20, 80];
        g.arrow(O[0], O[1], O[0] + 90, O[1], "blue"); g.text(O[0] + 98, O[1] + 5, "V", "blue", 15, "start");
        const E = [O[0] + 58 * Math.cos(a), O[1] - 58 * Math.sin(a)];
        if (a === 0) { g.arrow(O[0], O[1] + 8, O[0] + 65, O[1] + 8, "red"); g.text(O[0] + 70, O[1] + 22, "I", "red", 15, "start"); }
        else { g.arrow(O[0], O[1], E[0], E[1], "red"); g.text(E[0] + 10, E[1] + (a > 0 ? 8 : 4), "I", "red", 15, "start"); }
        g.dot(O[0], O[1]); g.text(x + 60, 168, label, "black", 13); };
      one(5, "R: in phase", 0, "red"); one(155, "L: I lags 90°", -PI / 2, "red"); one(305, "C: I leads 90°", PI / 2, "red"); return g.svg; },
    xf() { const g = mk(440, 160); g.axes(45, 135, 370, 120, "f", "X"); g.path([[45, 135], [400, 30]], "blue"); g.fn(f => 1 / f, .28, 4, f => 45 + f * 88, v => 135 - v * 30, "red");
      g.text(380, 25, "X<tspan font-size='10' dy='3'>L</tspan> = 2πfL", "blue", 14).text(330, 120, "X<tspan font-size='10' dy='3'>C</tspan> = 1/2πfC", "red", 14); g.dash(135, 135, 135, 108); g.text(135, 152, "f₀ (X<tspan font-size='9' dy='3'>L</tspan>=X<tspan font-size='9' dy='3'>C</tspan>)", "purple", 12); return g.svg; },
    impTri() { const g = mk(440, 140); g.line(60, 120, 300, 120, "blue").line(300, 120, 300, 30, "red").line(60, 120, 300, 30, "green", { strokeWidth: 2.2 });
      g.text(180, 137, "R", "blue", 15).text(312, 80, "X = X<tspan font-size='10' dy='3'>L</tspan> − X<tspan font-size='10' dy='3'>C</tspan>", "red", 14, "start").text(160, 62, "Z = √(R² + X²)", "green", 15).text(98, 114, "φ", "purple", 15);
      svgArc(g, 60, 120, 34, -.36, 0, "purple"); return g.svg; },
    // Ch10 -----------------------------------------------------------------------------
    pt() { const g = mk(450, 170); const X = t => 40 + t * 380 / (2 * PI), Y = v => 95 - v * 55; g.arrow(30, 95, 435, 95).arrow(40, 165, 40, 10);
      g.fn(t => sin(t), 0, 2 * PI, X, Y, "blue", 70, { strokeWidth: 1.4 }); g.fn(t => .8 * sin(t - PI / 4), 0, 2 * PI, X, Y, "red", 70, { strokeWidth: 1.4 });
      g.fn(t => 1.3 * sin(t) * sin(t - PI / 4) + .0, 0, 2 * PI, X, Y, "purple", 90); g.dash(40, Y(.46), 420, Y(.46), "green");
      g.text(330, Y(.46) - 6, "average P", "green", 13).text(120, 20, "p(t) at 2f", "purple", 13).text(420, 160, "v (blue), i (red)", "black", 12, "end"); return g.svg; },
    ptri() { const g = mk(440, 150); g.line(50, 125, 310, 125, "blue", { strokeWidth: 2.2 }).line(310, 125, 310, 25, "red", { strokeWidth: 2.2 }).line(50, 125, 310, 25, "green", { strokeWidth: 2.4 });
      g.text(180, 143, "P = VI cos φ  (W)", "blue", 14).text(318, 70, "Q = VI sin φ", "red", 14, "start").text(318, 90, "(VAR)", "red", 13, "start").text(150, 62, "S = VI  (VA)", "green", 15).text(92, 119, "φ", "purple", 15);
      svgArc(g, 50, 125, 34, -.37, 0, "purple"); return g.svg; },
    // Ch11 -----------------------------------------------------------------------------
    res() { const g = mk(450, 175); const Q = 4, X = r => 40 + (r - .4) * 330, Y = v => 145 - v * 115; g.axes(40, 145, 395, 135, "f", "I");
      g.fn(r => 1 / Math.sqrt(1 + Q * Q * (r - 1 / r) ** 2), .4, 1.6, X, Y, "blue", 120);
      const s = Math.sqrt(1 + 1 / (4 * Q * Q)), f1 = s - 1 / (2 * Q), f2 = s + 1 / (2 * Q);
      g.dash(40, Y(1), X(1), Y(1)).dash(X(1), 145, X(1), Y(1)).dash(40, Y(.707), X(f2), Y(.707)).dash(X(f1), 145, X(f1), Y(.707)).dash(X(f2), 145, X(f2), Y(.707));
      g.arrow(X(f1), Y(.707) - 10, X(f2), Y(.707) - 10, "red").arrow(X(f2), Y(.707) - 10, X(f1), Y(.707) - 10, "red").text(X(1), Y(.707) - 16, "BW", "red", 13);
      g.text(36, Y(1) + 4, "I₀", "black", 13, "end").text(36, Y(.707) + 4, "0.707I₀", "black", 11, "end").text(X(f1), 162, "f₁", "black", 13).text(X(1), 162, "f₀", "black", 13).text(X(f2), 162, "f₂", "black", 13);
      g.text(90, 128, "capacitive", "red", 12).text(390, 128, "inductive", "blue", 12); return g.svg; },
    // Ch12 -----------------------------------------------------------------------------
    dots() { const g = mk(440, 130); g.ind(110, 20, 110, 110).ind(220, 20, 220, 110); g.dot(122, 32, "red").dot(232, 32, "red");
      g.arrow(80, 22, 105, 22, "blue").text(70, 26, "i₁", "blue", 14, "end").arrow(250, 22, 225, 22, "blue").text(258, 26, "i₂", "blue", 14, "start");
      g.text(165, 70, "M", "purple", 18).arrow(140, 75, 190, 75, "purple").arrow(190, 75, 140, 75, "purple");
      g.text(345, 50, "both enter dots", "green", 14).text(345, 72, "→ fluxes aid → +M", "green", 14); return g.svg; },
    // Ch13 -----------------------------------------------------------------------------
    threePh() { const g = mk(450, 170); const X = t => 40 + t * 380 / (2 * PI), Y = v => 80 - v * 55; g.arrow(30, 80, 435, 80).arrow(40, 150, 40, 12);
      g.fn(t => sin(t), 0, 2 * PI, X, Y, "red", 80); g.fn(t => sin(t - 2 * PI / 3), 0, 2 * PI, X, Y, "yellow", 80); g.fn(t => sin(t - 4 * PI / 3), 0, 2 * PI, X, Y, "blue", 80);
      g.text(X(PI / 2), 18, "R", "red", 15).text(X(PI / 2 + 2 * PI / 3), 18, "Y", "#c99400", 15).text(X(PI / 2 + 4 * PI / 3 - 2 * PI) + 380, 18, "B", "blue", 15);
      g.text(225, 162, "120° apart · v<tspan font-size='10' dy='3'>R</tspan><tspan dy='-3'> + v</tspan><tspan font-size='10' dy='3'>Y</tspan><tspan dy='-3'> + v</tspan><tspan font-size='10' dy='3'>B</tspan><tspan dy='-3'> = 0</tspan>", "black", 13); return g.svg; },
    starPh() { const g = mk(440, 180); const O = [150, 118], L = 60, P = a => [O[0] + L * Math.cos(a), O[1] - L * Math.sin(a)];
      const R = P(PI / 2), Yp = P(PI / 2 - 2 * PI / 3), B = P(PI / 2 + 2 * PI / 3);
      g.arrow(O[0], O[1], R[0], R[1], "red").arrow(O[0], O[1], Yp[0], Yp[1], "yellow").arrow(O[0], O[1], B[0], B[1], "blue");
      g.text(R[0] + 14, R[1] + 4, "V<tspan font-size='10' dy='3'>R</tspan>", "red", 13).text(Yp[0] + 8, Yp[1] + 14, "V<tspan font-size='10' dy='3'>Y</tspan>", "yellow", 13).text(B[0] - 8, B[1] + 14, "V<tspan font-size='10' dy='3'>B</tspan>", "blue", 13);
      g.dash(O[0], O[1], O[0] - (Yp[0] - O[0]), O[1] - (Yp[1] - O[1])); const RY = [R[0] - (Yp[0] - O[0]), R[1] - (Yp[1] - O[1])];
      g.dash(R[0], R[1], RY[0], RY[1]); g.arrow(O[0], O[1], RY[0], RY[1], "purple", { strokeWidth: 2.2 }); g.text(RY[0] - 6, RY[1] + 2, "V<tspan font-size='10' dy='3'>RY</tspan>", "purple", 14, "end");
      g.text(330, 70, "V<tspan font-size='10' dy='3'>L</tspan> = √3 V<tspan font-size='10' dy='3'>ph</tspan>", "purple", 17).text(330, 98, "leads V<tspan font-size='10' dy='3'>ph</tspan> by 30°", "purple", 14); return g.svg; },
    twoW() { const g = mk(440, 150); [30, 75, 120].forEach((y, i) => { g.line(20, y, 300, y); g.text(12, y + 5, "RYB"[i], ["red", "#c99400", "blue"][i], 14, "end"); });
      g.rect(300, 15, 110, 120, "grey"); g.text(355, 80, "3-φ load", "grey", 14);
      [[30, "W₁"], [120, "W₂"]].forEach(([y, l]) => { g.circle(130, y, 30, "green"); g.text(130, y + 5, l, "green", 13); g.dash(130, y + (y < 75 ? 15 : -15), 130, 75, "green"); g.dot(130, 75, "green"); });
      g.text(220, 145, "current coils in R and B · pressure coils to Y", "black", 12); return g.svg; },
    // Ch14 -----------------------------------------------------------------------------
    twoport() { const g = mk(440, 130); g.rect(150, 20, 140, 90, "purple", { fill: "rgba(122,47,181,.08)", fillStyle: "solid" }); g.text(220, 70, "two-port", "purple", 16);
      g.line(70, 35, 150, 35).line(70, 95, 150, 95).line(290, 35, 370, 35).line(290, 95, 370, 95);
      g.arrow(80, 27, 125, 27, "blue").text(102, 19, "I₁", "blue", 14).arrow(360, 27, 315, 27, "blue").text(338, 19, "I₂", "blue", 14);
      g.text(60, 40, "+", "red", 15, "end").text(60, 100, "−", "red", 15, "end").text(52, 72, "V₁", "red", 15, "end").text(380, 40, "+", "red", 15, "start").text(380, 100, "−", "red", 15, "start").text(388, 72, "V₂", "red", 15, "start"); return g.svg; },
    // Ch15 -----------------------------------------------------------------------------
    tree() { const g = mk(440, 150); const N = [[90, 20], [30, 125], [150, 125], [90, 85]];
      const E = [[0, 1, 0], [0, 2, 0], [1, 2, 0], [0, 3, 1], [1, 3, 1], [2, 3, 1]];
      E.forEach(([a, b, t]) => g.line(N[a][0], N[a][1], N[b][0], N[b][1], t ? "red" : "grey", { strokeWidth: t ? 2.6 : 1.4, strokeLineDash: t ? undefined : [6, 5] }));
      N.forEach(([x, y], i) => { g.dot(x, y); g.text(x + (i === 1 ? -10 : 10), y + (i === 0 ? -4 : 14), i + 1, "black", 13); });
      g.text(310, 45, "tree (red) = n − 1 twigs", "red", 14).text(310, 72, "dashed = b − n + 1 links", "grey", 14).text(310, 99, "n = 4, b = 6", "black", 14).text(310, 122, "→ 3 twigs, 3 links", "black", 14); return g.svg; },
    filters() { const g = mk(450, 125); const one = (x, label, f) => { g.arrow(x, 95, x + 95, 95, "grey").arrow(x, 95, x, 20, "grey"); g.fn(f, 0, 1, t => x + t * 90, v => 95 - v * 60, "blue"); g.text(x + 47, 116, label, "black", 12); };
      one(15, "low-pass", t => 1 / Math.sqrt(1 + (t / .35) ** 6)); one(125, "high-pass", t => 1 / Math.sqrt(1 + (.35 / Math.max(t, .01)) ** 6));
      one(235, "band-pass", t => Math.exp(-((t - .5) ** 2) / .02)); one(345, "band-stop", t => 1 - .95 * Math.exp(-((t - .5) ** 2) / .01)); return g.svg; }
  };
  function svgArc(g, cx, cy, r, a1, a2, c) { g.svg.appendChild(g.rc.arc(cx, cy, 2 * r, 2 * r, a1, a2, false, { stroke: INK[c] || c, strokeWidth: 1.5, roughness: .4, seed: seed++ })); }
  // Other subjects add their figures with NB.add({ name() {...} }) and reuse the same hand-drawn helpers.
  window.NB = { mk, INK, arc: svgArc, add(o) { Object.assign(FIGS, o); } };
  window.drawFigs = function () {
    document.querySelectorAll("[data-fig]").forEach((el) => {
      const f = FIGS[el.dataset.fig];
      if (!f) { el.textContent = "Missing figure " + el.dataset.fig; return; }
      el.prepend(f());
    });
  };
})();
