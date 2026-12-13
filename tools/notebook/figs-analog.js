// Hand-drawn figures for the Analog Electronics notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, abs = Math.abs, PI = Math.PI, max = Math.max, min = Math.min, sqrt = Math.sqrt;
  const sub = (s, rest = "") => `<tspan font-size='10' dy='3'>${s}</tspan><tspan dy='-3'>${rest}</tspan>`;
  const ov = s => `<tspan text-decoration='overline'>${s}</tspan>`;

  // ---------------- local helpers ----------------
  function head(g, tx, ty, ux, uy, c = "black") { // filled arrow head with tip at (tx,ty) pointing along (ux,uy)
    const L = Math.hypot(ux, uy); ux /= L; uy /= L; const bx = tx - ux * 9, by = ty - uy * 9;
    g.poly([[tx, ty], [bx - uy * 4.5, by + ux * 4.5], [bx + uy * 4.5, by - ux * 4.5]], c, { fill: INK[c] || c, fillStyle: "solid", roughness: .2 }); return g;
  }
  function diode(g, x1, y1, x2, y2, c = "black") { // anode (x1,y1) → cathode (x2,y2)
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, px = -uy, py = ux, mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    const bx = mx - ux * 8, by = my - uy * 8, tx = mx + ux * 8, ty = my + uy * 8;
    g.line(x1, y1, bx, by, c).poly([[bx + px * 9, by + py * 9], [bx - px * 9, by - py * 9], [tx, ty]], c, { strokeWidth: 1.8 });
    g.line(tx + px * 9, ty + py * 9, tx - px * 9, ty - py * 9, c, { strokeWidth: 2.2 }).line(tx, ty, x2, y2, c);
    return { tx, ty, px, py, ux, uy };
  }
  function zener(g, x1, y1, x2, y2, c = "black") {
    const d = diode(g, x1, y1, x2, y2, c);
    g.line(d.tx + d.px * 9, d.ty + d.py * 9, d.tx + d.px * 9 - d.ux * 5, d.ty + d.py * 9 - d.uy * 5, c, { strokeWidth: 2 });
    g.line(d.tx - d.px * 9, d.ty - d.py * 9, d.tx - d.px * 9 + d.ux * 5, d.ty - d.py * 9 + d.uy * 5, c, { strokeWidth: 2 }); return g;
  }
  function gnd(g, x, y, c = "black") { g.line(x - 10, y, x + 10, y, c).line(x - 6, y + 4, x + 6, y + 4, c).line(x - 2, y + 8, x + 2, y + 8, c); return g; }
  function batt(g, x, y1, y2, c = "red") { const m = (y1 + y2) / 2; g.line(x, y1, x, m - 4).line(x - 12, m - 4, x + 12, m - 4, c, { strokeWidth: 2.2 }).line(x - 6, m + 4, x + 6, m + 4, c, { strokeWidth: 2.6 }).line(x, m + 4, x, y2); return g; }
  function rbox(g, x, y, w, h, l1, l2, c = "blue") { g.rect(x, y, w, h, c); g.text(x + w / 2, y + (l2 ? h / 2 - 2 : h / 2 + 5), l1, c, 12.5, "middle", "700"); if (l2) g.text(x + w / 2, y + h / 2 + 13, l2, "grey", 10.5); return g; }
  // op-amp: triangle from x to x+w, centre y. Default − on top.
  function opamp(g, x, y, o = {}) {
    const w = o.w || 70, h = o.h || 34, c = o.c || "blue", pt = !!o.plusTop;
    g.poly([[x, y - h], [x, y + h], [x + w, y]], c, { strokeWidth: 2 });
    const t = y - h * .47, b = y + h * .47;
    g.text(x + 9, t + 5, pt ? "+" : "−", c, 15, "middle", "700").text(x + 9, b + 5, pt ? "−" : "+", c, 15, "middle", "700");
    return { inv: [x, pt ? b : t], non: [x, pt ? t : b], out: [x + w, y], t, b };
  }
  // BJT: bar at x, base lead to the left (m = 1) or right (m = −1). flip = emitter on top.
  function bjt(g, x, y, o = {}) {
    const c = o.c || "black", m = o.m || 1, s = o.flip ? -1 : 1;
    g.line(x, y - 16, x, y + 16, c, { strokeWidth: 3.2 }).line(x - 22 * m, y, x, y, c);
    g.line(x, y - 7 * s, x + 16 * m, y - 20 * s, c).line(x + 16 * m, y - 20 * s, x + 16 * m, y - 34 * s, c);
    g.line(x, y + 7 * s, x + 16 * m, y + 20 * s, c).line(x + 16 * m, y + 20 * s, x + 16 * m, y + 34 * s, c);
    if (!o.pnp) head(g, x + 15 * m, y + 19 * s, 16 * m, 13 * s, c); else head(g, x + 3 * m, y + 9.5 * s, -16 * m, -13 * s, c);
    return { B: [x - 22 * m, y], C: [x + 16 * m, y - 34 * s], E: [x + 16 * m, y + 34 * s] };
  }
  // MOSFET (enhancement by default). p = p-channel arrow; flip = source on top.
  function mos(g, x, y, o = {}) {
    const c = o.c || "black", s = o.flip ? -1 : 1;
    g.line(x - 7, y - 14, x - 7, y + 14, c, { strokeWidth: 2.2 }).line(x - 28, y, x - 7, y, c);
    if (o.dep) g.line(x, y - 17, x, y + 17, c, { strokeWidth: 3 });
    else g.line(x, y - 17, x, y - 8, c, { strokeWidth: 3 }).line(x, y - 4, x, y + 4, c, { strokeWidth: 3 }).line(x, y + 8, x, y + 17, c, { strokeWidth: 3 });
    g.line(x, y - 12 * s, x + 16, y - 12 * s, c).line(x + 16, y - 12 * s, x + 16, y - 34 * s, c);
    g.line(x, y + 12 * s, x + 16, y + 12 * s, c).line(x + 16, y + 12 * s, x + 16, y + 34 * s, c).line(x + 16, y, x + 16, y + 12 * s, c);
    g.line(x + 3, y, x + 16, y, c); if (o.p) head(g, x + 16, y, 1, 0, c); else head(g, x + 2, y, -1, 0, c);
    return { G: [x - 28, y], D: [x + 16, y - 34 * s], S: [x + 16, y + 34 * s] };
  }
  function jfet(g, x, y, o = {}) {
    const c = o.c || "black";
    g.line(x, y - 18, x, y + 18, c, { strokeWidth: 3 }).line(x, y - 12, x + 16, y - 12, c).line(x + 16, y - 12, x + 16, y - 34, c).line(x, y + 12, x + 16, y + 12, c).line(x + 16, y + 12, x + 16, y + 34, c);
    g.line(x - 28, y + 12, x, y + 12, c); if (o.p) head(g, x - 20, y + 12, -1, 0, c); else head(g, x - 1, y + 12, 1, 0, c);
    return { G: [x - 28, y + 12], D: [x + 16, y - 34], S: [x + 16, y + 34] };
  }
  const T = (x0, w, a, b) => t => x0 + (t - a) * w / (b - a);

  NB.add({
    // ---------------- cover ----------------
    acover() { const g = mk(440, 190);
      g.fn(t => sin(t), 0, 4 * PI, t => 10 + t * 4.4, v => 79 - v * 12, "green", 60);
      g.res(70, 79, 130, 79).text(100, 64, "R" + sub("1"), "black", 13);
      opamp(g, 150, 95); g.line(130, 79, 150, 79).dot(140, 79);
      g.line(140, 79, 140, 40).res(140, 40, 240, 40).line(240, 40, 240, 95).text(190, 28, "R" + sub("f"), "black", 13);
      g.line(220, 95, 252, 95).dot(240, 95); g.line(150, 111, 138, 111).line(138, 111, 138, 124); gnd(g, 138, 124);
      g.fn(t => -sin(t), 0, 4 * PI, t => 262 + t * 13.5, v => 95 - v * 48, "red", 100);
      g.text(36, 104, "v" + sub("i"), "green", 14).text(436, 70, "v" + sub("o"), "red", 14, "end");
      g.text(225, 182, "A" + sub("v", " = − R") + sub("f", " / R") + sub("1"), "purple", 15, "middle", "700"); return g.svg; },
    // ---------------- Ch1 ----------------
    pnjunc() { const g = mk(450, 175);
      g.rect(40, 25, 150, 70, "red").rect(250, 25, 150, 70, "blue").rect(190, 25, 60, 70, "purple", { fill: "rgba(122,47,181,.10)", fillStyle: "solid" });
      for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { g.circle(60 + i * 36, 42 + j * 20, 8, "red"); g.dot(272 + i * 36, 42 + j * 20, "blue"); }
      for (let j = 0; j < 3; j++) { g.text(206, 47 + j * 20, "−", "red", 16, "middle", "700"); g.text(234, 47 + j * 20, "+", "blue", 16, "middle", "700"); }
      g.text(115, 116, "p : holes (○) majority", "red", 13).text(325, 116, "n : electrons (●) majority", "blue", 13).text(220, 17, "depletion layer", "purple", 13);
      g.arrow(40, 160, 400, 160, "grey"); g.path([[50, 155], [190, 155]], "orange"); g.curve([[190, 155], [212, 150], [230, 138], [250, 132]], "orange"); g.path([[250, 132], [395, 132]], "orange");
      g.text(222, 172, "barrier V" + sub("0", " ≈ 0.7 V (Si), 0.3 V (Ge)"), "orange", 13); return g.svg; },
    diodeiv() { const g = mk(450, 180);
      g.arrow(35, 105, 440, 105).arrow(230, 175, 230, 10); g.text(438, 122, "V", "black", 14, "end").text(222, 18, "I", "black", 14, "end");
      g.curve([[230, 105], [290, 103], [316, 98], [330, 80], [338, 50], [343, 15]], "blue"); g.dash(316, 112, 316, 92, "orange"); g.text(316, 126, "V" + sub("γ"), "orange", 14);
      g.path([[230, 105], [100, 110]], "red"); g.path([[100, 110], [93, 120], [90, 172]], "red"); g.text(165, 130, "I" + sub("s", " (nA–µA)"), "red", 12.5);
      g.text(82, 160, "V" + sub("BR"), "red", 13, "end").text(70, 96, "breakdown", "red", 12.5);
      g.text(340, 150, "forward: I = I" + sub("s", "(e") + "<tspan font-size='10' dy='-6'>V/ηV</tspan><tspan font-size='8' dy='2'>T</tspan><tspan dy='4'> − 1)</tspan>", "blue", 13);
      g.text(380, 40, "Si 0.7 V", "blue", 12.5).text(380, 58, "Ge 0.3 V", "blue", 12.5); return g.svg; },
    diodemodels() { const g = mk(450, 150);
      const one = (x0, title, pts, note) => { g.arrow(x0, 105, x0 + 135, 105, "grey").arrow(x0 + 40, 128, x0 + 40, 15, "grey"); g.path(pts, "red", { strokeWidth: 2.6 }); g.text(x0 + 67, 128, title, "blue", 12.5, "middle", "700"); g.text(x0 + 67, 144, note, "grey", 11); };
      one(10, "ideal", [[10, 105], [50, 105], [50, 20]], "ON = short, OFF = open");
      one(160, "constant-drop (CVD)", [[160, 105], [230, 105], [230, 20]], "switch + V" + sub("γ"));
      g.text(230, 117, "V" + sub("γ"), "orange", 12);
      one(310, "piecewise linear", [[310, 105], [380, 105], [430, 25]], "V" + sub("γ", " + r") + sub("d"));
      g.text(420, 60, "slope 1/r" + sub("d"), "orange", 11.5, "end"); return g.svg; },
    // ---------------- Ch2 ----------------
    hwr() { const g = mk(450, 185);
      g.vsrc(35, 40, 140); g.text(10, 95, "v" + sub("s"), "red", 14, "start");
      g.line(35, 40, 60, 40); diode(g, 60, 40, 125, 40); g.line(125, 40, 155, 40).res(155, 40, 155, 140).line(155, 140, 35, 140); g.text(167, 95, "R" + sub("L"), "black", 13, "start").text(92, 24, "D", "black", 13);
      const X = T(195, 236, 0, 4 * PI), Y = v => 95 - v * 60;
      g.arrow(190, 95, 442, 95).arrow(195, 170, 195, 15); g.fn(sin, 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1.1 });
      [0, 2 * PI].forEach(o => { g.fn(sin, o, o + PI, X, Y, "red", 40, { strokeWidth: 2.6 }); g.line(X(o + PI), 95, X(o + 2 * PI), 95, "red", { strokeWidth: 2.6 }); });
      g.dash(195, 95 - 60 / PI, 432, 95 - 60 / PI, "orange"); g.text(284, 70, "V" + sub("dc", " = V") + sub("m", "/π"), "orange", 12);
      g.text(310, 178, "PIV = V" + sub("m", " · ripple at f"), "purple", 13); return g.svg; },
    fwr() { const g = mk(450, 200);
      const Tn = [110, 35], L = [55, 92], R = [165, 92], B = [110, 150];
      diode(g, Tn[0], Tn[1], R[0], R[1]); diode(g, B[0], B[1], R[0], R[1]); diode(g, L[0], L[1], Tn[0], Tn[1]); diode(g, L[0], L[1], B[0], B[1]);
      g.line(110, 35, 110, 14).text(122, 19, "~ ac", "red", 13, "start").line(110, 150, 110, 168).text(122, 170, "~", "red", 14, "start");
      g.line(165, 92, 215, 92).res(215, 92, 215, 185).line(215, 185, 25, 185).line(25, 185, 25, 92).line(25, 92, 55, 92); g.dot(165, 92).dot(55, 92);
      g.text(175, 84, "+", "red", 15).text(42, 84, "−", "blue", 15).text(227, 142, "R" + sub("L"), "black", 13, "start").text(150, 60, "D" + sub("1"), "grey", 11).text(150, 132, "D" + sub("2"), "grey", 11);
      const X = T(255, 180, 0, 4 * PI), Y = v => 125 - v * 75;
      g.arrow(250, 125, 444, 125).arrow(255, 192, 255, 30); g.fn(sin, 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 }); g.fn(t => abs(sin(t)), 0, 4 * PI, X, Y, "red", 140, { strokeWidth: 2.6 });
      g.dash(255, 125 - 150 / PI, 438, 125 - 150 / PI, "orange"); g.text(345, 196, "V" + sub("dc", " = 2V") + sub("m", "/π · ripple at 2f"), "purple", 12.5); return g.svg; },
    cfilter() { const g = mk(450, 160);
      g.arrow(35, 140, 442, 140).arrow(40, 150, 40, 18); g.text(440, 156, "t", "black", 13, "end");
      const X = T(40, 385, 0, 3.2 * PI), Y = v => 140 - v * 105; const pts = [], raw = []; let vc = 0;
      for (let i = 0; i <= 400; i++) { const t = 3.2 * PI * i / 400, v = abs(sin(t)); vc = max(v, vc * exp(-(3.2 * PI / 400) / 6)); pts.push([X(t), Y(vc)]); raw.push([X(t), Y(v)]); }
      g.path(raw, "grey", { strokeWidth: 1, roughness: .3 }); g.path(pts, "red", { strokeWidth: 2.4, roughness: .3 });
      g.dash(40, 35, 430, 35, "grey"); g.dash(40, 35 + 105 * .41, 430, 35 + 105 * .41, "grey");
      g.arrow(395, 58, 395, 37, "purple").arrow(395, 55, 395, 77, "purple"); g.text(402, 62, "V" + sub("r"), "purple", 13, "start");
      g.text(220, 125, "C charges at the peaks, discharges into R" + sub("L") + " in between", "blue", 12.5); return g.svg; },
    clipper() { const g = mk(450, 172);
      g.vsrc(28, 35, 135); g.text(2, 90, "v" + sub("i"), "red", 14, "start");
      g.line(28, 35, 45, 35).res(45, 35, 105, 35).line(105, 35, 142, 35).text(75, 22, "R", "black", 13); g.dot(115, 35);
      diode(g, 115, 35, 115, 80); batt(g, 115, 80, 128); g.line(115, 128, 115, 135).line(115, 135, 28, 135).line(115, 135, 142, 135);
      g.text(132, 108, "V" + sub("R"), "red", 12, "start").text(150, 88, "v" + sub("o"), "blue", 14, "start");
      const X = T(185, 135, 0, 2 * PI); g.arrow(180, 95, 332, 95).arrow(185, 160, 185, 20); g.fn(sin, 0, 2 * PI, X, v => 95 - v * 50, "grey", 60, { strokeWidth: 1 });
      g.fn(t => min(sin(t), .5), 0, 2 * PI, X, v => 95 - v * 50, "red", 80); g.dash(185, 70, 325, 70, "orange"); g.text(300, 63, "V" + sub("R"), "orange", 12);
      g.text(258, 170, "clips above V" + sub("R"), "blue", 12.5);
      g.arrow(345, 95, 445, 95, "grey").arrow(390, 160, 390, 20, "grey"); g.path([[352, 133], [415, 70], [442, 70]], "red"); g.text(440, 112, "v" + sub("i"), "black", 12, "end").text(382, 28, "v" + sub("o"), "black", 12, "end");
      g.text(395, 170, "transfer char.", "blue", 12.5); return g.svg; },
    clamper() { const g = mk(450, 170);
      g.vsrc(28, 40, 130); g.text(2, 90, "v" + sub("i"), "red", 14, "start");
      g.line(28, 40, 45, 40).cap(45, 40, 105, 40).line(105, 40, 140, 40).text(75, 25, "C", "black", 13);
      diode(g, 105, 130, 105, 40); g.line(105, 130, 28, 130).line(105, 130, 140, 130); g.dot(105, 40); g.text(120, 92, "D", "black", 13, "start").text(148, 88, "v" + sub("o"), "blue", 14, "start");
      const X = T(185, 250, 0, 4 * PI), Y = v => 110 - v * 38; g.arrow(180, 110, 444, 110).arrow(185, 165, 185, 12);
      g.fn(sin, 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 }); g.fn(t => sin(t) + 1, 0, 4 * PI, X, Y, "red", 120);
      g.dash(185, 34, 438, 34, "orange"); g.text(438, 28, "2V" + sub("m"), "orange", 12.5, "end");
      g.text(310, 166, "positive clamper: adds +V" + sub("m", " (dc restorer)"), "blue", 12.5); return g.svg; },
    doubler() { const g = mk(450, 150);
      g.vsrc(30, 35, 125); g.text(40, 145, "V" + sub("m", " sin ωt"), "red", 11.5);
      g.line(30, 35, 50, 35).cap(50, 35, 120, 35).text(85, 20, "C" + sub("1", " → V") + sub("m"), "blue", 12.5);
      diode(g, 120, 125, 120, 35); g.text(132, 85, "D" + sub("1"), "black", 12, "start"); g.dot(120, 35);
      g.line(120, 35, 150, 35); diode(g, 150, 35, 215, 35); g.text(182, 20, "D" + sub("2"), "black", 12);
      g.line(215, 35, 245, 35).cap(245, 35, 245, 125).line(245, 125, 30, 125).line(245, 35, 275, 35).line(245, 125, 275, 125);
      g.text(258, 85, "C" + sub("2", " → 2V") + sub("m"), "blue", 12.5, "start");
      g.text(392, 40, "V" + sub("o", " = 2V") + sub("m"), "red", 15, "middle", "700").text(392, 64, "tripler 3V" + sub("m"), "black", 12).text(392, 82, "quadrupler 4V" + sub("m"), "black", 12).text(392, 104, "PIV each = 2V" + sub("m"), "purple", 12); return g.svg; },
    // ---------------- Ch3 ----------------
    zener() { const g = mk(450, 178);
      g.arrow(15, 80, 225, 80).arrow(150, 170, 150, 12); g.text(222, 96, "V", "black", 13, "end").text(142, 20, "I", "black", 13, "end");
      g.curve([[150, 80], [180, 78], [193, 66], [199, 25]], "blue"); g.path([[150, 80], [70, 83]], "red"); g.path([[70, 83], [64, 96], [62, 165]], "red");
      g.dash(25, 96, 150, 96, "grey").dash(25, 158, 150, 158, "grey"); g.text(84, 110, "I" + sub("Z(min)", " (knee)"), "grey", 11, "start").text(84, 153, "I" + sub("Z(max)"), "grey", 11, "start");
      g.text(72, 74, "−V" + sub("Z"), "red", 13);
      g.vsrc(268, 40, 140); g.text(268, 160, "V" + sub("s"), "red", 13);
      g.line(268, 40, 285, 40).res(285, 40, 345, 40).text(315, 26, "R", "black", 13).line(345, 40, 420, 40); g.dot(360, 40).dot(420, 40);
      zener(g, 360, 140, 360, 40); g.res(420, 40, 420, 140).line(420, 140, 268, 140); g.dot(360, 140).dot(420, 140);
      g.arrow(298, 54, 330, 54, "orange").text(314, 70, "I", "orange", 12).text(374, 98, "I" + sub("Z"), "orange", 12, "start").text(432, 98, "R" + sub("L"), "black", 12, "start");
      g.text(350, 172, "I = I" + sub("Z", " + I") + sub("L"), "purple", 13); return g.svg; },
    seriesreg() { const g = mk(450, 190);
      g.line(20, 40, 216, 40).text(20, 32, "V" + sub("in", " (unregulated)"), "red", 12.5, "start"); g.dot(120, 40);
      const q = bjt(g, 200, 90); g.line(216, 56, 216, 40); g.res(120, 40, 120, 90).line(120, 90, 178, 90).dot(120, 90).text(108, 66, "R", "black", 12, "end");
      zener(g, 120, 175, 120, 90); g.text(106, 138, "V" + sub("Z"), "red", 12, "end");
      g.line(216, 124, 300, 124).res(300, 124, 300, 175).line(20, 175, 300, 175).dot(300, 124); g.text(312, 155, "R" + sub("L"), "black", 12, "start");
      g.text(240, 118, "V" + sub("o"), "blue", 13).text(235, 84, "pass transistor", "purple", 11.5, "start");
      g.text(385, 60, "V" + sub("o", " = V") + sub("Z", " − V") + sub("BE"), "blue", 14).text(385, 88, "series element", "black", 12).text(385, 106, "carries full I" + sub("L"), "black", 12); return g.svg; },
    // ---------------- Ch4 ----------------
    bjtsym() { const g = mk(450, 160);
      bjt(g, 80, 78); g.text(80, 150, "npn", "blue", 14, "middle", "700");
      g.arrow(34, 66, 54, 66, "red").text(38, 60, "I" + sub("B"), "red", 12); g.arrow(110, 30, 110, 48, "red").text(118, 36, "I" + sub("C"), "red", 12, "start"); g.arrow(110, 108, 110, 128, "red").text(118, 126, "I" + sub("E"), "red", 12, "start");
      g.text(96, 40, "C", "grey", 11, "end").text(52, 90, "B", "grey", 11).text(90, 112, "E", "grey", 11, "end");
      bjt(g, 230, 78, { pnp: true }); g.text(230, 150, "pnp", "blue", 14, "middle", "700");
      g.arrow(205, 66, 185, 66, "red").text(190, 60, "I" + sub("B"), "red", 12); g.arrow(260, 48, 260, 30, "red").arrow(260, 128, 260, 108, "red");
      g.rect(300, 45, 40, 55, "red", { fill: "rgba(214,58,47,.25)", fillStyle: "solid" }).rect(340, 45, 14, 55, "green", { fill: "rgba(19,134,111,.25)", fillStyle: "solid" }).rect(354, 45, 80, 55, "blue", { fill: "rgba(29,61,143,.12)", fillStyle: "solid" });
      g.text(320, 78, "E", "red", 15, "middle", "700").text(347, 78, "B", "green", 13, "middle", "700").text(394, 78, "C", "blue", 15, "middle", "700");
      g.text(320, 118, "heavy", "red", 11).text(347, 132, "light, thinnest", "green", 11).text(398, 118, "moderate, widest", "blue", 11);
      g.text(367, 36, "doping & width", "purple", 12.5, "middle", "700"); return g.svg; },
    bjtout() { const g = mk(450, 195);
      const O = [150, 165], sx = 22, sy = 13, VA = 6, ic = (k, v) => .6 * k * (1 + v / VA) * (1 - exp(-v / .35));
      g.arrow(12, 165, 442, 165).arrow(150, 178, 150, 18); g.text(440, 182, "V" + sub("CE"), "black", 13, "end").text(142, 26, "I" + sub("C"), "black", 13, "end");
      g.rect(151, 30, 9, 133, "orange", { fill: "rgba(224,123,0,.18)", fillStyle: "solid", strokeWidth: .6 });
      for (let k = 1; k <= 5; k++) { g.fn(v => ic(k, v), 0, 12, v => 150 + v * sx, i => 165 - i * sy, "blue", 60, { strokeWidth: 1.9 }); g.dash(150 - VA * sx, 165, 150, 165 - .6 * k * sy, "grey"); g.text(150 + 12 * sx + 4, 165 - ic(k, 12) * sy + 4, "I" + sub("B" + k), "blue", 10.5, "start"); }
      g.text(150 - VA * sx, 182, "−V" + sub("A", " (Early)"), "grey", 11.5);
      g.line(150, 61, 392, 165, "red"); g.dot(271, 113, "red"); g.text(279, 105, "Q", "red", 14, "start", "700");
      g.text(392, 160, "V" + sub("CC"), "red", 11.5).text(160, 56, "V" + sub("CC", "/R") + sub("C"), "red", 11.5, "start");
      g.text(166, 40, "saturation", "orange", 11.5, "start").text(300, 158, "cut-off (I" + sub("B", " = 0)"), "grey", 11).text(330, 120, "active", "green", 13, "middle", "700"); return g.svg; },
    biasckts() { const g = mk(450, 222);
      const panel = (ox, kind, title) => {
        g.line(ox + 14, 18, ox + 102, 18).text(ox + 104, 14, "V" + sub("CC"), "red", 10.5, "end");
        const q = bjt(g, ox + 62, 110); g.res(ox + 78, 18, ox + 78, 76); g.text(ox + 90, 50, "R" + sub("C"), "black", 10.5, "start");
        if (kind === "cf") { g.line(ox + 78, 76, ox + 28, 76).dot(ox + 78, 76).res(ox + 28, 76, ox + 28, 110); }
        else g.res(ox + 28, 18, ox + 28, 110);
        g.line(ox + 28, 110, ox + 40, 110); g.text(ox + 19, 66, "R" + sub(kind === "vd" ? "1" : "B"), "black", 10.5, "end");
        if (kind === "vd") { g.dot(ox + 28, 110).res(ox + 28, 110, ox + 28, 186); gnd(g, ox + 28, 186); g.text(ox + 19, 150, "R" + sub("2"), "black", 10.5, "end"); }
        if (kind === "eb" || kind === "vd") { g.res(ox + 78, 144, ox + 78, 186); gnd(g, ox + 78, 186); g.text(ox + 90, 168, "R" + sub("E"), "black", 10.5, "start"); }
        else { g.line(ox + 78, 144, ox + 78, 170); gnd(g, ox + 78, 170); }
        g.text(ox + 58, 214, title, "blue", 11.5, "middle", "700");
      };
      panel(0, "fixed", "fixed bias"); panel(112, "cf", "collector feedback"); panel(224, "eb", "emitter bias"); panel(336, "vd", "voltage divider"); return g.svg; },
    // ---------------- Ch6 ----------------
    mirror() { const g = mk(450, 190);
      g.line(110, 18, 290, 18).text(112, 12, "V" + sub("CC"), "red", 11.5, "start");
      const q1 = bjt(g, 150, 110, { m: -1 }), q2 = bjt(g, 250, 110);
      g.line(172, 110, 228, 110); g.res(134, 18, 134, 76).text(124, 50, "R", "black", 12, "end"); g.line(134, 76, 200, 76).line(200, 76, 200, 110).dot(134, 76).dot(200, 110);
      g.line(134, 144, 134, 168).line(266, 144, 266, 168).line(134, 168, 266, 168); gnd(g, 200, 168);
      g.line(266, 76, 266, 40); g.arrow(276, 40, 276, 68, "orange").text(284, 52, "I" + sub("o"), "orange", 13, "start");
      g.arrow(146, 26, 146, 52, "orange").text(154, 30, "I" + sub("ref"), "orange", 12, "start");
      g.text(110, 130, "Q" + sub("1"), "black", 12).text(290, 130, "Q" + sub("2"), "black", 12, "start").text(200, 186, "matched pair, same V" + sub("BE"), "grey", 11.5);
      g.text(380, 80, "I" + sub("o", " = I") + sub("ref") + " / (1 + 2/β)", "blue", 13).text(380, 106, "I" + sub("ref", " = (V") + sub("CC", " − V") + sub("BE", ")/R"), "blue", 12.5); return g.svg; },
    // ---------------- Ch7 ----------------
    hmodel() { const g = mk(450, 150);
      g.line(20, 40, 35, 40).res(35, 40, 105, 40).line(105, 40, 130, 40).text(70, 26, "h" + sub("i"), "black", 13);
      g.vsrc(130, 40, 120); g.text(150, 84, "h" + sub("r", "v") + sub("2"), "red", 12.5, "start"); g.line(130, 120, 20, 120);
      g.isrc(275, 40, 120); g.text(252, 84, "h" + sub("f", "i") + sub("1"), "red", 12.5, "end"); g.line(275, 40, 410, 40).line(275, 120, 410, 120);
      g.res(345, 40, 345, 120).text(357, 84, "1/h" + sub("o"), "black", 12.5, "start"); g.dot(345, 40).dot(345, 120);
      g.arrow(24, 30, 50, 30, "blue").text(14, 30, "i" + sub("1"), "blue", 12, "end").arrow(405, 30, 380, 30, "blue").text(415, 30, "i" + sub("2"), "blue", 12, "start");
      g.text(12, 84, "v" + sub("1"), "purple", 13, "start").text(420, 84, "v" + sub("2"), "purple", 13, "start");
      g.text(225, 145, "v" + sub("1", " = h") + sub("i", "i") + sub("1", " + h") + sub("r", "v") + sub("2", "      i") + sub("2", " = h") + sub("f", "i") + sub("1", " + h") + sub("o", "v") + sub("2"), "blue", 12.5); return g.svg; },
    hybridpi() { const g = mk(450, 165);
      g.line(20, 45, 95, 45).text(18, 38, "B", "black", 13, "start").dot(95, 45).text(95, 33, "B′", "grey", 11);
      g.res(95, 45, 95, 135).text(83, 92, "r" + sub("π"), "black", 13, "end");
      g.line(95, 45, 150, 45).cap(150, 45, 150, 135).text(162, 92, "C" + sub("π"), "black", 12.5, "start");
      g.cap(150, 45, 255, 45).text(203, 30, "C" + sub("µ"), "black", 12.5);
      g.isrc(255, 45, 135); g.text(270, 96, "g" + sub("m", "v") + sub("π"), "red", 13, "start");
      g.line(255, 45, 415, 45).res(340, 45, 340, 135).text(352, 92, "r" + sub("o"), "black", 12.5, "start"); g.dot(340, 45).dot(340, 135).dot(255, 45);
      g.line(20, 135, 415, 135).text(415, 38, "C", "black", 13, "end").text(415, 152, "E", "black", 13, "end");
      g.text(60, 160, "g" + sub("m", " = I") + sub("C", "/V") + sub("T", "   r") + sub("π", " = β/g") + sub("m", "   r") + sub("o", " = V") + sub("A", "/I") + sub("C"), "blue", 12.5, "start"); return g.svg; },
    freqresp() { const g = mk(450, 160);
      g.arrow(35, 140, 442, 140).arrow(40, 150, 40, 15); g.text(440, 156, "f (log)", "black", 12.5, "end").text(48, 20, "gain (dB)", "black", 12.5, "start");
      g.curve([[52, 138], [92, 96], [128, 54], [160, 45], [312, 45], [346, 54], [384, 96], [428, 138]], "blue");
      g.dash(40, 58, 432, 58, "orange"); g.text(430, 54, "−3 dB (0.707)", "orange", 11, "end");
      g.dash(124, 58, 124, 140, "grey").dash(350, 58, 350, 140, "grey"); g.text(124, 154, "f" + sub("L"), "red", 13).text(350, 154, "f" + sub("H"), "red", 13);
      g.arrow(237, 110, 128, 110, "purple").arrow(237, 110, 346, 110, "purple"); g.text(237, 104, "BW = f" + sub("H", " − f") + sub("L"), "purple", 12.5);
      g.text(237, 36, "A" + sub("mid", " (all C ignored)"), "blue", 12); g.text(90, 74, "coupling &amp;", "grey", 10.5).text(90, 86, "bypass C", "grey", 10.5).text(395, 74, "junction &amp;", "grey", 10.5).text(395, 86, "stray C", "grey", 10.5); return g.svg; },
    // ---------------- Ch8–9 ----------------
    fetsym() { const g = mk(450, 140);
      const lab = (p, x, y) => { g.text(p.D[0] + 5, p.D[1] + 8, "D", "grey", 10.5, "start").text(p.S[0] + 5, p.S[1], "S", "grey", 10.5, "start").text(p.G[0] - 2, p.G[1] + 4, "G", "grey", 10.5, "end"); };
      lab(jfet(g, 70, 65), 70); g.text(75, 130, "n-JFET", "blue", 12.5, "middle", "700");
      lab(jfet(g, 180, 65, { p: true })); g.text(185, 130, "p-JFET", "blue", 12.5, "middle", "700");
      lab(mos(g, 290, 65)); g.text(292, 130, "n E-MOSFET", "blue", 12.5, "middle", "700");
      lab(mos(g, 400, 65, { dep: true })); g.text(402, 130, "n D-MOSFET", "blue", 12.5, "middle", "700"); return g.svg; },
    jfetchar() { const g = mk(450, 200);
      g.arrow(20, 160, 215, 160).arrow(200, 172, 200, 22); g.text(22, 150, "−V" + sub("GS"), "black", 12.5, "start").text(192, 28, "I" + sub("D"), "black", 12.5, "end");
      g.fn(v => (1 + v / 4) ** 2, -4, 0, v => 200 + v * 40, i => 160 - i * 115, "blue"); g.dot(200, 45, "red").dot(40, 160, "red");
      g.text(192, 42, "I" + sub("DSS"), "red", 12, "end").text(40, 178, "V" + sub("P"), "red", 12).text(110, 196, "transfer: I" + sub("D", " = I") + sub("DSS", "(1 − V") + sub("GS", "/V") + sub("P", ")²"), "purple", 11.5);
      g.arrow(245, 160, 442, 160).arrow(250, 172, 250, 22); g.text(440, 176, "V" + sub("DS"), "black", 12.5, "end").text(242, 28, "I" + sub("D"), "black", 12.5, "end");
      [0, -1, -2, -3].forEach(v => { const Is = (1 + v / 4) ** 2, vs = v + 4; g.fn(V => V < vs ? Is * (2 * V / vs - (V / vs) ** 2) : Is, 0, 12, V => 250 + V * 15, i => 160 - i * 115, "blue", 70, { strokeWidth: 1.8 }); g.text(434, 160 - Is * 115 - 4, "V" + sub("GS", " = " + v), "blue", 10, "end"); });
      g.fn(v => (1 + v / 4) ** 2, -4, 0, v => 250 + (v + 4) * 15, i => 160 - i * 115, "orange", 30, { strokeWidth: 1.2, strokeLineDash: [5, 5] });
      g.text(330, 18, "pinch-off: V" + sub("DS", " = V") + sub("GS", " − V") + sub("P"), "orange", 11); return g.svg; },
    mosfetchar() { const g = mk(450, 188);
      g.arrow(20, 160, 232, 160).arrow(130, 172, 130, 22); g.text(230, 176, "V" + sub("GS"), "black", 12.5, "end").text(122, 28, "I" + sub("D"), "black", 12.5, "end");
      g.fn(v => .16 * (v - 1.5) ** 2, 1.5, 4, v => 130 + v * 22, i => 160 - i * 115, "red"); g.text(204, 142, "E-MOS", "red", 11.5, "start"); g.dot(163, 160, "red"); g.text(163, 176, "V" + sub("T"), "red", 11.5);
      g.fn(v => .45 * (1 + v / 3) ** 2, -3, 1.6, v => 130 + v * 22, i => 160 - i * 115, "blue"); g.text(56, 120, "D-MOS", "blue", 11.5); g.text(64, 176, "−V" + sub("P"), "blue", 11.5);
      g.text(130, 12, "depletion ← | → enhancement", "grey", 10, "middle");
      g.arrow(245, 160, 442, 160).arrow(250, 172, 250, 22); g.text(440, 176, "V" + sub("DS"), "black", 12.5, "end");
      [1, 2, 3, 4].forEach(k => { const vs = k * 1.6, Is = .07 * k * k; g.fn(V => V < vs ? Is * (2 * V / vs - (V / vs) ** 2) : Is * (1 + .02 * (V - vs)), 0, 12, V => 250 + V * 15, i => 160 - i * 115, "blue", 70, { strokeWidth: 1.8 }); });
      g.fn(k => .07 * k * k, 0, 4.1, k => 250 + k * 1.6 * 15, i => 160 - i * 115, "orange", 30, { strokeWidth: 1.2, strokeLineDash: [5, 5] });
      g.text(262, 70, "triode", "green", 11.5, "start").text(390, 100, "saturation", "purple", 12).text(262, 14, "edge: V" + sub("DS", " = V") + sub("GS", " − V") + sub("T"), "orange", 11, "start"); return g.svg; },
    cmos() { const g = mk(450, 195);
      const p = mos(g, 120, 62, { p: true, flip: true }), n = mos(g, 120, 140);
      g.line(136, 96, 136, 106).line(136, 101, 195, 101).dot(136, 101).text(200, 105, "v" + sub("o"), "blue", 13, "start");
      g.line(92, 62, 92, 140).line(40, 101, 92, 101).dot(92, 101).text(36, 105, "v" + sub("i"), "red", 13, "end");
      g.line(136, 28, 136, 14).text(146, 18, "V" + sub("DD"), "red", 12, "start"); gnd(g, 136, 174);
      g.text(165, 62, "PMOS", "purple", 11.5, "start").text(165, 145, "NMOS", "purple", 11.5, "start");
      const X = v => 250 + v * 18, Y = v => 175 - v * 13.5; g.arrow(245, 175, 442, 175).arrow(250, 185, 250, 25);
      g.text(440, 191, "v" + sub("i"), "black", 12, "end").text(242, 32, "v" + sub("o"), "black", 12, "end");
      g.fn(v => 10 / (1 + exp((v - 5) * 2.2)), 0, 10, X, Y, "red", 80); g.dash(X(5), 175, X(5), Y(10), "grey"); g.text(X(5), 191, "V" + sub("DD", "/2"), "grey", 11);
      g.text(X(10), Y(10) - 6, "V" + sub("DD"), "grey", 11, "end");
      [[1, 9.4, "1"], [3.6, 9.2, "2"], [5.6, 5, "3"], [6.6, 1.2, "4"], [9, .8, "5"]].forEach(([a, b, s]) => g.text(X(a), Y(b) - 6, s, "purple", 12, "middle", "700"));
      g.text(395, 50, "3: both ON (saturation)", "purple", 10.5).text(395, 64, "→ high-gain region", "purple", 10.5); return g.svg; },
    // ---------------- Ch10 ----------------
    darlington() { const g = mk(450, 200);
      bjt(g, 80, 70); const q2 = bjt(g, 118, 120); g.line(96, 104, 96, 120); g.line(96, 36, 134, 36).line(134, 86, 134, 36).line(115, 36, 115, 16).dot(115, 36);
      g.text(52, 66, "B", "grey", 11, "end").text(126, 18, "C", "grey", 11, "start").text(146, 152, "E", "grey", 11, "start");
      g.text(66, 100, "Q" + sub("1"), "black", 11, "end").text(150, 122, "Q" + sub("2"), "black", 11, "start");
      g.text(110, 182, "Darlington: β ≈ β" + sub("1", "β") + sub("2"), "blue", 12.5, "middle", "700").text(110, 197, "V" + sub("BE", " ≈ 1.4 V, R") + sub("i", " very high"), "grey", 10.5);
      g.line(336, 8, 380, 8).text(384, 12, "V" + sub("CC"), "red", 11, "start"); g.res(336, 8, 336, 46).line(336, 46, 395, 46).dot(336, 46).text(400, 50, "v" + sub("o"), "blue", 12.5, "start");
      bjt(g, 320, 80); bjt(g, 320, 148); g.line(298, 80, 272, 80).text(268, 84, "V" + sub("B", " (ac gnd)"), "grey", 10.5, "end");
      g.line(298, 148, 272, 148).text(268, 152, "v" + sub("i"), "red", 12.5, "end"); gnd(g, 336, 182);
      g.text(352, 84, "CB", "purple", 12, "start", "700").text(352, 152, "CE", "purple", 12, "start", "700").text(348, 30, "R" + sub("L"), "black", 11, "start");
      g.text(260, 30, "cascode", "blue", 12.5, "middle", "700"); return g.svg; },
    // ---------------- Ch11 ----------------
    fbblock() { const g = mk(450, 140);
      g.arrow(15, 55, 70, 55).text(20, 47, "X" + sub("s"), "red", 13, "start"); g.circle(85, 55, 30, "black"); g.text(85, 61, "Σ", "black", 16, "middle", "700");
      g.text(64, 46, "+", "red", 14).text(96, 84, "−", "red", 16);
      g.arrow(100, 55, 150, 55).text(125, 47, "X" + sub("i"), "blue", 12.5); rbox(g, 145, 35, 92, 40, "A", "basic amplifier");
      g.arrow(237, 55, 325, 55).dot(300, 55).text(325, 47, "X" + sub("o"), "red", 13, "end");
      g.line(300, 55, 300, 110).arrow(300, 110, 250, 110); rbox(g, 150, 92, 100, 36, "β", "feedback network"); g.line(150, 110, 85, 110).arrow(85, 110, 85, 71);
      g.text(78, 100, "X" + sub("f"), "blue", 12.5, "end");
      g.text(388, 88, "A" + sub("f", " = A / (1 + Aβ)"), "purple", 13.5, "middle", "700").text(388, 110, "loop gain = Aβ", "black", 12).text(388, 128, "X" + sub("i", " = X") + sub("s", " − X") + sub("f"), "black", 12); return g.svg; },
    // ---------------- Ch12 ----------------
    classes() { const g = mk(450, 155);
      const one = (ox, title, f, eff) => { const X = T(ox + 12, 92, 0, 2 * PI), Y = v => 100 - v * 75; g.arrow(ox + 8, 100, ox + 108, 100, "grey").arrow(ox + 12, 108, ox + 12, 15, "grey");
        g.fn(f, 0, 2 * PI, X, Y, "red", 80); g.text(ox + 60, 122, title, "blue", 12, "middle", "700"); g.text(ox + 60, 140, eff, "purple", 11); };
      one(0, "A · 360°", t => .5 + .38 * sin(t), "η ≤ 25 % (50 % tr.)"); one(112, "B · 180°", t => max(.85 * sin(t), 0), "η ≤ 78.5 %");
      one(224, "AB · 180–360°", t => max(.7 * sin(t) + .15, 0), "50 – 78.5 %"); one(336, "C · < 180°", t => max(2.2 * (sin(t) - .62), 0), "η > 90 %");
      g.text(225, 12, "collector current i" + sub("C") + " for a sine input", "grey", 11); return g.svg; },
    pushpull() { const g = mk(450, 200);
      bjt(g, 100, 70); bjt(g, 100, 150, { pnp: true, flip: true }); g.line(116, 36, 116, 18).text(126, 20, "+V" + sub("CC"), "red", 11.5, "start"); g.line(116, 184, 116, 194).text(126, 196, "−V" + sub("CC"), "red", 11.5, "start");
      g.line(116, 104, 116, 116).line(116, 110, 212, 110).dot(116, 110).res(212, 110, 212, 170); gnd(g, 212, 170); g.text(224, 142, "R" + sub("L"), "black", 11.5, "start");
      g.line(78, 70, 58, 70).line(58, 70, 58, 150).line(58, 150, 78, 150).line(20, 110, 58, 110).dot(58, 110).text(16, 104, "v" + sub("i"), "red", 12.5, "start");
      g.text(128, 74, "npn: + half", "blue", 10.5, "start").text(128, 152, "pnp: − half", "blue", 10.5, "start");
      const X = T(250, 185, 0, 2 * PI), Y = v => 105 - v * 62; g.arrow(245, 105, 442, 105).arrow(250, 175, 250, 30);
      g.fn(sin, 0, 2 * PI, X, Y, "grey", 70, { strokeWidth: 1 }); g.fn(t => { const s = sin(t); return Math.sign(s) * max(abs(s) - .22, 0); }, 0, 2 * PI, X, Y, "red", 120);
      g.circle(X(PI), 105, 26, "orange"); g.text(345, 176, "dead zone ±0.7 V (circled)", "orange", 11.5); g.text(345, 194, "crossover distortion (class B)", "purple", 12); return g.svg; },
    // ---------------- Ch13 ----------------
    diffamp() { const g = mk(450, 212);
      g.line(140, 15, 300, 15).text(220, 11, "+V" + sub("CC"), "red", 11.5);
      bjt(g, 140, 110); bjt(g, 300, 110, { m: -1 }); g.res(156, 15, 156, 76).res(284, 15, 284, 76); g.text(168, 46, "R" + sub("C"), "black", 11, "start").text(272, 46, "R" + sub("C"), "black", 11, "end");
      g.line(156, 76, 192, 76).line(284, 76, 248, 76).dot(156, 76).dot(284, 76); g.circle(195, 76, 6).circle(245, 76, 6); g.text(220, 81, "v" + sub("o"), "blue", 13); g.text(200, 66, "+", "red", 12).text(240, 66, "−", "red", 13);
      g.line(156, 144, 156, 160).line(284, 144, 284, 160).line(156, 160, 284, 160).dot(220, 160).res(220, 160, 220, 200); g.text(232, 182, "R" + sub("E"), "black", 11, "start").text(220, 210, "−V" + sub("EE"), "red", 11);
      g.line(118, 110, 100, 110).text(96, 114, "v" + sub("1"), "red", 13, "end").line(322, 110, 340, 110).text(344, 114, "v" + sub("2"), "red", 13, "start");
      g.text(395, 150, "emitter-coupled", "purple", 11.5).text(395, 166, "pair, matched", "purple", 11.5);
      g.text(395, 50, "v" + sub("o", " = A") + sub("d", "(v") + sub("1", " − v") + sub("2", ")"), "blue", 12.5).text(395, 72, "+ A" + sub("cm", "·v") + sub("cm"), "blue", 12.5); return g.svg; },
    // ---------------- Ch14 ----------------
    opblock() { const g = mk(450, 105);
      const B = [["input stage", "dual-in, bal. out", "red"], ["intermediate", "dual-in, unbal. out", "blue"], ["level shifter", "dc → 0 V", "green"], ["output stage", "push–pull", "purple"]];
      B.forEach(([a, b, c], i) => { const x = 8 + i * 112; rbox(g, x, 25, 96, 48, a, b, c); if (i < 3) g.arrow(x + 96, 49, x + 112, 49); });
      g.text(225, 95, "differential amplifier → gain → shift dc level → low R" + sub("o") + ", large swing", "grey", 11.5); g.text(225, 15, "inside an op-amp (IC 741)", "black", 12.5, "middle", "700"); return g.svg; },
    opeq() { const g = mk(450, 165);
      g.line(15, 50, 70, 50).line(15, 120, 70, 120).res(70, 50, 70, 120).text(58, 90, "R" + sub("i"), "black", 12, "end"); g.text(10, 54, "+", "red", 14, "start").text(10, 124, "−", "red", 15, "start");
      g.text(90, 90, "v" + sub("id"), "purple", 12.5, "start");
      g.vsrc(160, 50, 120); g.text(182, 92, "Av" + sub("id"), "red", 12, "start"); g.line(160, 50, 175, 50).res(175, 50, 235, 50).line(235, 50, 250, 50).text(205, 36, "R" + sub("o"), "black", 12); g.line(160, 120, 250, 120); g.text(255, 90, "v" + sub("o"), "blue", 13, "start");
      g.arrow(275, 90, 442, 90).arrow(358, 160, 358, 15); g.path([[283, 148], [348, 148], [368, 32], [436, 32]], "red");
      g.text(440, 106, "v" + sub("id"), "black", 12, "end").text(350, 22, "v" + sub("o"), "black", 12, "end");
      g.text(434, 26, "+V" + sub("sat"), "red", 11, "end").text(285, 162, "−V" + sub("sat"), "red", 11, "start").text(378, 72, "slope A", "orange", 11.5, "start"); return g.svg; },
    invnon() { const g = mk(450, 182);
      const a = opamp(g, 110, 90); g.res(20, a.t, 90, a.t).line(90, a.t, 110, a.t).dot(96, a.t); g.text(14, a.t + 4, "v" + sub("i"), "red", 12.5, "end").text(55, a.t - 13, "R" + sub("1"), "black", 11.5);
      g.line(96, a.t, 96, 34).res(96, 34, 196, 34).line(196, 34, 196, 90).text(146, 22, "R" + sub("f"), "black", 11.5); g.line(180, 90, 212, 90).dot(196, 90).text(216, 94, "v" + sub("o"), "blue", 12.5, "start");
      g.line(110, a.b, 98, a.b).line(98, a.b, 98, 124); gnd(g, 98, 124);
      g.text(110, 158, "inverting", "blue", 13, "middle", "700").text(110, 176, "A = −R" + sub("f", "/R") + sub("1", ",  R") + sub("in", " = R") + sub("1"), "purple", 12);
      const b = opamp(g, 300, 90, { plusTop: true }); g.line(250, b.t, 300, b.t).text(246, b.t + 4, "v" + sub("i"), "red", 12.5, "end");
      g.line(300, b.b, 288, b.b).res(232, b.b, 288, b.b).line(232, b.b, 232, 122); gnd(g, 232, 122); g.text(260, b.b - 12, "R" + sub("1"), "black", 11.5);
      g.dot(288, b.b).line(288, b.b, 288, 135).res(288, 135, 386, 135).line(386, 135, 386, 90).text(337, 151, "R" + sub("f"), "black", 11.5); g.line(370, 90, 405, 90).dot(386, 90).text(409, 94, "v" + sub("o"), "blue", 12.5, "start");
      g.text(330, 166, "non-inverting", "blue", 13, "middle", "700").text(330, 182, "A = 1 + R" + sub("f", "/R") + sub("1", ",  R") + sub("in", " ≈ ∞"), "purple", 12); return g.svg; },
    sumdiff() { const g = mk(450, 182);
      const a = opamp(g, 110, 92); [52, 74, 96].forEach((y, i) => { g.res(22, y, 78, y).line(78, y, 86, y); g.text(18, y + 4, "v" + sub(i + 1), "red", 11.5, "end"); });
      g.line(86, 52, 86, 96).line(86, a.t, 110, a.t).dot(86, a.t); g.line(86, 52, 86, 24).res(86, 24, 196, 24).line(196, 24, 196, 92).text(141, 14, "R" + sub("f"), "black", 11.5);
      g.line(180, 92, 212, 92).dot(196, 92).text(214, 96, "v" + sub("o"), "blue", 12.5, "start"); g.line(110, a.b, 100, a.b).line(100, a.b, 100, 128); gnd(g, 100, 128);
      g.text(115, 160, "summing (adder)", "blue", 13, "middle", "700").text(115, 178, "v" + sub("o", " = −R") + sub("f", "(v") + sub("1", "/R") + sub("1", " + v") + sub("2", "/R") + sub("2", " + …)"), "purple", 11.5);
      const b = opamp(g, 320, 92); g.res(250, b.t, 300, b.t).line(300, b.t, 320, b.t).dot(306, b.t); g.text(246, b.t + 4, "v" + sub("1"), "red", 11.5, "end").text(275, b.t - 12, "R" + sub("1"), "black", 11);
      g.line(306, b.t, 306, 34).res(306, 34, 404, 34).line(404, 34, 404, 92).text(355, 24, "R" + sub("f"), "black", 11.5); g.line(390, 92, 420, 92).dot(404, 92).text(424, 96, "v" + sub("o"), "blue", 12.5, "start");
      g.res(250, b.b, 300, b.b).line(300, b.b, 320, b.b).dot(306, b.b).res(306, b.b, 306, 150); gnd(g, 306, 150); g.text(246, b.b + 4, "v" + sub("2"), "red", 11.5, "end").text(275, b.b - 10, "R" + sub("1"), "black", 11).text(318, 136, "R" + sub("f"), "black", 11, "start");
      g.text(345, 170, "difference: v" + sub("o", " = (R") + sub("f", "/R") + sub("1", ")(v") + sub("2", " − v") + sub("1", ")"), "purple", 11.5); return g.svg; },
    intdiff() { const g = mk(450, 175);
      const a = opamp(g, 110, 90); g.res(20, a.t, 90, a.t).line(90, a.t, 110, a.t).dot(96, a.t).text(14, a.t + 4, "v" + sub("i"), "red", 12.5, "end").text(55, a.t - 12, "R", "black", 11.5);
      g.line(96, a.t, 96, 34).cap(96, 34, 196, 34).line(196, 34, 196, 90).text(146, 20, "C", "black", 12); g.line(180, 90, 212, 90).dot(196, 90).text(216, 94, "v" + sub("o"), "blue", 12.5, "start");
      g.line(110, a.b, 98, a.b).line(98, a.b, 98, 122); gnd(g, 98, 122);
      g.text(110, 150, "integrator", "blue", 13, "middle", "700").text(110, 170, "v" + sub("o", " = −(1/RC) ∫ v") + sub("i", " dt"), "purple", 12);
      const b = opamp(g, 330, 90); g.cap(240, b.t, 310, b.t).line(310, b.t, 330, b.t).dot(316, b.t).text(236, b.t + 4, "v" + sub("i"), "red", 12.5, "end").text(275, b.t - 14, "C", "black", 12);
      g.line(316, b.t, 316, 34).res(316, 34, 414, 34).line(414, 34, 414, 90).text(365, 22, "R", "black", 12); g.line(400, 90, 430, 90).dot(414, 90).text(432, 104, "v" + sub("o"), "blue", 12.5, "end");
      g.line(330, b.b, 318, b.b).line(318, b.b, 318, 122); gnd(g, 318, 122);
      g.text(335, 150, "differentiator", "blue", 13, "middle", "700").text(335, 170, "v" + sub("o", " = −RC dv") + sub("i", "/dt"), "purple", 12); return g.svg; },
    // ---------------- Ch15 ----------------
    afilt() { const g = mk(450, 132);
      const one = (x, label, f) => { g.arrow(x, 95, x + 100, 95, "grey").arrow(x + 4, 100, x + 4, 15, "grey"); g.dash(x + 4, 95 - 60 * .707, x + 98, 95 - 60 * .707, "orange"); g.fn(f, 0, 1, t => x + 4 + t * 92, v => 95 - v * 60, "blue", 80); g.text(x + 52, 114, label, "black", 12, "middle", "700"); };
      one(8, "low-pass", t => 1 / sqrt(1 + (t / .4) ** 4)); one(120, "high-pass", t => 1 / sqrt(1 + (.4 / max(t, .01)) ** 4));
      one(232, "band-pass", t => 1 / sqrt(1 + ((t - .5) / .12) ** 2)); one(344, "band-stop", t => abs(t - .5) / sqrt((t - .5) ** 2 + .006));
      g.text(225, 130, "dashed = 0.707 (−3 dB) line", "orange", 11); return g.svg; },
    butcheb() { const g = mk(450, 160);
      const X = T(50, 370, 0, 2.5), Y = v => 140 - v * 110; g.arrow(45, 140, 440, 140).arrow(50, 150, 50, 15); g.text(438, 156, "f / f" + sub("c"), "black", 12, "end").text(58, 22, "|A|", "black", 12, "start");
      [1, 2, 4].forEach((n, i) => g.fn(w => 1 / sqrt(1 + w ** (2 * n)), 0, 2.5, X, Y, ["grey", "blue", "green"][i], 80, { strokeWidth: n === 4 ? 2.4 : 1.6 }));
      g.fn(w => { const t = 8 * w ** 4 - 8 * w ** 2 + 1; return 1 / sqrt(1 + .25 * t * t); }, 0, 2.5, X, Y, "red", 160);
      g.dash(X(1), 140, X(1), 25, "grey"); g.text(X(1), 154, "1", "grey", 11);
      g.text(262, 44, "Butterworth (n = 1, 2, 4): flat", "blue", 11.5, "start").text(262, 62, "Chebyshev (n = 4): ripple, sharper", "red", 11.5, "start").text(262, 80, "roll-off −20n dB/decade", "purple", 11.5, "start"); return g.svg; },
    schmitt() { const g = mk(450, 186);
      const a = opamp(g, 120, 90); g.line(25, a.t, 120, a.t).text(20, a.t + 4, "v" + sub("i"), "red", 12.5, "end");
      g.line(120, a.b, 105, a.b).res(48, a.b, 105, a.b).line(48, a.b, 48, 122); gnd(g, 48, 122); g.text(76, a.b - 10, "R" + sub("1"), "black", 11.5);
      g.dot(105, a.b).line(105, a.b, 105, 145).res(105, 145, 215, 145).line(215, 145, 215, 90).text(160, 162, "R" + sub("2"), "black", 11.5);
      g.line(190, 90, 232, 90).dot(215, 90).text(236, 94, "v" + sub("o"), "blue", 12.5, "start"); g.text(150, 24, "β = R" + sub("1", "/(R") + sub("1", " + R") + sub("2", ")"), "purple", 12);
      g.arrow(255, 95, 442, 95).arrow(345, 168, 345, 15); g.text(440, 111, "v" + sub("i"), "black", 12, "end").text(337, 22, "v" + sub("o"), "black", 12, "end");
      g.path([[262, 40], [375, 40], [375, 150], [436, 150]], "red"); g.path([[436, 150], [315, 150], [315, 40], [262, 40]], "blue", { strokeWidth: 1.6 });
      head(g, 375, 100, 0, 1, "red"); head(g, 315, 92, 0, -1, "blue");
      g.text(380, 128, "V" + sub("UT"), "red", 11, "start").text(310, 128, "V" + sub("LT"), "blue", 11, "end").text(262, 34, "+V" + sub("sat"), "black", 10.5, "start").text(436, 166, "−V" + sub("sat"), "black", 10.5, "end");
      g.text(345, 183, "V" + sub("H", " = V") + sub("UT", " − V") + sub("LT", " = 2βV") + sub("sat"), "purple", 11.5); return g.svg; },
    astable() { const g = mk(450, 188);
      const a = opamp(g, 130, 95); g.line(200, 95, 238, 95).dot(215, 95).dot(230, 95).text(242, 99, "v" + sub("o"), "blue", 12.5, "start");
      g.line(215, 95, 215, 32).res(215, 32, 100, 32).line(100, 32, 100, a.t).line(100, a.t, 130, a.t).dot(100, a.t).cap(100, a.t, 100, 158); gnd(g, 100, 158);
      g.text(157, 20, "R", "black", 12).text(86, 120, "C", "black", 12, "end");
      g.line(130, a.b, 122, a.b).line(122, a.b, 122, 132).dot(122, 132).res(122, 132, 230, 132).line(230, 132, 230, 95).text(176, 148, "R" + sub("2"), "black", 11);
      g.res(122, 132, 122, 172); gnd(g, 122, 172); g.text(134, 160, "R" + sub("1"), "black", 11, "start");
      const b = .5, tau = 1, t1 = tau * Math.log((1 + b) / (1 - b)), X = t => 262 + t * 40, Y = v => 98 - v * 52;
      g.arrow(258, 98, 444, 98).arrow(262, 175, 262, 20);
      const sq = [], vc = []; let t = 0, v = -b, s = 1; for (let k = 0; k < 4; k++) { for (let i = 0; i <= 30; i++) { const tt = t1 * i / 30; vc.push([X(t + tt), Y(s - (s - v) * exp(-tt / tau))]); }
        sq.push([X(t), Y(s)], [X(t + t1), Y(s)]); t += t1; v = s * b; s = -s; }
      g.path(sq, "red", { strokeWidth: 2.2 }); g.path(vc, "blue", { strokeWidth: 2 });
      g.dash(262, Y(b), 440, Y(b), "grey").dash(262, Y(-b), 440, Y(-b), "grey"); g.text(440, Y(b) - 4, "+βV" + sub("sat"), "grey", 10.5, "end").text(440, Y(-b) + 13, "−βV" + sub("sat"), "grey", 10.5, "end");
      g.text(350, 186, "T = 2RC ln[(1 + β)/(1 − β)]", "purple", 12); return g.svg; },
    // ---------------- Ch16 ----------------
    barkhausen() { const g = mk(450, 145);
      rbox(g, 40, 20, 80, 40, "A", "amplifier"); rbox(g, 40, 88, 80, 40, "β", "freq. selective");
      g.line(120, 40, 160, 40).line(160, 40, 160, 108).arrow(160, 108, 120, 108).line(40, 108, 15, 108).line(15, 108, 15, 40).arrow(15, 40, 40, 40); g.text(170, 76, "no input!", "red", 11, "start");
      const one = (ox, title, f) => { const X = T(ox, 70, 0, 6 * PI), Y = v => 70 - v * 38; g.line(ox, 70, ox + 72, 70, "grey"); g.fn(f, 0, 6 * PI, X, Y, "blue", 150, { strokeWidth: 1.6 }); g.text(ox + 38, 128, title, "purple", 11.5, "middle", "700"); };
      one(205, "|Aβ| < 1", t => .9 * exp(-t / 7) * sin(t)); one(287, "|Aβ| = 1", t => .8 * sin(t)); one(369, "|Aβ| > 1", t => min(1, .12 * exp(t / 6)) * sin(t));
      g.text(300, 145, "decays · sustained · grows then clips", "grey", 10.5); return g.svg; },
    rcphase() { const g = mk(450, 182);
      const a = opamp(g, 300, 90); g.line(30, 50, 40, 50);
      [[40, 100], [100, 160], [160, 210]].forEach(([x1, x2], i) => { g.cap(x1, 50, x2, 50); g.text((x1 + x2) / 2, 35, "C", "black", 11.5); if (i < 2) { g.res(x2, 50, x2, 140); g.dot(x2, 50); g.text(x2 + 10, 98, "R", "black", 11.5, "start"); } });
      g.line(100, 140, 160, 140); gnd(g, 130, 140); g.res(210, 50, 278, 50).text(244, 37, "R", "black", 11.5).line(278, 50, 278, a.t).line(278, a.t, 300, a.t).dot(288, a.t);
      g.line(288, a.t, 288, 22).res(288, 22, 390, 22).line(390, 22, 390, 90).text(339, 12, "R" + sub("f"), "black", 11.5); g.line(370, 90, 400, 90).dot(390, 90).dot(400, 90);
      g.line(400, 90, 400, 170).line(400, 170, 30, 170).line(30, 170, 30, 50); g.line(300, a.b, 290, a.b).line(290, a.b, 290, 124); gnd(g, 290, 124);
      g.text(408, 86, "v" + sub("o"), "blue", 12, "start"); g.text(150, 162, "3 RC sections give 180°", "purple", 11.5).text(340, 150, "amp gives 180°", "purple", 11.5); return g.svg; },
    wien() { const g = mk(450, 198);
      const a = opamp(g, 280, 100, { plusTop: true }); g.line(350, 100, 385, 100).dot(370, 100).text(389, 104, "v" + sub("o"), "blue", 12.5, "start");
      g.line(370, 100, 370, 25).res(310, 25, 370, 25).cap(240, 25, 310, 25).line(240, 25, 240, a.t).text(340, 12, "R", "black", 11.5).text(275, 12, "C", "black", 11.5);
      g.dot(240, a.t).line(240, a.t, 280, a.t).line(240, a.t, 212, a.t).res(212, a.t, 212, 165).cap(240, a.t, 240, 165).line(212, 165, 240, 165); gnd(g, 226, 165);
      g.text(200, 130, "R", "black", 11.5, "end").text(252, 130, "C", "black", 11.5, "start");
      g.line(280, a.b, 272, a.b).line(272, a.b, 272, 145).dot(272, 145).res(272, 145, 370, 145).line(370, 145, 370, 100).res(272, 145, 272, 185); gnd(g, 272, 185);
      g.text(321, 161, "R" + sub("f"), "black", 11.5).text(284, 172, "R" + sub("1"), "black", 11.5, "start");
      g.text(100, 60, "series RC + parallel RC", "blue", 12).text(100, 80, "= lead–lag network", "blue", 12).text(100, 108, "f" + sub("0", " = 1/(2πRC)"), "purple", 13, "middle", "700").text(100, 130, "β = 1/3 at f" + sub("0"), "purple", 12).text(100, 150, "R" + sub("f", " = 2R") + sub("1", " (A = 3)"), "purple", 12); return g.svg; },
    lctank() { const g = mk(450, 150);
      const panel = (ox, top, sh, title, f) => { const L = ox + 25, R = ox + 125; top(L, R); sh(L); sh(R, 1); g.line(L, 110, R, 110); gnd(g, ox + 75, 110); g.text(ox + 75, 132, title, "blue", 12.5, "middle", "700"); g.text(ox + 75, 148, f, "purple", 10.5); };
      panel(0, (a, b) => g.ind(a, 40, b, 40), (x, k) => { g.cap(x, 40, x, 110); g.text(x + (k ? -14 : 14), 80, "C" + sub(k ? "2" : "1"), "black", 11, k ? "end" : "start"); }, "Colpitts", "split C, one L");
      panel(150, (a, b) => g.cap(a, 40, b, 40), (x, k) => { g.ind(x, 40, x, 110); g.text(x + (k ? -14 : 14), 80, "L" + sub(k ? "2" : "1"), "black", 11, k ? "end" : "start"); }, "Hartley", "tapped L, one C");
      panel(300, (a, b) => { g.ind(a, 40, a + 55, 40); g.cap(a + 55, 40, b, 40); g.text(a + 78, 26, "C" + sub("3"), "black", 11); }, (x, k) => { g.cap(x, 40, x, 110); g.text(x + (k ? -14 : 14), 80, "C" + sub(k ? "2" : "1"), "black", 11, k ? "end" : "start"); }, "Clapp", "Colpitts + C" + sub("3") + " in series with L");
      return g.svg; },
    crystal() { const g = mk(450, 165);
      g.line(30, 20, 120, 20).line(30, 150, 120, 150).ind(60, 20, 60, 62).cap(60, 62, 60, 100).res(60, 100, 60, 150).cap(120, 20, 120, 150);
      g.text(48, 44, "L", "black", 12, "end").text(48, 84, "C", "black", 12, "end").text(48, 128, "R", "black", 12, "end").text(132, 88, "C" + sub("M"), "black", 12, "start");
      g.text(15, 24, "A", "grey", 11).text(15, 154, "B", "grey", 11);
      g.line(190, 50, 190, 120, "black", { strokeWidth: 2.4 }).rect(196, 60, 16, 50, "black").line(218, 50, 218, 120, "black", { strokeWidth: 2.4 }); g.text(204, 140, "symbol", "grey", 11);
      g.arrow(250, 85, 442, 85).arrow(260, 160, 260, 12); g.text(440, 100, "f", "black", 12, "end").text(252, 20, "X", "black", 12, "end");
      g.curve([[264, 152], [292, 118], [318, 85], [338, 52], [350, 16]], "red"); g.curve([[370, 155], [385, 112], [432, 92]], "red"); g.dash(360, 15, 360, 155, "grey");
      g.dot(318, 85, "blue"); g.text(318, 104, "f" + sub("s"), "blue", 12).text(366, 104, "f" + sub("p"), "blue", 12, "start");
      g.text(338, 28, "inductive", "green", 11, "end").text(300, 150, "capacitive", "grey", 10.5).text(436, 140, "capacitive", "grey", 10.5, "end"); return g.svg; },
    // ---------------- Ch17 ----------------
    pin555() { const g = mk(450, 190);
      g.rect(160, 20, 110, 150, "black", { strokeWidth: 2 }); g.svg.appendChild(g.rc.arc(215, 20, 30, 30, 0, PI, false, { stroke: INK.black, strokeWidth: 1.6, roughness: .4 })); g.text(215, 102, "555", "blue", 22, "middle", "700");
      const L = ["GND", "Trigger", "Output", "Reset"], R = ["V" + sub("CC"), "Discharge", "Threshold", "Control V"];
      [40, 80, 120, 155].forEach((y, i) => { g.line(140, y, 160, y).line(270, y, 290, y); g.text(168, y + 5, i + 1, "red", 12, "start", "700").text(262, y + 5, 8 - i, "red", 12, "end", "700");
        g.text(134, y + 5, L[i], "black", 12.5, "end").text(296, y + 5, R[i], "black", 12.5, "start"); });
      g.text(70, 60, "active LOW", "grey", 10.5).text(70, 175, "(pin 4 → V" + sub("CC") + " if unused)", "grey", 10).text(375, 175, "0.01 µF to ground", "grey", 10); return g.svg; },
    b555() { const g = mk(450, 212);
      g.text(60, 10, "8 · V" + sub("CC"), "red", 11.5); g.res(60, 15, 60, 74).res(60, 74, 60, 128).res(60, 128, 60, 185); [44, 101, 157].forEach(y => g.text(48, y, "5k", "grey", 10, "end"));
      g.dot(60, 74).dot(60, 128); g.line(60, 74, 25, 74).text(22, 78, "5", "red", 11.5, "end"); g.text(95, 88, "2/3 V" + sub("CC"), "grey", 10).text(95, 142, "1/3 V" + sub("CC"), "grey", 10);
      const c1 = opamp(g, 130, 58, { w: 50, h: 28, plusTop: true, c: "purple" }), c2 = opamp(g, 130, 144, { w: 50, h: 28, plusTop: true, c: "purple" });
      g.line(60, c1.b, 130, c1.b); g.line(95, c1.t, 130, c1.t).text(92, c1.t + 4, "6 thr", "red", 11, "end");
      g.line(60, c2.t, 130, c2.t); g.line(95, c2.b, 130, c2.b).text(92, c2.b + 4, "2 trig", "red", 11, "end");
      g.line(180, 58, 240, 58).line(180, 144, 240, 144); g.rect(240, 40, 70, 125, "green"); g.text(252, 62, "R", "green", 12, "start", "700").text(252, 148, "S", "green", 12, "start", "700").text(275, 105, "FF", "green", 14, "middle", "700");
      g.text(208, 52, "C1", "purple", 10.5).text(208, 138, "C2", "purple", 10.5);
      g.line(310, 80, 345, 80); g.poly([[345, 68], [345, 92], [370, 80]], "blue"); g.line(370, 80, 380, 80).text(384, 84, "3 out", "red", 11.5, "start"); g.text(300, 76, ov("Q"), "green", 11, "end");
      g.line(310, 140, 350, 140).line(350, 140, 350, 150).line(350, 150, 370, 150); bjt(g, 392, 150); g.line(408, 116, 408, 104).text(414, 110, "7 dis", "red", 11.5, "start");
      g.line(60, 185, 60, 196).line(60, 196, 408, 196).line(408, 184, 408, 196); gnd(g, 230, 196); g.text(244, 208, "1", "red", 11.5, "start");
      g.line(275, 165, 275, 178).text(280, 182, "4 reset", "red", 11, "start"); return g.svg; },
    ast555() { const g = mk(450, 192);
      g.rect(130, 40, 80, 110, "blue"); g.text(170, 100, "555", "blue", 17, "middle", "700");
      g.line(90, 20, 190, 20).text(92, 14, "V" + sub("CC"), "red", 11, "start"); g.line(150, 20, 150, 40).line(190, 20, 190, 40).text(150, 52, "8", "red", 10.5).text(190, 52, "4", "red", 10.5);
      g.res(90, 20, 90, 75).line(90, 75, 130, 75).dot(90, 75).text(122, 70, "7", "red", 10.5).text(78, 50, "R" + sub("A"), "black", 11.5, "end");
      g.res(90, 75, 90, 122).line(90, 122, 130, 122).dot(90, 122).text(122, 117, "6,2", "red", 10.5, "end").text(78, 100, "R" + sub("B"), "black", 11.5, "end");
      g.cap(90, 122, 90, 170); gnd(g, 90, 170); g.text(78, 150, "C", "black", 11.5, "end"); g.line(170, 150, 170, 166); gnd(g, 170, 166); g.text(178, 162, "1", "red", 10.5, "start");
      g.line(210, 95, 240, 95).text(214, 90, "3", "red", 10.5, "start").text(244, 99, "v" + sub("o"), "blue", 12, "start");
      const X = t => 268 + t * 30, Yc = v => 170 - v * 75, Yo = h => h ? 22 : 50; const t1 = 1.5, t2 = .8; const cp = [], op = [];
      let t = 0, v = 0; const seg = (up, T0, v0, d) => { for (let i = 0; i <= 25; i++) { const tt = d * i / 25; cp.push([X(T0 + tt), Yc(up ? 1 - (1 - v0) * exp(-tt / t1) : v0 * exp(-tt / t2))]); } };
      seg(1, 0, 0, t1 * Math.log(3)); op.push([X(0), Yo(1)]); t = t1 * Math.log(3); op.push([X(t), Yo(1)]);
      for (let k = 0; k < 3 && X(t) < 432; k++) { seg(0, t, 2 / 3, t2 * Math.log(2)); op.push([X(t), Yo(0)]); t += t2 * Math.log(2); op.push([X(t), Yo(0)]); if (X(t) > 430) break; seg(1, t, 1 / 3, t1 * Math.log(2)); op.push([X(t), Yo(1)]); t += t1 * Math.log(2); op.push([X(t), Yo(1)]); }
      g.path(op, "red", { strokeWidth: 2 }); g.path(cp.filter(p => p[0] < 440), "blue", { strokeWidth: 2 });
      g.dash(268, Yc(2 / 3), 440, Yc(2 / 3), "grey").dash(268, Yc(1 / 3), 440, Yc(1 / 3), "grey"); g.line(268, 170, 440, 170, "grey");
      g.text(442, Yc(2 / 3) - 4, "2/3 V" + sub("CC"), "grey", 10, "end").text(442, Yc(1 / 3) + 13, "1/3 V" + sub("CC"), "grey", 10, "end");
      g.text(264, 30, "v" + sub("o"), "red", 11, "end").text(264, 130, "v" + sub("C"), "blue", 11, "end");
      g.text(350, 186, "t" + sub("H", " = 0.693(R") + sub("A", " + R") + sub("B", ")C,  t") + sub("L", " = 0.693R") + sub("B", "C"), "purple", 10.5); return g.svg; },
    mono555() { const g = mk(450, 160);
      const X = t => 80 + t * 34; g.text(70, 36, "trigger", "red", 11.5, "end").text(70, 82, "v" + sub("o"), "blue", 11.5, "end").text(70, 132, "v" + sub("C"), "purple", 11.5, "end");
      g.path([[X(0), 22], [X(1.5), 22], [X(1.5), 46], [X(1.8), 46], [X(1.8), 22], [X(10.4), 22]], "red");
      g.path([[X(0), 92], [X(1.5), 92], [X(1.5), 64], [X(1.5 + 5.5), 64], [X(7), 92], [X(10.4), 92]], "blue");
      const cp = [[X(0), 145], [X(1.5), 145]]; for (let i = 0; i <= 30; i++) { const tt = 5.5 * i / 30; cp.push([X(1.5 + tt), 145 - 75 * (1 - exp(-tt / 5.006))]); }
      cp.push([X(7), 145], [X(10.4), 145]); g.path(cp, "purple"); g.dash(X(1.5), 95, X(10.4), 95, "grey"); g.text(X(10.4), 108, "2/3 V" + sub("CC"), "grey", 10, "end");
      g.arrow(X(4.25), 56, X(1.5), 56, "orange").arrow(X(4.25), 56, X(7), 56, "orange"); g.text(X(4.25), 52, "T = 1.1 RC", "orange", 12.5, "middle", "700");
      g.text(X(4.3), 158, "C charges to 2/3 V" + sub("CC") + ", then discharges at once", "grey", 10.5); return g.svg; }
  });
})();
