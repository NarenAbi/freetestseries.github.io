# Figures for "Electrical Circuits – Test 1" (drawn with tools/mockfig.py).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

def hswitch(f, x1, x2, y, label="t = 0"):
    """Horizontal switch (open blade) between x1 and x2 on wire y."""
    f.el.append(f'<circle cx="{x1 + 6}" cy="{y}" r="4" fill="#fff"/><circle cx="{x2 - 6}" cy="{y}" r="4" fill="#fff"/>')
    f.wire((x1, y), (x1 + 2, y)); f.wire((x2 - 2, y), (x2, y)); f.wire((x1 + 10, y - 2), (x2 - 12, y - 20))
    if label: f.text((x1 + x2) / 2, y - 26, label, size=13, italic=True)

def diamond(f, x, y1, y2, label, plus_top=True):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 20)); f.wire((x, m + 20), (x, y2))
    f.el.append(f'<polygon points="{x},{m - 20} {x + 16},{m} {x},{m + 20} {x - 16},{m}" fill="#fff"/>')
    f.text(x, m - 5 if plus_top else m + 13, "+", size=14, bold=True); f.text(x, m + 13 if plus_top else m - 5, "−", size=14, bold=True)
    f.text(x + 24, m + 5, label, "start", 16)

def meter(f, x, y, s):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff"/>'); f.text(x, y + 5, s, size=15, bold=True)

