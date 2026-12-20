# Figures for the Digital Electronics chapter-wise tests (Analog and Digital Electronics, Chapters 6–8).
from mockfig import Fig, INK, BLUE, RED, GREEN

GREY = "#64748b"
FILL = "#eef3ff"


def gate(f, kind, x, y, h=44):
    """Gate body with left edge at x, centre height y; returns output point."""
    w = 56
    top, bot = y - h / 2, y + h / 2
    if kind in ("AND", "NAND"):
        f.path(f"M{x},{top} L{x + w / 2},{top} A{h / 2},{h / 2} 0 0 1 {x + w / 2},{bot} L{x},{bot} Z", fill="#fff")
        ox = x + w / 2 + h / 2
    elif kind in ("OR", "NOR", "XOR"):
        f.path(f"M{x},{top} Q{x + w * 0.55},{top} {x + w},{y} Q{x + w * 0.55},{bot} {x},{bot} Q{x + 12},{y} {x},{top} Z", fill="#fff")
        if kind == "XOR": f.path(f"M{x - 8},{top} Q{x + 4},{y} {x - 8},{bot}")
        ox = x + w
    elif kind == "NOT":
        f.path(f"M{x},{top + 6} L{x + 40},{y} L{x},{bot - 6} Z", fill="#fff"); ox = x + 40
        f.el.append(f'<circle cx="{ox + 5}" cy="{y}" r="5" fill="#fff"/>'); return (ox + 10, y)
    if kind in ("NAND", "NOR"):
        f.el.append(f'<circle cx="{ox + 5}" cy="{y}" r="5" fill="#fff"/>'); ox += 10
    return (ox, y)


def box(f, x, y, w, h, fill=FILL):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="2"/>')


def bar(f, x, y, s, size=16, bold=True, a="end"):
    """Text with an overline (active-low / complement label)."""
    f.text(x, y, s, a, size, bold=bold)
    wd = 0.62 * size * len(s)
    x1 = x - wd if a == "end" else (x - wd / 2 if a == "middle" else x)
    f.wire((x1 + 1, y - size + 1), (x1 + wd - 1, y - size + 1), w=1.6)


def wave(f, x0, y, levels, w, h=34, color=BLUE):
    """Digital waveform: levels per segment of width w, baseline y (LOW), HIGH at y-h."""
    pts, prev = [], None
    for i, v in enumerate(levels):
        yy = y - h * v; xs = x0 + i * w
        if prev is not None and prev != v: pts.append((xs, y - h * prev))
        pts += [(xs, yy), (xs + w, yy)]; prev = v
    f.el.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" stroke="{color}" stroke-width="3" fill="none"/>')


def mos(f, x, y, p=False, lab=None):
    """Vertical MOSFET; channel at x, leads end at (x+20, y-40) and (x+20, y+40). Gate input from the left."""
    f.wire((x + 20, y - 40), (x + 20, y - 20), (x, y - 20)); f.wire((x, y - 24), (x, y + 24), w=3)
    f.wire((x, y + 20), (x + 20, y + 20), (x + 20, y + 40))
    f.wire((x - 9, y - 20), (x - 9, y + 20), w=3)
    if p:
        f.el.append(f'<circle cx="{x - 15}" cy="{y}" r="5" fill="#fff"/>'); f.wire((x - 20, y), (x - 44, y))
    else:
        f.wire((x - 9, y), (x - 44, y))
    if lab: f.text(x - 50, y + 6, lab, "end", 16, bold=True)


