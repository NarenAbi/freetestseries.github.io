# Figures for the Electrical Machines chapter-wise tests (Chapters 1–4).
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

GREY = "#64748b"


def axes(f, ox, oy, x2, y1, xl, yl):
    f.arrow(ox - 6, oy, x2, oy); f.arrow(ox, oy + 6, ox, y1)
    f.text(x2 - 2, oy + 22, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def arm(f, x, y1, y2, s="G", label=None, left=False):
    """DC armature (circle with two brushes) on a vertical wire."""
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 26)); f.wire((x, m + 26), (x, y2))
    f.el.append(f'<rect x="{x - 7}" y="{m - 28}" width="14" height="7" fill="{INK}"/><rect x="{x - 7}" y="{m + 21}" width="14" height="7" fill="{INK}"/>')
    f.el.append(f'<circle cx="{x}" cy="{m}" r="20" fill="#fff"/>'); f.text(x, m + 6, s, size=16, bold=True)
    if label: f.text(x - 30 if left else x + 30, m + 5, label, "end" if left else "start", 14)


def acsrc(f, x, y1, y2, label=None):
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 18)); f.wire((x, m + 18), (x, y2))
    f.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
    f.path(f"M{x - 10},{m} q5,-10 10,0 t10,0")
    if label: f.text(x - 26, m + 5, label, "end", 15)


def box(f, x, y, w, h, lines, fill="#eef3ff", size=14, color=INK):
    f.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}"/>')
    n = len(lines)
    for i, s in enumerate(lines):
        f.text(x + w / 2, y + h / 2 + (i - (n - 1) / 2) * (size + 4) + size * 0.35, s, size=size, color=color, bold=(i == 0))


def table(f, x, y, cw, rh, rows):
    for r, row in enumerate(rows):
        cx = x
        for c, cell in enumerate(row):
            w = cw[c]
            f.el.append(f'<rect x="{cx}" y="{y + r * rh}" width="{w}" height="{rh}" fill="{"#dbe5ff" if r == 0 else "#fff"}"/>')
            f.text(cx + w / 2, y + r * rh + rh / 2 + 5, cell, size=14, bold=(r == 0 or c == 0))
            cx += w


