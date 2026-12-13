# Figures for Full Mock Test 2 (drawn with tools/mockfig.py).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import hswitch, block, summer, zener_up, cro_grid
import math

def figs():
    F = {}
    # V/f characteristic of an induction motor drive
    f = Fig(420, 250)
    f.arrow(50, 210, 400, 210); f.arrow(60, 220, 60, 20); f.text(40, 30, "V", size=17, italic=True); f.text(395, 235, "f", size=17, italic=True)
    f.wire((60, 210), (230, 70), color=BLUE, w=3); f.wire((230, 70), (370, 70), color=BLUE, w=3)
    f.wire((60, 70), (230, 70), dash=True, color="#888", w=1.5); f.wire((230, 70), (230, 210), dash=True, color="#888", w=1.5)
    f.dot(60, 210, 5); f.dot(230, 210, 5); f.dot(230, 70, 5)
    f.text(48, 232, "O", size=16); f.text(230, 232, "A", size=16); f.text(46, 76, "B", "end", 16)
    f.text(230, 248, "(base frequency)", size=12, color="#555")
    F["vf_curve"] = f
    # Signal flow graph for Mason's gain formula
    f = Fig(600, 200)
    xs = [40, 145, 250, 355, 460, 565]; y = 110; g = ["1", "2", "5", "1", "1"]
    for i in range(5):
        f.arrow(xs[i] + 6, y, (xs[i] + xs[i + 1]) / 2 + 6, y, head=8); f.wire(((xs[i] + xs[i + 1]) / 2, y), (xs[i + 1] - 6, y))
        f.text((xs[i] + xs[i + 1]) / 2, y + 22, g[i], size=14)
    for i, x in enumerate(xs):
        f.el.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>'); f.text(x, y + 44, f"x_{{{i + 1}}}", size=14)
    for a, b, lab in ((2, 1, "−1"), (4, 3, "−3")):
        xa, xb = xs[a], xs[b]
        f.path(f"M{xa},{y - 6} C{xa},{y - 70} {xb},{y - 70} {xb},{y - 6}", color=BLUE)
        mx = (xa + xb) / 2; f.arrow(mx + 6, y - 51, mx - 6, y - 51, color=BLUE, head=8); f.text(mx, y - 62, lab, size=15, color=BLUE)
    F["sfg_mason"] = f
    # Reverse-biased photodiode with load resistor
    f = Fig(400, 210, dx=30)
    f.batt(60, 40, 170, "V_{R}"); f.wire((60, 40), (140, 40)); f.diode(220, 40, 140, 40); f.wire((220, 40), (280, 40))
    f.res(280, 40, 280, 170, "R_{L}"); f.wire((280, 170), (60, 170))
    for dx in (0, 18):
        f.arrow(150 + dx, -0 + 2, 168 + dx, 24, color=RED, head=7)
    f.text(130, 18, "light", "end", 13, color=RED)
    f.arrow(160, 64, 200, 64, head=8); f.text(180, 82, "I_{ph}", size=14)
    F["photodiode"] = f
    # π network two-port
    f = Fig(440, 190)
    f.term(40, 40, "1", "left"); f.term(40, 160, "1′", "left"); f.term(400, 40, "2"); f.term(400, 160, "2′")
    f.wire((44, 40), (130, 40)); f.res(130, 40, 310, 40, "3 Ω"); f.wire((310, 40), (396, 40)); f.wire((44, 160), (396, 160))
    f.res(130, 40, 130, 160, "6 Ω"); f.res(310, 40, 310, 160, "6 Ω")
    for x in (130, 310): f.dot(x, 40); f.dot(x, 160)
    F["pi_net"] = f
    # Bridge network
    f = Fig(470, 250)
    f.wire((60, 70), (60, 200), (420, 200), (420, 70))
    f.battH(200, 280, 200, "12 V")
    f.res(60, 70, 240, 30, None); f.res(60, 70, 240, 110, None)
    f.res(240, 30, 420, 70, None); f.res(240, 110, 420, 70, None)
    f.res(240, 30, 240, 110, "4.7 kΩ")
    for x, y_, s in ((118, 30, "3 kΩ"), (362, 30, "3 kΩ"), (118, 124, "3 kΩ"), (362, 124, "3 kΩ")):
        f.text(x, y_, s, size=14)
    for x, y_ in ((60, 70), (420, 70), (240, 30), (240, 110)): f.dot(x, y_)
    F["bridge"] = f
    # RC network
    f = Fig(440, 200, dx=30)
    f.batt(60, 40, 170, "24 V"); f.wire((60, 40), (90, 40)); f.res(90, 40, 230, 40, "20 Ω"); f.wire((230, 40), (360, 40))
    f.res(260, 40, 260, 170, "60 Ω"); f.cap(360, 40, 360, 170, "0.004 F"); f.wire((360, 170), (60, 170))
    f.dot(260, 40); f.dot(260, 170)
    F["rc_net"] = f
    # Vab circuit
    f = Fig(420, 220)
    f.wire((60, 60), (200, 60)); f.isrc(60, 60, 180, "2 A", up=True); f.res(200, 60, 200, 180, "4 Ω")
    f.wire((60, 180), (340, 180)); f.dot(200, 60); f.dot(200, 180)
    f.wire((200, 60), (240, 60)); f.term(244, 60); f.text(244, 45, "a", bold=True, size=17)
    f.batt(340, 60, 180, "3 V", lab_left=False, plus_top=True); f.wire((340, 60), (300, 60)); f.term(296, 60); f.text(296, 45, "b", bold=True, size=17)
    f.dot(340, 180); f.ground(200, 180)
    F["vab"] = f
    # ---------------- added diagram questions (round 2)
    f = Fig(420, 210, dx=40)
    f.batt(60, 40, 170, "28 V"); f.wire((60, 40), (90, 40)); f.res(90, 40, 200, 40, "3 Ω"); f.wire((200, 40), (330, 40))
    f.res(220, 40, 220, 170, "6 Ω"); f.res(330, 40, 330, 170, "12 Ω"); f.wire((330, 170), (60, 170)); f.dot(220, 40); f.dot(220, 170)
    f.arrow(378, 80, 378, 130, head=8); f.text(386, 110, "I_{12}", "start", italic=True)
    F["sp28"] = f

    f = Fig(430, 200, dx=40)
    f.vsrc(60, 40, 160, "24 V"); f.res(60, 40, 180, 40, "4 Ω"); f.res(180, 40, 180, 160, "4 Ω"); f.res(180, 40, 310, 40, "2 Ω")
    f.wire((60, 160), (310, 160)); f.term(314, 40, "a"); f.term(314, 160, "b"); f.dot(180, 40); f.dot(180, 160)
    F["voc_isc"] = f

    f = Fig(420, 210, dx=50)
    f.batt(60, 40, 180, "120 V"); f.wire((60, 40), (100, 40)); f.cap(100, 40, 220, 40, "4 μF"); f.wire((220, 40), (360, 40))
    f.cap(260, 40, 260, 180, "6 μF"); f.cap(360, 40, 360, 180, "2 μF"); f.wire((360, 180), (60, 180)); f.dot(260, 40); f.dot(260, 180)
    F["caps3"] = f

    f = Fig(440, 190, dx=40)
    f.batt(60, 40, 150, "12 V"); hswitch(f, 60, 130, 40, "closes at t = 0"); f.res(130, 40, 250, 40, "6 Ω"); f.wire((250, 40), (300, 40))
    f.ind(300, 40, 300, 150, "3 H"); f.wire((300, 150), (60, 150)); f.arrow(160, 66, 215, 66, head=8); f.text(188, 86, "i(t)", italic=True)
    F["rl6"] = f

    f = Fig(480, 250, dx=30)
    ox, oy = 60, 210
    f.arrow(ox - 10, oy, 460, oy); f.arrow(ox, oy + 10, ox, 20); f.text(ox - 8, 30, "c(t)", "end", 13, italic=True); f.text(456, oy + 24, "t (s)", "end", 13)
    zeta, wn, sx, sy = 0.5, 10.0, 520.0, 130.0
    wd = wn * math.sqrt(1 - zeta ** 2); ph = math.acos(zeta)
    pts = []
    for i in range(0, 241):
        t = i * 0.0033
        c = 1 - math.exp(-zeta * wn * t) / math.sqrt(1 - zeta ** 2) * math.sin(wd * t + ph)
        pts.append(f"{ox + t * sx:.1f},{oy - c * sy:.1f}")
    f.el.append(f'<polyline points="{" ".join(pts)}" stroke="{BLUE}" stroke-width="3"/>')
    f.wire((ox, oy - sy), (450, oy - sy), dash=True, color="#999"); f.text(ox - 8, oy - sy + 5, "1", "end", 13)
    tp = math.pi / wd; yp = oy - 1.163 * sy
    f.wire((ox, yp), (ox + tp * sx, yp), dash=True, color=RED); f.wire((ox + tp * sx, yp), (ox + tp * sx, oy), dash=True, color=RED)
    f.text(ox - 8, yp + 5, "1.163", "end", 13, color=RED); f.text(ox + tp * sx, oy + 20, "0.363", size=13, color=RED)
    F["step"] = f

    f = Fig(400, 290)
    A, T, Bt, Rn = (80, 140), (200, 40), (200, 240), (320, 140)
    f.res(*A, *T); f.res(*T, *Rn); f.res(*A, *Bt); f.res(*Bt, *Rn)
    f.text(120, 78, "P = 500 Ω", "end", 14); f.text(282, 78, "Q = 1000 Ω", "start", 14)
    f.text(120, 212, "R = ?", "end", 14, color=RED, bold=True); f.text(282, 212, "S = 120 Ω", "start", 14)
    f.wire((200, 40), (200, 110)); f.el.append(f'<circle cx="200" cy="140" r="20" fill="#fff"/>'); f.text(200, 146, "G", bold=True); f.wire((200, 160), (200, 240))
    f.wire(A, (40, 140), (40, 280), (140, 280)); f.battH(140, 260, 280); f.wire((260, 280), (360, 280), (360, 140), Rn)
    for p in (A, T, Bt, Rn): f.dot(*p)
    f.text(200, 128 - 20, "", size=12)
    F["wheat"] = f

    f = Fig(440, 385)
    x0, y0, s = 20, 20, 40
    cro_grid(f, x0, y0, 10, 8, s)
    cy = y0 + 4 * s
    pts = " ".join(f"{x0 + i:.1f},{cy - 3 * s * math.sin(2 * math.pi * i / (4 * s)):.1f}" for i in range(0, 10 * s + 1, 2))
    f.el.append(f'<polyline points="{pts}" stroke="#7CFFB2" stroke-width="3"/>')
    f.text(220, 372, "Time/div = 0.5 ms    Volts/div = 2 V", size=14, bold=True)
    F["cro"] = f

    f = Fig(440, 190, dx=40)
    f.batt(60, 40, 150, "5 V"); f.wire((60, 40), (90, 40)); f.diode(90, 40, 170, 40, "Si"); f.diode(170, 40, 250, 40, "Si")
    f.res(250, 40, 350, 40, "1 kΩ"); f.wire((350, 40), (380, 40), (380, 150), (60, 150)); f.arrow(260, 70, 320, 70, head=8); f.text(290, 90, "I", italic=True)
    F["diodes2"] = f

    f = Fig(440, 300, dx=20)
    f.wire((60, 30), (330, 30)); f.text(200, 20, "V_{CC} = 12 V", bold=True)
    f.res(120, 30, 120, 150, "R_{1} = 40 kΩ"); f.res(120, 150, 120, 270, "R_{2} = 10 kΩ"); f.wire((120, 150), (232, 150))
    f.res(272, 30, 272, 120, "R_{C} = 2 kΩ"); f.npn(260, 150); f.res(272, 180, 272, 270, "R_{E} = 1 kΩ")
    f.wire((120, 270), (272, 270)); f.ground(200, 270); f.dot(120, 150); f.dot(120, 30); f.dot(272, 30)
    f.text(330, 160, "β large", "start", 14, color=BLUE); f.text(330, 182, "V_{BE} = 0.7 V", "start", 13, color=BLUE)
    F["vdb"] = f

    f = Fig(420, 220, dx=20)
    f.opamp(200, 110); f.term(60, 125, None); f.text(52, 130, "v_{i}", "end", italic=True, bold=True); f.wire((64, 125), (200, 125))
    f.wire((200, 95), (160, 95), (160, 140)); f.res(160, 140, 160, 200, "R_{1} = 10 kΩ"); f.ground(160, 200)
    f.wire((160, 95), (160, 40)); f.res(160, 40, 300, 40, "R_{f} = 40 kΩ"); f.wire((300, 40), (300, 110)); f.wire((260, 110), (350, 110)); f.dot(300, 110); f.dot(160, 95)
    f.term(354, 110, "v_{o}")
    F["noninv"] = f

    f = Fig(440, 220, dx=30)
    f.term(40, 50, None); f.term(40, 180, None); f.text(32, 120, "v_{i}", "end", italic=True, bold=True); f.text(32, 140, "10 V peak", "end", 12, color=BLUE)
    f.res(44, 50, 180, 50, "R"); f.wire((180, 50), (360, 50)); f.diode(250, 50, 250, 115); f.batt(250, 115, 180, "3 V", lab_left=False)
    f.wire((44, 180), (360, 180)); f.dot(250, 50); f.dot(250, 180); f.term(364, 50, None); f.term(364, 180, None)
    f.text(380, 120, "v_{o}", "start", italic=True, bold=True); f.text(268, 92, "Si", "start", 13)
    F["clipper"] = f

    f = Fig(440, 210)
    f.vsrc(50, 50, 170, "v_{s}"); f.text(20, 30, "20 V peak", "start", 12, color=BLUE)
    f.wire((50, 50), (120, 50)); f.diode(120, 50, 230, 50, "ideal"); f.wire((230, 50), (320, 50)); f.res(320, 50, 320, 170, "R_{L}")
    f.wire((320, 170), (50, 170)); f.text(370, 80, "+", bold=True); f.text(370, 160, "−", bold=True); f.text(376, 120, "V_{dc}", "start", italic=True)
    F["halfwave"] = f
    return F
