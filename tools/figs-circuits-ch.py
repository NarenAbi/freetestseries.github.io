# Figures for the Electrical Circuits chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import hswitch
import math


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


def dep_i(f, x, y1, y2, label, down=True):
    """Diamond (dependent) current source on a vertical wire."""
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 20)); f.wire((x, m + 20), (x, y2))
    f.el.append(f'<polygon points="{x},{m - 20} {x + 16},{m} {x},{m + 20} {x - 16},{m}" fill="#fff"/>')
    if down: f.arrow(x, m - 11, x, m + 11, head=7)
    else: f.arrow(x, m + 11, x, m - 11, head=7)
    f.text(x + 24, m + 5, label, "start", 15)


def meter(f, x, y, s):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff"/>'); f.text(x, y + 5, s, size=14, bold=True)


def zbox(f, x1, y1, x2, y2, label, off=(0, 0)):
    """Impedance box between two points (horizontal or vertical)."""
    L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); s = (L - 44) / 2
    f.el.append(f'<g transform="translate({x1},{y1}) rotate({a:.2f})"><line x1="0" y1="0" x2="{s:.1f}" y2="0"/>'
                f'<line x1="{s + 44:.1f}" y1="0" x2="{L:.1f}" y2="0"/><rect x="{s:.1f}" y="-9" width="44" height="18" rx="3" fill="#eef3ff"/></g>')
    mx, my = (x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1]
    f.text(mx, my, label, size=14, color=BLUE, bold=True)


