# Figures for Full Mock Test 5 (same diagrams as the TNMAWS 2024 Electrical (Degree) paper, new values).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def arc_arrow(f, x1, x2, y, h, label, above=True, lx=None, color=INK):
    """Half-ellipse branch from (x1,y) to (x2,y), bulging up (above) or down, with mid arrow."""
    sweep = 1 if (above == (x2 > x1)) else 0
    rx, ry = abs(x2 - x1) / 2, h
    f.path(f"M{x1},{y} A{rx},{ry} 0 0 {sweep} {x2},{y}", color=color)
    mx = (x1 + x2) / 2; my = y - h if above else y + h
    d = 1 if x2 > x1 else -1
    f.arrow(mx - 6 * d, my, mx + 6 * d, my, color=color, head=9)
    f.text(lx if lx is not None else mx, my - 9 if above else my + 22, label, size=14, italic=True)


def figs():
    F = {}
    # ---------- Q15: balanced bridge
    f = Fig(440, 240, dx=30)
    f.vsrc(50, 60, 190, "12 V")
    f.wire((50, 60), (50, 40), (380, 40), (380, 60)); f.res(170, 40, 290, 40)
    f.text(230, 26, "5 Ω", size=15)
    f.wire((50, 100), (110, 100)); f.res(110, 100, 200, 100, "2 Ω"); f.dot(210, 100)
    f.wire((200, 100), (230, 100)); f.res(230, 100, 330, 100, "3 Ω"); f.wire((330, 100), (380, 100)); f.dot(380, 100)
    f.dot(50, 100)
    f.wire((50, 60), (50, 100))
    f.res(210, 100, 210, 190, "4 Ω"); f.res(380, 60, 380, 190, "10 Ω")
    f.wire((50, 190), (380, 190)); f.dot(210, 190)
    f.arrow(258, 116, 300, 116, color=RED, head=8); f.text(280, 136, "I", color=RED, italic=True, bold=True)
    F["bridge"] = f

    # ---------- Q18: RL switching
    f = Fig(460, 250)
    f.wire((60, 50), (130, 50)); f.res(130, 50, 220, 50, "25 Ω"); f.dot(230, 50)
    f.wire((220, 50), (260, 50)); f.res(260, 50, 350, 50, "40 Ω"); f.wire((350, 50), (400, 50))
    f.res(60, 50, 60, 210); f.text(44, 135, "15 Ω", "end", 15)
    f.ind(400, 50, 400, 210); f.text(416, 135, "0.4 H", "start", 15)
    f.vsrc(230, 50, 130, "120 V", lab_left=False)
    f.switch(230, 130, 230, 210); f.text(205, 175, "S", "end", 15, bold=True)
    f.wire((60, 210), (400, 210))
    F["rlswitch"] = f

    # ---------- Q19: delta of L with star of C
    f = Fig(400, 330)
    A, B, Cc = (200, 30), (40, 300), (360, 300)
    O = (200, 210)
    def mid(p, q, t=0.5): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    for p, q, lab, off in ((A, B, "L", (-34, -6)), (A, Cc, "L", (24, -6)), (B, Cc, "L", (0, 28))):
        a, b = mid(p, q, 0.3), mid(p, q, 0.7)
        f.wire(p, a); f.ind(a[0], a[1], b[0], b[1]); f.wire(b, q)
        m = mid(p, q); f.text(m[0] + off[0], m[1] + off[1], lab, size=16, bold=True)
    for v, off in ((A, (26, 4)), (B, (-6, -26)), (Cc, (6, -26))):
        a, b = mid(O, v, 0.35), mid(O, v, 0.65)
        f.wire(O, a); f.cap(a[0], a[1], b[0], b[1]); f.wire(b, v)
        m = mid(O, v); f.text(m[0] + off[0], m[1] + off[1], "C", size=16, bold=True, color=BLUE)
    for v in (A, B, Cc): f.dot(*v)
    f.dot(*O)
    F["delta_lc"] = f

    # ---------- Q20: three-phase with R1, R2
    f = Fig(420, 250)
    for y, s in ((50, "A"), (150, "B"), (200, "C")):
        f.term(40, y); f.text(26, y + 5, s, "end", 16, bold=True)
    f.wire((44, 50), (320, 50), (320, 100)); f.dot(320, 100)
    f.arrow(90, 50, 130, 50, color=RED); f.text(110, 40, "I_{A}", color=RED, italic=True)
    f.wire((44, 150), (200, 150)); f.res(200, 150, 320, 100); f.text(272, 150, "R_{1}", "start", 15);
    f.arrow(90, 150, 130, 150, color=RED); f.text(110, 140, "I_{B}", color=RED, italic=True)
    f.res(320, 100, 380, 160); f.text(390, 128, "R_{2}", "start", 15)
    f.wire((380, 160), (380, 200), (44, 200))
    f.arrow(130, 200, 90, 200, color=RED); f.text(110, 222, "I_{C}", color=RED, italic=True)
    f.text(250, 240, "R_{1} = R_{2} = 10 Ω", size=14, color=BLUE)
    F["r1r2"] = f

    # ---------- Q32: two parallel conductors
    f = Fig(420, 240)
    f.wire((110, 20), (110, 220), w=3); f.wire((250, 20), (250, 220), w=3)
    f.arrow(110, 60, 110, 110, color=RED, w=3); f.text(94, 90, "i", "end", 17, italic=True, bold=True, color=RED)
    f.arrow(250, 110, 250, 60, color=RED, w=3); f.text(262, 70, "40 A", "start", 15, bold=True, color=RED)
    f.arrow(114, 130, 246, 130, color="#0e7490", w=1.6, head=7); f.arrow(246, 130, 114, 130, color="#0e7490", w=1.6, head=7)
    f.text(180, 150, "d = 12 cm", size=14, color="#0e7490")
    f.dot(320, 130, 4.5); f.text(330, 135, "C", "start", 16, bold=True)
    f.wire((254, 170), (320, 170), dash=True, color="#777"); f.text(287, 190, "d/2", size=14, color="#555")
    F["wires"] = f

    # ---------- Q66: signal flow graph
    f = Fig(640, 330)
    xs = [30, 110, 190, 270, 350, 430, 510, 600]; y = 140
    for i in range(7):
        f.wire((xs[i], y), (xs[i + 1], y))
        mx = (xs[i] + xs[i + 1]) / 2; f.arrow(mx - 6, y, mx + 6, y, head=9)
    lab = ["1", "A_{1}", "A_{2}", "A_{3}", "A_{4}", "A_{5}", "1"]
    for i in range(7): f.text((xs[i] + xs[i + 1]) / 2, y - 10, lab[i], size=14, italic=True)
    for i, x in enumerate(xs):
        f.dot(x, y, 4.5)
        lx, ly = (x, y + 24) if i in (0, 7) else (x + 13, y + 20)
        f.el.append(f'<rect x="{lx - 11}" y="{ly - 13}" width="22" height="17" rx="3" fill="#fff" stroke="none"/>')
        f.text(lx, ly, f"X_{{{i + 1}}}", size=13, bold=True)
    arc_arrow(f, xs[1], xs[3], y, 70, "A_{6}", above=True)
    arc_arrow(f, xs[4], xs[6], y, 70, "A_{7}", above=True)
    for i, b in zip(range(1, 6), ["B_{1}", "B_{2}", "B_{3}", "B_{4}", "B_{5}"]):
        arc_arrow(f, xs[i + 1], xs[i], y, 34, b, above=False)
    # self loop at X7
    f.path(f"M{xs[6]},{y} C{xs[6] - 10},{y - 70} {xs[6] + 60},{y - 70} {xs[6]},{y}")
    f.arrow(xs[6] + 26, y - 52, xs[6] + 14, y - 52, head=8); f.text(xs[6] + 46, y - 60, "B_{6}", "start", 14, italic=True)
    arc_arrow(f, xs[6], xs[1], y, 160, "B_{7}", above=False)
    F["sfg"] = f

    # ---------- Q80: polar plot
    f = Fig(420, 300)
    ox, oy = 280, 120
    f.arrow(30, oy, 400, oy); f.arrow(ox, 290, ox, 20)
    f.text(ox + 10, 30, "Im GH", "start", 13); f.text(400, oy + 20, "Re GH", "end", 13)
    pts = []
    for k in range(0, 400):
        w = 0.25 * 1.02 ** k
        if w > 40: break
        s = complex(0, w); g = 8 / (s * (s + 1) * (0.5 * s + 1)) * 0.6
        pts.append((ox + 60 * g.real, oy - 60 * g.imag))
    pts = [p for p in pts if p[1] < 290]
    poly(f, pts, w=2.6)
    f.dot(ox - 60, oy); f.text(ox - 60, oy + 22, "−1", size=13)
    xc = min([p for p in pts if p[0] < ox - 30], key=lambda p: abs(p[1] - oy))
    f.dot(xc[0], oy, 3); f.text(xc[0] - 8, oy - 10, "−1.6", "end", 13, color=RED, bold=True)
    f.text(ox + 8, oy - 8, "ω = ∞", "start", 13); f.text(pts[0][0] + 10, 280, "ω → 0^{+}", "start", 13)
    F["polar"] = f

    # ---------- Q111: substation key diagram
    f = Fig(300, 330)
    f.wire((40, 40), (260, 40), w=3); f.text(268, 45, "BUS", "start", 13, bold=True)
    x = 140
    f.wire((x, 40), (x, 70)); f.el.append(f'<circle cx="{x}" cy="76" r="5" fill="#fff"/><circle cx="{x}" cy="110" r="5" fill="#fff"/>')
    f.wire((x - 14, 104), (x + 12, 80)); f.text(x + 18, 96, "P", "start", 16, bold=True)
    f.wire((x, 115), (x, 140)); f.wire((x - 7, 133), (x + 7, 147), w=2.4); f.wire((x - 7, 147), (x + 7, 133), w=2.4)
    f.text(x + 18, 146, "Q", "start", 16, bold=True)
    f.wire((x, 140), (x, 170)); f.path(f"M{x},{170} a8,8 0 1 1 0,16 a8,8 0 1 1 0,16"); f.text(x + 18, 190, "R", "start", 16, bold=True)
    f.wire((x, 202), (x, 220))
    f.el.append(f'<circle cx="{x}" cy="240" r="20" fill="none"/><circle cx="{x}" cy="268" r="20" fill="none"/>')
    f.text(x + 30, 260, "S", "start", 16, bold=True)
    f.arrow(x, 288, x, 318)
    F["keydiag"] = f

    # ---------- Q128: CE amplifier
    f = Fig(460, 330)
    f.wire((150, 30), (300, 30)); f.term(300, 18); f.text(312, 20, "V_{CC}", "start", 14)
    f.wire((300, 22), (300, 30))
    f.res(150, 30, 150, 140, "20 kΩ"); f.res(150, 140, 150, 290, "20 kΩ"); f.dot(150, 140)
    f.res(300, 30, 300, 110, "R_{C}"); f.wire((300, 110), (300, 120))
    f.npn(288, 150); f.wire((150, 140), (260, 140), (260, 150))
    f.wire((300, 110), (360, 110)); f.cap(360, 110, 400, 110); f.term(404, 110); f.text(416, 115, "v_{o}", "start", 14)
    f.dot(300, 110)
    f.wire((300, 180), (300, 200)); f.dot(300, 200); f.res(300, 200, 300, 290, "R_{E}", off=(-50, 0))
    f.wire((300, 200), (380, 200)); f.cap(380, 200, 380, 290, "C_{E}")
    f.cap(80, 140, 150, 140, "C_{b}")
    f.vsrc(40, 140, 290, "v_{s}"); f.wire((40, 140), (80, 140))
    f.wire((40, 290), (380, 290)); f.ground(230, 290)
    f.text(330, 160, "β = 100", "start", 14, color=BLUE, bold=True)
    f.arrow(205, 180, 156, 146, color=RED, head=8); f.text(208, 192, "R_{in}", "start", 14, color=RED, bold=True)
    F["ce_amp"] = f

    # ---------- Q129: op-amp with three inputs
    f = Fig(440, 240)
    f.opamp(220, 120)
    f.term(40, 105); f.text(28, 110, "V_{3}", "end", 15); f.wire((44, 105), (80, 105)); f.res(80, 105, 170, 105, "1 Ω")
    f.wire((170, 105), (220, 105)); f.dot(190, 105)
    f.wire((190, 105), (190, 40)); f.res(190, 40, 320, 40, "4 Ω"); f.wire((320, 40), (320, 120))
    f.wire((280, 120), (370, 120)); f.dot(320, 120); f.term(374, 120); f.text(386, 125, "V_{out}", "start", 15)
    f.term(40, 165); f.text(28, 170, "V_{1}", "end", 15); f.wire((44, 165), (80, 165)); f.res(80, 165, 170, 165, "2 Ω")
    f.term(40, 215); f.text(28, 220, "V_{2}", "end", 15); f.wire((44, 215), (80, 215)); f.res(80, 215, 170, 215, None)
    f.text(125, 240 - 3, "3 Ω", size=15)
    f.wire((170, 165), (200, 165)); f.wire((170, 215), (200, 215), (200, 135), (220, 135)); f.dot(200, 165)
    F["opamp3"] = f

    # ---------- Q130: difference amplifier
    f = Fig(440, 270)
    f.opamp(220, 110)
    f.term(40, 95); f.text(28, 100, "V_{1}", "end", 15); f.wire((44, 95), (80, 95)); f.res(80, 95, 170, 95, "20 kΩ")
    f.wire((170, 95), (220, 95)); f.dot(190, 95)
    f.wire((190, 95), (190, 35)); f.res(190, 35, 320, 35, "100 kΩ"); f.wire((320, 35), (320, 110))
    f.wire((280, 110), (370, 110)); f.dot(320, 110); f.term(374, 110); f.text(386, 115, "V_{out}", "start", 15)
    f.term(40, 160); f.text(28, 165, "V_{2}", "end", 15); f.wire((44, 160), (80, 160)); f.res(80, 160, 170, 160, None)
    f.text(125, 185, "20 kΩ", size=15)
    f.wire((170, 160), (200, 160), (200, 125), (220, 125)); f.dot(200, 160)
    f.res(200, 160, 200, 245, "100 kΩ"); f.ground(200, 245)
    F["diffamp"] = f

    # ---------- Q133: K-map
    f = Fig(400, 200)
    x0, y0, c = 120, 64, 60
    vals = [[0, 1, 1, 0], [1, 1, 1, 1]]
    for r in range(2):
        for k in range(4):
            on = vals[r][k] == 1
            f.el.append(f'<rect x="{x0 + k * c}" y="{y0 + r * c}" width="{c}" height="{c}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
            f.text(x0 + k * c + c / 2, y0 + r * c + c / 2 + 8, "1" if on else "0", size=22, bold=on, color=BLUE if on else "#9aa3b2")
    for k, s in enumerate(["00", "01", "11", "10"]): f.text(x0 + k * c + c / 2, y0 - 10, s, size=15)
    for r in range(2): f.text(x0 - 12, y0 + r * c + c / 2 + 6, str(r), "end", 15)
    f.wire((x0 - 40, y0 - 40), (x0, y0)); f.text(x0 - 4, y0 - 34, "BC", "start", 15, bold=True); f.text(x0 - 30, y0 - 4, "A", "end", 15, bold=True)
    F["kmap"] = f

    # ---------- Q134: 4:1 MUX
    f = Fig(440, 300)
    f.el.append('<rect x="190" y="30" width="170" height="200" fill="#eef3ff" stroke="#1b2333" stroke-width="2" rx="4"/>')
    f.text(300, 56, "4 : 1 MUX", size=15, bold=True)
    ys = {3: 60, 2: 105, 1: 150, 0: 195}
    for i, y in ys.items(): f.text(200, y + 5, str(i), "start", 14)
    f.term(60, 105); f.text(48, 110, "V_{CC}", "end", 14)
    f.wire((64, 105), (190, 105)); f.dot(140, 105); f.wire((140, 105), (140, 150), (190, 150))
    f.wire((190, 60), (165, 60), (165, 66)); f.ground(165, 66)
    f.wire((190, 195), (165, 195), (165, 201)); f.ground(165, 201)
    f.wire((360, 130), (410, 130)); f.term(414, 130); f.text(414, 118, "f", "middle", 16, italic=True, bold=True)
    for xx, s, v in ((240, "S_{1}", "x"), (310, "S_{0}", "y")):
        f.text(xx, 222, s, size=13); f.wire((xx, 230), (xx, 268)); f.term(xx, 272); f.text(xx, 296, v, size=15, italic=True, bold=True)
    F["mux"] = f

    # ---------- Q140: voltage follower
    f = Fig(420, 250)
    f.opamp(200, 110)
    f.wire((200, 95), (170, 95), (170, 40), (300, 40), (300, 110)); f.dot(300, 110)
    f.wire((260, 110), (350, 110)); f.term(354, 110); f.text(366, 115, "v_{o}", "start", 15, italic=True)
    f.text(186, 88, "A", "end", 13, bold=True); f.text(186, 145, "B", "end", 13, bold=True)
    f.wire((200, 125), (80, 125)); f.vsrc(80, 125, 210, "v_{in}"); f.ground(80, 210)
    F["follower"] = f

    # ---------- Q142: power device symbols table
    f = Fig(560, 380)
    rows = [("(i)", "IGBT", "(A)"), ("(ii)", "MOSFET", "(B)"), ("(iii)", "GTO", "(C)"), ("(iv)", "SCR", "(D)")]
    x = [10, 70, 230, 300, 550]; top = 10; hh = 40; rh = 82
    f.el.append(f'<rect x="10" y="{top}" width="540" height="{hh + 4 * rh}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    f.el.append(f'<rect x="10" y="{top}" width="540" height="{hh}" fill="#eef3ff" stroke="{INK}" stroke-width="1.6"/>')
    for xx in x[1:4]: f.wire((xx, top), (xx, top + hh + 4 * rh), w=1.4)
    f.text(150, top + 26, "Power device", size=15, bold=True); f.text(425, top + 26, "Symbol", size=15, bold=True)
    for i, (n, d, s) in enumerate(rows):
        yy = top + hh + i * rh
        if i: f.wire((10, yy), (550, yy), w=1.4)
        f.text(40, yy + 46, n, size=15); f.text(150, yy + 46, d, size=15, bold=True); f.text(265, yy + 46, s, size=15)
    def thy(cx, cy, gto=False):
        f.wire((cx, cy - 34), (cx, cy - 10)); f.el.append(f'<polygon points="{cx - 11},{cy - 10} {cx + 11},{cy - 10} {cx},{cy + 8}" fill="#fff"/>')
        f.wire((cx - 12, cy + 8), (cx + 12, cy + 8), w=2.6); f.wire((cx, cy + 8), (cx, cy + 32))
        f.wire((cx + 3, cy + 6), (cx + 16, cy + 20), (cx + 34, cy + 20)); f.text(cx + 40, cy + 25, "G", "start", 12)
        if gto: f.wire((cx + 24, cy + 14), (cx + 30, cy + 26), w=2); f.wire((cx + 18, cy + 14), (cx + 24, cy + 26), w=2)
        f.text(cx - 10, cy - 26, "A", "end", 12); f.text(cx - 10, cy + 30, "K", "end", 12)
    def igbt(cx, cy):
        f.wire((cx - 40, cy), (cx - 14, cy)); f.wire((cx - 14, cy - 16), (cx - 14, cy + 16), w=2.4); f.wire((cx - 8, cy - 18), (cx - 8, cy + 18), w=2.4)
        f.wire((cx - 8, cy - 8), (cx + 10, cy - 22), (cx + 10, cy - 34)); f.wire((cx - 8, cy + 8), (cx + 10, cy + 22), (cx + 10, cy + 34))
        f.arrow(cx + 1, cy + 15, cx + 9, cy + 21, head=7)
        f.text(cx - 44, cy + 5, "G", "end", 12); f.text(cx + 16, cy - 24, "C", "start", 12); f.text(cx + 16, cy + 32, "E", "start", 12)
    def mosfet(cx, cy):
        f.el.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#fff"/>')
        f.wire((cx - 44, cy + 10), (cx - 12, cy + 10), (cx - 12, cy - 12)); f.wire((cx - 5, cy - 16), (cx - 5, cy + 16), w=2.4)
        f.wire((cx - 5, cy - 10), (cx + 10, cy - 10), (cx + 10, cy - 36)); f.wire((cx - 5, cy + 10), (cx + 10, cy + 10), (cx + 10, cy + 36))
        f.wire((cx - 5, cy), (cx + 10, cy), (cx + 10, cy + 10)); f.arrow(cx + 9, cy, cx - 3, cy, head=7)
        f.text(cx - 48, cy + 15, "G", "end", 12); f.text(cx + 16, cy - 26, "D", "start", 12); f.text(cx + 16, cy + 34, "S", "start", 12)
    yA, yB, yC, yD = [top + hh + i * rh + 41 for i in range(4)]
    thy(410, yA, gto=True); thy(410, yB); igbt(420, yC); mosfet(420, yD)
    F["devices"] = f

    # ---------- Q174: sinc
    f = Fig(440, 230)
    ox, oy = 220, 170
    f.arrow(20, oy, 420, oy); f.arrow(ox, 210, ox, 18); f.text(412, oy + 20, "t", "end", 15, italic=True); f.text(ox + 8, 28, "x(t)", "start", 14, italic=True)
    pts = []
    for i in range(-190, 191):
        t = i / 38.0
        v = 1.0 if t == 0 else math.sin(math.pi * t) / (math.pi * t)
        pts.append((ox + i, oy - 135 * v))
    poly(f, pts, w=2.6)
    for k in (-4, -3, -2, -1, 1, 2, 3, 4): f.text(ox + 38 * k, oy + 18, str(k), size=12, color="#555")
    f.text(ox - 8, oy - 132, "1", "end", 13)
    F["sinc"] = f
    return F
