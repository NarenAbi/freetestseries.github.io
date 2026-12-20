# Figures for the Measurements & Instrumentation chapter-wise tests (Chapters 1–6).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 22, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def axes2(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy - 10, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}" fill="none"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def fillpoly(f, pts, color="#bfdbfe"):
    f.el.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{color}" stroke="none"/>')


def box(f, x, y, w, h, s, fill="#eef3ff", size=14):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
    lines = s.split("\n")
    for i, ln in enumerate(lines):
        f.text(x + w / 2, y + h / 2 + 5 + (i - (len(lines) - 1) / 2) * 17, ln, size=size, bold=True)


def meter(f, x, y, lab, r=18):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'); f.text(x, y + 6, lab, size=16, bold=True)


def acsrc(f, x, y1, y2, label=None):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 18)); f.wire((x, m + 18), (x, y2))
    f.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
    f.path(f"M{x - 10},{m} q5,-10 10,0 t10,0")
    if label: f.text(x - 26, m + 5, label, "end", 14)


def diamond(f, cx, cy, r):
    """Bridge nodes A (left), B (top), C (right), D (bottom)."""
    return {"A": (cx - r, cy), "B": (cx, cy - r), "C": (cx + r, cy), "D": (cx, cy + r)}


def arm(f, p, q, kind, label, frac=(0.3, 0.7), off=(0, 0)):
    """Draw a component on the straight segment p→q between fractions frac, wires elsewhere."""
    (x1, y1), (x2, y2) = p, q
    a = (x1 + (x2 - x1) * frac[0], y1 + (y2 - y1) * frac[0])
    b = (x1 + (x2 - x1) * frac[1], y1 + (y2 - y1) * frac[1])
    f.wire(p, a); f.wire(b, q)
    getattr(f, kind)(a[0], a[1], b[0], b[1])
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if label:
        dx = 1 if x2 > x1 else -1
        nx, ny = (-(y2 - y1), (x2 - x1)); L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        side = -1 if my < (y1 + y2) / 2 + 0.01 else 1
        f.text(mx + off[0], my + off[1], label, "middle", 14)


