// Hand-drawn figures for the Digital Electronics notebook (uses the shared helpers from figs.js).
(function () {
  const { mk, INK } = NB;
  let sd = 501;
  const OV = (s) => `<tspan text-decoration="overline">${s}</tspan>`;
  const P = (g, d, c = "black", e) => { g.svg.appendChild(g.rc.path(d, Object.assign({ stroke: INK[c] || c, strokeWidth: 1.7, roughness: 0.5, bowing: 0.4, seed: sd++ }, e || {}))); return g; };

  // Gate symbol: type AND OR NOT BUF NAND NOR XOR XNOR; (x, y) = top-left of the body; returns output point.
  function gate(g, type, x, y, h = 36, c = "blue", nIn = 2, label = true) {
    const w = h, inv = /^(NOT|NAND|NOR|XNOR)$/.test(type), base = type.replace(/^N(?!OT)/, "").replace("XN", "X");
    let back = x;
    if (base === "AND") P(g, `M${x} ${y} L${x + w / 2} ${y} A${h / 2} ${h / 2} 0 0 1 ${x + w / 2} ${y + h} L${x} ${y + h} Z`, c);
    else if (base === "OR" || base === "XOR" || type === "XOR" || type === "XNOR") {
      P(g, `M${x} ${y} Q${x + w * .32} ${y + h / 2} ${x} ${y + h} Q${x + w * .62} ${y + h} ${x + w} ${y + h / 2} Q${x + w * .62} ${y} ${x} ${y} Z`, c);
      back = x + w * .18;
      if (type === "XOR" || type === "XNOR") P(g, `M${x - 6} ${y} Q${x + w * .32 - 6} ${y + h / 2} ${x - 6} ${y + h}`, c);
    } else P(g, `M${x} ${y} L${x + w * .85} ${y + h / 2} L${x} ${y + h} Z`, c); // NOT / BUF
    const ox = (base === "NOT" || base === "BUF" || type === "NOT") ? x + w * .85 : x + w;
    let end = ox;
    if (inv) { g.circle(ox + 4.5, y + h / 2, 9, c); end = ox + 9; }
    const ins = type === "NOT" || type === "BUF" ? [y + h / 2] : nIn === 3 ? [y + h * .2, y + h / 2, y + h * .8] : [y + h * .28, y + h * .72];
    const lead = type === "XOR" || type === "XNOR" ? 6 : 0;
    ins.forEach((yy) => g.line(x - 16 - lead, yy, back - (lead ? 6 : 0) + (base === "AND" || type === "NOT" || type === "BUF" ? 0 : 3), yy, "black"));
    g.line(end, y + h / 2, end + 14, y + h / 2, "black");
    if (label) g.text(x + w / 2 - 2, y + h + 16, type, c, 12, "middle", "700");
    return { x: end + 14, y: y + h / 2, ins: ins.map((yy) => [x - 16 - lead, yy]) };
  }
  // Square-wave helper: bits drawn as a digital waveform.
  function wave(g, x, y, bits, cw, hgt, c = "blue") {
    const pts = []; let px = x;
    bits.forEach((b, i) => { const yy = b ? y - hgt : y; if (i) pts.push([px, pts[pts.length - 1][1]]); pts.push([px, yy]); px += cw; pts.push([px, yy]); });
    return g.path(pts, c, { strokeWidth: 2 });
  }
  function box(g, x, y, w, h, title, c = "blue", size = 13) { g.rect(x, y, w, h, c); if (title) g.text(x + w / 2, y + h / 2 + 5, title, c, size, "middle", "700"); return g; }
  function ff(g, x, y, name, ins, c = "purple") { // flip-flop box with clock triangle
    box(g, x, y, 62, 74, "", c); g.text(x + 31, y - 6, name, c, 13, "middle", "700");
    ins.forEach((s, i) => { const yy = y + 16 + i * (ins.length === 3 ? 21 : 42); if (s === ">") { g.line(x, yy - 6, x + 9, yy, c).line(x + 9, yy, x, yy + 6, c); g.line(x - 16, yy, x, yy, "black"); g.text(x + 14, yy + 4, "CLK", c, 10, "start"); } else { g.line(x - 16, yy, x, yy, "black"); g.text(x + 6, yy + 5, s, c, 13, "start", "700"); } });
    g.line(x + 62, y + 16, x + 76, y + 16, "black").text(x + 56, y + 21, "Q", c, 13, "end", "700");
    g.line(x + 62, y + 58, x + 76, y + 58, "black").text(x + 56, y + 63, OV("Q"), c, 13, "end", "700");
    return g;
  }

  NB.add({
    dcover() { const g = mk(440, 190);
      gate(g, "AND", 40, 20, 36, "blue"); gate(g, "OR", 40, 82, 36, "red"); gate(g, "XOR", 150, 50, 36, "purple");
      g.line(110, 38, 126, 38).line(126, 38, 126, 60).line(126, 60, 134, 60); g.line(110, 100, 126, 100).line(126, 100, 126, 78).line(126, 78, 128, 78);
      ff(g, 250, 36, "D flip-flop", ["D", ">"], "green");
      g.line(200, 68, 220, 68).line(220, 68, 220, 52).line(220, 52, 234, 52);
      wave(g, 30, 178, [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1], 31, 22, "orange"); g.text(410, 150, "CLK", "orange", 13, "start");
      g.text(345, 30, "1 0 1 1", "red", 18, "start", "700"); return g.svg; },
    // ---------------- Ch1 number systems ----------------
    weights() { const g = mk(450, 130);
      const lab = ["2<tspan dy='-6' font-size='10'>3</tspan>", "2<tspan dy='-6' font-size='10'>2</tspan>", "2<tspan dy='-6' font-size='10'>1</tspan>", "2<tspan dy='-6' font-size='10'>0</tspan>", "2<tspan dy='-6' font-size='10'>−1</tspan>", "2<tspan dy='-6' font-size='10'>−2</tspan>"];
      const val = ["8", "4", "2", "1", "0.5", "0.25"], bits = ["1", "1", "0", "1", "1", "0"];
      lab.forEach((l, i) => { const x = 30 + i * 62 + (i > 3 ? 18 : 0); g.rect(x, 40, 50, 40, i < 4 ? "blue" : "green"); g.text(x + 25, 68, bits[i], "black", 22, "middle", "700"); g.text(x + 25, 30, l, i < 4 ? "blue" : "green", 15); g.text(x + 25, 100, val[i], "red", 14); });
      g.dot(290, 78, "red"); g.text(288, 122, "(1101.10)<tspan dy='4' font-size='10'>2</tspan><tspan dy='-4'> = 8+4+1+0.5 = 13.5</tspan>", "purple", 15);
      g.text(30, 122, "MSB", "blue", 12, "start").text(420, 122, "LSB", "green", 12, "end"); return g.svg; },
    divide() { const g = mk(440, 150);
      const rows = [["2 | 13", "1"], ["2 | 6", "0"], ["2 | 3", "1"], ["2 | 1", "1"], ["   0", ""]];
      rows.forEach((r, i) => { g.text(60, 25 + i * 26, r[0], "black", 16, "start"); if (r[1]) g.text(150, 25 + i * 26, r[1], "red", 17, "middle", "700"); });
      g.arrow(175, 108, 175, 14, "red"); g.text(190, 20, "read upward (MSB last)", "red", 13, "start"); g.text(190, 110, "first remainder = LSB", "red", 13, "start");
      g.text(250, 62, "(13)<tspan dy='4' font-size='10'>10</tspan><tspan dy='-4'> = (1101)</tspan><tspan dy='4' font-size='10'>2</tspan>", "blue", 17, "start", "700");
      g.text(60, 145, "fraction: × 2, take integers top → down", "green", 13, "start"); return g.svg; },
    // ---------------- Ch2 gates ----------------
    gates() { const g = mk(450, 205);
      const list = [["AND", "Y = AB"], ["OR", "Y = A + B"], ["NOT", "Y = " + OV("A")], ["XOR", "Y = A ⊕ B"], ["NAND", "Y = " + OV("AB")], ["NOR", "Y = " + OV("A + B")], ["BUF", "Y = A"], ["XNOR", "Y = A ⊙ B"]];
      list.forEach(([t, f], i) => { const col = i % 4, row = Math.floor(i / 4), x = 30 + col * 108, y = 14 + row * 100; gate(g, t, x, y, 34, ["blue", "red", "green", "purple"][col]); g.text(x + 24, y + 70, f, "black", 12); });
      return g.svg; },
    nandu() { const g = mk(450, 165);
      // NOT from NAND
      let o = gate(g, "NAND", 34, 18, 32, "red", 2, false); g.line(18, 27, 18, 43).line(4, 34, 18, 34); g.text(4, 28, "A", "black", 13, "start"); g.text(o.x + 4, o.y + 4, OV("A"), "red", 13, "start"); g.text(60, 70, "NOT = 1 NAND", "red", 12);
      // AND from NAND
      o = gate(g, "NAND", 170, 18, 32, "blue", 2, false); const o2 = gate(g, "NAND", 250, 18, 32, "blue", 2, false); g.line(o.x, o.y, 230, o.y).line(230, 27, 230, 43); g.text(o2.x + 4, o2.y + 4, "AB", "blue", 13, "start"); g.text(240, 70, "AND = 2 NAND", "blue", 12);
      // OR from NAND
      const a = gate(g, "NAND", 70, 95, 26, "green", 2, false), b = gate(g, "NAND", 70, 132, 26, "green", 2, false); g.line(54, 102, 54, 114).line(54, 139, 54, 151);
      const c = gate(g, "NAND", 160, 112, 30, "green", 2, false); g.line(a.x, a.y, 138, a.y).line(138, a.y, 138, 120).line(138, 120, 144, 120); g.line(b.x, b.y, 138, b.y).line(138, b.y, 138, 134).line(138, 134, 144, 134);
      g.text(c.x + 4, c.y + 4, "A + B", "green", 13, "start"); g.text(300, 112, "OR = 3 NAND", "green", 13, "start");
      g.text(300, 136, "NOR = 4, XOR = 4", "purple", 12, "start"); g.text(300, 154, "XNOR = 5 NAND", "purple", 12, "start"); return g.svg; },
    // ---------------- Ch3 Boolean ----------------
    demorgan() { const g = mk(450, 150);
      gate(g, "NAND", 40, 20, 36, "blue", 2, false); g.text(150, 44, "=", "black", 24);
      // bubbled OR
      gate(g, "OR", 210, 20, 36, "blue", 2, false); g.circle(200, 30, 9, "blue").circle(200, 46, 9, "blue");
      g.text(60, 80, OV("A·B") + " = " + OV("A") + " + " + OV("B"), "blue", 15);
      gate(g, "NOR", 40, 92, 36, "red", 2, false); g.text(150, 116, "=", "black", 24);
      gate(g, "AND", 210, 92, 36, "red", 2, false); g.circle(200, 102, 9, "red").circle(200, 118, 9, "red");
      g.text(330, 46, "NAND ≡ bubbled OR", "blue", 13, "start"); g.text(330, 118, "NOR ≡ bubbled AND", "red", 13, "start");
      g.text(60, 147, OV("A + B") + " = " + OV("A") + " · " + OV("B"), "red", 15); return g.svg; },
    // ---------------- Ch4 K-map ----------------
    kmap4() { const g = mk(440, 200);
      const x0 = 120, y0 = 40, s = 38, cols = ["00", "01", "11", "10"], m = [[0, 1, 3, 2], [4, 5, 7, 6], [12, 13, 15, 14], [8, 9, 11, 10]];
      for (let i = 0; i <= 4; i++) { g.line(x0, y0 + i * s, x0 + 4 * s, y0 + i * s, "black"); g.line(x0 + i * s, y0, x0 + i * s, y0 + 4 * s, "black"); }
      cols.forEach((c, i) => { g.text(x0 + i * s + s / 2, y0 - 8, c, "red", 13); g.text(x0 - 16, y0 + i * s + s / 2 + 5, c, "blue", 13); });
      g.text(x0 - 30, y0 - 18, "AB \\ CD", "purple", 12, "middle");
      m.forEach((r, i) => r.forEach((n, j) => g.text(x0 + j * s + s - 5, y0 + i * s + 12, n, "grey", 9, "end")));
      const ones = [1, 5, 13, 9, 0, 2, 8, 10, 7]; m.forEach((r, i) => r.forEach((n, j) => { if (ones.includes(n)) g.text(x0 + j * s + s / 2, y0 + i * s + s / 2 + 7, "1", "black", 17, "middle", "700"); }));
      g.rect(x0 + s + 5, y0 + 4, s - 10, 4 * s - 8, "green", { strokeWidth: 2 });
      // corners
      [[0, 0], [0, 3], [3, 0], [3, 3]].forEach(([i, j]) => g.circle(x0 + j * s + s / 2, y0 + i * s + s / 2, 26, "red"));
      g.text(290, 60, "green quad: " + OV("C") + "D", "green", 14, "start"); g.text(290, 85, "red 4 corners: " + OV("B") + OV("D"), "red", 14, "start");
      g.text(290, 110, "cell 7 alone? pair 5–7:", "purple", 13, "start"); g.text(290, 130, OV("A") + "BD", "purple", 14, "start");
      g.text(290, 160, "Gray order 00 01 11 10", "orange", 13, "start"); g.text(290, 180, "→ wrap-around edges", "orange", 13, "start");
      g.circle(x0 + 1.5 * s + s / 2 - 2, y0 + 1 * s + s / 2, 30, "purple"); return g.svg; },
    kmap3() { const g = mk(440, 140);
      const x0 = 90, y0 = 36, s = 40;
      for (let i = 0; i <= 2; i++) g.line(x0, y0 + i * s, x0 + 4 * s, y0 + i * s, "black"); for (let i = 0; i <= 4; i++) g.line(x0 + i * s, y0, x0 + i * s, y0 + 2 * s, "black");
      ["00", "01", "11", "10"].forEach((c, i) => g.text(x0 + i * s + s / 2, y0 - 8, c, "red", 13)); ["0", "1"].forEach((c, i) => g.text(x0 - 14, y0 + i * s + s / 2 + 5, c, "blue", 13));
      g.text(x0 - 26, y0 - 14, "A \\ BC", "purple", 12);
      const m = [[0, 1, 3, 2], [4, 5, 7, 6]]; m.forEach((r, i) => r.forEach((n, j) => g.text(x0 + j * s + s - 4, y0 + i * s + 12, "m" + n, "grey", 9, "end")));
      g.text(268, 52, "adjacent cells differ", "green", 13, "start").text(268, 72, "in ONE variable only", "green", 13, "start");
      g.text(268, 100, "2 cells → 1 literal out", "blue", 13, "start").text(268, 120, "4 cells → 2 literals out", "blue", 13, "start");
      return g.svg; },
    // ---------------- Ch5 combinational ----------------
    ha() { const g = mk(440, 150);
      const s = gate(g, "XOR", 120, 16, 36, "blue", 2, false), c = gate(g, "AND", 120, 82, 36, "red", 2, false);
      g.line(40, 26, 98, 26).line(40, 62, 98, 62); g.text(32, 31, "A", "black", 15, "end").text(32, 67, "B", "black", 15, "end");
      g.dot(70, 26).line(70, 26, 70, 92).line(70, 92, 104, 92); g.dot(84, 62).line(84, 62, 84, 108).line(84, 108, 104, 108);
      g.line(98, 26, 98, 26); g.text(s.x + 6, s.y + 5, "S = A ⊕ B", "blue", 15, "start"); g.text(c.x + 6, c.y + 5, "C = A·B", "red", 15, "start");
      g.text(120, 145, "Half adder: 1 XOR + 1 AND", "purple", 13); return g.svg; },
    rca() { const g = mk(450, 150);
      for (let i = 0; i < 4; i++) { const x = 330 - i * 100; box(g, x, 40, 64, 50, "FA" + i, ["blue", "red", "green", "purple"][i]); g.line(x + 20, 22, x + 20, 40).line(x + 44, 22, x + 44, 40); g.text(x + 20, 17, "A" + i, "black", 11).text(x + 44, 17, "B" + i, "black", 11); g.line(x + 32, 90, x + 32, 108); g.text(x + 32, 122, "S" + i, "black", 12); if (i < 3) g.arrow(x, 65, x - 36, 65, "orange"); }
      g.arrow(420, 65, 394, 65, "orange"); g.text(428, 70, "C<tspan dy='4' font-size='9'>0</tspan>", "orange", 12, "start");
      g.arrow(30, 65, 8, 65, "orange"); g.text(14, 58, "C<tspan dy='4' font-size='9'>4</tspan>", "orange", 12);
      g.text(225, 146, "carry ripples → delay = n × t(carry)", "red", 12); return g.svg; },
    mux() { const g = mk(440, 170);
      g.poly([[150, 20], [230, 45], [230, 125], [150, 150]], "blue");
      ["I0", "I1", "I2", "I3"].forEach((s, i) => { const y = 44 + i * 27; g.line(100, y, 150, y, "black"); g.text(94, y + 5, s, "black", 13, "end"); });
      g.line(230, 85, 280, 85, "black"); g.text(286, 90, "Y", "black", 15, "start");
      g.line(180, 141, 180, 165, "black").line(205, 133, 205, 165, "black"); g.text(172, 167, "S1", "red", 12, "end"); g.text(213, 167, "S0", "red", 12, "start");
      g.text(190, 90, "4:1", "blue", 15, "middle", "700");
      g.text(300, 30, "Y = " + OV("S1") + OV("S0") + "I0 + " + OV("S1") + "S0 I1", "purple", 12, "start"); g.text(300, 50, "   + S1" + OV("S0") + "I2 + S1S0 I3", "purple", 12, "start");
      g.text(300, 120, "2<tspan dy='-6' font-size='9'>n</tspan><tspan dy='6'></tspan> inputs → n selects", "green", 13, "start"); return g.svg; },
    dec() { const g = mk(440, 160);
      box(g, 150, 20, 90, 120, "2:4", "red", 15);
      g.line(100, 55, 150, 55).line(100, 105, 150, 105); g.text(94, 60, "A1", "black", 13, "end").text(94, 110, "A0", "black", 13, "end");
      ["D0 = " + OV("A1") + OV("A0"), "D1 = " + OV("A1") + "A0", "D2 = A1" + OV("A0"), "D3 = A1A0"].forEach((s, i) => { const y = 36 + i * 28; g.line(240, y, 285, y); g.text(292, y + 5, s, "blue", 13, "start"); });
      g.line(195, 140, 195, 156); g.text(205, 156, "EN", "green", 12, "start"); g.text(60, 150, "n in → 2<tspan dy='-6' font-size='9'>n</tspan><tspan dy='6'></tspan> minterms", "purple", 12); return g.svg; },
    seg7() { const g = mk(400, 160);
      const x = 70, y = 20, w = 60, h = 55, c = "red";
      const segs = { a: [x, y, x + w, y], b: [x + w, y, x + w, y + h], c: [x + w, y + h, x + w, y + 2 * h], d: [x, y + 2 * h, x + w, y + 2 * h], e: [x, y + h, x, y + 2 * h], f: [x, y, x, y + h], g: [x, y + h, x + w, y + h] };
      Object.entries(segs).forEach(([k, s]) => { g.line(s[0], s[1], s[2], s[3], c, { strokeWidth: 5, roughness: .3 }); const mx = (s[0] + s[2]) / 2, my = (s[1] + s[3]) / 2; g.text(mx + (s[0] === s[2] ? (s[0] === x ? -12 : 12) : 0), my + (s[1] === s[3] ? (k === "g" ? -6 : k === "a" ? -6 : 18) : 5), k, "blue", 14); });
      g.text(190, 40, "Digit 8: all 7 segments ON", "black", 13, "start"); g.text(190, 66, "Common cathode → active-HIGH", "green", 13, "start");
      g.text(190, 90, "Common anode → active-LOW", "red", 13, "start"); g.text(190, 116, "Driver: BCD-to-7-segment", "purple", 13, "start"); g.text(190, 136, "decoder (IC 7447 / 7448)", "purple", 13, "start"); return g.svg; },
    // ---------------- Ch6 sequential ----------------
    srlatch() { const g = mk(440, 160);
      const a = gate(g, "NOR", 140, 20, 36, "blue", 2, false), b = gate(g, "NOR", 140, 96, 36, "blue", 2, false);
      g.text(118, 35, "R", "red", 14, "end"); g.text(118, 141, "S", "red", 14, "end");
      g.line(a.x, a.y, 260, a.y).text(266, a.y + 5, "Q", "black", 15, "start"); g.line(b.x, b.y, 260, b.y).text(266, b.y + 5, OV("Q"), "black", 15, "start");
      g.dot(235, a.y).line(235, a.y, 235, 76).line(235, 76, 110, 96).line(110, 96, 110, 106).line(110, 106, 124, 106);
      g.dot(222, b.y).line(222, b.y, 222, 90).line(222, 90, 116, 60).line(116, 60, 116, 46).line(116, 46, 124, 46);
      g.text(296, 40, "NOR latch:", "green", 13, "start").text(296, 58, "active-HIGH inputs", "green", 12, "start"); g.text(296, 78, "S = R = 1 → invalid", "red", 12, "start");
      g.text(296, 108, "NAND latch:", "purple", 13, "start").text(296, 126, "active-LOW inputs", "purple", 12, "start"); g.text(296, 146, OV("S") + " = " + OV("R") + " = 0 → invalid", "red", 12, "start"); return g.svg; },
    ffs() { const g = mk(450, 110);
      ff(g, 30, 22, "SR", ["S", ">", "R"], "blue"); ff(g, 140, 22, "JK", ["J", ">", "K"], "red"); ff(g, 250, 22, "D", ["D", ">"], "green"); ff(g, 360, 22, "T", ["T", ">"], "purple"); return g.svg; },
    trig() { const g = mk(440, 140);
      wave(g, 30, 60, [0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0], 32, 34, "blue"); g.text(20, 45, "CLK", "blue", 12, "end");
      [62, 190, 318].forEach((x) => g.arrow(x, 85, x, 66, "green")); [126, 254, 382].forEach((x) => g.arrow(x, 85, x, 66, "red"));
      g.text(62, 104, "↑ positive edge", "green", 12, "start"); g.text(240, 104, "↓ negative edge", "red", 12, "start");
      g.rect(62, 22, 64, 40, "orange", { fill: "rgba(224,123,0,.15)", fillStyle: "solid" }); g.text(94, 18, "level (HIGH)", "orange", 12);
      g.text(220, 132, "latch = level-triggered · flip-flop = edge-triggered", "purple", 13); return g.svg; },
    msff() { const g = mk(440, 130);
      box(g, 80, 30, 90, 60, "Master", "blue", 14); box(g, 250, 30, 90, 60, "Slave", "red", 14);
      g.arrow(30, 50, 80, 50).arrow(30, 70, 80, 70); g.text(24, 55, "J", "black", 13, "end").text(24, 75, "K", "black", 13, "end");
      g.arrow(170, 60, 250, 60, "purple"); g.arrow(340, 60, 390, 60); g.text(396, 65, "Q", "black", 14, "start");
      g.line(125, 90, 125, 112).line(125, 112, 295, 112); gate(g, "NOT", 196, 100, 24, "green", 1, false);
      g.line(295, 112, 295, 90); g.text(125, 126, "CLK", "green", 12); g.text(300, 126, OV("CLK"), "green", 12);
      g.text(210, 20, "master works on CLK = 1, slave on CLK = 0", "purple", 12); return g.svg; },
    shiftreg() { const g = mk(450, 125);
      for (let i = 0; i < 4; i++) { const x = 40 + i * 100; box(g, x, 25, 50, 56, "D  Q", "blue", 13); if (i < 3) g.arrow(x + 50, 40, x + 100, 40, "black"); g.line(x + 25, 81, x + 25, 100); g.text(x + 25, 20, "Q" + (3 - i), "red", 12); }
      g.arrow(5, 40, 40, 40); g.text(10, 32, "in", "green", 12, "start"); g.arrow(390, 40, 440, 40); g.text(430, 32, "out", "green", 12);
      g.line(65, 100, 365, 100, "orange"); g.text(215, 117, "common CLK — data moves one stage per clock (SISO)", "orange", 12); return g.svg; },
    counters() { const g = mk(450, 200);
      g.text(110, 18, "4-bit ring (4 states)", "blue", 14, "middle", "700");
      ["1000", "0100", "0010", "0001"].forEach((s, i) => { const a = -Math.PI / 2 + i * Math.PI / 2, x = 110 + 55 * Math.cos(a), y = 100 + 55 * Math.sin(a); g.circle(x, y, 44, "blue"); g.text(x, y + 5, s, "black", 11); });
      g.text(340, 18, "4-bit Johnson (8 states)", "red", 14, "middle", "700");
      ["0000", "1000", "1100", "1110", "1111", "0111", "0011", "0001"].forEach((s, i) => { const a = -Math.PI / 2 + i * Math.PI / 4, x = 340 + 62 * Math.cos(a), y = 100 + 62 * Math.sin(a); g.circle(x, y, 40, "red"); g.text(x, y + 4, s, "black", 10); });
      g.text(110, 194, "Q<tspan dy='4' font-size='9'>3</tspan><tspan dy='-4'></tspan> → D<tspan dy='4' font-size='9'>0</tspan><tspan dy='-4'></tspan> (feedback Q)", "blue", 11); g.text(340, 194, OV("Q") + "<tspan dy='4' font-size='9'>3</tspan><tspan dy='-4'> → D</tspan><tspan dy='4' font-size='9'>0</tspan><tspan dy='-4'> (twisted ring)</tspan>", "red", 11); return g.svg; },
    ripple() { const g = mk(450, 160);
      const cw = 24, B = (n, k) => Array.from({ length: n }, (_, i) => Math.floor(i / k) % 2);
      wave(g, 50, 32, B(17, 1), cw / 2 * 1, 18, "grey"); g.text(40, 28, "CLK", "grey", 11, "end");
      wave(g, 56, 72, B(8, 1), cw, 18, "blue"); g.text(40, 68, "Q0", "blue", 12, "end");
      wave(g, 56, 110, B(8, 2), cw, 18, "red"); g.text(40, 106, "Q1", "red", 12, "end");
      wave(g, 56, 148, B(8, 4), cw, 18, "green"); g.text(40, 144, "Q2", "green", 12, "end");
      g.text(300, 60, "each stage halves f", "purple", 13, "start"); g.text(300, 82, "Q0 = f/2, Q1 = f/4,", "purple", 13, "start"); g.text(300, 104, "Q2 = f/8", "purple", 13, "start");
      g.text(300, 136, "(negative-edge, up count)", "grey", 12, "start"); return g.svg; },
    // ---------------- Ch7 ADC / DAC ----------------
    r2r() { const g = mk(450, 150);
      const xs = [60, 150, 240, 330];
      g.line(30, 30, 60, 30); xs.forEach((x, i) => { if (i < 3) g.res(x, 30, xs[i + 1], 30, "blue"); g.res(x, 30, x, 90, "red"); g.text(x + 10, 64, "2R", "red", 11, "start"); g.line(x, 90, x, 105); g.text(x, 120, "b" + (3 - i), "black", 12); if (i < 3) g.text((x + xs[i + 1]) / 2, 22, "R", "blue", 12); });
      g.res(30, 30, 30, 90, "red").line(30, 90, 30, 105); g.text(20, 64, "2R", "red", 11, "end"); g.text(30, 120, "gnd", "grey", 11);
      g.line(330, 30, 400, 30); g.text(406, 35, "V<tspan dy='4' font-size='9'>o</tspan>", "purple", 13, "start");
      g.text(225, 145, "only TWO resistor values R and 2R — easiest to build", "green", 12); return g.svg; },
    wdac() { const g = mk(440, 150);
      ["R", "2R", "4R", "8R"].forEach((r, i) => { const y = 25 + i * 30; g.line(30, y, 50, y); g.res(50, y, 150, y, "blue"); g.text(100, y - 8, r, "blue", 11); g.text(24, y + 4, "b" + (3 - i), "black", 12, "end"); g.line(150, y, 180, y); });
      g.line(180, 25, 180, 115).line(180, 70, 230, 70); g.poly([[230, 45], [230, 115], [290, 80]], "purple"); g.text(240, 74, "−", "black", 14); g.text(240, 104, "+", "black", 14); g.line(290, 80, 340, 80); g.text(346, 85, "V<tspan dy='4' font-size='9'>o</tspan>", "purple", 13, "start");
      g.res(210, 70, 210, 20, "green"); g.line(210, 20, 315, 20).line(315, 20, 315, 80); g.text(222, 40, "R<tspan dy='4' font-size='9'>f</tspan>", "green", 12, "start");
      g.text(200, 145, "needs a wide range of resistors (2<tspan dy='-6' font-size='9'>n−1</tspan><tspan dy='6'></tspan> : 1)", "red", 12); return g.svg; },
    flash() { const g = mk(440, 175);
      g.line(40, 15, 40, 165); g.text(40, 12, "V<tspan dy='4' font-size='9'>ref</tspan>", "red", 12);
      for (let i = 0; i < 4; i++) g.res(40, 15 + i * 38, 40, 15 + (i + 1) * 38, "red");
      for (let i = 0; i < 3; i++) { const y = 53 + i * 38; g.line(40, y, 110, y); g.poly([[110, y - 14], [110, y + 14], [140, y]], "blue"); g.line(140, y, 190, y); g.line(95, y + 9, 110, y + 9, "green"); }
      g.line(95, 62, 95, 160, "green"); g.text(95, 172, "V<tspan dy='4' font-size='9'>in</tspan>", "green", 12);
      box(g, 190, 40, 90, 100, "Priority", "purple", 13); g.text(235, 112, "encoder", "purple", 13, "middle", "700");
      g.arrow(280, 90, 330, 90); g.text(336, 85, "n-bit", "black", 13, "start"); g.text(336, 102, "output", "black", 13, "start");
      g.text(292, 162, "2<tspan dy='-6' font-size='9'>n</tspan><tspan dy='6'></tspan> − 1 comparators", "red", 13, "start"); return g.svg; },
    adcw() { const g = mk(450, 160);
      // counter-type staircase
      g.axes(20, 140, 190, 120, "t", "");
      const st = []; for (let i = 0; i < 9; i++) { st.push([25 + i * 18, 136 - i * 11]); st.push([25 + (i + 1) * 18, 136 - i * 11]); } g.path(st, "blue");
      g.dash(25, 50, 205, 50, "red"); g.text(206, 46, "V<tspan dy='4' font-size='9'>in</tspan>", "red", 12, "start"); g.text(110, 158, "counter type: up to 2<tspan dy='-6' font-size='9'>n</tspan><tspan dy='6'></tspan> clocks", "blue", 12);
      // SAR
      g.axes(250, 140, 190, 120, "t", "");
      const lv = [80, 40, 60, 50, 55, 52.5]; const pts = []; lv.forEach((v, i) => { pts.push([255 + i * 30, 140 - v * 1.6]); pts.push([255 + (i + 1) * 30, 140 - v * 1.6]); }); g.path(pts, "purple");
      g.dash(255, 140 - 53 * 1.6, 440, 140 - 53 * 1.6, "red"); g.text(345, 158, "SAR: binary search, n clocks", "purple", 12); return g.svg; },
    dslope() { const g = mk(440, 150);
      g.axes(30, 125, 380, 110, "t", "v<tspan dy='4' font-size='9'>int</tspan>");
      g.path([[30, 125], [170, 35], [300, 125]], "blue"); g.path([[30, 125], [170, 75], [250, 125]], "green", { strokeWidth: 1.6 });
      g.dash(170, 30, 170, 125, "grey"); g.text(100, 145, "T<tspan dy='4' font-size='9'>1</tspan><tspan dy='-4'></tspan> fixed (V<tspan dy='4' font-size='8'>in</tspan><tspan dy='-4'> up)</tspan>", "blue", 12); g.text(240, 145, "T<tspan dy='4' font-size='9'>2</tspan><tspan dy='-4'></tspan> ∝ V<tspan dy='4' font-size='8'>in</tspan><tspan dy='-4'> (−V</tspan><tspan dy='4' font-size='8'>ref</tspan><tspan dy='-4'> down)</tspan>", "red", 12);
      g.text(320, 50, "V<tspan dy='4' font-size='9'>in</tspan><tspan dy='-4'> = V</tspan><tspan dy='4' font-size='9'>ref</tspan><tspan dy='-4'>·T<tspan dy='4' font-size='9'>2</tspan><tspan dy='-4'></tspan>/T<tspan dy='4' font-size='9'>1</tspan><tspan dy='-4'></tspan></tspan>", "purple", 14, "start");
      g.text(320, 75, "slopes of down-ramp", "grey", 12, "start").text(320, 92, "are the same", "grey", 12, "start"); return g.svg; },
    dacstair() { const g = mk(440, 150);
      g.axes(40, 130, 260, 115, "digital input", "V<tspan dy='4' font-size='9'>o</tspan>");
      const st = []; for (let i = 0; i < 8; i++) { st.push([45 + i * 30, 128 - i * 14]); st.push([45 + (i + 1) * 30, 128 - i * 14]); } g.path(st, "blue");
      g.line(255, 30, 255, 44, "red").line(250, 30, 260, 30, "red").line(250, 44, 260, 44, "red"); g.text(262, 42, "1 step = resolution", "red", 12, "start");
      g.text(320, 80, "V<tspan dy='4' font-size='9'>FS</tspan><tspan dy='-4'> = (2<tspan dy='-6' font-size='9'>n</tspan><tspan dy='6'></tspan> − 1) × step</tspan>", "purple", 13, "start");
      ["000", "001", "010", "011", "100", "101", "110", "111"].forEach((s, i) => g.text(60 + i * 30, 145, s, "grey", 9)); return g.svg; },
    sh() { const g = mk(440, 140);
      g.axes(30, 110, 380, 95, "t", "");
      g.fn((t) => Math.sin(t), 0, 2 * Math.PI, (t) => 35 + t * 55, (v) => 65 - v * 38, "blue");
      const pts = []; for (let i = 0; i < 7; i++) { const t = i * 2 * Math.PI / 7, y = 65 - Math.sin(t) * 38; pts.push([35 + t * 55, y]); pts.push([35 + (t + 2 * Math.PI / 7) * 55, y]); } g.path(pts, "red", { strokeWidth: 1.8 });
      g.text(220, 132, "sample (switch closed), then hold on capacitor", "purple", 12); return g.svg; },
    // ---------------- Ch8 memory / PLD ----------------
    pld() { const g = mk(450, 140);
      const blk = (x, t1, t2, c1, c2, name) => { box(g, x, 30, 60, 70, "", c1); g.text(x + 30, 60, "AND", c1, 13, "middle", "700"); g.text(x + 30, 78, t1, c1, 10); box(g, x + 72, 30, 60, 70, "", c2); g.text(x + 102, 60, "OR", c2, 13, "middle", "700"); g.text(x + 102, 78, t2, c2, 10); g.arrow(x + 60, 65, x + 72, 65); g.text(x + 66, 20, name, "black", 15, "middle", "700"); };
      blk(10, "fixed", "prog.", "grey", "red", "PROM"); blk(160, "prog.", "fixed", "red", "grey", "PAL"); blk(310, "prog.", "prog.", "red", "red", "PLA");
      g.text(225, 130, "red = programmable · grey = fixed", "purple", 13); return g.svg; },
    memorg() { const g = mk(440, 140);
      box(g, 150, 25, 130, 90, "2<tspan dy='-6' font-size='9'>k</tspan><tspan dy='6'></tspan> × n", "blue", 18);
      g.arrow(60, 55, 150, 55, "red"); g.text(56, 50, "k address", "red", 12, "end"); g.text(56, 64, "lines", "red", 12, "end");
      g.arrow(280, 55, 370, 55, "green"); g.arrow(370, 85, 280, 85, "green"); g.text(376, 74, "n data lines", "green", 12, "start");
      g.arrow(215, 135, 215, 115, "purple"); g.text(225, 135, "R/W, CS", "purple", 12, "start"); return g.svg; },
    // ---------------- Ch9 FSM ----------------
    fsm() { const g = mk(450, 150);
      const one = (x, title, mealy) => { box(g, x + 10, 30, 70, 40, "next-state", "blue", 11); box(g, x + 105, 30, 50, 40, "FFs", "purple", 12); box(g, x + 60, 95, 70, 34, "output", "red", 12);
        g.arrow(x - 10, 50, x + 10, 50); g.arrow(x + 80, 50, x + 105, 50); g.line(x + 155, 50, x + 175, 50).line(x + 175, 50, x + 175, 112).arrow(x + 175, 112, x + 130, 112); g.line(x + 170, 50, x + 170, 18).line(x + 170, 18, x + 45, 18).arrow(x + 45, 18, x + 45, 30);
        g.arrow(x + 60, 112, x + 30, 112); g.text(x + 26, 117, "out", "red", 11, "end");
        if (mealy) { g.line(x, 50, x, 104, "orange").arrow(x, 104, x + 60, 104, "orange"); }
        g.text(x + 90, 146, title, mealy ? "orange" : "green", 13, "middle", "700"); };
      one(15, "Moore: out = f(state)", false); one(245, "Mealy: out = f(state, input)", true); return g.svg; },
    // ---------------- Ch10 logic families ----------------
    nm() { const g = mk(440, 175);
      const bar = (x, t, lv, c) => { g.rect(x, 20, 46, 140, c); g.text(x + 23, 14, t, c, 13, "middle", "700"); lv.forEach(([y, s]) => { g.line(x, y, x + 46, y, c); g.text(x + (t === "output" ? -6 : 52), y + 4, s, "black", 11, t === "output" ? "end" : "start"); }); };
      bar(110, "output", [[40, "V<tspan dy='3' font-size='8'>OH</tspan>"], [130, "V<tspan dy='3' font-size='8'>OL</tspan>"]], "blue");
      bar(260, "input", [[64, "V<tspan dy='3' font-size='8'>IH</tspan>"], [108, "V<tspan dy='3' font-size='8'>IL</tspan>"]], "red");
      g.dash(156, 40, 260, 40, "green"); g.dash(156, 64, 260, 64, "green"); g.line(208, 40, 208, 64, "green", { strokeWidth: 3 }); g.text(208, 56, "NM<tspan dy='3' font-size='8'>H</tspan>", "green", 11);
      g.dash(156, 108, 260, 108, "orange"); g.dash(156, 130, 260, 130, "orange"); g.line(208, 108, 208, 130, "orange", { strokeWidth: 3 }); g.text(208, 124, "NM<tspan dy='3' font-size='8'>L</tspan>", "orange", 11);
      g.text(370, 50, "NM<tspan dy='3' font-size='9'>H</tspan><tspan dy='-3'> = V</tspan><tspan dy='3' font-size='9'>OH</tspan><tspan dy='-3'> − V</tspan><tspan dy='3' font-size='9'>IH</tspan>", "green", 12, "start");
      g.text(370, 120, "NM<tspan dy='3' font-size='9'>L</tspan><tspan dy='-3'> = V</tspan><tspan dy='3' font-size='9'>IL</tspan><tspan dy='-3'> − V</tspan><tspan dy='3' font-size='9'>OL</tspan>", "orange", 12, "start"); return g.svg; },
    cmosinv() { const g = mk(440, 175);
      const fet = (x, y, c, p) => { g.line(x, y - 18, x, y + 18, c, { strokeWidth: 2.4 }); g.line(x - 8, y - 14, x - 8, y + 14, c); g.line(x, y - 14, x + 20, y - 14, c).line(x, y + 14, x + 20, y + 14, c); if (p) g.circle(x - 13, y, 9, c); g.line(x - (p ? 18 : 8), y, x - 40, y, "black"); };
      g.line(120, 10, 180, 10, "red").text(186, 14, "V<tspan dy='4' font-size='9'>DD</tspan>", "red", 12, "start");
      fet(160, 46, "blue", true); g.line(180, 10, 180, 32).line(180, 60, 180, 112); fet(160, 126, "green", false); g.line(180, 140, 180, 165); g.line(165, 165, 195, 165, "black");
      g.line(120, 46, 120, 126); g.line(90, 86, 120, 86); g.dot(120, 86); g.text(84, 90, "V<tspan dy='4' font-size='9'>in</tspan>", "black", 12, "end");
      g.dot(180, 86); g.line(180, 86, 230, 86); g.text(236, 90, "V<tspan dy='4' font-size='9'>out</tspan><tspan dy='-4'> = </tspan>" + OV("V<tspan font-size='9'>in</tspan>"), "black", 12, "start");
      g.text(196, 40, "PMOS (pull-up)", "blue", 12, "start"); g.text(196, 136, "NMOS (pull-down)", "green", 12, "start");
      g.text(320, 160, "only one ON in steady state → P ≈ 0", "purple", 11); return g.svg; },
    vtc() { const g = mk(440, 150);
      g.axes(40, 125, 200, 110, "V<tspan dy='4' font-size='9'>in</tspan>", "V<tspan dy='4' font-size='9'>out</tspan>");
      g.curve([[42, 28], [95, 29], [120, 40], [130, 76], [140, 112], [165, 122], [225, 123]], "blue");
      g.dash(95, 29, 95, 125); g.dash(165, 122, 165, 125); g.text(95, 140, "V<tspan dy='4' font-size='9'>IL</tspan>", "red", 11); g.text(165, 140, "V<tspan dy='4' font-size='9'>IH</tspan>", "red", 11);
      g.text(250, 40, "inverter transfer curve", "blue", 13, "start"); g.text(250, 64, "V<tspan dy='4' font-size='9'>IL</tspan><tspan dy='-4'>, V</tspan><tspan dy='4' font-size='9'>IH</tspan><tspan dy='-4'> at slope = −1</tspan>", "red", 12, "start");
      g.text(250, 90, "CMOS: switches at V<tspan dy='4' font-size='9'>DD</tspan><tspan dy='-4'>/2</tspan>", "green", 12, "start"); return g.svg; },
    totem() { const g = mk(440, 150);
      box(g, 40, 30, 110, 80, "TTL output", "blue", 13);
      g.text(220, 40, "Totem-pole: fast, low Z<tspan dy='4' font-size='9'>o</tspan>", "blue", 12, "start"); g.text(220, 60, "  × cannot wire-AND", "red", 12, "start");
      g.text(220, 88, "Open collector: needs pull-up R", "green", 12, "start"); g.text(220, 108, "  wired-AND possible", "green", 12, "start");
      g.text(220, 134, "Tri-state: 0, 1, high-Z (bus)", "purple", 12, "start");
      g.line(150, 70, 190, 70); g.res(190, 70, 190, 10, "green"); g.text(178, 24, "R<tspan dy='4' font-size='8'>p</tspan>", "green", 11, "end"); return g.svg; },
    // ---------------- Ch11 multivibrators ----------------
    schmitt() { const g = mk(440, 150);
      g.axes(40, 125, 200, 110, "V<tspan dy='4' font-size='9'>in</tspan>", "V<tspan dy='4' font-size='9'>o</tspan>");
      g.path([[42, 30], [150, 30], [150, 115], [230, 115]], "blue"); g.path([[230, 115], [110, 115], [110, 30]], "red", { strokeWidth: 1.8 });
      g.text(150, 140, "UTP", "blue", 12); g.text(110, 140, "LTP", "red", 12); g.arrow(180, 30, 150, 30, "blue"); g.arrow(80, 115, 110, 115, "red");
      g.text(250, 44, "Hysteresis H = UTP − LTP", "purple", 13, "start"); g.text(250, 70, "kills noise chatter", "green", 12, "start"); g.text(250, 92, "sine in → square out", "green", 12, "start"); g.text(250, 114, "(inverting Schmitt shown)", "grey", 11, "start"); return g.svg; },
    astable() { const g = mk(440, 150);
      g.axes(30, 70, 390, 55, "t", "v<tspan dy='4' font-size='9'>C</tspan>");
      g.path([[32, 52], [80, 26], [120, 52], [168, 26], [208, 52], [256, 26], [296, 52], [344, 26], [384, 52]], "blue");
      g.dash(30, 26, 400, 26); g.dash(30, 52, 400, 52); g.text(410, 30, "⅔V<tspan dy='4' font-size='8'>CC</tspan>", "grey", 10, "start"); g.text(410, 56, "⅓V<tspan dy='4' font-size='8'>CC</tspan>", "grey", 10, "start");
      { const pts = []; let x = 32; for (let k = 0; k < 4; k++) { pts.push([x, 140], [x, 106], [x + 48, 106], [x + 48, 140], [x + 88, 140]); x += 88; } g.path(pts, "red", { strokeWidth: 2 }); }
      g.text(56, 98, "T<tspan dy='4' font-size='8'>H</tspan>", "red", 12); g.text(100, 98, "T<tspan dy='4' font-size='8'>L</tspan>", "red", 12);
      g.text(230, 98, "555 astable output", "red", 12); return g.svg; }
  });
})();
