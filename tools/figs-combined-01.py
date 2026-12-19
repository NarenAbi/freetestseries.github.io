# Figures for "Combined Subject Test 1" (Circuits + Electric & Magnetic Fields + Machines).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import hswitch
import math


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 22, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def diamond(f, x, y1, y2, label, plus_top=True):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 20)); f.wire((x, m + 20), (x, y2))
    f.el.append(f'<polygon points="{x},{m - 20} {x + 16},{m} {x},{m + 20} {x - 16},{m}" fill="#fff"/>')
    f.text(x, m - 5 if plus_top else m + 13, "+", size=14, bold=True); f.text(x, m + 13 if plus_top else m - 5, "−", size=14, bold=True)
    f.text(x + 24, m + 5, label, "start", 16)


def acsrc(f, x, y1, y2, label=None):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 18)); f.wire((x, m + 18), (x, y2))
    f.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
    f.path(f"M{x - 10},{m} q5,-10 10,0 t10,0")
    if label: f.text(x - 26, m + 5, label, "end", 15)


def meter(f, x, y, s):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff"/>'); f.text(x, y + 5, s, size=14, bold=True)


def figs():
    F = {}
    T, B = 50, 190
    # ===================================================== CIRCUITS
    f = Fig(400, 230, dx=50)
    f.vsrc(50, T, B, "24 V"); f.res(50, T, 200, T, "4 Ω"); f.wire((200, T), (320, T)); f.dot(200, T)
    f.res(200, T, 200, B, "6 Ω"); f.res(320, T, 320, B, "12 Ω"); f.wire((50, B), (320, B)); f.dot(200, B)
    f.arrow(296, 96, 296, 140, color=RED); f.text(286, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["c_sp"] = f

    f = Fig(420, 270, dx=40)
    A, Bn, C, D = (220, 40), (120, 140), (320, 140), (220, 240)
    f.res(*A, *Bn); f.res(*A, *C); f.res(*Bn, *D); f.res(*C, *D); f.res(Bn[0], 140, C[0], 140)
    for p in (A, Bn, C, D): f.dot(*p)
    f.text(150, 80, "2 Ω", "end"); f.text(290, 80, "3 Ω", "start"); f.text(150, 210, "4 Ω", "end"); f.text(290, 210, "6 Ω", "start")
    f.text(220, 128, "5 Ω")
    f.wire(A, (40, 40)); f.wire(D, (40, 240)); f.batt(40, 40, 240, "10 V")
    F["c_bridge"] = f

    f = Fig(430, 230, dx=50)
    f.vsrc(50, T, B, "24 V"); f.res(50, T, 180, T, "4 Ω"); f.res(180, T, 310, T, "2 Ω"); f.dot(180, T)
    f.res(180, T, 180, B, "4 Ω"); f.vsrc(310, T, B, "12 V", lab_left=False); f.wire((50, B), (310, B)); f.dot(180, B)
    f.arrow(160, 96, 160, 140, color=RED); f.text(150, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["c_mesh"] = f

    f = Fig(470, 250, dx=40)
    f.isrc(50, T, B, "6 A"); f.wire((50, T), (300, T)); f.dot(160, T); f.text(160, 34, "V_{1}", size=15, bold=True)
    f.res(160, T, 160, B, "2 Ω"); f.res(160, T, 300, T); f.text(230, 34, "2 Ω")
    f.res(300, T, 300, B, "4 Ω"); f.dot(300, T); f.text(300, 34, "V_{2}", size=15, bold=True)
    f.wire((300, T), (400, T)); f.isrc(400, T, B, "5 A", lab_left=False); f.wire((50, B), (400, B)); f.ground(230, B)
    F["c_nodal"] = f

    f = Fig(430, 230, dx=50)
    f.vsrc(50, T, B, "36 V"); f.res(50, T, 200, T, "6 Ω"); f.dot(200, T); f.res(200, T, 200, B, "3 Ω")
    f.res(200, T, 340, T, "2 Ω"); f.term(344, T, "A"); f.wire((50, B), (340, B)); f.term(344, B, "B"); f.dot(200, B)
    F["c_thev"] = f

    f = Fig(450, 230, dx=50)
    f.vsrc(50, T, B, "30 V"); f.res(50, T, 200, T, "10 Ω"); f.dot(200, T); f.res(200, T, 200, B, "15 Ω")
    f.wire((200, T), (330, T)); f.res(330, T, 330, B, "R_{L}"); f.arrow(310, 160, 352, 80, w=1.6, head=8)
    f.wire((50, B), (330, B)); f.dot(200, B)
    F["c_mpt"] = f

    f = Fig(470, 240, dx=50)
    f.vsrc(50, T, B, "20 V"); f.res(50, T, 200, T, "4 Ω"); f.dot(200, T); f.isrc(200, T, B, "2 A", lab_left=False)
    f.wire((200, T), (330, T)); f.term(334, T, "A"); f.wire((50, B), (330, B)); f.term(334, B, "B"); f.dot(200, B)
    f.wire((334, T + 5), (334, B - 5), color=RED, dash=True); f.arrow(372, 90, 372, 150, color=RED); f.text(382, 126, "I_{N}", "start", 15, color=RED)
    F["c_norton"] = f

    f = Fig(450, 230, dx=50)
    f.vsrc(50, T, B, "10 V"); f.res(50, T, 200, T, "5 Ω"); f.dot(200, T); f.res(200, T, 200, B, "5 Ω")
    f.wire((200, T), (330, T)); f.isrc(330, T, B, "2 A", lab_left=False); f.wire((50, B), (330, B)); f.dot(200, B)
    f.arrow(176, 96, 176, 140, color=RED); f.text(166, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["c_super"] = f

    f = Fig(440, 230, dx=50)
    f.vsrc(50, T, B, "12 V"); f.res(50, T, 190, T, "2 Ω"); f.res(190, T, 330, T, "4 Ω")
    diamond(f, 330, T, B, "2i"); f.wire((50, B), (330, B))
    f.arrow(100, 72, 150, 72, color=RED); f.text(160, 77, "i", "start", 16, color=RED, bold=True, italic=True)
    F["c_dep"] = f

    f = Fig(400, 260)
    A, Bp, C = (200, 40), (70, 220), (330, 220)
    f.res(*A, *Bp); f.res(*A, *C); f.res(*Bp, *C)
    for p, l, d in ((A, "A", (0, -12)), (Bp, "B", (-16, 6)), (C, "C", (16, 6))):
        f.dot(*p); f.text(p[0] + d[0], p[1] + d[1], l, size=16, bold=True)
    f.text(118, 124, "3 Ω", "end"); f.text(282, 124, "6 Ω", "start"); f.text(200, 248, "9 Ω")
    F["c_delta"] = f

    f = Fig(450, 230, dx=20)
    f.term(40, T, "A", "left"); f.term(40, B, "B", "left"); f.res(44, T, 170, T, "2 Ω"); f.dot(170, T)
    f.res(170, T, 170, B, "6 Ω"); f.res(170, T, 310, T, "1 Ω"); f.res(310, T, 310, B, "2 Ω"); f.wire((44, B), (310, B)); f.dot(170, B)
    F["c_ladder"] = f

    f = Fig(470, 240, dx=50)
    f.vsrc(50, T, B, "10 V"); hswitch(f, 50, 110, T); f.res(110, T, 230, T, "2 kΩ"); f.dot(230, T)
    f.res(230, T, 230, B, "3 kΩ"); f.wire((230, T), (350, T)); f.cap(350, T, 350, B); f.text(372, 126, "5 μF", "start", 15)
    f.wire((50, B), (350, B)); f.dot(230, B)
    F["c_rc"] = f

    f = Fig(440, 230, dx=50)
    f.vsrc(50, T, B, "20 V"); hswitch(f, 50, 120, T); f.res(120, T, 260, T, "5 Ω"); f.wire((260, T), (320, T))
    f.ind(320, T, 320, B, "0.5 H"); f.wire((50, B), (320, B))
    f.arrow(296, 96, 296, 140, color=RED); f.text(286, 124, "i(t)", "end", 15, color=RED, italic=True)
    F["c_rl"] = f

    f = Fig(480, 240, dx=50)
    f.vsrc(50, T, B, "24 V"); f.res(50, T, 170, T, "6 Ω"); hswitch(f, 170, 240, T, "opens at t = 0"); f.wire((240, T), (370, T)); f.dot(260, T)
    f.ind(260, T, 260, B, "0.6 H"); f.res(370, T, 370, B, "12 Ω"); f.wire((50, B), (370, B)); f.dot(260, B)
    f.arrow(240, 96, 240, 140, color=RED); f.text(232, 124, "i_{L}", "end", 15, color=RED, italic=True)
    F["c_rlopen"] = f

    f = Fig(470, 230, dx=40)
    f.cap(60, T, 60, B); f.text(36, 112, "10 μF", "end", 15); f.text(36, 132, "(12 V)", "end", 13)
    hswitch(f, 60, 150, T); f.wire((150, T), (330, T)); f.dot(220, T)
    f.res(220, T, 220, B, "4 kΩ"); f.res(330, T, 330, B, "12 kΩ"); f.wire((60, B), (330, B)); f.dot(220, B)
    F["c_capdis"] = f

    f = Fig(470, 220, dx=50)
    acsrc(f, 50, T, B, "v_{s}"); f.res(50, T, 170, T, "5 Ω"); f.ind(170, T, 290, T, "20 mH"); f.wire((290, T), (340, T))
    f.cap(340, T, 340, B, "50 μF"); f.wire((50, B), (340, B))
    F["c_rlcs"] = f

    f = Fig(480, 220, dx=50)
    acsrc(f, 50, T, B, "100 V"); f.res(50, T, 170, T, "6 Ω"); f.ind(170, T, 290, T); f.text(230, 30, "X_{L} = 12 Ω")
    f.wire((290, T), (350, T)); f.cap(350, T, 350, B); f.text(372, 126, "X_{C} = 4 Ω", "start", 15); f.wire((50, B), (350, B))
    F["c_acs"] = f

    f = Fig(480, 230, dx=50)
    acsrc(f, 50, T, B, "100 V"); f.wire((50, T), (360, T)); f.wire((50, B), (360, B))
    f.res(160, T, 160, B, "20 Ω"); f.ind(260, T, 260, B, "L"); f.cap(360, T, 360, B, "C")
    for x in (160, 260): f.dot(x, T); f.dot(x, B)
    f.arrow(80, 30, 126, 30, color=RED); f.text(136, 35, "I_{s}", "start", 15, color=RED)
    f.text(260, 225, "f = resonant frequency", size=13, italic=True)
    F["c_parres"] = f

    f = Fig(470, 240, dx=60)
    acsrc(f, 50, T, B + 10, "100∠0° V"); f.wire((50, T), (320, T)); f.wire((50, B + 10), (320, B + 10))
    f.res(180, T, 180, 120, "3 Ω"); f.ind(180, 120, 180, B + 10, "j4 Ω"); f.res(320, T, 320, 120, "8 Ω"); f.cap(320, 128, 320, B + 10)
    f.wire((320, 120), (320, 128)); f.text(342, 166, "−j6 Ω", "start", 15)
    for x in (180,): f.dot(x, T); f.dot(x, B + 10)
    f.arrow(80, 30, 126, 30, color=RED); f.text(136, 35, "I", "start", 15, color=RED)
    F["c_acpar"] = f

    f = Fig(420, 270)
    N = (210, 160)
    for ang, lab in ((90, "R"), (210, "Y"), (330, "B")):
        a = math.radians(ang); ex, ey = N[0] + 120 * math.cos(a), N[1] - 120 * math.sin(a)
        mx, my = N[0] + 60 * math.cos(a), N[1] - 60 * math.sin(a)
        f.wire(N, (mx, my)); f.el.append(f'<rect x="{mx - 14:.1f}" y="{my - 14:.1f}" width="28" height="28" rx="4" fill="#eef3ff" transform="rotate({-ang + 90:.1f} {mx:.1f} {my:.1f})"/>')
        f.wire((N[0] + 82 * math.cos(a), N[1] - 82 * math.sin(a)), (ex, ey)); f.term(ex, ey); f.text(ex + (0 if ang == 90 else (-16 if ang == 210 else 16)), ey + (-12 if ang == 90 else 6), lab, size=16, bold=True)
    f.dot(*N); f.text(N[0] + 10, N[1] + 26, "N", size=14, bold=True)
    f.text(20, 26, "Z_{ph} = (8 + j6) Ω", "start", 14); f.text(20, 46, "V_{L} = 400 V", "start", 14)
    F["c_3ph"] = f

    f = Fig(500, 250, dx=20)
    for i, (y, l) in enumerate(((50, "R"), (125, "Y"), (200, "B"))):
        f.term(30, y, l, "left"); f.wire((34, y), (380, y))
    for y, l, w in ((50, "W_{1}", "4 kW"), (200, "W_{2}", "2 kW")):
        f.el.append(f'<rect x="130" y="{y - 16}" width="60" height="32" rx="5" fill="#fff"/>'); f.text(160, y + 6, l, size=15, bold=True)
        f.text(220, y - 22, w, "start", 14, color=RED); f.wire((175, y + 16), (175, 125)); f.dot(175, 125)
    f.el.append('<rect x="380" y="30" width="90" height="190" rx="8" fill="#eef3ff"/>'); f.text(425, 120, "Balanced", size=13); f.text(425, 138, "3-φ load", size=13)
    F["c_2w"] = f

    f = Fig(460, 220, dx=20)
    f.term(40, T, "1", "left"); f.term(40, B, "1′", "left"); f.res(44, T, 200, T, "2 Ω"); f.res(200, T, 356, T, "3 Ω"); f.dot(200, T)
    f.res(200, T, 200, B, "4 Ω"); f.wire((44, B), (356, B)); f.dot(200, B); f.term(360, T, "2"); f.term(360, B, "2′")
    F["c_T"] = f

    f = Fig(460, 220, dx=20)
    f.term(40, T, "1", "left"); f.term(40, B, "1′", "left"); f.wire((44, T), (110, T)); f.res(110, T, 290, T, "1 S"); f.wire((290, T), (356, T))
    f.res(110, T, 110, B, "2 S"); f.res(290, T, 290, B, "3 S"); f.wire((44, B), (356, B)); f.term(360, T, "2"); f.term(360, B, "2′")
    for x in (110, 290): f.dot(x, T); f.dot(x, B)
    f.text(200, 212, "(values are admittances)", size=12, italic=True)
    F["c_pi"] = f

    f = Fig(440, 250, dx=50)
    f.batt(50, 40, 220, "12 V"); f.wire((50, 40), (330, 40)); f.wire((50, 220), (330, 220))
    f.res(190, 40, 190, 130, "2 Ω"); f.res(190, 130, 190, 220, "4 Ω"); f.res(330, 40, 330, 130, "6 Ω"); f.res(330, 130, 330, 220, "3 Ω")
    f.dot(190, 130); f.dot(330, 130); f.text(176, 135, "a", "end", 17, bold=True, color=RED); f.text(316, 135, "b", "end", 17, bold=True, color=RED)
    for x in (190,): f.dot(x, 40); f.dot(x, 220)
    F["c_vab"] = f

    f = Fig(470, 240, dx=40)
    f.isrc(50, T, B, "2 A"); f.wire((50, T), (150, T)); f.dot(150, T); f.text(150, 34, "V_{1}", size=15, bold=True)
    f.res(150, T, 150, B, "2 Ω"); f.battH(150, 300, T); f.text(225, 26, "10 V", size=14)
    f.text(206, 92, "+", size=15, bold=True); f.text(246, 92, "−", size=15, bold=True)
    f.dot(300, T); f.text(300, 34, "V_{2}", size=15, bold=True); f.res(300, T, 300, B, "4 Ω"); f.wire((50, B), (300, B)); f.ground(220, B)
    F["c_supnode"] = f

    f = Fig(460, 200)
    ox, oy = 50, 160; axes(f, ox, oy, 440, 20, "t", "v (V)")
    pts = []
    for k in range(3):
        x0 = ox + k * 120; pts += [(x0, oy), (x0 + 120, oy - 110), (x0 + 120, oy)]
    poly(f, pts)
    f.text(ox - 6, oy - 106, "12", "end", 13); f.wire((ox, oy - 110), (ox + 120, oy - 110), dash=True, color="#888", w=1.4)
    f.text(ox + 120, oy + 20, "T", size=13); f.text(ox + 240, oy + 20, "2T", size=13)
    F["c_wave"] = f

    f = Fig(420, 250)
    P = {1: (70, 130), 2: (200, 40), 3: (330, 130), 4: (200, 220), 5: (200, 130)}
    edges = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 5), (5, 3), (2, 5), (5, 4)]
    for a, b in edges:
        f.wire(P[a], P[b], color=BLUE, w=2.4)
    for k, p in P.items():
        f.el.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="11" fill="#fff" stroke="{INK}" stroke-width="2"/>'); f.text(p[0], p[1] + 5, str(k), size=12, bold=True)
    F["c_graph"] = f

    f = Fig(470, 230, dx=40)
    f.isrc(50, T, B, "12 A"); f.wire((50, T), (340, T)); f.wire((50, B), (340, B))
    for x, l in ((150, "2 Ω"), (250, "3 Ω"), (340, "6 Ω")):
        f.res(x, T, x, B, l)
    for x in (150, 250): f.dot(x, T); f.dot(x, B)
    f.arrow(226, 96, 226, 140, color=RED); f.text(216, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["c_cdiv"] = f

    f = Fig(480, 230, dx=70)
    acsrc(f, 50, T, B, "10∠0° V"); f.res(50, T, 160, T, "3 Ω"); f.ind(160, T, 270, T, "j4 Ω"); f.wire((270, T), (300, T))
    f.term(304, T, "a"); f.wire((50, B), (300, B)); f.term(304, B, "b")
    f.el.append('<rect x="340" y="90" width="50" height="60" rx="6" fill="#eef3ff"/>'); f.text(365, 126, "Z_{L}", size=15, bold=True)
    f.wire((308, T), (365, T), (365, 90), dash=True); f.wire((308, B), (365, B), (365, 150), dash=True)
    F["c_acmpt"] = f

    f = Fig(480, 260, dx=50)
    ox, oy = 50, 220; axes(f, ox, oy, 460, 20, "f (Hz)", "I")
    pts = [(ox + 20 + i * 2, oy - 170 / math.sqrt(1 + ((i - 100) / 26) ** 2)) for i in range(0, 196)]
    poly(f, pts)
    yi, y7 = oy - 170, oy - 170 * 0.707
    f.wire((ox, yi), (ox + 220, yi), dash=True, color="#888", w=1.4); f.text(ox - 6, yi + 5, "I_{max}", "end", 13)
    f.wire((ox, y7), (ox + 290, y7), dash=True, color=RED, w=1.4); f.text(ox - 6, y7 + 5, "0.707 I_{max}", "end", 12, color=RED)
    for i, l in ((74, "950"), (126, "1050"), (100, "1000")):
        x = ox + 20 + i * 2; f.wire((x, oy), (x, y7 if i != 100 else yi), dash=True, color="#888", w=1.2); f.text(x, oy + 20, l, size=12)
    F["c_reso"] = f

    f = Fig(470, 240)
    ox, oy = 60, 200; axes(f, ox, oy, 450, 20, "t (ms)", "i (A)")
    pts = [(ox + t * 3.6, oy - 150 * (1 - math.exp(-t / 20))) for t in range(0, 108)]
    poly(f, pts)
    f.wire((ox, oy - 150), (ox + 380, oy - 150), dash=True, color="#888", w=1.4); f.text(ox - 6, oy - 145, "4", "end", 13)
    y = oy - 150 * 0.632; x = ox + 20 * 3.6
    f.wire((ox, y), (x, y), (x, oy), dash=True, color=RED, w=1.4); f.text(ox - 6, y + 5, "2.528", "end", 12, color=RED); f.text(x, oy + 18, "20", size=12, color=RED)
    f.text(250, 40, "Series RL circuit, R = 5 Ω, step input", size=13, italic=True)
    F["c_rlgraph"] = f

    # ===================================================== FIELDS
    f = Fig(460, 140)
    f.wire((40, 80), (420, 80), color="#999", w=1.4)
    for x, l in ((80, "+4 μC"), (380, "+16 μC")):
        f.el.append(f'<circle cx="{x}" cy="80" r="13" fill="#fde2e2" stroke="{RED}" stroke-width="2"/>'); f.text(x, 85, "+", size=15, bold=True, color=RED); f.text(x, 116, l, size=14)
    f.arrow(100, 40, 360, 40, color="#666", w=1.4); f.arrow(360, 40, 100, 40, color="#666", w=1.4); f.text(230, 32, "0.6 m", size=14)
    F["e_charges"] = f

    f = Fig(360, 300)
    c = [(80, 60), (280, 60), (280, 260), (80, 260)]
    f.wire(*c, c[0], dash=True, color="#888", w=1.5)
    for p in c:
        f.el.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="12" fill="#fde2e2" stroke="{RED}" stroke-width="2"/>'); f.text(p[0], p[1] + 5, "+", size=14, bold=True, color=RED)
    f.dot(180, 160); f.text(192, 154, "O", "start", 15, bold=True)
    f.text(180, 40, "a = √2 m", size=14); f.text(180, 292, "each charge = +1 nC", size=13, italic=True)
    F["e_square"] = f

    f = Fig(530, 280)
    f.el.append('<path d="M60,40 H400 V230 H60 Z M110,90 H350 V180 H110 Z" fill="#d9dee8" fill-rule="evenodd" stroke="#1b2333" stroke-width="2"/>')
    f.el.append('<rect x="394" y="122" width="12" height="26" fill="#fff" stroke="none"/>'); f.wire((394, 122), (406, 122)); f.wire((394, 148), (406, 148))
    f.text(430, 140, "air gap", "start", 13, color=RED); f.text(430, 158, "1 mm", "start", 13, color=RED)
    for i in range(6):
        y = 100 + i * 14; f.path(f"M48,{y} Q85,{y - 10} 122,{y}", color="#b45309", w=2.4)
    f.text(40, 28, "N = 500 turns", "start", 13); f.text(40, 258, "I = 2 A", "start", 13)
    f.text(230, 140, "Core: μ_{r} → ∞", size=13); f.text(230, 160, "A = 10 cm^{2}", size=13)
    F["e_gap"] = f

    f = Fig(420, 220)
    for x in (130, 290):
        f.el.append(f'<circle cx="{x}" cy="110" r="16" fill="#fff"/><circle cx="{x}" cy="110" r="4" fill="{INK}"/>')
        f.text(x, 154, "100 A", size=14)
    f.text(210, 214, "(both currents out of the page)", size=12, italic=True)
    f.arrow(146, 70, 274, 70, color="#666", w=1.4); f.arrow(274, 70, 146, 70, color="#666", w=1.4); f.text(210, 62, "0.1 m", size=14)
    F["e_wires"] = f

    f = Fig(460, 150)
    f.term(30, 100); f.wire((34, 100), (90, 100)); f.ind(90, 100, 190, 100); f.wire((190, 100), (250, 100))
    f.ind(250, 100, 350, 100); f.wire((350, 100), (420, 100)); f.term(424, 100)
    f.dot(100, 84, 4.5); f.dot(260, 84, 4.5)
    f.text(140, 72, "L_{1} = 2 H", size=14); f.text(300, 72, "L_{2} = 8 H", size=14); f.text(220, 136, "k = 0.75", size=14)
    F["e_coupled"] = f

    f = Fig(470, 230)
    f.term(40, 60); f.term(40, 180); f.wire((44, 60), (130, 60)); f.wire((44, 180), (130, 180))
    f.ind(130, 60, 130, 180); f.ind(300, 60, 300, 180); f.wire((300, 60), (400, 60)); f.wire((300, 180), (400, 180)); f.term(404, 60); f.term(404, 180)
    f.dot(116, 76, 4.5); f.dot(316, 76, 4.5)
    f.text(30, 125, "i_{1}", "end", 15, italic=True); f.arrow(70, 50, 110, 50, color=RED)
    f.text(215, 110, "M = 0.2 H", size=14); f.path("M150,100 Q215,70 280,100", color=BLUE, w=1.6)
    f.text(420, 125, "v_{2}", "start", 15, italic=True); f.text(215, 222, "i_{1} = 10 sin 100t A", size=13, italic=True)
    F["e_mutual"] = f

    f = Fig(440, 300)
    ox, oy = 220, 150
    f.arrow(30, oy, 420, oy); f.arrow(ox, 290, ox, 14); f.text(414, oy + 20, "H", "end", 14); f.text(ox + 8, 22, "B", "start", 14)
    up = [(ox - 170 + i * 4, oy - 110 * math.tanh((i * 4 - 120) / 55)) for i in range(0, 86)]
    dn = [(2 * ox - x, 2 * oy - y) for x, y in up]
    poly(f, up); poly(f, dn)
    br = oy - 110 * math.tanh((170 - 120) / 55); hc = ox - 170 + 120
    f.dot(ox, br); f.text(ox - 8, br - 8, "P", "end", 15, bold=True, color=RED)
    f.dot(hc, oy); f.text(hc - 4, oy + 22, "Q", "end", 15, bold=True, color=RED)
    F["e_bh"] = f

    f = Fig(440, 230)
    f.el.append('<rect x="60" y="40" width="320" height="10" fill="#475569"/><rect x="60" y="180" width="320" height="10" fill="#475569"/>')
    f.el.append('<rect x="60" y="50" width="320" height="43" fill="#e0f2fe" stroke="none"/><rect x="60" y="93" width="320" height="87" fill="#fef3c7" stroke="none"/>')
    f.wire((60, 93), (380, 93), w=1.2)
    f.text(220, 77, "d_{1} = 1 mm, ε_{r1} = 2", size=14); f.text(220, 142, "d_{2} = 2 mm, ε_{r2} = 4", size=14)
    f.text(220, 222, "Plate area A = 0.1 m^{2}", size=13, italic=True)
    F["e_dielec"] = f

    f = Fig(420, 250)
    for i in range(5):
        for j in range(4):
            x, y = 70 + i * 70, 50 + j * 55; f.text(x, y + 6, "×", size=20, color=BLUE)
    f.wire((210, 30), (210, 230), w=5, color="#b45309"); f.arrow(222, 130, 300, 130, color=RED, w=2.4); f.text(306, 126, "v", "start", 16, color=RED, italic=True, bold=True)
    f.text(30, 245, "B into the page", "start", 12, italic=True)
    F["e_moving"] = f

    # ===================================================== MACHINES
    f = Fig(480, 280)
    ox, oy = 50, 240; axes(f, ox, oy, 460, 20, "", "Torque")
    f.text(460, oy + 22, "slip s → 0", "end", 12); f.text(ox, oy + 22, "s = 1", "start", 12)
    sm = 0.25
    pts = []
    for k in range(0, 101):
        s = 1 - k / 100
        if s <= 0: s = 1e-4
        Tq = 2 / (s / sm + sm / s); pts.append((ox + 400 * (1 - s), oy - 190 * Tq))
    poly(f, pts)
    xm = ox + 400 * (1 - sm); f.wire((xm, oy), (xm, oy - 190), dash=True, color=RED, w=1.4); f.text(xm, oy + 22, "s_{m}", size=13, color=RED)
    f.text(ox + 150, oy - 40, "Region A", size=14, bold=True, color="#555"); f.text(xm + 48, oy - 40, "B", size=15, bold=True, color="#555")
    F["m_ts"] = f

    f = Fig(470, 280)
    ox, oy = 60, 240; axes(f, ox, oy, 450, 20, "I_{f} (A)", "E (V)")
    pts = [(ox + i, oy - 200 * (1 - math.exp(-i / 120))) for i in range(0, 380, 4)]
    poly(f, pts)
    # critical resistance line: tangent at origin, slope 200/120 px/px; scale: 60 px = 1 A, 0.8 px = 1 V
    f.wire((ox, oy), (ox + 132, oy - 220), dash=True, color=RED, w=2)
    f.dot(ox + 120, oy - 200); f.wire((ox + 120, oy - 200), (ox + 120, oy), dash=True, color="#888", w=1.2); f.wire((ox, oy - 200), (ox + 120, oy - 200), dash=True, color="#888", w=1.2)
    f.text(ox + 120, oy + 18, "2", size=12); f.text(ox - 6, oy - 195, "240", "end", 12)
    f.text(ox + 140, oy - 222, "tangent to the OCC", "start", 12, color=RED)
    F["m_occ"] = f

    f = Fig(470, 270)
    ox, oy = 60, 230; axes(f, ox, oy, 450, 20, "Torque", "Speed")
    poly(f, [(ox + 20 + i * 4, oy - 30 - 9000 / (i * 4 + 50)) for i in range(0, 95)], color=RED)
    poly(f, [(ox, oy - 150), (ox + 380, oy - 132)], color=BLUE)
    poly(f, [(ox + i * 4, oy - 160 + 0.0006 * (i * 4) ** 2 + 0.05 * i * 4) for i in range(0, 95)], color=GREEN)
    f.text(ox + 70, oy - 196, "1", size=15, bold=True, color=RED); f.text(ox + 390, oy - 130, "2", "start", 15, bold=True, color=BLUE)
    f.text(ox + 390, oy - 50, "3", "start", 15, bold=True, color=GREEN)
    F["m_dcchar"] = f

    f = Fig(470, 270)
    ox, oy = 60, 230; axes(f, ox, oy, 450, 20, "Field current I_{f}", "Power factor")
    pts = [(ox + i * 4, oy - 180 / (1 + ((i * 4 - 190) / 90) ** 2)) for i in range(0, 95)]
    poly(f, pts)
    f.wire((ox + 190, oy), (ox + 190, oy - 180), dash=True, color="#888", w=1.2); f.text(ox + 196, oy - 184, "pf = 1", "start", 12)
    f.text(ox + 70, oy - 20, "Region X", size=14, bold=True, color="#555"); f.text(ox + 320, oy - 20, "Region Y", size=14, bold=True, color="#555")
    F["m_invv"] = f

    f = Fig(500, 230, dx=20)
    f.term(30, T); f.term(30, B); f.res(34, T, 150, T, "R_{1}"); f.ind(150, T, 260, T, "X_{1}"); f.dot(290, T); f.wire((260, T), (290, T))
    f.res(290, T, 290, B); f.text(306, 126, "R_{0}", "start", 15, bold=True, color=RED); f.wire((290, T), (380, T)); f.ind(380, T, 380, B); f.text(396, 126, "X_{0}", "start", 15, bold=True, color=RED)
    f.wire((380, T), (450, T)); f.term(454, T); f.wire((34, B), (450, B)); f.term(454, B); f.dot(290, B); f.dot(380, B)
    f.text(30, 222, "Primary side", "start", 12, italic=True); f.text(454, 222, "to referred load", "end", 12, italic=True)
    F["m_eqc"] = f

    f = Fig(470, 262)
    ox, oy = 60, 220; axes(f, ox, oy, 450, 20, "", "Efficiency η"); f.text(250, 250, "Load (fraction of full load) →", size=12)
    pts = [(ox + 360 * x, oy - 190 * (x / (x + 0.36 * 0.6 / 1 * 0 + 0.02 * (1 + x * x / 0.36)) if x > 0 else 0)) for x in [i / 100 for i in range(1, 106)]]
    lo = min(p[1] for p in pts); pts = [(x, oy - (oy - y) * 170 / (oy - lo)) for x, y in pts]
    poly(f, pts)
    xm = ox + 360 * 0.6; f.wire((xm, oy), (xm, oy - 170), dash=True, color=RED, w=1.4); f.text(xm, oy + 18, "0.6", size=12, color=RED)
    f.text(xm + 8, oy - 180, "η_{max}", "start", 13, color=RED); f.text(ox + 360, oy + 18, "1.0", size=12)
    F["m_eff"] = f

    f = Fig(450, 240, dx=40)
    f.vsrc(50, T, B, "220 V"); f.wire((50, T), (330, T)); f.wire((50, B), (330, B))
    f.res(180, T, 180, B, "R_{sh} = 110 Ω"); f.res(330, T, 330, 105, "R_{a} = 0.2 Ω"); f.el.append('<circle cx="330" cy="140" r="22" fill="#fff"/>'); f.text(330, 146, "M", size=16, bold=True)
    f.wire((330, 105), (330, 118)); f.wire((330, 162), (330, B)); f.dot(180, T); f.dot(180, B)
    f.arrow(90, 30, 140, 30, color=RED); f.text(150, 35, "I_{L} = 42 A", "start", 14, color=RED)
    F["m_shunt"] = f

    f = Fig(500, 230, dx=20)
    f.term(30, T); f.term(30, B); f.res(34, T, 150, T, "R_{1}"); f.ind(150, T, 260, T, "X_{1}"); f.wire((260, T), (300, T)); f.dot(300, T)
    f.res(300, T, 300, B, "R_{0}"); f.wire((300, T), (330, T)); f.ind(330, T, 420, T, "X_{2}′"); f.wire((420, T), (450, T))
    f.res(450, T, 450, B); f.text(442, 116, "R_{2}′ (1 − s)/s", "end", 13, color=RED)
    f.wire((34, B), (450, B)); f.dot(300, B)
    f.text(240, 222, "R_{2}′ = 0.25 Ω,  s = 0.05", size=13, italic=True)
    F["m_imeq"] = f
    return F
