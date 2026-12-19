# Figures for the Power Electronics & Drives chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 22, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}" fill="none"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def fillpoly(f, pts, color="#bfdbfe"):
    f.el.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{color}" stroke="none"/>')


def acsrc(f, x, y1, y2, label=None):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 18)); f.wire((x, m + 18), (x, y2))
    f.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
    f.path(f"M{x - 10},{m} q5,-10 10,0 t10,0")
    if label: f.text(x - 26, m + 5, label, "end", 14)


def swbox(f, x1, y1, x2, y2, lab=None, lab_at=None):
    f._seg(x1, y1, x2, y2, '<rect x="0" y="-12" width="30" height="24" rx="4" fill="#eef3ff"/>', 30)
    if lab:
        mx, my = lab_at if lab_at else ((x1 + x2) / 2, (y1 + y2) / 2 + 5)
        f.text(mx, my, lab, size=14, bold=True)


def scr(f, x1, y, x2, lab="T", rev=False, gate_up=False):
    if rev: f.diode(x2, y, x1, y)
    else: f.diode(x1, y, x2, y)
    m = (x1 + x2) / 2
    gx = m + 9 if not rev else m - 9
    s = -1 if gate_up else 1
    f.wire((gx, y + 9 * s), (gx + (12 if not rev else -12), y + 24 * s))
    f.text(gx + (18 if not rev else -18), y + 30 * s + (4 if s > 0 else 0), "G", size=12)
    if lab: f.text(m, y - 16 if not gate_up else y + 30, lab, size=14, bold=True)


def vscr(f, x, y1, y2, lab="T"):
    """Vertical thyristor, anode at top y1."""
    f.diode(x, y1, x, y2)
    m = (y1 + y2) / 2
    f.wire((x - 9, m + 9), (x - 24, m + 20)); f.text(x - 30, m + 30, "G", size=12)
    if lab: f.text(x + 16, m + 5, lab, "start", 14, bold=True)


def box(f, x, y, w, h, s, fill="#eef3ff", size=14):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
    lines = s.split("\n")
    for i, ln in enumerate(lines):
        f.text(x + w / 2, y + h / 2 + 5 + (i - (len(lines) - 1) / 2) * 17, ln, size=size, bold=True)


