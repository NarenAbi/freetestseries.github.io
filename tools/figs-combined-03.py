# Figures for "Combined Subject Test 3" (Measurements & Instrumentation + Power Electronics & Drives +
# Digital Processors & DSP + Communication + Renewable Energy).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import block, summer, cro_grid
import math

GREY = "#9aa3b2"
SCR = "#7CFFB2"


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


def meter(f, x, y, lab, r=18):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'); f.text(x, y + 6, lab, size=16, bold=True)


def swbox(f, x1, y1, x2, y2, lab=None, lab_at=None):
    f._seg(x1, y1, x2, y2, '<rect x="0" y="-12" width="30" height="24" rx="4" fill="#eef3ff"/>', 30)
    if lab:
        mx, my = lab_at if lab_at else ((x1 + x2) / 2, (y1 + y2) / 2 + 5)
        f.text(mx, my, lab, size=14, bold=True)


def scr(f, x1, y, x2, lab="T", rev=False, gate_up=False):
    """Horizontal thyristor; anode at x1 (or x2 if rev)."""
    if rev: f.diode(x2, y, x1, y)
    else: f.diode(x1, y, x2, y)
    m = (x1 + x2) / 2
    gx = m + 9 if not rev else m - 9
    s = -1 if gate_up else 1
    f.wire((gx, y + 9 * s), (gx + (12 if not rev else -12), y + 24 * s))
    f.text(gx + (18 if not rev else -18), y + 30 * s + (4 if s > 0 else 0), "G", size=12)
    if lab: f.text(m, y - 16 if not gate_up else y + 30, lab, size=14, bold=True)


def diamond(f, A, B, C, D):
    for p in (A, B, C, D): f.dot(*p)


