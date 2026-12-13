# Figures for Full Mock Test 3 (drawn with tools/mockfig.py).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

def figs():
    F = {}
    # Q43-type: capacitor with initial voltage discharging into 3 kΩ ∥ 1.5 kΩ when switch closes
    f = Fig(430, 190, dx=50)
    f.wire((60, 30), (330, 30)); f.wire((60, 160), (330, 160))
    f.res(60, 30, 60, 160, None); f.text(45, 100, "3 kΩ", "end"); f.res(330, 30, 330, 160, "1.5 kΩ")
    f.switch(195, 30, 195, 88); f.cap(195, 88, 195, 160, "10 μF", off=(4, 0))
    f.text(150, 85, "+", size=17, bold=True); f.text(150, 140, "−", size=17, bold=True); f.text(150, 112, "v", italic=True)
    f.arrow(305, 70, 305, 108, head=8); f.text(296, 95, "i", "end", italic=True)
    f.dot(195, 30); f.dot(195, 160)
    F["rc_discharge"] = f
    # Q46-type: unit step applied to series RC
    f = Fig(400, 190)
    f.vsrc(60, 40, 160, "u(t)"); f.wire((60, 40), (160, 40)); f.res(160, 40, 260, 40, "R"); f.wire((260, 40), (320, 40))
    f.cap(320, 40, 320, 160, "C", off=(4, 0)); f.wire((320, 160), (60, 160))
    f.arrow(180, 62, 230, 62, head=8); f.text(205, 80, "i(t)", italic=True)
    f.text(372, 72, "+", size=16, bold=True); f.text(372, 140, "−", size=16, bold=True); f.text(372, 108, "v_{C}", italic=True)
    F["rc_step"] = f
    # Q57-type: maximum power transfer network
    f = Fig(470, 200, dx=40)
    f.vsrc(50, 40, 160, "60 V"); f.wire((50, 40), (80, 40)); f.res(80, 40, 200, 40, "2 Ω"); f.wire((200, 40), (250, 40))
    f.res(250, 40, 250, 160, "12 Ω"); f.res(250, 40, 380, 40, "3 Ω"); f.term(390, 40, "A")
    f.wire((50, 160), (80, 160)); f.res(80, 160, 200, 160, "4 Ω", off=(0, 34)); f.wire((200, 160), (380, 160)); f.term(390, 160, "B")
    f.dot(250, 40); f.dot(250, 160)
    F["maxpower"] = f
    # Q59-type: voltage divider
    f = Fig(330, 300, dx=40)
    f.batt(60, 40, 260, "120 V"); f.wire((60, 40), (210, 40)); f.res(210, 40, 210, 110, "2 kΩ")
    f.res(210, 110, 210, 185, "6 kΩ"); f.res(210, 185, 210, 260, "4 kΩ"); f.wire((210, 260), (60, 260))
    f.wire((210, 110), (270, 110)); f.dot(210, 110); f.term(274, 110, "A")
    f.wire((210, 260), (270, 260)); f.dot(210, 260); f.term(274, 260, "B")
    F["divider"] = f
    # Q62-type: Thevenin resistance across a-b
    f = Fig(440, 270)
    f.wire((60, 30), (330, 30)); f.wire((60, 240), (330, 240))
    f.isrc(60, 30, 240, "10 A")
    f.res(160, 30, 160, 135, "20 Ω"); f.res(160, 135, 160, 240, "10 Ω")
    f.res(330, 30, 330, 135, "30 Ω"); f.res(330, 135, 330, 240, "40 Ω")
    f.wire((160, 135), (215, 135)); f.term(219, 135); f.text(219, 120, "a", bold=True)
    f.wire((330, 135), (275, 135)); f.term(271, 135); f.text(271, 120, "b", bold=True)
    f.dot(160, 135); f.dot(330, 135); f.dot(160, 30); f.dot(160, 240)
    F["thevenin_ab"] = f
    # Q65-type: short-circuit current
    f = Fig(500, 210, dx=40)
    f.batt(50, 40, 170, "30 V"); f.wire((50, 40), (70, 40)); f.res(70, 40, 170, 40, "4 Ω"); f.wire((170, 40), (440, 40))
    f.wire((50, 170), (70, 170)); f.res(70, 170, 170, 170, "2 Ω", off=(0, 34)); f.wire((170, 170), (440, 170))
    for x, l in ((210, "6 Ω"), (290, "3 Ω"), (370, "8 Ω")):
        f.res(x, 40, x, 170, l); f.dot(x, 40); f.dot(x, 170)
    f.wire((440, 40), (440, 170), w=3); f.arrow(458, 80, 458, 125, head=8); f.text(466, 108, "I_{SC}", "start", italic=True)
    F["isc"] = f
    # Q45-type: series RLC
    f = Fig(470, 170, dx=40)
    f.vsrc(50, 40, 140, "100 V"); f.wire((50, 40), (80, 40)); f.res(80, 40, 170, 40, "10 Ω"); f.ind(170, 40, 280, 40, "0.1 H")
    f.cap(280, 40, 380, 40, "10 μF"); f.wire((380, 40), (420, 40), (420, 140), (50, 140))
    f.text(235, 120, "variable frequency supply", size=13, color="#555")
    F["rlc_series"] = f
    # Q55-type: current division in parallel resistors
    f = Fig(430, 190)
    f.wire((30, 40), (380, 40)); f.wire((30, 160), (380, 160))
    f.arrow(30, 40, 75, 40, head=9); f.text(40, 28, "I = 12 A", "start")
    for x, l in ((130, "3 Ω"), (230, "6 Ω"), (330, "12 Ω")):
        f.res(x, 40, x, 160, l); f.dot(x, 40); f.dot(x, 160)
    f.term(30, 40); f.term(30, 160)
    F["current_div"] = f
    # Q86-type: (I) Bode magnitude plot, (II) Nyquist plot
    f = Fig(620, 240)
    f.arrow(40, 200, 290, 200); f.arrow(50, 210, 50, 20); f.text(28, 28, "dB"); f.text(280, 225, "log ω", "end")
    f.wire((70, 40), (150, 120), color=BLUE, w=3); f.wire((150, 120), (210, 120), color=BLUE, w=3); f.wire((210, 120), (270, 180), color=BLUE, w=3)
    f.text(118, 62, "−40 dB/dec", "start", 13, color=BLUE); f.text(248, 150, "−20 dB/dec", "start", 13, color=BLUE)
    f.text(165, 236, "System I", bold=True)
    ox, oy = 470, 120
    f.arrow(340, oy, 610, oy); f.arrow(ox, 220, ox, 20); f.text(606, oy + 22, "Re", "end"); f.text(ox + 8, 30, "Im", "start")
    f.path(f"M{ox + 110},{oy} C{ox + 110},{oy + 70} {ox + 20},{oy + 80} {ox - 20},{oy + 40} C{ox - 35},{oy + 25} {ox - 10},{oy + 5} {ox},{oy}", color=BLUE, w=3)
    f.dot(ox + 110, oy); f.text(ox + 110, oy - 10, "ω = 0"); f.text(ox - 8, oy - 10, "ω = ∞", "end")
    f.arrow(ox + 70, oy + 62, ox + 50, oy + 70, color=BLUE, head=10)
    f.text(ox, 236, "System II", bold=True)
    F["bode_nyquist"] = f
    # Q93-type: op-amp integrator
    f = Fig(470, 230)
    f.opamp(230, 110)
    f.wire((30, 95), (60, 95)); f.res(60, 95, 160, 95, "10 kΩ"); f.wire((160, 95), (230, 95)); f.dot(190, 95)
    f.wire((190, 95), (190, 35), (250, 35)); f.cap(250, 35, 320, 35, "10 μF"); f.wire((320, 35), (330, 35), (330, 110))
    f.wire((290, 110), (400, 110)); f.dot(330, 110); f.term(404, 110)
    f.wire((230, 125), (205, 125), (205, 175)); f.ground(205, 175)
    f.term(26, 95); f.text(26, 128, "v_{i} = +1 V (dc)", "start", 14)
    f.text(418, 116, "v_{o}", "start", 16, italic=True)
    F["integrator"] = f
    # Q98-type: signal flow graph
    f = Fig(640, 230)
    xs = [40, 130, 220, 310, 400, 490, 590]; y = 120
    for i in range(6):
        f.arrow(xs[i] + 6, y, (xs[i] + xs[i + 1]) / 2 + 6, y, head=8); f.wire(((xs[i] + xs[i + 1]) / 2, y), (xs[i + 1] - 6, y))
    for i, x in enumerate(xs):
        f.el.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>'); f.text(x + 12, y + 24, f"x_{{{i + 1}}}", size=14)
    def back(a, b, h, lab, ty):
        xa, xb = xs[a], xs[b]
        f.path(f"M{xa},{y - 6} C{xa},{y - h} {xb},{y - h} {xb},{y - 6}", color=BLUE)
        mx = (xa + xb) / 2; f.arrow(mx + 6, y - 0.75 * h + 4.5, mx - 6, y - 0.75 * h + 4.5, color=BLUE, head=8); f.text(mx, ty, lab, size=14, color=BLUE)
    back(2, 1, 60, "−H_{1}", y - 52)
    back(4, 3, 60, "−H_{2}", y - 52)
    xa, xb = xs[4], xs[1]
    f.path(f"M{xa},{y + 6} C{xa},{y + 120} {xb},{y + 120} {xb},{y + 6}", color=RED)
    mx = (xa + xb) / 2; f.arrow(mx + 6, y + 90, mx - 6, y + 90, color=RED, head=8); f.text(mx, y + 108, "−H_{4}", size=14, color=RED)
    x5 = xs[5]
    f.path(f"M{x5 - 4},{y - 6} C{x5 - 30},{y - 70} {x5 + 30},{y - 70} {x5 + 4},{y - 6}", color=GREEN)
    f.arrow(x5 - 4, y - 52, x5 + 4, y - 52, color=GREEN, head=8); f.text(x5, y - 64, "−H_{3}", size=14, color=GREEN)
    F["sfg"] = f
    # Q115-type: Perturb & Observe flowchart with four blank blocks
    f = Fig(600, 470)
    def box(x, y, w, h, s, rr=6, size=14):
        f.el.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{rr}" fill="#fff"/>'); f.text(x, y + 5, s, size=size)
    def dia(x, y, s):
        f.el.append(f'<polygon points="{x},{y - 24} {x + 62},{y} {x},{y + 24} {x - 62},{y}" fill="#fff"/>'); f.text(x, y + 5, s, size=14)
    box(300, 25, 110, 30, "Start", 15)
    f.arrow(300, 40, 300, 58)
    box(300, 92, 260, 66, "", 2)
    f.text(300, 82, "Measure V(k), I(k);  P(k) = V(k)·I(k)", size=13)
    f.text(300, 104, "ΔP = P(k) − P(k−1),  ΔV = V(k) − V(k−1)", size=13)
    f.arrow(300, 125, 300, 146); dia(300, 170, "ΔP > 0 ?")
    f.wire((238, 170), (150, 170)); f.arrow(150, 170, 150, 222); f.text(195, 162, "Yes", size=13)
    f.wire((362, 170), (450, 170)); f.arrow(450, 170, 450, 222); f.text(405, 162, "No", size=13)
    dia(150, 246, "ΔV > 0 ?"); dia(450, 246, "ΔV > 0 ?")
    for cx in (150, 450):
        f.wire((cx - 62, 246), (cx - 80, 246)); f.arrow(cx - 80, 246, cx - 80, 318)
        f.wire((cx + 62, 246), (cx + 80, 246)); f.arrow(cx + 80, 246, cx + 80, 318)
        f.text(cx - 76, 238, "Yes", "end", 13); f.text(cx + 76, 238, "No", "start", 13)
    for i, cx in enumerate((70, 230, 370, 530)):
        f.el.append(f'<rect x="{cx - 52}" y="318" width="104" height="36" rx="4" fill="#fff7d6" stroke="{RED}"/>'); f.text(cx, 341, f"Block {i + 1} ?", size=14, color=RED, bold=True)
        f.wire((cx, 354), (cx, 390))
    f.wire((70, 390), (530, 390)); f.arrow(300, 390, 300, 420); box(300, 438, 120, 30, "Return", 15)
    F["po_flow"] = f
    # Q135-type: transistor circuit with voltage across collector resistor
    f = Fig(470, 250)
    f.npn(170, 120)
    f.wire((182, 90), (182, 45), (360, 45)); f.res(360, 45, 360, 205, "2 kΩ", off=(0, 0)); f.wire((360, 205), (290, 205))
    f.battH(220, 290, 205, "12 V", plus_left=False); f.wire((220, 205), (182, 205), (182, 150))
    f.wire((142, 120), (60, 120), (60, 205), (95, 205)); f.battH(95, 160, 205, "2 V", plus_left=True); f.wire((160, 205), (182, 205)); f.dot(182, 205)
    f.arrow(430, 125, 430, 50, head=8); f.arrow(430, 125, 430, 200, head=8); f.text(437, 130, "4 V", "start", 15)
    f.arrow(300, 45, 260, 45, head=8); f.text(282, 35, "I_{C}", size=14)
    f.text(92, 110, "I_{B}", size=14)
    F["bjt"] = f
    # Q186-type: boost-converter switch voltage and inductor current
    f = Fig(560, 230)
    f.arrow(40, 200, 540, 200); f.arrow(50, 210, 50, 20); f.text(532, 222, "t", "end", 15, italic=True)
    T0, ton, T = 50, 200, 330
    f.wire((T0, 70), (ton, 70), (ton, 200), dash=False, color=INK)
    f.wire((T, 200), (T, 70), (T + 150, 70), (T + 150, 200), color=INK)
    f.wire((T0, 160), (ton, 110), (T, 160), (T + 150, 110), (T + 210, 135), color=BLUE, w=3)
    f.text(120, 60, "switch ON (gate pulse)", size=13); f.text(112, 158, "i_{L}", size=16, color=BLUE, italic=True)
    for x, s in ((T0, "0"), (ton, "t_{on}"), (T, "T")):
        f.wire((x, 200), (x, 206)); f.text(x, 222, s, size=15)
    f.wire((ton, 110), (ton, 200), dash=True, color="#888", w=1.5)
    F["boost_wave"] = f
    # Q190-type: chopper output waveform
    f = Fig(520, 200)
    f.arrow(40, 170, 500, 170); f.arrow(50, 180, 50, 20); f.text(28, 30, "v_{o}", italic=True); f.text(492, 192, "t (ms)", "end", 13)
    for k in range(3):
        x0 = 50 + k * 140
        f.wire((x0, 170), (x0, 60), (x0 + 35, 60), (x0 + 35, 170), (x0 + 140, 170), color=BLUE, w=3)
    f.wire((40, 60), (50, 60), dash=True, color="#888", w=1.5); f.text(44, 64, "200 V", "end", 13)
    for x, s in ((50, "0"), (85, "1"), (190, "4"), (330, "8")):
        f.text(x, 188, s, size=13)
    F["chopper_wave"] = f
    return F