def figs():
    F = {}
    # ===================================================== Chapter 1 – devices
    # SCR with RL load: latching current
    f = Fig(480, 220, dx=30)
    f.batt(50, 50, 190, "200 V")
    f.wire((50, 50), (100, 50)); scr(f, 100, 50, 180, "T"); f.wire((180, 50), (230, 50))
    f.res(230, 50, 330, 50, "R = 20 Ω"); f.wire((330, 50), (380, 50))
    f.ind(380, 50, 380, 190, "L = 0.5 H"); f.wire((380, 190), (50, 190))
    f.text(220, 214, "Latching current I_{L} = 50 mA", size=13)
    F["p_latch"] = f

    # two SCRs in series with static sharing resistors
    f = Fig(440, 300, dx=40)
    f.wire((120, 30), (120, 60)); f.wire((120, 60), (60, 60)); f.wire((120, 60), (200, 60))
    vscr(f, 60, 60, 140, "T_{1}"); f.res(200, 60, 200, 140, "R")
    f.wire((60, 140), (200, 140)); f.dot(120, 140); f.dot(120, 60)
    vscr(f, 60, 140, 220, "T_{2}"); f.res(200, 140, 200, 220, "R")
    f.wire((60, 220), (200, 220)); f.wire((120, 220), (120, 250)); f.dot(120, 220)
    f.text(120, 24, "+", size=16, bold=True); f.text(120, 270, "−", size=18, bold=True)
    f.text(270, 110, "String voltage 1500 V", "start", 13)
    f.text(270, 134, "V_{BM} of each SCR = 800 V", "start", 13)
    f.text(270, 158, "Leakage currents differ", "start", 13)
    f.text(270, 178, "by ΔI_{b} = 4 mA", "start", 13)
    F["p_series"] = f

    # MOSFET drain current waveform
    f = Fig(500, 210, dx=10)
    ox, oy = 50, 170
    axes(f, ox, oy, 480, 20, "t (μs)", "i_{D} (A)")
    sx = 3.6
    pts = []
    for k in range(2):
        t0 = 50 * k
        pts += [(ox + t0 * sx, oy), (ox + t0 * sx, oy - 110), (ox + (t0 + 20) * sx, oy - 110), (ox + (t0 + 20) * sx, oy)]
    pts.append((ox + 115 * sx, oy)); poly(f, pts)
    f.text(ox - 8, oy - 106, "15", "end", 12)
    for t in (20, 50, 70, 100): f.text(ox + t * sx, oy + 18, str(t), size=12)
    f.text(330, 40, "R_{DS(on)} = 0.1 Ω", "start", 13)
    F["p_mosw"] = f

    # reverse recovery
    f = Fig(500, 260, dx=10)
    ox, oy = 50, 110
    f.arrow(ox - 6, oy, 480, oy); f.arrow(ox, 240, ox, 20)
    f.text(476, oy + 22, "t", "end", 13); f.text(ox + 8, 26, "i_{D}", "start", 13)
    x0, x1, x2 = 130, 270, 340
    poly(f, [(ox, 50), (x0 - 60, 50), (x1, oy + 90), (x2, oy), (470, oy)])
    f.wire((x1, oy + 90), (ox, oy + 90), dash=True, color=RED); f.text(ox - 6, oy + 95, "−30 A", "end", 12, color=RED)
    f.wire((x0 + 30, oy), (x0 + 30, oy + 120), dash=True, color=GREY); f.wire((x2, oy), (x2, oy + 120), dash=True, color=GREY)
    f.arrow(x0 + 30, oy + 112, x2, oy + 112, color=GREY, head=7); f.arrow(x2, oy + 112, x0 + 30, oy + 112, color=GREY, head=7)
    f.text((x0 + 30 + x2) / 2, oy + 130, "t_{rr} = 2.5 μs", size=13, color=GREY)
    f.text(x0 + 70, 58, "di/dt", "start", 13)
    F["p_rr"] = f

    # RC snubber with series inductance
    f = Fig(480, 230, dx=30)
    f.batt(50, 50, 190, "220 V")
    f.wire((50, 50), (70, 50)); f.switch(70, 50, 120, 50, "S")
    f.wire((120, 50), (150, 50)); f.ind(150, 50, 250, 50, None); f.text(200, 32, "L = 10 μH", size=14); f.wire((250, 50), (240, 50)); f.wire((240, 50), (300, 50)); f.dot(300, 50)
    vscr(f, 300, 50, 190, "T")
    f.wire((300, 50), (400, 50)); f.res(400, 50, 400, 120, "R_{s} = 5 Ω"); f.cap(400, 120, 400, 190, "C_{s}")
    f.wire((400, 190), (50, 190)); f.dot(300, 190)
    f.text(240, 222, "Thyristor off; switch S closed at t = 0", size=12)
    F["p_snub"] = f

    # ===================================================== Chapter 2 – AC–DC, AC–AC
    def sine_axes(f, ox, oy, A, W, lab):
        axes(f, ox, oy, ox + W + 30, oy - A - 30, "ωt", lab)
        sx = W / (2 * math.pi)
        f.text(ox + math.pi * sx, oy + 20, "π", size=13); f.text(ox + 2 * math.pi * sx, oy + 20, "2π", size=13)
        return sx

    # half-wave controlled rectifier waveform alpha 30
    f = Fig(520, 270, dx=10)
    ox, oy, A = 50, 130, 95
    sx = sine_axes(f, ox, oy, A, 400, "v_{o}")
    a = math.pi / 6
    poly(f, [(ox + t / 100 * sx, oy - A * math.sin(t / 100)) for t in range(0, 629)], color=GREY, w=1.5, dash=True)
    pts = [(ox + a * sx, oy)] + [(ox + t / 100 * sx, oy - A * math.sin(t / 100)) for t in range(int(a * 100), 315)] + [(ox + math.pi * sx, oy)]
    fillpoly(f, pts); poly(f, pts)
    f.text(ox + a * sx, oy + 20, "α", size=14, color=RED, bold=True)
    f.text(270, 260, "1-phase half-wave, R = 20 Ω, supply 240 V (rms), α = 30°", size=12)
    F["r_hw"] = f

    # full converter in inverting mode alpha 135 (continuous current)
    f = Fig(520, 260, dx=10)
    ox, oy, A = 50, 130, 90
    sx = sine_axes(f, ox, oy, A, 400, "v_{o}")
    a = 3 * math.pi / 4
    poly(f, [(ox + t / 100 * sx, oy - A * math.sin(t / 100)) for t in range(0, 629)], color=GREY, w=1.5, dash=True)
    pts = []
    for i in range(0, 629):
        t = i / 100
        v = math.sin(t) if (a <= t < a + math.pi) else -math.sin(t)
        if t < a: v = -math.sin(t)
        pts.append((ox + t * sx, oy - A * v))
    poly(f, pts)
    f.wire((ox + a * sx, oy - 70), (ox + a * sx, oy + 70), dash=True, color=RED); f.text(ox + a * sx + 6, oy + 66, "α", "start", 14, color=RED, bold=True)
    f.text(270, 246, "1-phase full converter, 230 V (rms), α = 135°, continuous current", size=12)
    F["r_inv"] = f

    # three-phase full converter waveform alpha 30
    f = Fig(520, 250, dx=10)
    ox, oy, A = 50, 200, 160
    axes(f, ox, oy, 500, 20, "ωt", "v_{o}")
    sx = 400 / (2 * math.pi); a = math.pi / 6
    def vline(t, k):
        return math.sqrt(3) * math.sin(t + math.pi / 6 - k * math.pi / 3)
    pts = []
    for i in range(0, 629):
        t = i / 100
        k = math.floor((t - a) / (math.pi / 3))
        pts.append((ox + t * sx, oy - A / math.sqrt(3) * 0.6 * vline(t, k) - 40))
    env = []
    for i in range(0, 629):
        t = i / 100
        env.append((ox + t * sx, oy - 40 - A / math.sqrt(3) * 0.6 * max(vline(t, k) for k in range(-1, 7))))
    poly(f, env, color=GREY, w=1.5, dash=True); poly(f, pts)
    f.text(270, 238, "3-phase full converter, 415 V (line), α = 30°, continuous current", size=12)
    F["r_3full"] = f

    # AC voltage controller output alpha 120
    f = Fig(520, 260, dx=10)
    ox, oy, A = 50, 130, 95
    sx = sine_axes(f, ox, oy, A, 400, "v_{o}")
    a = 2 * math.pi / 3
    poly(f, [(ox + t / 100 * sx, oy - A * math.sin(t / 100)) for t in range(0, 629)], color=GREY, w=1.5, dash=True)
    for st in (0, math.pi):
        pts = [(ox + (st + a) * sx, oy)] + [(ox + t / 100 * sx, oy - A * math.sin(t / 100)) for t in range(int((st + a) * 100), int((st + math.pi) * 100) + 1)] + [(ox + (st + math.pi) * sx, oy)]
        fillpoly(f, pts); poly(f, pts)
    f.text(ox + a * sx, oy + 20, "α", size=14, color=RED, bold=True); f.text(ox + (math.pi + a) * sx, oy - 20, "π + α", size=13, color=RED, bold=True)
    f.text(270, 246, "1-phase AC voltage controller, R load, 240 V (rms), α = 120°", size=12)
    F["r_acvc"] = f

    # integral cycle control
    f = Fig(520, 220, dx=10)
    ox, oy, A = 40, 110, 70
    axes(f, ox, oy, 500, 20, "t", "v_{o}")
    W = 440 / 5
    for c in range(5):
        on = c < 3
        pts = [(ox + c * W + i * W / 60, oy - A * math.sin(2 * math.pi * i / 60) * (1 if on else 0)) for i in range(61)]
        poly(f, pts, color=BLUE if on else GREY, w=3 if on else 2)
    f.text(ox + 1.5 * W, 198, "ON: 3 cycles", size=13, color=BLUE, bold=True); f.text(ox + 4 * W, 198, "OFF: 2 cycles", size=13, color=GREY, bold=True)
    f.text(270, 30, "200 V (rms) supply, R = 20 Ω", size=12)
    F["r_icc"] = f

    # semi-converter waveform alpha 90 highly inductive load
    f = Fig(520, 250, dx=10)
    ox, oy, A = 50, 160, 110
    sx = sine_axes(f, ox, oy, A, 400, "v_{o}")
    a = math.pi / 2
    for st in (0, math.pi):
        pts = [(ox + (st + a) * sx, oy)] + [(ox + t / 100 * sx, oy - A * abs(math.sin(t / 100))) for t in range(int((st + a) * 100), int((st + math.pi) * 100) + 1)] + [(ox + (st + math.pi) * sx, oy)]
        fillpoly(f, pts)
    pts = []
    for i in range(0, 629):
        t = i / 100; ph = t % math.pi
        pts.append((ox + t * sx, oy - (A * abs(math.sin(t)) if ph >= a else 0)))
    poly(f, pts)
    f.text(ox + a * sx, oy + 20, "α", size=14, color=RED, bold=True)
    f.text(270, 236, "1-phase semi-converter, 220 V (rms), α = 90°, highly inductive load", size=12)
    F["r_semi"] = f

    # ===================================================== Chapter 3 – DC–DC, inverters, UPS
    # buck with values
    f = Fig(520, 230, dx=40)
    f.batt(40, 50, 180, "30 V")
    f.wire((40, 50), (90, 50)); swbox(f, 90, 50, 170, 50, "S", (130, 32)); f.wire((170, 50), (210, 50)); f.dot(210, 50)
    f.diode(210, 180, 210, 50); f.text(228, 120, "D", "start", 14)
    f.ind(210, 50, 330, 50, "L = 150 μH"); f.wire((330, 50), (450, 50))
    f.cap(370, 50, 370, 180, None); f.text(352, 120, "C = 50 μF", "end", 13); f.res(450, 50, 450, 180, None); f.text(468, 120, "R", "start", 14)
    f.wire((450, 180), (40, 180)); f.dot(370, 50); f.dot(370, 180)
    f.text(260, 218, "f_{s} = 40 kHz, D = 0.4, continuous conduction", size=13)
    F["d_buck"] = f

    # boost inductor current waveform
    f = Fig(520, 240, dx=10)
    ox, oy = 50, 200
    axes(f, ox, oy, 500, 20, "t (μs)", "i_{L} (A)")
    sx = 4; lo, hi = oy - 80, oy - 130
    pts = []
    for k in range(2):
        t0 = 50 * k
        pts += [(ox + t0 * sx, lo), (ox + (t0 + 30) * sx, hi)]
    pts.append((ox + 100 * sx, lo)); poly(f, pts)
    f.wire((ox, lo), (ox + 100 * sx, lo), dash=True, color=GREY); f.wire((ox, hi), (ox + 30 * sx, hi), dash=True, color=GREY)
    f.text(ox - 8, lo + 5, "4", "end", 12); f.text(ox - 8, hi + 5, "6", "end", 12)
    for t in (30, 50, 80, 100):
        f.wire((ox + t * sx, oy), (ox + t * sx, oy - 4)); f.text(ox + t * sx, oy + 18, str(t), size=12)
    f.text(330, 40, "Boost converter, V_{s} = 24 V", "start", 13)
    f.text(330, 60, "Switch ON 0–30 μs", "start", 13)
    F["d_iL"] = f

    # flyback converter
    f = Fig(540, 240, dx=30)
    f.batt(40, 50, 190, "48 V")
    f.wire((40, 50), (150, 50)); f.ind(150, 50, 150, 150, None); swbox(f, 150, 150, 150, 190, None)
    f.text(176, 176, "S", "start", 14, bold=True); f.wire((150, 190), (40, 190))
    f.wire((192, 45), (192, 155), w=3); f.wire((200, 45), (200, 155), w=3)
    f.ind(240, 150, 240, 50, None); f.dot(160, 60); f.dot(232, 145)
    f.text(120, 104, "N_{1}", "end", 13); f.text(262, 104, "N_{2}", "start", 13)
    f.wire((240, 50), (290, 50)); f.diode(290, 50, 360, 50); f.wire((360, 50), (450, 50))
    f.cap(400, 50, 400, 150, "C"); f.res(450, 50, 450, 150, None); f.text(468, 104, "R", "start", 14)
    f.wire((240, 150), (450, 150)); f.dot(400, 50); f.dot(400, 150)
    f.text(270, 226, "N_{1} : N_{2} = 2 : 1, duty ratio D = 0.4", size=13)
    F["d_fly"] = f

    # quasi-square wave (single pulse width 120°)
    f = Fig(520, 240, dx=10)
    ox, oy, A = 50, 120, 80
    sx = sine_axes(f, ox, oy, A, 400, "v_{o}")
    d = math.pi / 3
    pts = [(ox, oy), (ox + (math.pi / 2 - d) * sx, oy), (ox + (math.pi / 2 - d) * sx, oy - A), (ox + (math.pi / 2 + d) * sx, oy - A),
           (ox + (math.pi / 2 + d) * sx, oy), (ox + (1.5 * math.pi - d) * sx, oy), (ox + (1.5 * math.pi - d) * sx, oy + A),
           (ox + (1.5 * math.pi + d) * sx, oy + A), (ox + (1.5 * math.pi + d) * sx, oy), (ox + 2 * math.pi * sx, oy)]
    poly(f, pts)
    f.text(ox - 8, oy - A + 5, "200 V", "end", 12); f.text(ox - 8, oy + A + 5, "−200 V", "end", 12)
    f.arrow(ox + (math.pi / 2 - d) * sx, oy - A - 14, ox + (math.pi / 2 + d) * sx, oy - A - 14, color=RED, head=7)
    f.arrow(ox + (math.pi / 2 + d) * sx, oy - A - 14, ox + (math.pi / 2 - d) * sx, oy - A - 14, color=RED, head=7)
    f.text(ox + math.pi / 2 * sx, oy - A - 22, "120°", size=13, color=RED, bold=True)
    F["i_qsq"] = f

    # three-phase 180 deg phase voltage
    f = Fig(520, 240, dx=10)
    ox, oy = 50, 120
    axes(f, ox, oy, 500, 20, "ωt", "v_{an}")
    sx = 400 / 360; u = 40
    lev = [1, 2, 1, -1, -2, -1]
    pts = [(ox, oy - u)]
    for i, L in enumerate(lev):
        pts += [(ox + i * 60 * sx, oy - L * u), (ox + (i + 1) * 60 * sx, oy - L * u)]
    poly(f, pts)
    f.text(ox - 8, oy - u + 5, "150", "end", 12); f.text(ox - 8, oy - 2 * u + 5, "300", "end", 12)
    for g in (60, 120, 180, 240, 300, 360): f.text(ox + g * sx, oy + 20, f"{g}°", size=11)
    f.text(270, 226, "3-phase bridge inverter, 180° mode, star R load, V_{dc} = 450 V", size=12)
    F["i_3ph"] = f

    # online UPS block diagram
    f = Fig(560, 230, dx=10)
    f.text(40, 86, "AC", "middle", 14, bold=True); f.text(40, 104, "mains", "middle", 13)
    f.arrow(64, 95, 100, 95); box(f, 100, 70, 90, 50, "A")
    f.arrow(190, 95, 250, 95); box(f, 250, 70, 90, 50, "B"); f.arrow(340, 95, 390, 95); box(f, 390, 70, 80, 50, "C")
    f.arrow(470, 95, 520, 95); f.text(530, 100, "Load", "start", 13, bold=True)
    f.wire((220, 95), (220, 170)); f.dot(220, 95); box(f, 180, 170, 80, 40, "Battery", fill="#fef3c7", size=13)
    f.path("M80,95 L80,30 L430,30 L430,70", color=GREY, dash=True); f.text(255, 24, "Bypass line", size=12, color=GREY)
    F["u_online"] = f

    # ===================================================== Chapter 4 – drives
    # load torque-speed curves
    f = Fig(480, 280, dx=20)
    ox, oy = 60, 240
    axes(f, ox, oy, 460, 20, "Speed ω", "Torque T_{L}")
    X = lambda u: ox + u * 360; Y = lambda v: oy - v * 190
    poly(f, [(X(0), Y(0.5)), (X(1), Y(0.5))], color=RED)
    poly(f, [(X(0), Y(0)), (X(1), Y(0.8))], color=GREEN)
    poly(f, [(X(u / 50), Y((u / 50) ** 2)) for u in range(51)], color=BLUE)
    poly(f, [(X(u / 50), Y(min(1.05, 0.12 / (u / 50)))) for u in range(6, 51)], color="#7c3aed")
    f.text(X(1) + 6, Y(0.5) + 5, "A", "start", 15, color=RED, bold=True); f.text(X(1) + 6, Y(0.8) + 5, "B", "start", 15, color=GREEN, bold=True)
    f.text(X(1) + 6, Y(1) + 5, "C", "start", 15, color=BLUE, bold=True); f.text(X(1) + 6, Y(0.12) + 5, "D", "start", 15, color="#7c3aed", bold=True)
    F["m_load"] = f

    # quadrant diagram with operating point in Q4
    f = Fig(420, 300, dx=20)
    cx, cy = 210, 150
    f.arrow(40, cy, 390, cy); f.arrow(cx, 280, cx, 20)
    f.text(384, cy + 20, "Torque T", "end", 13); f.text(cx + 8, 28, "Speed ω", "start", 13)
    for qx, qy, s in ((300, 70, "I"), (120, 70, "II"), (120, 240, "III"), (300, 240, "IV")): f.text(qx, qy, s, size=16, color=GREY, bold=True)
    f.dot(290, 210, 6); f.text(302, 206, "P", "start", 16, color=RED, bold=True)
    f.text(210, 296, "Operating point P: torque positive, speed negative", size=12)
    F["m_quad"] = f

    # 1-phase full converter fed DC motor
    f = Fig(520, 240, dx=90)
    acsrc(f, 50, 60, 190, "230 V, 50 Hz")
    f.wire((50, 60), (100, 60)); f.wire((50, 190), (100, 190))
    box(f, 100, 70, 130, 110, "1-φ full\nconverter\nα = 45°", fill="#eef3ff", size=13)
    f.wire((100, 60), (100, 70)); f.wire((100, 190), (100, 180))
    f.wire((230, 90), (300, 90)); f.wire((230, 160), (300, 160))
    f.res(300, 90, 380, 90, "R_{a} = 1 Ω"); f.wire((380, 90), (420, 90), (420, 100))
    f.el.append('<circle cx="420" cy="125" r="24" fill="#fff" stroke="#0f172a" stroke-width="2"/>'); f.text(420, 131, "M", size=16, bold=True)
    f.wire((420, 150), (420, 160), (300, 160))
    f.text(380, 210, "K = 0.9 V·s/rad, I_{a} = 15 A (continuous)", size=12)
    F["m_1ph"] = f

    # chopper regenerative braking circuit
    f = Fig(520, 240, dx=20)
    f.batt(50, 50, 190, "300 V")
    f.wire((50, 50), (140, 50)); f.diode(240, 50, 140, 50); f.text(190, 34, "D", size=14); f.dot(240, 50)
    swbox(f, 240, 50, 240, 190, "S", (270, 125)); f.dot(240, 190)
    f.wire((240, 50), (300, 50)); f.ind(300, 50, 380, 50, "L"); f.res(380, 50, 440, 50, "R_{a} = 0.2 Ω"); f.wire((440, 50), (460, 50), (460, 95))
    f.el.append('<circle cx="460" cy="120" r="24" fill="#fff" stroke="#0f172a" stroke-width="2"/>'); f.text(460, 126, "E", size=16, bold=True)
    f.wire((460, 145), (460, 190), (50, 190))
    f.text(260, 226, "Regenerative braking: duty ratio of S = 0.4, I_{a} = 50 A", size=12)
    F["m_regen"] = f

    # V/f torque-speed curves at three frequencies
    f = Fig(480, 280, dx=20)
    ox, oy = 60, 240
    axes(f, ox, oy, 460, 20, "Speed", "Torque")
    def tsc(ns, col, lab):
        pts = []
        for i in range(0, 101):
            s = i / 100
            T = 2 / (s / 0.2 + 0.2 / s) if s > 0 else 0
            pts.append((ox + ns * (1 - s) * 330, oy - T * 170))
        poly(f, pts, color=col)
        f.text(ox + ns * 330 + 4, oy - 6, lab, "start", 13, color=col, bold=True)
    tsc(1.0, BLUE, "f₁"); tsc(0.7, GREEN, "f₂"); tsc(0.4, RED, "f₃")
    f.wire((ox, oy - 170), (430, oy - 170), dash=True, color=GREY); f.text(436, oy - 166, "T_{max}", "start", 12, color=GREY)
    F["m_vf"] = f
    return F
