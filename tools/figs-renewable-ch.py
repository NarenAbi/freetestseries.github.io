# Figures for the Renewable Energy Sources and Storage Devices chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"
FILL = "#eef3ff"
SUN = "#f59e0b"


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox, oy, x2, oy); f.arrow(ox, oy, ox, y1)
    f.text(x2 - 2, oy + 40, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}" fill="none"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def sun(f, x, y, r=16):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fde68a" stroke="{SUN}" stroke-width="2"/>')
    for k in range(8):
        a = k * math.pi / 4
        f.wire((x + (r + 4) * math.cos(a), y + (r + 4) * math.sin(a)), (x + (r + 11) * math.cos(a), y + (r + 11) * math.sin(a)), color=SUN)


def box(f, x, y, w, h, fill=FILL):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="2"/>')


def arc(f, cx, cy, r, a1, a2, color=RED):
    """Arc from angle a1 to a2 (degrees, measured from +x axis, counter-clockwise up)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    f.path(f"M{x1:.1f},{y1:.1f} A{r},{r} 0 0 0 {x2:.1f},{y2:.1f}", color=color)


def figs():
    F = {}
    # ===================================================== Chapter 1 – sources and solar radiation
    # c1_angles: sun at altitude 60°, zenith angle marked
    f = Fig(440, 260)
    ox, oy = 200, 210
    f.wire((40, oy), (420, oy), w=3); f.text(410, oy + 22, "horizontal ground", "end", 13, color=GREY)
    f.wire((ox, oy), (ox, 40), dash=True, color=GREY); f.text(ox, 32, "zenith", size=13, color=GREY)
    sx, sy = ox + 150 * math.cos(math.radians(60)), oy - 150 * math.sin(math.radians(60))
    f.arrow(sx, sy, ox, oy, color=SUN, w=3); sun(f, sx + 10, sy - 16)
    arc(f, ox, oy, 46, 0, 60); f.text(ox + 58, oy - 14, "α = 60°", "start", 14, color=RED, bold=True)
    arc(f, ox, oy, 74, 60, 90, color=BLUE); f.text(ox + 6, oy - 86, "θ_{z}", "start", 15, color=BLUE, bold=True)
    f.text(ox - 10, oy + 22, "observer", "end", 13, color=GREY)
    F["c1_angles"] = f

    # c1_horiz: beam of 1000 W/m2 at zenith angle 60° on a horizontal surface
    f = Fig(440, 250)
    ox, oy = 220, 200
    f.el.append(f'<rect x="120" y="{oy}" width="200" height="14" fill="#cbd5e1" stroke="{INK}" stroke-width="2"/>')
    f.text(220, oy + 36, "horizontal collector", size=13, color=GREY)
    f.wire((ox, oy), (ox, 40), dash=True, color=GREY); f.text(ox, 32, "normal", size=13, color=GREY)
    for d in (-30, 0, 30):
        x0 = ox + d - 150 * math.cos(math.radians(30)); y0 = oy - 150 * math.sin(math.radians(30))
        f.arrow(x0, y0, ox + d, oy, color=SUN, w=2.5)
    arc(f, ox, oy, 60, 90, 150, color=RED); f.text(ox - 28, oy - 70, "60°", "end", 14, color=RED, bold=True)
    f.text(40, 92, "I_{bn} = 1000 W/m^{2}", "start", 14, bold=True)
    F["c1_horiz"] = f

    # c1_daily: hourly irradiance bar chart (sum = 4000 Wh/m2)
    f = Fig(500, 320, dx=20)
    ox, oy = 60, 250
    axes(f, ox, oy, 480, 20, "hour of day", "W/m^{2}")
    vals = [100, 250, 400, 550, 700, 700, 550, 400, 250, 100]
    bw, sc = 40, 0.3
    for i, v in enumerate(vals):
        x = ox + 10 + i * bw
        f.el.append(f'<rect x="{x}" y="{oy - v * sc}" width="{bw - 6}" height="{v * sc}" fill="#fde68a" stroke="{SUN}" stroke-width="2"/>')
        f.text(x + (bw - 6) / 2, oy - v * sc - 6, str(v), size=11, color=INK)
    for i in range(0, 11, 2):
        x = ox + 10 + i * bw - 3; f.text(x, oy + 18, str(7 + i), size=12)
    f.text(250, 314, "each bar = average irradiance for one hour", size=12, color=GREY)
    F["c1_daily"] = f

    # c1_ext: extraterrestrial radiation over a year
    f = Fig(500, 280, dx=20)
    ox, oy = 70, 220
    axes(f, ox, oy, 480, 20, "day of the year", "G_{on} (W/m^{2})")
    yv = lambda g: oy - (g - 1300) * 1.6
    pts = [(ox + n * 1.1, yv(1367 * (1 + 0.033 * math.cos(2 * math.pi * n / 365)))) for n in range(0, 366, 3)]
    poly(f, pts)
    for g in (1320, 1367, 1410):
        f.wire((ox - 5, yv(g)), (ox, yv(g))); f.text(ox - 9, yv(g) + 5, str(g), "end", 12)
    f.wire((ox, yv(1367)), (ox + 402, yv(1367)), dash=True, color=GREY, w=1)
    for n, m in ((1, "Jan"), (91, "Apr"), (182, "Jul"), (274, "Oct"), (365, "Dec")):
        f.text(ox + n * 1.1, oy + 18, m, size=12)
    f.text(ox + 12, yv(1412) + 20, "P", "start", 15, color=RED, bold=True); f.dot(ox + 2, yv(1412))
    F["c1_ext"] = f

    # ===================================================== Chapter 2 – PV and microhydel
    # c2_iv: I-V curves A and B
    f = Fig(460, 280, dx=10)
    ox, oy = 60, 230
    axes(f, ox, oy, 430, 20, "V (volts)", "I (A)")
    def ivc(isc, voc):
        return [(ox + v * 9, oy - 20 * isc * (1 - (math.exp(v / 2.2) - 1) / (math.exp(voc / 2.2) - 1))) for v in [x * 0.25 for x in range(int(voc * 4) + 1)]]
    poly(f, ivc(9, 38)); poly(f, ivc(4.5, 36.5), color=RED)
    f.text(ox + 120, oy - 186, "A", size=16, color=BLUE, bold=True); f.text(ox + 120, oy - 96, "B", size=16, color=RED, bold=True)
    for v, l in ((0, "0"), (36.5, ""), (38, "")): pass
    f.text(ox - 8, oy - 175, "9", "end", 12); f.text(ox - 8, oy - 85, "4.5", "end", 12)
    f.text(ox + 36.5 * 9 - 6, oy + 18, "36.5", "end", 12, color=RED); f.text(ox + 38 * 9 + 4, oy + 18, "38", "start", 12, color=BLUE)
    F["c2_iv"] = f

    # c2_pv: P-V curve, Pmax = 72 W at 18 V
    f = Fig(460, 280, dx=10)
    ox, oy = 60, 230
    axes(f, ox, oy, 430, 20, "V (volts)", "P (W)")
    vs = [x * 0.25 for x in range(0, 89)]
    def pw(v):
        i = 4.3 * (1 - (math.exp(v / 1.6) - 1) / (math.exp(22 / 1.6) - 1)); return v * i
    pk = max(pw(v) for v in vs)
    pts = [(ox + v * 16, oy - pw(v) / pk * 72 * 2.4) for v in vs]
    poly(f, pts)
    vm = max(vs, key=pw)
    xm, ym = ox + vm * 16, oy - 72 * 2.4
    f.wire((xm, ym), (xm, oy), dash=True, color=GREY); f.wire((ox, ym), (xm, ym), dash=True, color=GREY)
    f.dot(xm, ym); f.text(xm + 8, ym - 8, "MPP", "start", 13, color=RED, bold=True)
    f.text(ox - 8, ym + 5, "72", "end", 12); f.text(xm, oy + 18, "18", size=12)
    F["c2_pv"] = f

    # c2_byp: three modules in series with diodes across each, middle one shaded
    f = Fig(460, 250, dx=10)
    xs = (60, 180, 300)
    for i, x in enumerate(xs):
        fill = "#94a3b8" if i == 1 else "#dbeafe"
        f.el.append(f'<rect x="{x}" y="60" width="80" height="60" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        for k in range(1, 4): f.wire((x + k * 20, 60), (x + k * 20, 120), color="#64748b", w=1)
        f.text(x + 40, 48, "M%d" % (i + 1), size=14, bold=True)
        f.wire((x + 80, 90), (x + 120, 90)) if i < 2 else None
        f.wire((x, 90), (x - 15, 90), (x - 15, 170)); f.wire((x + 80, 90), (x + 95, 90), (x + 95, 170))
        f.diode(x + 95, 170, x - 15, 170, None)
        f.text(x + 40, 196, "D%d" % (i + 1), size=13, color=RED, bold=True)
    f.text(220, 140, "shaded", size=13, color=GREY)
    f.wire((45, 90), (20, 90)); f.term(16, 90); f.text(10, 80, "−", "end", 16, bold=True)
    f.wire((395, 90), (430, 90)); f.term(434, 90); f.text(440, 80, "+", "start", 16, bold=True)
    F["c2_byp"] = f

    # c2_turb: turbine application chart (head vs flow)
    f = Fig(480, 310, dx=20)
    ox, oy = 70, 250
    axes(f, ox, oy, 460, 20, "flow rate Q →", "head H →")
    for (x, y, w, h, lab, col) in ((90, 40, 170, 70, "Pelton", "#dbeafe"), (170, 100, 200, 80, "Francis", "#dcfce7"), (250, 170, 190, 66, "Kaplan / propeller", "#fef3c7")):
        f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{col}" fill-opacity="0.85" stroke="{INK}" stroke-width="1.5"/>')
        f.text(x + w / 2, y + h / 2 + 5, lab, size=14, bold=True)
    f.text(ox - 8, 50, "high", "end", 12, color=GREY); f.text(ox - 8, 240, "low", "end", 12, color=GREY)
    f.text(90, oy + 18, "small", "start", 12, color=GREY); f.text(400, oy + 18, "large", "end", 12, color=GREY)
    F["c2_turb"] = f

    # ===================================================== Chapter 3 – wind
    # c3_rose: wind rose with longest arm SW
    f = Fig(400, 360)
    cx, cy = 200, 175
    for r in (40, 80, 120): f.el.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#cbd5e1" stroke-width="1"/>')
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    lens = [40, 30, 50, 45, 70, 120, 75, 35]
    for k, (d, L) in enumerate(zip(dirs, lens)):
        a = math.radians(90 - k * 45)
        x, y = cx + L * math.cos(a), cy - L * math.sin(a)
        f.wire((cx, cy), (x, y), color=BLUE if d != "SW" else RED, w=9)
        tx, ty = cx + 142 * math.cos(a), cy - 142 * math.sin(a)
        f.text(tx, ty + 5, d, size=14, bold=True)
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    f.text(200, 352, "length of each arm ∝ % of time wind blows from that direction", size=12, color=GREY)
    F["c3_rose"] = f

    # c3_cp: Cp vs tip-speed ratio, peak 0.45 at λ = 7
    f = Fig(460, 270, dx=10)
    ox, oy = 60, 220
    axes(f, ox, oy, 430, 20, "tip-speed ratio λ", "C_{p}")
    pts = [(ox + l * 30, oy - 400 * max(0.0, 0.45 * (1 - ((l - 7) / 6) ** 2))) for l in [x * 0.1 for x in range(10, 131)]]
    poly(f, pts)
    f.wire((ox + 210, oy - 180), (ox + 210, oy), dash=True, color=GREY); f.wire((ox, oy - 180), (ox + 210, oy - 180), dash=True, color=GREY)
    f.text(ox - 8, oy - 175, "0.45", "end", 12); f.text(ox + 210, oy + 18, "7", size=12)
    for l in (0, 5, 10): f.text(ox + l * 30, oy + 18, str(l), size=12) if l != 0 else None
    F["c3_cp"] = f

    # c3_hawt: horizontal-axis wind turbine with labelled parts
    f = Fig(420, 330)
    f.el.append(f'<polygon points="200,300 214,300 210,120 204,120" fill="#e2e8f0" stroke="{INK}" stroke-width="2"/>')
    f.wire((150, 300), (270, 300), w=3)
    f.el.append(f'<rect x="190" y="96" width="90" height="30" rx="8" fill="#dbeafe" stroke="{INK}" stroke-width="2"/>')
    f.el.append(f'<circle cx="180" cy="111" r="11" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for a in (90, 210, 330):
        r = math.radians(a)
        f.el.append(f'<line x1="180" y1="111" x2="{180 + 95 * math.cos(r):.1f}" y2="{111 - 95 * math.sin(r):.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    f.arrow(330, 90, 284, 106, color=RED); f.text(336, 88, "X", "start", 17, color=RED, bold=True)
    f.arrow(80, 160, 172, 118, color=BLUE); f.text(74, 166, "Y", "end", 17, color=BLUE, bold=True)
    f.arrow(300, 230, 216, 230, color=GREEN); f.text(306, 236, "Z", "start", 17, color=GREEN, bold=True)
    f.text(60, 40, "wind →", "start", 14, color=GREY)
    F["c3_hawt"] = f

    # c3_curve: wind turbine power curve, rated 2 MW, cut-in 3, rated 12, cut-out 25
    f = Fig(480, 270, dx=10)
    ox, oy = 60, 220
    axes(f, ox, oy, 460, 20, "wind speed (m/s)", "P (MW)")
    k = 13
    pts = [(ox, oy), (ox + 3 * k, oy)] + [(ox + v * k, oy - 150 * ((v ** 3 - 27) / (12 ** 3 - 27))) for v in [3 + i * 0.25 for i in range(37)]]
    pts += [(ox + 25 * k, oy - 150), (ox + 25 * k, oy), (ox + 31 * k, oy)]
    poly(f, pts)
    f.text(ox - 8, oy - 145, "2", "end", 12)
    for v in (3, 12, 25): f.text(ox + v * k, oy + 18, str(v), size=12)
    f.text(ox + 30 * k, oy + 18, "30", size=12, color=RED)
    F["c3_curve"] = f

    # ===================================================== Chapter 4 – storage
    # c4_fc: PEM fuel cell schematic
    f = Fig(460, 280, dx=10)
    f.el.append(f'<rect x="80" y="60" width="90" height="170" fill="#dbeafe" stroke="{INK}" stroke-width="2"/>')
    f.el.append(f'<rect x="170" y="60" width="40" height="170" fill="#fef3c7" stroke="{INK}" stroke-width="2"/>')
    f.el.append(f'<rect x="210" y="60" width="90" height="170" fill="#dcfce7" stroke="{INK}" stroke-width="2"/>')
    f.text(125, 250, "anode", size=13, bold=True); f.text(255, 250, "cathode", size=13, bold=True)
    f.text(190, 270, "membrane", size=12, color=GREY)
    f.arrow(20, 100, 80, 100, color=BLUE); f.text(18, 92, "H_{2}", "start", 15, bold=True)
    f.arrow(360, 100, 300, 100, color=GREEN); f.text(362, 92, "O_{2} (air)", "start", 15, bold=True)
    f.arrow(300, 200, 360, 200, color=GREY); f.text(362, 206, "H_{2}O", "start", 15, bold=True)
    f.arrow(150, 150, 232, 150, color=RED, w=3); f.text(190, 140, "X", size=17, color=RED, bold=True)
    f.wire((125, 60), (125, 30), (255, 30), (255, 60)); box(f, 168, 18, 44, 24, fill="#fff"); f.text(190, 35, "load", size=12)
    F["c4_fc"] = f

    # c4_bank: 3 in series × 2 parallel strings of 12 V, 100 Ah
    f = Fig(460, 240, dx=10)
    for r, y in enumerate((70, 160)):
        for i in range(3):
            x = 90 + i * 110
            f.el.append(f'<rect x="{x}" y="{y - 20}" width="70" height="40" rx="4" fill="#dbeafe" stroke="{INK}" stroke-width="2"/>')
            f.text(x + 35, y + 5, "12 V", size=13, bold=True)
            f.text(x + 35, y - 26, "100 Ah", size=11, color=GREY)
            if i < 2: f.wire((x + 70, y), (x + 110, y))
        f.wire((90, y), (50, y)); f.wire((380, y), (420, y))
    f.wire((50, 70), (50, 160)); f.wire((420, 70), (420, 160)); f.dot(50, 115); f.dot(420, 115)
    f.wire((50, 115), (20, 115)); f.term(16, 115); f.text(14, 104, "−", "end", 16, bold=True)
    f.wire((420, 115), (440, 115)); f.term(444, 115); f.text(448, 104, "+", "start", 16, bold=True)
    F["c4_bank"] = f

    # c4_dis: discharge curve at constant 5 A, cut-off at 20 h
    f = Fig(470, 270, dx=10)
    ox, oy = 60, 220
    axes(f, ox, oy, 450, 20, "time (h)", "cell voltage (V)")
    yv = lambda v: oy - (v - 1.6) * 300
    pts = [(ox + t * 16, yv(2.1 - 0.008 * t - (0.25 * math.exp((t - 21.5) * 1.1) if t > 15 else 0))) for t in [x * 0.1 for x in range(0, 212)]]
    poly(f, pts)
    f.wire((ox, yv(1.75)), (ox + 360, yv(1.75)), dash=True, color=RED, w=1.5); f.text(ox + 150, yv(1.75) + 18, "cut-off 1.75 V", "middle", 12, color=RED)
    f.wire((ox + 320, yv(1.75)), (ox + 320, oy), dash=True, color=GREY)
    for t in (0, 5, 10, 15, 20): f.text(ox + t * 16, oy + 18, str(t), size=12)
    f.text(ox - 8, yv(2.0) + 4, "2.0", "end", 12)
    f.text(250, 40, "constant discharge current = 5 A", size=13, color=BLUE, bold=True)
    F["c4_dis"] = f

    # c4_sc: electric double-layer capacitor structure
    f = Fig(470, 250, dx=10)
    f.el.append(f'<rect x="60" y="40" width="20" height="170" fill="#94a3b8" stroke="{INK}" stroke-width="2"/>')
    f.el.append(f'<rect x="380" y="40" width="20" height="170" fill="#94a3b8" stroke="{INK}" stroke-width="2"/>')
    f.el.append(f'<rect x="80" y="40" width="80" height="170" fill="#e2e8f0" stroke="{INK}" stroke-width="1.5"/>')
    f.el.append(f'<rect x="300" y="40" width="80" height="170" fill="#e2e8f0" stroke="{INK}" stroke-width="1.5"/>')
    f.wire((230, 40), (230, 210), dash=True, color=GREY, w=2); f.text(230, 230, "separator", size=12, color=GREY)
    for y in range(55, 205, 25):
        f.text(150, y + 5, "−", size=16, color=BLUE, bold=True); f.text(172, y + 5, "+", size=15, color=RED, bold=True)
        f.text(310, y + 5, "+", size=16, color=RED, bold=True); f.text(288, y + 5, "−", size=15, color=BLUE, bold=True)
    f.text(120, 30, "porous carbon", size=12, color=GREY); f.text(340, 30, "porous carbon", size=12, color=GREY)
    f.text(160, 246, "layer 1", size=12, color=RED, bold=True); f.text(300, 246, "layer 2", size=12, color=RED, bold=True)
    f.wire((70, 40), (70, 14), (20, 14)); f.text(16, 18, "−", "end", 16, bold=True)
    f.wire((390, 40), (390, 14), (440, 14)); f.text(444, 18, "+", "start", 16, bold=True)
    F["c4_sc"] = f
    return F
