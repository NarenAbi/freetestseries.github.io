# Figures for Full Mock Test 4 (drawn with tools/mockfig.py + tools/figkit2.py).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import block, summer, cro_grid
import math


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 22, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def meter(f, x, y, s="A"):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff"/>'); f.text(x, y + 5, s, size=14, bold=True)


def figs():
    F = {}
    # ======================= Electronics
    # inverting Schmitt trigger
    f = Fig(400, 300)
    f.opamp(180, 120); f.term(50, 105); f.text(36, 110, "v_{i}", "end", 16, italic=True); f.wire((54, 105), (180, 105))
    f.wire((240, 120), (330, 120)); f.dot(290, 120); f.term(334, 120); f.text(348, 125, "v_{o}", "start", 16, italic=True)
    f.wire((180, 135), (150, 135), (150, 200)); f.dot(150, 200)
    f.wire((290, 120), (290, 200)); f.res(290, 200, 150, 200, "R_{2} = 50 kΩ")
    f.res(150, 200, 150, 262, None); f.text(166, 240, "R_{1} = 10 kΩ", "start", 14); f.ground(150, 262)
    f.text(330, 60, "±V_{sat} = ±12 V", size=14, color=BLUE)
    F["schmitt"] = f

    # inverting amplifier
    f = Fig(400, 210, dx=100)
    f.term(40, 105); f.text(26, 110, "v_{i} = 0.5 V", "end", 14); f.wire((44, 105), (60, 105))
    f.res(60, 105, 165, 105, "R_{1} = 2 kΩ"); f.wire((165, 105), (200, 105)); f.dot(180, 105)
    f.wire((180, 105), (180, 40)); f.res(180, 40, 300, 40, "R_{f} = 10 kΩ"); f.wire((300, 40), (300, 120))
    f.opamp(200, 120); f.wire((260, 120), (340, 120)); f.dot(300, 120); f.term(344, 120); f.text(358, 125, "v_{o}", "start", 16, italic=True)
    f.wire((200, 135), (185, 135), (185, 160)); f.ground(185, 160)
    f.arrow(80, 135, 130, 135, color=RED, head=8); f.text(105, 156, "i_{1}", color=RED, italic=True)
    F["inv_amp"] = f

    # K-map with 1s
    f = Fig(400, 210)
    x0, y0, c = 120, 70, 62
    cols = ["00", "01", "11", "10"]
    ones = {(0, 0), (0, 3), (1, 0), (1, 1), (1, 3)}
    for r in range(2):
        for k in range(4):
            f.el.append(f'<rect x="{x0 + k * c}" y="{y0 + r * c}" width="{c}" height="{c}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
            f.text(x0 + k * c + c / 2, y0 + r * c + c / 2 + 8, "1" if (r, k) in ones else "0", size=22, bold=(r, k) in ones,
                   color=BLUE if (r, k) in ones else "#9aa3b2")
    for k, s in enumerate(cols): f.text(x0 + k * c + c / 2, y0 - 10, s, size=15)
    for r in range(2): f.text(x0 - 12, y0 + r * c + c / 2 + 6, str(r), "end", 15)
    f.wire((x0 - 40, y0 - 40), (x0, y0)); f.text(x0 - 4, y0 - 34, "BC", "start", 15, bold=True); f.text(x0 - 30, y0 - 4, "A", "end", 15, bold=True)
    F["kmap"] = f

    # LED circuit
    f = Fig(450, 210, dx=30)
    f.batt(60, 50, 170, "12 V"); f.wire((60, 50), (100, 50)); f.res(100, 50, 240, 50, "1.5 kΩ"); f.wire((240, 50), (300, 50))
    f.diode(300, 50, 300, 170); f.wire((300, 170), (60, 170))
    for dy in (0, 16): f.arrow(318, 96 + dy, 340, 84 + dy, color=RED, w=1.6, head=7)
    f.text(348, 108, "LED", "start", 14, bold=True); f.text(348, 128, "(V_{F} = 2 V)", "start", 13)
    f.arrow(150, 80, 200, 80, head=8); f.text(175, 100, "I", italic=True)
    F["led"] = f

    # BJT output characteristic
    f = Fig(480, 250)
    ox, oy, sx, sy = 60, 210, 25, 32
    axes(f, ox, oy, 450, 20, "V_{CE} (V)", "I_{C} (mA)")
    p = [(ox, oy), (ox + 0.6 * sx, oy - 3.7 * sy), (ox + 2 * sx, oy - 4.0 * sy), (ox + 14 * sx, oy - 4.6 * sy)]
    poly(f, [(ox, oy), (ox + 0.4 * sx, oy - 3.2 * sy), (ox + 1.0 * sx, oy - 3.9 * sy), (ox + 2 * sx, oy - 4.0 * sy), (ox + 15 * sx, oy - 4.65 * sy)])
    for v, i in ((2, 4.0), (12, 4.5)):
        x, y = ox + v * sx, oy - i * sy
        f.wire((ox, y), (x, y), dash=True, color=RED); f.wire((x, y), (x, oy), dash=True, color=RED); f.dot(x, y)
        f.text(x, oy + 20, str(v), size=13, color=RED); f.text(ox - 6, y + 5, f"{i}", "end", 13, color=RED)
    f.text(250, 160, "I_{B} = constant", size=13, color="#555")
    F["ro_graph"] = f

    # ======================= Renewable
    f = Fig(500, 265)
    ox, oy = 50, 210
    axes(f, ox, oy, 480, 20, "", "Power"); f.text(480, oy + 40, "Wind speed (m/s)", "end", 13)
    s = 14
    v1, v2, v3 = 3, 12, 25
    pts = [(ox, oy), (ox + v1 * s, oy)]
    for i in range(0, 41):
        v = v1 + (v2 - v1) * i / 40
        pts.append((ox + v * s, oy - 150 * (v ** 3 - v1 ** 3) / (v2 ** 3 - v1 ** 3)))
    pts += [(ox + v3 * s, oy - 150), (ox + v3 * s, oy), (ox + 29 * s, oy)]
    poly(f, pts)
    f.wire((ox, oy - 150), (ox + v2 * s, oy - 150), dash=True, color="#999"); f.text(ox - 6, oy - 145, "P_{r}", "end", 13)
    for v, lab in ((v1, "V_{1}"), (v2, "V_{2}"), (v3, "V_{3}")):
        f.wire((ox + v * s, oy - 150 if v != v1 else oy), (ox + v * s, oy), dash=True, color=RED)
        f.text(ox + v * s, oy + 20, lab, size=14, color=RED, bold=True)
    F["wind_curve"] = f

    f = Fig(500, 300)
    ox, oy, sx, sy = 60, 240, 600, 40
    axes(f, ox, oy, 480, 20, "", "I (A)"); f.text(480, oy + 44, "V (volts)", "end", 13)
    x = 1 / 0.0396; I0 = 5 / (math.exp(0.6 * x) - 1)
    pts = [(ox + v * sx, oy - (5 - I0 * (math.exp(v * x) - 1)) * sy) for v in [i * 0.005 for i in range(0, 121)]]
    poly(f, pts)
    mx, my = ox + 0.5 * sx, oy - 4.6 * sy
    f.wire((ox, my), (mx, my), dash=True, color=RED); f.wire((mx, my), (mx, oy), dash=True, color=RED); f.dot(mx, my)
    f.text(mx + 8, my - 12, "MPP", "start", 13, color=RED, bold=True)
    f.text(ox - 6, oy - 5 * sy + 5, "5", "end", 13); f.text(ox - 6, my + 14, "4.6", "end", 13, color=RED)
    f.text(mx, oy + 20, "0.5", size=13, color=RED); f.text(ox + 0.6 * sx + 4, oy + 20, "0.6", size=13)
    f.text(ox + 8, oy - 5 * sy - 8, "I_{sc}", "start", 13); f.text(ox + 0.6 * sx + 8, oy - 10, "V_{oc}", "start", 13)
    F["pv_iv"] = f

    # ======================= Control
    f = Fig(540, 170)
    f.text(30, 70, "R(s)", "start", 15, italic=True); f.arrow(30, 80, 106, 80); summer(f, 120, 80)
    f.arrow(134, 80, 200, 80); block(f, 200, 80, 150, 50, "10 / [s(s + 2)]"); f.arrow(350, 80, 470, 80)
    f.text(470, 70, "C(s)", "end", 15, italic=True); f.dot(420, 80)
    f.wire((420, 80), (420, 145), (120, 145)); f.arrow(120, 145, 120, 94)
    F["ctl_block"] = f

    f = Fig(640, 240)
    f.text(20, 100, "R(s)", "start", 15, italic=True); f.arrow(20, 110, 86, 110); summer(f, 100, 110)
    f.wire((114, 110), (150, 110)); f.dot(150, 110); f.wire((150, 110), (150, 60)); f.arrow(150, 60, 200, 60)
    f.wire((150, 110), (150, 160)); f.arrow(150, 160, 200, 160)
    block(f, 200, 60, 80, 44, "G_{1}"); block(f, 200, 160, 80, 44, "G_{2}")
    f.wire((280, 60), (330, 60)); f.arrow(330, 60, 330, 96); f.wire((280, 160), (330, 160)); f.arrow(330, 160, 330, 124)
    f.el.append(f'<circle cx="330" cy="110" r="14" fill="#fff"/>'); f.text(330, 116, "+", size=15, bold=True)
    f.text(342, 88, "+", "start", 13, bold=True); f.text(342, 140, "+", "start", 13, bold=True)
    f.arrow(344, 110, 400, 110); block(f, 400, 110, 80, 44, "G_{3}"); f.arrow(480, 110, 600, 110)
    f.text(600, 100, "C(s)", "end", 15, italic=True); f.dot(550, 110)
    f.wire((550, 110), (550, 220), (100, 220)); f.arrow(100, 220, 100, 124)
    F["ctl_reduce"] = f

    f = Fig(360, 300)
    ox, oy, s = 250, 150, 30
    f.arrow(30, oy, 340, oy); f.arrow(ox, 290, ox, 12); f.text(336, oy + 22, "σ", "end", 15, italic=True); f.text(ox - 10, 24, "jω", "end", 15, italic=True)
    for k in (-4, -3, -2, -1, 1, 2, 3, 4):
        f.wire((ox - 4, oy - k * s), (ox + 4, oy - k * s), w=1.5)
    for k in range(-7, 3):
        f.wire((ox + k * s, oy - 4), (ox + k * s, oy + 4), w=1.5)
    for y in (4, -4):
        x0, y0 = ox - 3 * s, oy - y * s
        f.wire((x0 - 9, y0 - 9), (x0 + 9, y0 + 9), color=RED, w=3); f.wire((x0 - 9, y0 + 9), (x0 + 9, y0 - 9), color=RED, w=3)
        f.wire((x0, y0), (x0, oy), dash=True, color="#999"); f.wire((x0, y0), (ox, y0), dash=True, color="#999")
        f.text(ox + 8, y0 + 5, f"{'+' if y > 0 else '−'}j4", "start", 13)
    f.text(ox - 3 * s - 6, oy + 22, "−3", "end", 13)
    F["pz"] = f

    # ======================= Measurements
    f = Fig(440, 290, dx=30)
    f.batt(60, 40, 250, "100 V"); f.wire((60, 40), (220, 40)); f.res(220, 40, 220, 140, "1 MΩ")
    f.res(220, 140, 220, 250, "1 MΩ"); f.wire((220, 250), (60, 250)); f.dot(220, 140); f.dot(220, 250)
    f.wire((220, 140), (330, 140), (330, 175)); f.wire((330, 215), (330, 250), (220, 250)); meter(f, 330, 195, "V")
    f.text(330, 280, "voltmeter: 20 kΩ/V, 50 V range", size=13, color=BLUE)
    F["loading"] = f

    f = Fig(440, 385)
    x0, y0, s = 20, 20, 40
    cro_grid(f, x0, y0, 10, 8, s)
    cy = y0 + 4 * s
    for sh, col, amp in ((0, "#7CFFB2", 3), (1, "#FFD166", 2)):
        pts = " ".join(f"{x0 + i:.1f},{cy - amp * s * math.sin(2 * math.pi * (i - sh * s) / (8 * s)):.1f}" for i in range(0, 10 * s + 1, 2))
        f.el.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="3"/>')
    f.text(220, 372, "One cycle = 8 div;  wave B (yellow) is shifted 1 div from wave A", size=13, bold=True)
    F["dual_trace"] = f

    # ======================= Electric circuits
    f = Fig(360, 260)
    N = (180, 150)
    f.res(180, 40, *N); f.res(70, 220, *N); f.res(290, 220, *N); f.dot(*N)
    f.text(196, 92, "R_{A} = 2 Ω", "start"); f.text(112, 176, "3 Ω", "end"); f.text(248, 176, "6 Ω", "start")
    f.term(180, 36); f.term(66, 224); f.term(294, 224)
    f.text(180, 22, "A", size=16, bold=True); f.text(50, 232, "B", "end", 16, bold=True); f.text(310, 232, "C", "start", 16, bold=True)
    F["star_unequal"] = f

    f = Fig(470, 200, dx=40)
    f.vsrc(50, 40, 160, "30 V"); f.res(50, 40, 180, 40, "6 Ω"); f.wire((180, 40), (220, 40)); f.res(220, 40, 220, 160, "3 Ω")
    f.res(220, 40, 340, 40, "2 Ω"); f.wire((340, 40), (370, 40)); f.res(370, 40, 370, 160, "R_{L}"); f.arrow(348, 130, 394, 70, head=8)
    f.wire((370, 160), (50, 160)); f.dot(220, 40); f.dot(220, 160)
    F["mpt4"] = f

    f = Fig(470, 200, dx=40)
    f.vsrc(50, 40, 160, "24 V"); f.res(50, 40, 180, 40, "6 Ω"); f.wire((180, 40), (400, 40)); f.res(220, 40, 220, 160, "3 Ω")
    f.isrc(320, 40, 160, "2 A", lab_left=False); f.wire((50, 160), (400, 160))
    for p in ((220, 40), (220, 160), (320, 40), (320, 160)): f.dot(*p)
    f.term(404, 40, "a"); f.term(404, 160, "b")
    F["thev_is"] = f

    f = Fig(480, 290)
    f.el.append('<rect x="120" y="70" width="240" height="150" rx="18" fill="#f5f8ff" stroke="#8a94a6" stroke-width="2" stroke-dasharray="7 6"/>')
    L, R, T, B = (140, 145), (340, 145), (240, 95), (240, 195)
    f.res(*L, *T); f.res(*T, *R); f.res(*L, *B); f.res(*B, *R); f.wire(T, B)
    for p in (L, R, T, B): f.dot(*p)
    f.arrow(30, 145, 132, 145, head=10); f.text(40, 135, "8 A", "start", 15, bold=True)
    f.arrow(348, 145, 450, 145, head=10); f.text(445, 135, "3 A", "end", 15, bold=True)
    f.arrow(240, 87, 240, 20, head=10); f.text(252, 40, "1 A", "start", 15, bold=True)
    f.arrow(240, 203, 240, 275, head=10); f.text(252, 262, "I", "start", 16, bold=True, italic=True, color=RED)
    F["kcl_box"] = f

    f = Fig(440, 220, dx=40)
    f.vsrc(50, 40, 170, "10 V"); f.res(50, 40, 200, 40, "2 Ω"); f.res(200, 40, 350, 40, "4 Ω")
    f.res(200, 40, 200, 170, "2 Ω"); f.vsrc(350, 40, 170, "10 V", lab_left=False); f.wire((50, 170), (350, 170))
    f.dot(200, 40); f.dot(200, 170)
    for cx, lab in ((125, "I_{1}"), (275, "I_{2}")):
        f.path(f"M{cx - 22},{95} A26,26 0 1 1 {cx - 8},{128}", color=BLUE, w=2); f.arrow(cx - 12, 126, cx - 4, 130, color=BLUE, head=8)
        f.text(cx + 2, 112, lab, color=BLUE, italic=True)
    F["mesh2"] = f

    f = Fig(450, 200, dx=40)
    f.vsrc(50, 40, 160, "20 V"); f.res(50, 40, 190, 40, "4 Ω"); f.wire((190, 40), (330, 40))
    f.res(230, 40, 230, 160, "4 Ω"); f.isrc(330, 40, 160, "2 A", lab_left=False); f.wire((50, 160), (330, 160))
    for p in ((230, 40), (230, 160)): f.dot(*p)
    f.text(230, 26, "V", size=16, bold=True, italic=True, color=RED)
    f.ground(230, 160)
    F["nodal1"] = f

    f = Fig(470, 210, dx=40)
    f.batt(50, 40, 170, "12 V"); f.wire((50, 40), (60, 40)); f.res(60, 40, 160, 40, "2 Ω"); f.ind(160, 40, 270, 40, "L")
    f.wire((270, 40), (390, 40)); f.cap(290, 40, 290, 170, "C"); f.res(390, 40, 390, 170, "4 Ω"); f.wire((390, 170), (50, 170))
    for p in ((290, 40), (290, 170)): f.dot(*p)
    f.text(255, 95, "+", size=15, bold=True); f.text(255, 150, "−", size=15, bold=True); f.text(250, 124, "v_{C}", "end", 14, italic=True)
    f.arrow(80, 70, 130, 70, head=8); f.text(105, 90, "I", italic=True)
    F["dc_ss"] = f

    f = Fig(400, 200)
    f.term(40, 100, "A", side="left"); f.wire((44, 100), (100, 100)); f.dot(100, 100)
    f.wire((100, 100), (100, 55), (140, 55)); f.cap(140, 55, 200, 55, "C_{1} = 4 μF"); f.wire((200, 55), (240, 55), (240, 100))
    f.wire((100, 100), (100, 145), (140, 145)); f.cap(140, 145, 200, 145, None); f.text(170, 185, "C_{2} = 2 μF", size=15)
    f.wire((200, 145), (240, 145), (240, 100)); f.dot(240, 100)
    f.wire((240, 100), (270, 100)); f.cap(270, 100, 320, 100, "C_{3} = 3 μF"); f.wire((320, 100), (350, 100)); f.term(354, 100, "B")
    F["caps_net"] = f

    f = Fig(440, 290)
    A, T, Bt, Bn = (80, 145), (220, 45), (220, 245), (360, 145)
    f.res(*A, *T); f.res(*T, *Bn); f.res(*A, *Bt); f.res(*Bt, *Bn); f.res(*T, *Bt, "5 Ω")
    f.text(128, 84, "2 Ω", "end"); f.text(312, 84, "4 Ω", "start"); f.text(128, 216, "1 Ω", "end"); f.text(312, 216, "2 Ω", "start")
    for p in (A, T, Bt, Bn): f.dot(*p)
    f.wire(A, (40, 145)); f.term(36, 145, "A", side="left"); f.wire(Bn, (400, 145)); f.term(404, 145, "B")
    F["req_bridge"] = f

    f = Fig(470, 230, dx=50)
    f.vsrc(50, 40, 190, "230 V AC"); f.wire((50, 40), (95, 40)); meter(f, 110, 40, "A"); f.wire((125, 40), (360, 40))
    f.wire((200, 40), (200, 70)); meter(f, 200, 85, "A_{1}"); f.res(200, 100, 200, 190, "R")
    f.wire((330, 40), (330, 70)); meter(f, 330, 85, "A_{2}"); f.wire((330, 100), (330, 130)); f.cap(330, 130, 330, 190, "C")
    f.wire((330, 190), (50, 190)); f.dot(200, 40); f.dot(200, 190)
    f.text(240, 225, "A_{1} reads 3 A,  A_{2} reads 4 A", size=14, color=BLUE)
    F["ammeters"] = f

    # ======================= Power electronics
    f = Fig(520, 250)
    ox, oy, sx, sy = 40, 125, 70, 90
    f.arrow(ox - 6, oy, 505, oy); f.arrow(ox, 235, ox, 15); f.text(505, oy + 44, "ωt", "end", 14, italic=True); f.text(ox + 8, 24, "v_{o}", "start", 14, italic=True)
    a = math.pi / 3
    poly(f, [(ox + t * sx, oy - sy * math.sin(t)) for t in [i * 0.05 for i in range(0, 135)]], color="#b0b8c6", w=1.5, dash=True)
    pts = []
    for k in range(3):
        for i in range(0, 61):
            t = a + k * math.pi + i * math.pi / 60
            if t > 6.6: break
            pts.append((ox + t * sx, oy - sy * math.sin(t) * (1 if k % 2 == 0 else -1)))
    poly(f, [(ox + a * sx, oy)] + pts, color=BLUE, w=3)
    f.wire((ox + a * sx, oy), (ox + a * sx, oy - sy * math.sin(a)), color=BLUE, w=3)
    f.text(ox + a * sx, oy + 20, "α", size=15, color=RED, bold=True)
    f.text(ox + math.pi * sx, oy - 8, "π", size=13); f.text(ox + 2 * math.pi * sx, oy - 8, "2π", size=13)
    F["fullconv"] = f

    f = Fig(500, 300)
    ox, oy = 250, 190
    f.arrow(20, oy, 480, oy); f.arrow(ox, 290, ox, 15); f.text(476, oy + 22, "V_{AK}", "end", 14); f.text(ox + 8, 26, "I_{A}", "start", 14)
    poly(f, [(ox, oy), (ox + 60, oy - 6), (ox + 150, oy - 12), (ox + 190, oy - 22)], color=BLUE)
    poly(f, [(ox + 190, oy - 22), (ox + 30, oy - 70)], color=BLUE, w=2, dash=True)
    poly(f, [(ox + 30, oy - 70), (ox + 40, oy - 120), (ox + 55, oy - 165)], color=BLUE)
    poly(f, [(ox, oy), (ox - 150, oy + 8), (ox - 180, oy + 14), (ox - 190, oy + 70)], color=BLUE)
    f.text(ox + 120, oy - 30, "X", size=18, bold=True, color=RED)
    f.text(ox + 196, oy - 30, "V_{BO}", "start", 13)
    f.text(ox + 62, oy - 120, "Y", size=18, bold=True, color=RED)
    f.text(ox - 110, oy - 12, "Z", size=18, bold=True, color=RED)
    F["scr_vi"] = f

    # ======================= Power systems
    f = Fig(480, 295)
    ox, oy, sx, sy = 60, 240, 16, 3
    axes(f, ox, oy, 470, 20, "", "Load (MW)"); f.text(470, oy + 40, "Time (hours)", "end", 13)
    steps = [(0, 6, 20), (6, 18, 40), (18, 24, 60)]
    pts = [(ox, oy)]
    for t1, t2, L in steps: pts += [(ox + t1 * sx, oy - L * sy), (ox + t2 * sx, oy - L * sy)]
    pts.append((ox + 24 * sx, oy)); poly(f, pts)
    for t in (6, 12, 18, 24): f.text(ox + t * sx, oy + 20, str(t), size=13)
    for L in (20, 40, 60):
        f.wire((ox, oy - L * sy), (ox + 6, oy - L * sy), w=1.5); f.text(ox - 6, oy - L * sy + 5, str(L), "end", 13)
    F["load_curve"] = f

    f = Fig(400, 330)
    f.wire((60, 30), (340, 30), w=6); f.text(200, 20, "cross-arm (earthed)", size=13)
    f.wire((200, 30), (200, 60))
    ys = [80, 150, 220]
    for i, y in enumerate(ys):
        f.el.append(f'<ellipse cx="200" cy="{y}" rx="70" ry="13" fill="#e8eefc" stroke="{INK}" stroke-width="2"/>')
        f.wire((200, y + 13), (200, y + 57 if i < 2 else 270))
    f.dot(200, 270, 6); f.text(214, 300, "line conductor", "start", 13)
    for (y1, y2), v in zip(((60, 120), (130, 190), (200, 262)), ("8 kV", "9.6 kV", "12.4 kV")):
        f.wire((300, y1), (300, y2), color=RED, w=1.5); f.wire((294, y1), (306, y1), color=RED, w=1.5); f.wire((294, y2), (306, y2), color=RED, w=1.5)
        f.text(312, (y1 + y2) / 2 + 5, v, "start", 14, color=RED, bold=True)
    F["string"] = f

    f = Fig(560, 180)
    f.el.append('<circle cx="60" cy="80" r="28" fill="#fff"/>'); f.path("M44,82 q8,-14 16,0 q8,14 16,0", w=2)
    f.text(60, 135, "G", size=15, bold=True); f.text(60, 156, "20 MVA, X″ = 10 %", size=12)
    f.wire((88, 80), (170, 80)); f.wire((170, 45), (170, 115), w=5)
    f.wire((170, 80), (210, 80)); f.el.append('<circle cx="232" cy="80" r="22" fill="none"/><circle cx="262" cy="80" r="22" fill="none"/>')
    f.text(247, 135, "T", size=15, bold=True); f.text(247, 156, "20 MVA, X = 10 %", size=12)
    f.wire((284, 80), (330, 80)); f.wire((330, 45), (330, 115), w=5); f.wire((330, 80), (470, 80))
    f.path("M440,80 l10,18 l-14,6 l12,22", color=RED, w=3); f.text(470, 150, "F (3-phase fault)", "end", 13, color=RED, bold=True)
    F["sld"] = f

    # ======================= Machines
    f = Fig(500, 260)
    ox, oy = 50, 220
    f.arrow(ox - 6, oy, 480, oy); f.arrow(ox, oy + 6, ox, 15); f.text(ox + 8, 26, "Torque", "start", 13)
    f.text(ox, oy + 22, "s = 1", size=13); f.text(440, oy + 22, "s = 0", size=13); f.text(250, oy + 40, "slip  (speed increases →)", size=13)
    R2, X2 = 0.2, 1.0
    T = lambda s: s * R2 / (R2 ** 2 + (s * X2) ** 2)
    Tm = T(0.2); sc = 180 / Tm; wx = 390
    poly(f, [(ox + (1 - s) * wx, oy - T(s) * sc) for s in [1 - i / 200 for i in range(0, 201)]])
    px, py = ox + 0.8 * wx, oy - 180
    f.dot(px, py); f.wire((px, py), (px, oy), dash=True, color=RED); f.wire((ox, py), (px, py), dash=True, color=RED)
    f.text(px - 6, py - 10, "P", "end", 16, bold=True, color=RED); f.text(px, oy + 22, "s_{m}", size=14, color=RED); f.text(ox - 6, py + 5, "T_{max}", "end", 13, color=RED)
    F["ts_curve"] = f

    f = Fig(480, 280)
    ox, oy = 50, 240
    axes(f, ox, oy, 460, 20, "Field current I_{f}", "Armature current I_{a}")
    mins = []
    for m, h in ((150, 30), (170, 80), (190, 130)):
        pts = [(ox + x, oy - h - 6 - 0.005 * (x - m) ** 2) for x in range(20, 400, 4)]
        poly(f, [(x, y) for x, y in pts if y > 40]); mins.append((ox + m, oy - h - 6))
    e = (mins[-1][0] + 0.5 * (mins[-1][0] - mins[0][0]), mins[-1][1] + 0.5 * (mins[-1][1] - mins[0][1]))
    poly(f, mins + [e], color=RED, w=2, dash=True); f.text(e[0] + 6, e[1] + 2, "unity pf", "start", 13, color=RED)
    f.arrow(ox + 330, 200, ox + 330, 120, color="#555", w=1.6, head=8); f.text(ox + 338, 170, "load", "start", 12, color="#555"); f.text(ox + 338, 186, "increasing", "start", 12, color="#555")
    F["vcurve"] = f

    f = Fig(460, 270)
    ox, oy = 60, 230
    axes(f, ox, oy, 440, 20, "Field current I_{f}", "Generated emf E")
    pts = [(ox + i, oy - 200 * (1 - math.exp(-i / 110))) for i in range(0, 360, 4)]
    poly(f, pts)
    f.wire((ox, oy), (ox + 100, oy - 200 * 100 / 110), dash=True, color=RED)
    f.text(ox + 106, oy - 200 * 100 / 110 + 6, "tangent at origin", "start", 13, color=RED)
    f.text(ox + 340, pts[-1][1] - 10, "O.C.C.", "end", 13, color=BLUE, bold=True)
    F["occ"] = f

    # ======================= EM fields
    f = Fig(400, 290)
    f.el.append('<rect x="20" y="20" width="360" height="125" fill="#eef6ff" stroke="none"/><rect x="20" y="145" width="360" height="125" fill="#fff6ea" stroke="none"/>')
    f.wire((20, 145), (380, 145), w=2.5); f.wire((200, 30), (200, 265), dash=True, color="#999")
    f.text(30, 44, "ε_{r1} = 2", "start", 15, bold=True); f.text(30, 258, "ε_{r2} = 6", "start", 15, bold=True)
    t1 = math.radians(30); t2 = math.atan(3 * math.tan(t1))
    f.arrow(200 - 110 * math.sin(t1), 145 - 110 * math.cos(t1), 200, 145, color=BLUE, w=3); f.text(200 - 110 * math.sin(t1) - 6, 145 - 110 * math.cos(t1), "E_{1}", "end", 15, color=BLUE, italic=True)
    f.arrow(200, 145, 200 + 115 * math.sin(t2), 145 + 115 * math.cos(t2), color=RED, w=3); f.text(200 + 115 * math.sin(t2) + 8, 145 + 115 * math.cos(t2) + 4, "E_{2}", "start", 15, color=RED, italic=True)
    f.text(184, 100, "30°", "end", 14); f.text(232, 196, "θ_{2} = ?", "start", 14, color=RED)
    f.text(372, 138, "boundary (no free charge)", "end", 12, color="#555")
    F["refract"] = f
    return F