def figs():
    F = {}
    # ===================================================== MEASUREMENTS
    # Wheatstone bridge
    f = Fig(440, 360, dx=10)
    A, B, C, D = (70, 150), (210, 40), (350, 150), (210, 260)
    f.res(*A, *B); f.res(*B, *C); f.res(*A, *D); f.res(*D, *C)
    f.text(118, 82, "P = 150 Ω", "end", 14); f.text(300, 82, "Q = 600 Ω", "start", 14)
    f.text(118, 232, "R", "end", 15, color=RED, bold=True); f.text(300, 232, "S = 280 Ω", "start", 14)
    f.wire(B, (210, 132)); meter(f, 210, 150, "G"); f.wire((210, 168), D)
    f.wire(A, (30, 150), (30, 315), (190, 315)); f.wire((230, 315), (390, 315), (390, 150), C)
    f.battH(190, 230, 315); f.text(210, 345, "E", size=14)
    diamond(f, A, B, C, D)
    for p, n, dx, dy in ((A, "A", -12, -12), (B, "B", 0, -10), (C, "C", 12, -12), (D, "D", 20, 14)):
        f.text(p[0] + dx, p[1] + dy, n, size=14, bold=True)
    F["m_wheat"] = f

    # De Sauty bridge
    f = Fig(440, 330, dx=10)
    A, B, C, D = (70, 150), (210, 40), (350, 150), (210, 260)
    f.cap(*A, *B); f.cap(*B, *C); f.res(*A, *D); f.res(*D, *C)
    f.text(120, 82, "C_{1} (unknown)", "end", 14, color=RED, bold=True); f.text(298, 82, "C_{2} = 0.5 μF", "start", 14)
    f.text(118, 232, "R_{1} = 1 kΩ", "end", 14); f.text(300, 232, "R_{2} = 2.5 kΩ", "start", 14)
    f.wire(B, (210, 132)); meter(f, 210, 150, "D"); f.wire((210, 168), D)
    f.wire(A, (30, 150), (30, 305), (192, 305)); f.wire((228, 305), (390, 305), (390, 150), C)
    f.el.append('<circle cx="210" cy="305" r="18" fill="#fff"/>'); f.path("M200,305 q5,-10 10,0 t10,0")
    f.text(240, 300, "AC", "start", 12)
    diamond(f, A, B, C, D)
    F["m_desauty"] = f

    # Hay's bridge
    f = Fig(470, 340, dx=20)
    A, B, C, D = (70, 160), (220, 40), (370, 160), (220, 280)
    M1 = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); M2 = ((D[0] + C[0]) / 2, (D[1] + C[1]) / 2)
    f.res(*A, *M1); f.cap(*M1, *B); f.res(*B, *C); f.res(*A, *D); f.ind(*D, *M2); f.res(*M2, *C)
    f.text(96, 120, "R_{1} = 1 kΩ", "end", 13); f.text(160, 58, "C_{1} = 0.1 μF", "end", 13)
    f.text(310, 88, "R_{2} = 1 kΩ", "start", 13); f.text(126, 244, "R_{3} = 1 kΩ", "end", 13)
    f.text(272, 262, "L_{x}", "start", 14, color=RED, bold=True); f.text(342, 208, "R_{x}", "start", 14, color=RED, bold=True)
    f.wire(B, (220, 142)); meter(f, 220, 160, "D"); f.wire((220, 178), D)
    f.wire(A, (25, 160), (25, 318), (202, 318)); f.wire((238, 318), (415, 318), (415, 160), C)
    f.el.append('<circle cx="220" cy="318" r="18" fill="#fff"/>'); f.path("M210,318 q5,-10 10,0 t10,0")
    f.text(246, 312, "ω = 1000 rad/s", "start", 12)
    diamond(f, A, B, C, D)
    F["m_hay"] = f

    # ammeter shunt
    f = Fig(420, 200, dx=10)
    f.term(30, 60); f.term(30, 160)
    f.wire((34, 60), (120, 60)); f.dot(120, 60); f.dot(300, 60)
    f.wire((120, 60), (182, 60)); meter(f, 200, 60, "M"); f.wire((218, 60), (300, 60))
    f.text(200, 28, "2 mA, 50 Ω", size=12)
    f.wire((120, 60), (120, 120)); f.res(120, 120, 300, 120, "R_{sh}"); f.wire((300, 120), (300, 60))
    f.wire((300, 60), (370, 60), (370, 160), (34, 160))
    f.arrow(46, 46, 96, 46, color=RED); f.text(70, 36, "I = 1 A", size=13, color=RED)
    F["m_shunt"] = f

    # multi-range voltmeter
    f = Fig(520, 170, dx=10)
    f.term(30, 70, None); f.wire((34, 70), (82, 70)); meter(f, 100, 70, "M"); f.wire((118, 70), (170, 70))
    f.res(170, 70, 270, 70, "R_{1}"); f.wire((270, 70), (310, 70)); f.res(310, 70, 410, 70, "R_{2}"); f.wire((410, 70), (440, 70))
    f.wire((290, 70), (290, 120)); f.term(290, 124); f.term(444, 70)
    f.text(30, 100, "COM (−)", size=12); f.text(290, 152, "10 V", size=14, bold=True); f.text(470, 75, "50 V", "start", 14, bold=True)
    f.text(100, 108, "100 μA, 500 Ω", size=12)
    F["m_mult"] = f

    # voltmeter loading
    f = Fig(400, 260, dx=40)
    f.vsrc(50, 40, 220, "100 V")
    f.wire((50, 40), (200, 40)); f.res(200, 40, 200, 130, "100 kΩ"); f.res(200, 130, 200, 220, "100 kΩ"); f.wire((200, 220), (50, 220))
    f.wire((200, 130), (300, 130)); f.wire((200, 220), (300, 220))
    meter(f, 300, 175, "V", r=20); f.wire((300, 130), (300, 155)); f.wire((300, 195), (300, 220))
    f.dot(200, 130); f.dot(200, 220)
    f.text(328, 168, "10 kΩ/V", "start", 12); f.text(328, 186, "50 V range", "start", 12)
    F["m_loading"] = f

    # CRO sine
    f = Fig(400, 290, dx=10)
    s = 30; x0, y0 = 40, 10
    cro_grid(f, x0, y0, 10, 8, s)
    pts = [(x0 + s * (i / 20), y0 + 4 * s - 2.5 * s * math.sin(2 * math.pi * (i / 20) / 4)) for i in range(0, 201)]
    poly(f, pts, color=SCR, w=2.6)
    f.text(x0 + 5 * s, y0 + 8 * s + 22, "Time/div = 0.2 ms     Volts/div = 5 V", size=13)
    F["m_cro"] = f

    # Lissajous ellipse (phase)
    f = Fig(400, 270, dx=10)
    s = 28; x0, y0 = 30, 12
    cro_grid(f, x0, y0, 8, 8, s)
    cx, cy = x0 + 4 * s, y0 + 4 * s
    phi = math.asin(0.6)
    pts = [(cx + 3 * s * math.sin(t), cy - 3 * s * math.sin(t + phi)) for t in [i * 2 * math.pi / 200 for i in range(201)]]
    poly(f, pts, color=SCR, w=2.6)
    xr = x0 + 8 * s + 18
    f.arrow(xr, cy, xr, cy - 3 * s, color=BLUE); f.arrow(xr, cy, xr, cy + 3 * s, color=BLUE)
    f.text(xr + 8, cy + 5, "Y_{2} = 6 div", "start", 13, color=BLUE, bold=True)
    f.arrow(cx + 10, cy, cx + 10, cy - 1.8 * s, color=RED, w=1.6, head=7); f.arrow(cx + 10, cy, cx + 10, cy + 1.8 * s, color=RED, w=1.6, head=7)
    f.text(xr + 8, cy + 26, "Y_{1} = 3.6 div", "start", 13, color=RED, bold=True)
    f.text(xr + 8, cy + 42, "(on the Y-axis)", "start", 11, color=RED)
    F["m_liss"] = f

    # two-wattmeter method
    f = Fig(470, 230, dx=10)
    ys = {"R": 50, "Y": 120, "B": 190}
    for k, y in ys.items():
        f.text(22, y + 5, k, size=15, bold=True); f.wire((40, y), (360, y))
    f.el.append('<rect x="360" y="30" width="90" height="180" rx="8" fill="#eef3ff"/>')
    f.text(405, 115, "Balanced", size=13); f.text(405, 133, "3-φ load", size=13)
    for (k, lab, rd) in (("R", "W_{1}", "6 kW"), ("Y", "W_{2}", "3 kW")):
        y = ys[k]; f.el.append(f'<rect x="130" y="{y - 14}" width="56" height="28" rx="5" fill="#fff"/>'); f.text(158, y + 5, lab, size=14, bold=True)
        px = 240 if k == "R" else 290
        f.wire((158, y + 14), (158, y + 30), (px, y + 30), (px, 190), dash=True, color=BLUE); f.dot(px, 190)
        f.text(206, y - 20, rd, size=13, color=RED, bold=True)
    F["m_2wm"] = f

    # binary weighted resistor DAC
    f = Fig(520, 280, dx=10)
    rows = [("b_{3}", "R", 60), ("b_{2}", "2R", 105), ("b_{1}", "4R", 150), ("b_{0}", "8R", 195)]
    for b, r, y in rows:
        f.term(40, y, b, side="left"); f.res(44, y, 190, y, r); f.wire((190, y), (230, y)); f.dot(230, y)
    f.wire((230, 60), (230, 195))
    f.wire((230, 110), (300, 110)); f.opamp(300, 125)
    f.wire((300, 140), (280, 140), (280, 225)); f.ground(280, 225)
    f.wire((230, 60), (230, 34), (300, 34)); f.res(300, 34, 400, 34, "R_{f} = R"); f.wire((400, 34), (400, 125))
    f.wire((360, 125), (440, 125)); f.term(444, 125, "V_{o}")
    f.text(260, 272, "Bit 1 → V_{ref} = 5 V, bit 0 → 0 V", size=13)
    F["m_wr"] = f

    # quarter bridge strain gauge
    f = Fig(440, 345, dx=10)
    A, B, C, D = (70, 150), (210, 40), (350, 150), (210, 260)
    f.res(*A, *B); f.res(*B, *C); f.res(*A, *D); f.res(*D, *C)
    f.text(118, 82, "120 Ω", "end", 14); f.text(300, 82, "120 Ω", "start", 14); f.text(118, 232, "120 Ω", "end", 14)
    f.text(298, 232, "R_{g} (gauge)", "start", 14, color=RED, bold=True)
    f.wire(A, (30, 150), (30, 300), (190, 300)); f.wire((230, 300), (390, 300), (390, 150), C); f.battH(190, 230, 300); f.text(210, 336, "10 V", size=13)
    f.term(210, 120); f.term(210, 180); f.wire(B, (210, 116)); f.wire(D, (210, 184))
    f.text(224, 156, "V_{o}", "start", 15, bold=True)
    diamond(f, A, B, C, D)
    F["m_strain"] = f

    # dual slope integrator output
    f = Fig(500, 250, dx=10)
    ox, oy = 50, 180
    axes(f, ox, oy, 480, 20, "", "Integrator output")
    sx = 5
    poly(f, [(ox, oy), (ox + 50 * sx, oy - 140), (ox + 80 * sx, oy)], color=BLUE)
    f.wire((ox + 50 * sx, oy), (ox + 50 * sx, oy - 140), dash=True, color=GREY)
    for t in (0, 50, 80): f.text(ox + t * sx, oy + 18, str(t), size=12)
    f.text(250, oy + 42, "T_{1} = 50 ms with input V_{in};  T_{2} = 30 ms with V_{ref} = 2 V", size=13, color=BLUE, bold=True)
    f.text(250, oy + 62, "(time t in ms)", size=12)
    F["m_dualslope"] = f

    # ===================================================== POWER ELECTRONICS
    # 1-phase half-wave controlled rectifier
    f = Fig(420, 220, dx=70)
    acsrc(f, 50, 50, 190, "230 V, 50 Hz")
    f.wire((50, 50), (130, 50)); scr(f, 130, 50, 210, "T"); f.wire((210, 50), (300, 50))
    f.res(300, 50, 300, 190, "R = 10 Ω"); f.wire((300, 190), (50, 190))
    F["pe_hw"] = f

    # full converter output waveform, alpha 45
    f = Fig(520, 260, dx=10)
    ox, oy = 40, 130
    axes(f, ox, oy, 500, 20, "ωt", "v_{o}")
    sx = 200 / math.pi; A = 90
    sup = [(ox + t * sx / 50, oy - A * math.sin(t / 50)) for t in range(0, int(2.2 * math.pi * 50))]
    poly(f, sup, color=GREY, w=1.6, dash=True)
    a = math.pi / 4
    vo = []
    for i in range(0, 221):
        t = i * 2.2 * math.pi / 220
        if t < a: v = math.sin(t + math.pi)  # previous pair still conducting (negative part)
        elif t < a + math.pi: v = math.sin(t)
        else: v = -math.sin(t)
        vo.append((ox + t * sx, oy - A * v))
    poly(f, vo, color=BLUE, w=3)
    f.wire((ox + a * sx, oy), (ox + a * sx, oy - A * math.sin(a)), dash=True, color=RED)
    f.text(ox + a * sx, oy + 20, "α", size=14, color=RED, bold=True)
    f.text(ox + math.pi * sx, oy + 20, "π", size=13); f.text(ox + 2 * math.pi * sx, oy + 20, "2π", size=13)
    f.text(330, 245, "Supply 230 V (rms), α = 45°, ripple-free I_{o}", size=12)
    F["pe_fcwave"] = f

    # buck converter
    f = Fig(520, 220, dx=40)
    f.batt(40, 50, 180, "48 V")
    f.wire((40, 50), (90, 50)); swbox(f, 90, 50, 170, 50, "S", (130, 32)); f.wire((170, 50), (210, 50)); f.dot(210, 50)
    f.diode(210, 180, 210, 50); f.text(228, 120, "D", "start", 14)
    f.ind(210, 50, 330, 50, "L = 100 μH"); f.wire((330, 50), (400, 50))
    f.cap(370, 50, 370, 180, "C"); f.res(450, 50, 450, 180, "R"); f.wire((400, 50), (450, 50))
    f.wire((450, 180), (40, 180)); f.dot(370, 50); f.dot(370, 180)
    f.text(260, 210, "f_{s} = 50 kHz, duty ratio D = 0.25", size=13)
    F["pe_buck"] = f

    # boost converter
    f = Fig(520, 220, dx=40)
    f.batt(40, 50, 180, "12 V")
    f.wire((40, 50), (70, 50)); f.ind(70, 50, 190, 50, "L"); f.wire((190, 50), (210, 50)); f.dot(210, 50)
    swbox(f, 210, 50, 210, 180, "S", (238, 120)); f.diode(210, 50, 320, 50); f.text(265, 32, "D", size=14)
    f.wire((320, 50), (450, 50)); f.cap(370, 50, 370, 180, "C"); f.res(450, 50, 450, 180, "R")
    f.wire((450, 180), (40, 180)); f.dot(370, 50); f.dot(370, 180); f.dot(210, 180)
    f.text(260, 210, "Duty ratio D = 0.6, continuous conduction", size=13)
    F["pe_boost"] = f

    # buck-boost
    f = Fig(540, 230, dx=40)
    f.batt(40, 50, 180, "36 V")
    f.wire((40, 50), (80, 50)); swbox(f, 80, 50, 160, 50, "S", (120, 32)); f.wire((160, 50), (210, 50)); f.dot(210, 50)
    f.ind(210, 50, 210, 180, "L"); f.diode(320, 50, 210, 50); f.text(265, 32, "D", size=14)
    f.wire((320, 50), (460, 50)); f.cap(380, 50, 380, 180, "C"); f.res(460, 50, 460, 180, "R")
    f.wire((460, 180), (40, 180)); f.dot(380, 50); f.dot(380, 180); f.dot(210, 180)
    f.text(490, 70, "−", "middle", 18, bold=True); f.text(490, 176, "+", "middle", 16, bold=True); f.text(505, 125, "V_{o}", "start", 14)
    f.text(250, 220, "Duty ratio D = 0.4", size=13)
    F["pe_bb"] = f

    # chopper output waveform
    f = Fig(520, 210, dx=10)
    ox, oy = 50, 170
    axes(f, ox, oy, 500, 20, "t (ms)", "v_{o} (V)")
    sx = 70
    pts = []
    for k in range(3):
        t0 = k * 2
        pts += [(ox + t0 * sx, oy), (ox + t0 * sx, oy - 110), (ox + (t0 + 1.5) * sx, oy - 110), (ox + (t0 + 1.5) * sx, oy)]
    pts.append((ox + 6 * sx, oy)); poly(f, pts)
    f.text(ox - 8, oy - 106, "120", "end", 12)
    for t in (1.5, 2, 3.5, 4, 5.5): f.text(ox + t * sx, oy + 18, f"{t:g}", size=12)
    F["pe_chop"] = f

    # AC voltage controller
    f = Fig(440, 270, dx=70)
    acsrc(f, 50, 75, 225, "230 V, 50 Hz")
    f.wire((50, 75), (120, 75), (120, 55), (140, 55)); f.wire((120, 75), (120, 105), (140, 105))
    scr(f, 140, 55, 230, "T_{1}", gate_up=True); scr(f, 140, 105, 230, None, rev=True)
    f.text(185, 137, "T_{2}", size=14, bold=True)
    f.wire((230, 55), (250, 55), (250, 105), (230, 105)); f.wire((250, 75), (330, 75))
    f.res(330, 75, 330, 225, "R"); f.wire((330, 225), (50, 225))
    f.text(220, 258, "Firing angle α = 60° in each half cycle", size=13)
    F["pe_acvc"] = f

    # half bridge inverter
    f = Fig(480, 280, dx=40)
    f.batt(50, 40, 130, "120 V"); f.batt(50, 130, 220, "120 V")
    f.wire((50, 40), (250, 40)); f.wire((50, 220), (250, 220)); f.dot(50, 130)
    swbox(f, 250, 40, 250, 130, "S_{1}", (290, 90)); swbox(f, 250, 130, 250, 220, "S_{2}", (290, 180)); f.dot(250, 130)
    f.wire((50, 130), (120, 130)); f.res(120, 130, 220, 130, "R"); f.wire((220, 130), (250, 130))
    f.text(170, 260, "Square-wave operation", size=13)
    F["pe_hb"] = f

    # SPWM carrier and reference
    f = Fig(520, 250, dx=10)
    ox, oy = 50, 125
    axes(f, ox, oy, 500, 20, "t", "")
    W = 420; Ac = 90
    n = 30
    tri = []
    for i in range(2 * n + 1):
        tri.append((ox + i * W / (2 * n), oy - Ac if i % 2 == 0 else oy + Ac))
    poly(f, tri, color=GREY, w=1.8)
    poly(f, [(ox + i * W / 200, oy - 0.8 * Ac * math.sin(2 * math.pi * i / 200)) for i in range(201)], color=RED, w=3)
    f.text(ox - 8, oy - Ac + 5, "10 V", "end", 12); f.text(ox - 8, oy - 0.8 * Ac + 16, "8 V", "end", 12, color=RED)
    f.text(300, 240, "Reference 50 Hz (red), carrier 1.5 kHz (grey)", size=12)
    F["pe_spwm"] = f

    # UJT relaxation oscillator
    f = Fig(420, 280, dx=40)
    f.batt(40, 40, 240, "20 V")
    f.wire((40, 40), (300, 40)); f.res(160, 40, 160, 150, "R = 10 kΩ"); f.dot(160, 150); f.dot(160, 40)
    f.cap(160, 150, 160, 240, "C = 0.1 μF")
    f.res(300, 40, 300, 110, "R_{2}"); f.wire((300, 110), (300, 120)); f.wire((300, 120), (300, 180), w=4)
    f.arrow(160, 150, 296, 158, head=9); f.text(240, 138, "E", size=13)
    f.text(316, 126, "B_{2}", "start", 12); f.text(316, 182, "B_{1}", "start", 12)
    f.wire((300, 180), (300, 190)); f.res(300, 190, 300, 240, None); f.text(318, 222, "R_{1}", "start", 13)
    f.wire((300, 240), (40, 240)); f.dot(160, 240)
    f.text(230, 266, "UJT intrinsic stand-off ratio η = 0.6", size=12)
    F["pe_ujt"] = f

    # ===================================================== PROCESSORS & DSP
    # 3:8 decoder memory selection
    f = Fig(560, 300, dx=10)
    f.el.append('<rect x="150" y="30" width="120" height="240" rx="6" fill="#eef3ff"/>')
    f.text(210, 22, "3-to-8 decoder", size=13, bold=True)
    for i, (a, p) in enumerate((("A_{15}", "C"), ("A_{14}", "B"), ("A_{13}", "A"))):
        y = 70 + 40 * i; f.wire((70, y), (150, y)); f.text(64, y + 5, a, "end", 14); f.text(160, y + 5, p, "start", 13)
    f.text(160, 205, "Enabled", "start", 12); f.text(160, 222, "(G1 = 1,", "start", 11); f.text(160, 236, "G2A = G2B = 0)", "start", 11)
    for j in range(8):
        y = 45 + 28 * j; f.text(262, y + 5, f"Y{j}", "end", 12); f.wire((270, y), (300, y))
    y2 = 45 + 28 * 2
    f.wire((300, y2), (380, y2)); f.el.append(f'<circle cx="384" cy="{y2}" r="4" fill="#fff"/>')
    f.el.append('<rect x="388" y="70" width="140" height="120" rx="6" fill="#fff"/>')
    f.text(458, 112, "8 K × 8", size=15, bold=True); f.text(458, 132, "memory", size=13); f.text(400, y2 + 4 - 0, "CS", "start", 12)
    f.wire((430, 230), (430, 190)); f.text(430, 250, "A_{12}–A_{0}", size=13)
    F["mp_dec"] = f

    # 8255 control word format (I/O mode)
    f = Fig(600, 200, dx=10)
    labs = [("D7", "1", "I/O mode"), ("D6", "", ""), ("D5", "", ""), ("D4", "", "Port A"), ("D3", "", "Port C"), ("D2", "", "Port B"), ("D1", "", "Port B"), ("D0", "", "Port C")]
    for i, (d, v, _) in enumerate(labs):
        x = 40 + 66 * i
        f.el.append(f'<rect x="{x}" y="40" width="62" height="40" fill="#eef3ff"/>'); f.text(x + 31, 66, d, size=15, bold=True)
    notes = [(40, 1, "1 = I/O", "mode"), (106, 2, "Group A mode", "00 = mode 0"), (238, 1, "PA", "1 = in"),
             (304, 1, "PC upper", "1 = in"), (370, 1, "Grp B mode", "0 = mode 0"), (436, 1, "PB", "1 = in"), (502, 1, "PC lower", "1 = in")]
    for x, w, t1, t2 in notes:
        cx = x + w * 66 / 2 - 2
        f.wire((cx, 82), (cx, 100)); f.text(cx, 118, t1, size=12); f.text(cx, 136, t2, size=12, color=BLUE)
    f.text(300, 180, "0 = output for ports", size=12)
    F["mp_8255cw"] = f

    # sequence x(n)
    f = Fig(360, 200, dx=10)
    ox, oy = 50, 160
    axes(f, ox, oy, 330, 20, "n", "x(n)")
    for n_, v in enumerate((1, 2, 0, 1)):
        x = ox + 30 + n_ * 70; y = oy - v * 55
        if v: f.wire((x, oy), (x, y), color=BLUE, w=3); f.el.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{BLUE}" stroke="{BLUE}"/>'); f.text(x + 14, y + 4, str(v), "start", 14, color=BLUE, bold=True)
        else: f.el.append(f'<circle cx="{x}" cy="{oy}" r="6" fill="{BLUE}" stroke="{BLUE}"/>')
        f.text(x, oy + 22, str(n_), size=13)
    F["dsp_seq"] = f

    # radix-2 butterfly
    f = Fig(460, 220, dx=10)
    f.text(30, 55, "a = 3", "start", 15, bold=True); f.text(30, 175, "b = 1 + j", "start", 15, bold=True)
    f.wire((110, 50), (180, 50)); f.wire((110, 170), (140, 170))
    f.el.append('<rect x="140" y="154" width="54" height="32" rx="5" fill="#eef3ff"/>'); f.text(167, 176, "W", size=15, bold=True)
    f.wire((194, 170), (210, 170))
    f.wire((180, 50), (330, 50)); f.wire((210, 170), (330, 170))
    f.wire((180, 50), (330, 170)); f.wire((210, 170), (330, 50))
    f.dot(180, 50); f.dot(210, 170); f.dot(330, 50); f.dot(330, 170)
    f.text(300, 186, "−1", size=13, color=RED, bold=True)
    f.arrow(330, 50, 380, 50); f.arrow(330, 170, 380, 170)
    f.text(390, 55, "A", "start", 16, bold=True); f.text(390, 175, "B", "start", 16, bold=True)
    f.text(167, 215, "W = W_{8}^{2} = −j", size=13, color=BLUE)
    F["dsp_bfly"] = f

    # z-plane pole-zero
    f = Fig(320, 300, dx=10)
    cx, cy, R = 160, 150, 100
    f.arrow(30, cy, 300, cy); f.arrow(cx, 280, cx, 20)
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 5"/>')
    for py in (-0.5, 0.5):
        x, y = cx + 0.5 * R, cy - py * R
        f.wire((x - 7, y - 7), (x + 7, y + 7), color=RED, w=3); f.wire((x - 7, y + 7), (x + 7, y - 7), color=RED, w=3)
    f.el.append(f'<circle cx="{cx - R}" cy="{cy}" r="8" stroke="{GREEN}" stroke-width="3" fill="#fff"/>'); f.text(cx - R - 4, cy - 14, "(2)", size=12, color=GREEN)
    f.text(cx + R + 4, cy + 18, "1", "start", 12); f.text(cx - R - 6, cy + 24, "−1", "end", 12)
    f.text(cx + 0.5 * R + 12, cy - 0.5 * R - 8, "0.5 + j0.5", "start", 12, color=RED)
    f.text(290, cy - 10, "Re", "end", 12); f.text(cx + 8, 32, "Im", "start", 12)
    F["dsp_pz"] = f

    # FIR direct form
    f = Fig(540, 230, dx=10)
    f.text(30, 55, "x(n)", "start", 15, bold=True); f.wire((70, 50), (140, 50)); f.dot(110, 50)
    block(f, 140, 50, 60, 40, "z^{−1}"); f.wire((200, 50), (280, 50)); f.dot(250, 50)
    block(f, 280, 50, 60, 40, "z^{−1}"); f.wire((340, 50), (390, 50), (390, 90))
    for x, g in ((110, "0.25"), (250, "0.5"), (390, "0.25")):
        f.wire((x, 50), (x, 90)); f.path(f"M{x - 14},90 L{x + 14},90 L{x},116 Z", fill="#fff"); f.text(x + 20, 104, g, "start", 13, color=BLUE, bold=True)
        f.wire((x, 116), (x, 170))
    f.wire((110, 170), (440, 170)); f.dot(250, 170); f.dot(390, 170)
    f.el.append('<circle cx="456" cy="170" r="16" fill="#fff"/>'); f.text(456, 176, "Σ", size=17, bold=True)
    f.wire((440, 170), (440, 170)); f.arrow(472, 170, 512, 170); f.text(470, 200, "y(n)", "start", 15, bold=True)
    F["dsp_fir"] = f

    # ===================================================== COMMUNICATION
    # delta modulation staircase
    f = Fig(520, 250, dx=10)
    ox, oy = 50, 210
    axes(f, ox, oy, 500, 20, "t", "")
    sig = [(ox + i * 2, oy - 90 - 75 * math.sin(i / 70)) for i in range(0, 221)]
    poly(f, sig, color=GREY, w=2)
    lvl = 90; st = []
    xs = [ox + k * 22 for k in range(21)]
    yv = 90
    for k, x in enumerate(xs):
        target = 90 + 75 * math.sin((x - ox) / 140)
        yv = yv + 15 if target > yv else yv - 15
        st += [(x, oy - yv), (x + 22, oy - yv)]
    poly(f, st, color=BLUE, w=2.6)
    f.text(330, 240, "Step size Δ = 0.25 V, one step every T_{s} = 12.5 μs", size=12)
    F["c_dm"] = f

    # bus topology
    f = Fig(520, 190, dx=10)
    f.wire((40, 120), (480, 120), w=4)
    for x in (40, 480): f.el.append(f'<rect x="{x - 8}" y="110" width="16" height="20" fill="{INK}"/>')
    for i, x in enumerate((100, 190, 280, 370, 440)):
        y = 50 if i % 2 == 0 else 170
        f.wire((x, 120), (x, y + (16 if y < 120 else -16))); f.el.append(f'<rect x="{x - 24}" y="{y - 16}" width="48" height="32" rx="5" fill="#eef3ff"/>')
        f.text(x, y + 5, f"PC{i + 1}", size=12, bold=True)
    F["c_bus"] = f

    # TDM commutator, 4 channels
    f = Fig(460, 240, dx=10)
    for i in range(4):
        y = 40 + 50 * i; f.text(30, y + 5, f"m_{{{i + 1}}}(t)", "start", 14); f.wire((85, y), (150, y))
        a = math.radians(135 - 30 * i); px, py = 200 + 50 * math.cos(math.pi - a) * -1, 115
    for i in range(4):
        y = 40 + 50 * i; f.wire((150, y), (190, 115 + (y - 115) * 0.45)); f.dot(190, 115 + (y - 115) * 0.45)
    f.el.append('<circle cx="215" cy="115" r="40" stroke-dasharray="4 4"/>')
    f.wire((215, 115), (190, 115 - 75 * 0.45)); f.dot(215, 115)
    f.wire((215, 115), (330, 115)); f.arrow(330, 115, 380, 115)
    f.text(390, 120, "TDM", "start", 14, bold=True)
    f.text(215, 190, "commutator", size=12); f.text(215, 207, "(one turn per sampling period)", size=11)
    F["c_tdm"] = f

    # ===================================================== RENEWABLE
    # PV I-V and P-V curve
    f = Fig(520, 290, dx=10)
    ox, oy = 60, 250
    axes(f, ox, oy, 500, 20, "", "I (A)"); f.text(280, oy + 20, "V (volts)", size=13)
    Isc, Voc, Vt = 5.2, 21.6, 1.598
    I0 = Isc / (math.exp(Voc / Vt) - 1)
    sx, sy = 19, 40
    pts = [(ox + v * sx, oy - (Isc - I0 * (math.exp(v / Vt) - 1)) * sy) for v in [i * Voc / 120 for i in range(121)]]
    poly(f, pts, color=BLUE, w=3)
    mx, my = ox + 17.5 * sx, oy - 4.8 * sy
    f.wire((ox, my), (mx, my), (mx, oy), dash=True, color=GREY)
    f.el.append(f'<circle cx="{mx}" cy="{my}" r="6" fill="{RED}" stroke="{RED}"/>'); f.text(mx + 10, my - 10, "P", "start", 14, color=RED, bold=True)
    f.text(ox - 8, oy - Isc * sy + 5, "5.2", "end", 12); f.text(ox - 8, my + 12, "4.8", "end", 12)
    f.text(mx, oy + 18, "17.5", size=12); f.text(ox + Voc * sx, oy + 18, "21.6", size=12)
    F["r_iv"] = f

    # PV array 4 series x 3 parallel
    f = Fig(480, 300, dx=10)
    for j in range(3):
        x = 100 + j * 120
        f.wire((x, 30), (x, 46))
        for i in range(4):
            y = 50 + i * 52
            f.el.append(f'<rect x="{x - 30}" y="{y}" width="60" height="38" rx="4" fill="#dbeafe"/>'); f.text(x, y + 24, "M", size=14, bold=True)
            f.wire((x, y + 38), (x, y + 52 if i < 3 else 270))
    f.wire((100, 30), (340, 30)); f.wire((100, 270), (340, 270)); f.wire((340, 30), (420, 30)); f.wire((340, 270), (420, 270))
    f.term(424, 30, "+"); f.term(424, 270, "−")
    f.text(220, 294, "Each module M: V_{mp} = 30 V, I_{mp} = 8 A", size=12)
    F["r_array"] = f

    # wind speed histogram
    f = Fig(480, 285, dx=10)
    ox, oy = 70, 230
    axes(f, ox, oy, 460, 20, "", "hours per year"); f.text(260, oy + 44, "wind speed (m/s)", size=13)
    data = [(4, 2000), (6, 3000), (8, 2500), (10, 1260)]
    for i, (v, h) in enumerate(data):
        x = ox + 40 + i * 90; hh = h / 3000 * 180
        f.el.append(f'<rect x="{x}" y="{oy - hh}" width="60" height="{hh}" fill="#bfdbfe" stroke="{BLUE}"/>')
        f.text(x + 30, oy - hh - 8, str(h), size=13, color=BLUE, bold=True); f.text(x + 30, oy + 18, str(v), size=13)
    F["r_windhist"] = f

    # fuel cell polarisation curve
    f = Fig(480, 270, dx=10)
    ox, oy = 60, 230
    axes(f, ox, oy, 460, 20, "current density", "cell voltage")
    pts = []
    for i in range(0, 101):
        j = i / 100
        v = 1.0 - 0.12 * math.log(1 + 60 * j) / math.log(61) * 1.6 - 0.25 * j - (0.5 * (j - 0.82) / 0.18) ** 2 * (j > 0.82)
        pts.append((ox + 10 + j * 370, oy - v * 190))
    poly(f, pts, color=BLUE, w=3)
    f.text(ox - 8, oy - 1.0 * 190 + 5, "1.0", "end", 12)
    for x, lab in ((ox + 32, "X"), (ox + 220, "Y"), (ox + 360, "Z")):
        f.text(x, oy - 16, lab, size=16, color=RED, bold=True)
    f.wire((ox + 60, 40), (ox + 60, oy), dash=True, color=GREY); f.wire((ox + 320, 40), (ox + 320, oy), dash=True, color=GREY)
    F["r_fc"] = f

    # solar spectrum
    f = Fig(500, 270, dx=10)
    ox, oy = 50, 220
    axes(f, ox, oy, 480, 20, "", "spectral irradiance"); f.text(470, oy + 38, "wavelength (μm)", "end", 13)
    sx = 160
    def X(l): return ox + l * sx
    T = 5800
    pts = []
    for i in range(1, 160):
        l = 0.15 + i * 2.4 / 160
        lm = l * 1e-6
        b = 1 / (lm ** 5 * (math.exp(1.4388e-2 / (lm * T)) - 1))
        pts.append((X(l), b))
    mb = max(p[1] for p in pts)
    pts = [(x, oy - b / mb * 170) for x, b in pts]
    for a_, b_, col in ((0.15, 0.38, "#ede9fe"), (0.38, 0.78, "#fef3c7"), (0.78, 2.55, "#fee2e2")):
        f.el.append(f'<rect x="{X(a_)}" y="30" width="{X(b_) - X(a_)}" height="{oy - 30}" fill="{col}" stroke="none"/>')
    poly(f, pts, color=RED, w=3)
    f.text((X(0.15) + X(0.38)) / 2, 50, "X", size=15, bold=True); f.text((X(0.38) + X(0.78)) / 2, 50, "Y", size=15, bold=True)
    f.text((X(0.78) + X(2.5)) / 2, 50, "Z", size=15, bold=True)
    for l in (0.38, 0.78, 1.5, 2.5): f.text(X(l), oy + 18, f"{l:g}", size=12)
    F["r_spec"] = f

    # micro hydel layout
    f = Fig(560, 260, dx=10)
    f.path("M20,60 L120,60 L120,90 L20,90 Z", fill="#bfdbfe"); f.text(70, 50, "weir / intake", size=12)
    f.wire((120, 75), (250, 75), w=6, color="#60a5fa"); f.text(185, 64, "channel", size=12)
    f.path("M250,55 L310,55 L310,100 L250,100 Z", fill="#bfdbfe"); f.text(280, 46, "forebay", size=12)
    f.wire((300, 100), (450, 200), w=8, color=BLUE); f.text(392, 140, "X", size=16, color=RED, bold=True)
    f.el.append('<rect x="440" y="180" width="90" height="50" rx="4" fill="#eef3ff"/>'); f.text(485, 210, "power house", size=12)
    f.wire((530, 225), (550, 240), w=5, color="#60a5fa"); f.text(520, 254, "tail race", size=11)
    f.wire((280, 100), (280, 230), dash=True, color=GREY); f.wire((280, 230), (440, 230), dash=True, color=GREY)
    f.text(272, 170, "head H", "end", 12)
    F["r_hydro"] = f

    # battery bank 2S2P
    f = Fig(420, 240, dx=10)
    for j, x in enumerate((140, 280)):
        f.batt(x, 30, 110, None); f.batt(x, 110, 190, None); f.dot(x, 110)
        f.text(x + 28, 75, "12 V", "start", 12); f.text(x + 28, 92, "150 Ah", "start", 12)
        f.text(x + 28, 155, "12 V", "start", 12); f.text(x + 28, 172, "150 Ah", "start", 12)
    f.wire((140, 30), (380, 30)); f.wire((140, 190), (380, 190)); f.term(384, 30, "+"); f.term(384, 190, "−")
    F["r_batt"] = f
    return F