def figs():
    F = {}
    # ===================================================== Chapter 1 – characteristics & errors
    # first-order response of a thermometer
    f = Fig(480, 260, dx=10)
    ox, oy = 60, 220
    axes2(f, ox, oy, 470, 20, "t (s)", "Reading (°C)")
    sx, sy = 20, 1.7      # 1 s = 20 px ; 1 °C = 1.7 px
    pts = [(ox + t * sx, oy - 100 * (1 - math.exp(-t / 4)) * sy) for t in [i * 0.2 for i in range(0, 101)]]
    poly(f, pts)
    f.wire((ox, oy - 100 * sy), (440, oy - 100 * sy), dash=True, color=GREY)
    f.text(ox - 6, oy - 100 * sy + 5, "100", "end", 12)
    y63 = oy - 63.2 * sy
    f.wire((ox, y63), (ox + 4 * sx, y63), dash=True, color=RED); f.wire((ox + 4 * sx, y63), (ox + 4 * sx, oy), dash=True, color=RED)
    f.text(ox - 6, y63 + 5, "63.2", "end", 12, color=RED)
    for t in (4, 8, 12, 16, 20):
        f.wire((ox + t * sx, oy), (ox + t * sx, oy + 5)); f.text(ox + t * sx, oy + 18, str(t), size=12)
    f.text(ox - 6, oy + 5, "0", "end", 12)
    f.text(300, 150, "Thermometer plunged at t = 0", size=13)
    f.text(300, 168, "from 0 °C into a 100 °C bath", size=13)
    F["e_first"] = f

    # Gaussian curve with ±σ shaded
    f = Fig(480, 240)
    cx, base, s = 240, 200, 55
    g = lambda x: base - 150 * math.exp(-0.5 * ((x - cx) / s) ** 2)
    sh = [(x, g(x)) for x in range(cx - s, cx + s + 1, 2)]
    fillpoly(f, [(cx - s, base)] + sh + [(cx + s, base)])
    poly(f, [(x, g(x)) for x in range(cx - 3 * s - 15, cx + 3 * s + 16, 2)])
    f.arrow(cx - 3 * s - 25, base, cx + 3 * s + 30, base)
    for k, lab in ((-3, "−3σ"), (-2, "−2σ"), (-1, "−σ"), (0, "x̄"), (1, "+σ"), (2, "+2σ"), (3, "+3σ")):
        x = cx + k * s; f.wire((x, base), (x, base + 5)); f.text(x, base + 20, lab, size=13)
    f.wire((cx - s, base), (cx - s, g(cx - s)), dash=True, color=GREY); f.wire((cx + s, base), (cx + s, g(cx + s)), dash=True, color=GREY)
    f.text(cx, 130, "shaded", size=13, color=BLUE, bold=True)
    F["e_gauss"] = f

    # voltmeter loading
    f = Fig(420, 240, dx=30)
    f.batt(60, 40, 200, "12 V")
    f.wire((60, 40), (180, 40)); f.res(180, 40, 180, 110, "R_{1} = 10 kΩ"); f.wire((180, 110), (180, 130))
    f.res(180, 130, 180, 200, "R_{2} = 10 kΩ"); f.wire((180, 200), (60, 200))
    f.dot(180, 120); f.dot(180, 200)
    f.wire((180, 120), (300, 120), (300, 142)); meter(f, 300, 160, "V"); f.wire((300, 178), (300, 200), (180, 200))
    f.text(326, 164, "R_{V} = 10 kΩ", "start", 14)
    F["e_load"] = f

    # accuracy / precision targets
    f = Fig(560, 200)
    import random as _r
    rr = _r.Random(7)
    cfg = [("A", 0, 0, 7), ("B", 24, -20, 6), ("C", 0, 0, 30), ("D", 22, 18, 26)]
    for i, (lab, ox2, oy2, spread) in enumerate(cfg):
        cx, cy = 75 + i * 137, 95
        for rad, col in ((55, "#e2e8f0"), (38, "#cbd5e1"), (20, "#94a3b8")):
            f.el.append(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
        f.el.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>')
        for k in range(7):
            a = 2 * math.pi * k / 7 + rr.random() * 0.5
            d = spread * (0.45 + 0.55 * rr.random())
            f.el.append(f'<circle cx="{cx + ox2 + d * math.cos(a):.1f}" cy="{cy + oy2 + d * math.sin(a):.1f}" r="4.5" fill="{RED}" stroke="#fff" stroke-width="1"/>')
        f.text(cx, 180, lab, size=17, bold=True)
    F["e_target"] = f

    # hysteresis loop of an instrument
    f = Fig(440, 250)
    ox, oy = 60, 215
    axes(f, ox, oy, 420, 20, "Input (measurand)", "Output (reading)")
    up = [(ox + t * 320, oy - (t ** 1.35) * 170) for t in [i / 40 for i in range(41)]]
    dn = [(ox + t * 320, oy - (t ** 0.72) * 170) for t in [i / 40 for i in range(41)]]
    poly(f, up, BLUE); poly(f, dn, RED)
    f.arrow(ox + 210, oy - 92, ox + 236, oy - 108, BLUE); f.text(ox + 245, oy - 70, "increasing input", "start", 13, color=BLUE)
    f.arrow(ox + 150, oy - 133, ox + 124, oy - 118, RED); f.text(ox + 90, oy - 150, "decreasing input", "middle", 13, color=RED)
    F["e_hyst"] = f

    # ===================================================== Chapter 2 – indicating instruments
    # two-range voltmeter
    f = Fig(520, 170, dx=10)
    f.term(30, 70, None); f.text(26, 60, "+", "middle", 18, bold=True)
    f.wire((30, 70), (80, 70)); meter(f, 100, 70, "M"); f.wire((118, 70), (160, 70))
    f.res(160, 70, 250, 70, "R_{1}"); f.wire((250, 70), (300, 70)); f.res(300, 70, 390, 70, "R_{2}"); f.wire((390, 70), (440, 70))
    f.dot(275, 70); f.wire((275, 70), (275, 120)); f.term(275, 120); f.text(275, 145, "10 V", size=14, bold=True)
    f.term(440, 70); f.text(470, 75, "50 V", "start", 14, bold=True)
    f.text(100, 112, "1 mA, 100 Ω", size=13)
    F["i_mult"] = f

    # series ohmmeter
    f = Fig(480, 210, dx=10)
    f.batt(50, 50, 170, "3 V")
    f.wire((50, 50), (110, 50)); f.res(110, 50, 210, 50, "R_{1}"); f.wire((210, 50), (250, 50)); meter(f, 268, 50, "M"); f.wire((286, 50), (360, 50))
    f.term(360, 50); f.text(372, 55, "A", "start", 16, bold=True)
    f.wire((50, 170), (360, 170)); f.term(360, 170); f.text(372, 175, "B", "start", 16, bold=True)
    f.text(268, 95, "FSD 1 mA", size=13)
    f.text(410, 115, "R_{x}", "middle", 16, bold=True, color=BLUE)
    f.text(205, 200, "R_{1} is set for full-scale deflection with A and B shorted", size=12)
    F["i_ohm"] = f

    # deflection laws
    f = Fig(440, 240)
    ox, oy = 60, 210
    axes(f, ox, oy, 420, 20, "Current I", "Deflection θ")
    poly(f, [(ox, oy), (ox + 320, oy - 170)], BLUE)
    poly(f, [(ox + t * 320, oy - t * t * 170) for t in [i / 40 for i in range(41)]], RED)
    f.text(ox + 330, oy - 172, "A", "start", 16, bold=True, color=BLUE); f.text(ox + 330, oy - 150, "", "start")
    f.text(ox + 300, oy - 128, "B", "start", 16, bold=True, color=RED)
    F["i_curves"] = f

    # rectifier voltmeter
    f = Fig(500, 230, dx=20)
    acsrc(f, 40, 50, 190, "V_{ac}")
    f.wire((40, 50), (80, 50)); f.res(80, 50, 160, 50, "R_{s}"); f.wire((160, 50), (200, 50))
    d = diamond(f, 270, 120, 70)
    f.wire((200, 50), (200, 120), d["A"]); f.wire((40, 190), (340, 190), (340, 120), d["C"])
    f.diode(*d["A"], *d["B"]); f.diode(*d["D"], *d["A"]); f.diode(*d["B"], *d["C"]) if False else f.diode(d["C"][0], d["C"][1], d["B"][0], d["B"][1])
    f.diode(*d["D"], *d["C"]) if False else f.diode(d["D"][0], d["D"][1], d["C"][0], d["C"][1])
    f.wire(d["B"], (270, 22), (420, 22), (420, 102)); meter(f, 420, 120, "M"); f.wire((420, 138), (420, 218), (270, 218), d["D"])
    f.text(445, 124, "PMMC", "start", 13)
    f.text(445, 142, "1 mA", "start", 13)
    F["i_rect"] = f

    # ammeter with shunt
    f = Fig(460, 190, dx=10)
    f.term(30, 90); f.wire((30, 90), (110, 90)); f.dot(110, 90)
    f.arrow(45, 75, 90, 75, RED); f.text(68, 66, "I = 1 A", size=13, color=RED)
    f.wire((110, 90), (110, 45), (190, 45)); meter(f, 210, 45, "M"); f.wire((228, 45), (310, 45), (310, 90))
    f.wire((110, 90), (110, 140), (160, 140)); f.res(160, 140, 260, 140, "R_{sh}", off=(0, 42)); f.wire((260, 140), (310, 140), (310, 90))
    f.dot(310, 90); f.wire((310, 90), (390, 90)); f.term(390, 90)
    f.text(210, 22, "10 mA, 5 Ω", size=13)
    F["i_shunt"] = f

    # ===================================================== Chapter 3 – power & energy
    # two-wattmeter method
    f = Fig(520, 240, dx=10)
    ys = {"R": 50, "Y": 120, "B": 190}
    for k, y in ys.items():
        f.text(20, y + 5, k, size=15, bold=True); f.wire((32, y), (330, y))
    for name, y, lab in (("W_{1}", 50, "W1"), ("W_{2}", 120, "W2")):
        f.el.append(f'<rect x="120" y="{y - 14}" width="70" height="28" rx="5" fill="#eef3ff"/>')
        f.text(155, y + 5, name, size=15, bold=True)
        f.wire((155, y + 14), (155, y + 34)); f.wire((155, y + 34), (240, y + 34))
    f.wire((240, 84), (240, 190)); f.dot(240, 190); f.wire((240, 154), (240, 84)); f.dot(240, 154)
    box(f, 330, 30, 150, 180, "Balanced\n3-phase\nload")
    f.text(155, 228, "W_{1} = 7 kW,   W_{2} = −2 kW (after reversal)", size=13)
    F["w_2w"] = f

    # wattmeter through CT and PT
    f = Fig(620, 260, dx=10)
    f.text(18, 55, "L", size=15, bold=True); f.text(18, 225, "N", size=15, bold=True)
    f.wire((30, 50), (530, 50)); f.wire((30, 220), (530, 220))
    box(f, 530, 30, 70, 210, "Load", size=14)
    # CT on the line, secondary through the current coil
    f.el.append('<ellipse cx="110" cy="50" rx="12" ry="22" fill="none" stroke="#1b2333" stroke-width="2.6"/>')
    f.text(110, 20, "CT 200/5 A", size=13, bold=True)
    f.wire((104, 71), (104, 120), (190, 120)); f.wire((116, 71), (116, 100)) if False else None
    f.el.append('<rect x="190" y="106" width="60" height="28" rx="5" fill="#eef3ff"/>'); f.text(220, 125, "CC", size=12, bold=True)
    f.wire((250, 120), (270, 120), (270, 90), (118, 90), (118, 71))
    # PT across L–N, secondary to the pressure coil
    f.dot(420, 50); f.dot(420, 220)
    f.wire((420, 50), (420, 100)); f.ind(420, 100, 420, 150); f.wire((420, 150), (420, 220))
    f.ind(446, 150, 446, 100); f.wire((446, 100), (446, 86), (480, 86), (480, 186), (340, 186)); f.wire((446, 150), (446, 168), (340, 168))
    f.text(456, 122, "PT", "start", 13, bold=True)
    f.text(420, 245, "PT 6600/110 V", size=13, bold=True)
    f.el.append('<rect x="300" y="160" width="40" height="34" rx="5" fill="#eef3ff"/>'); f.text(320, 182, "PC", size=12, bold=True)
    f.el.append('<rect x="176" y="96" width="180" height="108" rx="10" fill="none" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 4"/>')
    f.text(266, 150, "Wattmeter W", size=13, color=BLUE, bold=True)
    f.text(266, 226 - 8, "reads 250 W", size=13, color=BLUE) if False else f.text(180, 250, "Wattmeter reading = 250 W", "start", 13, color=BLUE, bold=True)
    F["w_ctpt"] = f

    # induction energy meter parts
    f = Fig(480, 260)
    f.el.append('<ellipse cx="220" cy="130" rx="150" ry="26" fill="#e2e8f0" stroke="#1b2333" stroke-width="2"/>')
    f.wire((220, 104), (220, 40)); f.wire((220, 156), (220, 230))
    f.el.append('<rect x="150" y="40" width="100" height="44" rx="6" fill="#dbeafe" stroke="#1b2333" stroke-width="2"/>')
    f.text(200, 67, "Shunt magnet", size=12, bold=True)
    f.el.append('<rect x="150" y="176" width="100" height="44" rx="6" fill="#fde68a" stroke="#1b2333" stroke-width="2"/>')
    f.text(200, 203, "Series magnet", size=12, bold=True)
    f.el.append('<path d="M330,96 h60 v68 h-60" fill="none" stroke="#c2410c" stroke-width="10"/>')
    f.text(420, 136, "X", "middle", 20, bold=True, color=RED)
    f.text(80, 250, "Aluminium disc", "middle", 12) ; f.wire((80, 238), (110, 145))
    f.text(220, 24, "spindle", size=12)
    F["w_meter"] = f

    # single wattmeter on single-phase load
    f = Fig(500, 220, dx=40)
    acsrc(f, 50, 50, 190, "230 V")
    f.wire((50, 50), (150, 50)); f.el.append('<rect x="150" y="36" width="80" height="28" rx="5" fill="#eef3ff"/>'); f.text(190, 55, "CC", size=13, bold=True)
    f.wire((230, 50), (380, 50)); box(f, 380, 40, 90, 160, "Load\n10 A\npf 0.5\nlagging", size=13)
    f.wire((50, 190), (380, 190))
    f.dot(300, 50); f.wire((300, 50), (300, 95)); f.el.append('<rect x="286" y="95" width="28" height="60" rx="5" fill="#eef3ff"/>')
    f.text(300, 130, "PC", size=12, bold=True); f.wire((300, 155), (300, 190)); f.dot(300, 190)
    f.text(190, 90, "Wattmeter", size=13, color=BLUE)
    F["w_1w"] = f

    # bar-primary CT
    f = Fig(460, 230)
    f.el.append('<circle cx="200" cy="110" r="62" fill="none" stroke="#64748b" stroke-width="16"/>')
    f.wire((40, 110), (380, 110), w=7)
    f.arrow(60, 90, 120, 90, RED); f.text(90, 80, "400 A", size=14, color=RED, bold=True)
    for i in range(9):
        a = math.pi * (0.15 + 0.7 * i / 8)
        x, y = 200 + 62 * math.cos(a), 110 + 62 * math.sin(a)
        f.el.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6" ry="11" fill="none" stroke="#1d4ed8" stroke-width="2" transform="rotate({math.degrees(a) + 90:.0f} {x:.1f} {y:.1f})"/>')
    f.wire((168, 168), (168, 214), (360, 214), (360, 210)); f.wire((232, 168), (232, 178), (360, 178), (360, 174))
    meter(f, 360, 192, "A")
    f.text(410, 196, "5 A", "start", 14, bold=True)
    f.text(200, 30, "Bar primary (single turn)", size=13)
    F["w_ct"] = f

    # ===================================================== Chapter 4 – bridges
    def bridge_frame(f, cx=230, cy=120, r=90):
        d = diamond(f, cx, cy, r)
        f.wire(d["B"], d["D"]) if False else None
        return d

    def seg(P, Q, a, b):
        return ((P[0] + (Q[0] - P[0]) * a, P[1] + (Q[1] - P[1]) * a), (P[0] + (Q[0] - P[0]) * b, P[1] + (Q[1] - P[1]) * b))

    def comp(f, P, Q, kind, a=0.3, b=0.7):
        p1, p2 = seg(P, Q, a, b); f.wire(P, p1); f.wire(p2, Q); getattr(f, kind)(p1[0], p1[1], p2[0], p2[1])

    def series2(f, P, Q, k1, k2):
        """two components in series on one arm"""
        a, b = seg(P, Q, 0.14, 0.48); c, d = seg(P, Q, 0.54, 0.88)
        f.wire(P, a); f.wire(b, c); f.wire(d, Q)
        getattr(f, k1)(a[0], a[1], b[0], b[1]); getattr(f, k2)(c[0], c[1], d[0], d[1])

    def parallel2(f, P, Q, k1, k2, o=17):
        a, b = seg(P, Q, 0.2, 0.8)
        f.wire(P, a); f.wire(b, Q)
        L = math.hypot(Q[0] - P[0], Q[1] - P[1]); nx, ny = -(Q[1] - P[1]) / L * o, (Q[0] - P[0]) / L * o
        a1, b1 = (a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny); a2, b2 = (a[0] - nx, a[1] - ny), (b[0] - nx, b[1] - ny)
        f.wire(a1, a2); f.wire(b1, b2)
        for (u, v, k) in ((a1, b1, k1), (a2, b2, k2)):
            m1, m2 = seg(u, v, 0.12 if k == "res" else 0.33, 0.88 if k == "res" else 0.67)
            f.wire(u, m1); f.wire(m2, v); getattr(f, k)(m1[0], m1[1], m2[0], m2[1])

    def frame(f, d, src="ac", gap=110, yb=None):
        A, B, C, D = d["A"], d["B"], d["C"], d["D"]
        yb = yb or D[1] + 40
        f.wire(B, (B[0], B[1] + (D[1] - B[1]) / 2 - 18)); meter(f, B[0], (B[1] + D[1]) / 2, "G" if src == "dc" else "D")
        f.wire((B[0], (B[1] + D[1]) / 2 + 18), D)
        xl, xr = A[0] - gap, C[0] + gap
        f.wire(A, (xl, A[1]), (xl, yb), (B[0] - 25, yb)); f.wire(C, (xr, C[1]), (xr, yb), (B[0] + 25, yb))
        if src == "dc":
            f.battH(B[0] - 25, B[0] + 25, yb, None)
        else:
            f.wire((B[0] - 25, yb), (B[0] - 13, yb)); f.wire((B[0] + 13, yb), (B[0] + 25, yb))
            f.el.append(f'<circle cx="{B[0]}" cy="{yb}" r="13" fill="#fff"/>'); f.path(f"M{B[0] - 8},{yb} q4,-8 8,0 t8,0")
        for k, (x, y) in d.items(): f.dot(x, y)

    # Wheatstone
    f = Fig(560, 280)
    d = diamond(f, 280, 125, 95); A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    comp(f, A, B, "res"); comp(f, B, C, "res"); comp(f, A, D, "res"); comp(f, D, C, "res")
    frame(f, d, "dc", gap=90, yb=255)
    f.text(225, 62, "P = 10 Ω", "end", 15); f.text(335, 62, "Q = 100 Ω", "start", 15)
    f.text(225, 200, "R = 35 Ω", "end", 15); f.text(335, 200, "X", "start", 17, bold=True, color=BLUE)
    f.text(A[0] - 10, A[1] - 12, "A", "end", 14, bold=True); f.text(C[0] + 10, C[1] - 12, "C", "start", 14, bold=True)
    f.text(B[0] + 12, B[1] - 4, "B", "start", 14, bold=True); f.text(D[0] + 12, D[1] + 14, "D", "start", 14, bold=True)
    F["b_wh"] = f

    # Maxwell inductance–capacitance bridge
    f = Fig(620, 310)
    d = diamond(f, 310, 135, 110); A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    parallel2(f, A, B, "res", "cap"); comp(f, B, C, "res"); comp(f, A, D, "res"); series2(f, D, C, "ind", "res")
    frame(f, d, "ac", gap=110, yb=290)
    f.text(235, 52, "R_{1} = 1 kΩ ∥ C_{1} = 0.5 μF", "end", 14)
    f.text(385, 70, "R_{2} = 400 Ω", "start", 14)
    f.text(240, 215, "R_{3} = 500 Ω", "end", 14)
    f.text(385, 215, "L_{x}, R_{x}", "start", 15, bold=True, color=BLUE)
    F["b_max"] = f

    # Schering bridge
    f = Fig(620, 310)
    d = diamond(f, 310, 135, 110); A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    series2(f, A, B, "cap", "res"); comp(f, B, C, "res"); comp(f, A, D, "cap", 0.42, 0.58); parallel2(f, D, C, "res", "cap")
    frame(f, d, "ac", gap=110, yb=290)
    f.text(235, 70, "C_{x}, r_{x}", "end", 15, bold=True, color=BLUE)
    f.text(385, 70, "R_{3} = 1000 Ω", "start", 14)
    f.text(240, 215, "C_{2} = 100 pF", "end", 14)
    f.text(392, 222, "R_{4} = 500 Ω ∥ C_{4}", "start", 14)
    F["b_sch"] = f

    # Wien bridge
    f = Fig(620, 310)
    d = diamond(f, 310, 135, 110); A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    series2(f, A, B, "res", "cap"); parallel2(f, B, C, "res", "cap"); comp(f, A, D, "res"); comp(f, D, C, "res")
    frame(f, d, "ac", gap=110, yb=290)
    f.text(235, 58, "R = 1 kΩ, C = 1 μF", "end", 14); f.text(235, 75, "(series)", "end", 12)
    f.text(388, 58, "R = 1 kΩ, C = 1 μF", "start", 14); f.text(388, 75, "(parallel)", "start", 12)
    f.text(240, 215, "R_{3} = 2 kΩ", "end", 14); f.text(385, 215, "R_{4} = 1 kΩ", "start", 14)
    F["b_wien"] = f

    # Kelvin double bridge
    f = Fig(540, 280, dx=10)
    y0 = 200
    f.wire((40, y0), (80, y0)); f.res(80, y0, 180, y0, "R (unknown)", off=(0, 42))
    f.wire((180, y0), (220, y0)); f.res(220, y0, 300, y0, "r (link)", off=(0, 42)); f.wire((300, y0), (340, y0))
    f.res(340, y0, 440, y0, "S (standard)", off=(0, 42)); f.wire((440, y0), (480, y0))
    f.dot(60, y0); f.dot(460, y0); f.dot(200, y0); f.dot(320, y0)
    f.wire((60, y0), (60, 40), (120, 40)); f.res(120, 40, 220, 40, "P"); f.wire((220, 40), (300, 40)); f.res(300, 40, 400, 40, "Q"); f.wire((400, 40), (460, 40), (460, y0))
    f.dot(260, 40)
    f.wire((200, y0), (200, 160), (215, 145)); f.res(215, 145, 245, 115) if False else f.res(200, 160, 245, 115, None)
    f.text(205, 128, "p", "end", 15, bold=True)
    f.wire((320, y0), (320, 160)); f.res(320, 160, 275, 115); f.text(318, 128, "q", "start", 15, bold=True)
    f.wire((245, 115), (275, 115)); f.dot(260, 115)
    f.wire((260, 40), (260, 62)); meter(f, 260, 80, "G"); f.wire((260, 98), (260, 115))
    f.wire((40, y0), (40, 262), (230, 262)); f.battH(230, 290, 262, None); f.wire((290, 262), (480, 262), (480, y0))
    F["b_kelvin"] = f

    # ===================================================== Chapter 5 – electronic instruments
    # CRO screen
    f = Fig(460, 372)
    gx, gy, dv = 30, 20, 40
    f.el.append(f'<rect x="{gx}" y="{gy}" width="{10 * dv}" height="{8 * dv}" rx="6" fill="#0f172a"/>')
    for i in range(1, 10): f.el.append(f'<line x1="{gx + i * dv}" y1="{gy}" x2="{gx + i * dv}" y2="{gy + 8 * dv}" stroke="#334155" stroke-width="1"/>')
    for j in range(1, 8): f.el.append(f'<line x1="{gx}" y1="{gy + j * dv}" x2="{gx + 10 * dv}" y2="{gy + j * dv}" stroke="#334155" stroke-width="1"/>')
    f.el.append(f'<line x1="{gx}" y1="{gy + 4 * dv}" x2="{gx + 10 * dv}" y2="{gy + 4 * dv}" stroke="#64748b" stroke-width="1.5"/>')
    pts = [(gx + x, gy + 4 * dv - 2 * dv * math.sin(2 * math.pi * x / (4 * dv))) for x in range(0, 10 * dv + 1, 2)]
    poly(f, pts, "#4ade80", 3)
    f.text(230, 362, "Volts/div = 5 V      Time/div = 0.5 ms", size=14, bold=True)
    F["c_cro"] = f

    # Lissajous 3:2
    f = Fig(360, 300)
    cx, cy, a = 180, 140, 115
    pts = [(cx + a * math.sin(2 * t), cy - a * 0.95 * math.sin(3 * t + 0.3)) for t in [i * 2 * math.pi / 720 for i in range(721)]]
    f.el.append(f'<rect x="{cx - a - 10}" y="{cy - a - 10}" width="{2 * a + 20}" height="{2 * a * 0.95 + 20}" fill="#0f172a" rx="6"/>')
    poly(f, pts, "#4ade80", 2.6)
    f.text(180, 292, "f_{x} = 100 Hz applied to the horizontal plates", size=13)
    F["c_liss"] = f

    # 7-segment display
    f = Fig(300, 300)
    def seg(x1, y1, x2, y2, lab, lx, ly):
        f.el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#cbd5e1" stroke-width="16" stroke-linecap="round"/>')
        f.text(lx, ly, lab, size=16, bold=True, color=BLUE)
    seg(110, 40, 190, 40, "a", 150, 26); seg(205, 55, 205, 135, "b", 230, 100); seg(205, 165, 205, 245, "c", 230, 210)
    seg(110, 260, 190, 260, "d", 150, 292); seg(95, 165, 95, 245, "e", 70, 210); seg(95, 55, 95, 135, "f", 70, 100)
    seg(110, 150, 190, 150, "g", 150, 138)
    F["c_seg"] = f

    # frequency counter block diagram
    f = Fig(640, 230)
    box(f, 10, 40, 90, 50, "Input\namplifier", size=12); f.arrow(100, 65, 130, 65)
    box(f, 130, 40, 90, 50, "X", fill="#fde68a", size=18); f.arrow(220, 65, 250, 65)
    box(f, 250, 40, 90, 50, "Main\ngate", size=12); f.arrow(340, 65, 370, 65)
    box(f, 370, 40, 110, 50, "Decade\ncounters", size=12); f.arrow(480, 65, 510, 65)
    box(f, 510, 40, 110, 50, "Display", size=12)
    box(f, 130, 150, 120, 50, "Crystal time\nbase", size=12); f.arrow(250, 175, 295, 175); f.wire((295, 175), (295, 90)); f.arrow(295, 112, 295, 92)
    f.text(330, 140, "gate time", "start", 12, color=GREY)
    F["c_counter"] = f

    # spectrum analyser display
    f = Fig(480, 250)
    ox, oy = 50, 210
    axes2(f, ox, oy, 460, 20, "f (kHz)", "Amplitude")
    for k, h in ((1, 170), (3, 57), (5, 34), (7, 24)):
        x = ox + k * 42
        f.wire((x, oy), (x, oy - h), color=BLUE, w=5); f.text(x, oy + 18, str(k), size=13)
    for k in (2, 4, 6):
        x = ox + k * 42; f.text(x, oy + 18, str(k), size=12, color=GREY)
    F["c_spec"] = f

    # ===================================================== Chapter 6 – transducers & DAS
    # LVDT characteristic
    f = Fig(480, 250)
    cx, oy = 240, 210
    f.arrow(30, oy, 460, oy); f.arrow(cx, oy + 6, cx, 20)
    f.text(455, oy - 10, "x (mm)", "end", 13); f.text(cx + 8, 26, "Output (V)", "start", 13)
    s = 17     # px per mm
    poly(f, [(cx - 10 * s, oy - 160), (cx, oy - 3), (cx + 10 * s, oy - 160)])
    for mm in (-10, -5, 5, 10):
        x = cx + mm * s; f.wire((x, oy), (x, oy + 5)); f.text(x, oy + 20, str(mm), size=12)
    f.wire((cx - 4, oy - 160), (cx + 10 * s, oy - 160), dash=True, color=GREY); f.text(cx - 8, oy - 155, "4", "end", 12)
    f.text(cx - 110, 70, "phase 180°", size=13, color=RED); f.text(cx + 110, 70, "phase 0°", size=13, color=RED)
    F["t_lvdt"] = f

    # RTD line
    f = Fig(440, 250)
    ox, oy = 70, 215
    axes2(f, ox, oy, 430, 20, "T (°C)", "R (Ω)")
    y = lambda r: oy - (r - 90) * 3.4
    poly(f, [(ox, y(100)), (ox + 300, y(139))])
    f.wire((ox, y(139)), (ox + 300, y(139)), dash=True, color=GREY); f.wire((ox + 300, y(139)), (ox + 300, oy), dash=True, color=GREY)
    f.text(ox - 6, y(100) + 5, "100", "end", 12); f.text(ox - 6, y(139) + 5, "139", "end", 12)
    f.text(ox + 300, oy + 20, "100", size=12); f.text(ox, oy + 20, "0", size=12)
    f.text(ox + 120, y(139) - 22, "Platinum RTD", size=13, color=BLUE)
    F["t_rtd"] = f

    # R–T curves
    f = Fig(440, 250)
    ox, oy = 60, 215
    axes(f, ox, oy, 420, 20, "Temperature", "Resistance")
    poly(f, [(ox + 10 + t * 3.2, oy - 180 * math.exp(-t / 25)) for t in range(0, 101)], RED)
    poly(f, [(ox + 10, oy - 60), (ox + 330, oy - 120)], BLUE)
    f.text(ox + 40, 48, "P", "middle", 16, bold=True, color=RED); f.text(ox + 340, oy - 124, "Q", "start", 16, bold=True, color=BLUE)
    F["t_curves"] = f

    # data acquisition system
    f = Fig(660, 140)
    labs = [("Transducers", "#eef3ff"), ("X", "#fde68a"), ("Multiplexer", "#eef3ff"), ("Sample &\nhold", "#eef3ff"), ("A/D\nconverter", "#eef3ff"), ("Computer /\nrecorder", "#eef3ff")]
    for i, (s, col) in enumerate(labs):
        x = 8 + i * 110
        box(f, x, 40, 90, 56, s, fill=col, size=12 if s != "X" else 18)
        if i < 5: f.arrow(x + 90, 68, x + 110, 68)
    F["t_das"] = f

    # capacitive displacement transducer
    f = Fig(420, 220)
    f.el.append('<rect x="100" y="50" width="220" height="14" fill="#94a3b8" stroke="#1b2333" stroke-width="2"/>')
    f.el.append('<rect x="100" y="140" width="220" height="14" fill="#94a3b8" stroke="#1b2333" stroke-width="2"/>')
    f.arrow(335, 70, 335, 134); f.arrow(335, 134, 335, 70); f.text(345, 108, "d = 2 mm", "start", 14, bold=True)
    f.text(210, 105, "Air (ε₀)", size=14)
    f.text(210, 38, "Movable plate", size=13); f.text(210, 180, "Fixed plate (area A)", size=13)
    f.arrow(60, 40, 60, 80, RED); f.text(52, 64, "x", "end", 15, color=RED, bold=True)
    F["t_cap"] = f
    return F
