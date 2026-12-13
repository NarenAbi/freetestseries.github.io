# Figures for Full Mock Test 1 (drawn with tools/mockfig.py + tools/figkit2.py).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import hswitch, block, summer, zener_up, cro_grid
import math

def figs():
    F = {}
    # ---------------- Electric Circuits (8)
    f = Fig(440, 200, dx=40)
    f.vsrc(60, 40, 160, "12 V"); f.res(60, 40, 180, 40, "4 Ω"); f.res(180, 40, 180, 160, "12 Ω"); f.wire((180, 40), (320, 40))
    f.res(320, 40, 320, 160, "R_{L}"); f.arrow(298, 130, 346, 70, head=8); f.wire((320, 160), (60, 160)); f.dot(180, 40); f.dot(180, 160)
    F["mpt"] = f

    f = Fig(420, 220, dx=40)
    f.batt(60, 40, 190, "36 V"); f.wire((60, 40), (90, 40)); f.res(90, 40, 200, 40, "3 Ω"); f.res(200, 40, 330, 40, "6 Ω")
    f.wire((330, 40), (360, 40)); f.res(360, 40, 360, 190, "9 Ω"); f.wire((360, 190), (60, 190))
    f.dot(200, 40); f.wire((200, 40), (200, 95)); f.term(200, 99); f.text(186, 104, "X", "end", 16, bold=True)
    f.dot(360, 190); f.wire((360, 190), (300, 190)); f.dot(300, 190); f.wire((300, 190), (300, 145)); f.term(300, 141); f.text(286, 146, "Y", "end", 16, bold=True)
    F["series_xy"] = f

    f = Fig(360, 260)
    N = (180, 150)
    f.res(180, 40, *N); f.res(70, 220, *N); f.res(290, 220, *N); f.dot(*N)
    f.text(196, 92, "3 Ω", "start"); f.text(112, 176, "3 Ω", "end"); f.text(248, 176, "3 Ω", "start")
    f.term(180, 36); f.term(66, 224); f.term(294, 224)
    f.text(180, 22, "A", size=16, bold=True); f.text(50, 232, "B", "end", 16, bold=True); f.text(310, 232, "C", "start", 16, bold=True)
    F["star3"] = f

    f = Fig(440, 210, dx=40)
    f.vsrc(60, 40, 170, "20 V"); f.res(60, 40, 190, 40, "10 Ω"); f.wire((190, 40), (340, 40)); f.res(230, 40, 230, 170, "10 Ω")
    f.isrc(340, 40, 170, "1 A", lab_left=False); f.wire((60, 170), (340, 170)); f.dot(230, 40); f.dot(230, 170)
    f.text(292, 85, "+", bold=True); f.text(292, 150, "−", bold=True); f.text(298, 118, "V", "start", bold=True, italic=True, color=RED)
    F["superpos"] = f

    f = Fig(440, 190, dx=40)
    f.batt(60, 40, 150, "12 V"); hswitch(f, 60, 130, 40, "closes at t = 0"); f.res(130, 40, 250, 40, "4 Ω"); f.wire((250, 40), (300, 40))
    f.ind(300, 40, 300, 150, "2 H"); f.wire((300, 150), (60, 150)); f.arrow(160, 66, 215, 66, head=8); f.text(188, 86, "i(t)", italic=True)
    F["rl_step"] = f

    f = Fig(430, 190, dx=60)
    f.vsrc(60, 40, 150, "100 V AC"); f.wire((60, 40), (100, 40)); f.res(100, 40, 220, 40, "3 Ω"); f.ind(220, 40, 340, 40, "X_{L} = 4 Ω")
    f.wire((340, 40), (370, 40), (370, 150), (60, 150))
    F["rl_series"] = f

    f = Fig(460, 220)
    ox, oy = 50, 110
    f.arrow(ox, oy, 440, oy); f.arrow(ox, 200, ox, 20); f.text(ox - 8, 30, "v (V)", "end", 13); f.text(436, oy + 22, "t", "end", 13, italic=True)
    s = 90; hi, lo = 40, 180
    d = f"M{ox},{hi} " + " ".join(f"L{ox + (2 * k + 1) * s},{hi} L{ox + (2 * k + 1) * s},{lo} L{ox + (2 * k + 2) * s},{lo} L{ox + (2 * k + 2) * s},{hi}" for k in range(2))
    f.path(d, BLUE, 3); f.text(ox - 8, hi + 5, "+10", "end", 13); f.text(ox - 8, lo + 5, "−10", "end", 13)
    f.text(ox + s, hi - 8, "T/2", size=13, italic=True); f.text(ox + 2 * s, hi - 8, "T", size=13, italic=True)
    F["square"] = f

    f = Fig(380, 270)
    P = {1: (60, 60), 2: (190, 60), 3: (320, 60), 4: (60, 210), 5: (190, 210), 6: (320, 210)}
    for a, b in ((1, 2), (2, 3), (4, 5), (5, 6), (1, 4), (2, 5), (3, 6), (1, 5), (2, 6)):
        f.wire(P[a], P[b], color=BLUE, w=2.5)
    for k, (x, y) in P.items():
        f.el.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}"/>'); f.text(x, y + 5, str(k), size=14, bold=True)
    F["graph6"] = f

    # ---------------- Measurements (2)
    f = Fig(420, 210, dx=20)
    f.term(40, 60, None); f.wire((44, 60), (120, 60)); f.arrow(60, 46, 100, 46, head=8); f.text(80, 34, "I = 1 A", bold=True)
    f.wire((120, 60), (120, 40), (180, 40)); f.el.append(f'<circle cx="210" cy="40" r="22" fill="#fff"/>'); f.text(210, 46, "G", bold=True)
    f.wire((232, 40), (300, 40), (300, 60)); f.text(210, 82, "10 Ω, 1 mA FSD", size=13, color=BLUE)
    f.wire((120, 60), (120, 130), (160, 130)); f.res(160, 130, 260, 130, "R_{sh} = ?"); f.wire((260, 130), (300, 130), (300, 60))
    f.dot(120, 60); f.dot(300, 60); f.wire((300, 60), (376, 60)); f.term(380, 60, None)
    F["shunt"] = f

    f = Fig(300, 250)
    cx, cy, A = 150, 125, 90
    pts = " ".join(f"{cx + A * math.sin(t / 50):.1f},{cy - A * math.sin(2 * t / 50):.1f}" for t in range(0, 316))
    f.el.append(f'<rect x="30" y="20" width="240" height="210" rx="10" fill="#0f2a22"/>')
    f.wire((40, cy), (260, cy), color="#2f6b55", w=1); f.wire((cx, 28), (cx, 222), color="#2f6b55", w=1)
    f.el.append(f'<polyline points="{pts}" stroke="#7CFFB2" stroke-width="3"/>')
    F["lissajous"] = f

    # ---------------- Control (2)
    f = Fig(560, 170)
    f.arrow(20, 70, 76, 70); f.text(30, 58, "R(s)", italic=True); summer(f, 90, 70)
    f.arrow(104, 70, 150, 70); block(f, 150, 70, 80, 44, "G_{1}"); f.arrow(230, 70, 280, 70); block(f, 280, 70, 80, 44, "G_{2}")
    f.wire((360, 70), (480, 70)); f.arrow(450, 70, 540, 70); f.text(520, 58, "C(s)", italic=True); f.dot(450, 70)
    f.wire((450, 70), (450, 135), (360, 135)); block(f, 280, 135, 80, 40, "H"); f.wire((280, 135), (90, 135)); f.arrow(90, 135, 90, 84)
    F["block"] = f

    f = Fig(460, 250, dx=20)
    ox, oy = 60, 210
    f.arrow(ox - 10, oy, 440, oy); f.arrow(ox, oy + 10, ox, 20); f.text(ox - 8, 30, "dB", "end", 13); f.text(436, oy + 38, "ω (log)", "end", 13)
    x1, x10, x100 = 120, 260, 400
    y20 = 70; slope20 = 70   # 20 dB per decade = 70 px
    yz = y20 + slope20  # 0 dB at ω = 10
    f.wire((ox, yz), (430, yz), dash=True, color="#999"); f.text(ox - 8, yz + 5, "0", "end", 13)
    f.wire((ox, y20), (x1, y20), dash=True, color="#999"); f.text(ox - 8, y20 + 5, "20", "end", 13)
    f.wire((x1 - 40, y20 - 40 * slope20 / 140), (x10, yz), color=BLUE, w=3); f.wire((x10, yz), (330, oy), color=BLUE, w=3)
    for x, l in ((x1, "1"), (x10, "10"), (x100, "100")):
        f.wire((x, oy), (x, oy - 6)); f.text(x, oy + 20, l, size=13)
    f.wire((x1, oy), (x1, y20), dash=True, color="#999"); f.wire((x10, oy), (x10, yz), dash=True, color="#999")
    f.text(150, 60, "−20 dB/dec", "start", 13, color=BLUE); f.text(312, yz + 30, "−40 dB/dec", "start", 13, color=BLUE)
    F["bode"] = f

    # ---------------- Analog electronics (6)
    f = Fig(400, 190, dx=40)
    f.batt(60, 40, 150, "10 V"); f.wire((60, 40), (110, 40)); f.diode(110, 40, 200, 40, "Si"); f.wire((200, 40), (230, 40))
    f.res(230, 40, 330, 40, "1 kΩ"); f.wire((330, 40), (360, 40), (360, 150), (60, 150)); f.arrow(240, 70, 300, 70, head=8); f.text(270, 90, "I", italic=True)
    F["diode_series"] = f

    f = Fig(470, 260)
    f.vsrc(50, 70, 190, "v_{s}"); f.text(28, 30, "20 V peak", "start", 12, color=BLUE)
    T, Bm, L, R = (200, 40), (200, 220), (130, 130), (270, 130)
    f.wire((50, 70), (50, 40), T); f.wire((50, 190), (50, 220), (92, 220)); f.path("M92,220 A8,8 0 0 1 108,220"); f.wire((108, 220), Bm)
    f.diode(130, 130, 200, 40); f.diode(200, 220, 270, 130); f.diode(130, 130, 200, 220); f.diode(200, 40, 270, 130)
    f.wire((270, 130), (380, 130), (380, 150)); f.res(380, 150, 380, 230, "R_{L}"); f.wire((380, 230), (380, 245), (100, 245), (100, 130), (130, 130))
    for p in (T, Bm, L, R): f.dot(*p)
    f.text(425, 140, "+", bold=True); f.text(425, 235, "−", bold=True)
    F["bridge_rect"] = f

    f = Fig(430, 220, dx=40)
    f.batt(60, 40, 180, "20 V"); f.wire((60, 40), (90, 40)); f.res(90, 40, 210, 40, "R_{S} = 500 Ω"); f.wire((210, 40), (340, 40))
    zener_up(f, 240, 40, 180, "V_{Z} = 10 V"); f.res(340, 40, 340, 180, "2 kΩ"); f.wire((340, 180), (60, 180)); f.dot(240, 40); f.dot(240, 180)
    F["zener"] = f

    f = Fig(440, 280, dx=20)
    f.wire((60, 30), (300, 30)); f.text(180, 20, "V_{CC} = 10 V", bold=True)
    f.res(120, 30, 120, 150, "R_{B} = 465 kΩ"); f.wire((120, 150), (232, 150))
    f.res(272, 30, 272, 120, "R_{C} = 2 kΩ"); f.npn(260, 150); f.wire((272, 180), (272, 240)); f.ground(272, 240)
    f.text(310, 200, "β = 100", "start", 14, color=BLUE); f.text(310, 222, "Si (V_{BE} = 0.7 V)", "start", 13, color=BLUE)
    f.dot(120, 30); f.dot(272, 30)
    F["bjt_fixed"] = f

    f = Fig(420, 220, dx=20)
    f.opamp(200, 110); f.term(30, 95, None); f.text(24, 100, "v_{i}", "end", italic=True, bold=True)
    f.res(34, 95, 150, 95, "10 kΩ"); f.wire((150, 95), (200, 95)); f.dot(170, 95)
    f.wire((170, 95), (170, 40)); f.res(170, 40, 290, 40, "100 kΩ"); f.wire((290, 40), (290, 110)); f.wire((260, 110), (350, 110)); f.dot(290, 110)
    f.term(354, 110, "v_{o}"); f.wire((200, 125), (180, 125), (180, 170)); f.ground(180, 170)
    F["inverting"] = f

    f = Fig(440, 240, dx=40)
    f.opamp(230, 130)
    for y, v in ((70, "1 V"), (130, "2 V")):
        f.term(40, y, None); f.text(32, y + 5, v, "end", bold=True); f.res(44, y, 160, y, "10 kΩ"); f.wire((160, y), (190, y))
    f.wire((190, 70), (190, 130)); f.wire((190, 115), (230, 115)); f.dot(190, 115); f.wire((190, 130), (190, 115))
    f.wire((190, 70), (190, 30)); f.res(190, 30, 320, 30, "20 kΩ"); f.wire((320, 30), (320, 130)); f.wire((290, 130), (370, 130)); f.dot(320, 130)
    f.term(374, 130, "v_{o}"); f.wire((230, 145), (215, 145), (215, 200)); f.ground(215, 200); f.dot(190, 70)
    F["summing"] = f
    return F
