// Hand-drawn figures for the Power Electronics notebook (uses the shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, abs = Math.abs, PI = Math.PI, max = Math.max, min = Math.min;
  const sub = (s, c = "") => `<tspan font-size='10' dy='3'>${s}</tspan><tspan dy='-3'>${c}</tspan>`;

  // ---- local helpers ----
  function box(g, x, y, w, h, label, c = "blue", size = 13) { g.rect(x, y, w, h, c); if (label) g.text(x + w / 2, y + h / 2 + 5, label, c, size, "middle", "700"); return g; }
  // diode from anode (x1,y1) to cathode (x2,y2)
  function diode(g, x1, y1, x2, y2, c = "black") {
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, px = -uy, py = ux, mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    const bx = mx - ux * 8, by = my - uy * 8, tx = mx + ux * 8, ty = my + uy * 8;
    g.line(x1, y1, bx, by, c).poly([[bx + px * 9, by + py * 9], [bx - px * 9, by - py * 9], [tx, ty]], c, { strokeWidth: 1.8 });
    g.line(tx + px * 9, ty + py * 9, tx - px * 9, ty - py * 9, c, { strokeWidth: 2.2 }).line(tx, ty, x2, y2, c);
    return { tx, ty, px, py, ux, uy };
  }
  function scr(g, x1, y1, x2, y2, c = "black", gl = "", side = 1) {
    const d = diode(g, x1, y1, x2, y2, c), s = side;
    const gx = d.tx - d.ux * 2 + d.px * 5 * s, gy = d.ty - d.uy * 2 + d.py * 5 * s, ex = gx + d.px * 13 * s + d.ux * 8, ey = gy + d.py * 13 * s + d.uy * 8;
    g.line(gx, gy, ex, ey, c); if (gl) g.text(ex + d.px * 8 * s, ey + d.py * 8 * s + 4, gl, "red", 11, "middle", "700"); return g;
  }
  function sw(g, x1, y1, x2, y2, label, c = "purple") { // generic controlled switch
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2, h = abs(y2 - y1) < 1;
    if (h) { g.line(x1, y1, mx - 12, my, c).line(mx - 12, my, mx + 10, my - 10, c, { strokeWidth: 2 }).line(mx + 12, my, x2, y2, c).dot(mx - 12, my, c); if (label) g.text(mx, my - 14, label, c, 12, "middle", "700"); }
    else { g.line(x1, y1, mx, my - 12, c).line(mx, my - 12, mx - 10, my + 10, c, { strokeWidth: 2 }).line(mx, my + 12, x2, y2, c).dot(mx, my - 12, c); if (label) g.text(mx + 14, my + 4, label, c, 12, "start", "700"); }
    return g;
  }
  function quad(g, x, y, s, title, on, c = "green") { // small V–I quadrant map, on = [1..4]
    const q = { 1: [x, y - s], 2: [x - s, y - s], 3: [x - s, y], 4: [x, y] };
    on.forEach(k => g.rect(q[k][0] + 2, q[k][1] + 2, s - 4, s - 4, c, { fill: "rgba(19,134,111,.22)", fillStyle: "hachure", hachureGap: 5, strokeWidth: .6 }));
    g.arrow(x - s, y, x + s + 4, y, "black").arrow(x, y + s, x, y - s - 4, "black");
    g.text(x + s + 6, y + 15, "I", "black", 12, "end").text(x + 6, y - s - 2, "V", "black", 12, "start");
    if (title) g.text(x, y + s + 18, title, "blue", 12.5, "middle", "700"); return g;
  }
  const W = (x0, w, cyc) => t => x0 + t * w / (cyc * 2 * PI); // ωt → x

  NB.add({
    pcover() { const g = mk(440, 190);
      g.line(30, 40, 30, 70); scr(g, 30, 70, 30, 120, "blue", "G", 1); g.line(30, 120, 30, 150);
      g.text(42, 48, "A", "black", 13, "start").text(42, 148, "K", "black", 13, "start"); g.text(48, 175, "SCR", "blue", 15, "middle", "700");
      const X = W(130, 290, 2), Y = v => 105 - v * 70, a = PI / 3;
      g.arrow(120, 105, 430, 105).arrow(130, 175, 130, 22); g.text(428, 122, "ωt", "black", 13, "end");
      g.fn(t => sin(t), 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 });
      [0, PI * 2].forEach(o => g.fn(t => sin(t), o + a, o + PI, X, Y, "red", 40, { strokeWidth: 2.6 }));
      [PI, 3 * PI].forEach(o => g.line(X(o), 105, X(min(o + PI + a, 4 * PI)), 105, "red", { strokeWidth: 2.6 })); g.line(X(0), 105, X(a), 105, "red", { strokeWidth: 2.6 }); [0, 2 * PI].forEach(o => g.line(X(o + a), 105, X(o + a), Y(sin(a)), "red"));
      g.dash(X(a), 105, X(a), Y(sin(a)), "orange"); g.text(X(a / 2) + 2, 122, "α", "orange", 15);
      g.text(X(PI / 2), 28, "v<tspan font-size='10' dy='3'>o</tspan>", "red", 14); g.text(320, 180, "phase control", "purple", 14, "middle", "700"); return g.svg; },
    convtypes() { const g = mk(450, 175);
      const one = (x, y, a, b, name, eg, c) => { g.text(x + 30, y + 30, a, "black", 13, "end", "700"); g.arrow(x + 34, y + 25, x + 58, y + 25); box(g, x + 58, y + 8, 100, 34, name, c, 12.5); g.arrow(x + 158, y + 25, x + 182, y + 25); g.text(x + 186, y + 30, b, "black", 13, "start", "700"); g.text(x + 108, y + 58, eg, "grey", 11.5); };
      one(0, 4, "AC", "DC", "Rectifier", "diode / phase-controlled", "blue");
      one(225, 4, "DC", "AC", "Inverter", "VSI, CSI, PWM", "red");
      one(0, 92, "DC", "DC", "Chopper", "buck, boost, SMPS", "green");
      one(225, 92, "AC", "AC", "AC controller", "same f (cyclo: new f)", "purple"); return g.svg; },
    devsym() { const g = mk(450, 150);
      const col = (x, lab) => g.text(x, 142, lab, "blue", 13, "middle", "700");
      g.line(40, 20, 40, 50); diode(g, 40, 50, 40, 100, "black"); g.line(40, 100, 40, 125); g.text(52, 28, "A", "grey", 11, "start").text(52, 122, "K", "grey", 11, "start"); col(40, "Diode");
      g.line(125, 20, 125, 50); scr(g, 125, 50, 125, 100, "black", "G"); g.line(125, 100, 125, 125); col(125, "SCR");
      g.line(210, 20, 210, 50); const d = diode(g, 210, 50, 210, 100, "black"); g.line(210, 100, 210, 125); g.line(213, 99, 230, 108).line(213, 104, 230, 113); g.text(238, 116, "G", "red", 11, "start", "700"); col(210, "GTO");
      // triac: two antiparallel triangles
      g.line(305, 20, 305, 55).line(290, 55, 320, 55, "black", { strokeWidth: 2 }).line(290, 95, 320, 95, "black", { strokeWidth: 2 });
      g.poly([[290, 55], [305, 55], [297, 95]], "black").poly([[305, 95], [320, 95], [313, 55]], "black"); g.line(305, 95, 305, 125).line(300, 95, 285, 112); g.text(280, 122, "G", "red", 11, "end", "700");
      g.text(316, 28, "MT<tspan font-size='9' dy='3'>2</tspan>", "grey", 11, "start").text(316, 122, "MT<tspan font-size='9' dy='3'>1</tspan>", "grey", 11, "start"); col(305, "TRIAC");
      g.line(400, 20, 400, 55).line(385, 55, 415, 55, "black", { strokeWidth: 2 }).line(385, 95, 415, 95, "black", { strokeWidth: 2 });
      g.poly([[385, 55], [400, 55], [392, 95]], "black").poly([[400, 95], [415, 95], [407, 55]], "black"); g.line(400, 95, 400, 125); col(400, "DIAC"); return g.svg; },
    diodeiv() { const g = mk(450, 160); const O = [230, 95];
      g.arrow(30, 95, 430, 95).arrow(230, 155, 230, 10); g.text(428, 112, "V", "black", 13, "end").text(222, 18, "I", "black", 13, "end");
      g.curve([[230, 95], [270, 93], [290, 88], [300, 70], [308, 20]], "blue"); g.dash(290, 95, 290, 88, "grey"); g.text(290, 112, "≈ 0.7–1 V", "blue", 11);
      g.path([[230, 95], [90, 100]], "red"); g.curve([[90, 100], [76, 112], [70, 150]], "red"); g.dash(78, 95, 78, 110, "grey");
      g.text(85, 82, "V<tspan font-size='10' dy='3'>RRM</tspan>", "red", 12); g.text(160, 118, "leakage (mA)", "red", 11.5); g.text(360, 40, "forward", "blue", 13, "middle", "700"); g.text(110, 140, "avalanche", "red", 11.5, "start"); return g.svg; },
    revrec() { const g = mk(450, 160); const Y0 = 70;
      g.arrow(20, Y0, 430, Y0).arrow(30, 150, 30, 10); g.text(428, Y0 + 16, "t", "black", 13, "end"); g.text(22, 18, "i", "black", 13, "end");
      g.path([[30, 30], [120, 30], [200, 70], [240, 130]], "blue"); g.curve([[240, 130], [262, 100], [300, 78], [360, 71], [420, 70]], "blue");
      g.text(70, 24, "I<tspan font-size='10' dy='3'>F</tspan>", "blue", 13); g.text(175, 46, "di/dt", "purple", 12, "start");
      g.dash(240, Y0, 240, 130, "grey"); g.dash(200, 130, 240, 130, "grey"); g.text(198, 134, "−I<tspan font-size='10' dy='3'>rr</tspan>", "red", 13, "end");
      g.dash(300, 70, 300, 82, "grey"); g.line(200, 150, 240, 150, "green").line(240, 150, 300, 150, "orange"); g.text(220, 146, "t<tspan font-size='9' dy='3'>a</tspan>", "green", 12).text(270, 146, "t<tspan font-size='9' dy='3'>b</tspan>", "orange", 12);
      g.text(360, 112, "t<tspan font-size='10' dy='3'>rr</tspan> = t<tspan font-size='9' dy='3'>a</tspan> + t<tspan font-size='9' dy='3'>b</tspan>", "red", 13); g.text(360, 132, "Q<tspan font-size='10' dy='3'>rr</tspan> = area", "red", 12); return g.svg; },
    scrlayers() { const g = mk(450, 130);
      const L = [["p", "red", 40], ["n", "blue", 90], ["p", "red", 150], ["n", "blue", 210]];
      L.forEach(([s, c], i) => { g.rect(80 + i * 60, 30, 60, 60, c, { fill: c === "red" ? "rgba(214,58,47,.10)" : "rgba(29,61,143,.10)", fillStyle: "solid" }); g.text(110 + i * 60, 66, s, c, 18, "middle", "700"); });
      g.line(40, 60, 80, 60).text(30, 65, "A", "black", 15, "end", "700"); g.line(320, 60, 360, 60).text(370, 65, "K", "black", 15, "start", "700");
      g.line(230, 90, 230, 116).text(230, 128, "G", "red", 14, "middle", "700");
      ["J1", "J2", "J3"].forEach((j, i) => { g.dash(140 + i * 60, 22, 140 + i * 60, 98, "purple"); g.text(140 + i * 60, 16, j.replace(/(\d)/, "<tspan font-size='9' dy='3'>$1</tspan>"), "purple", 13); });
      g.text(410, 40, "p<tspan font-size='9' dy='-5'>+</tspan>n<tspan font-size='9' dy='-5'>−</tspan>pn<tspan font-size='9' dy='-5'>+</tspan>", "grey", 12); g.text(410, 60, "4 layers", "grey", 12).text(410, 78, "3 junctions", "grey", 12); return g.svg; },
    scriv() { const g = mk(450, 185); const ox = 220, oy = 120;
      g.arrow(20, oy, 435, oy).arrow(ox, 180, ox, 8); g.text(432, oy + 16, "V<tspan font-size='9' dy='3'>AK</tspan>", "black", 12, "end").text(ox - 6, 18, "I<tspan font-size='9' dy='3'>A</tspan>", "black", 12, "end");
      g.curve([[ox, oy], [300, oy - 4], [380, oy - 10], [400, oy - 14]], "blue"); g.curve([[400, oy - 14], [360, 70], [258, 58], [252, 40], [256, 12]], "blue", { strokeDasharray: "4 4" });
      g.curve([[ox, oy], [270, oy - 4], [310, oy - 10]], "green"); g.line(310, oy - 10, 254, 60, "green", { strokeLineDash: [3, 4] });
      g.text(400, oy + 18, "V<tspan font-size='9' dy='3'>BO</tspan>", "blue", 12); g.text(318, oy + 18, "I<tspan font-size='9' dy='3'>g2</tspan> > I<tspan font-size='9' dy='3'>g1</tspan>", "green", 11);
      g.dash(ox, 70, 258, 70, "grey"); g.text(ox - 4, 74, "I<tspan font-size='9' dy='3'>L</tspan>", "red", 12, "end"); g.dash(ox, 86, 256, 86, "grey"); g.text(ox - 4, 92, "I<tspan font-size='9' dy='3'>H</tspan>", "red", 12, "end");
      g.text(300, 30, "on state (1–2 V drop)", "blue", 11.5, "start");
      g.path([[ox, oy], [80, oy + 6]], "red"); g.curve([[80, oy + 6], [64, 140], [58, 178]], "red"); g.text(70, oy - 6, "V<tspan font-size='9' dy='3'>BR</tspan>", "red", 12);
      g.text(150, 150, "reverse blocking", "red", 11.5); g.text(300, 140, "forward blocking", "blue", 11.5); return g.svg; },
    scrsw() { const g = mk(450, 185);
      g.text(6, 14, "turn-on", "green", 13, "start", "700");
      g.arrow(30, 80, 210, 80).arrow(30, 80, 30, 20); g.path([[30, 30], [62, 30], [100, 74], [210, 74]], "red"); g.text(42, 26, "v<tspan font-size='9' dy='3'>a</tspan>", "red", 12);
      g.path([[30, 80], [62, 80], [100, 36], [118, 30], [210, 30]], "blue"); g.text(198, 26, "i<tspan font-size='9' dy='3'>a</tspan>", "blue", 12);
      g.dash(62, 80, 62, 92, "grey").dash(78, 80, 78, 92, "grey").dash(100, 80, 100, 92, "grey").dash(118, 80, 118, 92, "grey");
      g.text(52, 104, "t<tspan font-size='9' dy='3'>d</tspan>", "purple", 12).text(89, 104, "t<tspan font-size='9' dy='3'>r</tspan>", "purple", 12).text(110, 104, "t<tspan font-size='9' dy='3'>p</tspan>", "purple", 12);
      g.text(120, 124, "t<tspan font-size='9' dy='3'>on</tspan> = t<tspan font-size='9' dy='3'>d</tspan> + t<tspan font-size='9' dy='3'>r</tspan> (+ t<tspan font-size='9' dy='3'>p</tspan>)", "green", 12);
      g.text(240, 14, "turn-off", "red", 13, "start", "700"); const y0 = 70;
      g.arrow(240, y0, 440, y0).arrow(250, 150, 250, 18); g.path([[250, 34], [290, 34], [320, y0], [334, 104]], "blue"); g.curve([[334, 104], [346, 80], [370, 72], [438, y0]], "blue");
      g.path([[250, y0], [334, y0], [336, 120], [398, 120], [438, 40]], "red"); g.text(420, 36, "v<tspan font-size='9' dy='3'>a</tspan>", "red", 12);
      g.dash(320, y0, 320, 160, "grey").dash(360, y0, 360, 160, "grey").dash(398, 120, 398, 160, "grey");
      g.text(340, 158, "t<tspan font-size='9' dy='3'>rr</tspan>", "purple", 12).text(379, 158, "t<tspan font-size='9' dy='3'>gr</tspan>", "purple", 12);
      g.text(300, 178, "t<tspan font-size='9' dy='3'>q</tspan> = t<tspan font-size='9' dy='3'>rr</tspan> + t<tspan font-size='9' dy='3'>gr</tspan>", "red", 12.5); return g.svg; },
    gatechar() { const g = mk(450, 170); const X = i => 50 + i * 36, Y = v => 150 - v * 12;
      g.axes(50, 150, 380, 140, "I<tspan font-size='10' dy='3'>g</tspan>", "V<tspan font-size='10' dy='3'>g</tspan>");
      g.fn(i => 1.2 + 2.2 * Math.sqrt(i), 0.05, 9.8, X, Y, "blue", 50); g.fn(i => 0.4 + 0.9 * Math.sqrt(i), 0.05, 9.8, X, Y, "blue", 50);
      g.fn(i => 22 / i, 2.1, 9.6, X, Y, "red", 50, { strokeLineDash: [5, 4] }); g.text(X(9.4), Y(3.8), "P<tspan font-size='9' dy='3'>g,av</tspan>", "red", 12);
      g.line(X(0), Y(9.8), X(9.6), Y(0), "green"); g.text(X(1.2), Y(9.4), "load line", "green", 11.5, "start");
      g.dash(50, Y(1.2), X(9.5), Y(1.2), "grey"); g.text(X(9.9), Y(1.2) + 4, "V<tspan font-size='9' dy='3'>g,min</tspan>", "grey", 11, "start");
      g.dash(X(0.6), 150, X(0.6), Y(0.4), "grey"); g.text(X(0.6), 164, "I<tspan font-size='9' dy='3'>g,min</tspan>", "grey", 11);
      g.poly([[X(1), Y(3)], [X(2.3), Y(4.5)], [X(3.2), Y(6.8)], [X(4.4), Y(5)], [X(3.4), Y(2.2)]], "orange", { fill: "rgba(224,123,0,.25)", fillStyle: "solid" }); g.text(X(5.8), Y(5.4), "preferred", "orange", 12, "start", "700").text(X(5.8), Y(4.2), "gate drive area", "orange", 11.5, "start");
      g.text(X(6.6), Y(9.6), "max curve", "blue", 11.5).text(X(8.3), Y(2.6), "min", "blue", 11.5); return g.svg; },
    snubber() { const g = mk(450, 150);
      g.vsrc(40, 30, 120, "V<tspan font-size='9' dy='3'>s</tspan>"); g.line(40, 30, 70, 30).ind(70, 30, 140, 30, "purple"); g.text(105, 18, "L (di/dt)", "purple", 12);
      g.line(140, 30, 200, 30); g.line(200, 30, 200, 50); scr(g, 200, 50, 200, 100, "blue", "G", -1); g.line(200, 100, 200, 120);
      g.line(200, 30, 270, 30).res(270, 30, 270, 72, "green").cap(270, 72, 270, 120, "green").line(270, 120, 200, 120); g.text(282, 56, "R<tspan font-size='9' dy='3'>s</tspan>", "green", 12, "start").text(282, 100, "C<tspan font-size='9' dy='3'>s</tspan>", "green", 12, "start");
      g.text(320, 76, "RC snubber", "green", 13, "start", "700").text(320, 94, "(dv/dt)", "green", 12, "start");
      g.line(200, 120, 40, 120); g.rect(110, 105, 40, 30, "black"); g.text(130, 125, "load", "black", 11); return g.svg; },
    twotr() { const g = mk(450, 165);
      g.text(70, 16, "split pnpn", "grey", 12, "middle", "700");
      [["p", 30], ["n", 60], ["p", 90]].forEach(([s, y]) => { g.rect(40, y - 10, 50, 30, s === "p" ? "red" : "blue"); g.text(65, y + 10, s, s === "p" ? "red" : "blue", 14, "middle", "700"); });
      [["n", 70], ["p", 100], ["n", 130]].forEach(([s, y]) => { g.rect(100, y - 10, 50, 30, s === "p" ? "red" : "blue"); g.text(125, y + 10, s, s === "p" ? "red" : "blue", 14, "middle", "700"); });
      g.text(30, 140, "Q<tspan font-size='9' dy='3'>1</tspan> pnp", "red", 12, "start").text(160, 160, "Q<tspan font-size='9' dy='3'>2</tspan> npn", "blue", 12, "start");
      g.text(310, 50, "I<tspan font-size='10' dy='3'>A</tspan> = (α<tspan font-size='10' dy='3'>2</tspan>I<tspan font-size='10' dy='3'>g</tspan> + I<tspan font-size='10' dy='3'>CBO1</tspan> + I<tspan font-size='10' dy='3'>CBO2</tspan>)", "purple", 14);
      g.line(205, 62, 415, 62, "purple"); g.text(310, 84, "1 − (α<tspan font-size='10' dy='3'>1</tspan> + α<tspan font-size='10' dy='3'>2</tspan>)", "purple", 14);
      g.text(310, 120, "α<tspan font-size='10' dy='3'>1</tspan> + α<tspan font-size='10' dy='3'>2</tspan> → 1 ⇒ I<tspan font-size='10' dy='3'>A</tspan> → ∞", "red", 14, "middle", "700"); g.text(310, 142, "(regenerative latch: SCR turns ON)", "grey", 12); return g.svg; },
    swquad() { const g = mk(450, 126);
      quad(g, 60, 52, 32, "Diode, BJT,", [1]); quad(g, 170, 52, 32, "SCR,", [1, 4]); quad(g, 280, 52, 32, "RCT,", [1, 2]); quad(g, 390, 52, 32, "TRIAC", [1, 3]);
      g.text(60, 118, "MOSFET, IGBT", "blue", 12.5, "middle", "700").text(170, 118, "sym. GTO", "blue", 12.5, "middle", "700").text(280, 118, "MOSFET + diode", "blue", 12.5, "middle", "700"); return g.svg; },
    triaciv() { const g = mk(450, 160); const ox = 225, oy = 80;
      g.arrow(30, oy, 420, oy).arrow(ox, 155, ox, 6); g.text(418, oy + 16, "V<tspan font-size='9' dy='3'>21</tspan>", "black", 12, "end").text(ox - 6, 16, "I", "black", 13, "end");
      g.curve([[ox, oy], [300, oy - 3], [360, oy - 8]], "blue"); g.line(360, oy - 8, 262, 26, "blue", { strokeLineDash: [4, 4] }); g.line(262, 26, 266, 8, "blue");
      g.curve([[ox, oy], [150, oy + 3], [90, oy + 8]], "red"); g.line(90, oy + 8, 188, 134, "red", { strokeLineDash: [4, 4] }); g.line(188, 134, 184, 152, "red");
      g.text(340, 30, "Quadrant I", "blue", 13, "middle", "700").text(340, 48, "MT<tspan font-size='9' dy='3'>2</tspan> +ve", "blue", 11.5);
      g.text(100, 130, "Quadrant III", "red", 13, "middle", "700").text(100, 148, "MT<tspan font-size='9' dy='3'>2</tspan> −ve", "red", 11.5);
      g.text(360, oy + 18, "+V<tspan font-size='9' dy='3'>BO</tspan>", "blue", 11.5).text(90, oy - 10, "−V<tspan font-size='9' dy='3'>BO</tspan>", "red", 11.5); return g.svg; },
    ujt() { const g = mk(450, 175);
      g.text(80, 16, "UJT equivalent", "grey", 12, "middle", "700");
      g.line(100, 30, 100, 50).res(100, 50, 100, 88, "blue").line(100, 88, 100, 92).res(100, 92, 100, 132, "blue").line(100, 132, 100, 150);
      g.text(112, 74, "R<tspan font-size='9' dy='3'>B2</tspan>", "blue", 12, "start").text(112, 116, "R<tspan font-size='9' dy='3'>B1</tspan>", "blue", 12, "start");
      g.text(100, 26, "B<tspan font-size='9' dy='3'>2</tspan>", "black", 12).text(100, 166, "B<tspan font-size='9' dy='3'>1</tspan>", "black", 12);
      diode(g, 30, 90, 100, 90, "red"); g.text(24, 95, "E", "red", 13, "end", "700"); g.text(40, 140, "η = R<tspan font-size='9' dy='3'>B1</tspan>/R<tspan font-size='9' dy='3'>BB</tspan>", "purple", 11.5, "start");
      const X = i => 220 + i * 21, Y = v => 150 - v * 12;
      g.axes(220, 150, 220, 140, "I<tspan font-size='10' dy='3'>E</tspan>", "V<tspan font-size='10' dy='3'>E</tspan>");
      g.curve([[X(0), Y(5)], [X(0.4), Y(8.6)], [X(0.8), Y(9.6)]], "blue"); g.curve([[X(0.8), Y(9.6)], [X(2.4), Y(6)], [X(5), Y(3)], [X(6.6), Y(2.2)]], "red"); g.curve([[X(6.6), Y(2.2)], [X(8), Y(2.6)], [X(10), Y(3.6)]], "green");
      g.dot(X(0.8), Y(9.6), "blue").dot(X(6.6), Y(2.2), "green"); g.text(X(1.4), Y(10.2), "peak (V<tspan font-size='9' dy='3'>P</tspan>, I<tspan font-size='9' dy='3'>P</tspan>)", "blue", 11.5, "start");
      g.text(X(6.6), Y(0.9), "valley (V<tspan font-size='9' dy='3'>V</tspan>, I<tspan font-size='9' dy='3'>V</tspan>)", "green", 11.5); g.text(X(3.4), Y(6.6), "−ve R", "red", 12, "start", "700"); return g.svg; },
    ujtwave() { const g = mk(450, 150);
      g.arrow(30, 70, 435, 70).arrow(40, 76, 40, 8); g.text(432, 86, "t", "black", 13, "end"); g.text(48, 16, "v<tspan font-size='9' dy='3'>C</tspan>", "blue", 13, "start");
      g.dash(40, 22, 430, 22, "grey").dash(40, 62, 430, 62, "grey"); g.text(426, 18, "V<tspan font-size='9' dy='3'>P</tspan> = ηV<tspan font-size='9' dy='3'>BB</tspan>", "grey", 11.5, "end"); g.text(430, 58, "V<tspan font-size='9' dy='3'>V</tspan>", "grey", 11.5, "end");
      for (let k = 0; k < 4; k++) { const x0 = 40 + k * 96; g.fn(t => 62 - 40 * (1 - exp(-t * 1.4)) / (1 - exp(-1.4)), 0, 1, t => x0 + t * 90, v => v, "blue", 24); g.line(x0 + 90, 22, x0 + 96, 62, "blue"); }
      g.arrow(30, 135, 435, 135).arrow(40, 140, 40, 92); g.text(48, 100, "v<tspan font-size='9' dy='3'>B1</tspan>", "red", 13, "start");
      for (let k = 0; k < 4; k++) { const x0 = 130 + k * 96; g.path([[x0, 135], [x0, 100], [x0 + 6, 135]], "red"); }
      g.line(130, 146, 226, 146, "purple"); g.text(178, 145, "T = RC ln[1/(1 − η)]", "purple", 12); return g.svg; },
    commF() { const g = mk(450, 150);
      g.text(110, 16, "Class A: load (resonant)", "blue", 13, "middle", "700");
      g.arrow(20, 90, 210, 90).arrow(25, 140, 25, 26); g.fn(t => exp(-0.25 * t) * sin(t), 0, PI, t => 25 + t * 52, v => 90 - v * 60, "blue", 40);
      g.dash(25 + PI * 52, 90, 25 + PI * 52, 110, "grey"); g.text(25 + PI * 52, 124, "i → 0, SCR off", "red", 11.5); g.text(80, 44, "i(t)", "blue", 13);
      g.text(340, 16, "Class F: line (natural)", "green", 13, "middle", "700");
      g.arrow(235, 90, 440, 90).arrow(240, 140, 240, 26); const X = t => 240 + t * 190 / (2 * PI);
      g.fn(sin, 0, 2 * PI, X, v => 90 - v * 50, "grey", 60, { strokeWidth: 1 }); g.fn(sin, PI / 3, PI, X, v => 90 - v * 50, "green", 30, { strokeWidth: 2.6 }); g.line(X(PI), 90, X(2 * PI), 90, "green", { strokeWidth: 2.6 });
      g.text(X(1.5 * PI), 112, "reverse ac voltage", "red", 11.5).text(X(1.5 * PI), 128, "for t<tspan font-size='9' dy='3'>c</tspan> = π/ω", "red", 11.5); return g.svg; },
    hwr() { const g = mk(450, 160);
      g.vsrc(44, 30, 120, "v<tspan font-size='9' dy='3'>s</tspan>"); diode(g, 44, 30, 120, 30, "blue"); g.line(120, 30, 150, 30).res(150, 30, 150, 120).line(150, 120, 44, 120); g.text(162, 80, "R", "black", 13, "start");
      const X = W(200, 230, 2), Y = v => 80 - v * 55; g.arrow(195, 80, 440, 80).arrow(200, 150, 200, 14); g.text(438, 96, "ωt", "black", 12, "end");
      g.fn(sin, 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 }); [0, 2 * PI].forEach(o => g.fn(sin, o, o + PI, X, Y, "blue", 40, { strokeWidth: 2.6 }));
      g.text(X(PI / 2), 18, "V<tspan font-size='9' dy='3'>m</tspan>", "blue", 12); g.text(320, 154, "V<tspan font-size='9' dy='3'>0</tspan> = V<tspan font-size='9' dy='3'>m</tspan>/π, 1 pulse", "blue", 12.5); return g.svg; },
    bridge() { const g = mk(450, 170); const T = [110, 20], L = [50, 80], R = [170, 80], B = [110, 140];
      diode(g, L[0], L[1], T[0], T[1], "blue"); diode(g, R[0], R[1], T[0], T[1], "blue"); diode(g, B[0], B[1], L[0], L[1], "red"); diode(g, B[0], B[1], R[0], R[1], "red");
      g.text(66, 42, "D<tspan font-size='9' dy='3'>1</tspan>", "blue", 12, "end").text(156, 42, "D<tspan font-size='9' dy='3'>3</tspan>", "blue", 12, "start").text(66, 126, "D<tspan font-size='9' dy='3'>4</tspan>", "red", 12, "end").text(156, 126, "D<tspan font-size='9' dy='3'>2</tspan>", "red", 12, "start");
      g.line(10, 80, L[0], L[1]).line(R[0], R[1], 200, 80); g.text(10, 72, "~", "red", 18, "start"); g.text(200, 72, "~", "red", 18, "end");
      g.line(T[0], T[1], 250, 20).res(250, 20, 250, 140).line(250, 140, B[0], B[1]); g.text(262, 84, "R", "black", 13, "start"); g.text(240, 34, "+", "red", 14).text(240, 136, "−", "red", 14);
      const X = W(300, 140, 2), Y = v => 110 - v * 70; g.arrow(296, 110, 445, 110).arrow(300, 115, 300, 30);
      g.fn(t => abs(sin(t)), 0, 4 * PI, X, Y, "blue", 120); g.text(370, 150, "2 pulses / cycle", "blue", 12.5); g.text(370, 166, "V<tspan font-size='9' dy='3'>0</tspan> = 2V<tspan font-size='9' dy='3'>m</tspan>/π", "blue", 12.5); return g.svg; },
    hwrl() { const g = mk(450, 175); const a = PI / 4, b = 1.25 * PI, X = W(40, 380, 2), Y = v => 90 - v * 60;
      g.arrow(30, 90, 440, 90).arrow(40, 170, 40, 14); g.text(438, 106, "ωt", "black", 12, "end");
      g.fn(sin, 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 });
      [0, 2 * PI].forEach(o => { g.fn(sin, o + a, o + b, X, Y, "red", 50, { strokeWidth: 2.6 }); g.line(X(o + b), Y(sin(b)), X(o + b), 90, "red"); });
      g.dash(X(a), 90, X(a), Y(sin(a)), "orange"); g.text(X(a) - 4, 106, "α", "orange", 14); g.text(X(b) + 6, 106, "β > π", "purple", 13, "start");
      g.poly([[X(PI), 90], [X(b), Y(sin(b))], [X(b), 90]], "red", { fill: "rgba(214,58,47,.3)", fillStyle: "solid" });
      g.text(X(PI) + 8, 150, "negative area (lowers V<tspan font-size='9' dy='3'>0</tspan>)", "red", 12, "start"); g.text(X(PI / 2), 22, "v<tspan font-size='9' dy='3'>o</tspan> (RL load)", "red", 12);
      g.text(X(2.6 * PI), 22, "FWD clamps v<tspan font-size='9' dy='3'>o</tspan> to 0 here", "green", 12); return g.svg; },
    fullconv() { const g = mk(450, 175); const a = PI / 3, X = W(40, 380, 2), Y = v => 90 - v * 62;
      g.arrow(30, 90, 440, 90).arrow(40, 170, 40, 14); g.text(438, 106, "ωt", "black", 12, "end");
      g.fn(sin, 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 }); g.fn(t => -sin(t), 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 });
      for (let k = 0; k < 4; k++) { const o = k * PI; g.fn(t => (k % 2 ? -sin(t) : sin(t)), o + a, o + PI + a, X, Y, "red", 40, { strokeWidth: 2.6 }); if (k < 3) g.line(X(o + PI + a), Y(-sin(a)), X(o + PI + a), Y(sin(a)), "red"); }
      g.dash(X(a), 90, X(a), Y(sin(a)), "orange"); g.text(X(a) - 2, 106, "α", "orange", 14);
      g.text(X(PI) + 50, 160, "−ve part (continuous i)", "red", 12, "start"); g.text(150, 14, "T<tspan font-size='9' dy='3'>1</tspan>T<tspan font-size='9' dy='3'>2</tspan> | T<tspan font-size='9' dy='3'>3</tspan>T<tspan font-size='9' dy='3'>4</tspan>", "blue", 12.5); g.text(360, 14, "V<tspan font-size='9' dy='3'>0</tspan> = (2V<tspan font-size='9' dy='3'>m</tspan>/π) cos α", "blue", 12.5); return g.svg; },
    semiconv() { const g = mk(450, 160); const a = PI / 3, X = W(40, 380, 2), Y = v => 110 - v * 85;
      g.arrow(30, 110, 440, 110).arrow(40, 150, 40, 14); g.text(438, 126, "ωt", "black", 12, "end");
      g.fn(t => abs(sin(t)), 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 });
      for (let k = 0; k < 4; k++) { const o = k * PI; g.fn(t => abs(sin(t)), o + a, o + PI, X, Y, "blue", 30, { strokeWidth: 2.6 }); g.line(X(o + a), 110, X(o + a), Y(sin(a)), "blue"); g.line(X(o), 110, X(o + a), 110, "green", { strokeWidth: 2.6 }); }
      g.text(X(a / 2), 126, "FWD", "green", 11.5); g.text(X(a) + 10, 126, "α", "orange", 14); g.text(330, 14, "no negative part", "blue", 12.5, "middle", "700"); g.text(300, 150, "V<tspan font-size='9' dy='3'>0</tspan> = (V<tspan font-size='9' dy='3'>m</tspan>/π)(1 + cos α)", "blue", 12.5); return g.svg; },
    convquad() { const g = mk(450, 130);
      quad(g, 70, 55, 36, "half-wave / semi", [1]); quad(g, 225, 55, 36, "full converter", [1, 4]); quad(g, 380, 55, 36, "dual converter", [1, 2, 3, 4]);
      g.text(225 + 40, 80, "α > 90°", "red", 10.5, "start"); g.text(225 + 40, 28, "α < 90°", "green", 10.5, "start"); return g.svg; },
    overlap() { const g = mk(450, 160); const a = PI / 4, m = PI / 6, X = W(40, 380, 1.5), Y = v => 110 - v * 85;
      g.arrow(30, 110, 440, 110).arrow(40, 150, 40, 10); g.text(438, 126, "ωt", "black", 12, "end");
      g.fn(t => abs(sin(t)), 0, 3 * PI, X, Y, "grey", 120, { strokeWidth: 1 });
      for (let k = 0; k < 3; k++) { const o = k * PI; g.line(X(o + a), 110, X(o + a + m), 110, "red", { strokeWidth: 2.8 }); g.fn(t => abs(sin(t)), o + a + m, o + PI + a, X, Y, "blue", 30, { strokeWidth: 2.6 }); g.line(X(o + PI + a), Y(abs(sin(a))), X(o + PI + a), 110, "blue"); }
      g.text(X(a + m / 2), 130, "μ", "red", 15); g.text(X(a + m / 2), 146, "v<tspan font-size='9' dy='3'>o</tspan> = 0 (overlap)", "red", 11.5); g.text(320, 20, "source inductance L<tspan font-size='9' dy='3'>s</tspan>", "purple", 12.5); return g.svg; },
    threeph() { const g = mk(450, 165); const X = W(40, 390, 1), Y = v => 150 - v * 70;
      g.arrow(30, 150, 440, 150).arrow(40, 158, 40, 8); g.text(438, 164, "ωt", "black", 12, "end");
      const lines = [0, 1, 2, 3, 4, 5].map(k => t => sin(t - k * PI / 3));
      lines.forEach((f, k) => g.fn(t => max(0, f(t)), 0, 2 * PI, X, Y, ["red", "#c99400", "blue", "red", "#c99400", "blue"][k], 90, { strokeWidth: .9 }));
      g.fn(t => max(...lines.map(f => f(t))), 0, 2 * PI, X, Y, "purple", 180, { strokeWidth: 2.8 });
      g.dash(40, Y(1), 430, Y(1), "grey").dash(40, Y(0.866), 430, Y(0.866), "grey"); g.text(436, Y(1) + 4, "V<tspan font-size='9' dy='3'>ml</tspan>", "grey", 11, "end"); g.text(436, Y(.866) + 14, "0.866", "grey", 10.5, "end");
      g.text(230, 22, "6 pulses / cycle · ripple 6f", "purple", 13, "middle", "700"); g.text(230, 40, "V<tspan font-size='9' dy='3'>0</tspan> = (3V<tspan font-size='9' dy='3'>ml</tspan>/π) cos α", "purple", 12.5); return g.svg; },
    chopper() { const g = mk(450, 165);
      g.vsrc(44, 40, 130, "V<tspan font-size='9' dy='3'>s</tspan>"); g.line(44, 40, 60, 40); sw(g, 60, 40, 120, 40, "CH"); g.line(120, 40, 140, 40).dot(140, 40);
      diode(g, 140, 130, 140, 40, "green"); g.text(152, 90, "FD", "green", 11.5, "start"); g.line(140, 40, 180, 40).ind(180, 40, 230, 40, "purple").line(230, 40, 230, 50).res(230, 50, 230, 130).line(230, 130, 44, 130);
      g.text(242, 94, "R", "black", 12, "start"); g.text(205, 28, "L", "purple", 12);
      const y0 = 140; g.arrow(270, y0, 445, y0).arrow(280, y0, 280, 30); g.text(443, y0 + 15, "t", "black", 12, "end");
      for (let k = 0; k < 3; k++) { const x = 280 + k * 55; g.path([[x, y0], [x, 60], [x + 22, 60], [x + 22, y0], [x + 55, y0]], "blue"); }
      g.dash(280, 90, 445, 90, "red"); g.text(444, 86, "V<tspan font-size='9' dy='3'>0</tspan> = αV<tspan font-size='9' dy='3'>s</tspan>", "red", 11.5, "end");
      g.text(291, 54, "T<tspan font-size='9' dy='3'>on</tspan>", "green", 11.5).text(318, 54, "T<tspan font-size='9' dy='3'>off</tspan>", "grey", 11.5); g.text(268, 64, "V<tspan font-size='9' dy='3'>s</tspan>", "blue", 11.5, "end"); return g.svg; },
    chopquad() { const g = mk(450, 125);
      quad(g, 48, 52, 28, "A", [1]); quad(g, 136, 52, 28, "B", [2]); quad(g, 224, 52, 28, "C", [1, 2]); quad(g, 312, 52, 28, "D", [1, 4]); quad(g, 400, 52, 28, "E", [1, 2, 3, 4]); return g.svg; },
    buck() { const g = mk(450, 165);
      g.vsrc(44, 40, 130, "V<tspan font-size='9' dy='3'>s</tspan>"); g.line(44, 40, 50, 40); sw(g, 50, 40, 100, 40, "S"); g.line(100, 40, 120, 40).dot(120, 40); diode(g, 120, 130, 120, 40, "green");
      g.ind(120, 40, 185, 40, "purple").line(185, 40, 200, 40).cap(200, 40, 200, 130, "blue").line(200, 40, 240, 40).res(240, 40, 240, 130).line(240, 130, 44, 130); g.text(152, 28, "L", "purple", 12).text(212, 92, "C", "blue", 12, "start").text(252, 92, "R", "black", 12, "start");
      g.text(130, 158, "Buck: V<tspan font-size='9' dy='3'>0</tspan> = αV<tspan font-size='9' dy='3'>s</tspan>", "blue", 13, "middle", "700");
      const y0 = 120; g.arrow(285, y0, 445, y0).arrow(295, y0, 295, 26); g.text(443, y0 + 15, "t", "black", 12, "end"); g.text(300, 22, "i<tspan font-size='9' dy='3'>L</tspan>", "purple", 12, "start");
      const pts = []; for (let k = 0; k < 3; k++) { const x = 295 + k * 48; pts.push([x, 85], [x + 28, 45]); } pts.push([295 + 144, 85]); g.path(pts, "purple");
      g.dash(295, 65, 445, 65, "grey"); g.text(444, 61, "I<tspan font-size='9' dy='3'>L</tspan> = I<tspan font-size='9' dy='3'>0</tspan>", "grey", 11, "end"); g.text(375, 142, "ΔI<tspan font-size='9' dy='3'>L</tspan> peak-to-peak", "purple", 11.5); return g.svg; },
    boost() { const g = mk(450, 140);
      g.vsrc(44, 30, 110, "V<tspan font-size='9' dy='3'>s</tspan>"); g.line(44, 30, 56, 30).ind(56, 30, 110, 30, "purple").line(110, 30, 130, 30).dot(130, 30); sw(g, 130, 30, 130, 110, "S");
      diode(g, 130, 30, 190, 30, "green"); g.line(190, 30, 210, 30).cap(210, 30, 210, 110, "blue").line(210, 30, 250, 30).res(250, 30, 250, 110).line(250, 110, 44, 110);
      g.text(130, 132, "Boost: V<tspan font-size='9' dy='3'>0</tspan> = V<tspan font-size='9' dy='3'>s</tspan>/(1 − α)", "blue", 13, "middle", "700");
      g.text(370, 40, "S on: L stores", "purple", 12.5).text(370, 60, "S off: L + V<tspan font-size='9' dy='3'>s</tspan> feed load", "green", 12.5).text(370, 88, "output > input", "red", 12.5, "middle", "700"); return g.svg; },
    buckboost() { const g = mk(450, 140);
      g.vsrc(44, 30, 110, "V<tspan font-size='9' dy='3'>s</tspan>"); g.line(44, 30, 54, 30); sw(g, 54, 30, 100, 30, "S"); g.line(100, 30, 120, 30).dot(120, 30).ind(120, 30, 120, 110, "purple");
      diode(g, 190, 30, 120, 30, "green"); g.line(190, 30, 210, 30).cap(210, 30, 210, 110, "blue").line(210, 30, 250, 30).res(250, 30, 250, 110).line(250, 110, 44, 110);
      g.text(262, 44, "−", "red", 15, "start").text(262, 104, "+", "red", 15, "start"); g.text(140, 132, "Buck–boost: V<tspan font-size='9' dy='3'>0</tspan> = −αV<tspan font-size='9' dy='3'>s</tspan>/(1 − α)", "blue", 13, "middle", "700");
      g.text(370, 48, "polarity reversed", "red", 12.5, "middle", "700").text(370, 70, "α < 0.5 → buck", "green", 12.5).text(370, 90, "α > 0.5 → boost", "purple", 12.5); return g.svg; },
    vratio() { const g = mk(450, 170); const X = a => 50 + a * 330, Y = r => 150 - r * 32;
      g.axes(50, 150, 370, 140, "α", "V<tspan font-size='9' dy='3'>0</tspan>/V<tspan font-size='9' dy='3'>s</tspan>");
      g.fn(a => a, 0, 1, X, Y, "blue", 20); g.fn(a => 1 / (1 - a), 0, 0.77, X, Y, "red", 40); g.fn(a => a / (1 - a), 0, 0.81, X, Y, "green", 40);
      [1, 2, 3, 4].forEach(r => g.text(44, Y(r) + 4, r, "grey", 11, "end")); g.dash(X(.5), 150, X(.5), Y(1), "grey"); g.text(X(.5), 166, "0.5", "grey", 11); g.text(X(1), 166, "1", "grey", 11);
      g.text(X(1) + 6, Y(1) + 4, "buck", "blue", 12.5, "start"); g.text(X(.77) + 6, Y(4.3) + 4, "boost", "red", 12.5, "start"); g.text(X(.81) + 6, Y(4.2) + 18, "buck–boost", "green", 12.5, "start"); return g.svg; },
    inv1() { const g = mk(450, 170);
      g.vsrc(44, 30, 140, "V<tspan font-size='9' dy='3'>s</tspan>"); g.line(44, 30, 210, 30).line(44, 140, 210, 140);
      sw(g, 90, 30, 90, 85, "S1"); sw(g, 90, 85, 90, 140, "S4"); sw(g, 190, 30, 190, 85, "S3"); sw(g, 190, 85, 190, 140, "S2");
      g.line(90, 85, 120, 85).rect(120, 75, 40, 20, "red").line(160, 85, 190, 85); g.text(140, 70, "load", "red", 11.5); g.dot(90, 85).dot(190, 85);
      const y0 = 90, X = W(250, 185, 2); g.arrow(245, y0, 445, y0).arrow(250, 160, 250, 20); g.text(443, y0 + 15, "ωt", "black", 12, "end");
      g.fn(sin, 0, 4 * PI, X, v => y0 - v * 50 * 4 / PI, "grey", 80, { strokeWidth: 1 });
      g.path([[250, 40], [X(PI), 40], [X(PI), 140], [X(2 * PI), 140], [X(2 * PI), 40], [X(3 * PI), 40], [X(3 * PI), 140], [X(4 * PI), 140]], "blue");
      g.text(X(PI / 2), 34, "S1S2", "green", 11).text(X(1.5 * PI), 156, "S3S4", "green", 11); g.text(254, 36, "+V<tspan font-size='9' dy='3'>s</tspan>", "blue", 11, "start"); g.text(350, 18, "fundamental peak 4V<tspan font-size='9' dy='3'>s</tspan>/π", "grey", 11.5); return g.svg; },
    inv180() { const g = mk(450, 205); const X = W(40, 390, 1);
      const step = (y0, h, seq, c, lab) => { g.arrow(30, y0, 440, y0, "grey").text(34, y0 - 2 * h - 8, lab, c, 12, "start", "700"); const p = []; seq.forEach((v, k) => { p.push([X(k * PI / 3), y0 - v * h], [X((k + 1) * PI / 3), y0 - v * h]); }); g.path(p, c); };
      step(68, 20, [1, 2, 1, -1, -2, -1], "blue", "v<tspan font-size='9' dy='3'>aN</tspan> (phase): 6-step, ±V<tspan font-size='9' dy='3'>s</tspan>/3, ±2V<tspan font-size='9' dy='3'>s</tspan>/3");
      step(165, 20, [1, 1, 0, -1, -1, 0], "red", "v<tspan font-size='9' dy='3'>ab</tspan> (line): quasi-square 120°, ±V<tspan font-size='9' dy='3'>s</tspan>");
      for (let k = 1; k < 6; k++) g.dash(X(k * PI / 3), 26, X(k * PI / 3), 192, "grey"); g.text(X(PI / 6), 202, "60° steps", "grey", 11); return g.svg; },
    spwm() { const g = mk(450, 175); const X = t => 30 + t * 400, Y = v => 60 - v * 40, M = 0.8, N = 9;
      const tri = t => { const u = (t * N) % 1; return u < .5 ? 4 * u - 1 : 3 - 4 * u; };
      g.arrow(24, 60, 440, 60, "grey"); g.fn(tri, 0, 1, X, Y, "grey", 9 * 8, { strokeWidth: 1, roughness: .2 }); g.fn(t => M * sin(2 * PI * t), 0, 1, X, Y, "red", 80);
      g.text(36, 14, "reference (sine, f<tspan font-size='9' dy='3'>r</tspan>) vs carrier (triangle, f<tspan font-size='9' dy='3'>c</tspan>)", "black", 12, "start");
      const y0 = 150, p = []; let prev = null; for (let i = 0; i <= 600; i++) { const t = i / 600, v = M * sin(2 * PI * t) > tri(t) ? 1 : -1; if (prev !== null && v !== prev) p.push([X(t), y0 - prev * 22]); p.push([X(t), y0 - v * 22]); prev = v; }
      g.arrow(24, y0, 440, y0, "grey"); g.path(p, "blue", { strokeWidth: 1.6, roughness: .2 }); g.text(436, y0 - 30, "v<tspan font-size='9' dy='3'>o</tspan>", "blue", 12, "end");
      g.text(230, 106, "M = V<tspan font-size='9' dy='3'>r</tspan>/V<tspan font-size='9' dy='3'>c</tspan>,  m<tspan font-size='9' dy='3'>f</tspan> = f<tspan font-size='9' dy='3'>c</tspan>/f<tspan font-size='9' dy='3'>r</tspan>", "purple", 12.5); return g.svg; },
    csi() { const g = mk(450, 150);
      g.vsrc(44, 30, 120, "V<tspan font-size='9' dy='3'>dc</tspan>"); g.line(44, 30, 56, 30).ind(56, 30, 110, 30, "purple"); g.text(75, 18, "large L → constant I", "purple", 11.5);
      g.line(110, 30, 230, 30).line(44, 120, 230, 120); sw(g, 150, 30, 150, 75, "T1"); sw(g, 150, 75, 150, 120, "T4"); sw(g, 230, 30, 230, 75, "T3"); sw(g, 230, 75, 230, 120, "T2");
      g.line(150, 75, 175, 75).cap(175, 75, 205, 75, "blue").line(205, 75, 230, 75); g.text(190, 62, "C load", "blue", 11);
      const y0 = 80, X = t => 270 + t * 170 / (4 * PI); g.arrow(265, y0, 445, y0).arrow(270, 140, 270, 20);
      g.path([[270, 50], [X(PI), 50], [X(PI), 110], [X(2 * PI), 110], [X(2 * PI), 50], [X(3 * PI), 50], [X(3 * PI), 110], [X(4 * PI), 110]], "red"); g.text(355, 38, "i<tspan font-size='9' dy='3'>o</tspan> square (fixed)", "red", 11.5); g.text(355, 140, "v<tspan font-size='9' dy='3'>o</tspan> depends on load", "blue", 11.5); return g.svg; },
    acvc() { const g = mk(450, 160); const a = PI / 3, X = W(40, 390, 2), Y = v => 80 - v * 60;
      g.arrow(30, 80, 440, 80).arrow(40, 150, 40, 12); g.text(438, 96, "ωt", "black", 12, "end");
      g.fn(sin, 0, 4 * PI, X, Y, "grey", 120, { strokeWidth: 1 });
      for (let k = 0; k < 4; k++) { const o = k * PI; g.fn(sin, o + a, o + PI, X, Y, k % 2 ? "green" : "blue", 30, { strokeWidth: 2.6 }); g.line(X(o + a), 80, X(o + a), Y(sin(o + a)), k % 2 ? "green" : "blue"); }
      g.text(X(a) - 2, 96, "α", "orange", 14); g.text(X(PI / 2), 14, "T<tspan font-size='9' dy='3'>1</tspan>", "blue", 12).text(X(1.5 * PI), 156, "T<tspan font-size='9' dy='3'>2</tspan>", "green", 12);
      g.text(330, 150, "same frequency, V<tspan font-size='9' dy='3'>rms</tspan> ↓ as α ↑", "purple", 12); return g.svg; },
    integral() { const g = mk(450, 120); const X = W(30, 400, 5), Y = v => 60 - v * 40;
      g.arrow(20, 60, 440, 60).arrow(30, 110, 30, 12);
      g.fn(sin, 0, 6 * PI, X, Y, "blue", 160); g.line(X(6 * PI), 60, X(10 * PI), 60, "blue", { strokeWidth: 2.4 }); g.fn(sin, 6 * PI, 10 * PI, X, Y, "grey", 120, { strokeWidth: .8 });
      g.line(30, 110, X(6 * PI), 110, "green").line(X(6 * PI), 110, X(10 * PI), 110, "red"); g.text(X(3 * PI), 106, "n cycles ON", "green", 12).text(X(8 * PI), 106, "m cycles OFF", "red", 12); return g.svg; },
    cyclo() { const g = mk(450, 150); const X = W(30, 400, 3), Y = v => 70 - v * 52;
      g.arrow(20, 70, 440, 70).arrow(30, 140, 30, 10); g.text(438, 86, "ωt", "black", 12, "end");
      g.fn(sin, 0, 6 * PI, X, Y, "grey", 160, { strokeWidth: 1 }); g.fn(t => abs(sin(t)), 0, 3 * PI, X, Y, "blue", 90, { strokeWidth: 2.6 }); g.fn(t => -abs(sin(t)), 3 * PI, 6 * PI, X, Y, "red", 90, { strokeWidth: 2.6 });
      g.fn(t => 0.7 * sin(t / 3), 0, 6 * PI, X, Y, "purple", 80, { strokeLineDash: [5, 5], strokeWidth: 1.4 }); g.text(X(1.5 * PI), 14, "P group", "blue", 12).text(X(4.5 * PI), 138, "N group", "red", 12); g.text(360, 26, "f<tspan font-size='9' dy='3'>o</tspan> = f<tspan font-size='9' dy='3'>s</tspan>/3", "purple", 13, "middle", "700"); return g.svg; },
    drivequad() { const g = mk(450, 175); const ox = 225, oy = 88;
      g.arrow(70, oy, 385, oy).arrow(ox, 168, ox, 8); g.text(383, oy + 16, "T", "black", 14, "end").text(ox - 6, 18, "ω", "black", 14, "end");
      g.text(305, 40, "I: forward motoring", "green", 12.5, "middle", "700").text(305, 58, "T +, ω +", "green", 11.5);
      g.text(145, 40, "II: forward braking", "red", 12.5, "middle", "700").text(145, 58, "T −, ω +", "red", 11.5);
      g.text(145, 128, "III: reverse motoring", "green", 12.5, "middle", "700").text(145, 146, "T −, ω −", "green", 11.5);
      g.text(305, 128, "IV: reverse braking", "red", 12.5, "middle", "700").text(305, 146, "T +, ω −", "red", 11.5);
      g.text(420, 60, "motoring:", "grey", 11).text(420, 74, "P = Tω > 0", "grey", 11).text(420, 110, "braking:", "grey", 11).text(420, 124, "P < 0", "grey", 11); return g.svg; },
    tspeed() { const g = mk(450, 160); const X = w => 50 + w * 160, Y = v => 140 - v * 95;
      g.axes(50, 140, 370, 130, "speed", ""); g.line(X(0), Y(1), X(1), Y(1), "blue", { strokeWidth: 2.4 }); g.fn(w => 1 / w, 1, 2.2, X, Y, "blue", 30);
      g.line(X(0), Y(0), X(1), Y(1), "red", { strokeWidth: 2.2 }); g.line(X(1), Y(1), X(2.2), Y(1), "red", { strokeWidth: 2.2, strokeLineDash: [6, 4] });
      g.dash(X(1), 140, X(1), Y(1), "grey"); g.text(X(1), 156, "base speed", "grey", 11.5);
      g.text(X(.5), Y(1.1), "torque (const.)", "blue", 12).text(X(1.7), Y(.72), "torque ∝ 1/ω", "blue", 12);
      g.text(X(.5), Y(.36), "power", "red", 12).text(X(1.6), Y(1.1), "power (const.)", "red", 12);
      g.text(X(.5), 156, "armature V control", "green", 11.5).text(X(1.7), 156, "field weakening", "purple", 11.5); return g.svg; },
    ups() { const g = mk(450, 120);
      g.text(14, 52, "AC", "black", 13, "start", "700"); g.arrow(36, 47, 54, 47); box(g, 54, 30, 80, 34, "Rectifier", "blue", 12); g.arrow(134, 47, 170, 47);
      box(g, 170, 30, 80, 34, "Inverter", "red", 12); g.arrow(250, 47, 276, 47); box(g, 276, 30, 60, 34, "Filter", "green", 12); g.arrow(336, 47, 366, 47); box(g, 366, 30, 70, 34, "Load", "purple", 12);
      g.line(152, 47, 152, 84); box(g, 120, 84, 64, 28, "Battery", "orange", 11.5); g.text(330, 96, "online (no-break) UPS", "red", 12.5, "middle", "700"); g.text(330, 112, "inverter always feeds load", "grey", 11.5); return g.svg; }
  });
})();
