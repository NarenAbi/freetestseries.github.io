// Hand-drawn figures for the Control Systems notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const exp = Math.exp, sin = Math.sin, cos = Math.cos, sqrt = Math.sqrt, PI = Math.PI, atan2 = Math.atan2, log10 = Math.log10;

  // ---- local helpers ----
  function box(g, x, y, w, h, label, c = "blue", size = 14) { g.rect(x, y, w, h, c); if (label) g.text(x + w / 2, y + h / 2 + 5, label, c, size, "middle", "700"); return g; }
  function sum(g, x, y, top = "", left = "+", c = "black") { // summing junction, radius 11
    g.circle(x, y, 22, c); g.line(x - 7, y - 7, x + 7, y + 7, c).line(x - 7, y + 7, x + 7, y - 7, c);
    if (left) g.text(x - 15, y - 9, left, "red", 13, "middle", "700"); if (top) g.text(x + 13, y + 22, top, "red", 14, "middle", "700"); return g;
  }
  function px(g, x, y, c = "red") { g.line(x - 6, y - 6, x + 6, y + 6, c, { strokeWidth: 2.4 }).line(x - 6, y + 6, x + 6, y - 6, c, { strokeWidth: 2.4 }); return g; }
  function zo(g, x, y, c = "blue") { g.circle(x, y, 12, c, { strokeWidth: 2.2 }); return g; }
  // complex helpers
  const C = (re, im = 0) => ({ re, im });
  const mul = (a, b) => C(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
  const div = (a, b) => { const d = b.re * b.re + b.im * b.im; return C((a.re * b.re + a.im * b.im) / d, (a.im * b.re - a.re * b.im) / d); };
  // closed-loop standard 2nd order step response
  function roots3(b, c, d) { // roots of s^3 + b s^2 + c s + d (Durand–Kerner)
    const f = z => { let v = C(1); v = mul(v, z); v = C(v.re + b, v.im); v = mul(v, z); v = C(v.re + c, v.im); v = mul(v, z); return C(v.re + d, v.im); };
    let r = [C(.4, .9), C(-.7, .5), C(-.3, -.8)];
    for (let it = 0; it < 200; it++) r = r.map((z, i) => { let den = C(1); r.forEach((w, j) => { if (j !== i) den = mul(den, C(z.re - w.re, z.im - w.im)); }); const q = div(f(z), den); return C(z.re - q.re, z.im - q.im); });
    return r;
  }
  const step2 = (z, wn) => (t) => {
    if (z < 1) { const wd = wn * sqrt(1 - z * z), th = Math.acos(z); return 1 - exp(-z * wn * t) * sin(wd * t + th) / sqrt(1 - z * z); }
    if (z === 1) return 1 - exp(-wn * t) * (1 + wn * t);
    const r = sqrt(z * z - 1), s1 = -wn * (z - r), s2 = -wn * (z + r); return 1 + (s2 * exp(s1 * t) - s1 * exp(s2 * t)) / (s1 - s2);
  };

  NB.add({
    ccover() { const g = mk(440, 190);
      g.text(14, 52, "R(s)", "black", 13, "start"); g.arrow(14, 60, 52, 60);
      sum(g, 64, 60, "−"); g.arrow(75, 60, 102, 60); box(g, 102, 42, 62, 36, "G(s)", "blue");
      g.line(164, 60, 214, 60).arrow(214, 60, 240, 60); g.text(244, 65, "C(s)", "black", 13, "start"); g.dot(200, 60);
      g.line(200, 60, 200, 118).line(200, 118, 166, 118); box(g, 104, 100, 62, 36, "H(s)", "green"); g.line(104, 118, 64, 118).arrow(64, 118, 64, 72);
      g.text(132, 168, "C/R = G / (1 + GH)", "purple", 16, "middle", "700");
      g.axes(290, 160, 140, 130, "t", "c(t)"); g.dash(290, 92, 425, 92, "grey");
      g.fn(step2(0.35, 1), 0, 14, t => 290 + t * 9.5, v => 160 - v * 68, "red", 90);
      g.text(372, 52, "overshoot", "red", 12, "middle"); return g.svg; },
    loops() { const g = mk(450, 172);
      g.text(6, 16, "Open loop", "red", 14, "start", "700");
      g.arrow(10, 44, 50, 44); g.text(14, 36, "r", "black", 13, "start"); box(g, 50, 26, 110, 36, "Controller", "blue", 13); g.arrow(160, 44, 200, 44); box(g, 200, 26, 100, 36, "Plant", "blue", 13); g.arrow(300, 44, 350, 44); g.text(356, 49, "c", "black", 14, "start");
      g.text(6, 92, "Closed loop", "green", 14, "start", "700");
      g.arrow(10, 120, 44, 120); g.text(14, 112, "r", "black", 13, "start"); sum(g, 56, 120, "−"); g.arrow(67, 120, 96, 120); g.text(82, 112, "e", "red", 13);
      box(g, 96, 102, 100, 36, "Controller", "blue", 13); g.arrow(196, 120, 220, 120); box(g, 220, 102, 86, 36, "Plant", "blue", 13);
      g.line(306, 120, 350, 120).arrow(350, 120, 376, 120); g.text(382, 125, "c", "black", 14, "start"); g.dot(336, 120);
      g.line(336, 120, 336, 158).line(336, 158, 240, 158); box(g, 160, 144, 80, 26, "Sensor", "green", 12); g.line(160, 158, 56, 158).arrow(56, 158, 56, 132);
      g.text(400, 30, "no", "red", 13).text(400, 46, "feedback", "red", 13); return g.svg; },
    blockcl() { const g = mk(450, 150);
      g.text(14, 40, "R(s)", "black", 14, "start"); g.arrow(14, 50, 70, 50); sum(g, 82, 50, "−");
      g.arrow(93, 50, 150, 50); g.text(120, 40, "E(s)", "red", 13); box(g, 150, 30, 80, 40, "G(s)", "blue", 16);
      g.line(230, 50, 320, 50).arrow(320, 50, 360, 50); g.dot(300, 50); g.text(368, 55, "C(s)", "black", 14, "start");
      g.line(300, 50, 300, 118).line(300, 118, 230, 118); box(g, 150, 98, 80, 40, "H(s)", "green", 16); g.line(150, 118, 82, 118).arrow(82, 118, 82, 62);
      g.text(112, 110, "B(s)", "green", 13); g.text(410, 110, "forward: G", "blue", 12).text(410, 128, "feedback: H", "green", 12); return g.svg; },
    rcnet() { const g = mk(450, 136);
      g.line(20, 30, 40, 30).res(40, 30, 110, 30).line(110, 30, 150, 30).cap(130, 30, 130, 110).line(20, 110, 150, 110);
      g.text(75, 18, "R", "blue", 14); g.text(146, 74, "C", "purple", 14, "start"); g.text(12, 76, "V<tspan font-size='10' dy='3'>i</tspan>", "red", 14, "start"); g.text(168, 76, "V<tspan font-size='10' dy='3'>o</tspan>", "red", 14, "start");
      g.dot(150, 30).dot(150, 110); g.text(90, 132, "low-pass: 1/(1 + sRC)", "blue", 13);
      g.line(250, 30, 270, 30).cap(270, 30, 330, 30).line(330, 30, 380, 30).res(360, 30, 360, 110).line(250, 110, 380, 110);
      g.text(300, 14, "C", "purple", 14); g.text(374, 74, "R", "blue", 14, "start"); g.text(242, 76, "V<tspan font-size='10' dy='3'>i</tspan>", "red", 14, "start"); g.text(396, 76, "V<tspan font-size='10' dy='3'>o</tspan>", "red", 14, "start");
      g.dot(380, 30).dot(380, 110); g.text(320, 132, "high-pass: sRC/(1 + sRC)", "green", 13); return g.svg; },
    mbk() { const g = mk(450, 150);
      g.line(30, 20, 30, 130, "black", { strokeWidth: 3 }); for (let y = 24; y < 130; y += 12) g.line(30, y, 20, y + 8, "grey");
      // spring
      const sp = [[30, 50], [60, 50]]; for (let i = 0; i < 8; i++) sp.push([66 + i * 10, i % 2 ? 40 : 60]); sp.push([150, 50], [190, 50]); g.path(sp, "green", { strokeWidth: 1.8 });
      g.text(110, 30, "K (spring)", "green", 13);
      // damper
      g.line(30, 102, 100, 102).line(100, 88, 100, 116).line(100, 88, 140, 88).line(100, 116, 140, 116).line(118, 92, 118, 112, "orange", { strokeWidth: 2.4 }).line(118, 102, 190, 102);
      g.text(120, 136, "B (damper)", "orange", 13);
      box(g, 190, 34, 90, 84, "M", "blue", 22); g.arrow(280, 76, 340, 76, "red"); g.text(352, 81, "F(t)", "red", 15, "start");
      g.arrow(236, 22, 290, 22, "purple"); g.text(300, 26, "x", "purple", 15, "start");
      g.text(390, 120, "Mẍ + Bẋ + Kx = F", "black", 13); return g.svg; },
    bdrules() { const g = mk(450, 200);
      // cascade
      g.arrow(10, 30, 30, 30); box(g, 30, 16, 44, 28, "G1", "blue", 13); g.arrow(74, 30, 94, 30); box(g, 94, 16, 44, 28, "G2", "blue", 13); g.arrow(138, 30, 158, 30);
      g.text(180, 35, "=", "black", 18); g.arrow(200, 30, 220, 30); box(g, 220, 16, 64, 28, "G1G2", "red", 13); g.arrow(284, 30, 304, 30); g.text(330, 35, "cascade", "grey", 13, "start");
      // parallel
      g.line(10, 92, 30, 92).dot(30, 92).line(30, 92, 30, 72).arrow(30, 72, 50, 72).line(30, 92, 30, 112).arrow(30, 112, 50, 112);
      box(g, 50, 60, 44, 24, "G1", "blue", 13); box(g, 50, 100, 44, 24, "G2", "blue", 13);
      g.line(94, 72, 120, 72).arrow(120, 72, 120, 81).line(94, 112, 120, 112).arrow(120, 112, 120, 103); sum(g, 120, 92, "", ""); g.arrow(131, 92, 158, 92);
      g.text(180, 97, "=", "black", 18); g.arrow(200, 92, 220, 92); box(g, 220, 78, 64, 28, "G1 ± G2", "red", 12); g.arrow(284, 92, 304, 92); g.text(330, 97, "parallel", "grey", 13, "start");
      // feedback
      g.arrow(10, 156, 30, 156); sum(g, 42, 156, "−"); g.arrow(53, 156, 70, 156); box(g, 70, 142, 44, 28, "G", "blue", 13); g.line(114, 156, 150, 156).dot(138, 156).arrow(150, 156, 160, 156);
      g.line(138, 156, 138, 188).line(138, 188, 112, 188); box(g, 72, 178, 40, 20, "H", "green", 12); g.line(72, 188, 42, 188).arrow(42, 188, 42, 168);
      g.text(180, 161, "=", "black", 18); g.arrow(196, 156, 212, 156); box(g, 212, 140, 84, 32, "G/(1+GH)", "red", 12); g.arrow(296, 156, 312, 156); g.text(330, 161, "feedback", "grey", 13, "start"); return g.svg; },
    sfg() { const g = mk(450, 160);
      const N = [[30, "R"], [120, "x1"], [220, "x2"], [320, "x3"], [420, "C"]];
      N.forEach(([x, l]) => { g.dot(x, 80, "black"); g.text(x, 104, l, "black", 13); });
      g.arrow(34, 80, 112, 80, "black"); g.text(74, 72, "1", "black", 13);
      g.arrow(124, 80, 212, 80, "blue"); g.text(170, 72, "G1", "blue", 14, "middle", "700");
      g.arrow(224, 80, 312, 80, "blue"); g.text(268, 72, "G2", "blue", 14, "middle", "700");
      g.arrow(324, 80, 412, 80, "black"); g.text(370, 72, "1", "black", 13);
      g.curve([[316, 84], [270, 130], [224, 84]], "red"); g.arrow(232, 94, 224, 84, "red"); g.text(270, 142, "−H1", "red", 14, "middle", "700");
      g.curve([[316, 76], [220, 32], [124, 76]], "green"); g.arrow(134, 66, 124, 76, "green"); g.text(220, 18, "−H2", "green", 14, "middle", "700");
      g.text(24, 150, "source", "grey", 12, "start").text(430, 150, "sink", "grey", 12, "end"); return g.svg; },
    // ---------------- Ch4 ----------------
    specs() { const g = mk(450, 210);
      const z = 0.3, wn = 1, f = step2(z, wn), X = t => 40 + t * 33, Y = v => 180 - v * 105;
      g.axes(40, 180, 400, 165, "t", "c(t)"); g.dash(40, Y(1), 435, Y(1), "grey"); g.text(30, Y(1) + 5, "1", "black", 13, "end");
      g.svg.appendChild(g.rc.rectangle(X(0), Y(1.02), 395, Y(0.98) - Y(1.02), { stroke: "none", fill: "rgba(19,134,111,.18)", fillStyle: "solid", roughness: 0 }));
      g.fn(f, 0, 12, X, Y, "blue", 120);
      const wd = wn * sqrt(1 - z * z), tp = PI / wd, Mp = exp(-PI * z / sqrt(1 - z * z)), tr = (PI - Math.acos(z)) / wd, ts = 4 / (z * wn);
      g.dash(X(tp), Y(1 + Mp), X(tp), 180, "red"); g.text(X(tp), 196, "t<tspan font-size='10' dy='3'>p</tspan>", "red", 14);
      g.arrow(X(tp) + 14, Y(1), X(tp) + 14, Y(1 + Mp) + 2, "red"); g.text(X(tp) + 20, Y(1 + Mp / 2) + 4, "M<tspan font-size='10' dy='3'>p</tspan>", "red", 14, "start");
      g.dash(X(tr), Y(1), X(tr), 180, "purple"); g.text(X(tr) - 4, 196, "t<tspan font-size='10' dy='3'>r</tspan>", "purple", 14);
      const td = (1 + .7 * z) / wn; g.dash(X(td), Y(.5), X(td), 180, "orange"); g.text(X(td) - 6, 196, "t<tspan font-size='10' dy='3'>d</tspan>", "orange", 14);
      g.dash(X(Math.min(ts, 12)), Y(1.02), X(Math.min(ts, 12)), 180, "green"); g.text(X(Math.min(ts, 12)), 196, "t<tspan font-size='10' dy='3'>s</tspan>", "green", 14);
      g.text(360, 120, "± 2 % band", "green", 12); g.text(46, Y(.5) + 4, "0.5", "orange", 11, "start"); return g.svg; },
    testsig() { const g = mk(450, 124);
      const T = ["impulse δ(t)", "step u(t)", "ramp t", "parabolic t²/2"];
      for (let i = 0; i < 4; i++) { const x0 = 14 + i * 110; g.axes(x0, 90, 92, 72, "", ""); g.text(x0 + 46, 116, T[i], "blue", 12);
        if (i === 0) g.arrow(x0 + 20, 90, x0 + 20, 26, "red", { strokeWidth: 2.4 });
        if (i === 1) g.path([[x0, 90], [x0 + 16, 90], [x0 + 16, 46], [x0 + 86, 46]], "red");
        if (i === 2) g.path([[x0, 90], [x0 + 16, 90], [x0 + 82, 30]], "red");
        if (i === 3) g.fn(t => t * t, 0, 1, t => x0 + 16 + t * 68, v => 90 - v * 62, "red"); }
      return g.svg; },
    first() { const g = mk(450, 168);
      const X = t => 50 + t * 70, Y = v => 140 - v * 108;
      g.axes(50, 140, 380, 128, "t", "c(t)"); g.dash(50, Y(1), 430, Y(1), "grey"); g.text(42, Y(1) + 5, "1", "black", 13, "end");
      g.fn(t => 1 - exp(-t), 0, 5.2, X, Y, "blue"); g.line(X(0), Y(0), X(1), Y(1), "orange");
      g.dash(X(1), Y(.632), X(1), 140, "red").dash(50, Y(.632), X(1), Y(.632), "red"); g.text(X(1), 158, "T", "red", 15, "middle", "700"); g.text(42, Y(.632) + 5, "0.632", "red", 12, "end");
      g.dash(X(4), Y(.982), X(4), 140, "green"); g.text(X(4), 158, "4T", "green", 14); g.text(X(2.4), Y(.5), "c = 1 − e<tspan font-size='10' dy='-6'>−t/T</tspan>", "blue", 15, "start");
      g.text(X(.55), Y(1.06), "slope 1/T", "orange", 12, "start"); return g.svg; },
    damping() { const g = mk(450, 196);
      const X = t => 40 + t * 26, Y = v => 160 - v * 70;
      g.axes(40, 160, 400, 150, "t", "c(t)"); g.dash(40, Y(1), 440, Y(1), "grey"); g.text(32, Y(1) + 5, "1", "black", 13, "end");
      g.fn(t => 1 - cos(t), 0, 15, X, Y, "red", 140, { strokeWidth: 1.6 });
      g.fn(step2(0.3, 1), 0, 15, X, Y, "blue", 120); g.fn(step2(1, 1), 0, 15, X, Y, "green"); g.fn(step2(2.2, 1), 0, 15, X, Y, "purple");
      g.text(X(3.1), 10, "ζ = 0 undamped", "red", 12, "start"); g.text(X(3.8), Y(1.42), "0 &lt; ζ &lt; 1", "blue", 12, "start");
      g.text(X(10.5), Y(.86), "ζ = 1", "green", 12, "start"); g.text(X(10.5), Y(.58), "ζ > 1", "purple", 12, "start"); return g.svg; },
    splane() { const g = mk(450, 200);
      const ox = 200, oy = 100; g.arrow(20, oy, 300, oy).arrow(ox, 190, ox, 10); g.text(296, oy + 18, "σ", "black", 15); g.text(ox + 10, 16, "jω", "black", 15, "start");
      const p = [120, 42]; px(g, p[0], p[1]); px(g, p[0], 2 * oy - p[1]);
      g.line(ox, oy, p[0], p[1], "blue"); g.dash(p[0], p[1], p[0], oy, "green"); g.dash(p[0], p[1], ox, p[1], "purple");
      g.text(150, 64, "ω<tspan font-size='10' dy='3'>n</tspan>", "blue", 14); g.text(p[0] - 6, oy + 18, "−ζω<tspan font-size='10' dy='3'>n</tspan>", "green", 13, "end");
      g.text(ox + 8, p[1] + 4, "jω<tspan font-size='10' dy='3'>d</tspan>", "purple", 13, "start");
      g.svg.appendChild(g.rc.arc(ox, oy, 44, 44, PI + .63, 2 * PI - 0.001 + 0, false, { stroke: INK.red, strokeWidth: 1.4, roughness: .4 }));
      g.text(170, 92, "θ", "red", 14); g.text(330, 40, "cos θ = ζ", "red", 15, "start", "700");
      g.text(330, 66, "radial line: ζ fixed", "black", 12, "start"); g.text(330, 86, "circle: ω<tspan font-size='9' dy='3'>n</tspan><tspan dy='-3'> fixed</tspan>", "black", 12, "start");
      g.text(330, 106, "vertical: t<tspan font-size='9' dy='3'>s</tspan><tspan dy='-3'> fixed</tspan>", "black", 12, "start"); g.text(330, 126, "horizontal: t<tspan font-size='9' dy='3'>p</tspan><tspan dy='-3'> fixed</tspan>", "black", 12, "start");
      g.text(110, 186, "poles −ζω<tspan font-size='9' dy='3'>n</tspan><tspan dy='-3'> ± jω</tspan><tspan font-size='9' dy='3'>d</tspan>", "red", 13); return g.svg; },
    esserr() { const g = mk(450, 160);
      const X = t => 50 + t * 36, Y = v => 140 - v * 12;
      g.axes(50, 140, 380, 130, "t", ""); g.fn(t => t, 0, 10, X, Y, "red"); g.fn(t => t - 1.6 + 1.6 * exp(-t / 1.6), 0, 10, X, Y, "blue");
      g.arrow(X(8.6), Y(7.1), X(8.6), Y(8.55), "purple"); g.text(X(8.8), Y(7.6), "e<tspan font-size='10' dy='3'>ss</tspan>", "purple", 15, "start", "700");
      g.text(X(4), Y(6.2), "input r(t) = t", "red", 13); g.text(X(6.2), Y(2.6), "output c(t)", "blue", 13);
      g.text(80, 22, "type 1 + ramp: e<tspan font-size='10' dy='3'>ss</tspan><tspan dy='-3'> = 1/K</tspan><tspan font-size='10' dy='3'>v</tspan>", "black", 13, "start"); return g.svg; },
    // ---------------- Ch6 ----------------
    stabzones() { const g = mk(450, 176);
      const ox = 225, oy = 92;
      g.svg.appendChild(g.rc.rectangle(20, 12, ox - 20, 160, { stroke: "none", fill: "rgba(19,134,111,.16)", fillStyle: "hachure", hachureGap: 9, roughness: .6, seed: 3 }));
      g.svg.appendChild(g.rc.rectangle(ox, 12, 210, 160, { stroke: "none", fill: "rgba(214,58,47,.14)", fillStyle: "hachure", hachureGap: 9, roughness: .6, seed: 4 }));
      g.arrow(20, oy, 440, oy).arrow(ox, 172, ox, 8); g.text(436, oy + 18, "σ", "black", 15); g.text(ox + 8, 16, "jω", "black", 14, "start");
      g.text(110, 36, "LHP: STABLE", "green", 15, "middle", "700"); g.text(340, 36, "RHP: UNSTABLE", "red", 15, "middle", "700");
      px(g, 120, 62, "green"); px(g, 120, 122, "green"); px(g, 330, 70, "red"); px(g, ox, 56, "orange"); px(g, ox, 128, "orange");
      g.text(ox - 10, 110, "jω axis: marginal", "orange", 12, "end");
      g.fn(t => exp(-.35 * t) * sin(2 * t), 0, 10, t => 60 + t * 11, v => 158 - v * 12, "green", 80, { strokeWidth: 1.5 });
      g.fn(t => exp(.25 * t) * sin(2 * t) * .5, 0, 8.4, t => 300 + t * 14, v => 150 - v * 6, "red", 80, { strokeWidth: 1.5 }); return g.svg; },
    routh() { const g = mk(450, 160);
      const rows = [["s³", "a<tspan font-size='9' dy='3'>0</tspan>", "a<tspan font-size='9' dy='3'>2</tspan>"], ["s²", "a<tspan font-size='9' dy='3'>1</tspan>", "a<tspan font-size='9' dy='3'>3</tspan>"], ["s¹", "b<tspan font-size='9' dy='3'>1</tspan>", "0"], ["s<tspan font-size='9' dy='-6'>0</tspan>", "a<tspan font-size='9' dy='3'>3</tspan>", ""]];
      rows.forEach((r, i) => { const y = 34 + i * 30; g.text(40, y, r[0], "purple", 16, "middle", "700"); g.text(110, y, r[1], "blue", 16); g.text(170, y, r[2], "blue", 16); });
      g.line(66, 14, 66, 140, "black"); g.svg.appendChild(g.rc.rectangle(90, 14, 42, 128, { stroke: INK.red, strokeWidth: 1.6, roughness: .8, seed: 9 }));
      g.text(111, 156, "1st column", "red", 12);
      g.text(220, 44, "b<tspan font-size='10' dy='3'>1</tspan><tspan dy='-3'> = (a</tspan><tspan font-size='10' dy='3'>1</tspan><tspan dy='-3'>a</tspan><tspan font-size='10' dy='3'>2</tspan><tspan dy='-3'> − a</tspan><tspan font-size='10' dy='3'>0</tspan><tspan dy='-3'>a</tspan><tspan font-size='10' dy='3'>3</tspan><tspan dy='-3'>)/a</tspan><tspan font-size='10' dy='3'>1</tspan>", "black", 14, "start");
      g.text(220, 84, "sign changes in 1st column", "red", 14, "start"); g.text(220, 104, "= number of RHP roots", "red", 14, "start", "700");
      g.text(220, 138, "stable ⇔ a<tspan font-size='10' dy='3'>1</tspan><tspan dy='-3'>a</tspan><tspan font-size='10' dy='3'>2</tspan><tspan dy='-3'> > a</tspan><tspan font-size='10' dy='3'>0</tspan><tspan dy='-3'>a</tspan><tspan font-size='10' dy='3'>3</tspan>", "green", 14, "start"); return g.svg; },
    // ---------------- Ch7 ----------------
    rlocus() { const g = mk(450, 206);
      const ox = 330, oy = 103, S = 32, X = s => ox + s * S, Y = w => oy - w * S;
      g.arrow(20, oy, 440, oy).arrow(ox, 200, ox, 6); g.text(436, oy + 18, "σ", "black", 15); g.text(ox - 8, 14, "jω", "black", 14, "end");
      // real-axis locus: 0 to -0.845 (breakaway) and -4 to -inf
      g.line(X(0), oy, X(-.845), oy, "blue", { strokeWidth: 3 }); g.line(X(-2), oy, X(-.845), oy, "blue", { strokeWidth: 3 }); g.line(X(-4), oy, 22, oy, "blue", { strokeWidth: 3 });
      // complex branches: approximate curve from breakaway towards asymptote (centroid -2, ±60°)
      const br = []; for (let k = 0; k <= 60; k++) { const K = 3.08 + (k / 60) ** 2 * 110; const r = roots3(6, 8, K).filter(z => z.im > 1e-6)[0]; if (r && r.im < 3.05) br.push([X(r.re), Y(r.im)]); }
      br.unshift([X(-.845), oy]);
      g.curve(br, "blue"); g.curve(br.map(([x, y]) => [x, 2 * oy - y]), "blue");
      g.dash(X(-2), oy, X(-2 + 3.4 * cos(PI / 3)), Y(3.4 * sin(PI / 3)), "orange"); g.dash(X(-2), oy, X(-2 + 3.4 * cos(PI / 3)), Y(-3.4 * sin(PI / 3)), "orange");
      [0, -2, -4].forEach(p => px(g, X(p), oy)); g.text(X(0) + 4, oy + 20, "0", "black", 12, "start"); g.text(X(-2), oy + 20, "−2", "black", 12); g.text(X(-4), oy + 20, "−4", "black", 12);
      g.dot(X(-.845), oy, "purple"); g.text(X(-.845) - 2, oy - 10, "b.a.", "purple", 12, "end");
      g.dot(X(0), Y(2.83), "green"); g.text(X(0) + 8, Y(2.83) + 4, "j2.83 (K = 48)", "green", 12, "start");
      g.text(60, 24, "G = K / s(s + 2)(s + 4)", "blue", 14, "start", "700"); g.text(60, 44, "asymptotes ±60°, 180°", "orange", 12, "start"); g.text(60, 62, "centroid −2", "orange", 12, "start"); return g.svg; },
    rltypes() { const g = mk(450, 180);
      // K/s(s+a)
      let ox = 160, oy = 80; g.arrow(14, oy, 210, oy, "black").arrow(ox, 148, ox, 8);
      px(g, ox, oy); px(g, 80, oy); g.line(80, oy, ox, oy, "blue", { strokeWidth: 3 }); g.arrow(120, oy, 120, 16, "blue", { strokeWidth: 2.2 }); g.arrow(120, oy, 120, 144, "blue", { strokeWidth: 2.2 });
      g.text(80, oy + 20, "−a", "black", 12); g.text(122, oy + 20, "−a/2", "purple", 11, "start"); g.text(110, 174, "K / s(s + a)", "blue", 13, "middle", "700");
      // K(s+z)/s(s+p), z>p: circle
      ox = 420; g.arrow(230, oy, 444, oy, "black").arrow(ox, 150, ox, 4);
      const p = 390, zz = 330; px(g, ox, oy); px(g, p, oy); zo(g, zz, oy); g.line(p, oy, ox, oy, "blue", { strokeWidth: 3 }); g.line(zz, oy, 232, oy, "blue", { strokeWidth: 3 });
      g.svg.appendChild(g.rc.circle(zz, oy, 2 * 73.5, { stroke: INK.blue, strokeWidth: 2, roughness: .5, seed: 21 }));
      g.text(zz, oy + 20, "−z", "blue", 12); g.text(p + 4, oy + 20, "−p", "black", 12); g.text(330, 174, "K(s + z) / s(s + p): circle", "blue", 13, "middle", "700"); return g.svg; },
    // ---------------- Ch8 ----------------
    mrfig() { const g = mk(450, 176);
      const T = (z) => (u) => 1 / sqrt((1 - u * u) ** 2 + (2 * z * u) ** 2), X = u => 50 + u * 140, Y = v => 150 - v * 62;
      g.axes(50, 150, 380, 140, "ω", "|T|"); g.dash(50, Y(1), 430, Y(1), "grey"); g.text(42, Y(1) + 5, "1", "black", 13, "end");
      g.fn(T(0.25), 0, 2.6, X, Y, "blue", 120); g.fn(T(0.9), 0, 2.6, X, Y, "green", 80);
      const ur = sqrt(1 - 2 * .25 * .25), Mr = 1 / (2 * .25 * sqrt(1 - .0625));
      g.dash(X(ur), Y(Mr), X(ur), 150, "red"); g.text(X(ur), 168, "ω<tspan font-size='10' dy='3'>r</tspan>", "red", 14); g.text(X(ur) + 8, Y(Mr) + 4, "M<tspan font-size='10' dy='3'>r</tspan>", "red", 14, "start");
      g.dash(50, Y(.707), 430, Y(.707), "orange"); g.text(42, Y(.707) + 5, "0.707", "orange", 11, "end");
      g.text(X(1.48), 168, "ω<tspan font-size='10' dy='3'>b</tspan>", "orange", 14); g.dash(X(1.48), Y(.707), X(1.48), 150, "orange");
      g.text(300, 40, "ζ small: peak", "blue", 13, "start"); g.text(300, 60, "ζ > 0.707: no peak", "green", 13, "start"); return g.svg; },
    // ---------------- Ch9 ----------------
    polar() { const g = mk(450, 200);
      const ox = 300, oy = 80, S = 50, X = re => ox + re * S, Y = im => oy - im * S;
      g.arrow(30, oy, 440, oy).arrow(ox, 196, ox, 8); g.text(436, oy + 18, "Re", "black", 13); g.text(ox + 8, 16, "Im", "black", 13, "start");
      g.svg.appendChild(g.rc.circle(ox, oy, 2 * S, { stroke: INK.grey, strokeWidth: 1.2, strokeLineDash: [5, 5], roughness: .3, seed: 31 }));
      // G = 6 / ((1+s)(1+0.5s)(1+0.333s))? use K=3/((1+s)(1+s/2)(1+s/3)) scaled
      const G = w => { let n = C(2.4); [1, .5, .3333].forEach(T => { n = div(n, C(1, w * T)); }); return n; };
      const pts = []; for (let k = 0; k <= 160; k++) { const w = k === 0 ? 0 : 0.02 * 1.06 ** k; const v = G(w); pts.push([X(v.re), Y(v.im)]); } g.curve(pts, "blue");
      g.dot(X(-1), oy, "red"); g.text(X(-1) - 4, oy - 8, "−1", "red", 14, "end", "700");
      // real-axis crossing: phase -180 at w = sqrt(11)? for T 1,0.5,0.333: w^2 (T1T2+T2T3+T1T3)=1 -> w^2*(0.5+0.1667+0.3333)=1 -> w=1
      const a = G(sqrt(11)); g.dot(X(a.re), oy, "green"); g.text(X(a.re) + 2, oy + 20, "−a", "green", 13);
      g.text(70, 120, "GM = 1/a", "green", 15, "start", "700"); g.text(70, 142, "PM at |GH| = 1", "purple", 13, "start");
      g.text(X(2.4), oy - 8, "K", "blue", 13); g.text(ox + 8, 186, "ω increasing →", "blue", 12, "start"); return g.svg; },
    polartypes() { const g = mk(450, 168);
      const draw = (x0, y0, S, Gf, title, wmin, wmax) => {
        g.arrow(x0 - 30, y0, x0 + 110, y0, "black").arrow(x0, y0 + 60, x0, y0 - 60, "black");
        const pts = []; for (let k = 0; k <= 120; k++) { const w = wmin * (wmax / wmin) ** (k / 120); const v = Gf(w); const xx = x0 + v.re * S, yy = y0 - v.im * S; if (Math.abs(yy - y0) < 80 && xx > x0 - 60) pts.push([xx, yy]); }
        g.curve(pts, "blue"); g.text(x0 + 30, y0 + 78, title, "purple", 12, "middle", "700"); };
      draw(40, 70, 90, w => div(C(1), C(1, w)), "type 0, 1 pole", .01, 50);
      draw(190, 70, 90, w => div(C(1), mul(C(1, w), C(1, w))), "type 0, 2 poles", .01, 50);
      draw(360, 70, 34, w => div(C(1), mul(C(0, w), C(1, w))), "type 1, 2 poles", .35, 60);
      g.text(115, 20, "ends at −90°(P − Z)", "orange", 12); return g.svg; },
    nycontour() { const g = mk(450, 172);
      const ox = 110, oy = 86; g.arrow(20, oy, 210, oy).arrow(ox, 168, ox, 6); g.text(206, oy + 18, "σ", "black", 14); g.text(ox + 8, 14, "jω", "black", 13, "start");
      g.line(ox, 24, ox, oy - 10, "blue", { strokeWidth: 2.4 }).line(ox, oy + 10, ox, 148, "blue", { strokeWidth: 2.4 });
      g.svg.appendChild(g.rc.arc(ox, oy, 124, 124, -PI / 2, PI / 2, false, { stroke: INK.blue, strokeWidth: 2.4, roughness: .4, seed: 41 }));
      g.svg.appendChild(g.rc.arc(ox, oy, 20, 20, -PI / 2, PI / 2, false, { stroke: INK.red, strokeWidth: 2, roughness: .3, seed: 42 }));
      g.arrow(ox, 60, ox, 44, "blue"); g.arrow(165, 50, 172, 64, "blue"); g.text(186, 40, "R → ∞", "blue", 12, "start");
      px(g, ox, oy, "red"); g.text(ox + 16, oy - 8, "indent ε", "red", 11, "start"); g.text(160, 88 + 46, "encloses RHP", "blue", 12, "start");
      g.text(250, 40, "N = P − Z", "purple", 20, "start", "700"); g.text(250, 70, "N: CCW turns round −1", "black", 13, "start");
      g.text(250, 92, "P: open-loop RHP poles", "black", 13, "start"); g.text(250, 114, "Z: closed-loop RHP poles", "black", 13, "start");
      g.text(250, 144, "stable ⇔ Z = 0", "green", 15, "start", "700"); return g.svg; },
    // ---------------- Ch10 ----------------
    gmpm() { const g = mk(450, 214);
      const G = w => { let n = C(1); n = div(n, C(0, w)); [1, .5].forEach(T => { n = div(n, C(1, w * T)); }); return n; };
      const lw0 = -1, lw1 = 0.8, X = lw => 50 + (lw - lw0) / (lw1 - lw0) * 380;
      const mag = w => 20 * log10(Math.hypot(G(w).re, G(w).im)), ph = w => { const v = G(w); let a = atan2(v.im, v.re) * 180 / PI; if (a > 0) a -= 360; return a; };
      const YM = d => 50 - d * 1.0, YP = a => 104 + (-a - 90) * 0.62;
      g.arrow(50, 50, 438, 50).arrow(50, 96, 50, 4); g.text(44, 54, "0 dB", "black", 11, "end"); g.text(44, 14, "dB", "black", 12, "end");
      g.fn(lw => mag(10 ** lw), lw0, lw1, X, YM, "blue", 80);
      g.arrow(50, YP(-180), 438, YP(-180)).line(50, YP(-90), 50, 210); g.text(44, YP(-180) + 4, "−180°", "black", 11, "end"); g.text(44, YP(-90) + 4, "−90°", "black", 11, "end");
      g.fn(lw => ph(10 ** lw), lw0, lw1, X, YP, "red", 80);
      // crossovers: w_pc = sqrt(1/(1*0.5)) = 1.414 ; w_gc numeric
      let wg = 1; for (let i = 0; i < 60; i++) { wg *= mag(wg) > 0 ? 1.02 : 0.99; } const wp = sqrt(2);
      g.dash(X(log10(wg)), YM(0), X(log10(wg)), YP(ph(wg)), "purple"); g.dash(X(log10(wp)), YM(mag(wp)), X(log10(wp)), YP(-180), "green");
      g.arrow(X(log10(wp)) + 8, YM(0), X(log10(wp)) + 8, YM(mag(wp)), "green"); g.text(X(log10(wp)) + 14, YM(mag(wp) / 2) + 6, "GM", "green", 14, "start", "700");
      g.arrow(X(log10(wg)) - 8, YP(-180), X(log10(wg)) - 8, YP(ph(wg)), "purple"); g.text(X(log10(wg)) - 14, YP(-180) - 6, "PM", "purple", 14, "end", "700");
      g.text(X(log10(wg)) - 2, 66, "ω<tspan font-size='9' dy='3'>gc</tspan>", "purple", 13, "end"); g.text(X(log10(wp)) + 4, YP(-180) + 18, "ω<tspan font-size='9' dy='3'>pc</tspan>", "green", 13, "start");
      g.text(300, 24, "|GH|", "blue", 13, "start"); g.text(330, 206, "∠GH", "red", 13, "start"); return g.svg; },
    // ---------------- Ch11 ----------------
    bodefirst() { const g = mk(450, 196);
      const X = lw => 60 + (lw + 2) * 95, YM = d => 30 - d * 2.4, YP = a => 116 - a * .75;
      g.arrow(60, 30, 440, 30).arrow(60, 96, 60, 6); g.text(52, 34, "0", "black", 12, "end"); g.text(52, 16, "dB", "black", 11, "end");
      g.path([[X(-2), YM(0)], [X(0), YM(0)], [X(1.95), YM(-39)]], "orange", { strokeWidth: 1.8 }); g.fn(lw => -10 * log10(1 + 10 ** (2 * lw)), -2, 1.95, X, YM, "blue");
      g.dot(X(0), YM(-3), "red"); g.text(X(0) + 6, YM(-3) + 16, "−3 dB", "red", 12, "start"); g.text(X(1.25), YM(-22), "−20 dB/dec", "orange", 12, "start");
      g.arrow(60, 116, 440, 116).line(60, 116, 60, 192); g.text(52, 120, "0°", "black", 12, "end"); g.text(52, YP(-90) + 4, "−90°", "black", 11, "end");
      g.fn(lw => -Math.atan(10 ** lw) * 180 / PI, -2, 1.95, X, YP, "red"); g.dash(60, YP(-90), 440, YP(-90), "grey");
      g.dot(X(0), YP(-45), "purple"); g.text(X(0) + 8, YP(-45) - 4, "−45° at ω = 1/T", "purple", 12, "start");
      g.dash(X(0), 30, X(0), 192, "grey"); g.text(X(0), 104, "1/T", "black", 12); g.text(X(-1.5), 70, "1 / (1 + sT)", "blue", 15, "start", "700"); return g.svg; },
    bodequad() { const g = mk(450, 172);
      const X = lw => 50 + (lw + 1) * 180, Y = d => 56 - d * 2.1, M = z => lw => { const u = 10 ** lw; return -10 * log10((1 - u * u) ** 2 + (2 * z * u) ** 2); };
      g.arrow(50, 56, 440, 56).arrow(50, 168, 50, 6); g.text(42, 60, "0 dB", "black", 11, "end");
      g.path([[X(-1), Y(0)], [X(0), Y(0)], [X(1.1), Y(-44)]], "orange", { strokeWidth: 1.6 });
      g.fn(M(.1), -1, 1.1, X, Y, "red", 140); g.fn(M(.3), -1, 1.1, X, Y, "blue", 100); g.fn(M(1), -1, 1.1, X, Y, "green", 80);
      g.text(X(0) + 8, 14, "ζ = 0.1", "red", 12, "start"); g.text(X(0) + 26, 42, "ζ = 0.3", "blue", 12, "start"); g.text(X(-.2), Y(-12), "ζ = 1", "green", 12, "end");
      g.text(X(.75), Y(-22), "−40 dB/dec", "orange", 12, "start"); g.dash(X(0), 10, X(0), 166, "grey"); g.text(X(0), 166, "ω<tspan font-size='10' dy='3'>n</tspan>", "black", 13);
      g.text(80, 130, "error at ω<tspan font-size='9' dy='3'>n</tspan><tspan dy='-3'> = −20 log 2ζ</tspan>", "purple", 12, "start"); return g.svg; },
    // ---------------- Ch12 ----------------
    pidfig() { const g = mk(450, 176);
      g.text(10, 80, "e(t)", "red", 14, "start"); g.line(10, 88, 60, 88).dot(60, 88);
      g.line(60, 88, 60, 32).arrow(60, 32, 100, 32); g.arrow(60, 88, 100, 88); g.line(60, 88, 60, 144).arrow(60, 144, 100, 144);
      box(g, 100, 14, 90, 36, "K<tspan font-size='11' dy='3'>p</tspan>", "blue", 16); box(g, 100, 70, 90, 36, "K<tspan font-size='11' dy='3'>i</tspan><tspan dy='-3'>/s</tspan>", "green", 16); box(g, 100, 126, 90, 36, "K<tspan font-size='11' dy='3'>d</tspan><tspan dy='-3'> s</tspan>", "purple", 16);
      g.line(190, 32, 240, 32).arrow(240, 32, 240, 77); g.arrow(190, 88, 229, 88); g.line(190, 144, 240, 144).arrow(240, 144, 240, 99); sum(g, 240, 88, "", "");
      g.arrow(251, 88, 296, 88); g.text(304, 93, "u(t) → plant", "black", 14, "start");
      g.text(216, 24, "present", "blue", 11).text(214, 78, "past", "green", 11).text(214, 162, "future", "purple", 11); return g.svg; },
    // ---------------- Ch13 ----------------
    leadlagpz() { const g = mk(450, 132);
      const plane = (x0, title, zx, pxx, c) => { const ox = x0 + 180; g.arrow(x0, 64, ox + 20, 64).arrow(ox, 110, ox, 14); px(g, pxx, 64); zo(g, zx, 64, "blue");
        g.text(zx, 86, "−1/T", "blue", 11); g.text(pxx, 50, c, "red", 11); g.text(x0 + 100, 126, title, "purple", 13, "middle", "700"); };
      plane(14, "Lead: zero nearer origin", 160, 70, "−1/αT"); plane(240, "Lag: pole nearer origin", 336, 396, "−1/βT"); return g.svg; },
    leadckt() { const g = mk(450, 150);
      // lead: R1||C series, R2 shunt
      g.line(14, 40, 40, 40).dot(40, 40).line(40, 40, 40, 20).line(40, 40, 40, 64).res(40, 20, 130, 20).cap(40, 64, 130, 64).line(130, 20, 130, 64).dot(130, 40).line(130, 40, 190, 40).res(170, 40, 170, 120).line(14, 120, 190, 120);
      g.text(85, 10, "R<tspan font-size='10' dy='3'>1</tspan>", "blue", 13); g.text(85, 90, "C", "purple", 13); g.text(184, 84, "R<tspan font-size='10' dy='3'>2</tspan>", "blue", 13, "start");
      g.text(100, 144, "Lead: T = R<tspan font-size='10' dy='3'>1</tspan><tspan dy='-3'>C, α = R</tspan><tspan font-size='10' dy='3'>2</tspan><tspan dy='-3'>/(R</tspan><tspan font-size='10' dy='3'>1</tspan><tspan dy='-3'>+R</tspan><tspan font-size='10' dy='3'>2</tspan><tspan dy='-3'>)</tspan>", "red", 12);
      // lag: R1 series, R2 + C shunt
      g.line(244, 40, 260, 40).res(260, 40, 330, 40).line(330, 40, 420, 40).res(380, 40, 380, 84).cap(380, 84, 380, 120).line(244, 120, 420, 120);
      g.text(295, 28, "R<tspan font-size='10' dy='3'>1</tspan>", "blue", 13); g.text(394, 66, "R<tspan font-size='10' dy='3'>2</tspan>", "blue", 13, "start"); g.text(398, 106, "C", "purple", 13, "start");
      g.text(336, 144, "Lag: T = R<tspan font-size='10' dy='3'>2</tspan><tspan dy='-3'>C, β = (R</tspan><tspan font-size='10' dy='3'>1</tspan><tspan dy='-3'>+R</tspan><tspan font-size='10' dy='3'>2</tspan><tspan dy='-3'>)/R</tspan><tspan font-size='10' dy='3'>2</tspan>", "green", 12); return g.svg; },
    // ---------------- Ch14 ----------------
    statediag() { const g = mk(450, 150);
      g.text(10, 52, "u", "red", 15, "start"); g.arrow(20, 60, 50, 60); box(g, 50, 44, 40, 32, "B", "blue", 15); g.arrow(90, 60, 128, 60); sum(g, 140, 60, "", "");
      g.arrow(151, 60, 180, 60); g.text(166, 50, "ẋ", "black", 14); box(g, 180, 44, 50, 32, "∫ , 1/s", "purple", 12);
      g.line(230, 60, 290, 60).dot(270, 60).arrow(290, 60, 300, 60); g.text(256, 50, "x", "black", 15); box(g, 300, 44, 40, 32, "C", "blue", 15); g.arrow(340, 60, 400, 60); g.text(406, 66, "y", "red", 15, "start");
      g.line(270, 60, 270, 120).line(270, 120, 226, 120); box(g, 186, 106, 40, 28, "A", "green", 15); g.line(186, 120, 140, 120).arrow(140, 120, 140, 72);
      g.line(70, 44, 70, 18).line(70, 18, 370, 18).arrow(370, 18, 370, 50); box(g, 200, 6, 36, 22, "D", "orange", 12); g.text(386, 44, "+", "red", 13);
      g.text(320, 112, "ẋ = Ax + Bu", "purple", 13, "start"); g.text(320, 132, "y = Cx + Du", "purple", 13, "start"); return g.svg; },
    // ---------------- Ch15 ----------------
    servo() { const g = mk(450, 170);
      g.text(8, 46, "θ<tspan font-size='10' dy='3'>r</tspan>", "red", 15, "start"); g.arrow(24, 54, 44, 54); box(g, 44, 36, 76, 36, "Synchro TX", "blue", 11);
      g.arrow(120, 54, 140, 54); box(g, 140, 36, 70, 36, "Control T", "blue", 11); g.arrow(210, 54, 228, 54); box(g, 228, 36, 56, 36, "Amp", "green", 13);
      g.arrow(284, 54, 302, 54); box(g, 302, 30, 80, 48, "AC servo", "purple", 12); g.arrow(382, 54, 412, 54); g.text(418, 59, "θ<tspan font-size='10' dy='3'>c</tspan>", "red", 15, "start");
      g.line(398, 54, 398, 128).line(398, 128, 175, 128).arrow(175, 128, 175, 72); g.text(290, 146, "shaft feedback (rotor of CT)", "grey", 12);
      g.text(175, 24, "e = K sin(θ<tspan font-size='10' dy='3'>r</tspan><tspan dy='-3'> − θ</tspan><tspan font-size='10' dy='3'>c</tspan><tspan dy='-3'>)</tspan>", "orange", 13);
      g.text(90, 164, "tacho K<tspan font-size='10' dy='3'>t</tspan><tspan dy='-3'>s → rate feedback</tspan>", "green", 12); return g.svg; }
  });
})();