def figs():
    F = {}
    # ---------------- series–parallel, laws
    f = Fig(400, 210, dx=30)
    f.term(40, 40, "A", "left"); f.res(44, 40, 170, 40, "4 Ω"); f.wire((170, 40), (330, 40))
    f.res(230, 40, 230, 170, "6 Ω"); f.res(330, 40, 330, 170, "12 Ω"); f.wire((330, 170), (170, 170))
    f.res(170, 170, 44, 170, "2 Ω", off=(0, 34)); f.term(40, 170, "B", "left"); f.dot(230, 40); f.dot(230, 170)
    F["req1"] = f

    f = Fig(420, 220, dx=40)
    f.vsrc(60, 40, 180, "24 V"); f.res(60, 40, 170, 40, "2 Ω"); f.wire((170, 40), (320, 40))
    f.res(210, 40, 210, 180, "3 Ω"); f.res(320, 40, 320, 180, "6 Ω"); f.wire((320, 180), (170, 180))
    f.res(170, 180, 60, 180, "4 Ω", off=(0, 34)); f.dot(210, 40); f.dot(210, 180)
    f.arrow(385, 85, 385, 135, head=8); f.text(395, 115, "I", "start", italic=True)
    F["sp_current"] = f

    f = Fig(380, 210, dx=30)
    f.term(40, 40, "A", "left"); f.res(44, 40, 160, 40, "2 Ω"); f.res(160, 40, 290, 40, "4 Ω")
    f.res(160, 40, 160, 170, "12 Ω"); f.res(290, 40, 290, 170, "8 Ω"); f.wire((290, 170), (44, 170)); f.term(40, 170, "B", "left")
    f.dot(160, 40); f.dot(160, 170)
    F["ladder"] = f

    f = Fig(400, 260)
    A, T, Bt, B = (90, 130), (200, 40), (200, 220), (310, 130)
    f.wire((40, 130), A); f.wire(B, (360, 130)); f.term(36, 130, "A", "left"); f.term(364, 130, "B")
    f.res(*A, *T); f.res(*T, *B); f.res(*A, *Bt); f.res(*Bt, *B); f.res(200, 40, 200, 220)
    f.text(128, 72, "2 Ω", "end"); f.text(272, 72, "4 Ω", "start"); f.text(128, 198, "3 Ω", "end"); f.text(272, 198, "6 Ω", "start")
    f.text(214, 135, "5 Ω", "start")
    for p in (A, T, Bt, B): f.dot(*p)
    F["bridge_bal"] = f

    f = Fig(360, 250)
    A, B, C = (70, 200), (290, 200), (180, 40)
    f.res(*A, *B); f.res(*A, *C); f.res(*C, *B)
    f.text(180, 232, "9 Ω"); f.text(110, 112, "9 Ω", "end"); f.text(250, 112, "9 Ω", "start")
    f.term(*A); f.term(*B); f.term(*C)
    f.text(52, 205, "A", "end", 16, bold=True); f.text(308, 205, "B", "start", 16, bold=True); f.text(180, 26, "C", size=16, bold=True)
    F["delta"] = f

    f = Fig(340, 260)
    f.wire((40, 130), (300, 130)); f.wire((170, 20), (170, 240)); f.dot(170, 130, 6)
    f.arrow(50, 130, 120, 130, RED); f.text(80, 118, "5 A", color=RED)
    f.arrow(170, 30, 170, 95, RED); f.text(180, 66, "4 A", "start", color=RED)
    f.arrow(170, 165, 170, 230, BLUE); f.text(180, 210, "3 A", "start", color=BLUE)
    f.arrow(215, 130, 290, 130, BLUE); f.text(255, 118, "I", italic=True, color=BLUE)
    F["kcl"] = f

    f = Fig(400, 275, dx=50)
    f.batt(60, 40, 220, "30 V"); f.wire((60, 40), (120, 40)); f.res(120, 40, 260, 40, None); f.wire((260, 40), (320, 40))
    f.res(320, 40, 320, 220, None); f.wire((320, 220), (260, 220)); f.res(260, 220, 120, 220, None); f.wire((120, 220), (60, 220))
    f.text(150, 28, "+", bold=True); f.text(230, 28, "−", bold=True); f.text(190, 20, "12 V", color=BLUE, bold=True)
    f.text(338, 95, "+", bold=True); f.text(338, 180, "−", bold=True); f.text(350, 138, "10 V", "start", color=BLUE, bold=True)
    f.text(230, 252, "+", bold=True); f.text(150, 252, "−", bold=True); f.text(190, 258, "V_{x}", color=RED, bold=True, italic=True)
    f.arrow(170, 80, 215, 80, head=8); f.text(192, 100, "I", italic=True)
    F["kvl"] = f

    f = Fig(400, 230, dx=50)
    f.batt(60, 40, 190, "20 V"); f.wire((60, 40), (130, 40)); f.res(130, 40, 260, 40, "2 Ω"); f.wire((260, 40), (330, 40))
    f.batt(330, 40, 190, "8 V", lab_left=False); f.wire((330, 190), (260, 190)); f.res(260, 190, 130, 190, "4 Ω", off=(0, 34)); f.wire((130, 190), (60, 190))
    F["two_batt"] = f

    f = Fig(360, 200)
    f.wire((30, 40), (300, 40)); f.wire((30, 160), (300, 160)); f.term(30, 40); f.term(30, 160)
    f.arrow(30, 40, 80, 40, head=9); f.text(40, 28, "10 A", "start")
    f.res(150, 40, 150, 160, "3 Ω"); f.res(270, 40, 270, 160, "2 Ω")
    f.dot(150, 40); f.dot(150, 160); f.arrow(325, 80, 325, 125, head=8); f.text(333, 108, "I_{2}", "start", italic=True)
    F["cdiv2"] = f

    f = Fig(300, 270)
    f.term(150, 30); f.text(166, 35, "+12 V", "start", bold=True); f.res(150, 34, 150, 130, "2 kΩ")
    f.dot(150, 130); f.wire((150, 130), (220, 130)); f.term(224, 130, "A")
    f.res(150, 130, 150, 236, "1 kΩ"); f.term(150, 240); f.text(166, 245, "−6 V", "start", bold=True)
    F["two_supply"] = f

    f = Fig(420, 270, dx=40)
    f.batt(60, 40, 240, "10 V"); f.wire((60, 40), (340, 40)); f.wire((60, 240), (340, 240))
    f.res(180, 40, 180, 140, "2 kΩ"); f.res(180, 140, 180, 240, "2 kΩ"); f.res(340, 40, 340, 140, "1 kΩ"); f.res(340, 140, 340, 240, "4 kΩ")
    f.wire((180, 140), (232, 140)); f.term(236, 140); f.text(236, 128, "A", bold=True)
    f.wire((340, 140), (290, 140)); f.term(286, 140); f.text(286, 128, "B", bold=True)
    for p in ((180, 40), (180, 240), (180, 140), (340, 140)): f.dot(*p)
    F["bridge_v"] = f

    f = Fig(420, 210, dx=40)
    f.isrc(60, 40, 170, "3 A"); f.wire((60, 40), (150, 40)); f.res(150, 40, 150, 170, "6 Ω"); f.res(150, 40, 280, 40, "2 Ω")
    f.wire((280, 40), (330, 40)); f.res(330, 40, 330, 170, "4 Ω"); f.wire((330, 170), (60, 170)); f.dot(150, 40); f.dot(150, 170)
    f.arrow(380, 80, 380, 130, head=8); f.text(390, 110, "I_{L}", "start", italic=True)
    F["src_tr"] = f

    # ---------------- mesh / nodal
    f = Fig(430, 210, dx=40)
    f.vsrc(60, 40, 170, "10 V"); f.res(60, 40, 180, 40, "2 Ω"); f.wire((180, 40), (220, 40)); f.res(220, 40, 220, 170, "4 Ω")
    f.res(220, 40, 350, 40, "2 Ω"); f.vsrc(370, 40, 170, "4 V", lab_left=False); f.wire((350, 40), (370, 40))
    f.wire((60, 170), (370, 170)); f.dot(220, 40); f.dot(220, 170)
    f.arrow(285, 85, 285, 130, head=8); f.text(293, 112, "I", "start", italic=True)
    F["twomesh"] = f

    f = Fig(420, 210, dx=40)
    f.isrc(60, 40, 170, "2 A"); f.wire((60, 40), (180, 40)); f.res(180, 40, 180, 170, "4 Ω"); f.res(180, 40, 320, 40, "6 Ω")
    f.vsrc(360, 40, 170, "12 V", lab_left=False); f.wire((320, 40), (360, 40)); f.wire((60, 170), (360, 170))
    f.dot(180, 40); f.dot(180, 170); f.text(180, 26, "V", bold=True, italic=True); f.ground(180, 170)
    F["nodal1"] = f

    f = Fig(440, 210, dx=40)
    f.vsrc(60, 40, 170, "20 V"); f.res(60, 40, 190, 40, "2 Ω"); f.wire((190, 40), (370, 40)); f.isrc(230, 40, 170, "2 A", lab_left=False)
    f.res(370, 40, 370, 170, "4 Ω"); f.wire((370, 170), (60, 170)); f.dot(230, 40); f.dot(230, 170)
    f.text(140, 110, "i_{1}", italic=True, color=BLUE); f.text(310, 110, "i_{2}", italic=True, color=BLUE)
    F["supermesh"] = f

    f = Fig(420, 220, dx=40)
    f.batt(60, 40, 180, "18 V"); f.wire((60, 40), (100, 40)); f.res(100, 40, 230, 40, "2 Ω"); f.wire((230, 40), (320, 40))
    diamond(f, 320, 40, 180, "3I"); f.wire((320, 180), (230, 180)); f.res(230, 180, 100, 180, "4 Ω", off=(0, 34)); f.wire((100, 180), (60, 180))
    f.arrow(140, 64, 190, 64, head=8); f.text(165, 84, "I", italic=True)
    F["dep"] = f

    f = Fig(360, 280)
    P = {1: (60, 140), 2: (180, 40), 3: (300, 140), 4: (180, 140), 5: (180, 245)}
    for a, b in ((1, 2), (2, 3), (1, 4), (4, 3), (2, 4), (1, 5), (5, 3), (4, 5)):
        f.wire(P[a], P[b], color=BLUE, w=2.5)
    for k, (x, y) in P.items():
        f.el.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}"/>'); f.text(x, y + 5, str(k), size=14, bold=True)
    F["graph"] = f

    # ---------------- theorems
    f = Fig(400, 200, dx=40)
    f.vsrc(60, 40, 160, "36 V"); f.res(60, 40, 200, 40, "6 Ω"); f.wire((200, 40), (320, 40)); f.res(200, 40, 200, 160, "3 Ω")
    f.wire((60, 160), (320, 160)); f.term(324, 40, "a"); f.term(324, 160, "b"); f.dot(200, 40); f.dot(200, 160)
    F["th1"] = f

    f = Fig(400, 200, dx=40)
    f.isrc(60, 40, 160, "4 A"); f.wire((60, 40), (170, 40)); f.res(170, 40, 170, 160, "6 Ω"); f.res(170, 40, 310, 40, "3 Ω")
    f.wire((60, 160), (310, 160)); f.term(314, 40, "a"); f.term(314, 160, "b"); f.dot(170, 40); f.dot(170, 160)
    F["th2"] = f

    f = Fig(440, 200, dx=40)
    f.vsrc(60, 40, 160, "20 V"); f.res(60, 40, 180, 40, "5 Ω"); f.res(180, 40, 180, 160, "20 Ω"); f.res(180, 40, 320, 40, "4 Ω")
    f.wire((320, 40), (360, 40), (360, 160), w=3); f.wire((60, 160), (360, 160)); f.dot(180, 40); f.dot(180, 160)
    f.arrow(378, 75, 378, 125, head=8); f.text(386, 106, "I_{N}", "start", italic=True)
    F["norton"] = f

    f = Fig(420, 210, dx=40)
    f.vsrc(60, 40, 170, "12 V"); f.res(60, 40, 190, 40, "4 Ω"); f.wire((190, 40), (330, 40)); f.res(230, 40, 230, 170, "4 Ω")
    f.isrc(330, 40, 170, "2 A", lab_left=False); f.wire((60, 170), (330, 170)); f.dot(230, 40); f.dot(230, 170)
    f.arrow(290, 85, 290, 130, head=8); f.text(298, 112, "I", "start", italic=True)
    F["superpos"] = f

    f = Fig(460, 210, dx=50)
    f.vsrc(60, 40, 170, "100 V"); f.res(60, 40, 180, 40, "10 Ω"); f.res(180, 40, 180, 170, "40 Ω"); f.res(180, 40, 300, 40, "2 Ω")
    f.wire((300, 40), (340, 40)); f.res(340, 40, 340, 170, "R_{L}"); f.arrow(318, 140, 366, 70, head=8)
    f.wire((340, 170), (60, 170)); f.dot(180, 40); f.dot(180, 170)
    F["mpt"] = f

    f = Fig(420, 240)
    f.wire((60, 40), (340, 40)); f.wire((60, 210), (340, 210))
    for x, e, r in ((60, "12 V", "2 Ω"), (200, "6 V", "2 Ω")):
        f.res(x, 40, x, 120, r); f.batt(x, 120, 210, e, lab_left=False)
    f.res(340, 40, 340, 210, "1 Ω"); f.dot(200, 40); f.dot(200, 210)
    f.text(375, 100, "+", bold=True); f.text(375, 175, "−", bold=True); f.text(380, 140, "V", "start", italic=True, bold=True)
    F["millman"] = f

    # ---------------- transients
    f = Fig(450, 210, dx=40)
    f.vsrc(60, 40, 170, "10 V"); f.res(60, 40, 170, 40, "2 Ω"); hswitch(f, 170, 230, 40, "opens at t = 0"); f.wire((230, 40), (360, 40))
    f.ind(270, 40, 270, 170, "2 H"); f.res(360, 40, 360, 170, "8 Ω"); f.wire((360, 170), (60, 170)); f.dot(270, 40); f.dot(270, 170)
    f.arrow(250, 85, 250, 130, head=8); f.text(242, 112, "i_{L}", "end", italic=True)
    F["rl_open"] = f

    f = Fig(420, 200, dx=40)
    f.vsrc(60, 40, 160, "12 V"); f.res(60, 40, 200, 40, "2 Ω"); f.wire((200, 40), (330, 40)); f.res(200, 40, 200, 160, "4 Ω")
    f.cap(330, 40, 330, 160, "10 μF"); f.wire((330, 160), (60, 160)); f.dot(200, 40); f.dot(200, 160)
    F["dc_ss_c"] = f

    f = Fig(420, 200, dx=40)
    f.vsrc(60, 40, 160, "24 V"); f.res(60, 40, 200, 40, "4 Ω"); f.wire((200, 40), (330, 40)); f.res(200, 40, 200, 160, "6 Ω")
    f.ind(330, 40, 330, 160, "L"); f.wire((330, 160), (60, 160)); f.dot(200, 40); f.dot(200, 160)
    f.arrow(380, 75, 380, 125, head=8); f.text(388, 106, "i_{L}", "start", italic=True)
    F["dc_ss_l"] = f

    f = Fig(440, 210, dx=40)
    f.vsrc(60, 40, 170, "10 V"); hswitch(f, 60, 130, 40, "closes at t = 0"); f.res(130, 40, 240, 40, "2 Ω"); f.wire((240, 40), (360, 40))
    f.res(260, 40, 260, 170, "3 Ω"); f.cap(360, 40, 360, 170, "C"); f.wire((360, 170), (60, 170)); f.dot(260, 40); f.dot(260, 170)
    f.arrow(150, 66, 205, 66, head=8); f.text(178, 86, "i", italic=True)
    F["init_final"] = f

    f = Fig(420, 200, dx=40)
    f.vsrc(60, 40, 160, "10 V"); f.res(60, 40, 200, 40, "4 kΩ"); f.wire((200, 40), (330, 40)); f.res(200, 40, 200, 160, "4 kΩ")
    f.cap(330, 40, 330, 160, "5 μF"); f.wire((330, 160), (60, 160)); f.dot(200, 40); f.dot(200, 160)
    F["tau"] = f

    f = Fig(440, 250)
    ox, oy = 60, 210
    f.arrow(ox - 10, oy, 420, oy); f.arrow(ox, oy + 10, ox, 20); f.text(ox - 8, 30, "v_{C} (V)", "end", 13); f.text(415, oy + 22, "t (ms)", "end", 13)
    sx, top = 70, 50   # 1 ms = 70 px ; 10 V -> y=50
    pts = " ".join(f"{ox + t * sx:.1f},{oy - (oy - top) * (1 - math.exp(-t / 2)):.1f}" for t in [i * 0.1 for i in range(0, 50)])
    f.el.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="3"/>')
    f.wire((ox, top), (410, top), dash=True, color="#888"); f.text(ox - 8, top + 5, "10", "end", 13)
    y632 = oy - (oy - top) * 0.632
    f.wire((ox, y632), (ox + 2 * sx, y632), dash=True, color=RED); f.wire((ox + 2 * sx, y632), (ox + 2 * sx, oy), dash=True, color=RED)
    f.text(ox - 8, y632 + 5, "6.32", "end", 13, color=RED); f.text(ox + 2 * sx, oy + 20, "2", size=13, color=RED)
    F["charge_curve"] = f

    f = Fig(470, 190, dx=40)
    f.vsrc(60, 40, 150, "50 V"); hswitch(f, 60, 120, 40, "t = 0"); f.res(120, 40, 220, 40, "4 kΩ"); f.ind(220, 40, 320, 40, "1 H")
    f.cap(320, 40, 400, 40, "1 μF"); f.wire((400, 40), (420, 40), (420, 150), (60, 150))
    F["rlc_damp"] = f

    # ---------------- AC
    f = Fig(360, 220)
    ox, oy = 80, 170
    f.wire((ox - 30, oy), (330, oy), dash=True, color="#bbb")
    f.arrow(ox, oy, 320, oy, BLUE, 3); f.text(325, oy + 22, "V", "end", bold=True, color=BLUE)
    a = math.radians(30); f.arrow(ox, oy, ox + 190 * math.cos(a), oy - 190 * math.sin(a), RED, 3)
    f.text(ox + 200 * math.cos(a), oy - 195 * math.sin(a) - 6, "I", bold=True, color=RED)
    f.path(f"M{ox + 70},{oy} A70,70 0 0 0 {ox + 70 * math.cos(a):.1f},{oy - 70 * math.sin(a):.1f}"); f.text(ox + 82, oy - 14, "30°", "start", 14)
    f.dot(ox, oy)
    F["phasor"] = f

    f = Fig(460, 220)
    ox, oy = 40, 110
    f.arrow(ox, oy, 440, oy); f.wire((ox, 20), (ox, 200)); f.text(436, oy + 22, "ωt", "end", italic=True)
    vp = " ".join(f"{ox + x:.1f},{oy - 80 * math.sin(x / 360 * 2 * math.pi):.1f}" for x in range(0, 381, 4))
    ip = " ".join(f"{ox + x:.1f},{oy - 50 * math.sin((x - 90) / 360 * 2 * math.pi):.1f}" for x in range(0, 381, 4))
    f.el.append(f'<polyline points="{vp}" stroke="{BLUE}" stroke-width="3"/><polyline points="{ip}" stroke="{RED}" stroke-width="3"/>')
    f.text(ox + 92, 22, "v", bold=True, italic=True, color=BLUE); f.text(ox + 190, 52, "i", bold=True, italic=True, color=RED)
    f.wire((ox + 90, oy), (ox + 90, oy + 8)); f.text(ox + 90, oy + 26, "90°", size=13); f.wire((ox + 180, oy), (ox + 180, oy + 8)); f.text(ox + 180, oy + 26, "180°", size=13)
    F["wave_lag"] = f

    f = Fig(460, 200)
    ox, oy = 50, 160
    f.arrow(ox, oy, 440, oy); f.arrow(ox, oy + 8, ox, 20); f.text(ox - 8, 30, "v (V)", "end", 13); f.text(436, oy + 36, "t (ms)", "end", 13)
    s = 45; top = 60
    d = f"M{ox},{oy} " + " ".join(f"L{ox + k * 4 * s},{oy} L{ox + k * 4 * s},{top} L{ox + (k * 4 + 1) * s},{top} L{ox + (k * 4 + 1) * s},{oy}" for k in range(2)) + f" L{ox + 8 * s},{oy}"
    f.path(d, BLUE, 3); f.text(ox - 8, top + 5, "10", "end", 13)
    for t in (1, 4, 5, 8): f.text(ox + t * s, oy + 20, str(t), size=13)
    F["pulse"] = f

    f = Fig(460, 200)
    ox, oy = 50, 160
    f.arrow(ox, oy, 440, oy); f.arrow(ox, oy + 8, ox, 20); f.text(ox - 8, 30, "v (V)", "end", 13); f.text(436, oy + 22, "t", "end", 13, italic=True)
    s = 120; top = 50
    d = f"M{ox},{oy} " + " ".join(f"L{ox + (k + 1) * s},{top} L{ox + (k + 1) * s},{oy}" for k in range(3))
    f.path(d, BLUE, 3); f.text(ox - 8, top + 5, "12", "end", 13); f.wire((ox, top), (ox + s, top), dash=True, color="#aaa")
    f.text(ox + s, oy + 20, "T", size=13, italic=True); f.text(ox + 2 * s, oy + 20, "2T", size=13, italic=True)
    F["saw"] = f

    f = Fig(420, 220, dx=40)
    f.vsrc(60, 40, 180, "V ~"); f.wire((60, 40), (120, 40)); f.res(120, 40, 220, 40, "R"); f.ind(220, 40, 330, 40, "L")
    f.wire((330, 40), (360, 40), (360, 180), (60, 180))
    f.wire((120, 40), (120, 110)); f.wire((220, 40), (220, 110)); f.wire((330, 40), (330, 110))
    f.wire((120, 110), (155, 110)); f.wire((185, 110), (220, 110)); meter(f, 170, 110, "V")
    f.wire((220, 110), (260, 110)); f.wire((290, 110), (330, 110)); meter(f, 275, 110, "V")
    f.text(170, 145, "60 V", color=BLUE, bold=True); f.text(275, 145, "80 V", color=BLUE, bold=True)
    F["voltmeters"] = f

    f = Fig(460, 230, dx=30)
    f.vsrc(60, 50, 190, "V ~"); f.wire((60, 50), (90, 50)); meter(f, 105, 50, "A"); f.wire((120, 50), (400, 50)); f.wire((60, 190), (400, 190))
    f.text(105, 26, "I = ?", color=RED, bold=True)
    for x, comp, lab, cur in ((190, "res", "R", "4 A"), (290, "ind", "L", "8 A"), (390, "cap", "C", "5 A")):
        getattr(f, comp)(x, 50, x, 190, lab); f.dot(x, 50) if x < 390 else None; f.dot(x, 190) if x < 390 else None
        f.text(x - 12, 100, cur, "end", 14, color=BLUE, bold=True)
    F["ammeters"] = f

    f = Fig(440, 220, dx=30)
    f.term(40, 50, "a", "left"); f.res(44, 50, 170, 50, "10 Ω"); f.wire((170, 50), (330, 50)); f.term(40, 190, "b", "left")
    f.ind(230, 50, 230, 190, "j10 Ω"); f.cap(330, 50, 330, 190, "−j5 Ω"); f.wire((330, 190), (44, 190)); f.dot(230, 50); f.dot(230, 190)
    F["acz"] = f

    f = Fig(380, 230)
    A, B, C = (50, 190), (330, 190), (330, 40)
    f.wire(A, B, color=BLUE, w=3); f.wire(B, C, color=RED, w=3); f.wire(A, C, color=INK, w=3)
    f.text(190, 215, "P = 8 kW", bold=True, color=BLUE); f.text(342, 120, "Q = ?", "start", bold=True, color=RED)
    f.text(170, 100, "S = 10 kVA", "end", bold=True); f.path("M110,190 A60,60 0 0 0 106,160"); f.text(120, 176, "φ", "start", italic=True)
    f.wire((314, 190), (314, 174), (330, 174), w=1.5)
    F["ptri"] = f

    f = Fig(430, 190, dx=110)
    f.vsrc(60, 40, 150, "100 V, 50 Hz"); f.wire((60, 40), (110, 40)); f.res(110, 40, 230, 40, "12 Ω"); f.ind(230, 40, 350, 40, "X_{L} = 16 Ω")
    f.wire((350, 40), (380, 40), (380, 150), (60, 150))
    F["ac_rl"] = f

    # ---------------- resonance
    f = Fig(460, 240, dx=60)
    ox, oy = 50, 200
    f.arrow(ox, oy, 440, oy); f.arrow(ox, oy + 8, ox, 20); f.text(ox - 8, 30, "I", "end", italic=True, bold=True); f.text(436, oy + 22, "f (kHz)", "end", 13)
    f0x, Q = 245, 6.0
    pts = []
    for i in range(0, 371, 3):
        x = ox + 10 + i; r = (x - f0x) / 95.0
        pts.append(f"{x},{oy - 150 / math.sqrt(1 + (Q * r) ** 2):.1f}")
    f.el.append(f'<polyline points="{" ".join(pts)}" stroke="{BLUE}" stroke-width="3"/>')
    yh = oy - 150 / math.sqrt(2); dxh = 95 / Q
    f.wire((ox, oy - 150), (f0x, oy - 150), dash=True, color="#999"); f.text(ox - 6, oy - 145, "I_{m}", "end", 13)
    f.wire((ox, yh), (f0x + dxh, yh), dash=True, color=RED); f.text(ox - 6, yh + 5, "0.707 I_{m}", "end", 12, color=RED)
    for x, lab in ((f0x - dxh, "9.8"), (f0x, "10"), (f0x + dxh, "10.2")):
        f.wire((x, oy), (x, oy - 150 if lab == "10" else yh), dash=True, color="#999" if lab == "10" else RED)
        f.text(x + (-10 if lab == "9.8" else 10 if lab == "10.2" else 0), oy + 20, lab, size=13)
    F["res_curve"] = f

    f = Fig(380, 220, dx=30)
    f.term(40, 40, None); f.term(40, 190, None); f.wire((44, 40), (320, 40)); f.wire((44, 190), (320, 190))
    f.res(160, 40, 160, 115, "10 Ω"); f.ind(160, 115, 160, 190, "1 mH"); f.cap(300, 40, 300, 190, "0.1 μF")
    f.dot(160, 40); f.dot(160, 190); f.text(30, 120, "Z", "end", 16, italic=True, bold=True)
    F["tank"] = f

    # ---------------- coupled, transformer
    f = Fig(460, 170)
    f.term(40, 80, "A", "left"); f.wire((44, 80), (90, 80)); f.ind(90, 80, 200, 80, "L_{1} = 4 mH"); f.wire((200, 80), (260, 80))
    f.ind(260, 80, 370, 80, "L_{2} = 9 mH"); f.wire((370, 80), (414, 80)); f.term(418, 80, "B")
    f.dot(116, 100, 5); f.dot(344, 100, 5)
    f.path("M150,118 C190,148 270,148 310,118", color=BLUE, w=1.8); f.text(230, 160, "k = 0.5", color=BLUE, bold=True)
    F["coupled"] = f

    f = Fig(420, 200)
    f.term(40, 50, None); f.term(40, 160, None); f.wire((44, 50), (150, 50)); f.wire((44, 160), (150, 160))
    f.ind(150, 50, 150, 160); f.ind(250, 50, 250, 160)
    f.wire((190, 40), (190, 170), w=2.5); f.wire((210, 40), (210, 170), w=2.5)
    f.wire((250, 50), (340, 50)); f.wire((250, 160), (340, 160)); f.res(340, 50, 340, 160, "8 Ω")
    f.text(200, 24, "5 : 1", bold=True); f.text(60, 112, "Z_{in}", "start", italic=True, bold=True); f.arrow(110, 105, 140, 105, head=7)
    F["xfmr"] = f

    # ---------------- three phase
    f = Fig(420, 260)
    N = (250, 150)
    f.res(250, 40, *N); f.res(160, 210, *N); f.res(340, 210, *N); f.dot(*N)
    f.text(266, 90, "10 Ω", "start"); f.text(190, 168, "10 Ω", "end"); f.text(310, 168, "10 Ω", "start")
    f.wire((40, 40), (250, 40)); f.wire((40, 210), (160, 210)); f.wire((340, 210), (380, 210), (380, 240), (40, 240))
    for y, l in ((40, "R"), (210, "Y"), (240, "B")): f.term(40, y, l, "left")
    f.text(100, 120, "400 V, 3-φ", bold=True, color=BLUE)
    F["star"] = f

    f = Fig(500, 260)
    for y, l in ((50, "R"), (130, "Y"), (210, "B")):
        f.term(30, y, l, "left"); f.wire((34, y), (340, y))
    f.el.append(f'<rect x="340" y="25" width="130" height="210" rx="10" fill="#eef3ff" stroke="{INK}"/>')
    f.text(405, 120, "Balanced", bold=True); f.text(405, 140, "3-φ load", bold=True)
    for y, w in ((50, "W_{1}"), (210, "W_{2}")):
        f.el.append(f'<rect x="120" y="{y - 14}" width="60" height="28" rx="4" fill="#fff" stroke="{RED}" stroke-width="2.5"/>')
        f.text(150, y + 5, w, bold=True, color=RED)
        f.wire((200, y), (200, 130), dash=True, color=RED); f.dot(200, y); f.dot(200, 130)
    f.text(150, 90, "5 kW", bold=True, color=BLUE); f.text(150, 250, "−1 kW", bold=True, color=BLUE)
    F["twowatt"] = f

    f = Fig(400, 260)
    A, B, C = (120, 210), (320, 210), (220, 50)
    f.res(*A, *B); f.res(*A, *C); f.res(*C, *B)
    f.text(220, 242, "20 Ω"); f.text(155, 125, "20 Ω", "end"); f.text(285, 125, "20 Ω", "start")
    f.wire((40, 50), C); f.wire((40, 210), A); f.wire(B, (360, 210), (360, 250), (40, 250))
    for p in (A, B, C): f.dot(*p)
    for y, l in ((50, "R"), (210, "Y"), (250, "B")): f.term(40, y, l, "left")
    f.text(100, 30, "400 V, 3-φ", bold=True, color=BLUE)
    F["delta_load"] = f

    # ---------------- two-port, filters
    f = Fig(420, 200)
    f.term(40, 40, "1", "left"); f.term(40, 160, "1′", "left"); f.term(380, 40, "2"); f.term(380, 160, "2′")
    f.res(44, 40, 210, 40, "2 Ω"); f.res(210, 40, 376, 40, "4 Ω"); f.res(210, 40, 210, 160, "6 Ω"); f.wire((44, 160), (376, 160))
    f.dot(210, 40); f.dot(210, 160)
    F["tnet"] = f

    f = Fig(420, 200)
    f.term(40, 40, "1", "left"); f.term(40, 160, "1′", "left"); f.term(380, 40, "2"); f.term(380, 160, "2′")
    f.wire((44, 40), (120, 40)); f.res(120, 40, 300, 40, "0.5 S"); f.wire((300, 40), (376, 40))
    f.res(120, 40, 120, 160, "0.1 S"); f.res(300, 40, 300, 160, "0.2 S"); f.wire((44, 160), (376, 160))
    for p in ((120, 40), (120, 160), (300, 40), (300, 160)): f.dot(*p)
    F["pinet"] = f

    f = Fig(400, 190)
    f.term(40, 40, None); f.term(40, 150, None); f.res(44, 40, 200, 40, "1 kΩ"); f.wire((200, 40), (356, 40)); f.cap(260, 40, 260, 150, "0.1 μF")
    f.wire((44, 150), (356, 150)); f.term(360, 40, None); f.term(360, 150, None); f.dot(260, 40); f.dot(260, 150)
    f.text(30, 100, "v_{i}", "end", italic=True, bold=True); f.text(372, 100, "v_{o}", "start", italic=True, bold=True)
    F["rcfilter"] = f

    f = Fig(420, 230, dx=40)
    f.vsrc(60, 40, 190, "30 V"); f.res(60, 40, 190, 40, "2 Ω"); f.wire((190, 40), (330, 40))
    f.res(220, 40, 220, 115, "3 Ω"); f.res(220, 115, 220, 190, "3 Ω"); f.res(330, 40, 330, 190, "6 Ω"); f.wire((330, 190), (60, 190))
    f.dot(220, 40); f.dot(220, 190); f.text(205, 135, "+", "end", bold=True); f.text(205, 182, "−", "end", bold=True)
    f.text(198, 160, "V_{x}", "end", bold=True, italic=True, color=RED)
    F["vx"] = f

    f = Fig(440, 190)
    f.term(40, 90, "A", "left"); f.wire((44, 90), (100, 90), (100, 40), (140, 40)); f.wire((100, 90), (100, 140), (140, 140))
    f.cap(140, 40, 220, 40, "2 μF"); f.cap(140, 140, 220, 140, "4 μF", off=(0, 48))
    f.wire((220, 40), (260, 40), (260, 140), (220, 140)); f.wire((260, 90), (300, 90)); f.cap(300, 90, 380, 90, "3 μF")
    f.wire((380, 90), (396, 90)); f.term(400, 90, "B"); f.dot(100, 90); f.dot(260, 90)
    F["cap_net"] = f
    return F
