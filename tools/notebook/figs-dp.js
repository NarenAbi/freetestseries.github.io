// Hand-drawn figures for the Digital Processors notebook (uses the shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const sin = Math.sin, cos = Math.cos, exp = Math.exp, PI = Math.PI, sqrt = Math.sqrt, abs = Math.abs, log = Math.log;
  const sub = s => "<tspan font-size='9' dy='3'>" + s + "</tspan><tspan dy='-3'></tspan>";

  // ---------------- local helpers ----------------
  function box(g, x, y, w, h, label, c = "blue", size = 12) { g.rect(x, y, w, h, c, { fill: "#fff", fillStyle: "solid", roughness: .6 }); g.text(x + w / 2, y + h / 2 + 4, label, c, size, "middle", "700"); return g; }
  function bitreg(g, x, y, cw, labels, c = "blue", nums = true, size = 11.5) { labels.forEach((l, i) => { g.rect(x + i * cw, y, cw, 30, c, { fill: l ? "#fff" : "#eee", fillStyle: "solid", roughness: .4 }); g.text(x + i * cw + cw / 2, y + 20, l || "×", l ? c : "grey", size, "middle", "700"); if (nums) g.text(x + i * cw + cw / 2, y - 5, "D" + sub(labels.length - 1 - i), "grey", 10.5); }); return g; }
  function bus2(g, x1, y, x2, c = "black") { g.line(x1, y - 3, x2, y - 3, c).line(x1, y + 3, x2, y + 3, c); return g; }
  function wave(g, f, x0, x1, ym, amp, c = "blue", n = 160) { g.fn(f, 0, 1, t => x0 + t * (x1 - x0), v => ym - v * amp, c, n, { strokeWidth: 1.6 }); return g; }
  function stem(g, x, y0, h, c = "blue") { g.line(x, y0, x, y0 - h, c, { strokeWidth: 2 }); g.dot(x, y0 - h, c); return g; }
  function sq(g, x0, y, w, H, pattern, c = "blue") { const p = []; pattern.forEach((b, i) => { p.push([x0 + i * w, y - b * H], [x0 + (i + 1) * w, y - b * H]); }); g.path(p, c, { roughness: .2, strokeWidth: 1.8 }); return g; }

  NB.add({
    dpcover() { const g = mk(440, 190);
      g.rect(150, 40, 140, 100, "blue", { fill: "#e9efff", fillStyle: "solid", roughness: .6 }); g.text(220, 85, "8085 · 8086", "blue", 15, "middle", "700"); g.text(220, 108, "8051 · ARM", "purple", 14, "middle", "700");
      for (let i = 0; i < 7; i++) { g.line(160 + i * 20, 40, 160 + i * 20, 25, "grey", { strokeWidth: 2 }); g.line(160 + i * 20, 140, 160 + i * 20, 155, "grey", { strokeWidth: 2 }); }
      wave(g, t => sin(2 * PI * 3 * t) * exp(-t * 1.5), 20, 130, 90, 30, "red", 120); g.text(75, 140, "x(n)", "red", 13, "middle", "700");
      [0, 1, 2, 3, 4].forEach(i => g.line(310 + i * 22, 130, 310 + i * 22, 130 - [60, 20, 40, 12, 28][i], "green", { strokeWidth: 3 })); g.text(355, 150, "X(k) · FFT", "green", 13, "middle", "700");
      g.text(220, 182, "registers → control words → filters", "black", 12); return g.svg; },

    // ---------------- Ch1 ----------------
    dpbus() { const g = mk(450, 165); box(g, 20, 55, 90, 50, "CPU", "red", 14); box(g, 180, 20, 90, 40, "Memory", "blue", 12); box(g, 320, 20, 100, 40, "I/O", "green", 12);
      g.arrow(110, 115, 430, 115, "purple", { strokeWidth: 2 }); g.text(115, 110, "address bus (one way)", "purple", 11, "start");
      g.arrow(110, 135, 430, 135, "blue", { strokeWidth: 2 }); g.arrow(430, 135, 110, 135, "blue", { strokeWidth: 2 }); g.text(115, 130, "data bus (two way)", "blue", 11, "start");
      g.line(110, 155, 430, 155, "orange", { strokeWidth: 2 }); g.text(232, 150, "control bus (RD̄ WR̄ IO/M̄ ALE …)", "orange", 11, "start");
      [225, 370].forEach(x => g.dash(x, 60, x, 155, "grey")); g.line(110, 80, 110, 155); return g.svg; },
    dparchs() { const g = mk(450, 130);
      box(g, 20, 45, 70, 40, "CPU", "red"); box(g, 120, 45, 90, 40, "program + data", "blue", 10.5); g.arrow(90, 65, 120, 65); g.arrow(120, 65, 90, 65); g.text(115, 115, "Von Neumann: one bus", "red", 12, "middle", "700");
      box(g, 315, 45, 70, 40, "CPU", "red"); box(g, 240, 10, 70, 32, "program", "green", 11); box(g, 240, 88, 70, 32, "data", "purple", 11); g.arrow(310, 26, 335, 45, "green").arrow(310, 104, 335, 85, "purple"); g.arrow(335, 85, 310, 104, "purple");
      g.text(445, 126, "Harvard: two buses", "green", 12, "end", "700"); return g.svg; },

    // ---------------- Ch2 8085 ----------------
    dp85arch() { const g = mk(450, 190);
      bus2(g, 15, 18, 435, "black"); g.text(225, 12, "internal 8-bit data bus", "black", 11);
      box(g, 15, 32, 70, 30, "A (acc)", "red", 11.5); box(g, 15, 72, 70, 30, "temp", "grey", 11); box(g, 15, 112, 70, 30, "flags", "orange", 11.5); box(g, 100, 60, 60, 60, "ALU", "red", 14);
      g.line(50, 24, 50, 32).line(85, 47, 100, 75).line(85, 87, 100, 95);
      box(g, 175, 32, 80, 50, "IR + decoder", "purple", 10.5); box(g, 175, 95, 80, 50, "timing/ctrl", "purple", 11); g.line(215, 24, 215, 32); g.arrow(215, 82, 215, 95, "purple");
      g.rect(270, 30, 165, 115, "blue", { fill: "#fff", fillStyle: "solid", roughness: .5 }); ["B | C", "D | E", "H | L", "SP", "PC", "inc/dec latch"].forEach((s, i) => g.text(352, 48 + i * 18, s, "blue", 12, "middle", "700"));
      g.text(225, 170, "interrupt control · serial I/O · address buffer A₈–A₁₅ · AD₀–AD₇", "black", 11.5); g.text(225, 186, "3 MHz · 8-bit data · 16-bit address", "green", 11.5); return g.svg; },
    dp85flag() { const g = mk(450, 90); bitreg(g, 45, 25, 45, ["S", "Z", "", "AC", "", "P", "", "CY"], "red"); g.text(225, 78, "five flags: sign, zero, auxiliary carry, parity (even), carry", "black", 12); return g.svg; },
    dp85timing() { const g = mk(450, 175); const X0 = 70, w = 90;
      for (let i = 0; i < 4; i++) { g.text(X0 + w * i + w / 2, 15, "T" + sub(i + 1), "black", 13, "middle", "700"); g.dash(X0 + w * i, 20, X0 + w * i, 170, "grey"); }
      const clk = []; for (let i = 0; i < 8; i++) clk.push(i % 2 ? 0 : 1); sq(g, X0, 40, w / 2, 14, clk, "grey"); g.text(X0 - 6, 38, "CLK", "grey", 11, "end");
      g.path([[X0, 70], [X0 + 4 * w, 70]], "purple"); g.text(X0 - 6, 74, "A₈–A₁₅", "purple", 11, "end"); g.text(X0 + 2 * w, 64, "PCH", "purple", 11);
      g.path([[X0, 100], [X0 + w, 100]], "blue"); g.text(X0 + w / 2, 94, "PCL", "blue", 11); g.path([[X0 + w + 20, 100], [X0 + 3 * w, 100]], "green"); g.text(X0 + 2 * w + 10, 94, "opcode (data)", "green", 11); g.text(X0 - 6, 104, "AD₀–AD₇", "blue", 11, "end");
      sq(g, X0, 130, w / 2, 14, [1, 0, 0, 0, 0, 0, 0, 0], "red"); g.text(X0 - 6, 128, "ALE", "red", 11, "end");
      sq(g, X0, 160, w, 14, [1, 0, 0, 1], "orange"); g.text(X0 - 6, 158, "RD̄", "orange", 11, "end"); return g.svg; },
    dp85int() { const g = mk(450, 170); const I = [["TRAP", "red", "24H"], ["RST 7.5", "orange", "3CH"], ["RST 6.5", "purple", "34H"], ["RST 5.5", "blue", "2CH"], ["INTR", "green", "—"]];
      I.forEach(([n, c, v], i) => { box(g, 15 + i * 87, 40 + i * 14, 75, 32, n, c, 11.5); g.text(52 + i * 87, 90 + i * 14, v, c, 12, "middle", "700"); });
      g.arrow(30, 150, 420, 150, "black"); g.text(30, 20, "highest priority", "red", 12, "start", "700"); g.text(420, 20, "lowest", "green", 12, "end", "700"); g.text(225, 166, "priority falls →", "black", 11.5); return g.svg; },
    dpsimrim() { const g = mk(450, 130); g.text(10, 32, "SIM", "red", 13, "start", "700"); bitreg(g, 60, 15, 47, ["SOD", "SDE", "×", "R7.5", "MSE", "M7.5", "M6.5", "M5.5"], "red", false, 10.5);
      g.text(10, 102, "RIM", "blue", 13, "start", "700"); bitreg(g, 60, 85, 47, ["SID", "I7.5", "I6.5", "I5.5", "IE", "M7.5", "M6.5", "M5.5"], "blue", false, 10.5); g.text(225, 128, "I = pending · M = mask (1 = masked) · IE = interrupt enable", "black", 11.5); return g.svg; },

    // ---------------- Ch3 ----------------
    dpstack() { const g = mk(450, 160); const cell = (y, s, c) => { g.rect(150, y, 110, 26, "grey", { fill: "#fff", fillStyle: "solid", roughness: .4 }); g.text(205, y + 18, s, c, 12, "middle", "700"); };
      cell(20, "…", "grey"); cell(46, "C (low)", "blue"); cell(72, "B (high)", "red"); cell(98, "old top", "grey"); cell(124, "…", "grey");
      g.arrow(110, 110, 150, 110, "grey"); g.text(105, 114, "SP before", "grey", 11.5, "end"); g.arrow(110, 59, 150, 59, "green"); g.text(105, 63, "SP after", "green", 11.5, "end");
      g.text(290, 60, "PUSH B", "purple", 14, "start", "700"); g.text(290, 82, "SP ← SP − 2", "purple", 13, "start"); g.text(290, 104, "stack grows down", "red", 12, "start"); return g.svg; },
    dprotate() { const g = mk(450, 120); const reg = (x, y, lab, c) => { g.rect(x, y, 128, 28, c, { fill: "#fff", fillStyle: "solid", roughness: .4 }); for (let i = 1; i < 8; i++) g.line(x + i * 16, y, x + i * 16, y + 28, c, { strokeWidth: .8 }); g.text(x + 64, y - 6, lab, c, 12, "middle", "700"); };
      reg(30, 40, "RLC", "blue"); g.rect(180, 40, 24, 28, "red"); g.text(192, 59, "CY", "red", 10.5); g.path([[30, 54], [20, 54], [20, 85], [175, 85], [175, 54], [158, 54]], "blue"); g.arrow(165, 54, 159, 54, "blue"); g.arrow(175, 60, 180, 60, "blue"); g.text(98, 105, "D₇ → D₀ and CY", "blue", 11.5);
      reg(250, 40, "RAL", "green"); g.rect(395, 40, 24, 28, "red"); g.text(407, 59, "CY", "red", 10.5); g.path([[250, 54], [240, 54], [240, 85], [430, 85], [430, 54], [419, 54]], "green"); g.arrow(378, 54, 395, 54, "green"); g.text(335, 105, "through carry", "green", 11.5); return g.svg; },

    // ---------------- Ch4 8086 ----------------
    dp86arch() { const g = mk(450, 185);
      g.rect(10, 15, 205, 160, "blue", { fill: "#eef3ff", fillStyle: "solid", roughness: .5 }); g.text(112, 32, "BIU", "blue", 15, "middle", "700");
      ["CS", "DS", "SS", "ES", "IP"].forEach((s, i) => box(g, 20, 42 + i * 24, 50, 20, s, "blue", 11)); box(g, 85, 45, 60, 34, "Σ adder", "red", 11);
      for (let i = 0; i < 6; i++) g.rect(85 + i * 20, 115, 20, 26, "purple", { fill: "#fff", fillStyle: "solid", roughness: .4 }); g.text(145, 158, "6-byte queue", "purple", 11.5);
      g.text(175, 70, "20-bit addr", "red", 10.5, "middle");
      g.rect(235, 15, 205, 160, "green", { fill: "#effaf6", fillStyle: "solid", roughness: .5 }); g.text(337, 32, "EU", "green", 15, "middle", "700");
      ["AH | AL", "BH | BL", "CH | CL", "DH | DL"].forEach((s, i) => box(g, 245, 42 + i * 24, 70, 20, s, "green", 10.5)); ["SP", "BP", "SI", "DI"].forEach((s, i) => box(g, 325, 42 + i * 24, 40, 20, s, "orange", 10.5));
      box(g, 375, 42, 55, 44, "ALU", "red", 12); box(g, 375, 95, 55, 30, "flags", "orange", 11); box(g, 245, 140, 120, 26, "control / decoder", "green", 10.5);
      g.arrow(205, 128, 245, 150, "purple"); return g.svg; },
    dpseg() { const g = mk(450, 175); g.rect(160, 10, 110, 155, "grey", { fill: "#fff", fillStyle: "solid", roughness: .4 });
      [["code (CS)", "blue", 15, 35], ["data (DS)", "green", 55, 35], ["stack (SS)", "orange", 95, 30], ["extra (ES)", "purple", 130, 30]].forEach(([s, c, y, h]) => { g.rect(160, y, 110, h, c, { fill: "#fff", fillStyle: "hachure", hachureGap: 6, roughness: .4 }); g.text(215, y + h / 2 + 5, s, c, 11.5, "middle", "700"); });
      g.text(285, 18, "00000H", "grey", 11, "start"); g.text(285, 165, "FFFFFH (1 MB)", "grey", 11, "start");
      g.text(20, 60, "PA = seg × 10H + offset", "red", 12.5, "start", "700"); g.text(20, 85, "2000H : 0100H", "blue", 12, "start"); g.text(20, 105, "→ 20000 + 0100", "blue", 12, "start"); g.text(20, 125, "= 20100H", "blue", 12, "start", "700"); g.text(285, 80, "each ≤ 64 KB", "purple", 12, "start"); return g.svg; },
    dp86flag() { const g = mk(450, 95); bitreg(g, 9, 30, 27, ["", "", "", "", "OF", "DF", "IF", "TF", "SF", "ZF", "", "AF", "", "PF", "", "CF"], "blue", false, 10);
      for (let i = 0; i < 16; i += 3) g.text(9 + i * 27 + 13, 22, String(15 - i), "grey", 10); g.text(225, 85, "control: TF, IF, DF · status: OF, SF, ZF, AF, PF, CF", "black", 12); return g.svg; },

    // ---------------- Ch5 ----------------
    dpstring() { const g = mk(450, 120); box(g, 30, 30, 120, 50, "DS : SI", "blue", 14); box(g, 300, 30, 120, 50, "ES : DI", "green", 14); g.arrow(150, 55, 300, 55, "red", { strokeWidth: 2 }); g.text(225, 47, "MOVSB", "red", 13, "middle", "700");
      g.text(225, 100, "REP → repeat CX times · DF = 0 increment, 1 decrement", "black", 12); return g.svg; },

    // ---------------- Ch6 8051 ----------------
    dp51arch() { const g = mk(450, 175); g.rect(10, 10, 430, 155, "grey", { fill: "#fffdf2", fillStyle: "solid", roughness: .4 }); g.text(225, 28, "8051 on one chip", "black", 13, "middle", "700");
      const B = [["CPU 8-bit", "red", 20, 40], ["4 KB ROM", "blue", 125, 40], ["128 B RAM", "green", 230, 40], ["2 timers", "purple", 335, 40], ["4 ports (32 I/O)", "orange", 20, 110], ["UART", "blue", 145, 110], ["5 interrupts", "red", 240, 110], ["osc · 12 clk/cycle", "grey", 335, 110]];
      B.forEach(([s, c, x, y]) => box(g, x, y, x > 300 ? 95 : (s.length > 12 ? 115 : 90), 36, s, c, 11)); bus2(g, 20, 95, 430, "black"); return g.svg; },
    dp51ram() { const g = mk(450, 192); const seg = (y, h, lab, c, r) => { g.rect(140, y, 150, h, c, { fill: "#fff", fillStyle: "hachure", hachureGap: 6, roughness: .4 }); g.text(215, y + h / 2 + 5, lab, c, 12, "middle", "700"); g.text(300, y + h / 2 + 5, r, "grey", 11, "start"); };
      seg(10, 30, "SFRs (direct only)", "grey", "80–FFH"); seg(40, 55, "scratch pad", "green", "30–7FH"); seg(95, 25, "bit-addressable", "purple", "20–2FH");
      for (let b = 0; b < 4; b++) seg(120 + b * 12, 12, "", ["blue", "orange", "red", "blue"][b], ""); g.text(215, 186, "banks 0–3 (R0–R7) 00–1FH", "blue", 11.5); g.text(300, 145, "RS1 RS0", "blue", 11.5, "start");
      g.text(20, 60, "128 B RAM", "black", 13, "start", "700"); g.text(20, 82, "SP = 07H", "red", 12, "start"); g.text(20, 102, "at reset", "red", 12, "start"); return g.svg; },
    dp51psw() { const g = mk(450, 90); bitreg(g, 45, 25, 45, ["CY", "AC", "F0", "RS1", "RS0", "OV", "—", "P"], "purple"); g.text(225, 78, "RS1 RS0 pick the register bank · P = 1 for odd number of 1s in A", "black", 12); return g.svg; },
    dptmod() { const g = mk(450, 150); g.text(5, 37, "TMOD", "red", 12, "start", "700"); bitreg(g, 55, 20, 48, ["GATE", "C/T̄", "M1", "M0", "GATE", "C/T̄", "M1", "M0"], "red", false, 10.5); g.text(151, 65, "Timer 1", "red", 11.5); g.text(343, 65, "Timer 0", "red", 11.5);
      g.text(5, 107, "TCON", "blue", 12, "start", "700"); bitreg(g, 55, 90, 48, ["TF1", "TR1", "TF0", "TR0", "IE1", "IT1", "IE0", "IT0"], "blue", false, 10.5); g.text(151, 140, "timer flags & run", "blue", 11.5); g.text(343, 140, "external interrupts", "blue", 11.5); return g.svg; },

    // ---------------- Ch7 ----------------
    dp51jump() { const g = mk(450, 120); g.arrow(20, 60, 430, 60, "grey"); g.dot(225, 60, "red"); g.text(225, 80, "PC", "red", 12);
      g.line(185, 45, 265, 45, "green", { strokeWidth: 3 }); g.text(272, 50, "SJMP ±128", "green", 11.5, "start"); g.line(120, 25, 330, 25, "blue", { strokeWidth: 3 }); g.text(337, 30, "AJMP 2 KB page", "blue", 11.5, "start");
      g.line(20, 95, 430, 95, "purple", { strokeWidth: 3 }); g.text(225, 112, "LJMP anywhere in 64 KB", "purple", 11.5); return g.svg; },

    // ---------------- Ch8 ----------------
    dpdecode() { const g = mk(450, 160); box(g, 150, 30, 90, 110, "74LS138", "red", 12);
      ["A₁₅ → C", "A₁₄ → B", "A₁₃ → A"].forEach((s, i) => { g.text(140, 52 + i * 20, s, "purple", 11.5, "end"); g.line(140, 48 + i * 20, 150, 48 + i * 20); }); g.text(140, 125, "IO/M̄ → G2Ā", "orange", 11.5, "end"); g.line(140, 121, 150, 121);
      for (let i = 0; i < 4; i++) { g.line(240, 45 + i * 26, 270, 45 + i * 26); box(g, 270, 32 + i * 26, 90, 24, "chip " + i, "blue", 10.5); g.text(370, 49 + i * 26, ["0000–1FFFH", "2000–3FFFH", "4000–5FFFH", "6000–7FFFH"][i], "grey", 10.5, "start"); }
      g.text(195, 155, "Y0̄…Y7̄ → CS̄ of eight 8 KB chips", "black", 11.5); return g.svg; },
    dpmmio() { const g = mk(450, 125); g.rect(40, 20, 120, 90, "blue", { fill: "#eef3ff", fillStyle: "solid", roughness: .4 }); g.text(100, 60, "64 KB memory", "blue", 12, "middle", "700"); g.rect(200, 50, 80, 60, "green", { fill: "#e9f8f2", fillStyle: "solid", roughness: .4 }); g.text(240, 85, "256 I/O", "green", 11.5, "middle", "700"); g.text(160, 122, "I/O-mapped: separate spaces", "black", 11.5);
      g.rect(320, 20, 110, 90, "blue", { fill: "#eef3ff", fillStyle: "solid", roughness: .4 }); g.rect(320, 85, 110, 25, "green", { fill: "#cfeee0", fillStyle: "solid", roughness: .4 }); g.text(375, 55, "memory", "blue", 12, "middle", "700"); g.text(375, 102, "I/O inside", "green", 11, "middle", "700"); g.text(375, 122, "memory-mapped", "black", 11.5); return g.svg; },

    // ---------------- Ch9 8255 ----------------
    dp8255() { const g = mk(450, 165); box(g, 15, 60, 85, 44, "data bus buffer", "grey", 10.5); box(g, 15, 115, 85, 40, "R/W control", "grey", 10.5); g.text(57, 50, "D₀–D₇", "black", 11.5);
      box(g, 130, 20, 90, 40, "Group A ctrl", "red", 11); box(g, 130, 110, 90, 40, "Group B ctrl", "blue", 11); bus2(g, 100, 82, 240, "black"); g.line(240, 30, 240, 145);
      box(g, 270, 10, 90, 30, "Port A (8)", "red", 11); box(g, 270, 50, 90, 30, "Port C upper (4)", "red", 10); box(g, 270, 90, 90, 30, "Port C lower (4)", "blue", 10); box(g, 270, 130, 90, 30, "Port B (8)", "blue", 11);
      [25, 65, 105, 145].forEach(y => { g.line(240, y, 270, y); g.arrow(360, y, 400, y, "black"); g.arrow(400, y, 360, y, "black"); }); g.text(420, 85, "24 I/O", "green", 12, "middle", "700"); return g.svg; },
    dp8255cw() { const g = mk(450, 145); bitreg(g, 45, 30, 45, ["1", "M", "M", "PA", "PC" + sub("U"), "M", "PB", "PC" + sub("L")], "red");
      g.line(92, 65, 268, 65, "red"); g.text(180, 82, "group A: mode, A, C" + sub("U"), "red", 11.5); g.line(272, 65, 403, 65, "blue"); g.text(337, 82, "group B: mode, B, C" + sub("L"), "blue", 11.5);
      g.text(225, 108, "input = 1 · output = 0 · D₇ = 1 → I/O mode", "black", 12); g.text(225, 132, "80H all out · 9BH all in · 90H PA in, PB & PC out", "green", 12, "middle", "700"); return g.svg; },

    // ---------------- Ch10 8253 ----------------
    dp8253() { const g = mk(450, 150); box(g, 15, 40, 90, 40, "data buffer", "grey", 11); box(g, 15, 95, 90, 40, "R/W logic, CW reg", "grey", 10); bus2(g, 105, 85, 200, "black"); g.line(200, 25, 200, 135);
      [0, 1, 2].forEach(i => { box(g, 230, 15 + i * 44, 110, 36, "Counter " + i + " (16-bit ↓)", ["red", "blue", "green"][i], 10.5); g.line(200, 33 + i * 44, 230, 33 + i * 44); g.text(350, 28 + i * 44, "CLK GATE", "grey", 10.5, "start"); g.text(350, 44 + i * 44, "→ OUT", ["red", "blue", "green"][i], 11, "start", "700"); }); return g.svg; },
    dp8253cw() { const g = mk(450, 110); bitreg(g, 45, 30, 45, ["SC1", "SC0", "RW1", "RW0", "M2", "M1", "M0", "BCD"], "blue");
      g.text(112, 82, "counter", "red", 11.5); g.text(202, 82, "read/write", "purple", 11.5); g.text(315, 82, "mode", "green", 11.5); g.text(405, 82, "BCD", "orange", 11.5); g.text(225, 104, "36H = counter 0, LSB + MSB, mode 3, binary", "red", 12, "middle", "700"); return g.svg; },
    dp8253modes() { const g = mk(450, 175); const X0 = 95, w = 30;
      const row = (y, lab, pat, c) => { g.text(X0 - 8, y - 2, lab, c, 11.5, "end", "700"); sq(g, X0, y, w / 2, 16, pat, c); };
      const clk = []; for (let i = 0; i < 22; i++) clk.push(i % 2 ? 0 : 1); row(25, "CLK", clk, "grey");
      const m0 = []; for (let i = 0; i < 22; i++) m0.push(i < 10 ? 0 : 1); row(65, "mode 0", m0, "red");
      const m2 = []; for (let i = 0; i < 22; i++) m2.push(i % 8 === 6 || i % 8 === 7 ? 0 : 1); row(105, "mode 2 (N=4)", m2, "blue");
      const m3 = []; for (let i = 0; i < 22; i++) m3.push(Math.floor(i / 4) % 2 ? 0 : 1); row(145, "mode 3 (N=4)", m3, "green");
      g.text(260, 172, "0: high at terminal count · 2: one-clock low pulse · 3: square wave", "black", 11); return g.svg; },

    // ---------------- Ch11 8279 ----------------
    dp8279() { const g = mk(450, 170); box(g, 10, 60, 80, 50, "CPU interface", "grey", 10.5);
      box(g, 120, 15, 110, 40, "keyboard + debounce", "red", 10); box(g, 120, 115, 110, 40, "display RAM 16 × 8", "blue", 10); box(g, 250, 15, 90, 40, "FIFO 8 × 8", "red", 11); box(g, 250, 65, 90, 40, "scan counter", "purple", 11);
      g.line(90, 85, 120, 35).line(90, 85, 120, 135).line(230, 35, 250, 35); g.line(295, 55, 295, 65);
      g.arrow(360, 35, 430, 35, "red"); g.text(395, 28, "RL₀–RL₇", "red", 10.5); g.arrow(340, 85, 430, 85, "purple"); g.text(395, 78, "SL₀–SL₃", "purple", 10.5); g.arrow(230, 135, 430, 135, "blue"); g.text(330, 128, "A₀–A₃ B₀–B₃ BD̄", "blue", 10.5);
      g.text(50, 130, "IRQ", "orange", 12, "middle", "700"); return g.svg; },
    dp8279code() { const g = mk(450, 90); bitreg(g, 45, 25, 45, ["CNTL", "SHIFT", "S", "S", "S", "R", "R", "R"], "red"); g.text(225, 80, "FIFO key code: control · shift · scan row (3 bits) · return column (3 bits)", "black", 11.5); return g.svg; },

    // ---------------- Ch12 8257 ----------------
    dp8257() { const g = mk(450, 160); box(g, 20, 20, 80, 44, "8085 CPU", "red", 12); box(g, 185, 20, 90, 44, "8257 DMA", "blue", 12); box(g, 340, 20, 90, 44, "I/O device", "green", 12); box(g, 185, 105, 90, 36, "memory", "purple", 12);
      g.arrow(185, 32, 100, 32, "orange"); g.text(142, 26, "HRQ → HOLD", "orange", 10.5); g.arrow(100, 52, 185, 52, "orange"); g.text(142, 66, "HLDA", "orange", 10.5);
      g.arrow(340, 32, 275, 32, "green"); g.text(307, 26, "DRQ", "green", 10.5); g.arrow(275, 52, 340, 52, "green"); g.text(307, 66, "DACK̄", "green", 10.5);
      g.arrow(385, 64, 280, 120, "purple", { strokeWidth: 2 }); g.text(355, 110, "data direct", "purple", 11); g.arrow(230, 64, 230, 105, "blue"); g.text(236, 90, "address", "blue", 10.5, "start"); g.text(225, 156, "CPU waits on HOLD while bytes move", "black", 11.5); return g.svg; },

    // ---------------- Ch13 ----------------
    dpembed() { const g = mk(450, 130); box(g, 20, 30, 120, 70, "ARM", "blue", 18); g.text(80, 118, "32-bit RISC · R0–R15", "blue", 11.5);
      box(g, 165, 30, 120, 70, "PIC", "red", 18); g.text(225, 118, "Harvard · W register", "red", 11.5); box(g, 310, 30, 120, 70, "DSP", "green", 18); g.text(370, 118, "MAC · bit-reverse", "green", 11.5); return g.svg; },
    dparm() { const g = mk(450, 175); for (let i = 0; i < 16; i++) { const x = 20 + (i % 8) * 50, y = 20 + Math.floor(i / 8) * 34; const sp = i >= 13; g.rect(x, y, 44, 26, sp ? "red" : "blue", { fill: "#fff", fillStyle: "solid", roughness: .4 }); g.text(x + 22, y + 18, "R" + i, sp ? "red" : "blue", 11.5, "middle", "700"); }
      g.text(310, 100, "R13 SP · R14 LR · R15 PC", "red", 12, "middle", "700"); bitreg(g, 20, 125, 40, ["N", "Z", "C", "V", "…", "I", "F", "T", "mode"], "purple", false, 11); g.text(395, 145, "CPSR", "purple", 13, "start", "700"); return g.svg; },
    dppipe() { const g = mk(450, 130); const S = [["F", "blue"], ["D", "purple"], ["E", "green"]];
      for (let r = 0; r < 3; r++) { g.text(15, 38 + r * 32, "instr " + (r + 1), "black", 11.5, "start"); S.forEach(([s, c], k) => box(g, 80 + (r + k) * 60, 20 + r * 32, 56, 26, s, c, 12)); }
      g.text(260, 125, "ARM7: fetch · decode · execute overlap → 1 instruction per cycle", "black", 11.5); return g.svg; },

    // ---------------- Ch14 Signals ----------------
    dpsigs() { const g = mk(450, 150); const ax = (x0, lab) => { g.arrow(x0 - 50, 100, x0 + 60, 100, "grey"); g.text(x0, 130, lab, "black", 12, "middle", "700"); };
      ax(70, "δ(n)"); stem(g, 70, 100, 55, "red");
      ax(190, "u(n)"); for (let n = 0; n < 5; n++) stem(g, 190 + n * 12, 100, 40, "blue");
      ax(310, "r(n)"); for (let n = 0; n < 5; n++) stem(g, 310 + n * 12, 100, n * 12, "green");
      ax(420, ""); for (let n = 0; n < 4; n++) stem(g, 400 + n * 12, 100, 55 * Math.pow(.6, n), "purple"); g.text(415, 130, "aⁿu(n)", "purple", 12, "middle", "700"); return g.svg; },
    dpevenodd() { const g = mk(450, 142); g.arrow(20, 80, 200, 80, "grey").arrow(110, 110, 110, 15, "grey"); g.fn(t => cos(t), -3, 3, t => 110 + t * 28, v => 80 - v * 45, "blue"); g.text(110, 138, "even: mirror about y-axis", "blue", 11.5); g.text(0, 0, "", "blue");
      g.arrow(250, 60, 430, 60, "grey").arrow(340, 110, 340, 10, "grey"); g.fn(t => sin(t), -3, 3, t => 340 + t * 28, v => 60 - v * 45, "red"); g.text(340, 138, "odd: x(−t) = −x(t)", "red", 11.5); return g.svg; },
    dpsysprop() { const g = mk(450, 110); box(g, 170, 30, 110, 45, "system T", "purple", 13); g.arrow(80, 52, 170, 52, "blue"); g.text(70, 56, "x(n)", "blue", 13, "end"); g.arrow(280, 52, 370, 52, "red"); g.text(380, 56, "y(n)", "red", 13, "start");
      g.text(225, 100, "linear? time-invariant? causal? stable? memory?", "black", 12); return g.svg; },

    // ---------------- Ch15 DFT ----------------
    dptwiddle() { const g = mk(450, 175); const cx = 150, cy = 88, R = 65; g.circle(cx, cy, 2 * R, "grey"); g.arrow(cx - 85, cy, cx + 90, cy, "grey").arrow(cx, cy + 82, cx, cy - 82, "grey");
      for (let k = 0; k < 8; k++) { const a = -2 * PI * k / 8, x = cx + R * cos(a), y = cy - R * sin(a); g.dot(x, y, "red"); g.text(x + (cos(a) >= 0 ? 10 : -10), y + (sin(a) > .1 ? 14 : sin(a) < -.1 ? -6 : -8), "W" + "<tspan font-size='9' dy='-6'>" + k + "</tspan>", "red", 12, cos(a) >= 0 ? "start" : "end"); }
      g.text(330, 50, "W" + sub("8") + " = e<tspan font-size='9' dy='-6'>−j2π/8</tspan>", "blue", 13, "middle", "700"); g.text(330, 80, "clockwise steps", "blue", 12); g.text(330, 105, "W<tspan font-size='9' dy='-6'>k+4</tspan> = −W<tspan font-size='9' dy='-6'>k</tspan>", "green", 13, "middle", "700"); g.text(330, 130, "W² = −j, W⁴ = −1", "purple", 12); return g.svg; },
    dpcirc() { const g = mk(450, 150); const ring = (cx, vals, lab, c) => { g.circle(cx, 72, 100, "grey"); vals.forEach((v, i) => { const a = PI / 2 - 2 * PI * i / 4, x = cx + 50 * cos(a), y = 72 - 50 * sin(a); g.circle(x, y, 26, c, { fill: "#fff", fillStyle: "solid" }); g.text(x, y + 5, v, c, 11.5, "middle", "700"); }); g.text(cx, 145, lab, c, 12, "middle", "700"); };
      ring(110, ["x0", "x3", "x2", "x1"], "x(n): anticlockwise", "blue"); ring(330, ["x3", "x2", "x1", "x0"], "x((n − 1))₄", "red"); g.arrow(185, 72, 255, 72, "green"); g.text(220, 64, "delay 1", "green", 11.5); return g.svg; },

    // ---------------- Ch16 FFT ----------------
    dpfft8() { const g = mk(450, 200); const ins = [0, 4, 2, 6, 1, 5, 3, 7], X = [60, 160, 260, 360], y = i => 18 + i * 23;
      ins.forEach((n, i) => { g.text(50, y(i) + 4, "x(" + n + ")", "blue", 11, "end"); g.text(375, y(i) + 4, "X(" + i + ")", "green", 11, "start"); });
      const stage = (s, span) => { for (let i = 0; i < 8; i++) { const j = (Math.floor(i / span) % 2 === 0) ? i + span : i - span; g.line(X[s], y(i), X[s + 1], y(j), "grey", { strokeWidth: .9, roughness: .3 }); g.line(X[s], y(i), X[s + 1], y(i), "grey", { strokeWidth: .9, roughness: .3 }); } for (let i = 0; i < 8; i++) g.dot(X[s + 1], y(i), ["red", "purple", "orange"][s]); };
      for (let i = 0; i < 8; i++) g.dot(X[0], y(i), "blue"); stage(0, 1); stage(1, 2); stage(2, 4);
      g.text(110, 198, "stage 1", "red", 11).text(210, 198, "stage 2", "purple", 11).text(310, 198, "stage 3", "orange", 11); return g.svg; },
    dpbutter() { const g = mk(450, 130); g.dot(80, 30, "blue").dot(80, 100, "blue").dot(300, 30, "green").dot(300, 100, "green"); g.text(70, 34, "A", "blue", 14, "end", "700"); g.text(70, 104, "B", "blue", 14, "end", "700");
      g.arrow(80, 30, 295, 30, "black"); g.arrow(80, 100, 295, 32, "black"); g.arrow(80, 30, 295, 98, "black"); g.arrow(80, 100, 295, 100, "black"); g.text(150, 115, "× W", "red", 13, "middle", "700"); g.text(250, 115, "−1", "red", 13, "middle", "700");
      g.text(310, 34, "A + WB", "green", 13, "start", "700"); g.text(310, 104, "A − WB", "green", 13, "start", "700"); return g.svg; },

    // ---------------- Ch17 FIR ----------------
    dpgibbs() { const g = mk(440, 150); g.axes(40, 125, 380, 110, "ω", "|H|"); const X = w => 40 + w * 110, Y = v => 125 - v * 85;
      g.path([[X(0), Y(1)], [X(1.2), Y(1)], [X(1.2), Y(0)], [X(3.2), Y(0)]], "grey", { strokeWidth: 1.2 });
      const Nh = 9, H = w => { let s = 1.2 / PI; for (let n = 1; n <= Nh; n++) s += 2 * sin(1.2 * n) / (PI * n) * cos(w * n); return s; }; g.fn(H, 0, PI, X, Y, "red", 160);
      g.text(X(1.25), Y(1.12), "Gibbs ripples (≈ 9 %)", "red", 12, "start"); g.text(X(.4), Y(.55), "ideal", "grey", 11.5); return g.svg; },
    dpspec() { const g = mk(440, 150); g.axes(40, 125, 380, 110, "ω", "|H|"); const X = w => 40 + w * 110, Y = v => 125 - v * 85;
      g.rect(X(0), Y(1.08), X(1) - X(0), Y(.9) - Y(1.08), "blue", { fill: "#dfe8ff", fillStyle: "solid", roughness: .3 }); g.rect(X(1.5), Y(.12), X(3.1) - X(1.5), Y(0) - Y(.12), "red", { fill: "#ffe0dc", fillStyle: "solid", roughness: .3 });
      g.fn(w => w < 1 ? 1 + .06 * sin(9 * w) : w < 1.5 ? 1 - (w - 1) * 1.9 : .06 * abs(sin(8 * w)), 0, 3.1, X, Y, "green", 160);
      g.text(X(.5), Y(1.18), "pass band δ" + sub("p"), "blue", 11.5); g.text(X(2.3), Y(.25), "stop band δ" + sub("s"), "red", 11.5); g.text(X(1), 140, "ω" + sub("p"), "black", 12); g.text(X(1.5), 140, "ω" + sub("s"), "black", 12); g.text(X(1.25), Y(.55), "transition", "purple", 11); return g.svg; },
    dpwin() { const g = mk(440, 150); g.axes(40, 125, 380, 110, "n", "w(n)"); const X = t => 50 + t * 330, Y = v => 125 - v * 95;
      g.path([[X(0), Y(0)], [X(0), Y(1)], [X(1), Y(1)], [X(1), Y(0)]], "grey"); g.fn(t => 1 - abs(2 * t - 1), 0, 1, X, Y, "orange", 60); g.fn(t => .54 - .46 * cos(2 * PI * t), 0, 1, X, Y, "blue", 80); g.fn(t => .42 - .5 * cos(2 * PI * t) + .08 * cos(4 * PI * t), 0, 1, X, Y, "red", 80);
      g.text(X(.03), Y(1.06), "rectangular", "grey", 11, "start"); g.text(X(.24), Y(.62), "Bartlett", "orange", 11, "end"); g.text(X(.13), Y(.25), "Hamming", "blue", 11, "end"); g.text(X(.72), Y(.4), "Blackman", "red", 11, "start"); return g.svg; },
    dpfirdf() { const g = mk(450, 140); g.text(10, 34, "x(n)", "blue", 12, "start"); g.line(45, 30, 380, 30, "black");
      for (let k = 0; k < 4; k++) { const x = 70 + k * 100; if (k < 3) box(g, x + 30, 18, 40, 24, "z⁻¹", "purple", 11); g.line(x, 30, x, 75); g.poly([[x - 9, 75], [x + 9, 75], [x, 90]], "red", { fill: "#fff", fillStyle: "solid" }); g.text(x + 12, 85, "h(" + k + ")", "red", 11, "start"); g.line(x, 90, x, 110); }
      g.line(70, 110, 400, 110, "green"); g.arrow(370, 110, 420, 110, "green"); g.text(420, 102, "y(n)", "green", 12, "end"); g.text(225, 135, "tapped delay line: N multipliers, N − 1 delays", "black", 11.5); return g.svg; },

    // ---------------- Ch18 IIR ----------------
    dpbw() { const g = mk(440, 160); g.axes(40, 135, 380, 120, "Ω/Ω" + sub("c"), "|H|"); const X = w => 40 + w * 120, Y = v => 135 - v * 100;
      [[1, "grey"], [2, "orange"], [4, "blue"], [8, "red"]].forEach(([N, c]) => g.fn(w => 1 / sqrt(1 + Math.pow(w, 2 * N)), 0, 3, X, Y, c, 100));
      g.dash(X(1), Y(.707), X(1), 135, "green"); g.dash(40, Y(.707), X(1), Y(.707), "green"); g.text(X(1), 150, "1", "green", 12); g.text(36, Y(.707) + 4, "0.707", "green", 11, "end");
      g.text(X(2.2), Y(.62), "N = 1", "grey", 11); g.text(X(2.2), Y(.32), "N = 2", "orange", 11); g.text(X(.5), Y(.5), "N = 4, 8 (steeper)", "red", 11); g.text(X(2.1), Y(1), "flat, monotonic", "blue", 12, "middle", "700"); return g.svg; },
    dppoles() { const g = mk(450, 165); const P = (cx, title, N, ell) => { g.arrow(cx - 75, 82, cx + 50, 82, "grey").arrow(cx, 155, cx, 10, "grey"); const a = ell ? 30 : 60, b = 60;
        const pts = []; for (let t = PI / 2; t <= 3 * PI / 2 + .01; t += .05) pts.push([cx + a * cos(t), 82 - b * sin(t)]); g.path(pts, "grey", { strokeWidth: 1, strokeLineDash: [4, 4] });
        for (let k = 1; k <= N; k++) { const ph = PI / 2 + (2 * k - 1) * PI / (2 * N); g.text(cx + a * cos(ph), 82 - b * sin(ph) + 5, "×", "red", 16, "middle", "700"); } g.text(cx, 162, title, ell ? "purple" : "blue", 12, "middle", "700"); };
      P(130, "Butterworth: circle", 4, false); P(340, "Chebyshev: ellipse", 4, true); return g.svg; },
    dpcheb() { const g = mk(440, 160); g.axes(40, 135, 380, 120, "Ω/Ω" + sub("p"), "|H|"); const X = w => 40 + w * 120, Y = v => 135 - v * 100, eps = .5;
      const C = (N, x) => abs(x) <= 1 ? cos(N * Math.acos(x)) : Math.cosh(N * Math.acosh(x)); g.fn(w => 1 / sqrt(1 + eps * eps * C(4, w) ** 2), 0, 2.6, X, Y, "purple", 200);
      g.fn(w => 1 / sqrt(1 + Math.pow(w, 8)), 0, 2.6, X, Y, "blue", 100); g.dash(40, Y(1 / sqrt(1 + eps * eps)), X(1), Y(1 / sqrt(1 + eps * eps)), "grey"); g.text(46, Y(.89) + 16, "1/√(1+ε²)", "grey", 10.5, "start");
      g.text(X(.5), Y(1.17), "equiripple pass band (N = 4)", "purple", 11.5); g.text(X(1.6), Y(.55), "Butterworth N = 4", "blue", 11.5, "start"); g.text(X(1.2), Y(.12), "Chebyshev falls faster", "purple", 11.5, "start"); return g.svg; },
    dpwarp() { const g = mk(440, 160); g.axes(40, 135, 360, 120, "ω", "Ω"); const X = w => 40 + w * 100, Y = W => 135 - W * 22;
      g.fn(w => 2 * Math.tan(w / 2), 0, 2.85, X, Y, "red", 100); g.fn(w => w, 0, 3.1, X, Y, "grey", 20); g.dash(X(PI), 135, X(PI), 20, "grey"); g.text(X(PI), 150, "π", "black", 13);
      g.text(X(2.4), Y(5.2), "Ω = (2/T) tan(ω/2)", "red", 12, "end", "700"); g.text(X(2.9), Y(2.4), "linear (no warping)", "grey", 11, "end"); g.text(250, 155, "bilinear: whole jΩ axis squeezed into 0 … π", "black", 11.5); return g.svg; },
    dpdf2() { const g = mk(450, 175); const cx = 200; g.text(15, 34, "x(n)", "blue", 12, "start"); g.arrow(50, 30, 75, 30, "blue"); g.circle(88, 30, 24, "red", { fill: "#fff", fillStyle: "solid" }); g.text(88, 35, "Σ", "red", 13, "middle", "700");
      g.line(100, 30, cx, 30); g.line(cx, 30, cx, 50); box(g, cx - 20, 50, 40, 24, "z⁻¹", "purple", 11); g.line(cx, 74, cx, 100); box(g, cx - 20, 100, 40, 24, "z⁻¹", "purple", 11); g.line(cx, 124, cx, 150);
      [[30, "b₀"], [87, "b₁"], [150, "b₂"]].forEach(([y, b]) => { g.arrow(cx, y, 300, y, "green"); g.text(260, y - 5, b, "green", 11.5); }); g.line(300, 30, 300, 150, "green"); g.arrow(300, 30, 360, 30, "green"); g.text(365, 34, "y(n)", "green", 12, "start");
      [[87, "−a₁"], [150, "−a₂"]].forEach(([y, a]) => { g.line(cx, y, 88, y, "orange"); g.text(140, y - 5, a, "orange", 11.5); }); g.line(88, 150, 88, 42, "orange"); g.arrow(88, 60, 88, 42, "orange");
      g.text(390, 120, "shared delays", "purple", 11.5, "middle"); g.text(390, 138, "= canonic", "purple", 11.5, "middle"); return g.svg; },

    dpfs() { const g = mk(440, 110); g.text(220, 40, "8085 · 8086 · 8051 · 8255 · 8253 · 8279 · 8257", "blue", 15, "middle", "700"); g.text(220, 72, "DFT · FFT (N/2)log₂N · FIR · IIR", "red", 14, "middle", "700"); g.text(220, 98, "write every control word once", "green", 12); return g.svg; }
  });
})();
