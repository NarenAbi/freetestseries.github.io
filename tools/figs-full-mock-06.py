# Figures for Full Mock Test 6 (same kinds of diagrams as the model paper, new values).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import block, summer
import math


def figs():
    F = {}
    # ---------- DC-DC converter block (renewable)
    f = Fig(520, 170, dx=40)
    f.batt(60, 60, 130, None, lab_left=False)
    f.text(30, 88, "Input", "end", 13); f.text(30, 104, "voltage", "end", 13)
    f.wire((60, 60), (60, 50), (190, 50)); f.wire((60, 130), (60, 140), (190, 140))
    f.arrow(80, 36, 130, 36); f.text(136, 40, "I/P current", "start", 13)
    f.el.append('<rect x="190" y="40" width="120" height="110" rx="6" fill="#eef3ff" stroke="#1b2333" stroke-width="2"/>')
    f.text(250, 92, "DC/DC", size=15, bold=True); f.text(250, 112, "converter", size=14)
    f.wire((310, 60), (380, 60)); f.wire((310, 130), (380, 130))
    f.el.append('<rect x="380" y="70" width="80" height="50" rx="4" fill="#fff" stroke="#1b2333" stroke-width="2"/>')
    f.text(420, 100, "DC load", size=13)
    f.wire((380, 60), (420, 60), (420, 70)); f.wire((380, 130), (420, 130), (420, 120))
    f.arrow(330, 36, 380, 36); f.text(386, 40, "O/P current", "start", 13)
    f.text(470, 92, "Output", "start", 13); f.text(470, 108, "voltage", "start", 13)
    F["dcdc"] = f

    # ---------- Non-inverting op-amp
    f = Fig(420, 210)
    f.opamp(200, 110)
    f.wire((200, 95), (150, 95)); f.dot(150, 95)
    f.res(60, 95, 150, 95, "R"); f.ground(60, 95)
    f.wire((150, 95), (150, 40)); f.res(150, 40, 290, 40, "3R"); f.wire((290, 40), (290, 110)); f.dot(290, 110)
    f.wire((260, 110), (350, 110)); f.term(354, 110, "V_{o}")
    f.wire((200, 125), (170, 125), (170, 150)); f.batt(170, 150, 190, "+2 V"); f.ground(170, 190)
    F["noninv"] = f

    # ---------- Lag network
    f = Fig(430, 230)
    f.term(50, 50); f.term(50, 190); f.term(380, 50); f.term(380, 190)
    f.res(50, 50, 220, 50, "R_{1}"); f.wire((220, 50), (380, 50)); f.dot(260, 50)
    f.res(260, 50, 260, 120, "R_{2}"); f.cap(260, 130, 260, 175, None); f.wire((260, 120), (260, 130)); f.wire((260, 175), (260, 190))
    f.text(282, 158, "C", "start", 15, bold=True)
    f.wire((50, 190), (380, 190)); f.dot(260, 190)
    f.arrow(80, 170, 80, 70); f.text(90, 125, "V_{1}(s)", "start", 15)
    f.arrow(350, 170, 350, 70); f.text(340, 125, "V_{2}(s)", "end", 15)
    F["lagnet"] = f

    # ---------- Op-amp with impedances (transfer function)
    f = Fig(560, 250)
    f.term(40, 120); f.text(32, 112, "V_{i}", "end", 15, italic=True)
    f.wire((44, 120), (90, 120)); f.dot(90, 120)
    f.wire((90, 120), (90, 80), (130, 80)); f.cap(130, 80, 210, 80, "C_{1} = 1 F"); f.wire((210, 80), (250, 80), (250, 120))
    f.wire((90, 120), (90, 160), (130, 160)); f.res(130, 160, 210, 160, None); f.text(170, 192, "R_{1} = 1 Ω", size=14)
    f.wire((210, 160), (250, 160), (250, 120)); f.dot(250, 120)
    f.wire((250, 120), (320, 120)); f.dot(290, 120)
    f.opamp(320, 135)
    f.wire((320, 150), (300, 150), (300, 175)); f.ground(300, 175)
    f.wire((290, 120), (290, 45), (320, 45)); f.res(320, 45, 390, 45, "R_{2} = 2 Ω"); f.cap(390, 45, 440, 45, None)
    f.text(415, 22, "C_{2} = 0.5 F", "start", 14); f.wire((440, 45), (460, 45), (460, 135)); f.dot(460, 135)
    f.wire((380, 135), (500, 135)); f.term(504, 135, "V_{o}")
    F["opamp_tf"] = f

    # ---------- Block diagram (two loops)
    f = Fig(640, 200)
    f.text(20, 112, "R(s)", "start", 15, italic=True); f.arrow(20, 120, 86, 120); summer(f, 100, 120, signs=("+", "")); f.text(86, 100, "−", size=16, bold=True)
    f.arrow(114, 120, 160, 120); block(f, 160, 120, 90, 46, "1/(s + 2)")
    f.arrow(250, 120, 306, 120); summer(f, 320, 120)
    f.wire((334, 120), (370, 120)); f.dot(370, 120); f.arrow(370, 120, 410, 120)
    block(f, 410, 120, 90, 46, "1/(s + 5)"); f.arrow(500, 120, 610, 120); f.text(610, 110, "C(s)", "end", 15, italic=True)
    f.dot(560, 120)
    f.wire((370, 120), (370, 40), (100, 40)); f.arrow(100, 40, 100, 106); f.text(236, 32, "1", size=14)
    f.wire((560, 120), (560, 180), (320, 180)); f.arrow(320, 180, 320, 134); f.text(440, 174, "1", size=14)
    F["blocks"] = f

    # ---------- Coupled coils, series opposing
    f = Fig(460, 150)
    f.term(30, 100); f.wire((34, 100), (90, 100)); f.ind(90, 100, 190, 100); f.wire((190, 100), (250, 100))
    f.ind(250, 100, 350, 100); f.wire((350, 100), (420, 100)); f.term(424, 100)
    f.dot(100, 84, 4.5); f.dot(342, 84, 4.5)
    f.text(140, 130, "A", size=15, bold=True); f.text(300, 130, "B", size=15, bold=True)
    f.text(120, 70, "X_{L1}", size=14); f.text(330, 70, "X_{L2}", size=14)
    f.path("M150,72 Q220,10 290,72", color=BLUE); f.arrow(284, 64, 292, 74, color=BLUE, head=8); f.arrow(156, 64, 148, 74, color=BLUE, head=8)
    f.text(220, 30, "X_{M}", size=14, color=BLUE)
    F["coils"] = f

    # ---------- SCR latching
    f = Fig(440, 190, dx=40)
    f.batt(60, 50, 160, "200 V"); f.wire((60, 50), (60, 40), (120, 40)); f.ind(120, 40, 220, 40, "0.5 H")
    f.wire((220, 40), (260, 40)); f.diode(260, 40, 320, 40); f.wire((320, 40), (380, 40), (380, 160), (60, 160))
    f.wire((308, 50), (318, 72)); f.text(322, 82, "G", "start", 13, bold=True)
    f.arrow(150, 62, 190, 62, color=RED, head=8); f.text(198, 67, "i", "start", 15, italic=True, color=RED)
    F["scr"] = f

    # ---------- Maxwell L-C bridge (diamond)
    f = Fig(460, 360)
    T, L_, R_, B = (230, 40), (70, 170), (390, 170), (230, 300)
    def mid(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    a, b, c = mid(T, L_, 0.15), mid(T, L_, 0.5), mid(T, L_, 0.85)
    f.wire(T, a); f.ind(a[0], a[1], b[0], b[1]); f.res(b[0], b[1], c[0], c[1]); f.wire(c, L_)
    f.text(120, 80, "L", size=15, bold=True); f.text(96, 140, "R", size=15, bold=True)
    a, b = mid(T, R_, 0.25), mid(T, R_, 0.75); f.wire(T, a); f.res(a[0], a[1], b[0], b[1]); f.wire(b, R_)
    f.text(330, 92, "R_{2} = 500 Ω", "start", 14)
    a, b = mid(L_, B, 0.25), mid(L_, B, 0.75); f.wire(L_, a); f.res(a[0], a[1], b[0], b[1]); f.wire(b, B)
    f.text(120, 262, "R_{3} = 300 Ω", "end", 14)
    a, b = mid(R_, B, 0.2), mid(R_, B, 0.8)
    f.wire(R_, a); f.wire(b, B)
    p1, p2 = (a[0] - 14, a[1] - 14), (b[0] - 14, b[1] - 14); q1, q2 = (a[0] + 14, a[1] + 14), (b[0] + 14, b[1] + 14)
    f.wire(a, p1); f.wire(a, q1); f.wire(b, p2); f.wire(b, q2)
    pm1, pm2 = mid(p1, p2, 0.4), mid(p1, p2, 0.6); f.wire(p1, pm1); f.cap(pm1[0], pm1[1], pm2[0], pm2[1]); f.wire(pm2, p2)
    f.res(q1[0], q1[1], q2[0], q2[1])
    f.text(258, 250, "C_{4} = 0.4 μF", "end", 14); f.text(346, 270, "R_{4} = 750 Ω", "start", 14)
    for p in (T, L_, R_, B): f.dot(*p)
    f.wire(L_, (170, 170)); f.wire((290, 170), R_)
    f.el.append('<circle cx="230" cy="170" r="20" fill="#fff"/>'); f.text(230, 176, "D", size=15, bold=True)
    f.wire((170, 170), (210, 170)); f.wire((250, 170), (290, 170))
    f.wire(T, (230, 12), (440, 12), (440, 154)); f.wire((440, 186), (440, 340), (230, 340), B)
    f.el.append('<circle cx="440" cy="170" r="16" fill="#fff"/>'); f.path("M430,170 q5,-8 10,0 t10,0")
    F["maxwell"] = f

    # ---------- Delta to wye
    f = Fig(560, 230)
    a, b, c = (120, 30), (30, 190), (210, 190)
    f.res(*a, *b); f.res(*a, *c); f.res(*b, *c)
    f.text(56, 104, "10 Ω", "end", 14); f.text(184, 104, "10 Ω", "start", 14); f.text(120, 222, "5 Ω", size=14)
    for p, s, dx, dy in ((a, "a", 0, -10), (b, "b", -12, 6), (c, "c", 12, 6)):
        f.dot(*p); f.text(p[0] + dx, p[1] + dy, s, size=15, bold=True)
    f.arrow(250, 120, 310, 120, head=10)
    O = (440, 130); A, B2, C2 = (440, 30), (350, 200), (530, 200)
    f.res(*A, *O); f.res(*B2, *O); f.res(*O, *C2); f.dot(*O)
    f.text(456, 84, "R_{1}", "start", 14); f.text(384, 152, "R_{2}", "end", 14); f.text(500, 150, "R_{3}", "start", 14)
    for p, s, dx, dy in ((A, "a", 0, -8), (B2, "b", -12, 6), (C2, "c", 12, 6)):
        f.dot(*p); f.text(p[0] + dx, p[1] + dy, s, size=15, bold=True)
    F["delta_wye"] = f

    # ---------- T network for Z parameters
    f = Fig(500, 200)
    f.term(40, 50, None); f.term(460, 50, None); f.term(40, 170, None); f.term(460, 170, None)
    f.res(44, 50, 230, 50, "4 kΩ"); f.res(230, 50, 456, 50, "6 kΩ"); f.dot(230, 50)
    f.res(230, 50, 230, 170, "10 kΩ"); f.wire((44, 170), (456, 170)); f.dot(230, 170)
    f.arrow(70, 40, 100, 40, color=RED, head=8); f.text(85, 30, "I_{1}", color=RED, size=14)
    f.arrow(430, 40, 400, 40, color=RED, head=8); f.text(415, 30, "I_{2}", color=RED, size=14)
    f.text(30, 115, "V_{1}", "end", 15); f.text(470, 115, "V_{2}", "start", 15)
    f.text(30, 70, "+", "end", 15, bold=True); f.text(30, 165, "−", "end", 15, bold=True)
    f.text(470, 70, "+", "start", 15, bold=True); f.text(470, 165, "−", "start", 15, bold=True)
    F["tnet"] = f

    # ---------- RC switching
    f = Fig(440, 190, dx=40)
    f.batt(60, 50, 160, "200 V"); f.wire((60, 50), (60, 40), (100, 40))
    f.el.append('<circle cx="106" cy="40" r="4" fill="#fff"/><circle cx="150" cy="40" r="4" fill="#fff"/>')
    f.wire((110, 38), (146, 22)); f.text(128, 16, "S (t = 0)", size=13, italic=True)
    f.wire((154, 40), (180, 40)); f.res(180, 40, 270, 40, "R = 1 MΩ"); f.wire((270, 40), (300, 40))
    f.cap(300, 40, 340, 40, None); f.text(320, 22, "C = 2 μF", size=14)
    f.wire((340, 40), (380, 40), (380, 160), (60, 160))
    F["rc"] = f

    # ---------- Series RLC with AC source
    f = Fig(420, 200)
    f.wire((60, 40), (80, 40)); f.res(80, 40, 160, 40, "10 Ω"); f.ind(180, 40, 260, 40, "0.1 H"); f.wire((160, 40), (180, 40))
    f.wire((260, 40), (290, 40)); f.cap(290, 40, 330, 40, None); f.text(310, 20, "10 μF", size=14); f.wire((330, 40), (360, 40))
    f.wire((60, 40), (60, 160), (190, 160)); f.wire((230, 160), (360, 160), (360, 40))
    f.el.append('<circle cx="210" cy="160" r="20" fill="#fff"/>'); f.path("M198,160 q6,-10 12,0 t12,0")
    f.text(210, 196, "100 V (rms)", size=14)
    F["rlc"] = f

    # ---------- Norton circuit
    f = Fig(460, 220)
    f.wire((70, 40), (400, 40)); f.wire((70, 190), (400, 190))
    f.res(70, 40, 70, 110, None); f.text(56, 80, "3 Ω", "end", 14); f.batt(70, 125, 175, "3 V"); f.wire((70, 110), (70, 125)); f.wire((70, 175), (70, 190))
    f.isrc(190, 40, 190, "4 A", up=False, lab_left=False)
    f.res(290, 40, 290, 190, "2 Ω")
    for p in ((190, 40), (190, 190), (290, 40), (290, 190)): f.dot(*p)
    f.term(404, 40, "A"); f.term(404, 190, "B")
    f.arrow(380, 70, 380, 160, color=RED, head=8); f.text(370, 120, "I_{N}", "end", 14, color=RED)
    f.wire((400, 40), (400, 190), dash=True, color=RED)
    F["norton"] = f

    # ---------- Ladder with current source
    f = Fig(560, 200)
    f.wire((60, 40), (500, 40)); f.wire((60, 170), (500, 170))
    f.isrc(60, 40, 170, "15 A", lab_left=True)
    f.res(150, 40, 150, 170, "6 Ω")
    f.res(150, 40, 280, 40, "2 Ω"); f.res(280, 40, 280, 170, "6 Ω")
    f.res(280, 40, 420, 40, "8 Ω"); f.res(500, 40, 500, 170, "4 Ω")
    f.wire((420, 40), (500, 40))
    for p in ((150, 40), (150, 170), (280, 40), (280, 170)): f.dot(*p)
    F["ladder"] = f

    # ---------- Superposition with dependent source
    f = Fig(500, 210)
    f.vsrc(60, 50, 170, "12 V")
    f.wire((60, 50), (100, 50)); f.res(100, 50, 190, 50, "4 Ω"); f.wire((190, 50), (220, 50))
    f.el.append('<polygon points="220,50 245,30 270,50 245,70" fill="#fff"/>')
    f.text(232, 55, "−", size=14, bold=True); f.text(258, 55, "+", size=14, bold=True); f.text(245, 92, "3V_{x}", size=14)
    f.wire((270, 50), (330, 50)); f.dot(330, 50)
    f.res(330, 50, 330, 170, None); f.text(318, 115, "1 Ω", "end", 14); f.text(348, 92, "+", "start", 14, bold=True)
    f.text(348, 117, "V_{x}", "start", 14); f.text(348, 150, "−", "start", 14, bold=True)
    f.wire((330, 50), (430, 50)); f.isrc(430, 50, 170, "3 A", lab_left=False)
    f.wire((60, 170), (430, 170)); f.dot(330, 170)
    f.arrow(110, 72, 150, 72, color=RED, head=8); f.text(130, 92, "i", size=15, italic=True, color=RED)
    F["superpos"] = f

    # ---------- Two sources in parallel with load
    f = Fig(460, 230)
    f.wire((70, 40), (360, 40)); f.wire((70, 200), (360, 200))
    f.vsrc(70, 40, 110, "12 V"); f.res(70, 110, 70, 200, None); f.text(56, 160, "4 Ω", "end", 14)
    f.vsrc(200, 40, 110, "20 V"); f.res(200, 110, 200, 200, None); f.text(186, 160, "4 Ω", "end", 14)
    f.res(330, 40, 330, 200, "2 Ω"); f.wire((330, 40), (360, 40)); f.wire((330, 200), (360, 200))
    for p in ((200, 40), (200, 200), (330, 40), (330, 200)): f.dot(*p)
    f.term(364, 40, "A"); f.term(364, 200, "B")
    F["millman"] = f
    return F