def figs():
    F = {}
    T, B = 50, 190
    # =========================================================== CHAPTER 1
    f = Fig(400, 230, dx=50)
    f.vsrc(50, T, B, "60 V"); f.res(50, T, 180, T, "4 Ω"); f.dot(180, T); f.res(180, T, 180, B, "12 Ω")
    f.wire((180, T), (320, T)); f.res(320, T, 320, 120, "2 Ω"); f.res(320, 120, 320, B, "4 Ω")
    f.wire((50, B), (320, B)); f.dot(180, B)
    f.arrow(160, 96, 160, 140, color=RED); f.text(150, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["c1_ser"] = f

    f = Fig(400, 230, dx=50)
    f.isrc(50, T, B, "18 A"); f.wire((50, T), (330, T)); f.wire((50, B), (330, B))
    for x, l in ((150, "2 Ω"), (240, "3 Ω"), (330, "6 Ω")):
        f.res(x, T, x, B, l)
        if x < 330: f.dot(x, T); f.dot(x, B)
    F["c1_cdiv"] = f

    f = Fig(400, 230, dx=50)
    f.vsrc(50, T, B, "24 V"); f.wire((50, T), (180, T)); f.res(180, T, 180, 120, "8 kΩ"); f.dot(180, 120)
    f.res(180, 120, 180, B, "8 kΩ"); f.wire((180, 120), (300, 120)); f.res(300, 120, 300, B, "R_{L} = 8 kΩ")
    f.wire((50, B), (300, B)); f.dot(180, B)
    f.text(240, 110, "V_{out}", size=15, color=BLUE, bold=True)
    F["c1_vdiv"] = f

    f = Fig(440, 240, dx=10)
    P, Q = (150, 120), (290, 120)
    f.wire(P, Q); f.dot(*P, r=5); f.dot(*Q, r=5); f.text(150, 146, "P", size=16, bold=True); f.text(272, 146, "Q", "end", 16, bold=True)
    f.arrow(40, 120, 140, 120, color=RED); f.text(80, 110, "10 A", size=15, color=RED, bold=True)
    f.arrow(150, 110, 150, 40, color=RED); f.text(160, 62, "4 A", "start", 15, color=RED, bold=True)
    f.arrow(290, 210, 290, 130, color=RED); f.text(300, 190, "2 A", "start", 15, color=RED, bold=True)
    f.arrow(290, 110, 290, 40, color=RED); f.text(300, 62, "1 A", "start", 15, color=RED, bold=True)
    f.arrow(300, 120, 410, 120, color=BLUE); f.text(360, 110, "I_{x}", size=16, color=BLUE, bold=True)
    f.text(220, 110, "PQ branch", size=12, color="#64748b")
    F["c1_kcl"] = f

    f = Fig(410, 230, dx=50)
    f.vsrc(50, T, B, "30 V"); f.res(50, T, 330, T, "2 Ω"); f.vsrc(330, T, B, "10 V", lab_left=False)
    f.res(50, B, 190, B, "3 Ω"); f.res(190, B, 330, B, "5 Ω")
    f.arrow(170, 74, 230, 74, color=RED); f.text(200, 98, "I", size=15, color=RED, bold=True, italic=True)
    F["c1_kvl"] = f

    f = Fig(420, 230, dx=50)
    f.vsrc(50, T, B, "42 V"); f.res(50, T, 190, T, "6 Ω"); f.dot(190, T); f.res(190, T, 190, B, "3 Ω")
    f.res(190, T, 330, T, "4 Ω"); f.res(330, T, 330, B, "2 Ω"); f.wire((50, B), (330, B)); f.dot(190, B)
    f.arrow(312, 96, 312, 140, color=RED); f.text(302, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["c1_mesh"] = f

    f = Fig(420, 250, dx=50)
    f.vsrc(50, T, B, "12 V"); f.res(50, T, 200, T, "4 Ω"); f.dot(200, T); f.text(200, 34, "V", size=16, bold=True, color=BLUE)
    f.res(200, T, 200, B, "4 Ω"); f.wire((200, T), (330, T)); f.isrc(330, T, B, "4.5 A", up=True, lab_left=False)
    f.wire((50, B), (330, B)); f.ground(200, B)
    F["c1_node"] = f

    f = Fig(420, 250, dx=50)
    f.isrc(50, T, B, "9 A", up=True); f.wire((50, T), (150, T)); f.dot(150, T)
    f.battH(150, 310, T, None, plus_left=True); f.text(222, T - 18, "+", size=16, bold=True); f.text(242, T - 18, "−", size=16, bold=True)
    f.text(230, T + 34, "6 V", size=15)
    f.res(150, T, 150, B, "2 Ω"); f.res(310, T, 310, B, "4 Ω"); f.dot(310, T)
    f.text(150, 32, "V_{1}", size=15, bold=True, color=BLUE); f.text(310, 32, "V_{2}", size=15, bold=True, color=BLUE)
    f.wire((50, B), (310, B)); f.ground(230, B)
    F["c1_snode"] = f

    f = Fig(420, 250, dx=50)
    f.vsrc(50, T, B, "10 V"); f.res(50, T, 200, T, "2 Ω"); f.dot(200, T); f.text(200, 34, "V_{x}", size=15, bold=True, color=BLUE)
    f.res(200, T, 200, B, "4 Ω"); f.wire((200, T), (320, T)); dep_i(f, 320, T, B, "0.5 V_{x}")
    f.wire((50, B), (320, B)); f.ground(200, B)
    F["c1_dep"] = f

    f = Fig(400, 280, dx=20)
    A, C, D, Bn = (60, 140), (190, 50), (190, 230), (320, 140)
    f.res(*A, *C); f.res(*A, *D); f.res(*C, *D); f.res(*C, *Bn); f.res(*D, *Bn)
    for p in (A, C, D, Bn): f.dot(*p)
    f.text(108, 82, "6 Ω", "end"); f.text(108, 210, "4 Ω", "end"); f.text(204, 145, "9 Ω", "start")
    f.text(272, 82, "3 Ω", "start"); f.text(272, 210, "2 Ω", "start")
    f.wire(A, (20, 140)); f.term(20, 140, "A", side="left"); f.wire(Bn, (360, 140)); f.term(360, 140, "B")
    F["c1_bridge"] = f

    f = Fig(400, 250, dx=20)
    N = {1: (60, 60), 2: (200, 60), 3: (340, 60), 4: (60, 200), 5: (200, 200), 6: (340, 200)}
    for a, b in ((1, 2), (2, 3), (4, 5), (5, 6), (1, 4), (2, 5), (3, 6), (1, 5), (2, 6)):
        f.wire(N[a], N[b], color=BLUE, w=2.5)
    for k, (x, y) in N.items():
        f.dot(x, y, r=6); f.text(x + (-14 if x < 100 else 14), y + (-10 if y < 100 else 24), str(k), "middle", 15, bold=True)
    F["c1_graph"] = f

    f = Fig(420, 230, dx=50)
    f.vsrc(50, T, B, "12 V"); f.cap(50, T, 200, T, "C_{1} = 3 μF"); f.dot(200, T)
    f.cap(200, T, 200, B, "C_{2} = 2 μF"); f.wire((200, T), (330, T)); f.cap(330, T, 330, B, "C_{3} = 4 μF")
    f.wire((50, B), (330, B)); f.dot(200, B)
    F["c1_cap"] = f

    f = Fig(430, 230, dx=50)
    f.vsrc(50, T, B, "20 V"); f.res(50, T, 150, T, "2 Ω"); f.ind(150, T, 260, T, "0.5 H"); f.dot(260, T)
    f.res(260, T, 260, B, "8 Ω"); f.wire((260, T), (370, T)); f.res(370, T, 370, 120, "4 Ω"); f.cap(370, 120, 370, B, "10 μF")
    f.wire((50, B), (370, B)); f.dot(260, B)
    F["c1_lc"] = f

    # =========================================================== CHAPTER 2
    f = Fig(430, 240, dx=50)
    f.vsrc(50, T, B, "18 V"); f.res(50, T, 170, T, "6 Ω"); f.dot(170, T); f.res(170, T, 170, B, "3 Ω")
    f.res(170, T, 290, T, "2 Ω"); f.dot(290, T); f.isrc(290, T, B, "3 A", up=True, lab_left=False)
    f.wire((290, T), (380, T)); f.term(384, T, "a"); f.wire((50, B), (380, B)); f.term(384, B, "b"); f.dot(170, B); f.dot(290, B)
    F["t_th"] = f

    f = Fig(410, 230, dx=50)
    f.vsrc(50, T, B, "30 V"); f.res(50, T, 180, T, "6 Ω"); f.dot(180, T); f.res(180, T, 180, B, "3 Ω")
    f.res(180, T, 310, T, "2 Ω"); f.term(314, T, "A"); f.wire((50, B), (310, B)); f.term(314, B, "B"); f.dot(180, B)
    F["t_no"] = f

    f = Fig(410, 230, dx=50)
    f.vsrc(50, T, B, "12 V"); f.res(50, T, 180, T, "4 Ω"); f.dot(180, T); f.res(180, T, 180, B, "6 Ω")
    f.wire((180, T), (310, T)); f.isrc(310, T, B, "5 A", up=True, lab_left=False); f.wire((50, B), (310, B)); f.dot(180, B)
    f.arrow(160, 96, 160, 140, color=RED); f.text(150, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["t_sp"] = f

    f = Fig(440, 230, dx=50)
    f.vsrc(50, T, B, "40 V"); f.res(50, T, 180, T, "10 Ω"); f.dot(180, T); f.res(180, T, 180, B, "10 Ω")
    f.res(180, T, 320, T, "5 Ω"); f.res(320, T, 320, B, "R_{L}"); f.arrow(300, 160, 342, 80, w=1.6, head=8)
    f.wire((50, B), (320, B)); f.dot(180, B)
    F["t_mpt"] = f

    f = Fig(440, 240, dx=50)
    f.vsrc(50, T, B, "12 V"); f.res(50, T, 200, T, "6 Ω"); f.dot(200, T); f.res(200, T, 200, B, "3 Ω")
    f.wire((200, T), (300, T)); dep_i(f, 300, T, B, "0.5 V_{ab}"); f.dot(300, T)
    f.wire((300, T), (390, T)); f.term(394, T, "a"); f.wire((50, B), (390, B)); f.term(394, B, "b"); f.dot(200, B); f.dot(300, B)
    F["t_dep"] = f

    f = Fig(420, 230, dx=50)
    f.vsrc(50, T, B, "24 V"); f.res(50, T, 190, T, "4 Ω"); f.dot(190, T); f.res(190, T, 190, B, "12 Ω")
    f.res(190, T, 320, T, "6 Ω"); f.wire((320, T), (320, 105)); meter(f, 320, 120, "A"); f.wire((320, 135), (320, B))
    f.wire((50, B), (320, B)); f.dot(190, B)
    F["t_rec"] = f

    f = Fig(440, 240, dx=40)
    for x, v, r in ((80, "10 V", "1 Ω"), (210, "12 V", "2 Ω"), (340, "8 V", "4 Ω")):
        f.res(x, T, x, 112, r); f.vsrc(x, 112, B + 10, v)
    f.wire((80, T), (380, T)); f.wire((80, B + 10), (380, B + 10)); f.dot(210, T); f.dot(340, T); f.dot(210, B + 10); f.dot(340, B + 10)
    f.term(384, T); f.term(384, B + 10); f.text(400, 130, "V", "start", 16, bold=True, color=BLUE)
    F["t_mill"] = f

    f = Fig(410, 230, dx=80)
    acsrc(f, 50, T, B, "100∠0° V"); f.res(50, T, 200, T, "10 Ω"); f.dot(200, T); f.ind(200, T, 200, B, "j10 Ω")
    f.wire((200, T), (310, T)); f.term(314, T, "a"); f.wire((50, B), (310, B)); f.term(314, B, "b"); f.dot(200, B)
    F["t_ac"] = f

    f = Fig(420, 230, dx=50)
    f.vsrc(50, T, B, "18 V"); f.res(50, T, 190, T, "3 Ω"); f.dot(190, T); f.res(190, T, 190, B, "2 Ω")
    f.res(190, T, 330, T, "6 Ω"); f.vsrc(330, T, B, "6 V", lab_left=False); f.wire((50, B), (330, B)); f.dot(190, B)
    f.arrow(170, 96, 170, 140, color=RED); f.text(160, 124, "I", "end", 16, color=RED, bold=True, italic=True)
    F["t_sp2"] = f

    f = Fig(400, 230, dx=50)
    f.isrc(50, T, B, "6 A"); f.wire((50, T), (150, T)); f.dot(150, T); f.res(150, T, 150, B, "6 Ω")
    f.res(150, T, 280, T, "3 Ω"); f.res(280, T, 280, B, "R_{L}"); f.arrow(260, 160, 302, 80, w=1.6, head=8)
    f.wire((50, B), (280, B)); f.dot(150, B)
    F["t_mpti"] = f

    f = Fig(420, 280, dx=30)
    f.wire((40, 40), (320, 40)); f.wire((40, 240), (320, 240)); f.batt(40, 40, 240, "10 V")
    f.res(140, 40, 140, 140, "4 Ω"); f.res(140, 140, 140, 240, "6 Ω"); f.res(320, 40, 320, 140, "6 Ω"); f.res(320, 140, 320, 240, "4 Ω")
    f.res(140, 140, 320, 140, "5.2 Ω"); f.dot(140, 140); f.dot(320, 140); f.dot(140, 40); f.dot(140, 240)
    f.text(126, 136, "C", "end", 15, bold=True); f.text(336, 160, "D", "start", 15, bold=True)
    F["t_bridge"] = f

    # =========================================================== CHAPTER 3
    f = Fig(430, 230, dx=50)
    f.vsrc(50, T, B, "12 V"); hswitch(f, 50, 110, T); f.res(110, T, 230, T, "6 kΩ"); f.dot(230, T); f.res(230, T, 230, B, "3 kΩ")
    f.wire((230, T), (350, T)); f.cap(350, T, 350, B, "10 μF"); f.text(390, 150, "v_{C}", "start", 15, color=BLUE, bold=True)
    f.wire((50, B), (350, B)); f.dot(230, B)
    F["tr_rc"] = f

    f = Fig(430, 230, dx=50)
    f.vsrc(50, T, B, "24 V"); hswitch(f, 50, 110, T, "opens at t = 0"); f.res(110, T, 220, T, "4 Ω"); f.dot(220, T)
    f.ind(220, T, 220, B, "2 H"); f.wire((220, T), (340, T)); f.res(340, T, 340, B, "12 Ω"); f.wire((50, B), (340, B)); f.dot(220, B)
    F["tr_rl"] = f

    f = Fig(430, 230, dx=50)
    f.vsrc(50, T, B, "10 V"); hswitch(f, 50, 110, T); f.res(110, T, 210, T, "10 Ω"); f.ind(210, T, 330, T, "1 H")
    f.wire((330, T), (360, T)); f.cap(360, T, 360, B, "0.01 F"); f.wire((50, B), (360, B))
    F["tr_rlc"] = f

    f = Fig(420, 250, dx=10)
    ox, oy, sx, sy = 60, 210, 26, 16
    axes(f, ox, oy, 400, 20, "t (ms)", "v_{C} (V)")
    pts = [(ox + t * sx / 2, oy - 10 * math.exp(-t / 10) * sy) for t in [i * 0.25 for i in range(0, 101)]]
    poly(f, pts)
    x5, y5 = ox + 10 * sx / 2, oy - 10 * math.exp(-1) * sy
    f.wire((ox, y5), (x5, y5), dash=True, color="#64748b"); f.wire((x5, y5), (x5, oy), dash=True, color="#64748b")
    f.text(ox - 6, oy - 10 * sy + 5, "10", "end", 13); f.text(ox - 6, y5 + 5, "3.68", "end", 13); f.text(x5, oy + 18, "5", size=13)
    f.dot(x5, y5, r=4.5)
    f.text(250, 70, "Discharge through R = 10 kΩ", size=14, color=BLUE)
    F["tr_graph"] = f

    f = Fig(440, 240, dx=50)
    f.vsrc(50, T, B, "20 V"); hswitch(f, 50, 110, T); f.res(110, T, 210, T, "4 Ω"); f.dot(210, T); f.wire((210, T), (340, T))
    f.res(210, T, 210, 120, "6 Ω"); f.ind(210, 120, 210, B, "L"); f.res(340, T, 340, 120, "4 Ω"); f.cap(340, 120, 340, B, "C")
    f.wire((50, B), (340, B)); f.dot(210, B)
    f.text(258, 160, "v_{L}", "start", 15, color=BLUE, bold=True)
    F["tr_init"] = f

    f = Fig(470, 230, dx=70)
    acsrc(f, 50, T, B, "V"); f.res(50, T, 170, T); f.ind(170, T, 290, T); f.cap(290, T, 390, T); f.wire((390, T), (390, B)); f.wire((50, B), (390, B))
    for x, l in ((110, "R: 40 V"), (230, "L: 90 V"), (340, "C: 60 V")):
        f.text(x, 100, l, size=15, color=BLUE, bold=True)
    f.text(220, 150, "Voltmeter readings across each element", size=13, color="#64748b")
    F["ac_vm"] = f

    f = Fig(440, 230, dx=80)
    acsrc(f, 50, T, B, "100∠0° V"); f.wire((50, T), (330, T)); f.dot(200, T)
    f.res(200, T, 200, 120, "6 Ω"); f.ind(200, 120, 200, B, "j8 Ω"); f.cap(330, T, 330, B, "−j10 Ω")
    f.wire((50, B), (330, B)); f.dot(200, B)
    f.arrow(90, 36, 150, 36, color=RED); f.text(120, 28, "I", size=16, color=RED, bold=True, italic=True)
    F["ac_par"] = f

    f = Fig(440, 230, dx=80)
    acsrc(f, 50, T, B, "V"); f.wire((50, T), (330, T)); f.dot(200, T)
    f.res(200, T, 200, 120, "20 Ω"); f.ind(200, 120, 200, B, "1 mH"); f.cap(330, T, 330, B, "1 μF")
    f.wire((50, B), (330, B)); f.dot(200, B)
    F["res_tank"] = f

    f = Fig(460, 230, dx=70)
    acsrc(f, 50, T, B, "V"); f.res(50, T, 170, T, "5 Ω"); f.ind(170, T, 300, T, "20 mH"); f.wire((300, T), (380, T))
    f.cap(380, T, 380, B, "0.5 μF"); f.wire((50, B), (380, B))
    F["res_ser"] = f

    # =========================================================== CHAPTER 4
    def yload(f, cx, cy, r, z, names=("A", "B", "C")):
        ends = [(cx, cy - r), (cx - r * 0.866, cy + r / 2), (cx + r * 0.866, cy + r / 2)]
        for (x, y), n in zip(ends, names):
            zbox(f, cx, cy, x, y, "")
            f.dot(x, y); f.text(x + (0 if n == names[0] else (-14 if x < cx else 14)), y + (-12 if n == names[0] else 22), n, "middle", 16, bold=True)
        f.dot(cx, cy); f.text(cx + 16, cy - 8, "N", "start", 15, bold=True)
        return ends

    f = Fig(420, 260, dx=10)
    yload(f, 200, 135, 95, "")
    f.text(70, 60, "Each phase:", "middle", 14); f.text(70, 80, "12 + j16 Ω", "middle", 15, color=BLUE, bold=True)
    f.text(340, 60, "400 V,", "middle", 14); f.text(340, 80, "3-phase", "middle", 14)
    F["p3_star"] = f

    f = Fig(420, 260, dx=10)
    A, Bp, C = (200, 40), (100, 215), (300, 215)
    zbox(f, *A, *Bp, ""); zbox(f, *A, *C, ""); zbox(f, *Bp, *C, "")
    for (x, y), n in ((A, "A"), (Bp, "B"), (C, "C")):
        f.dot(x, y); f.text(x, y + (-12 if n == "A" else 26), n, size=16, bold=True)
    f.text(60, 110, "Each arm:", "middle", 14); f.text(60, 130, "9 + j12 Ω", "middle", 15, color=BLUE, bold=True)
    f.text(345, 110, "415 V,", "middle", 14); f.text(345, 130, "3-phase", "middle", 14)
    F["p3_delta"] = f

    f = Fig(440, 240, dx=20)
    for y, n in ((60, "R"), (120, "Y"), (180, "B")):
        f.text(24, y + 5, n, "middle", 16, bold=True); f.wire((40, y), (330, y))
    f.el.append('<rect x="330" y="35" width="90" height="170" rx="8" fill="#eef3ff"/>')
    f.text(375, 115, "Balanced", size=13); f.text(375, 133, "3-phase", size=13); f.text(375, 151, "load", size=13)
    for y, n, r in ((60, "W_{1}", "3 kW"), (180, "W_{2}", "1 kW")):
        f.el.append(f'<rect x="140" y="{y - 16}" width="60" height="32" rx="5" fill="#fff"/>'); f.text(170, y + 6, n, size=15, bold=True)
        f.text(250, y - 10, r, size=15, color=BLUE, bold=True)
    f.wire((170, 76), (170, 120), dash=True, color="#64748b"); f.wire((170, 164), (170, 120), dash=True, color="#64748b"); f.dot(170, 120)
    F["p3_2wm"] = f

    f = Fig(440, 260, dx=20)
    for y, n, r in ((50, "R", "10 Ω"), (110, "Y", "20 Ω"), (170, "B", "20 Ω")):
        f.text(24, y + 5, n, "middle", 16, bold=True); f.wire((40, y), (230, y)); f.res(230, y, 330, y, r); f.wire((330, y), (370, y))
    f.wire((370, 50), (370, 230)); f.dot(370, 110); f.dot(370, 170)
    f.wire((40, 230), (210, 230)); meter(f, 225, 230, "A"); f.wire((240, 230), (370, 230)); f.text(24, 235, "N", "middle", 16, bold=True)
    f.text(225, 210, "I_{N}", size=15, color=RED, bold=True)
    f.text(120, 252, "400 V / 230 V, 3-phase 4-wire", size=13, color="#64748b")
    F["p3_neu"] = f

    f = Fig(420, 230, dx=20)
    f.res(60, T, 200, T, "2 Ω"); f.res(200, T, 340, T, "3 Ω"); f.dot(200, T); f.res(200, T, 200, B, "5 Ω"); f.wire((60, B), (340, B)); f.dot(200, B)
    f.term(56, T); f.term(56, B); f.term(344, T); f.term(344, B)
    f.text(30, 125, "V_{1}", "middle", 15, bold=True); f.text(372, 125, "V_{2}", "middle", 15, bold=True)
    f.text(56, 30, "1", size=14); f.text(344, 30, "2", size=14)
    F["tp_t"] = f

    f = Fig(420, 230, dx=20)
    f.wire((60, T), (140, T)); f.res(140, T, 260, T, "4 Ω"); f.wire((260, T), (340, T)); f.wire((60, B), (340, B))
    f.res(140, T, 140, B, "2 Ω"); f.res(260, T, 260, B, "4 Ω"); f.dot(140, T); f.dot(260, T); f.dot(140, B); f.dot(260, B)
    f.term(56, T); f.term(56, B); f.term(344, T); f.term(344, B)
    f.text(30, 125, "Port 1", "middle", 13, bold=True); f.text(380, 125, "Port 2", "middle", 13, bold=True)
    F["tp_pi"] = f

    f = Fig(420, 240, dx=20)
    f.wire((60, 40), (340, 40)); f.wire((60, 210), (340, 210)); f.term(56, 40, "A", side="left"); f.term(56, 210, "B", side="left")
    f.ind(150, 40, 150, 210, None); f.ind(250, 40, 250, 210, None); f.dot(150, 40); f.dot(250, 40); f.dot(150, 210); f.dot(250, 210)
    f.dot(136, 92, r=5); f.dot(236, 92, r=5)
    f.text(168, 130, "6 H", "start", 15); f.text(268, 130, "4 H", "start", 15)
    f.path("M176,150 C190,170 210,170 224,150", color=RED); f.text(200, 188, "M = 2 H", size=15, color=RED, bold=True)
    F["cp_par"] = f
    return F