def figs():
    F = {}
    T, B = 50, 190
    # =========================================================== CHAPTER 1 · DC machines
    f = Fig(450, 240, dx=80)   # long-shunt compound generator
    arm(f, 60, T, B, "G", "R_{a} = 0.1 Ω", left=True)
    f.ind(60, T, 200, T, "Series field 0.05 Ω"); f.dot(200, T)
    f.ind(200, T, 200, B, "Shunt field 50 Ω"); f.wire((200, T), (360, T)); f.wire((60, B), (360, B)); f.dot(200, B)
    f.term(364, T, "+"); f.term(364, B, "−"); f.text(380, 126, "250 V", "start", 15, bold=True, color=BLUE)
    f.arrow(280, T - 12, 340, T - 12, color=RED); f.text(310, T - 20, "I_{L} = 95 A", size=14, color=RED, bold=True)
    F["dc_lsc"] = f

    f = Fig(420, 240, dx=60)   # DC series motor
    f.vsrc(50, T, B, "220 V"); f.ind(50, T, 220, T, "Series field"); f.wire((220, T), (300, T))
    arm(f, 300, T, B, "M"); f.wire((50, B), (300, B))
    f.text(175, 120, "R_{a} + R_{se} = 0.5 Ω", size=14, color=BLUE, bold=True)
    f.arrow(110, T + 14, 170, T + 14, color=RED); f.text(140, T + 34, "I", size=15, color=RED, bold=True, italic=True)
    F["dc_ser"] = f

    f = Fig(420, 280, dx=10)   # OCC with field-resistance line
    ox, oy, sx, sy = 60, 240, 60, 0.75
    axes(f, ox, oy, 410, 20, "I_{f} (A)", "E (V)")
    pts = [(0, 10), (1, 90), (2, 160), (3, 210), (4, 240), (5, 255)]
    xs = [p[0] for p in pts]
    # smooth-ish curve through the points
    poly(f, [(ox + x * sx, oy - e * sy) for x, e in pts])
    for x, e in pts:
        f.dot(ox + x * sx, oy - e * sy, r=3); f.text(ox + x * sx, oy + 18, str(x), size=12)
    for e in (100, 200, 250):
        f.text(ox - 6, oy - e * sy + 4, str(e), "end", 12); f.wire((ox - 3, oy - e * sy), (ox + 3, oy - e * sy))
    poly(f, [(ox, oy), (ox + 5.4 * sx, oy - 324 * sy)], color=RED, w=2.2, dash=True)
    f.text(ox + 1.9 * sx, oy - 150 * sy, "R_{f} = 60 Ω line", "end", 13, color=RED, bold=True)
    f.text(330, 210, "OCC at rated speed", size=13, color=BLUE)
    F["dc_occ"] = f

    f = Fig(440, 240, dx=40)   # shunt motor with armature rheostat
    f.vsrc(50, T, B, "230 V"); f.wire((50, T), (330, T)); f.dot(160, T)
    f.ind(160, T, 160, B, "Shunt field"); f.dot(160, B)
    f.res(330, T, 330, 105, "R (external)"); f.arrow(310, 100, 352, 56, w=1.6, head=8)
    arm(f, 330, 105, B, "M", "R_{a} = 0.3 Ω"); f.wire((50, B), (330, B))
    F["dc_rheo"] = f

    f = Fig(420, 250, dx=10)   # speed–torque of separately excited motor
    ox, oy = 70, 220
    axes(f, ox, oy, 400, 20, "Torque (N·m)", "Speed (rpm)")
    y = lambda n: oy - (n - 1200) * 0.55
    x = lambda t: ox + t * 4.2
    poly(f, [(x(0), y(1500)), (x(75), y(1500 - 2.5 * 75))])
    for t, n in ((0, 1500), (40, 1400)):
        f.dot(x(t), y(n), r=4.5); f.wire((ox, y(n)), (x(t), y(n)), dash=True, color=GREY); f.wire((x(t), y(n)), (x(t), oy), dash=True, color=GREY)
        f.text(ox - 6, y(n) + 4, str(n), "end", 12); f.text(x(t), oy + 18, str(t), size=12)
    f.text(250, 70, "Separately excited DC motor", size=13, color=BLUE)
    f.text(250, 88, "(constant field, constant V)", size=12, color=GREY)
    F["dc_nt"] = f

    f = Fig(420, 260, dx=10)   # external characteristics of DC generators
    ox, oy = 60, 230
    axes(f, ox, oy, 400, 20, "Load current I_{L}", "Terminal voltage V")
    import math as _m
    xs = [ox + i * 3 for i in range(0, 101)]
    poly(f, [(x, 110 - 30 * ((x - ox) / 300)) for x in xs], color=RED)          # A over compound (rising)
    poly(f, [(x, 120 - 12 * _m.sin(_m.pi * (x - ox) / 300)) for x in xs], color=GREEN)  # B flat/level
    poly(f, [(x, 120 + 50 * ((x - ox) / 300) ** 1.4) for x in xs], color=BLUE)  # C falling (shunt/under)
    poly(f, [(ox + i * 3, oy - 100 * (1 - _m.exp(-i / 30))) for i in range(0, 101)], color="#7c3aed")  # D series
    f.text(368, 80, "A", size=16, bold=True, color=RED); f.text(368, 116, "B", size=16, bold=True, color=GREEN)
    f.text(368, 176, "C", size=16, bold=True, color=BLUE); f.text(140, 172, "D", size=16, bold=True, color="#7c3aed")
    f.text(ox - 8, 124, "V_{0}", "end", 13)
    F["dc_ext"] = f

    f = Fig(460, 250, dx=0)    # power flow of a DC motor
    box(f, 10, 90, 110, 60, ["Input", "220 V × 50 A"])
    f.arrow(122, 120, 178, 120, color=BLUE, w=3)
    box(f, 180, 90, 100, 60, ["Armature", "power"])
    f.arrow(282, 120, 338, 120, color=BLUE, w=3)
    box(f, 340, 90, 110, 60, ["Output", "at shaft = ?"], fill="#e9fbf5")
    f.arrow(150, 120, 150, 200, color=RED, w=2.4); box(f, 90, 200, 120, 44, ["Copper losses", "600 W"], fill="#fff1ec", size=13)
    f.arrow(310, 120, 310, 200, color=RED, w=2.4); box(f, 250, 200, 140, 44, ["Iron + friction", "400 W"], fill="#fff1ec", size=13)
    F["dc_flow"] = f

    f = Fig(440, 240, dx=40)   # shunt motor
    f.vsrc(50, T, B, "230 V"); f.wire((50, T), (330, T)); f.dot(180, T)
    f.ind(180, T, 180, B, "R_{sh} = 115 Ω"); f.dot(180, B)
    arm(f, 330, T, B, "M", "R_{a} = 0.2 Ω"); f.wire((50, B), (330, B))
    f.arrow(80, T - 12, 140, T - 12, color=RED); f.text(110, T - 20, "52 A", size=14, color=RED, bold=True)
    F["dc_shm"] = f

    f = Fig(420, 270, dx=0)    # brake test
    cx, cy, r = 210, 170, 60
    f.el.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#eef3ff"/><circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>')
    f.wire((cx - r, cy), (cx - r, 70)); f.wire((cx + r, cy), (cx + r, 70))
    f.path(f"M{cx - r},{cy} A{r},{r} 0 0 0 {cx + r},{cy}", w=3)
    for x, lab in ((cx - r, "S_{1} = 25 kg"), (cx + r, "S_{2} = 5 kg")):
        f.el.append(f'<rect x="{x - 14}" y="30" width="28" height="40" rx="5" fill="#fff"/>'); f.wire((x, 10), (x, 30))
        f.text(x + (-22 if x < cx else 22), 56, lab, "end" if x < cx else "start", 14, bold=True, color=BLUE)
    f.wire((cx, cy), (cx + r * 0.7, cy + r * 0.7), color=RED); f.text(cx + 30, cy + 22, "r = 0.2 m", "start", 13, color=RED, bold=True)
    f.text(cx, cy - r - 12, "pulley · 1200 rpm", size=13, color=GREY)
    F["dc_brake"] = f

    # =========================================================== CHAPTER 2 · Transformers
    f = Fig(460, 230, dx=60)
    acsrc(f, 50, T, B, "V_{1}/a"); f.res(50, T, 170, T, "R_{eq} = 0.02 Ω"); f.ind(170, T, 300, T, "X_{eq} = 0.06 Ω")
    f.wire((300, T), (360, T)); f.wire((50, B), (360, B)); f.term(364, T); f.term(364, B)
    f.el.append('<rect x="372" y="88" width="60" height="64" rx="6" fill="#eef3ff"/>'); f.text(402, 116, "Load", size=13, bold=True)
    f.text(402, 134, "200 A", size=12); f.text(402, 148, "0.8 lag", size=12)
    f.text(330, 126, "V_{2} = 230 V", "end", 14, color=BLUE, bold=True)
    f.text(200, 220, "Equivalent circuit referred to the secondary", size=13, color=GREY)
    F["tr_eq"] = f

    f = Fig(460, 170, dx=0)
    f.text(230, 24, "5 kVA, 250 / 500 V single-phase transformer", size=14, color=BLUE, bold=True)
    table(f, 20, 40, [160, 90, 90, 90], 38, [["Test", "Voltage", "Current", "Power"],
                                              ["O.C. (LV side)", "250 V", "0.8 A", "60 W"],
                                              ["S.C. (HV side)", "20 V", "10 A", "100 W"]])
    F["tr_tests"] = f

    f = Fig(440, 250, dx=10)
    ox, oy = 60, 210
    axes(f, ox, oy, 430, 20, "h", "Load (kVA)")
    sx = 14
    f.el.append(f'<rect x="{ox}" y="{oy - 150}" width="{6 * sx}" height="150" fill="#cfe0ff" stroke="{BLUE}"/>')
    f.el.append(f'<rect x="{ox + 6 * sx}" y="{oy - 75}" width="{10 * sx}" height="75" fill="#d9f5ee" stroke="{GREEN}"/>')
    for t in (0, 6, 16, 24): f.text(ox + t * sx, oy + 18, str(t), size=12)
    f.text(ox - 6, oy - 150 + 4, "100", "end", 12); f.text(ox - 6, oy - 75 + 4, "50", "end", 12)
    f.text(ox + 3 * sx, oy - 160, "100 kVA", size=13, bold=True, color=BLUE); f.text(ox + 11 * sx, oy - 85, "50 kVA", size=13, bold=True, color=GREEN)
    f.text(ox + 20 * sx, oy - 12, "no load", size=13, color=GREY)
    f.text(300, 40, "Unity power factor", size=13, color=GREY)
    F["tr_allday"] = f

    f = Fig(440, 240, dx=20)
    f.wire((40, 40), (400, 40)); f.wire((40, 200), (400, 200)); f.text(220, 30, "Common bus-bars", size=12, color=GREY)
    for x, e in ((110, "E_{A} = 250 V"), (280, "E_{B} = 245 V")):
        acsrc(f, x, 120, 200); f.el.append(f'<rect x="{x - 28}" y="58" width="56" height="26" rx="4" fill="#eef3ff"/>')
        f.wire((x, 40), (x, 58)); f.wire((x, 84), (x, 102)); f.text(x, 76, "Z", size=13, bold=True)
        f.text(x + 30, 145, e, "start", 14, bold=True, color=BLUE); f.dot(x, 40); f.dot(x, 200)
    f.text(220, 228, "Each Z = 0.05 + j0.2 Ω (secondary), no load", size=13, color=GREY)
    F["tr_par"] = f

    f = Fig(400, 250, dx=0)
    o = (60, 190)
    f.arrow(*o, 300, 190, color=INK, w=2.6); f.text(300, 212, "E_{2}", size=15, bold=True)
    f.arrow(*o, 340, 130, color=BLUE, w=2.6); f.text(350, 126, "V_{2}", "start", 15, bold=True, color=BLUE)
    f.arrow(*o, 160, 80, color=RED, w=2.6); f.text(150, 72, "I_{2}", "end", 15, bold=True, color=RED)
    f.wire((300, 190), (340, 130), dash=True, color=GREY); f.text(330, 170, "I_{2}Z_{2} drop", "start", 12, color=GREY)
    f.text(200, 236, "Phasor diagram (secondary side)", size=13, color=GREY)
    F["tr_phasor"] = f

    f = Fig(420, 230, dx=0)
    ox, oy = 30, 115
    f.wire((ox, oy), (400, oy), color=GREY, w=1.2)
    flux = [(ox + i * 3.6, oy - 60 * math.sin(2 * math.pi * i / 100)) for i in range(0, 101)]
    poly(f, flux, color=BLUE, w=2.2, dash=True)
    cur = [(ox + i * 3.6, oy - (55 * math.sin(2 * math.pi * i / 100) + 28 * math.sin(6 * math.pi * i / 100) * 1.0 if False else
            oy - 40 * math.copysign(abs(math.sin(2 * math.pi * i / 100)) ** 3, math.sin(2 * math.pi * i / 100)) * 2.1 + oy * 0)) for i in range(0, 101)]
    cur = [(x, oy - 84 * math.copysign(abs(math.sin(2 * math.pi * i / 100)) ** 4, math.sin(2 * math.pi * i / 100))) for i, (x, _) in enumerate(cur)]
    poly(f, cur, color=RED, w=2.6)
    f.text(250, 36, "no-load current i_{0}", "start", 13, color=RED, bold=True); f.text(330, 70, "flux φ", "start", 13, color=BLUE)
    F["tr_inrush"] = f

    f = Fig(440, 230, dx=0)
    cx, cy, r = 110, 120, 60
    for k in range(3):
        a = math.radians(-90 + 120 * k)
        f.ind(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a))
    f.dot(cx, cy); f.text(cx, 220, "33 kV star (HV)", size=13, bold=True)
    pts = [(330 + 70 * math.cos(math.radians(-90 + 120 * k)), 130 + 70 * math.sin(math.radians(-90 + 120 * k))) for k in range(3)]
    for i in range(3): f.ind(*pts[i], *pts[(i + 1) % 3])
    for p in pts: f.dot(*p)
    f.text(330, 220, "11 kV delta (LV)", size=13, bold=True)
    f.text(220, 30, "5 MVA, 3-phase", size=14, bold=True, color=BLUE)
    F["tr_yd"] = f

    # =========================================================== CHAPTER 3 · Induction machines
    f = Fig(420, 260, dx=10)
    ox, oy = 50, 220
    axes(f, ox, oy, 410, 20, "s", "Torque")
    sm = 0.25
    X = lambda s: ox + (1 - s) * 330
    tor = lambda s: 2 / (s / sm + sm / s) if s > 0 else 0
    poly(f, [(X(s), oy - 170 * tor(s)) for s in [1 - i / 200 for i in range(0, 200)] + [0.0001]])
    f.dot(X(sm), oy - 170, r=4.5); f.text(X(sm), oy - 180, "T_{max}", size=13, bold=True)
    f.wire((X(sm), oy - 170), (X(sm), oy), dash=True, color=GREY); f.text(X(sm), oy + 18, "0.25", size=12)
    f.dot(X(1), oy - 170 * tor(1), r=4.5); f.text(X(1) + 8, oy - 170 * tor(1) - 14, "T_{st}", "start", 13, bold=True)
    f.text(X(1), oy + 18, "1", size=12); f.text(X(0), oy + 18, "0", size=12)
    F["im_ts"] = f

    f = Fig(470, 230, dx=70)
    acsrc(f, 50, T, B, "230 V/ph"); f.res(50, T, 140, T, "0.5 Ω"); f.ind(140, T, 230, T, "j1 Ω"); f.ind(230, T, 320, T, "j1 Ω")
    f.wire((320, T), (360, T)); f.res(360, T, 360, B, "R_{2}′/s"); f.wire((50, B), (360, B))
    f.text(200, 120, "R_{2}′ = 0.4 Ω, s = 0.04", size=14, color=BLUE, bold=True)
    f.text(200, 145, "(per phase, magnetising branch neglected)", size=12, color=GREY)
    F["im_eq"] = f

    f = Fig(470, 250, dx=0)
    box(f, 6, 80, 92, 56, ["Stator", "input 50 kW"])
    f.arrow(100, 108, 140, 108, color=BLUE, w=3); box(f, 142, 80, 92, 56, ["Air-gap", "power"])
    f.arrow(236, 108, 276, 108, color=BLUE, w=3); box(f, 278, 80, 84, 56, ["Gross", "mech."])
    f.arrow(364, 108, 384, 108, color=BLUE, w=3); box(f, 386, 80, 80, 56, ["Output", "= ?"], fill="#e9fbf5")
    f.arrow(120, 108, 120, 190, color=RED, w=2.2); box(f, 60, 190, 120, 50, ["Stator losses", "2 kW"], fill="#fff1ec", size=13)
    f.arrow(256, 108, 256, 190, color=RED, w=2.2); box(f, 196, 190, 120, 50, ["Rotor Cu loss", "slip = 3 %"], fill="#fff1ec", size=13)
    f.arrow(374, 108, 374, 190, color=RED, w=2.2); box(f, 330, 190, 136, 50, ["Friction & windage", "0.56 kW"], fill="#fff1ec", size=13)
    F["im_flow"] = f

    f = Fig(470, 190, dx=0)
    f.text(235, 22, "400 V, 3-phase, star-connected induction motor", size=14, color=BLUE, bold=True)
    table(f, 15, 36, [150, 100, 100, 90], 38, [["Test (line values)", "Voltage", "Current", "Power"],
                                                ["No-load", "400 V", "8 A", "1.2 kW"],
                                                ["Blocked rotor", "100 V", "20 A", "1.8 kW"]])
    f.text(235, 180, "Stator resistance 0.7 Ω/phase · friction & windage 300 W", size=13, color=GREY)
    F["im_tests"] = f

    f = Fig(420, 260, dx=10)
    ox, oy = 60, 230
    axes(f, ox, oy, 410, 20, "Speed", "Torque")
    for k, (ns, c, lab) in enumerate(((330, BLUE, "f_{1}"), (250, GREEN, "f_{2}"), (170, RED, "f_{3}"))):
        sm = 0.22
        pts = []
        for i in range(0, 101):
            n = i / 100 * ns; s = 1 - n / ns
            t = 2 / (s / sm + sm / s) if s > 1e-4 else 0
            pts.append((ox + n, oy - 150 * t))
        poly(f, pts, color=c); f.text(ox + ns + 6, oy - 6, lab, "start", 14, bold=True, color=c)
    f.wire((ox, oy - 150), (400, oy - 150), dash=True, color=GREY); f.text(395, oy - 158, "same T_{max}", "end", 12, color=GREY)
    F["im_vf"] = f

    f = Fig(440, 250, dx=50)
    acsrc(f, 50, T, B + 20, "230 V, 1-φ"); f.wire((50, T), (330, T)); f.wire((50, B + 20), (330, B + 20)); f.dot(160, T); f.dot(160, B + 20)
    f.ind(160, T, 160, B + 20, "Main"); f.cap(330, T, 330, 112, "C"); f.dot(330, T)
    f.switch(330, 112, 330, 160, "S"); f.ind(330, 160, 330, B + 20, "Aux.")
    F["im_cap"] = f

    # =========================================================== CHAPTER 4 · Synchronous machines
    f = Fig(440, 230, dx=50)
    acsrc(f, 50, T, B, "E"); f.ind(50, T, 220, T, "jX_{s} = j0.8 pu"); f.wire((220, T), (320, T)); f.wire((50, B), (320, B))
    f.term(324, T); f.term(324, B); f.text(340, 120, "V = 1.0 pu", "start", 14, bold=True, color=BLUE)
    f.text(340, 140, "I = 1.0 pu", "start", 14, bold=True, color=RED); f.text(340, 160, "0.8 pf lag", "start", 13)
    f.arrow(240, T - 12, 300, T - 12, color=RED); f.text(185, 215, "R_{a} negligible", size=13, color=GREY)
    F["sm_eq"] = f

    f = Fig(420, 250, dx=10)
    ox, oy = 50, 210
    axes(f, ox, oy, 410, 20, "δ", "P (pu)")
    poly(f, [(ox + d * 1.8, oy - 85 * math.sin(math.radians(d))) for d in range(0, 181, 3)])
    f.wire((ox, oy - 85), (ox + 162, oy - 85), dash=True, color=GREY); f.text(ox - 6, oy - 81, "2", "end", 12)
    f.wire((ox, oy - 42.5), (400, oy - 42.5), color=RED, w=2.2); f.text(ox - 6, oy - 38, "1", "end", 12)
    f.text(395, oy - 50, "P_{load} = 1 pu", "end", 13, color=RED, bold=True)
    f.dot(ox + 30 * 1.8, oy - 42.5, r=4.5); f.text(ox + 90 * 1.8, oy + 18, "90°", size=12); f.text(ox + 180 * 1.8, oy + 18, "180°", size=12)
    F["sm_pd"] = f

    f = Fig(420, 260, dx=10)
    ox, oy = 60, 220
    axes(f, ox, oy, 410, 20, "I_{f} (A)", "")
    sx = 50
    occ = [(ox + i * sx * 7 / 70, oy - 160 * (1 - math.exp(-i / 22)) / (1 - math.exp(-40 / 22))) for i in range(0, 71)]
    poly(f, occ, color=BLUE)
    poly(f, [(ox, oy), (ox + 6.5 * sx, oy - 160 * 6.5 / 6)], color=RED)
    f.wire((ox, oy - 160), (ox + 6 * sx, oy - 160), dash=True, color=GREY); f.text(ox - 6, oy - 156, "1.0", "end", 12)
    f.wire((ox + 4 * sx, oy - 160), (ox + 4 * sx, oy), dash=True, color=GREY); f.text(ox + 4 * sx, oy + 18, "4", size=12)
    f.wire((ox + 6 * sx, oy - 160), (ox + 6 * sx, oy), dash=True, color=GREY); f.text(ox + 6 * sx, oy + 18, "6", size=12)
    f.text(ox + 6.6 * sx, oy - 150, "OCC (V, pu)", "start", 13, color=BLUE, bold=True)
    f.text(ox + 2.6 * sx, oy - 30, "SCC (I_{a}, pu)", "start", 13, color=RED, bold=True)
    F["sm_occ"] = f

    f = Fig(420, 250, dx=10)
    ox, oy = 60, 220
    axes(f, ox, oy, 410, 20, "MW", "f (Hz)")
    y = lambda hz: oy - (hz - 48) * 70
    xm = lambda mw: ox + mw * 15
    poly(f, [(xm(0), y(50.5)), (xm(20), y(48.5))], color=BLUE); f.text(xm(20) + 4, y(48.5) + 4, "A", "start", 15, bold=True, color=BLUE)
    poly(f, [(xm(0), y(50.5)), (xm(15), y(48.25))], color=RED); f.text(xm(15) + 4, y(48.25) + 14, "B", "start", 15, bold=True, color=RED)
    for hz in (50.5, 48.5):
        f.text(ox - 6, y(hz) + 4, str(hz), "end", 12)
    for mw in (10, 15, 20):
        f.text(xm(mw), oy + 18, str(mw), size=12)
    f.wire((xm(20), y(48.5)), (xm(20), oy), dash=True, color=GREY); f.wire((xm(15), y(48.25)), (xm(15), oy), dash=True, color=GREY)
    f.text(260, 40, "Governor droop lines", size=13, color=GREY)
    F["sm_share"] = f

    f = Fig(420, 250, dx=10)
    ox, oy = 50, 200
    axes(f, ox, oy, 410, 20, "δ", "P")
    sx = 1.8
    poly(f, [(ox + d * sx, oy - 100 * math.sin(math.radians(d))) for d in range(0, 181, 3)], color=GREY, w=2, dash=True)
    poly(f, [(ox + d * sx, oy - 35 * math.sin(math.radians(2 * d))) for d in range(0, 181, 3)], color=GREEN, w=2, dash=True)
    res = [(ox + d * sx, oy - 100 * math.sin(math.radians(d)) - 35 * math.sin(math.radians(2 * d))) for d in range(0, 181, 2)]
    poly(f, res, color=BLUE, w=3)
    dm = max(range(0, 181), key=lambda d: 100 * math.sin(math.radians(d)) + 35 * math.sin(math.radians(2 * d)))
    f.dot(ox + dm * sx, oy - 100 * math.sin(math.radians(dm)) - 35 * math.sin(math.radians(2 * dm)), r=4.5)
    f.wire((ox + 90 * sx, oy), (ox + 90 * sx, 40), dash=True, color=GREY); f.text(ox + 90 * sx, oy + 18, "90°", size=12)
    f.text(330, 60, "resultant", "start", 13, color=BLUE, bold=True); f.text(330, 120, "curve X", "start", 13, color=GREY, bold=True)
    f.text(120, 238, "curve Y", size=13, color=GREEN, bold=True)
    F["sm_salient"] = f

    f = Fig(440, 250, dx=0)
    def env(y0, amax, amin, col, lab, n=14):
        pts = []
        for i in range(0, 401):
            t = i / 400
            a = (amax + amin) / 2 + (amax - amin) / 2 * math.cos(2 * math.pi * t)
            pts.append((30 + i * 0.95, y0 - a * math.sin(2 * math.pi * n * t)))
        poly(f, pts, color=col, w=1.6)
        f.text(415, y0 - amax + 8, lab, "end", 13, bold=True, color=col)
    env(70, 50, 45, BLUE, "")
    env(185, 45, 30, RED, "")
    f.text(220, 16, "Terminal voltage: V_{max} = 100 V, V_{min} = 90 V", size=13, color=BLUE, bold=True)
    f.text(220, 244, "Armature current: I_{max} = 15 A, I_{min} = 10 A", size=13, color=RED, bold=True)
    F["sm_slip"] = f
    return F