def kmap(f, x0, y0, c, rows, cols, vals, rlab, clab, corner):
    for r in range(len(rows)):
        for k in range(len(cols)):
            v = vals[r][k]
            f.el.append(f'<rect x="{x0 + k * c}" y="{y0 + r * c}" width="{c}" height="{c}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
            col = BLUE if v == "1" else (RED if v == "X" else "#9aa3b2")
            f.text(x0 + k * c + c / 2, y0 + r * c + c / 2 + 8, v, size=22, bold=v != "0", color=col)
    for k, s in enumerate(cols): f.text(x0 + k * c + c / 2, y0 - 10, s, size=15)
    for r, s in enumerate(rows): f.text(x0 - 12, y0 + r * c + c / 2 + 6, s, "end", 15)
    f.wire((x0 - 44, y0 - 40), (x0, y0))
    f.text(x0 - 4, y0 - 32, clab, "start", 15, bold=True); f.text(x0 - 32, y0 - 2, rlab, "end", 15, bold=True)


def ff(f, x, y, name, lefts, rights, w=90, h=110, clk=True):
    """Flip-flop box: lefts/rights = list of (pin label, overline?) placed evenly; returns pin coordinates."""
    box(f, x, y, w, h)
    f.text(x + w / 2, y - 8, name, size=14, bold=True, color=GREY)
    pins = {}
    for i, (s, ov) in enumerate(lefts):
        yy = y + h * (i + 1) / (len(lefts) + 1)
        if ov: bar(f, x + 8, yy + 5, s, size=15, a="start")
        else: f.text(x + 8, yy + 5, s, "start", 15, bold=True)
        pins[s] = (x, yy)
    for i, (s, ov) in enumerate(rights):
        yy = y + h * (i + 1) / (len(rights) + 1)
        if ov: bar(f, x + w - 8, yy + 5, s, size=15, a="end")
        else: f.text(x + w - 8, yy + 5, s, "end", 15, bold=True)
        pins[s + ("'" if ov else "")] = (x + w, yy)
    if clk:
        cy = y + h - 16
        f.wire((x, cy - 8), (x + 10, cy), (x, cy + 8)); pins["CLK"] = (x, cy)
    return pins


def figs():
    F = {}
    # ===================================================== Chapter 6 – gates and logic families
    # g_ckt: Y = A·(A + B)'
    f = Fig(440, 170, dx=20)
    f.text(22, 55, "A", "end", 17, bold=True); f.text(22, 135, "B", "end", 17, bold=True)
    f.wire((28, 50), (100, 50)); f.dot(100, 50); f.wire((100, 50), (100, 79), (140, 79))
    f.wire((28, 130), (120, 130), (120, 101), (140, 101))
    o = gate(f, "NOR", 140, 90)
    f.wire((100, 50), (270, 50), (270, 99), (300, 99))
    f.wire(o, (240, 90), (240, 121), (300, 121))
    o2 = gate(f, "AND", 300, 110)
    f.wire(o2, (400, 110)); f.text(410, 116, "Y", "start", 17, bold=True)
    F["g_ckt"] = f

    # g_wave: XNOR identification
    f = Fig(420, 250, dx=20)
    x0, w = 70, 75
    for i, (lab, lv) in enumerate((("A", [0, 0, 1, 1]), ("B", [0, 1, 0, 1]), ("Y", [1, 0, 0, 1]))):
        y = 70 + i * 70
        f.text(x0 - 20, y - 10, lab, "end", 17, bold=True)
        f.wire((x0, y), (x0 + 4 * w, y), color="#cbd5e1", w=1)
        wave(f, x0, y, lv, w, color=RED if lab == "Y" else BLUE)
    for k in range(1, 4): f.wire((x0 + k * w, 26), (x0 + k * w, 216), dash=True, color="#cbd5e1", w=1)
    f.text(x0 + 2 * w, 244, "Inputs A, B and output Y of a two-input gate", size=13, color=GREY)
    F["g_wave"] = f

    # g_levels: LS-TTL voltage levels
    f = Fig(560, 300, dx=10)
    yv = lambda v: 260 - v * 44
    f.arrow(60, 268, 60, 20); f.text(52, 26, "V", "end", 15, bold=True)
    for v in (0, 1, 2, 3, 4, 5):
        f.wire((55, yv(v)), (60, yv(v))); f.text(48, yv(v) + 5, str(v), "end", 13)
    for (x, title, hi, lo, hl, ll) in ((120, "Output (driving gate)", 2.7, 0.4, "V_{OH(min)} = 2.7 V", "V_{OL(max)} = 0.4 V"),
                                       (330, "Input (driven gate)", 2.0, 0.8, "V_{IH(min)} = 2.0 V", "V_{IL(max)} = 0.8 V")):
        f.el.append(f'<rect x="{x}" y="{yv(5)}" width="70" height="{yv(hi) - yv(5)}" fill="#dbeafe" stroke="{BLUE}" stroke-width="2"/>')
        f.el.append(f'<rect x="{x}" y="{yv(lo)}" width="70" height="{yv(0) - yv(lo)}" fill="#ffedd5" stroke="{RED}" stroke-width="2"/>')
        f.text(x + 35, yv(4) + 6, "HIGH", size=14, color=BLUE, bold=True)
        f.text(x + 35, 288, title, size=13, color=GREY)
        f.text(x + 78, yv(hi) + 5, hl, "start", 13); f.text(x + 78, yv(lo) + 2, ll, "start", 13)
        f.text(x + 35, yv(lo) + 15 if lo > 0.5 else yv(lo) - 6, "LOW", size=12, color=RED, bold=True)
    F["g_levels"] = f

    # g_cmos: CMOS two-input NAND
    f = Fig(420, 380, dx=10)
    f.wire((80, 30), (330, 30)); f.text(205, 22, "V_{DD}", size=15, bold=True)
    for x, lab in ((110, "A"), (240, "B")):
        mos(f, x, 90, p=True, lab=lab)
        f.wire((x + 20, 50), (x + 20, 30)); f.dot(x + 20, 30)
        f.wire((x + 20, 130), (x + 20, 150)); f.dot(x + 20, 150)
    f.wire((130, 150), (330, 150)); f.dot(195, 150); f.term(334, 150); f.text(350, 156, "Y", "start", 17, bold=True)
    mos(f, 175, 210, lab="A"); f.wire((195, 170), (195, 150))
    mos(f, 175, 290, lab="B")
    f.ground(195, 345); f.wire((195, 330), (195, 345))
    f.text(320, 95, "p-MOS", "middle", 13, color=GREY); f.text(270, 255, "n-MOS", "start", 13, color=GREY)
    F["g_cmos"] = f

    # g_tied: two NAND gates with tied inputs in cascade
    f = Fig(440, 130, dx=20)
    f.text(22, 70, "A", "end", 17, bold=True)
    f.wire((28, 65), (90, 65)); f.dot(90, 65); f.wire((90, 65), (90, 54), (120, 54)); f.wire((90, 65), (90, 76), (120, 76))
    o = gate(f, "NAND", 120, 65)
    f.wire(o, (230, 65)); f.dot(230, 65); f.wire((230, 65), (230, 54), (260, 54)); f.wire((230, 65), (230, 76), (260, 76))
    o2 = gate(f, "NAND", 260, 65)
    f.wire(o2, (400, 65)); f.text(410, 71, "Y", "start", 17, bold=True)
    F["g_tied"] = f

    # ===================================================== Chapter 7 – Boolean algebra and combinational circuits
    # k_map4: F = A'B' + BD
    f = Fig(400, 300, dx=10)
    ones = {(0, k) for k in range(4)} | {(1, 1), (1, 2), (2, 1), (2, 2)}
    vals = [["1" if (r, k) in ones else "0" for k in range(4)] for r in range(4)]
    kmap(f, 130, 70, 52, ["00", "01", "11", "10"], ["00", "01", "11", "10"], vals, "AB", "CD", None)
    F["k_map4"] = f

    # k_map3: ones m0, m2 ; don't care m4, m6
    f = Fig(400, 200)
    vals = [["1", "0", "0", "1"], ["X", "0", "0", "X"]]
    kmap(f, 120, 64, 60, ["0", "1"], ["00", "01", "11", "10"], vals, "A", "BC", None)
    F["k_map3"] = f

    # m_mux: 4:1 MUX, I0 = 1, I1 = 0, I2 = 0, I3 = 1
    f = Fig(440, 300, dx=10)
    box(f, 190, 30, 170, 200)
    f.text(300, 56, "4 : 1 MUX", size=15, bold=True)
    ys = {0: 70, 1: 115, 2: 160, 3: 205}
    for i, y in ys.items(): f.text(200, y + 5, "I_{%d}" % i, "start", 14)
    f.term(60, 70); f.text(48, 75, "V_{CC} (1)", "end", 14); f.wire((64, 70), (190, 70))
    f.dot(140, 70); f.wire((140, 70), (140, 92), (165, 92), (165, 205), (190, 205))
    f.wire((190, 115), (120, 115), (120, 121)); f.ground(120, 121)
    f.wire((190, 160), (100, 160), (100, 166)); f.ground(100, 166)
    f.wire((360, 130), (410, 130)); f.term(414, 130); f.text(414, 118, "Y", "middle", 16, bold=True)
    for xx, s, v in ((240, "S_{1}", "A"), (310, "S_{0}", "B")):
        f.text(xx, 222, s, size=13); f.wire((xx, 230), (xx, 268)); f.term(xx, 272); f.text(xx, 296, v, size=15, bold=True)
    F["m_mux"] = f

    # d_dec: 3-to-8 decoder, outputs 3, 5, 6, 7 ORed
    f = Fig(470, 300, dx=60)
    box(f, 110, 20, 130, 260)
    f.text(175, 145, "3 : 8", size=16, bold=True); f.text(175, 166, "Decoder", size=14, bold=True)
    for i, (lab, y) in enumerate((("A (MSB)", 90), ("B", 150), ("C", 210))):
        f.wire((40, y), (110, y)); f.text(34, y + 5, lab, "end", 15, bold=True)
    oy = {k: 36 + k * 32 for k in range(8)}
    for k, y in oy.items():
        f.text(232, y + 5, str(k), "end", 13); f.wire((240, y), (256, y))
    xg = 360
    gy = [120, 138, 156, 174]
    for k, g in zip((3, 5, 6, 7), gy):
        xm = 290 + (k - 3) * 10 if k != 3 else 290
        f.wire((256, oy[k]), (xm, oy[k]), (xm, g), (xg + 8, g))
    o = gate(f, "OR", xg, 147, h=76)
    f.wire(o, (450, 147)); f.text(452, 132, "F", "end", 17, bold=True)
    F["d_dec"] = f

    # a_cmp: XOR followed by NOT
    f = Fig(420, 140, dx=20)
    f.text(22, 64, "A", "end", 17, bold=True); f.text(22, 96, "B", "end", 17, bold=True)
    f.wire((28, 59), (130, 59)); f.wire((28, 81), (130, 81))
    o = gate(f, "XOR", 130, 70)
    f.wire(o, (230, 70)); o2 = gate(f, "NOT", 230, 70, h=40)
    f.wire(o2, (380, 70)); f.text(390, 76, "Y", "start", 17, bold=True)
    F["a_cmp"] = f

    # ===================================================== Chapter 8 – sequential circuits and memories
    # f_srnand: NAND latch with active-low inputs
    f = Fig(460, 260, dx=30)
    bar(f, 40, 64, "S", 17); f.wire((50, 59), (200, 59))
    bar(f, 40, 206, "R", 17); f.wire((50, 201), (200, 201))
    o1 = gate(f, "NAND", 200, 70); o2 = gate(f, "NAND", 200, 190)
    f.wire(o1, (400, 70)); f.text(410, 76, "Q", "start", 17, bold=True)
    f.wire(o2, (400, 190)); bar(f, 410, 196, "Q", 17, a="start")
    f.dot(310, 70); f.dot(310, 190)
    f.wire((310, 70), (310, 110), (170, 150), (170, 179), (200, 179))
    f.wire((310, 190), (310, 150), (185, 110), (185, 81), (200, 81))
    F["f_srnand"] = f

    # f_dwave: positive-edge D flip-flop timing
    f = Fig(470, 230, dx=20)
    x0, w = 80, 40
    f.text(x0 - 16, 70, "CLK", "end", 15, bold=True); f.text(x0 - 16, 150, "D", "end", 15, bold=True)
    wave(f, x0, 76, [0, 1, 0, 1, 0, 1, 0, 1, 0], w, h=34, color=BLUE)
    pts = [(x0, 156), (x0, 122), (x0 + 160, 122), (x0 + 160, 156), (x0 + 250, 156), (x0 + 250, 122), (x0 + 360, 122)]
    f.el.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" stroke="{RED}" stroke-width="3" fill="none"/>')
    for i, xe in enumerate((40, 120, 200, 280)):
        f.wire((x0 + xe, 30), (x0 + xe, 176), dash=True, color=GREY, w=1)
        f.text(x0 + xe, 196, "edge %d" % (i + 1), size=12, color=GREY)
    f.text(240, 222, "Q = 0 before edge 1", size=13, color=GREY)
    F["f_dwave"] = f

    # f_john: 3-bit Johnson (twisted ring) counter
    f = Fig(560, 250, dx=10)
    xs = (60, 230, 400)
    P = [ff(f, x, 50, "FF%d" % i, [("D", False)], [("Q", False), ("Q", True)]) for i, x in enumerate(xs)]
    for i in range(2):
        f.wire(P[i]["Q"], (P[i]["Q"][0] + 30, P[i]["Q"][1]), (P[i]["Q"][0] + 30, P[i + 1]["D"][1]), P[i + 1]["D"])
        f.text(P[i]["Q"][0] + 10, P[i]["Q"][1] - 6, "Q_{%d}" % i, "start", 12, color=GREY)
    q2b = P[2]["Q'"]
    f.wire(q2b, (q2b[0] + 30, q2b[1]), (q2b[0] + 30, 196), (30, 196), (30, P[0]["D"][1]), P[0]["D"])
    f.wire((30, 228), (520, 228)); f.text(26, 233, "CLK", "end", 14, bold=True)
    for p in P:
        cx, cy = p["CLK"]; f.wire((cx - 14, cy), (cx, cy)); f.wire((cx - 14, cy), (cx - 14, 228)); f.dot(cx - 14, 228)
    F["f_john"] = f

    # f_state: MOD-3 state diagram
    f = Fig(460, 250)
    S = {"00": (90, 170), "01": (230, 60), "10": (370, 170)}
    for s, (x, y) in S.items():
        f.el.append(f'<circle cx="{x}" cy="{y}" r="32" fill="{FILL}" stroke="{BLUE}" stroke-width="2.5"/>')
        f.text(x, y + 7, s, size=19, bold=True)
    f.arrow(112, 146, 202, 80, color=INK); f.arrow(258, 80, 348, 146, color=INK); f.arrow(338, 178, 122, 178, color=INK)
    f.el.append(f'<circle cx="230" cy="215" r="24" fill="#fff" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    f.text(230, 221, "11", size=15, color=GREY)
    f.text(230, 18, "Q_{1}Q_{0} — one arrow per clock pulse", size=13, color=GREY)
    F["f_state"] = f

    # f_mem: memory chip with 12 address lines and 8 data lines
    f = Fig(560, 240, dx=60)
    box(f, 160, 40, 160, 140)
    f.text(240, 105, "Memory", size=17, bold=True); f.text(240, 128, "chip", size=15)
    f.wire((40, 110), (160, 110), w=5); f.wire((92, 120), (108, 100))
    f.text(100, 94, "12", size=14, bold=True); f.text(36, 116, "A_{0} – A_{11}", "end", 14, bold=True)
    f.wire((320, 110), (440, 110), w=5); f.wire((372, 120), (388, 100))
    f.text(380, 94, "8", size=14, bold=True); f.text(444, 116, "D_{0} – D_{7}", "start", 14, bold=True)
    f.wire((210, 180), (210, 215)); f.text(210, 230, "CS", size=13, bold=True)
    f.wire((270, 180), (270, 215)); f.text(270, 230, "R/W", size=13, bold=True)
    F["f_mem"] = f
    return F
