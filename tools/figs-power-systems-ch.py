# Figures for the Power Systems chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 36, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def arm(f, x, y1, y2, s="G", label=None, left=False):
    """DC armature (circle with two brushes) on a vertical wire."""
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 26)); f.wire((x, m + 26), (x, y2))
    f.el.append(f'<rect x="{x - 7}" y="{m - 28}" width="14" height="7" fill="{INK}"/><rect x="{x - 7}" y="{m + 21}" width="14" height="7" fill="{INK}"/>')
    f.el.append(f'<circle cx="{x}" cy="{m}" r="20" fill="#fff"/>'); f.text(x, m + 6, s, size=16, bold=True)
    if label: f.text(x - 30 if left else x + 30, m + 5, label, "end" if left else "start", 14)


def acsrc(f, x, y1, y2, label=None):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 18)); f.wire((x, m + 18), (x, y2))
    f.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
    f.path(f"M{x - 10},{m} q5,-10 10,0 t10,0")
    if label: f.text(x - 26, m + 5, label, "end", 15)


def box(f, x, y, w, h, lines, fill="#eef3ff", size=14, color=INK):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}"/>')
    n = len(lines)
    for i, s in enumerate(lines):
        f.text(x + w / 2, y + h / 2 + (i - (n - 1) / 2) * (size + 4) + size * 0.35, s, size=size, color=color, bold=(i == 0))


def table(f, x, y, cw, rh, rows):
    for r, row in enumerate(rows):
        cx = x
        for c, cell in enumerate(row):
            w = cw[c]
            f.el.append(f'<rect x="{cx}" y="{y + r * rh}" width="{w}" height="{rh}" fill="{"#dbe5ff" if r == 0 else "#fff"}"/>')
            f.text(cx + w / 2, y + r * rh + rh / 2 + 5, cell, size=14, bold=(r == 0 or c == 0))
            cx += w



def gen(f, x, y, label=None, left=True):
    """Generator circle (~) centred at (x, y)."""
    f.el.append(f'<circle cx="{x}" cy="{y}" r="18" fill="#fff"/>'); f.path(f"M{x - 10},{y} q5,-10 10,0 t10,0")
    if label: f.text(x - 26 if left else x + 26, y + 5, label, "end" if left else "start", 13)


def xfmr(f, x, y, label=None):
    """Two-winding transformer (two overlapping circles) centred at (x, y), horizontal."""
    f.el.append(f'<circle cx="{x - 9}" cy="{y}" r="14" fill="none"/><circle cx="{x + 9}" cy="{y}" r="14" fill="none"/>')
    if label: f.text(x, y - 24, label, size=13)


def bus(f, x, y1, y2, name=None):
    f.wire((x, y1), (x, y2), w=5)
    if name: f.text(x, y1 - 8, name, size=13, bold=True)


def zb(f, x1, y1, x2, y2, label, off=(0, 0)):
    L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); s = (L - 44) / 2
    f.el.append(f'<g transform="translate({x1},{y1}) rotate({a:.2f})"><line x1="0" y1="0" x2="{s:.1f}" y2="0"/>'
                f'<line x1="{s + 44:.1f}" y1="0" x2="{L:.1f}" y2="0"/><rect x="{s:.1f}" y="-9" width="44" height="18" rx="3" fill="#eef3ff"/></g>')
    mx, my = (x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1]
    f.text(mx, my, label, size=14, color=BLUE, bold=True)


def fault(f, x, y):
    f.path(f"M{x},{y} l-8,14 l12,-2 l-8,16", color=RED, w=2.6); f.arrow(x - 4, y + 22, x - 4, y + 30, color=RED, head=7)


