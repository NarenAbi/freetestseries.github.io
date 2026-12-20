# Figures for the Digital Processors and Communication chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"
FILL = "#eef3ff"
WARM = "#fff7ed"


def box(f, x, y, w, h, fill=FILL, color=INK):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{color}" stroke-width="2"/>')


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}" fill="none"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def circle(f, x, y, r, fill="#fff", color=INK):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="2"/>')


def stem(f, x, y0, y, color=BLUE):
    f.wire((x, y0), (x, y), color=color, w=3)
    f.el.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}" stroke="{color}"/>')


def figs():
    F = {}
    # ===================================================== Chapter 1 – 8085 / 8086
    # c1_seg: 8086 physical address formation, DS = 3000H, offset (BX) = 0250H
    f = Fig(460, 230)
    box(f, 30, 40, 150, 44); f.text(105, 68, "DS = 3000H", size=16, bold=True)
    f.text(105, 30, "segment register", size=13, color=GREY)
    box(f, 30, 140, 150, 44); f.text(105, 168, "BX = 0250H", size=16, bold=True)
    f.text(105, 206, "offset (effective address)", size=13, color=GREY)
    f.arrow(180, 62, 240, 62); f.text(212, 52, "× 10H", size=13, color=RED, bold=True)
    circle(f, 270, 112, 24, fill=WARM); f.text(270, 119, "Σ", size=22, bold=True)
    f.wire((240, 62), (270, 62)); f.arrow(270, 62, 270, 88)
    f.wire((180, 162), (270, 162)); f.arrow(270, 162, 270, 136)
    f.arrow(294, 112, 350, 112)
    box(f, 350, 92, 96, 40, fill="#ecfdf5"); f.text(398, 118, "20-bit PA", size=14, bold=True, color=GREEN)
    F["c1_seg"] = f

    # c1_status: 8085 status signals during one machine cycle
    f = Fig(460, 220)
    rows = [("IO/M\u0305", 0), ("S\u2081", 0), ("S\u2080", 1)]
    for i, (nm, v) in enumerate(rows):
        y = 45 + i * 60
        f.text(60, y + 5, nm, "end", 16, bold=True)
        yy = y - 14 if v else y + 14
        poly(f, [(80, y), (110, yy), (330, yy), (360, y)], color=BLUE)
        f.text(372, y + 6, "= 1 (HIGH)" if v else "= 0 (LOW)", "start", 14, color=RED, bold=True)
    f.text(230, 212, "levels held throughout the machine cycle", size=13, color=GREY)
    F["c1_status"] = f

    # c1_stack: stack memory, SP = 2050H; 2050H = 1AH, 2051H = 3CH
    f = Fig(470, 240)
    cells = [("204FH", "77H"), ("2050H", "1AH"), ("2051H", "3CH"), ("2052H", "5DH")]
    for i, (a, d) in enumerate(cells):
        y = 30 + i * 46
        f.text(120, y + 29, a, "end", 15, bold=True)
        box(f, 132, y, 110, 46, fill=WARM if a in ("2050H", "2051H") else "#fff")
        f.text(187, y + 29, d, size=17, bold=True)
    f.arrow(330, 99, 248, 99, color=RED, w=3); f.text(338, 104, "SP = 2050H", "start", 15, color=RED, bold=True)
    f.text(187, 228, "memory (stack area)", size=13, color=GREY)
    F["c1_stack"] = f

    # c1_intr: 8085 interrupt pins in order of priority
    f = Fig(540, 230)
    box(f, 250, 20, 150, 190); f.text(325, 118, "8085", size=22, bold=True)
    pins = [("TRAP", "highest priority"), ("RST 7.5", ""), ("RST 6.5", ""), ("RST 5.5", ""), ("INTR", "lowest priority")]
    for i, (nm, note) in enumerate(pins):
        y = 45 + i * 36
        f.wire((180, y), (250, y))
        f.text(172, y + 5, nm, "end", 15, bold=True, color=INK)
        if note: f.text(410, y + 5, note, "start", 12, color=GREY)
    F["c1_intr"] = f

    # ===================================================== Chapter 2 – 8051, interfacing, peripherals
    # c2_dec: 3-to-8 decoder on A15–A13 selecting 8 KB memory chips
    f = Fig(480, 260)
    box(f, 150, 30, 110, 200); f.text(205, 120, "3-to-8", size=16, bold=True); f.text(205, 140, "decoder", size=15, bold=True)
    for i, nm in enumerate(["A15 (C)", "A14 (B)", "A13 (A)"]):
        y = 70 + i * 40
        f.wire((80, y), (150, y)); f.text(74, y + 5, nm, "end", 14, bold=True)
    for k in range(8):
        y = 42 + k * 24
        f.wire((260, y), (300, y)); f.text(266 + 40, y + 5, "Y%d" % k, "start", 12, color=GREY)
    yk = 42 + 2 * 24
    f.wire((330, yk), (360, yk)); box(f, 360, yk - 22, 110, 44, fill=WARM)
    f.text(415, yk - 2, "8 KB chip", size=13, bold=True); f.text(415, yk + 15, "(CS\u0305 on Y2)", size=12, color=RED)
    f.text(205, 252, "A12–A0 go to every chip", size=13, color=GREY)
    F["c2_dec"] = f

    # c2_cw: 8255 control word written as bits
    f = Fig(480, 150)
    bits = "10011011"
    for i, b in enumerate(bits):
        x = 40 + i * 52
        box(f, x, 40, 52, 50, fill=WARM if i == 0 else "#fff")
        f.text(x + 26, 74, b, size=22, bold=True, color=RED if i == 0 else INK)
        f.text(x + 26, 110, "D%d" % (7 - i), size=13, color=GREY)
    f.text(240, 28, "Control word sent to the 8255 control register", size=14, bold=True)
    f.text(240, 140, "(D7 = 1 → I/O mode)", size=13, color=GREY)
    F["c2_cw"] = f

    # c2_8253: output of an 8253 counter – one clock-wide low pulse every 5 clocks
    f = Fig(500, 210)
    f.text(40, 60, "CLK", "end", 15, bold=True)
    pts = []
    x = 50
    for k in range(15):
        pts += [(x, 70), (x, 45), (x + 13, 45), (x + 13, 70)]; x += 26
    poly(f, pts + [(x, 70)], color=INK, w=2)
    f.text(40, 150, "OUT", "end", 15, bold=True)
    hi, lo = 125, 160
    o = [(50, hi)]
    for p in (4, 9, 14):
        xs = 50 + p * 26
        o += [(xs, hi), (xs, lo), (xs + 26, lo), (xs + 26, hi)]
    o += [(50 + 15 * 26, hi)]
    poly(f, o, color=BLUE)
    f.text(255, 200, "count N = 5 loaded · output repeats every 5 clock pulses", size=13, color=GREY)
    F["c2_8253"] = f

    # c2_ram: 8051 internal RAM map (lower 128 bytes) with region X
    f = Fig(420, 250)
    regs = [("00H – 1FH", "4 register banks (R0–R7)", "#fff"), ("20H – 2FH", "X", WARM), ("30H – 7FH", "general-purpose (scratch-pad) RAM", "#fff")]
    hs = [60, 50, 100]
    y = 20
    for (rng, nm, fl), h in zip(regs, hs):
        box(f, 130, y, 270, h, fill=fl)
        f.text(120, y + h / 2 + 5, rng, "end", 14, bold=True)
        f.text(265, y + h / 2 + 5, nm, size=14 if nm != "X" else 20, bold=nm == "X", color=RED if nm == "X" else INK)
        y += h
    f.text(265, 244, "8051 internal data RAM (lower 128 bytes)", size=13, color=GREY)
    F["c2_ram"] = f

    # ===================================================== Chapter 3 – signals, DFT, FFT, filters
    # c3_seq: x(n) = {1, 2, 1, 0}
    f = Fig(400, 210)
    ox, oy = 60, 160
    f.arrow(30, oy, 370, oy); f.arrow(ox, 190, ox, 30)
    f.text(372, oy + 24, "n", "end", 15, bold=True); f.text(ox + 8, 34, "x(n)", "start", 15, bold=True)
    vals = [1, 2, 1, 0]
    for n, v in enumerate(vals):
        x = ox + 50 + n * 70
        if v: stem(f, x, oy, oy - v * 50)
        else: f.el.append(f'<circle cx="{x}" cy="{oy}" r="5" fill="{BLUE}"/>')
        f.text(x, oy + 22, str(n), size=14)
        f.text(x + 14, oy - v * 50 - 6, str(v), "start", 14, color=RED, bold=True)
    F["c3_seq"] = f

    # c3_bfly: radix-2 DIT butterfly
    f = Fig(440, 200)
    f.text(50, 55, "a = 5", "end", 16, bold=True); f.text(50, 155, "b = 3", "end", 16, bold=True)
    f.dot(70, 50); f.dot(70, 150)
    f.wire((60, 50), (70, 50)); f.wire((60, 150), (70, 150))
    f.wire((70, 150), (130, 150)); f.text(130, 140, "W\u2080 = 1", size=13, color=RED, bold=True)
    f.arrow(70, 50, 330, 50); f.arrow(130, 150, 330, 150)
    f.arrow(70, 50, 330, 150); f.arrow(130, 150, 330, 50)
    f.text(300, 170, "−1", size=14, color=RED, bold=True)
    f.dot(330, 50); f.dot(330, 150)
    f.text(345, 55, "A", "start", 17, bold=True); f.text(345, 155, "B", "start", 17, bold=True)
    F["c3_bfly"] = f

    # c3_pz: pole-zero plot in the z-plane, poles at ±j0.5, zero at z = 0 ... unit circle
    f = Fig(360, 300)
    cx, cy, R = 180, 150, 110
    f.arrow(40, cy, 330, cy); f.arrow(cx, 280, cx, 20)
    f.text(332, cy + 22, "Re z", "end", 13); f.text(cx + 8, 26, "Im z", "start", 13)
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 5"/>')
    f.text(cx + R + 4, cy - 8, "1", "start", 13, color=GREY)
    for py in (cy - R * 0.5, cy + R * 0.5):
        f.wire((cx - 8, py - 8), (cx + 8, py + 8), color=RED, w=3); f.wire((cx - 8, py + 8), (cx + 8, py - 8), color=RED, w=3)
    f.text(cx + 14, cy - R * 0.5 + 5, "j0.5", "start", 14, color=RED, bold=True)
    f.text(cx + 14, cy + R * 0.5 + 5, "−j0.5", "start", 14, color=RED, bold=True)
    f.el.append(f'<circle cx="{cx - R * 0.8}" cy="{cy}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
    f.text(cx - R * 0.8, cy + 24, "−0.8", size=13, color=BLUE, bold=True)
    f.text(60, 290, "unit circle shown dashed", "start", 12, color=GREY)
    F["c3_pz"] = f

    # c3_win: triangular window w(n)
    f = Fig(420, 210)
    ox, oy = 50, 170
    f.arrow(30, oy, 400, oy); f.arrow(ox, 195, ox, 25)
    f.text(402, oy + 24, "n", "end", 15, bold=True); f.text(ox + 8, 30, "w(n)", "start", 15, bold=True)
    N = 9
    for n in range(N):
        v = 1 - abs(n - 4) / 4
        x = ox + 30 + n * 38
        if v > 0: stem(f, x, oy, oy - v * 120, color=GREEN)
        else: f.el.append(f'<circle cx="{x}" cy="{oy}" r="5" fill="{GREEN}"/>')
        f.text(x, oy + 22, str(n), size=13)
    poly(f, [(ox + 30, oy), (ox + 30 + 4 * 38, oy - 120), (ox + 30 + 8 * 38, oy)], color=GREY, w=1.5, dash=True)
    f.text(ox + 30 + 4 * 38 + 10, oy - 124, "1", "start", 13, color=RED, bold=True)
    F["c3_win"] = f

    # ===================================================== Chapter 4 – digital communication
    # c4_quant: 3-bit uniform quantiser, 0–8 V, sample at 5.4 V
    f = Fig(460, 290)
    ox, oy = 90, 260
    f.arrow(ox, oy, 430, oy); f.arrow(ox, oy, ox, 20)
    f.text(ox + 8, 26, "level (V)", "start", 13)
    for k in range(9):
        y = oy - k * 28
        f.wire((ox - 5, y), (ox, y)); f.text(ox - 10, y + 5, str(k), "end", 12, color=GREY)
        f.wire((ox, y), (420, y), color="#e2e8f0", w=1)
    for k in range(8):
        y = oy - k * 28 - 14
        f.text(424, y + 5, format(k, "03b"), "start", 12, color=BLUE, bold=True)
    xs = 260; ys = oy - 5.4 * 28
    f.wire((xs, oy), (xs, ys), color=RED, dash=True)
    f.el.append(f'<circle cx="{xs}" cy="{ys}" r="6" fill="{RED}" stroke="{RED}"/>')
    f.text(xs + 10, ys - 8, "sample = 5.4 V", "start", 14, color=RED, bold=True)
    f.text(260, 284, "step size 1 V · codes on the right", size=13, color=GREY)
    F["c4_quant"] = f

    # c4_dm: delta-modulator staircase for 7 sampling instants
    f = Fig(460, 250)
    ox, oy = 50, 190
    f.arrow(ox, oy, 440, oy); f.arrow(ox, oy, ox, 20)
    f.text(442, oy + 24, "t", "end", 15, bold=True)
    steps = [1, 1, 1, -1, 1, -1, -1]
    lvl = 0; x = ox + 10; pts = [(x, oy - 40)]
    for k, s in enumerate(steps):
        lvl += s
        y = oy - 40 - lvl * 26
        pts += [(x, y), (x + 50, y)]
        f.wire((x, oy), (x, oy + 6), color=GREY)
        f.text(x + 25, oy + 22, "T%d" % (k + 1), size=12, color=GREY)
        x += 50
    poly(f, pts, color=BLUE)
    f.text(250, 244, "each step = ±Δ at every sampling instant", size=13, color=GREY)
    F["c4_dm"] = f

    # c4_ring: ring topology of 6 nodes
    f = Fig(320, 280)
    cx, cy, R = 160, 140, 100
    pts = [(cx + R * math.cos(math.radians(90 + k * 60)), cy - R * math.sin(math.radians(90 + k * 60))) for k in range(6)]
    for i in range(6):
        f.wire(pts[i], pts[(i + 1) % 6], w=3, color=BLUE)
    for i, (x, y) in enumerate(pts):
        box(f, x - 22, y - 16, 44, 32, fill=WARM); f.text(x, y + 6, "N%d" % (i + 1), size=13, bold=True)
    F["c4_ring"] = f

    # c4_osi: OSI stack with one layer marked X
    f = Fig(400, 330)
    names = ["Application", "Presentation", "Session", "X", "Network", "Data link", "Physical"]
    for i, nm in enumerate(names):
        y = 18 + i * 42
        box(f, 120, y, 190, 38, fill=WARM if nm == "X" else "#fff")
        f.text(215, y + 25, nm, size=16 if nm == "X" else 14, bold=True, color=RED if nm == "X" else INK)
        f.text(110, y + 25, "Layer %d" % (7 - i), "end", 12, color=GREY)
    F["c4_osi"] = f
    return F
