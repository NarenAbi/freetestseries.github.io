# Figures for the Electric and Magnetic Fields chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"
FILL = "#eef3ff"
WARM = "#fff7ed"


def box(f, x, y, w, h, fill=FILL, color=INK):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{color}" stroke-width="2"/>')


def charge(f, x, y, label, sign="+", r=16):
    col = RED if sign == "+" else BLUE
    f.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{col}" stroke-width="3"/>')
    f.text(x, y + 6, sign, size=18, color=col, bold=True)
    if label: f.text(x, y - r - 8, label, size=14, color=col, bold=True)


def figs():
    F = {}
    # ===================================================== Chapter 1 – charges, E, D, Gauss
    # f1_line: +2 μC at 0, +1 μC at 1 m, +8 μC at 3 m
    f = Fig(480, 150)
    y = 80
    f.wire((40, y), (450, y), color=GREY, dash=True)
    xs = [60, 170, 390]
    for x, (lab, s) in zip(xs, [("+2 μC", "+"), ("+1 μC", "+"), ("+8 μC", "+")]):
        charge(f, x, y, lab, s)
    f.arrow(60, 120, 170, 120, color=GREY); f.arrow(170, 120, 60, 120, color=GREY); f.text(115, 140, "1 m", size=14, bold=True)
    f.arrow(170, 120, 390, 120, color=GREY); f.arrow(390, 120, 170, 120, color=GREY); f.text(280, 140, "2 m", size=14, bold=True)
    F["f1_line"] = f

    # f1_gauss: closed surface with +7 nC and −2 nC inside, +5 nC outside
    f = Fig(440, 230)
    f.el.append(f'<ellipse cx="190" cy="115" rx="140" ry="90" fill="#f0fdf4" stroke="{GREEN}" stroke-width="3" stroke-dasharray="8 6"/>')
    f.text(190, 222, "closed surface S", size=13, color=GREEN, bold=True)
    charge(f, 140, 110, "+7 nC", "+"); charge(f, 245, 130, "−2 nC", "−")
    charge(f, 390, 80, "+5 nC", "+")
    F["f1_gauss"] = f

    # f1_square: +q at the top corners, −q at the bottom corners, centre O
    f = Fig(360, 305)
    pts = [(90, 70, "+"), (270, 70, "+"), (270, 250, "−"), (90, 250, "−")]
    f.wire((90, 70), (270, 70), (270, 250), (90, 250), (90, 70), color=GREY, dash=True)
    for x, y, s in pts:
        charge(f, x, y, ("+q" if s == "+" else None), s)
        if s == "−": f.text(x + (-24 if x < 180 else 24), y + 5, "−q", "end" if x < 180 else "start", 14, color=BLUE, bold=True)
    f.dot(180, 160); f.text(192, 165, "O", "start", 16, bold=True)
    f.text(180, 296, "square of side a, O = centre", size=13, color=GREY)
    F["f1_square"] = f

    # f1_sheets: two parallel infinite sheets, both +ρs
    f = Fig(460, 230)
    for x in (170, 290):
        f.el.append(f'<rect x="{x - 5}" y="30" width="10" height="160" fill="#fee2e2" stroke="{RED}" stroke-width="2"/>')
        f.text(x, 22, "+ρ_{s}", size=15, color=RED, bold=True)
    for x, lab in ((80, "region I"), (230, "region II"), (380, "region III")):
        f.text(x, 115, lab, size=14, bold=True, color=GREY)
    f.text(230, 220, "both sheets infinite and parallel", size=13, color=GREY)
    F["f1_sheets"] = f

    # ===================================================== Chapter 2 – dielectrics, capacitance
    # f2_slab: parallel plates 3 mm apart, dielectric slab 2 mm thick, εr = 2
    f = Fig(440, 230)
    f.el.append('<rect x="90" y="40" width="220" height="10" fill="#94a3b8" stroke="none"/>')
    f.el.append('<rect x="90" y="190" width="220" height="10" fill="#94a3b8" stroke="none"/>')
    f.el.append(f'<rect x="90" y="97" width="220" height="93" fill="#fde68a" stroke="{INK}" stroke-width="1.5"/>')
    f.text(200, 150, "dielectric ε_{r} = 2", size=15, bold=True)
    f.text(200, 80, "air", size=14, color=GREY)
    f.arrow(345, 50, 345, 190, color=GREY); f.arrow(345, 190, 345, 50, color=GREY); f.text(355, 125, "3 mm", "start", 14, bold=True)
    f.arrow(60, 97, 60, 190, color=RED); f.arrow(60, 190, 60, 97, color=RED); f.text(52, 148, "2 mm", "end", 14, color=RED, bold=True)
    F["f2_slab"] = f

    # f2_side: two dielectrics side by side, each filling half the plate area
    f = Fig(420, 210)
    f.el.append('<rect x="80" y="40" width="240" height="10" fill="#94a3b8" stroke="none"/>')
    f.el.append('<rect x="80" y="160" width="240" height="10" fill="#94a3b8" stroke="none"/>')
    f.el.append(f'<rect x="80" y="50" width="120" height="110" fill="#fde68a" stroke="{INK}" stroke-width="1.5"/>')
    f.el.append(f'<rect x="200" y="50" width="120" height="110" fill="#bfdbfe" stroke="{INK}" stroke-width="1.5"/>')
    f.text(140, 110, "ε_{r} = 2", size=16, bold=True); f.text(260, 110, "ε_{r} = 4", size=16, bold=True)
    f.text(140, 192, "half area", size=13, color=GREY); f.text(260, 192, "half area", size=13, color=GREY)
    F["f2_side"] = f

    # f2_sphere: concentric spheres a = 10 cm, b = 20 cm
    f = Fig(320, 280)
    cx, cy = 160, 140
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="110" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>')
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="55" fill="#e2e8f0" stroke="{INK}" stroke-width="3"/>')
    f.dot(cx, cy)
    f.arrow(cx, cy, cx + 55 * 0.707, cy - 55 * 0.707, color=RED); f.text(cx + 18, cy - 8, "a", "start", 16, color=RED, bold=True)
    f.arrow(cx, cy, cx - 110, cy, color=BLUE); f.text(cx - 60, cy + 20, "b", size=16, color=BLUE, bold=True)
    f.text(cx, 272, "a = 10 cm, b = 20 cm, air between", size=13, color=GREY)
    F["f2_sphere"] = f

    # f2_equip: equipotential lines 30 V, 20 V, 10 V spaced 1 cm apart
    f = Fig(420, 220)
    for i, v in enumerate((30, 20, 10)):
        x = 110 + i * 100
        f.wire((x, 30), (x, 180), color=BLUE, dash=True, w=2.5)
        f.text(x, 22, "%d V" % v, size=15, color=BLUE, bold=True)
    f.arrow(110, 200, 210, 200, color=GREY); f.arrow(210, 200, 110, 200, color=GREY); f.text(160, 216, "1 cm", size=13, bold=True)
    f.arrow(210, 200, 310, 200, color=GREY); f.arrow(310, 200, 210, 200, color=GREY); f.text(260, 216, "1 cm", size=13, bold=True)
    f.dot(160, 105); f.text(160, 95, "P", size=16, bold=True, color=RED)
    F["f2_equip"] = f

    # ===================================================== Chapter 3 – magnetic fields and circuits
    # f3_wires: two long wires 20 cm apart, 5 A in opposite directions, P midway
    f = Fig(420, 200)
    for x, s in ((100, "⊙"), (320, "⊗")):
        f.el.append(f'<circle cx="{x}" cy="90" r="18" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
        f.text(x, 98, "•" if s == "⊙" else "×", size=24, bold=True, color=RED)
        f.text(x, 138, "5 A " + ("(out of page)" if s == "⊙" else "(into page)"), size=13, bold=True)
    f.dot(210, 90); f.text(210, 76, "P", size=16, bold=True, color=BLUE)
    f.arrow(100, 170, 320, 170, color=GREY); f.arrow(320, 170, 100, 170, color=GREY); f.text(210, 190, "20 cm (P at the middle)", size=13, bold=True)
    F["f3_wires"] = f

    # f3_semi: semicircular loop of radius 0.1 m with straight radial leads, current 4 A, centre O
    f = Fig(430, 230)
    cx, cy, R = 210, 170, 110
    f.path(f"M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy}", color=INK, w=3)
    f.wire((cx - R, cy), (cx - R - 60, cy), w=3); f.wire((cx + R, cy), (cx + R + 60, cy), w=3)
    f.arrow(cx - 12, cy - R, cx + 12, cy - R, color=RED, w=3); f.text(cx, cy - R - 12, "I = 4 A", size=15, color=RED, bold=True)
    f.dot(cx, cy); f.text(cx, cy + 22, "O", size=16, bold=True)
    f.wire((cx, cy), (cx + R * 0.707, cy - R * 0.707), color=GREY, dash=True); f.text(cx + 48, cy - 40, "r = 0.1 m", "start", 13, color=GREY)
    f.text(cx, 225, "the straight leads lie along the diameter line through O", size=12, color=GREY)
    F["f3_semi"] = f

    # f3_circuit: series magnetic circuit – iron and air gap reluctances, 400 AT
    f = Fig(470, 220, dx=60)
    f.el.append(f'<path d="M60,40 H360 V180 H60 Z M100,80 H320 V140 H100 Z" fill="#cbd5e1" fill-rule="evenodd" stroke="{INK}" stroke-width="2"/>')
    f.el.append('<rect x="352" y="96" width="16" height="28" fill="#fff" stroke="none"/>')
    f.text(386, 115, "air gap", "start", 13, color=RED, bold=True)
    f.text(386, 133, "ℛ_{g} = 6 × 10^{5}", "start", 13, color=RED, bold=True)
    f.text(210, 64, "iron path ℛ_{i} = 2 × 10^{5} AT/Wb", size=13, bold=True)
    for k in range(5):
        y = 92 + k * 10
        f.wire((52, y), (108, y + 4), color=BLUE, w=2.5)
    f.text(30, 120, "NI =", "end", 14, bold=True, color=BLUE); f.text(30, 138, "400 AT", "end", 14, bold=True, color=BLUE)
    F["f3_circuit"] = f

    # f3_force: conductor carrying current into the page, field from N (left) to S (right)
    f = Fig(420, 220)
    box(f, 20, 60, 70, 100, fill="#fee2e2"); f.text(55, 118, "N", size=26, bold=True, color=RED)
    box(f, 330, 60, 70, 100, fill="#dbeafe"); f.text(365, 118, "S", size=26, bold=True, color=BLUE)
    for y in (80, 110, 140):
        f.arrow(100, y, 320, y, color=GREY)
    f.el.append(f'<circle cx="210" cy="110" r="20" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    f.text(210, 119, "×", size=26, bold=True, color=RED)
    f.text(210, 200, "current into the page", size=13, color=GREY)
    F["f3_force"] = f

    # ===================================================== Chapter 4 – inductance and coupled circuits
    # f4_series: two coupled coils in series; current enters the dot of L1 and the undotted end of L2
    f = Fig(460, 170)
    f.term(40, 90); f.text(40, 120, "A", size=16, bold=True)
    f.wire((44, 90), (80, 90)); f.ind(80, 90, 190, 90, "L_{1} = 5 H")
    f.wire((190, 90), (260, 90)); f.ind(260, 90, 370, 90, "L_{2} = 3 H")
    f.wire((370, 90), (416, 90)); f.term(420, 90); f.text(420, 120, "B", size=16, bold=True)
    f.el.append('<circle cx="98" cy="70" r="4.5" fill="#1b2333"/>'); f.el.append('<circle cx="352" cy="70" r="4.5" fill="#1b2333"/>')
    f.arrow(48, 76, 72, 76, color=RED); f.text(60, 66, "i", size=14, color=RED, bold=True)
    f.text(225, 150, "M = 2 H", size=15, bold=True, color=BLUE)
    F["f4_series"] = f

    # f4_ramp: current in coil 1 rises linearly 0 → 4 A in 2 ms
    f = Fig(400, 250)
    ox, oy = 60, 180
    f.arrow(ox, oy, 370, oy); f.arrow(ox, oy, ox, 30)
    f.text(372, oy + 24, "t (ms)", "end", 13); f.text(ox + 8, 36, "i_{1} (A)", "start", 14, bold=True)
    f.wire((ox, oy), (260, 60), (350, 60), color=BLUE, w=3)
    f.wire((260, oy), (260, 60), color=GREY, dash=True); f.wire((ox, 60), (260, 60), color=GREY, dash=True)
    f.text(260, oy + 20, "2", size=13); f.text(ox - 8, 65, "4", "end", 13)
    f.text(220, 240, "M = 10 mH between coil 1 and coil 2", size=13, color=GREY)
    F["f4_ramp"] = f

    # f4_toroid: toroid with N = 100 turns, μr = 1000, A = 1 cm², mean length 0.2π m
    f = Fig(360, 270)
    cx, cy = 180, 130
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="95" fill="#cbd5e1" stroke="{INK}" stroke-width="2"/>')
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="55" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for k in range(16):
        a = math.radians(k * 22.5)
        f.wire((cx + 50 * math.cos(a), cy + 50 * math.sin(a)), (cx + 100 * math.cos(a), cy + 100 * math.sin(a)), color=RED, w=2.5)
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="75" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 5"/>')
    f.text(cx, cy + 5, "N = 100", size=14, bold=True, color=RED)
    f.text(cx, 250, "μ_{r} = 1000, A = 1 cm², mean length l = 0.2π m", size=13, color=GREY)
    F["f4_toroid"] = f

    # f4_tee: T-equivalent of coupled coils (L1 = 6 H, L2 = 4 H, M = 2 H, common lower terminal)
    f = Fig(460, 200)
    f.term(40, 60); f.term(40, 170); f.term(420, 60); f.term(420, 170)
    f.wire((44, 60), (80, 60)); f.ind(80, 60, 190, 60, "X")
    f.wire((190, 60), (270, 60)); f.ind(270, 60, 380, 60, "Y"); f.wire((380, 60), (416, 60))
    f.dot(230, 60); f.ind(230, 60, 230, 170, "Z"); f.dot(230, 170)
    f.wire((44, 170), (416, 170))
    f.text(230, 196, "coupled coils: L_{1} = 6 H, L_{2} = 4 H, M = 2 H (aiding)", size=13, color=GREY)
    F["f4_tee"] = f
    return F