def figs():
    F = {}
    # =========================================================== CHAPTER 1 · Generation, economics, per unit
    f = Fig(460, 270, dx=10)   # daily load curve (stepped)
    ox, oy = 60, 230; sx, sy = 15, 1.7
    axes(f, ox, oy, 450, 20, "Time (h)", "Load (MW)")
    steps = [(0, 6, 40), (6, 12, 80), (12, 18, 100), (18, 24, 60)]
    pts = []
    for a, b, p in steps: pts += [(ox + a * sx, oy - p * sy), (ox + b * sx, oy - p * sy)]
    pts = [(ox, oy)] + pts + [(ox + 24 * sx, oy)]
    f.el.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#dbe5ff" stroke="{BLUE}" stroke-width="3"/>')
    for t in (0, 6, 12, 18, 24): f.text(ox + t * sx, oy + 18, str(t), size=12)
    for a, b, p in steps: f.text(ox + (a + b) / 2 * sx, oy - p * sy - 8, f"{p} MW", size=13, bold=True, color=BLUE)
    F["g_load"] = f

    f = Fig(520, 200, dx=40)   # SLD generator - transformer - line
    y = 100
    gen(f, 40, y); f.wire((58, y), (90, y)); bus(f, 90, y - 30, y + 30, "Bus 1")
    f.wire((90, y), (160, y)); xfmr(f, 180, y); f.wire((200, y), (260, y)); bus(f, 260, y - 30, y + 30, "Bus 2")
    zb(f, 260, y, 420, y, "j60 Ω", off=(0, -16)); bus(f, 420, y - 30, y + 30, "Bus 3")
    f.text(40, 150, "G: 40 MVA, 11 kV", size=12); f.text(40, 168, "X = 0.2 pu", size=12)
    f.text(180, 150, "T: 50 MVA, 11/132 kV", size=12); f.text(180, 168, "X = 0.1 pu", size=12)
    f.text(340, 150, "Line (132 kV side)", size=12)
    F["g_sld"] = f

    f = Fig(460, 260, dx=0)    # hydro scheme
    f.path("M20,60 L120,60 L120,90 L20,90 Z", fill="#cfe3ff", color=BLUE)
    f.text(70, 50, "Reservoir", size=13, color=BLUE, bold=True)
    f.path("M120,40 L132,40 L132,110 L120,110", fill="#d6d3d1")
    f.path("M132,90 L330,205", w=10, color="#94a3b8"); f.text(250, 135, "Penstock", size=13)
    f.el.append('<rect x="330" y="190" width="60" height="40" rx="6" fill="#e9fbf5"/>'); f.text(360, 215, "Turbine", size=12)
    f.path("M390,215 L450,215", color=BLUE, w=3)
    f.wire((20, 75), (8, 75), dash=True, color=GREY); f.wire((330, 230), (8, 230), dash=True, color=GREY)
    f.arrow(12, 150, 12, 78, color=RED); f.arrow(12, 150, 12, 227, color=RED)
    f.text(18, 155, "H = 80 m", "start", 14, color=RED, bold=True)
    f.text(330, 120, "Q = 50 m³/s", "start", 14, color=BLUE, bold=True)
    f.text(330, 252, "Overall η = 85 %", "start", 13)
    F["g_hydro"] = f

    f = Fig(460, 250, dx=0)    # steam cycle with block X
    box(f, 20, 90, 110, 60, ["Boiler", ""])
    box(f, 300, 20, 120, 56, ["Turbine", ""], fill="#e9fbf5")
    box(f, 300, 170, 120, 56, ["X", ""], fill="#fff1ec", size=18)
    box(f, 20, 186, 110, 44, ["Feed pump", ""], size=13)
    f.arrow(130, 110, 300, 48, color=RED, w=2.4); f.text(200, 66, "steam", size=12, color=RED)
    f.arrow(360, 76, 360, 170, color=RED, w=2.4); f.text(368, 128, "exhaust steam", "start", 12, color=RED)
    f.arrow(300, 208, 130, 208, color=BLUE, w=2.4); f.text(215, 200, "water", size=12, color=BLUE)
    f.arrow(75, 186, 75, 150, color=BLUE, w=2.4)
    f.text(360, 244, "cooling water in / out", "middle", 11, color=GREY)
    F["g_steam"] = f

    f = Fig(470, 230, dx=0)    # pumped storage
    f.path("M20,40 L140,40 L140,70 L20,70 Z", fill="#cfe3ff", color=BLUE); f.text(80, 30, "Upper reservoir", size=13, bold=True, color=BLUE)
    f.path("M320,170 L450,170 L450,200 L320,200 Z", fill="#cfe3ff", color=BLUE); f.text(385, 222, "Lower reservoir", size=13, bold=True, color=BLUE)
    f.path("M140,60 L320,180", w=8, color="#94a3b8")
    f.arrow(180, 70, 280, 140, color=GREEN, w=2.4)
    f.text(250, 92, "Generate: η_{T} = 88 %", "start", 13, color=GREEN, bold=True)
    f.arrow(290, 172, 190, 105, color=RED, w=2.4)
    f.text(60, 150, "Pump: η_{P} = 85 %", "start", 13, color=RED, bold=True)
    F["g_pump"] = f

    f = Fig(440, 250, dx=10)   # load duration curve
    ox, oy = 60, 210
    axes(f, ox, oy, 430, 20, "Hours in a year", "Load (MW)")
    sx, sy = 330 / 8760, 1.3
    f.el.append(f'<polygon points="{ox},{oy} {ox},{oy - 120 * sy} {ox + 8760 * sx:.1f},{oy - 30 * sy} {ox + 8760 * sx:.1f},{oy}" fill="#dbe5ff" stroke="{BLUE}" stroke-width="3"/>')
    f.text(ox - 6, oy - 120 * sy + 4, "120", "end", 12); f.text(ox - 6, oy - 30 * sy + 4, "30", "end", 12)
    f.text(ox + 8760 * sx, oy + 18, "8760", size=12); f.text(ox, oy + 18, "0", size=12)
    f.text(250, 90, "Load duration curve", size=13, color=BLUE, bold=True)
    F["g_ldc"] = f

    f = Fig(470, 170, dx=0)    # SLD symbols
    xs = [60, 175, 290, 405]
    for x, n in zip(xs, "ABCD"):
        f.text(x, 160, n, size=16, bold=True, color=BLUE)
    x = xs[0]; f.wire((x, 30), (x, 130)); f.el.append(f'<circle cx="{x}" cy="68" r="15" fill="none"/><circle cx="{x}" cy="92" r="15" fill="none"/>')
    x = xs[1]; f.wire((x, 30), (x, 62)); f.wire((x, 98), (x, 130)); f.el.append(f'<rect x="{x - 18}" y="62" width="36" height="36" fill="#fff"/>')
    x = xs[2]; f.wire((x, 30), (x, 62)); f.wire((x, 100), (x, 130)); f.wire((x, 62), (x + 18, 96), w=2.6); f.dot(x, 62); f.dot(x, 100)
    x = xs[3]; f.wire((x, 30), (x, 55)); f.el.append(f'<rect x="{x - 10}" y="55" width="20" height="36" fill="#fff"/>')
    f.arrow(x, 62, x, 84, head=7); f.wire((x, 91), (x, 112)); f.ground(x, 112)
    F["g_symbols"] = f

    # =========================================================== CHAPTER 2 · Lines, cables, HVDC, mechanical design
    f = Fig(420, 150, dx=0)    # single-phase line
    for x in (80, 340):
        f.el.append(f'<circle cx="{x}" cy="70" r="16" fill="#e2e8f0"/>'); f.dot(x, 70, 2.5)
    f.arrow(210, 70, 96, 70, w=1.6, head=8); f.arrow(210, 70, 324, 70, w=1.6, head=8)
    f.text(210, 60, "D = 2 m", size=14, bold=True, color=BLUE)
    f.text(80, 112, "r = 1 cm", size=13); f.text(340, 112, "r = 1 cm", size=13)
    f.text(210, 138, "Single-phase line, solid round conductors", size=12, color=GREY)
    F["l_1ph"] = f

    f = Fig(440, 140, dx=0)    # flat spacing
    for x, n in ((60, "a"), (220, "b"), (380, "c")):
        f.el.append(f'<circle cx="{x}" cy="60" r="14" fill="#e2e8f0"/>'); f.text(x, 30, n, size=15, bold=True)
    f.arrow(140, 60, 76, 60, w=1.6, head=7); f.arrow(140, 60, 204, 60, w=1.6, head=7); f.text(140, 85, "3 m", size=14, bold=True, color=BLUE)
    f.arrow(300, 60, 236, 60, w=1.6, head=7); f.arrow(300, 60, 364, 60, w=1.6, head=7); f.text(300, 85, "3 m", size=14, bold=True, color=BLUE)
    f.text(220, 125, "Horizontal (flat) spacing, transposed line", size=12, color=GREY)
    F["l_flat"] = f

    f = Fig(540, 230, dx=20)   # short line per phase
    T, B = 60, 180
    f.vsrc(40, T, B, "V_{S}"); f.res(40, T, 170, T, "R = 3 Ω"); f.ind(170, T, 300, T, "X_{L} = 4 Ω"); f.wire((300, T), (400, T))
    f.wire((40, B), (400, B)); f.term(400, T); f.term(400, B)
    f.text(410, 116, "V_{R} = 6.35 kV", "start", 13, color=BLUE, bold=True); f.text(410, 136, "(per phase)", "start", 12, color=GREY)
    f.arrow(320, T - 14, 380, T - 14, color=RED); f.text(350, T - 22, "100 A, 0.8 pf lag", size=12, color=RED, bold=True)
    F["l_short"] = f

    f = Fig(460, 220, dx=0)    # level span sag
    f.path("M40,40 L40,200 M420,40 L420,200", w=6, color="#64748b")
    f.path("M40,50 Q230,170 420,50", color=BLUE, w=3)
    f.wire((40, 50), (420, 50), dash=True, color=GREY)
    f.arrow(230, 52, 230, 108, color=RED, head=7); f.text(240, 90, "Sag S = ?", "start", 14, color=RED, bold=True)
    f.text(230, 30, "Span = 300 m", size=14, bold=True)
    f.text(230, 160, "w = 0.7 kg/m, T = 1400 kg", size=13, color=BLUE)
    F["l_sag"] = f

    f = Fig(480, 250, dx=20)    # unequal supports
    f.path("M40,30 L40,220 M440,60 L440,220", w=6, color="#64748b")
    f.path("M40,40 Q235,260 440,70", color=BLUE, w=3)
    f.wire((40, 40), (60, 40), color=GREY); f.wire((420, 70), (470, 70), dash=True, color=GREY); f.wire((40, 40), (470, 40), dash=True, color=GREY)
    f.arrow(462, 56, 462, 42, head=6); f.arrow(462, 56, 462, 68, head=6); f.text(456, 60, "h = 5 m", "end", 13, color=RED, bold=True)
    f.text(240, 26, "Span = 250 m", size=14, bold=True)
    f.text(240, 206, "w = 1 kg/m, T = 2000 kg", size=13, color=BLUE)
    f.text(40, 236, "Higher support", "middle", 12, color=GREY); f.text(440, 236, "Lower support", "middle", 12, color=GREY)
    F["l_unequal"] = f

    f = Fig(420, 290, dx=20)   # string of 3 discs
    f.wire((60, 20), (60, 270), w=6, color="#64748b"); f.text(66, 16, "Tower (earth)", "start", 12, color=GREY)
    ys = [40, 110, 180, 250]
    for i in range(3):
        f.cap(220, ys[i], 220, ys[i + 1], ["", "", ""][i])
        f.text(250, (ys[i] + ys[i + 1]) / 2 + 5, f"C  (V_{{{i + 1}}})", "start", 14, bold=True)
    for i in range(1, 4):
        f.dot(220, ys[i]); f.cap(60, ys[i], 220, ys[i])
        f.text(140, ys[i] - 18, "mC", size=13, color=RED, bold=True)
    f.wire((220, 20), (220, 40)); f.text(226, 32, "cross-arm", "start", 11, color=GREY)
    f.text(220, ys[3] + 26, "Line conductor", size=12)
    f.text(340, 140, "m = 0.125", size=14, color=RED, bold=True)
    F["l_string"] = f

    f = Fig(300, 250, dx=0)    # cable cross-section
    cx, cy = 150, 115
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="90" fill="#cbd5e1"/><circle cx="{cx}" cy="{cy}" r="82" fill="#fff7d6"/><circle cx="{cx}" cy="{cy}" r="27" fill="#f59e0b"/>')
    f.arrow(cx, cy, cx + 27, cy, w=1.6, head=7); f.text(cx + 12, cy - 34, "d = 3 cm", "middle", 12, bold=True)
    f.arrow(cx, cy, cx - 58, cy + 58, w=1.6, head=7); f.text(cx, 240, "D = 9 cm (sheath inside diameter)", "middle", 12, bold=True)
    f.text(cx, 18, "Core at 66 kV to sheath", size=12, color=BLUE, bold=True)
    F["l_cable"] = f

    f = Fig(480, 230, dx=0)    # homopolar HVDC link
    for x in (60, 420):
        f.el.append(f'<rect x="{x - 30}" y="40" width="60" height="40" rx="5" fill="#eef3ff"/><rect x="{x - 30}" y="140" width="60" height="40" rx="5" fill="#eef3ff"/>')
        f.text(x, 65, "Conv", size=12); f.text(x, 165, "Conv", size=12)
        g = x + (34 if x < 200 else -34)
        f.wire((x, 80), (x, 140)); f.dot(x, 110); f.wire((x, 110), (g, 110)); f.ground(g, 110)
    f.wire((90, 60), (390, 60), color=RED, w=3); f.wire((90, 160), (390, 160), color=RED, w=3)
    f.text(240, 50, "− 500 kV", size=13, color=RED, bold=True); f.text(240, 150, "− 500 kV", size=13, color=RED, bold=True)
    f.text(240, 215, "earth return", size=12, color=GREY)
    F["l_hvdc"] = f

    f = Fig(480, 170, dx=0)    # series compensation
    y = 80
    gen(f, 40, y); f.wire((58, y), (100, y)); bus(f, 100, y - 25, y + 25, "S")
    zb(f, 100, y, 250, y, "X_{L} = 100 Ω", off=(0, -18)); f.cap(250, y, 330, y, "X_{C} = 40 Ω", off=(0, -6)); f.wire((330, y), (380, y))
    bus(f, 380, y - 25, y + 25, "R"); f.text(440, y + 5, "∞ bus", size=13)
    f.text(240, 150, "Before compensation: P_{max} = 300 MW", size=13, color=BLUE)
    F["l_series"] = f

    # =========================================================== CHAPTER 3 · Load flow, faults, stability, control
    f = Fig(420, 260, dx=0)    # 3-bus network
    p = {1: (80, 60), 2: (340, 60), 3: (210, 220)}
    zb(f, *p[1], *p[2], "j0.2", off=(0, -16))
    zb(f, *p[1], *p[3], "j0.125", off=(-46, 0))
    zb(f, *p[2], *p[3], "j0.25", off=(44, 0))
    for k, (x, y) in p.items():
        f.el.append(f'<circle cx="{x}" cy="{y}" r="16" fill="#1d4ed8"/>'); f.text(x, y + 5, str(k), size=14, color="#fff", bold=True)
    f.text(210, 252, "Line impedances in pu", size=12, color=GREY)
    F["f_ybus"] = f

    f = Fig(480, 200, dx=40)    # G - T - fault
    y = 90
    gen(f, 40, y); f.wire((58, y), (100, y)); bus(f, 100, y - 25, y + 25)
    f.wire((100, y), (180, y)); xfmr(f, 200, y); f.wire((220, y), (300, y)); bus(f, 300, y - 25, y + 25, "HV bus")
    fault(f, 330, y - 10); f.wire((300, y), (330, y)); f.text(352, y + 30, "3-phase fault", "start", 13, color=RED, bold=True)
    f.text(40, 150, "G: 30 MVA, 11 kV", size=12); f.text(40, 168, "X″ = 0.15 pu", size=12)
    f.text(200, 150, "T: 30 MVA, 11/33 kV", size=12); f.text(200, 168, "X = 0.1 pu", size=12)
    F["f_sld"] = f

    f = Fig(440, 230, dx=0)    # two generators on a bus
    gen(f, 80, 60); gen(f, 80, 170)
    f.wire((98, 60), (240, 60), (240, 170), (98, 170)); f.wire((240, 115), (300, 115)); bus(f, 300, 80, 150, "Bus")
    fault(f, 330, 100); f.wire((300, 115), (325, 115))
    f.text(110, 40, "G1: 10 MVA, X = 0.1 pu", "start", 12); f.text(110, 200, "G2: 20 MVA, X = 0.15 pu", "start", 12)
    f.text(360, 150, "3-phase", "start", 12, color=RED, bold=True); f.text(360, 166, "fault", "start", 12, color=RED, bold=True)
    F["f_par"] = f

    f = Fig(440, 270, dx=10)   # power-angle curve
    ox, oy = 50, 230; sx, sy = 2.0, 80
    axes(f, ox, oy, 430, 20, "δ (deg)", "P_{e} (pu)")
    poly(f, [(ox + d * sx, oy - 2.0 * math.sin(math.radians(d)) * sy) for d in range(0, 181, 3)])
    f.wire((ox, oy - 1.2 * sy), (ox + 180 * sx, oy - 1.2 * sy), color=RED, dash=True)
    f.text(ox + 160 * sx, oy - 1.2 * sy - 8, "P_{m} = 1.2", "middle", 12, color=RED, bold=True)
    f.text(ox - 6, oy - 2.0 * sy + 4, "2.0", "end", 12); f.wire((ox, oy - 2 * sy), (ox + 90 * sx, oy - 2 * sy), dash=True, color=GREY)
    for d in (90, 180): f.text(ox + d * sx, oy + 18, str(d), size=12)
    d0 = math.degrees(math.asin(0.6)); f.dot(ox + d0 * sx, oy - 1.2 * sy, 5); f.text(ox + d0 * sx, oy - 1.2 * sy - 12, "a", size=14, bold=True)
    F["f_pd"] = f

    f = Fig(450, 270, dx=10)   # equal area criterion
    ox, oy = 50, 230; sx, sy = 2.0, 80
    axes(f, ox, oy, 430, 20, "δ", "P")
    poly(f, [(ox + d * sx, oy - 2.0 * math.sin(math.radians(d)) * sy) for d in range(0, 181, 3)])
    pm = 1.0; d0 = 30; dm = 150; dc = 70
    f.el.append(f'<polygon points="{ox + d0 * sx},{oy} {ox + d0 * sx},{oy - pm * sy} {ox + dc * sx},{oy - pm * sy} {ox + dc * sx},{oy}" fill="#fecaca" stroke="none"/>')
    up = [(ox + d * sx, oy - 2 * math.sin(math.radians(d)) * sy) for d in range(dc, dm + 1, 2)]
    f.el.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in up) + f' {ox + dm * sx},{oy - pm * sy} {ox + dc * sx},{oy - pm * sy}" fill="#bbf7d0" stroke="none"/>')
    poly(f, [(ox + d * sx, oy - 2.0 * math.sin(math.radians(d)) * sy) for d in range(0, 181, 3)])
    f.wire((ox, oy - pm * sy), (ox + 180 * sx, oy - pm * sy), color=RED, dash=True); f.text(ox + 170 * sx, oy - pm * sy - 8, "P_{m}", "middle", 12, color=RED, bold=True)
    f.wire((ox + dc * sx, oy), (ox + dc * sx, oy - 2 * math.sin(math.radians(dc)) * sy), dash=True, color=GREY)
    f.text(ox + 50 * sx, oy - 0.45 * sy, "A_{1}", size=15, bold=True); f.text(ox + 105 * sx, oy - 1.3 * sy, "A_{2}", size=15, bold=True)
    for d, s in ((d0, "δ_{0}"), (dc, "δ_{c}"), (dm, "δ_{max}")): f.text(ox + d * sx, oy + 18, s, size=13)
    f.text(330, 40, "Fault: P_{e} = 0 during fault", size=12, color=GREY)
    F["f_eac"] = f

    f = Fig(500, 190, dx=0)    # generator - two parallel lines - infinite bus
    y = 90
    gen(f, 40, y); f.wire((58, y), (80, y)); zb(f, 80, y, 170, y, "j0.2", off=(0, -16)); bus(f, 170, y - 40, y + 40)
    zb(f, 170, y - 30, 380, y - 30, "j0.4", off=(0, -16)); zb(f, 170, y + 30, 380, y + 30, "j0.4", off=(0, 30))
    bus(f, 380, y - 40, y + 40); f.text(430, y + 5, "∞ bus", size=13); f.text(430, y + 24, "V = 1.0", size=12)
    f.text(40, 140, "E′ = 1.1 pu", size=13, color=BLUE, bold=True); f.text(40, 158, "X′_{d}", size=12)
    F["f_2line"] = f

    f = Fig(460, 260, dx=10)   # droop characteristics
    ox, oy = 60, 220
    axes(f, ox, oy, 440, 20, "Output (MW)", "f (Hz)")
    f.wire((ox, 50), (ox + 340, 120), color=BLUE, w=3); f.wire((ox, 50), (ox + 250, 140), color=GREEN, w=3)
    f.text(ox - 6, 54, "50", "end", 12)
    f.text(ox + 20, 186, "G1: 300 MW, R = 5 %", "start", 12, color=BLUE, bold=True); f.text(ox + 20, 206, "G2: 200 MW, R = 4 %", "start", 12, color=GREEN, bold=True)
    f.text(250, 40, "Both share a load increase of 60 MW", size=12, color=GREY)
    F["f_droop"] = f

    # =========================================================== CHAPTER 4 · Transients, protection, breakers, distribution
    f = Fig(480, 170, dx=0)    # cable-overhead junction
    y = 80
    f.wire((30, y), (230, y), color="#7c3aed", w=5); f.wire((230, y), (450, y), w=3); f.dot(230, y, 6)
    f.text(130, y - 18, "Cable, Z = 50 Ω", size=13, bold=True, color="#7c3aed"); f.text(340, y - 18, "Overhead line, Z = 450 Ω", size=13, bold=True)
    f.path("M60,140 l30,-30 l30,30", color=RED, w=2.4); f.arrow(130, 125, 190, 125, color=RED); f.text(120, 160, "200 kV surge", size=13, color=RED, bold=True)
    F["t_junc"] = f

    f = Fig(440, 190, dx=0)    # line terminated in R
    f.wire((30, 60), (300, 60), w=3); f.wire((30, 150), (300, 150), w=3)
    f.res(300, 60, 300, 150, "R = 1200 Ω", off=(4, 0))
    f.text(160, 48, "Z_{c} = 400 Ω", size=14, bold=True, color=BLUE)
    f.arrow(80, 105, 180, 105, color=RED); f.text(130, 96, "incident wave", size=12, color=RED)
    F["t_term"] = f

    f = Fig(440, 260, dx=10)   # IDMT curve
    ox, oy = 60, 220
    axes(f, ox, oy, 430, 20, "PSM", "t (s) at TMS = 1")
    pts = [(2, 10), (4, 5), (6, 4), (10, 3), (16, 2.6), (20, 2.4)]
    xs = lambda p: ox + p * 17; ys = lambda t: oy - t * 18
    poly(f, [(xs(p), ys(t)) for p, t in pts])
    for p, t in pts:
        f.dot(xs(p), ys(t), 3); f.text(xs(p), oy + 18, str(p), size=12)
    for t in (3, 5, 10): f.text(ox - 6, ys(t) + 4, str(t), "end", 12); f.wire((ox, ys(t)), (xs(20), ys(t)), dash=True, color="#cbd5e1")
    f.text(300, 60, "IDMT relay characteristic", size=13, color=BLUE)
    F["t_idmt"] = f

    f = Fig(420, 300, dx=0)    # R-X characteristics
    cx, cy = 200, 170
    f.arrow(20, cy, 400, cy); f.arrow(cx, 290, cx, 20); f.text(398, cy + 18, "R", "end", 14); f.text(cx + 8, 30, "X", "start", 14)
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="70" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    f.el.append(f'<circle cx="{cx + 35}" cy="{cy - 60}" r="69.5" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    f.wire((30, cy - 120), (390, cy - 120), color=RED, w=3)
    f.text(cx - 80, cy + 80, "A", size=16, bold=True, color=BLUE); f.text(cx + 105, cy - 105, "B", size=16, bold=True, color=GREEN)
    f.text(40, cy - 128, "C", size=16, bold=True, color=RED)
    F["t_rx"] = f

    f = Fig(480, 230, dx=0)    # DC distributor fed at one end
    y = 70
    f.wire((40, y), (430, y), w=4); f.term(40, y); f.text(40, y - 16, "A: 230 V", size=13, bold=True)
    for x, i in ((170, 40), (300, 30), (430, 20)):
        f.dot(x, y, 5); f.arrow(x, y, x, y + 50, color=RED); f.text(x, y + 68, f"{i} A", size=13, color=RED, bold=True)
    for x1, x2 in ((40, 170), (170, 300), (300, 430)): f.text((x1 + x2) / 2, y - 12, "150 m", size=12)
    f.text(240, 190, "Loop resistance = 0.3 Ω per km", size=13, color=BLUE)
    F["t_dc1"] = f

    f = Fig(480, 220, dx=0)    # distributor fed at both ends
    y = 70
    f.wire((40, y), (440, y), w=4); f.term(40, y); f.term(440, y)
    f.text(40, y - 16, "A: 220 V", size=13, bold=True); f.text(440, y - 16, "B: 220 V", size=13, bold=True)
    for x, i in ((140, 60), (340, 80)):
        f.dot(x, y, 5); f.arrow(x, y, x, y + 50, color=RED); f.text(x, y + 68, f"{i} A", size=13, color=RED, bold=True)
    for x1, x2, s in ((40, 140, "100 m"), (140, 340, "200 m"), (340, 440, "100 m")): f.text((x1 + x2) / 2, y - 12 if s != "200 m" else y - 12, s, size=12)
    f.text(240, 190, "Loop resistance = 0.2 Ω per km", size=13, color=BLUE)
    F["t_dc2"] = f

    f = Fig(470, 280, dx=0)    # 3-phase 4-wire unbalanced currents phasor
    cx, cy = 200, 130
    for ang, mag, lab, col in ((0, 30, "I_{R} = 30∠0° A", RED), (-120, 20, "I_{Y} = 20∠−120° A", "#ca8a04"), (120, 20, "I_{B} = 20∠120° A", BLUE)):
        a = math.radians(ang); x2, y2 = cx + mag * 4 * math.cos(a), cy - mag * 4 * math.sin(a)
        f.arrow(cx, cy, x2, y2, color=col, w=3); f.text(x2 + (10 if ang == 0 else 0), y2 + (5 if ang == 0 else (-8 if ang > 0 else 22)), lab, "start" if ang == 0 else "middle", 13, color=col, bold=True)
    f.text(200, 272, "3-phase 4-wire star-connected load", size=12, color=GREY)
    F["t_neutral"] = f

    f = Fig(440, 200, dx=20)   # CB recovery circuit
    T, B = 50, 170
    acsrc(f, 40, T, B, "v"); f.ind(40, T, 200, T, "L = 4 mH"); f.wire((200, T), (390, T))
    f.dot(250, T); f.cap(250, T, 250, B, "C = 0.01 μF"); f.wire((390, T), (390, 80)); f.switch(390, 80, 390, 140, "CB"); f.wire((390, 140), (390, B))
    f.wire((40, B), (390, B)); f.dot(250, B)
    F["t_cb"] = f
    return F
