# Figures for Full Mock Test 2 (drawn with tools/mockfig.py).
from mockfig import Fig, INK, BLUE, RED, GREEN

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
    return F
