# Figures for "Combined Subject Test 2" (Power Systems + Control Systems + Analog Electronics + Digital Electronics).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import block, summer, zener_up
import math

GREY = "#9aa3b2"


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 22, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def acsrc(f, x, y1, y2, label=None):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 18)); f.wire((x, m + 18), (x, y2))
    f.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
    f.path(f"M{x - 10},{m} q5,-10 10,0 t10,0")
    if label: f.text(x - 26, m + 5, label, "end", 15)


def node(f, x, y, lab=None, dy=24):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>')
    if lab: f.text(x, y + dy, lab, size=14)


def branch(f, x1, x2, y, lab, color=INK):
    """Forward SFG branch from node x1 to x2 at height y with label above."""
    m = (x1 + x2) / 2
    f.wire((x1 + 6, y), (x2 - 6, y), color=color); f.arrow(m - 4, y, m + 6, y, color=color, head=8)
    f.text(m, y - 10, lab, size=14, color=color)


def loop(f, xa, xb, y, h, lab, color=BLUE, below=False):
    """Curved branch from node xa back to node xb (xa > xb for feedback)."""
    s = 1 if below else -1
    f.path(f"M{xa},{y + 6 * s} C{xa},{y + h * s} {xb},{y + h * s} {xb},{y + 6 * s}", color=color)
    mx = (xa + xb) / 2; yy = y + 0.75 * h * s
    d = -6 if xa > xb else 6
    f.arrow(mx - d, yy, mx + d, yy, color=color, head=8)
    f.text(mx, yy + (18 if below else -8), lab, size=14, color=color)


def gate(f, kind, x, y, n=2, h=44):
    """Gate body with left edge at x, centre height y; returns output point. Inputs at y ± h/4 (n=2)."""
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


