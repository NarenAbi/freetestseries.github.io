# Figures for the Control Systems chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 22, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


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



def blk(f, x, y, w, h, s, size=15):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#eef3ff"/>')
    f.text(x + w / 2, y + h / 2 + 5, s, size=size, bold=True)


def sumj(f, x, y, signs=("+", "−"), r=13):
    """Summing junction; signs = (left input sign, bottom input sign)."""
    f.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>')
    f.wire((x - 9, y - 9), (x + 9, y + 9), w=1.4); f.wire((x - 9, y + 9), (x + 9, y - 9), w=1.4)
    f.text(x - r - 8, y - 6, signs[0], size=14, bold=True)
    if signs[1]: f.text(x + 6, y + r + 16, signs[1], "start", 15, bold=True, color=RED)


def node(f, x, y, s=None, below=False):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>')
    if s: f.text(x, y + (24 if below else -12), s, size=13, bold=True)


def br(f, x1, y1, x2, y2, label, h=0, color=INK, lab_off=0):
    """SFG branch from (x1,y1) to (x2,y2); h>0 bends upward, h<0 downward. Arrow at middle."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    cx, cy = mx, my - 2 * h
    f.path(f"M{x1},{y1} Q{cx},{cy} {x2},{y2}", color=color)
    px, py = (x1 + 2 * cx + x2) / 4, (y1 + 2 * cy + y2) / 4   # bezier midpoint
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = px + 6 * math.cos(a), py + 6 * math.sin(a)
    p1 = (hx - 11 * math.cos(a - 0.45), hy - 11 * math.sin(a - 0.45)); p2 = (hx - 11 * math.cos(a + 0.45), hy - 11 * math.sin(a + 0.45))
    f.el.append(f'<polygon points="{hx:.1f},{hy:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}" stroke="{color}"/>')
    f.text(px, py + (-10 if h >= 0 else 20) + lab_off, label, size=13, color=BLUE if color == INK else color, bold=True)


def figs():
    F = {}
    # =========================================================== CHAPTER 1 · Modelling, block diagrams, SFG
    f = Fig(640, 200, dx=0)    # block diagram with inner loop
    y = 70
    f.text(14, y + 5, "R(s)", "start", 14, bold=True); f.arrow(50, y, 82, y); sumj(f, 95, y)
    f.arrow(108, y, 150, y); blk(f, 150, y - 22, 80, 44, "1/(s + 1)"); f.arrow(230, y, 270, y); sumj(f, 283, y)
    f.arrow(296, y, 340, y); blk(f, 340, y - 22, 80, 44, "1/(s + 3)"); f.wire((420, y), (530, y)); f.arrow(530, y, 570, y); f.text(575, y + 5, "C(s)", "start", 14, bold=True)
    f.dot(450, y); f.wire((450, y), (450, 120)); f.arrow(450, 120, 400, 120); blk(f, 340, 102, 60, 36, "2"); f.wire((340, 120), (283, 120)); f.arrow(283, 120, 283, y + 13)
    f.dot(500, y); f.wire((500, y), (500, 170), (95, 170)); f.arrow(95, 170, 95, y + 13)
    F["c_bd1"] = f

    f = Fig(620, 210, dx=0)    # symbolic block diagram G1, G2, H1, H2
    y = 70
    f.text(14, y + 5, "R", "start", 15, bold=True); f.arrow(36, y, 82, y); sumj(f, 95, y)
    f.arrow(108, y, 150, y); blk(f, 150, y - 22, 70, 44, "G_{1}"); f.arrow(220, y, 262, y); sumj(f, 275, y)
    f.arrow(288, y, 330, y); blk(f, 330, y - 22, 70, 44, "G_{2}"); f.wire((400, y), (540, y)); f.arrow(540, y, 580, y); f.text(586, y + 5, "C", "start", 15, bold=True)
    f.dot(440, y); f.wire((440, y), (440, 122)); f.arrow(440, 122, 400, 122); blk(f, 330, 104, 70, 36, "H_{2}"); f.wire((330, 122), (275, 122)); f.arrow(275, 122, 275, y + 13)
    f.dot(500, y); f.wire((500, y), (500, 180)); f.arrow(500, 180, 330, 180); blk(f, 260, 162, 70, 36, "H_{1}"); f.wire((260, 180), (95, 180)); f.arrow(95, 180, 95, y + 13)
    F["c_bd2"] = f

    f = Fig(600, 200, dx=0)    # SFG numeric with two non-touching loops
    y = 110; xs = [40, 150, 270, 390, 510]
    for i, x in enumerate(xs): node(f, x, y, f"x_{{{i + 1}}}", below=True)
    for (a, b, g) in ((0, 1, "1"), (1, 2, "2"), (2, 3, "3"), (3, 4, "1")): br(f, xs[a], y, xs[b], y, g)
    br(f, xs[2], y, xs[1], y, "−1", h=-36, color=RED)
    br(f, xs[4], y, xs[3], y, "−0.5", h=-36, color=RED)
    f.text(40, 40, "Input x_{1}", "start", 13); f.text(560, 40, "Output x_{5}", "end", 13)
    F["c_sfg1"] = f

    f = Fig(600, 220, dx=0)    # SFG symbolic: count loops
    y = 120; xs = [40, 140, 240, 340, 440, 540]
    for i, x in enumerate(xs): node(f, x, y, ["R", "", "", "", "", "C"][i], below=True)
    for a, b, g in ((0, 1, "1"), (1, 2, "G_{1}"), (2, 3, "G_{2}"), (3, 4, "G_{3}"), (4, 5, "1")): br(f, xs[a], y, xs[b], y, g)
    br(f, xs[2], y, xs[1], y, "−H_{1}", h=-34, color=RED)
    br(f, xs[4], y, xs[3], y, "−H_{2}", h=-34, color=RED)
    br(f, xs[4], y, xs[1], y, "−H_{3}", h=-80, color=RED, lab_off=0)
    F["c_sfg2"] = f

    f = Fig(460, 220, dx=0)    # spring-mass-damper
    f.wire((40, 30), (40, 190), w=5, color=GREY)
    f.path("M40,70 l20,0 l8,-12 l12,24 l12,-24 l12,24 l12,-24 l8,12 l20,0", color=INK); f.text(100, 50, "K", size=15, bold=True)
    f.wire((40, 150), (90, 150)); f.el.append('<rect x="90" y="136" width="34" height="28" fill="none"/>'); f.wire((104, 150), (170, 150)); f.wire((124, 140), (124, 160), w=2); f.text(105, 186, "B", size=15, bold=True)
    f.el.append('<rect x="170" y="45" width="100" height="130" rx="6" fill="#eef3ff"/>'); f.text(220, 116, "M", size=20, bold=True)
    f.arrow(270, 110, 340, 110, color=RED, w=2.4); f.text(350, 115, "F(t)", "start", 15, color=RED, bold=True)
    f.arrow(220, 30, 280, 30, color=BLUE); f.text(290, 35, "x(t)", "start", 14, color=BLUE, bold=True)
    F["c_mech"] = f

    f = Fig(460, 200, dx=20)   # RL network
    T, B = 50, 160
    f.term(30, T); f.term(30, B); f.text(18, 110, "V_{i}", "end", 15, bold=True)
    f.ind(30, T, 230, T, "L = 0.5 H"); f.wire((230, T), (380, T)); f.res(280, T, 280, B, "R = 50 Ω")
    f.wire((30, B), (380, B)); f.term(380, T); f.term(380, B); f.text(396, 110, "V_{o}", "start", 15, bold=True); f.dot(280, T); f.dot(280, B)
    F["c_rl"] = f

    f = Fig(500, 200, dx=20)   # RLC network
    T, B = 50, 160
    f.term(30, T); f.term(30, B); f.text(18, 110, "V_{i}", "end", 15, bold=True)
    f.res(30, T, 140, T, "R = 2 Ω"); f.ind(140, T, 260, T, "L = 0.5 H"); f.wire((260, T), (420, T))
    f.cap(300, T, 300, B, "C = 0.25 F"); f.wire((30, B), (420, B)); f.term(420, T); f.term(420, B); f.text(436, 110, "V_{c}", "start", 15, bold=True); f.dot(300, T); f.dot(300, B)
    F["c_rlc"] = f

    f = Fig(440, 210, dx=0)    # gear train
    f.el.append('<circle cx="120" cy="80" r="34" fill="#fde68a"/><circle cx="120" cy="150" r="0"/>')
    f.el.append('<circle cx="120" cy="160" r="46" fill="#bfdbfe"/>')
    f.el.append('<circle cx="120" cy="80" r="34" fill="#fde68a"/>')
    f.wire((20, 80), (86, 80), w=4); f.wire((166, 160), (320, 160), w=4)
    f.el.append('<rect x="320" y="130" width="60" height="60" rx="6" fill="#e9fbf5"/>'); f.text(350, 165, "Load", size=13, bold=True)
    f.text(190, 60, "Motor side: J_{1} = 0.2 kg·m², N_{1} = 25", "start", 13)
    f.text(190, 120, "Load side: J_{2} = 6.4 kg·m², N_{2} = 100", "start", 13)
    f.text(20, 70, "Motor", "start", 12, color=GREY)
    F["c_gear"] = f

    # =========================================================== CHAPTER 2 · Time response
    f = Fig(460, 270, dx=10)   # second-order step response
    ox, oy, sx, sy = 50, 230, 260, 140
    axes(f, ox, oy, 450, 20, "t (s)", "c(t)")
    z, wn = 0.3, 10; wd = wn * math.sqrt(1 - z * z); ph = math.acos(z)
    pts = [(t, 1 - math.exp(-z * wn * t) / math.sqrt(1 - z * z) * math.sin(wd * t + ph)) for t in [i * 0.01 for i in range(0, 151)]]
    poly(f, [(ox + t * sx, oy - c * sy) for t, c in pts])
    f.wire((ox, oy - sy), (ox + 1.5 * sx, oy - sy), dash=True, color=GREY); f.text(ox - 6, oy - sy + 4, "1.0", "end", 12)
    tp = math.pi / wd; f.dot(ox + tp * sx, oy - 1.372 * sy, 4.5)
    f.wire((ox, oy - 1.372 * sy), (ox + tp * sx, oy - 1.372 * sy), dash=True, color=RED); f.wire((ox + tp * sx, oy - 1.372 * sy), (ox + tp * sx, oy), dash=True, color=RED)
    f.text(ox - 6, oy - 1.372 * sy + 4, "1.37", "end", 12, color=RED, bold=True); f.text(ox + tp * sx, oy + 18, "0.33", size=12, color=RED, bold=True)
    F["d_step"] = f

    f = Fig(380, 300, dx=0)    # s-plane poles
    cx, cy, k = 250, 150, 32
    f.arrow(20, cy, 360, cy); f.arrow(cx, 290, cx, 10); f.text(356, cy + 18, "σ", "end", 15); f.text(cx + 8, 22, "jω", "start", 15)
    for yv in (3, -3):
        x, y = cx - 1 * k, cy - yv * k
        f.path(f"M{x - 8},{y - 8} L{x + 8},{y + 8} M{x - 8},{y + 8} L{x + 8},{y - 8}", color=RED, w=3)
        f.text(x - 14, y + 5, f"−1 {'+' if yv > 0 else '−'} j3", "end", 13, color=RED, bold=True)
    for t in (-1,): f.text(cx + t * k, cy + 18, str(t), size=12)
    f.text(120, 280, "Closed-loop poles (×)", size=12, color=GREY)
    F["d_splane"] = f

    f = Fig(440, 260, dx=10)   # first-order step response
    ox, oy, sx, sy = 50, 220, 600, 36
    axes(f, ox, oy, 430, 20, "t (s)", "c(t)")
    poly(f, [(ox + t * sx, oy - 5 * (1 - math.exp(-t / 0.2)) * sy) for t in [i * 0.005 for i in range(0, 121)]])
    f.wire((ox, oy - 5 * sy), (ox + 0.6 * sx, oy - 5 * sy), dash=True, color=GREY); f.text(ox - 6, oy - 5 * sy + 4, "5", "end", 12)
    f.wire((ox, oy - 3.16 * sy), (ox + 0.2 * sx, oy - 3.16 * sy), dash=True, color=RED); f.wire((ox + 0.2 * sx, oy - 3.16 * sy), (ox + 0.2 * sx, oy), dash=True, color=RED)
    f.text(ox - 6, oy - 3.16 * sy + 4, "3.16", "end", 12, color=RED, bold=True); f.text(ox + 0.2 * sx, oy + 18, "0.2", size=12, color=RED, bold=True)
    f.text(300, 120, "Unit-step response", size=13, color=BLUE)
    F["d_first"] = f

    f = Fig(440, 270, dx=10)   # ramp response with steady lag
    ox, oy, s = 60, 230, 60
    axes(f, ox, oy, 430, 20, "t (s)", "")
    poly(f, [(ox, oy), (ox + 3.3 * s, oy - 3.3 * s)], color=GREY, dash=True)
    poly(f, [(ox + t * s, oy - (t - 0.25 + 0.25 * math.exp(-t / 0.25)) * s) for t in [i * 0.05 for i in range(0, 72)]], color=BLUE)
    f.text(ox + 3.3 * s + 4, oy - 3.3 * s, "r(t) = t", "start", 13, color=GREY, bold=True)
    f.text(ox + 3.4 * s, oy - 2.9 * s + 18, "c(t)", "start", 13, color=BLUE, bold=True)
    x0 = ox + 3 * s
    f.arrow(x0, oy - 3 * s - 30, x0, oy - 3 * s - 2, color=RED, head=7); f.arrow(x0, oy - 2.75 * s + 30, x0, oy - 2.75 * s + 2, color=RED, head=7)
    f.text(x0 - 14, oy - 2.85 * s + 5, "e_{ss} = 0.25", "end", 13, color=RED, bold=True)
    F["d_ramp"] = f

    f = Fig(440, 270, dx=10)   # four response curves
    ox, oy, sx, sy = 50, 230, 300, 90
    axes(f, ox, oy, 430, 20, "t", "c(t)")
    T = [i * 0.02 for i in range(0, 61)]
    def u(z, t, wn=6):
        if z == 0: return 1 - math.cos(wn * t)
        if z < 1: wd = wn * math.sqrt(1 - z * z); return 1 - math.exp(-z * wn * t) * (math.cos(wd * t) + z / math.sqrt(1 - z * z) * math.sin(wd * t))
        if z == 1: return 1 - (1 + wn * t) * math.exp(-wn * t)
        a = wn * (z - math.sqrt(z * z - 1)); b = wn * (z + math.sqrt(z * z - 1)); return 1 - (b * math.exp(-a * t) - a * math.exp(-b * t)) / (b - a)
    for z, col, lab, tx, dy in ((0, RED, "P", 0.52, -8), (0.3, BLUE, "Q", 0.33, -10), (1, GREEN, "R", 0.75, -12), (3, "#7c3aed", "S", 0.9, 22)):
        poly(f, [(ox + t * sx, oy - u(z, t) * sy) for t in T], color=col, w=2.6)
        f.text(ox + tx * sx, oy - u(z, tx) * sy + dy, lab, "middle", 15, color=col, bold=True)
    f.wire((ox, oy - sy), (ox + 1.2 * sx, oy - sy), dash=True, color=GREY)
    F["d_curves"] = f

    f = Fig(620, 200, dx=0)    # velocity (tacho) feedback
    y = 70
    f.text(14, y + 5, "R", "start", 15, bold=True); f.arrow(36, y, 82, y); sumj(f, 95, y)
    f.arrow(108, y, 150, y); sumj(f, 163, y); f.arrow(176, y, 220, y); blk(f, 220, y - 22, 110, 44, "10/(s(s + 1))", 14)
    f.wire((330, y), (540, y)); f.arrow(540, y, 580, y); f.text(586, y + 5, "C", "start", 15, bold=True)
    f.dot(420, y); f.wire((420, y), (420, 122)); f.arrow(420, 122, 330, 122); blk(f, 260, 104, 70, 36, "K_{t} s"); f.wire((260, 122), (163, 122)); f.arrow(163, 122, 163, y + 13)
    f.dot(480, y); f.wire((480, y), (480, 175), (95, 175)); f.arrow(95, 175, 95, y + 13)
    F["d_tacho"] = f

    # =========================================================== CHAPTER 3 · Stability, root locus, frequency response
    f = Fig(480, 160, dx=0)    # pole-zero map on real axis
    cy, k, cx = 80, 50, 420
    f.arrow(20, cy, 470, cy); f.text(466, cy + 22, "σ", "end", 15)
    for v in (0, -2, -6):
        x = cx + v * k; f.path(f"M{x - 8},{cy - 8} L{x + 8},{cy + 8} M{x - 8},{cy + 8} L{x + 8},{cy - 8}", color=RED, w=3)
    x = cx - 4 * k; f.el.append(f'<circle cx="{x}" cy="{cy}" r="8" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
    for v in (0, -2, -4, -6): f.text(cx + v * k, cy + 30, str(v), size=13)
    f.text(240, 140, "× open-loop pole    ○ open-loop zero", size=12, color=GREY)
    F["r_pz"] = f

    f = Fig(470, 270, dx=10)   # asymptotic Bode magnitude
    ox, oy = 60, 220
    axes(f, ox, oy, 460, 20, "ω (rad/s, log)", "dB")
    X = lambda w: ox + (math.log10(w) + 1) * 120   # 0.1 .. 100
    Y = lambda d: oy - 66 - d * 3.6
    f.wire((ox, Y(0)), (X(100), Y(0)), dash=True, color=GREY); f.text(ox - 6, Y(0) + 4, "0", "end", 12)
    pts = [(0.2, 20 + 20 * math.log10(1 / 0.2)), (2, 14), (20, 14), (100, 14 - 20 * math.log10(100 / 20))]
    pts[0] = (0.2, 20 - 20 * math.log10(0.2)); pts[1] = (2, 20 - 20 * math.log10(2))
    poly(f, [(X(w), Y(d)) for w, d in pts])
    for w in (1, 2, 20):
        f.wire((X(w), Y(0) + 4), (X(w), Y(0) - 4)); f.text(X(w), oy + 18, str(w), size=12)
        f.wire((X(w), Y(20 - 20 * math.log10(w)) if w <= 2 else Y(14)), (X(w), oy), dash=True, color="#cbd5e1")
    f.dot(X(1), Y(20), 4); f.text(X(1) + 8, Y(20) - 8, "20 dB", "start", 12, color=RED, bold=True)
    f.text(X(0.45) + 8, Y(27), "−20 dB/dec", "start", 12, color=BLUE); f.text(X(5), Y(14) - 8, "0 dB/dec", "middle", 12, color=BLUE)
    f.text(X(45), Y(7) - 12, "−20 dB/dec", "middle", 12, color=BLUE)
    F["r_bode"] = f

    f = Fig(400, 330, dx=0)    # polar plot with unit circle
    cx, cy, R = 230, 150, 110
    f.arrow(20, cy, 390, cy); f.arrow(cx, 320, cx, 10); f.text(386, cy + 18, "Re", "end", 13); f.text(cx + 8, 22, "Im", "start", 13)
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#94a3b8" stroke-dasharray="6 5"/>')
    f.text(cx - R - 4, cy - 6, "−1", "end", 13, bold=True)
    pts = []
    for i in range(0, 200):
        w = 0.3 + i * 0.05
        g = 2.262 / (1j * w * (1 + 1j * w * 0.5) * (1 + 1j * w * 0.1)) * 1
        pts.append((cx + g.real * R, cy - g.imag * R))
    pts = [(x, y) for x, y in pts if 20 < y < 320 and x > 15]
    poly(f, pts)
    a = math.radians(-140); px, py = cx + R * math.cos(a), cy - R * math.sin(a)
    f.wire((cx, cy), (px, py), color=RED); f.dot(px, py, 5)
    f.text(cx - 50, cy + 30, "140°", size=13, color=RED, bold=True)
    f.path(f"M{cx + 30},{cy} A30,30 0 0 1 {cx + 30 * math.cos(a):.1f},{cy - 30 * math.sin(a):.1f}", color=RED)
    f.text(cx + 70, 300, "G(jω)H(jω)", size=13, color=BLUE, bold=True)
    F["r_polar"] = f

    f = Fig(470, 320, dx=10)   # Bode magnitude and phase with margins
    ox = 70; X = lambda w: ox + (math.log10(w) + 1) * 130
    oy1 = 140; Y1 = lambda d: oy1 - 60 - d * 3
    f.arrow(ox, oy1 + 10, ox, 10); f.text(ox + 6, 20, "dB", "start", 12)
    f.wire((ox, Y1(0)), (X(100), Y1(0)), color=GREY); f.text(ox - 6, Y1(0) + 4, "0", "end", 12)
    poly(f, [(X(w), Y1(20 * math.log10(abs(2 / (1j * w * (1 + 1j * w) * (1 + 1j * w / 5)))))) for w in [10 ** (-1 + i * 0.02) for i in range(0, 120)]])
    oy2 = 300; Y2 = lambda p: oy2 - 20 - (p + 270) * 0.6
    f.arrow(ox, oy2, ox, 160); f.text(ox + 6, 170, "phase", "start", 12)
    f.wire((ox, Y2(-180)), (X(100), Y2(-180)), color=GREY); f.text(ox - 6, Y2(-180) + 4, "−180°", "end", 12)
    f.wire((ox, Y2(-90)), (X(100), Y2(-90)), dash=True, color="#e2e8f0"); f.text(ox - 6, Y2(-90) + 4, "−90°", "end", 12)
    ph = lambda w: -90 - math.degrees(math.atan(w)) - math.degrees(math.atan(w / 5))
    poly(f, [(X(w), Y2(ph(w))) for w in [10 ** (-1 + i * 0.02) for i in range(0, 120)]], color=GREEN)
    wpc = math.sqrt(5); gpc = 20 * math.log10(abs(2 / (1j * wpc * (1 + 1j * wpc) * (1 + 1j * wpc / 5))))
    f.wire((X(wpc), Y1(gpc)), (X(wpc), Y2(-180)), dash=True, color=RED); f.dot(X(wpc), Y1(gpc), 4); f.dot(X(wpc), Y2(-180), 4)
    f.text(X(wpc) + 8, Y1(gpc) + 14, f"−{abs(gpc):.1f} dB", "start", 12, color=RED, bold=True)
    f.text(X(wpc) + 8, Y2(-180) + 16, "ω = 2.24 rad/s", "start", 12, color=RED)
    F["r_gm"] = f

    # =========================================================== CHAPTER 4 · Compensators, state space, sampled data
    f = Fig(500, 230, dx=20)   # lead network
    T, B = 60, 180
    f.term(30, T); f.term(30, B); f.text(18, 125, "V_{i}", "end", 15, bold=True)
    f.wire((30, T), (90, T)); f.wire((90, T), (90, 30)); f.wire((90, T), (90, 90))
    f.res(90, 30, 250, 30, "R_{1} = 10 kΩ"); f.cap(90, 90, 250, 90, "C = 10 μF", off=(0, 36))
    f.wire((250, 30), (250, 90)); f.wire((250, T), (330, T)); f.dot(250, T); f.dot(90, T)
    f.res(300, T, 300, B, "R_{2} = 10 kΩ"); f.dot(300, T); f.dot(300, B)
    f.wire((30, B), (420, B)); f.wire((330, T), (420, T)); f.term(420, T); f.term(420, B); f.text(436, 125, "V_{o}", "start", 15, bold=True)
    F["k_lead"] = f

    f = Fig(470, 240, dx=10)   # op-amp PD controller
    f.text(14, 125, "V_{i}", "start", 15, bold=True); f.term(46, 120)
    f.wire((46, 120), (80, 120)); f.wire((80, 120), (80, 90)); f.wire((80, 120), (80, 150))
    f.res(80, 90, 200, 90, "R_{1} = 10 kΩ"); f.cap(80, 150, 200, 150, "C_{1} = 1 μF", off=(0, 40))
    f.wire((200, 90), (200, 150)); f.wire((200, 120), (270, 120)); f.dot(200, 120)
    f.opamp(300, 132); f.wire((270, 144), (270, 200)); f.ground(270, 200)
    f.wire((236, 120), (236, 40)); f.res(236, 40, 360, 40, "R_{2} = 100 kΩ"); f.wire((360, 40), (360, 132)); f.dot(236, 120)
    f.wire((360, 132), (420, 132)); f.term(420, 132); f.text(434, 137, "V_{o}", "start", 15, bold=True)
    F["k_pd"] = f

    f = Fig(340, 320, dx=0)    # z-plane
    cx, cy, R = 170, 160, 110
    f.arrow(20, cy, 330, cy); f.arrow(cx, 310, cx, 10); f.text(326, cy + 18, "Re z", "end", 13); f.text(cx + 8, 22, "Im z", "start", 13)
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    f.text(cx + R + 4, cy + 18, "1", "start", 13)
    for yv in (0.5, -0.5):
        x, y = cx + 0.5 * R, cy - yv * R
        f.path(f"M{x - 8},{y - 8} L{x + 8},{y + 8} M{x - 8},{y + 8} L{x + 8},{y - 8}", color=RED, w=3)
        f.text(x - 4, y + (-16 if yv > 0 else 28), f"0.5 {'+' if yv > 0 else '−'} j0.5", "middle", 13, color=RED, bold=True)
    f.text(170, 300, "Closed-loop poles (×), unit circle", size=12, color=GREY)
    F["k_z"] = f
    return F