def figs():
    F = {}
    # ===================================================== POWER SYSTEMS
    # daily load curve (stepped)
    f = Fig(520, 285, dx=20)
    ox, oy = 60, 230
    axes(f, ox, oy, 500, 20, "", "Load (MW)"); f.text(500, oy + 44, "time (hours)", "end", 13)
    sx = 18  # px per hour (24 h -> 432)
    steps = [(0, 6, 20), (6, 10, 40), (10, 18, 60), (18, 22, 80), (22, 24, 20)]
    sy = 2.2
    pts = []
    for a, b, v in steps:
        pts += [(ox + a * sx, oy - v * sy), (ox + b * sx, oy - v * sy)]
    poly(f, pts)
    for a, b, v in steps:
        f.text(ox + (a + b) / 2 * sx, oy - v * sy - 8, f"{v}", size=13, color=BLUE, bold=True)
    for h in (0, 6, 10, 18, 22, 24):
        f.wire((ox + h * sx, oy), (ox + h * sx, oy + 5)); f.text(ox + h * sx, oy + 20, str(h), size=12)
    for a, b, v in steps[1:]:
        f.wire((ox + a * sx, oy), (ox + a * sx, oy - v * sy), dash=True, color=GREY)
    F["p_load"] = f

    # single line diagram: G - T1 - line - T2 - motor load, fault
    f = Fig(600, 170, dx=10)
    y = 80
    f.el.append(f'<circle cx="40" cy="{y}" r="22" fill="#fff"/>'); f.text(40, y + 6, "G", size=16, bold=True)
    f.wire((62, y), (110, y)); f.wire((110, y - 30), (110, y + 30), w=5)
    for cx in (140, 160):
        f.el.append(f'<circle cx="{cx}" cy="{y}" r="16" fill="#fff"/>')
    f.wire((110, y), (124, y)); f.wire((176, y), (210, y)); f.wire((210, y - 30), (210, y + 30), w=5)
    f.wire((210, y), (380, y)); f.wire((380, y - 30), (380, y + 30), w=5)
    for cx in (410, 430):
        f.el.append(f'<circle cx="{cx}" cy="{y}" r="16" fill="#fff"/>')
    f.wire((380, y), (394, y)); f.wire((446, y), (480, y)); f.wire((480, y - 30), (480, y + 30), w=5)
    f.wire((480, y), (520, y)); f.el.append(f'<circle cx="542" cy="{y}" r="22" fill="#fff"/>'); f.text(542, y + 6, "M", size=16, bold=True)
    f.text(40, y + 48, "50 MVA", size=12); f.text(40, y + 64, "11 kV, X = 0.2 pu", size=12)
    f.text(150, y - 26, "T_{1}", size=14, bold=True); f.text(150, y + 48, "50 MVA", size=12); f.text(150, y + 64, "11/132 kV, 0.1 pu", size=12)
    f.text(295, y - 10, "Line", size=14, bold=True); f.text(295, y + 48, "X = 34.85 Ω", size=12)
    f.text(420, y - 26, "T_{2}", size=14, bold=True); f.text(420, y + 48, "50 MVA", size=12); f.text(420, y + 64, "132/11 kV, 0.1 pu", size=12)
    f.text(110, y - 38, "1", size=13); f.text(210, y - 38, "2", size=13); f.text(380, y - 38, "3", size=13); f.text(480, y - 38, "4", size=13)
    F["p_sld"] = f

    # 3-disc insulator string
    f = Fig(420, 300, dx=20)
    f.wire((60, 20), (240, 20), w=5); f.text(250, 26, "cross-arm (earthed)", "start", 12)
    f.wire((150, 20), (150, 40))
    ys = [60, 130, 200]
    for i, yy in enumerate(ys):
        f.el.append(f'<ellipse cx="150" cy="{yy}" rx="60" ry="14" fill="#eef3ff"/>')
        f.wire((150, yy + 14), (150, yy + 56 if i < 2 else 262))
        f.text(222, yy + 5, f"V_{{{i + 1}}}", "start", 14, color=BLUE, bold=True)
    f.wire((150, 40), (150, 46))
    f.wire((90, 268), (210, 268), w=4); f.text(150, 290, "line conductor", size=12)
    f.text(30, 64, "Unit 1", "middle", 12); f.text(30, 204, "Unit 3", "middle", 12); f.text(30, 220, "(line end)", "middle", 11)
    F["p_string"] = f

    # sag: span between equal supports
    f = Fig(460, 200, dx=10)
    f.wire((40, 30), (40, 180), w=5); f.wire((400, 30), (400, 180), w=5)
    f.path("M40,40 Q220,170 400,40", color=BLUE, w=3)
    f.wire((40, 40), (400, 40), dash=True, color=GREY)
    f.arrow(220, 44, 220, 102, color=RED); f.arrow(220, 98, 220, 42, color=RED); f.text(230, 76, "sag d", "start", 14, color=RED, bold=True)
    f.arrow(60, 188, 380, 188); f.arrow(380, 188, 60, 188); f.text(220, 182, "span L", size=14)
    F["p_sag"] = f

    # 3-bus network for Ybus
    f = Fig(470, 260, dx=30)
    B1, B2, B3 = (70, 60), (370, 60), (220, 210)
    for (x, yy), n in ((B1, "1"), (B2, "2"), (B3, "3")):
        f.wire((x - 30, yy), (x + 30, yy), w=6)
        if n == "3": f.text(x, yy + 30, "Bus 3", size=15, bold=True)
        else: f.text(x - 40 if n == "1" else x + 40, yy + 5, "Bus " + n, "end" if n == "1" else "start", 15, bold=True)
    f.wire((90, 60), (90, 90)); f.wire((350, 60), (350, 90)); f.wire((90, 90), (350, 90))
    f.text(220, 82, "y_{12} = −j5", size=14, color=BLUE)
    f.wire((60, 60), (60, 210), (190, 210)); f.text(56, 150, "y_{13} = −j4", "end", 14, color=BLUE)
    f.wire((380, 60), (380, 210), (250, 210)); f.text(386, 150, "y_{23} = −j10", "start", 14, color=BLUE)
    F["p_ybus"] = f

    # power-angle curve with equal area
    f = Fig(460, 260, dx=10)
    ox, oy = 50, 220
    axes(f, ox, oy, 440, 20, "δ", "P")
    pts = [(ox + t * 360 / math.pi, oy - 170 * math.sin(t)) for t in [i * math.pi / 60 for i in range(61)]]
    poly(f, pts)
    pm = oy - 85
    f.wire((ox, pm), (420, pm), dash=True, color=RED); f.text(ox - 6, pm + 5, "P_{m}", "end", 14, color=RED)
    d0 = ox + (math.pi / 6) * 360 / math.pi
    f.wire((d0, oy), (d0, pm), dash=True, color=GREY); f.text(d0, oy + 18, "δ_{0}", size=13)
    f.text(ox + 180, oy - 178, "P_{max} sin δ", size=13, color=BLUE)
    F["p_eac"] = f

    # DC distributor fed at one end
    f = Fig(520, 190, dx=10)
    y = 60
    f.wire((40, y), (460, y), w=4); f.term(40, y); f.text(30, y + 5, "A", "end", 16, bold=True)
    f.text(40, y - 16, "250 V", size=13)
    for x, i, d in ((180, "50 A", "100 m"), (320, "30 A", "200 m"), (460, "20 A", "300 m")):
        f.dot(x, y); f.arrow(x, y, x, y + 50); f.text(x, y + 70, i, size=14, color=RED, bold=True)
    f.text(110, y - 10, "100 m", size=12); f.text(250, y - 10, "100 m", size=12); f.text(390, y - 10, "100 m", size=12)
    f.text(250, y + 110, "Loop resistance: 0.2 Ω per 1000 m (both wires)", size=13)
    F["p_dist"] = f

    # sequence networks connected in series
    f = Fig(520, 190, dx=10)
    for k, (lab, x) in enumerate((("Positive", 30), ("Negative", 190), ("Zero", 350))):
        f.el.append(f'<rect x="{x}" y="40" width="120" height="56" rx="6" fill="#eef3ff"/>')
        f.text(x + 60, 66, lab, size=14); f.text(x + 60, 84, "sequence", size=13)
    f.wire((150, 68), (190, 68)); f.wire((310, 68), (350, 68))
    f.wire((470, 68), (495, 68), (495, 140), (5, 140), (5, 68), (30, 68))
    f.arrow(300, 140, 260, 140, color=RED); f.text(250, 166, "I_{a1} = I_{a2} = I_{a0}", size=14, color=RED)
    F["p_seqnet"] = f

    # nominal pi medium line
    f = Fig(460, 200, dx=10)
    T, B = 50, 160
    f.term(40, T); f.term(40, B); f.text(28, (T + B) / 2 + 5, "V_{S}", "end", 15)
    f.wire((44, T), (110, T)); f.dot(110, T); f.cap(110, T, 110, B, "Y/2"); f.dot(110, B)
    f.res(110, T, 210, T, "R"); f.ind(210, T, 310, T, "X_{L}"); f.dot(310, T); f.cap(310, T, 310, B, "Y/2"); f.dot(310, B)
    f.wire((310, T), (396, T)); f.term(400, T); f.wire((44, B), (396, B)); f.term(400, B); f.text(412, (T + B) / 2 + 5, "V_{R}", "start", 15)
    F["p_pi"] = f

    # relay time-PSM curve point reading (IDMT)
    f = Fig(460, 250, dx=10)
    ox, oy = 60, 210
    axes(f, ox, oy, 440, 20, "PSM", "t (s) at TMS = 1")
    pts = []
    for i in range(30):
        psm = 2 + i * 0.6
        t = 0.14 / (psm ** 0.02 - 1)
        pts.append((ox + (psm - 2) * 20 + 10, oy - t * 16))
    poly(f, pts)
    for psm, t in ((5, 4.28), (10, 2.97)):
        x = ox + (psm - 2) * 20 + 10; yy = oy - t * 16
        f.wire((x, oy), (x, yy), dash=True, color=GREY); f.wire((ox, yy), (x, yy), dash=True, color=GREY)
        f.text(x, oy + 18, str(psm), size=12); f.text(ox - 6, yy + 4, f"{t}", "end", 12); f.dot(x, yy)
    F["p_idmt"] = f

    # ===================================================== CONTROL SYSTEMS
    # block diagram with minor loop
    f = Fig(600, 190, dx=10)
    y = 70
    f.arrow(10, y, 56, y); f.text(20, y - 12, "R(s)", italic=True); summer(f, 70, y)
    f.arrow(84, y, 120, y); summer(f, 134, y)
    f.arrow(148, y, 190, y); block(f, 190, y, 90, 44, "10/s"); f.wire((280, y), (330, y)); f.dot(310, y)
    f.arrow(310, y, 340, y); block(f, 340, y, 110, 44, "1/(s + 2)"); f.wire((450, y), (500, y)); f.dot(500, y); f.arrow(500, y, 580, y)
    f.text(560, y - 12, "C(s)", italic=True)
    f.wire((310, y), (310, y + 50), (230, y + 50)); block(f, 170, y + 50, 60, 34, "2"); f.wire((170, y + 50), (134, y + 50)); f.arrow(134, y + 50, 134, y + 14)
    f.wire((500, y), (500, y + 100), (70, y + 100)); f.arrow(70, y + 100, 70, y + 14)
    F["k_block"] = f

    # signal flow graph: forward path + 2 loops + 1 feed-forward
    f = Fig(600, 230, dx=10)
    xs = [30, 130, 230, 330, 430, 540]; y = 130
    for i in range(5): branch(f, xs[i], xs[i + 1], y, ["1", "G_{1}", "G_{2}", "G_{3}", "1"][i])
    for i, x in enumerate(xs): node(f, x, y)
    for i, (x, l) in enumerate(zip(xs, ["R", "x_{1}", "x_{2}", "x_{3}", "x_{4}", "C"])):
        f.text(x - 10 if i == 1 else x + 10 if i == 4 else x, y + 24, l, "end" if i == 1 else "start" if i == 4 else "middle", 14)
    loop(f, xs[2], xs[1], y, 60, "−H_{1}")
    loop(f, xs[4], xs[3], y, 60, "−H_{2}")
    f.path(f"M{xs[1]},{y + 6} C{xs[1]},{y + 90} {xs[4]},{y + 90} {xs[4]},{y + 6}", color=RED)
    mx = (xs[1] + xs[4]) / 2; f.arrow(mx - 6, y + 68, mx + 6, y + 68, color=RED, head=8); f.text(mx, y + 88, "G_{4}", size=14, color=RED)
    F["k_sfg"] = f

    # step response with overshoot
    f = Fig(480, 260, dx=10)
    ox, oy = 50, 220
    axes(f, ox, oy, 460, 20, "t (s)", "c(t)")
    zeta, wn = 0.456, 4.0
    wd = wn * math.sqrt(1 - zeta ** 2)
    pts = []
    for i in range(200):
        t = i * 0.02
        c = 1 - math.exp(-zeta * wn * t) / math.sqrt(1 - zeta ** 2) * math.sin(wd * t + math.acos(zeta))
        pts.append((ox + t * 100, oy - c * 130))
    poly(f, pts)
    f.wire((ox, oy - 130), (450, oy - 130), dash=True, color=GREY); f.text(ox - 6, oy - 125, "1.0", "end", 12)
    tp = math.pi / wd; cp = 1 + math.exp(-zeta * math.pi / math.sqrt(1 - zeta ** 2))
    f.wire((ox, oy - cp * 130), (ox + tp * 100, oy - cp * 130), dash=True, color=RED); f.text(ox - 6, oy - cp * 130 + 4, "1.2", "end", 12, color=RED)
    f.wire((ox + tp * 100, oy), (ox + tp * 100, oy - cp * 130), dash=True, color=RED); f.text(ox + tp * 100, oy + 18, "0.88", size=12, color=RED)
    F["k_step"] = f

    # asymptotic Bode magnitude plot (identify TF)
    f = Fig(500, 262, dx=20)
    ox, oy = 50, 220
    f.arrow(ox - 10, oy, 480, oy); f.arrow(ox, oy + 10, ox, 15); f.text(ox - 8, 26, "dB", "end", 13); f.text(476, oy + 38, "ω (rad/s, log)", "end", 13)
    dec = 120
    def X(w): return ox + 20 + dec * math.log10(w / 0.1)
    def Y(db): return 120 - db * 2.2
    pts = [(X(0.1), Y(40)), (X(2), Y(40)), (X(20), Y(20)), (X(200), Y(-20))]
    f.wire((ox, Y(20)), (X(20), Y(20)), dash=True, color=GREY); f.text(ox - 6, Y(20) + 5, "20", "end", 12); f.wire((X(20), oy), (X(20), Y(20)), dash=True, color=GREY)
    poly(f, pts)
    f.wire((ox, Y(0)), (470, Y(0)), dash=True, color=GREY); f.text(ox - 6, Y(0) + 5, "0", "end", 12)
    f.wire((ox, Y(40)), (X(0.1), Y(40)), dash=True, color=GREY); f.text(ox - 6, Y(40) + 5, "40", "end", 12)
    for w, l in ((2, "2"), (20, "20"), (200, "200")):
        f.wire((X(w), oy), (X(w), oy - 6)); f.text(X(w), oy + 18, l, size=12)
    f.wire((X(2), oy), (X(2), Y(40)), dash=True, color=GREY)
    f.text(X(6.3) + 8, Y(30) - 6, "−20 dB/dec", "start", 12, color=BLUE); f.text(X(63) + 8, Y(0) - 6, "−40 dB/dec", "start", 12, color=BLUE)
    F["k_bode"] = f

    # pole-zero plot for root locus
    f = Fig(460, 220, dx=10)
    ox, oy = 360, 110
    f.arrow(20, oy, 440, oy); f.arrow(ox, 200, ox, 20); f.text(436, oy + 20, "σ", "end", 14); f.text(ox + 8, 30, "jω", "start", 14)
    sc = 50
    for p in (0, -1, -5):
        x = ox + p * sc / 1
        f.wire((x - 7, oy - 7), (x + 7, oy + 7), color=RED, w=3); f.wire((x - 7, oy + 7), (x + 7, oy - 7), color=RED, w=3)
    for v in (-1, -2, -3, -4, -5, -6):
        f.wire((ox + v * sc, oy - 4), (ox + v * sc, oy + 4)); f.text(ox + v * sc, oy + 22, str(v), size=12)
    F["k_pz"] = f

    # polar (Nyquist) plot crossing negative real axis
    f = Fig(440, 240, dx=10)
    ox, oy = 320, 110
    f.arrow(20, oy, 420, oy); f.arrow(ox, 230, ox, 15); f.text(416, oy + 20, "Re", "end", 13); f.text(ox + 8, 26, "Im", "start", 13)
    pts = []
    for i in range(1, 200):
        w = 0.15 * 1.03 ** i
        s = complex(0, w); G = 1.2 / (s * (s + 1) * (0.5 * s + 1))
        x, y = ox + G.real * 150, oy - G.imag * 150
        if -10 < x < 430 and 0 < y < 240: pts.append((x, y))
    poly(f, pts)
    f.dot(ox - 0.4 * 150, oy); f.text(ox - 0.4 * 150 - 14, oy - 12, "−0.4", size=12, color=RED)
    f.wire((ox - 150, oy - 4), (ox - 150, oy + 4)); f.text(ox - 150, oy + 20, "−1", size=12)
    F["k_nyq"] = f

    # RC lead network
    f = Fig(470, 250, dx=20)
    T, B = 80, 210
    f.term(40, T); f.term(40, B); f.text(28, (T + B) / 2 + 5, "v_{i}", "end", 15, italic=True)
    f.wire((44, T), (120, T)); f.dot(120, T)
    f.wire((120, T), (120, T - 30), (160, T - 30)); f.cap(160, T - 30, 240, T - 30, "C = 1 μF"); f.wire((240, T - 30), (280, T - 30), (280, T))
    f.res(120, T, 280, T, "R_{1} = 1 MΩ", off=(0, 34)); f.dot(280, T)
    f.wire((280, T), (370, T)); f.dot(330, T); f.res(330, T, 330, B, "R_{2} = 0.25 MΩ", off=(-128, 0))
    f.term(374, T); f.wire((44, B), (370, B)); f.term(374, B); f.text(386, (T + B) / 2 + 5, "v_{o}", "start", 15, italic=True)
    F["k_lead"] = f

    # op-amp PI controller
    f = Fig(480, 230, dx=10)
    f.opamp(220, 120)
    f.term(40, 105); f.text(30, 110, "e(t)", "end", 15, italic=True); f.res(44, 105, 220, 105, "R_{1} = 10 kΩ")
    f.wire((200, 105), (200, 40)); f.res(200, 40, 290, 40, "R_{2} = 100 kΩ"); f.cap(290, 40, 340, 40); f.text(328, 24, "C = 10 μF", "start", 13)
    f.wire((340, 40), (300, 40)) if False else None
    f.wire((340, 40), (360, 40), (360, 120)); f.dot(360, 120); f.wire((280, 120), (420, 120)); f.term(424, 120); f.text(436, 125, "u(t)", "start", 15, italic=True)
    f.wire((220, 135), (170, 135), (170, 160)); f.ground(170, 160)
    F["k_pi"] = f

    # unity feedback with G(s)
    f = Fig(520, 150, dx=10)
    y = 60
    f.arrow(10, y, 56, y); f.text(20, y - 12, "R(s)", italic=True); summer(f, 70, y)
    f.arrow(84, y, 140, y); block(f, 140, y, 220, 48, "K / [s(s + 3)(s + 6)]"); f.wire((360, y), (430, y)); f.dot(430, y)
    f.arrow(430, y, 500, y); f.text(486, y - 12, "C(s)", italic=True)
    f.wire((430, y), (430, y + 60), (70, y + 60)); f.arrow(70, y + 60, 70, y + 14)
    F["k_unity"] = f

    # mass-spring-damper
    f = Fig(420, 220, dx=10)
    f.wire((40, 20), (40, 200), w=4)
    for i in range(10): f.wire((40, 30 + i * 17), (28, 42 + i * 17))
    f.el.append('<rect x="230" y="70" width="100" height="80" rx="4" fill="#eef3ff"/>'); f.text(280, 116, "M", size=18, bold=True)
    zz = "40,90 70,90 " + " ".join(f"{80 + 12 * i},{(80 if i % 2 == 0 else 100)}" for i in range(10)) + " 200,90 230,90"
    f.el.append(f'<polyline points="{zz}"/>'); f.text(135, 70, "K", size=16, bold=True)
    f.wire((40, 135), (110, 135)); f.wire((110, 122), (110, 148)); f.wire((100, 118), (150, 118), (150, 152), (100, 152))
    f.wire((150, 135), (230, 135)) if False else f.wire((116, 135), (230, 135))
    f.text(130, 172, "B", size=16, bold=True)
    f.arrow(330, 110, 390, 110, color=RED); f.text(370, 100, "f(t)", size=14, color=RED, italic=True)
    f.arrow(280, 60, 330, 60); f.text(300, 50, "x(t)", size=14, italic=True)
    F["k_msd"] = f

    # ===================================================== ANALOG ELECTRONICS
    # two diodes (Si, Ge) in parallel? -> diode circuit with resistor and two sources
    f = Fig(460, 220, dx=30)
    T, B = 50, 180
    f.batt(50, T, B, "15 V"); f.wire((50, T), (90, T)); f.res(90, T, 210, T, "2.2 kΩ"); f.wire((210, T), (250, T))
    f.dot(250, T); f.diode(250, T, 250, B, "Si"); f.wire((250, T), (360, T)); f.res(360, T, 360, B, "3.3 kΩ")
    f.wire((50, B), (360, B)); f.dot(250, B)
    f.arrow(110, T + 24, 170, T + 24, head=8); f.text(140, T + 44, "I", italic=True)
    F["a_diode"] = f

    # zener regulator
    f = Fig(460, 220, dx=30)
    T, B = 50, 180
    f.batt(50, T, B, "30 V"); f.wire((50, T), (80, T)); f.res(80, T, 200, T, "R_{S} = 1 kΩ"); f.wire((200, T), (340, T)); f.dot(240, T)
    zener_up(f, 240, T, B, "V_{Z} = 12 V"); f.res(340, T, 340, B, "R_{L} = 2 kΩ"); f.wire((50, B), (340, B)); f.dot(240, B)
    F["a_zener"] = f

    # biased clipper
    f = Fig(460, 220, dx=70)
    T, B = 50, 180
    acsrc(f, 50, T, B, "10 sin ωt"); f.wire((50, T), (80, T)); f.res(80, T, 200, T, "R"); f.wire((200, T), (330, T)); f.dot(240, T)
    f.diode(240, T, 240, 110); f.batt(240, 110, B, "4 V", lab_left=False); f.term(334, T); f.term(334, B)
    f.wire((50, B), (330, B)); f.dot(240, B); f.text(346, (T + B) / 2 + 5, "v_{o}", "start", 15, italic=True)
    F["a_clip"] = f

    # voltage divider bias
    f = Fig(420, 290, dx=30)
    f.wire((60, 30), (330, 30)); f.text(200, 22, "V_{CC} = 18 V", size=14)
    f.res(80, 30, 80, 150, "R_{1} = 40 kΩ"); f.res(80, 150, 80, 260, "R_{2} = 10 kΩ"); f.dot(80, 150)
    f.wire((80, 150), (172, 150)); f.npn(200, 150)
    f.res(212, 30, 212, 120, "R_{C} = 4 kΩ"); f.res(212, 180, 212, 260, "R_{E} = 1 kΩ")
    f.wire((60, 260), (330, 260)); f.dot(80, 260); f.dot(80, 30); f.dot(212, 30)
    f.text(300, 150, "β = 150", size=14); f.text(300, 170, "V_{BE} = 0.7 V", size=14)
    F["a_vdb"] = f

    # fixed bias CE
    f = Fig(400, 260, dx=30)
    f.wire((60, 30), (300, 30)); f.text(180, 22, "V_{CC} = 12 V", size=14)
    f.res(80, 30, 80, 140, "R_{B} = 377 kΩ"); f.wire((80, 140), (172, 140)); f.npn(200, 140)
    f.res(212, 30, 212, 110, "R_{C} = 3 kΩ"); f.wire((212, 170), (212, 220)); f.ground(212, 220); f.dot(80, 30); f.dot(212, 30)
    f.text(250, 150, "β = 100", "start", 14); f.text(250, 170, "V_{BE} = 0.7 V", "start", 14)
    F["a_fixed"] = f

    # op-amp inverting summer with two inputs
    f = Fig(500, 240, dx=10)
    f.opamp(250, 120)
    f.term(40, 70); f.text(30, 75, "1.5 V", "end", 14); f.res(44, 70, 190, 70, "10 kΩ"); f.wire((190, 70), (210, 70), (210, 105))
    f.term(40, 140); f.text(30, 145, "−2 V", "end", 14); f.res(44, 140, 190, 140, "20 kΩ"); f.wire((190, 140), (210, 140), (210, 105))
    f.dot(210, 105); f.wire((210, 105), (250, 105))
    f.wire((230, 105), (230, 30)); f.res(230, 30, 390, 30, "40 kΩ"); f.wire((390, 30), (390, 120)); f.dot(390, 120)
    f.wire((310, 120), (440, 120)); f.term(444, 120); f.text(456, 125, "v_{o}", "start", 15, italic=True)
    f.wire((250, 135), (230, 135), (230, 175)); f.ground(230, 175)
    F["a_summer"] = f

    # non-inverting amp with divider at + input
    f = Fig(500, 260, dx=10)
    f.opamp(250, 120)
    f.term(40, 135); f.text(30, 140, "3 V", "end", 14); f.res(44, 135, 170, 135, "10 kΩ"); f.dot(190, 135)
    f.wire((170, 135), (250, 135)); f.res(190, 135, 190, 230, "20 kΩ"); f.ground(190, 230)
    f.wire((250, 105), (210, 105), (210, 50)); f.dot(210, 50); f.res(210, 50, 370, 50, "50 kΩ"); f.wire((370, 50), (370, 120)); f.dot(370, 120)
    f.res(90, 50, 210, 50, "10 kΩ"); f.wire((90, 50), (90, 64)); f.ground(90, 64)
    f.wire((310, 120), (440, 120)); f.term(444, 120); f.text(456, 125, "v_{o}", "start", 15, italic=True)
    F["a_noninv"] = f

    # difference amplifier
    f = Fig(500, 260, dx=70)
    f.opamp(250, 120)
    f.term(40, 105); f.text(30, 110, "V_{1} = 4 V", "end", 13); f.res(44, 105, 200, 105, "10 kΩ"); f.wire((200, 105), (250, 105)); f.dot(220, 105)
    f.wire((220, 105), (220, 40)); f.res(220, 40, 370, 40, "50 kΩ"); f.wire((370, 40), (370, 120)); f.dot(370, 120)
    f.term(40, 135); f.text(30, 140, "V_{2} = 5 V", "end", 13); f.res(44, 135, 200, 135, "10 kΩ", off=(0, 40)); f.wire((200, 135), (250, 135)); f.dot(220, 135)
    f.res(220, 135, 220, 230, "50 kΩ"); f.ground(220, 230)
    f.wire((310, 120), (440, 120)); f.term(444, 120); f.text(456, 125, "v_{o}", "start", 15, italic=True)
    F["a_diff"] = f

    # 555 astable
    f = Fig(460, 300, dx=10)
    f.el.append('<rect x="200" y="70" width="120" height="160" rx="6" fill="#eef3ff"/>'); f.text(260, 150, "555", size=20, bold=True)
    f.wire((60, 30), (400, 30)); f.text(230, 22, "+V_{CC}", size=14)
    f.res(100, 30, 100, 110, "R_{A} = 4.7 kΩ"); f.dot(100, 110); f.wire((100, 110), (200, 110)); f.text(206, 114, "7", "start", 12)
    f.res(100, 110, 100, 190, "R_{B} = 10 kΩ"); f.dot(100, 190); f.wire((100, 190), (200, 190)); f.text(206, 186, "6", "start", 12)
    f.wire((180, 190), (180, 210), (200, 210)); f.text(206, 214, "2", "start", 12)
    f.cap(100, 190, 100, 270, "C = 0.1 μF"); f.wire((60, 270), (400, 270)); f.wire((260, 230), (260, 270))
    f.wire((260, 30), (260, 70)); f.wire((320, 150), (380, 150)); f.term(384, 150); f.text(384, 136, "out", size=13)
    F["a_555"] = f

    # RC phase-shift oscillator (block-ish)
    f = Fig(560, 220, dx=10)
    y = 60
    block(f, 20, y, 110, 48, "−A"); f.wire((130, y), (170, y))
    for i, x in enumerate((170, 270, 370)):
        f.cap(x, y, x + 70, y, "C"); f.dot(x + 70, y); f.res(x + 70, y, x + 70, 170, "R"); f.wire((x + 70, y), (x + 100, y))
    f.wire((470, y), (500, y), (500, 200), (0, 200), (0, y), (20, y))
    f.wire((40, 170), (470, 170)) if False else f.wire((240, 170), (440, 170))
    f.ground(340, 170)
    f.text(250, 140, "R = 6.5 kΩ, C = 10 nF", "end", 13) if False else f.text(300, 120, "R = 6.5 kΩ", "start", 13) if False else None
    f.text(90, 120, "R = 6.5 kΩ", size=13); f.text(90, 140, "C = 10 nF", size=13)
    F["a_rcosc"] = f

    # BJT output characteristics with load line
    f = Fig(560, 270, dx=10)
    ox, oy = 50, 220
    axes(f, ox, oy, 440, 20, "", "I_{C} (mA)"); f.text(440, oy + 42, "V_{CE} (V)", "end", 13)
    for k, ib in enumerate((10, 20, 30, 40)):
        yy = oy - (k + 1) * 40
        poly(f, [(ox, oy), (ox + 20, yy + 4), (ox + 40, yy), (420, yy - 6)], color=GREY, w=2)
        f.text(424, yy - 4, f"I_{{B}} = {ib} μA", "start", 11)
    f.wire((ox, oy - 192), (ox + 360, oy), color=RED, w=3)
    f.text(ox - 6, oy - 188, "6", "end", 12); f.text(ox + 360, oy + 18, "12", size=12)
    f.dot(ox + 180, oy - 96); f.text(ox + 190, oy - 104, "Q", "start", 14, bold=True, color=RED)
    F["a_char"] = f

    # centre-tapped full-wave rectifier
    f = Fig(480, 230, dx=10)
    acsrc(f, 40, 60, 170)
    f.wire((40, 60), (80, 60)); f.wire((40, 170), (80, 170))
    f.ind(90, 60, 90, 170); f.ind(130, 40, 130, 115); f.ind(130, 115, 130, 190)
    f.wire((105, 50), (105, 180), w=1.5); f.wire((112, 50), (112, 180), w=1.5)
    f.wire((130, 40), (200, 40)); f.diode(200, 40, 290, 40, "D_{1}"); f.wire((290, 40), (330, 40), (330, 190)) if False else None
    f.wire((290, 40), (340, 40)); f.wire((130, 190), (200, 190)); f.diode(200, 190, 290, 190, "D_{2}", off=(0, 40)); f.wire((290, 190), (340, 190), (340, 40))
    f.dot(340, 115) if False else None
    f.wire((130, 115), (260, 115)); f.res(260, 115, 340, 115, "R_{L}") if False else None
    f.dot(340, 115); f.res(340, 115, 420, 115) if False else None
    f.wire((340, 40), (400, 40)) if False else None
    f.res(260, 115, 340, 115, "R_{L}"); f.dot(130, 115)
    f.text(160, 82, "15 V", size=12); f.text(160, 160, "15 V", size=12)
    F["a_ctfw"] = f

    # ===================================================== DIGITAL ELECTRONICS
    # combinational circuit: Y = (A NAND B) NOR C ... a few gates
    f = Fig(480, 210, dx=10)
    for s, yy in (("A", 50), ("B", 80), ("C", 150)):
        f.text(20, yy + 5, s, "end", 16, bold=True)
    f.wire((24, 50), (100, 50 + 0)) ; f.wire((24, 80), (100, 80))
    o1 = gate(f, "NAND", 100, 65, h=50)
    f.wire((24, 150), (100, 150)); o2 = gate(f, "NOT", 100, 150, h=40)
    f.wire(o1, (240, 65), (240, 92), (280, 92)); f.wire(o2, (240, 150), (240, 128), (280, 128))
    o3 = gate(f, "NOR", 280, 110, h=60)
    f.wire(o3, (440, 110)); f.text(450, 115, "Y", "start", 16, bold=True)
    F["d_gates"] = f

    # NAND-only circuit
    f = Fig(480, 200, dx=10)
    f.text(20, 55, "A", "end", 16, bold=True); f.text(20, 145, "B", "end", 16, bold=True)
    f.wire((24, 50), (60, 50)); f.dot(60, 50); f.wire((60, 50), (60, 40), (120, 40)); f.wire((60, 50), (60, 60), (120, 60))
    g1 = gate(f, "NAND", 120, 50, h=40)
    f.wire((24, 140), (60, 140)); f.dot(60, 140); f.wire((60, 140), (60, 130), (120, 130)); f.wire((60, 140), (60, 150), (120, 150))
    g2 = gate(f, "NAND", 120, 140, h=40)
    f.wire(g1, (270, 50), (270, 84), (300, 84)); f.wire(g2, (270, 140), (270, 106), (300, 106))
    g3 = gate(f, "NAND", 300, 95, h=44)
    f.wire(g3, (440, 95)); f.text(450, 100, "Y", "start", 16, bold=True)
    F["d_nand"] = f

    # 4-variable K-map
    f = Fig(400, 300, dx=10)
    x0, y0, c = 130, 70, 52
    ones = {(0, 0), (0, 2), (1, 0), (1, 2), (3, 0), (3, 2), (2, 0), (2, 2), (1, 1), (1, 3)}
    # rows AB: 00,01,11,10 ; cols CD: 00,01,11,10. ones fill: CD=00 & CD=11 columns? define explicit
    ones = {(r, k) for r in range(4) for k in (0, 3)} | {(1, 1), (1, 2)}
    for r in range(4):
        for k in range(4):
            on = (r, k) in ones
            f.el.append(f'<rect x="{x0 + k * c}" y="{y0 + r * c}" width="{c}" height="{c}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
            f.text(x0 + k * c + c / 2, y0 + r * c + c / 2 + 8, "1" if on else "0", size=22, bold=on, color=BLUE if on else GREY)
    for k, s in enumerate(["00", "01", "11", "10"]):
        f.text(x0 + k * c + c / 2, y0 - 10, s, size=15); f.text(x0 - 12, y0 + k * c + c / 2 + 6, s, "end", 15)
    f.wire((x0 - 50, y0 - 40), (x0, y0)); f.text(x0 - 4, y0 - 34, "CD", "start", 15, bold=True); f.text(x0 - 40, y0 - 4, "AB", "end", 15, bold=True)
    F["d_kmap"] = f

    # 4:1 MUX implementing function of A,B with C at inputs
    f = Fig(460, 300, dx=10)
    f.el.append('<rect x="190" y="30" width="170" height="200" fill="#eef3ff" stroke="#1b2333" stroke-width="2" rx="4"/>')
    f.text(300, 56, "4 : 1 MUX", size=15, bold=True)
    labs = {0: ("C", 60), 1: ("C̄", 105), 2: ("0", 150), 3: ("1", 195)}
    for i, (s, yy) in labs.items():
        f.text(200, yy + 5, f"I_{{{i}}}", "start", 13); f.wire((110, yy), (190, yy)); f.text(100, yy + 5, s, "end", 16, bold=True)
    f.wire((360, 130), (410, 130)); f.term(414, 130); f.text(414, 118, "Y", "middle", 16, bold=True)
    for xx, s, v in ((240, "S_{1}", "A"), (310, "S_{0}", "B")):
        f.text(xx, 222, s, size=13); f.wire((xx, 230), (xx, 268)); f.term(xx, 272); f.text(xx, 296, v, size=15, bold=True)
    F["d_mux"] = f

    # 3-bit ripple counter (negative edge JK in toggle)
    f = Fig(600, 200, dx=40)
    for i, x in enumerate((80, 260, 440)):
        f.el.append(f'<rect x="{x}" y="50" width="90" height="100" rx="4" fill="#eef3ff"/>')
        f.text(x + 12, 75, "J", "start", 14); f.text(x + 12, 140, "K", "start", 14); f.text(x + 78, 75, f"Q_{{{i}}}", "end", 14)
        f.path(f"M{x},{100} l10,-7 l-10,-7") if False else f.path(f"M{x},{93} l10,7 l-10,7")
        f.el.append(f'<circle cx="{x - 5}" cy="100" r="5" fill="#fff"/>')
        f.wire((x - 14, 70), (x, 70)); f.wire((x - 14, 135), (x, 135)); f.text(x - 18, 75, "1", "end", 13); f.text(x - 18, 140, "1", "end", 13)
        f.wire((x + 90, 70), (x + 130, 70)); f.term(x + 134, 70) if i == 2 else None
    f.text(300, 185, "All J and K inputs tied to logic 1 (toggle mode)", size=12)
    f.wire((20, 100), (75, 100)) if False else f.wire((20, 100), (75, 100)); f.text(16, 105, "CLK", "end", 14, bold=True)
    f.wire((210, 70), (230, 70), (230, 100), (255, 100)); f.wire((390, 70), (410, 70), (410, 100), (435, 100))
    F["d_ripple"] = f

    # JK flip-flop timing: clock + J + K
    f = Fig(560, 230, dx=10)
    def wave(y, bits, lab, w=60, x0=70):
        f.text(x0 - 14, y + 5, lab, "end", 14, bold=True)
        pts = []; x = x0
        for b in bits:
            yy = y - 18 if b else y + 18
            pts += [(x, yy), (x + w, yy)]; x += w
        poly(f, pts, color=INK, w=2.4)
    clk = []
    for i in range(7): clk += [1, 0]
    wave(40, clk, "CLK", w=30)
    wave(110, [1, 1, 0, 0, 1, 1, 0], "J")
    wave(180, [0, 1, 1, 0, 1, 1, 0], "K")
    for i in range(7):
        x = 70 + 30 + i * 60
        f.wire((x, 20), (x, 210), dash=True, color=GREY)
        f.text(x, 222, f"{i + 1}", size=11, color=GREY)
    F["d_jktime"] = f

    # SR latch with NOR gates? use 2-input decoder with OR -> function
    f = Fig(520, 260, dx=10)
    f.el.append('<rect x="120" y="40" width="130" height="180" fill="#eef3ff" stroke="#1b2333" stroke-width="2" rx="4"/>')
    f.text(185, 64, "3 : 8", size=14, bold=True); f.text(185, 82, "decoder", size=13)
    for s, yy in (("A", 110), ("B", 140), ("C", 170)):
        f.wire((60, yy), (120, yy)); f.text(52, yy + 5, s, "end", 15, bold=True)
    f.text(128, 110 + 4, "(MSB)", "start", 10) if False else None
    outs = [1, 2, 4, 7]
    for j, m in enumerate(outs):
        yy = 80 + j * 34
        f.text(244, yy + 4, f"{m}", "end", 12); f.wire((250, yy), (330 + 0, yy), (330, yy))
    f.wire((330, 80), (360, 80), (360, 118), (380, 118)); f.wire((330, 114), (350, 114), (350, 126), (380, 126))
    f.wire((330, 148), (350, 148), (350, 134), (380, 134)); f.wire((330, 182), (360, 182), (360, 142), (380, 142))
    o = gate(f, "OR", 376, 130, h=50); f.wire(o, (490, 130)); f.text(496, 135, "F", "start", 16, bold=True)
    f.text(185, 238, "A = MSB", size=12)
    F["d_dec"] = f

    # CMOS gate (two series pMOS, two parallel nMOS) -> NOR. Draw as simple switch symbols
    f = Fig(420, 330, dx=10)
    def mos(x, y, p, lab):
        f.wire((x, y - 25), (x, y - 12), (x - 12, y - 12)) if False else None
        f.wire((x, y - 28), (x, y - 14)); f.wire((x - 10, y - 14), (x, y - 14)) if False else None
        f.wire((x - 10, y - 16), (x - 10, y + 16), w=3); f.wire((x - 18, y - 16), (x - 18, y + 16), w=2)
        f.wire((x - 10, y - 14), (x, y - 14), (x, y - 28)); f.wire((x - 10, y + 14), (x, y + 14), (x, y + 28))
        if p:
            f.el.append(f'<circle cx="{x - 24}" cy="{y}" r="5" fill="#fff"/>'); f.wire((x - 29, y), (x - 50, y))
        else:
            f.wire((x - 18, y), (x - 50, y))
        f.text(x - 56, y + 5, lab, "end", 15, bold=True)
    f.wire((100, 20), (260, 20)); f.text(180, 14, "V_{DD}", size=13)
    mos(180, 60, True, "A"); f.wire((180, 20), (180, 32))
    mos(180, 128, True, "B"); f.wire((180, 88), (180, 100))
    f.wire((180, 156), (180, 180)); f.dot(180, 180); f.wire((180, 180), (330, 180)); f.term(334, 180); f.text(346, 185, "Y", "start", 16, bold=True)
    f.wire((120, 180), (260, 180)) if False else f.wire((130, 180), (230, 180))
    f.wire((130, 180), (130, 202)); f.wire((230, 180), (230, 202))
    mos(130, 230, False, "A"); mos(230, 230, False, "B")
    f.wire((130, 258), (130, 290)); f.wire((230, 258), (230, 290)); f.wire((130, 290), (230, 290)); f.ground(180, 290)
    F["d_cmos"] = f

    # 4-bit shift register (SISO) diagram
    f = Fig(600, 170, dx=10)
    for i, x in enumerate((80, 200, 320, 440)):
        f.el.append(f'<rect x="{x}" y="40" width="80" height="80" rx="4" fill="#eef3ff"/>')
        f.text(x + 10, 70, "D", "start", 14); f.text(x + 70, 70, f"Q_{{{3 - i}}}", "end", 14)
        f.path(f"M{x},{98} l10,7 l-10,7")
        f.wire((x + 80, 65), (x + 120, 65)); f.wire((x + 40, 120), (x + 40, 140))
    f.wire((40, 65), (80, 65)); f.text(34, 70, "D_{in}", "end", 14, bold=True)
    f.wire((40, 140), (480, 140)); f.text(34, 145, "CLK", "end", 14, bold=True)
    f.term(564, 65); f.text(576, 70, "out", "start", 13)
    F["d_shift"] = f
    return F
