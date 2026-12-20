# Figures for the Analog Electronics chapter-wise tests (Analog and Digital Electronics, Chapters 1–5).
from mockfig import Fig, INK, BLUE, RED, GREEN
from figkit2 import zener_up, block
import math

GREY = "#64748b"


def axes(f, ox, oy, x2, y1, xl, yl, x0=None, y2=None):
    f.arrow(ox if x0 is None else x0, oy, x2, oy); f.arrow(ox, oy if y2 is None else y2, ox, y1)
    f.text(x2 - 2, oy - 10, xl, "end", 13); f.text(ox + 8, y1 + 4, yl, "start", 13)


def poly(f, pts, color=BLUE, w=3, dash=False):
    f.el.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}" fill="none"'
                + (' stroke-dasharray="6 5"' if dash else '') + '/>')


def pnp_free_diode_up(f, x, y1, y2, label=None, off=(0, 0)):
    """Diode on a vertical wire, anode at bottom (y2), cathode at top (y1): conducts upwards."""
    f.diode(x, y2, x, y1, label, off)


def figs():
    F = {}
    # ===================================================== Chapter 1 – semiconductor devices
    # s_diode: 5.7 V, silicon diode, 1 kΩ
    f = Fig(420, 220, dx=40)
    f.batt(60, 50, 180, "5.7 V")
    f.wire((60, 50), (130, 50)); f.diode(130, 50, 230, 50, "Si"); f.wire((230, 50), (300, 50))
    f.res(300, 50, 300, 180, "1 kΩ"); f.wire((300, 180), (60, 180))
    f.arrow(250, 70, 285, 70, color=RED, head=8); f.text(268, 92, "I", size=15, color=RED, bold=True)
    F["s_diode"] = f

    # s_two: Ge and Si diodes in parallel
    f = Fig(460, 250, dx=30)
    f.batt(50, 50, 210, "10 V")
    f.wire((50, 50), (110, 50)); f.res(110, 50, 210, 50, "1 kΩ"); f.wire((210, 50), (380, 50))
    f.dot(260, 50); f.dot(380, 50)
    f.diode(260, 50, 260, 210, None); f.text(278, 125, "D_{1} (Ge)", "start", 14)
    f.diode(380, 50, 380, 210, None); f.text(398, 125, "D_{2} (Si)", "start", 14)
    f.wire((380, 210), (50, 210)); f.dot(260, 210)
    F["s_two"] = f

    # s_vi: diode V-I characteristic with breakdown region X
    f = Fig(480, 280)
    ox, oy = 300, 140
    f.arrow(30, oy, 460, oy); f.arrow(ox, 270, ox, 20)
    f.text(456, oy - 10, "V", "end", 14, bold=True); f.text(ox + 8, 26, "I", "start", 14, bold=True)
    fw = [(ox + v, oy - 0.012 * math.exp(v / 9.5)) for v in range(0, 75)]
    fw = [(x, max(y, 30)) for x, y in fw if y > 28]
    poly(f, fw)
    poly(f, [(ox, oy), (ox - 180, oy + 6), (ox - 188, oy + 14), (ox - 192, oy + 40), (ox - 195, 262)])
    f.wire((ox + 52, oy), (ox + 52, oy + 6)); f.text(ox + 52, oy + 22, "0.7 V", size=12)
    f.wire((ox - 188, oy - 6), (ox - 188, oy)); f.text(ox - 188, oy - 12, "−6.2 V", size=12)
    f.el.append(f'<ellipse cx="{ox - 193}" cy="215" rx="22" ry="44" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4" fill="none"/>')
    f.text(ox - 228, 220, "X", "end", 17, color=RED, bold=True)
    f.text(ox + 70, 70, "forward", "start", 13, color=GREY); f.text(ox - 100, oy + 28, "reverse", size=13, color=GREY)
    F["s_vi"] = f

    # s_jfet: transfer characteristic
    f = Fig(460, 280)
    ox, oy = 380, 240
    f.arrow(40, oy, 440, oy); f.arrow(ox, oy + 6, ox, 20)
    f.text(60, oy - 10, "V_{GS} (V)", "start", 13); f.text(ox + 8, 28, "I_{D} (mA)", "start", 13)
    sx, sy = 60, 18      # 1 V = 60 px, 1 mA = 18 px
    pts = [(ox - v * sx, oy - 10 * (1 - v / 5) ** 2 * sy) for v in [i * 0.05 for i in range(0, 101)]]
    poly(f, pts)
    for v in range(1, 6):
        f.wire((ox - v * sx, oy), (ox - v * sx, oy + 5)); f.text(ox - v * sx, oy + 20, f"−{v}", size=12)
    f.text(ox - 8, oy - 10 * sy + 5, "10", "end", 12); f.wire((ox - 4, oy - 10 * sy), (ox + 4, oy - 10 * sy))
    f.text(ox + 10, oy - 10 * sy + 5, "I_{DSS}", "start", 13, color=BLUE)
    f.text(ox - 5 * sx, oy + 38, "V_{P}", size=13, color=BLUE)
    yq = oy - 6.4 * sy
    f.wire((ox - sx, oy), (ox - sx, yq), dash=True, color=RED); f.wire((ox - sx, yq), (ox, yq), dash=True, color=RED)
    f.dot(ox - sx, yq); f.text(ox + 10, yq + 5, "?", "start", 16, color=RED, bold=True)
    F["s_jfet"] = f

    # s_bjt: currents in an NPN transistor
    f = Fig(400, 240)
    x, y = 200, 120
    f.npn(x, y)
    f.wire((x + 12, y - 30), (x + 12, 30)); f.wire((x + 12, y + 30), (x + 12, 210)); f.wire((x - 28, y), (90, y))
    f.arrow(110, y - 14, 155, y - 14, color=RED, head=8); f.text(130, y - 24, "I_{B} = 50 μA", size=14, color=RED, bold=True)
    f.arrow(x + 30, 160, x + 30, 200, color=RED, head=8); f.text(x + 42, 186, "I_{E} = 5.05 mA", "start", 14, color=RED, bold=True)
    f.arrow(x + 30, 40, x + 30, 76, color=GREY, head=8); f.text(x + 42, 62, "I_{C}", "start", 14, color=GREY, bold=True)
    f.text(x + 12, 22, "C", size=14, bold=True); f.text(x + 12, 230, "E", size=14, bold=True); f.text(80, y + 5, "B", "end", 14, bold=True)
    F["s_bjt"] = f

    # ===================================================== Chapter 2 – rectifiers, regulators, wave-shaping
    # r_fw: full-wave rectified output
    f = Fig(500, 230)
    ox, oy = 50, 190
    axes(f, ox, oy, 480, 20, "t", "v_{o} (V)")
    sx, A = 100, 140
    pts = [(ox + t, oy - A * abs(math.sin(math.pi * t / sx))) for t in range(0, 4 * sx + 1, 2)]
    poly(f, pts)
    f.wire((ox, oy - A), (ox + sx / 2, oy - A), dash=True, color=GREY)
    f.text(ox - 6, oy - A + 5, "31.4", "end", 12)
    for k in range(1, 5): f.wire((ox + k * sx, oy), (ox + k * sx, oy + 5))
    f.text(ox + sx, oy + 20, "10 ms", size=12)
    F["r_fw"] = f

    # r_zen: Zener shunt regulator
    f = Fig(500, 230, dx=30)
    f.batt(50, 50, 190, "24 V")
    f.wire((50, 50), (90, 50)); f.res(90, 50, 210, 50, "R = 1 kΩ"); f.wire((210, 50), (380, 50))
    f.dot(260, 50); f.dot(260, 190)
    zener_up(f, 260, 50, 190, "V_{Z} = 12 V")
    f.res(380, 50, 380, 190, "R_{L} = 2 kΩ"); f.wire((380, 190), (50, 190))
    F["r_zen"] = f

    # r_dzc: back-to-back zener limiter
    f = Fig(470, 240, dx=80)
    f.vsrc(50, 50, 200, "15 sin ωt")
    f.wire((50, 50), (90, 50)); f.res(90, 50, 210, 50, "R"); f.wire((210, 50), (360, 50))
    f.dot(280, 50); f.term(360, 50); f.text(372, 55, "v_{o}", "start", 15)
    zener_up(f, 280, 50, 125); f.wire((280, 125), (280, 125))
    # second zener inverted (anode on top)
    x, y1, y2 = 280, 125, 200; m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 9)); f.wire((x, m + 9), (x, y2))
    f.el.append(f'<polygon points="{x - 10},{m - 9} {x + 10},{m - 9} {x},{m + 9}" fill="#fff"/>')
    f.wire((x - 14, m + 14), (x - 10, m + 9), (x + 10, m + 9), (x + 14, m + 4), w=2.6)
    f.text(300, 95, "Z_{1}", "start", 14); f.text(300, 168, "Z_{2}", "start", 14)
    f.text(300, 232, "V_{Z} = 5.3 V each, V_{F} = 0.7 V", "start", 13, color=BLUE)
    f.wire((280, 200), (50, 200)); f.term(360, 200); f.wire((280, 200), (356, 200))
    F["r_dzc"] = f

    # r_clampw: input and output waveforms of a clamper
    f = Fig(520, 340)
    for (oy, lab, off) in ((80, "v_{in}", 0), (220, "v_{o}", -1)):
        ox = 60
        f.arrow(ox, oy, 500, oy); f.arrow(ox, oy + 70, ox, oy - 70)
        f.text(ox + 8, oy - 60, lab, "start", 14, bold=True); f.text(496, oy - 8, "t", "end", 13)
        A = 50
        pts = [(ox + t, oy - A * (math.sin(2 * math.pi * t / 200) + off)) for t in range(0, 421, 3)]
        pts = [(x, y) for x, y in pts]
        poly(f, pts)
    f.text(52, 80 - 50 + 5, "+8", "end", 12); f.text(52, 80 + 50 + 5, "−8", "end", 12)
    f.wire((56, 30), (64, 30)); f.wire((56, 130), (64, 130))
    f.text(52, 220 + 5, "0", "end", 12); f.text(52, 220 + 100 - 2, "−16", "end", 12)
    f.wire((56, 220 + 98), (64, 220 + 98), w=1.5)
    F["r_clampw"] = f

    # r_dbl: half-wave voltage doubler
    f = Fig(480, 230, dx=80)
    f.vsrc(50, 60, 190, "15 sin ωt")
    f.wire((50, 60), (90, 60)); f.cap(90, 60, 170, 60, "C_{1}"); f.wire((170, 60), (230, 60)); f.dot(200, 60)
    f.diode(200, 190, 200, 60, None); f.text(214, 130, "D_{1}", "start", 14)
    f.diode(230, 60, 330, 60, "D_{2}"); f.wire((330, 60), (380, 60)); f.dot(380, 60)
    f.cap(380, 60, 380, 190, "C_{2}"); f.wire((380, 190), (50, 190)); f.dot(200, 190)
    f.term(430, 60); f.wire((380, 60), (426, 60)); f.term(430, 190); f.wire((380, 190), (426, 190))
    f.text(440, 130, "V_{o}", "start", 15)
    F["r_dbl"] = f

    # ===================================================== Chapter 3 – biasing, small-signal amplifiers
    # b_fixed: fixed bias
    f = Fig(480, 280)
    x, y = 260, 160
    f.wire((140, 40), (x + 12, 40)); f.dot(x + 12, 40); f.wire((x + 12, 40), (340, 40)); f.term(344, 40); f.text(354, 45, "V_{CC} = 12 V", "start", 14)
    f.res(140, 40, 140, 160, "R_{B} = 565 kΩ"); f.wire((140, 160), (x - 28, 160))
    f.res(x + 12, 40, x + 12, y - 30, "R_{C} = 2 kΩ")
    f.npn(x, y); f.wire((x + 12, y + 30), (x + 12, 240)); f.ground(x + 12, 240)
    f.text(x + 34, y + 6, "β = 100", "start", 14, color=BLUE, bold=True)
    f.text(x + 34, y + 26, "V_{BE} = 0.7 V", "start", 13, color=BLUE)
    F["b_fixed"] = f

    # b_div: voltage divider bias
    f = Fig(440, 330)
    x, y = 270, 165
    f.wire((140, 30), (x + 12, 30)); f.wire((x + 12, 30), (350, 30)); f.term(354, 30); f.text(364, 35, "15 V", "start", 14)
    f.res(140, 30, 140, 165, "R_{1} = 40 kΩ"); f.dot(140, 165); f.wire((140, 165), (x - 28, 165))
    f.res(140, 165, 140, 290, "R_{2} = 10 kΩ")
    f.res(x + 12, 30, x + 12, y - 30, "R_{C} = 5 kΩ")
    f.npn(x, y); f.res(x + 12, y + 30, x + 12, 290, "R_{E} = 2.3 kΩ")
    f.wire((140, 290), (x + 12, 290)); f.ground(205, 290)
    f.text(x + 30, y + 4, "β large", "start", 13, color=BLUE, bold=True)
    f.text(x + 30, y + 22, "V_{BE} = 0.7 V", "start", 13, color=BLUE)
    F["b_div"] = f

    # b_freq: frequency response
    f = Fig(500, 250)
    ox, oy = 60, 210
    axes(f, ox, oy, 480, 20, "f (log scale)", "Gain (dB)")
    def gx(fr): return ox + 60 * (math.log10(fr) - 0)     # 1 Hz at ox, 60 px per decade
    def gain(fr): return 40 - 10 * math.log10(1 + (50 / fr) ** 2) - 10 * math.log10(1 + (fr / 20000) ** 2)
    pts = [(gx(10 ** (k / 20)), oy - 4 * gain(10 ** (k / 20))) for k in range(14, 135) if gain(10 ** (k / 20)) > 12]
    poly(f, pts)
    f.wire((ox, oy - 160), (gx(1e6), oy - 160), dash=True, color=GREY); f.text(ox - 6, oy - 155, "40", "end", 12)
    f.wire((ox, oy - 148), (gx(20000), oy - 148), dash=True, color=RED); f.text(ox - 6, oy - 138, "37", "end", 12, color=RED)
    for fr, lab in ((50, "50 Hz"), (20000, "20 kHz")):
        f.wire((gx(fr), oy - 148), (gx(fr), oy), dash=True, color=RED); f.text(gx(fr), oy + 18, lab, size=12, color=RED)
    F["b_freq"] = f

    # b_re: CE amplifier with unbypassed emitter resistor
    f = Fig(460, 300)
    x, y = 260, 150
    f.wire((x + 12, 30), (360, 30)); f.term(364, 30); f.text(374, 35, "V_{CC}", "start", 14)
    f.res(x + 12, 30, x + 12, y - 30, "R_{C} = 5 kΩ")
    f.npn(x, y); f.res(x + 12, y + 30, x + 12, 270, "R_{E} = 500 Ω")
    f.ground(x + 12, 270)
    f.wire((x + 12, 90), (370, 90)); f.dot(x + 12, 90); f.term(374, 90); f.text(386, 95, "v_{o}", "start", 15)
    f.cap(120, 150, 200, 150, "C_{in}"); f.wire((200, 150), (x - 28, 150))
    f.term(116, 150); f.text(104, 155, "v_{i}", "end", 15)
    f.text(x + 30, y + 112, "(no bypass capacitor)", "start", 13, color=RED)
    f.text(60, 230, "(bias resistors not shown)", "start", 12, color=GREY)
    F["b_re"] = f

    # b_stages: three cascaded stages in dB
    f = Fig(560, 130)
    f.term(20, 65); f.text(20, 95, "v_{i}", size=14)
    xs = [60, 220, 380]; gains = ["20 dB", "30 dB", "10 dB"]
    f.wire((24, 65), (60, 65))
    for i, (x, g) in enumerate(zip(xs, gains)):
        block(f, x, 65, 110, 56, g)
        f.text(x + 55, 22, f"Stage {i + 1}", size=13, color=GREY)
        if i < 2: f.arrow(x + 110, 65, xs[i + 1], 65)
    f.arrow(490, 65, 536, 65); f.term(540, 65); f.text(540, 95, "v_{o}", size=14)
    F["b_stages"] = f

    # ===================================================== Chapter 4 – power amplifiers, feedback, oscillators
    # p_cls: collector-current waveforms of different classes
    f = Fig(540, 210)
    for i, (lab, cut) in enumerate((("P", -1.2), ("Q", -0.25), ("R", 0.5))):
        ox, oy = 30 + i * 175, 150
        f.arrow(ox, oy, ox + 150, oy); f.arrow(ox, oy + 10, ox, 40)
        f.text(ox + 8, 50, "i_{C}", "start", 12)
        pts = []
        for t in range(0, 141, 2):
            v = math.sin(2 * math.pi * t / 70) - cut
            pts.append((ox + t, oy - 34 * max(v, 0)))
        poly(f, pts)
        f.text(ox + 75, 190, lab, size=17, bold=True, color=RED)
    F["p_cls"] = f

    # p_pp: complementary push-pull output stage
    f = Fig(440, 300)
    x = 200
    f.npn(x, 100)
    # pnp (drawn like npn with arrow into emitter)
    y = 200
    f.el.append(f'<circle cx="{x}" cy="{y}" r="24" fill="#fff"/>')
    f.wire((x - 28, y), (x - 8, y)); f.wire((x - 8, y - 14), (x - 8, y + 14), w=3)
    f.wire((x - 8, y - 6), (x + 12, y - 20), (x + 12, y - 30)); f.wire((x - 8, y + 6), (x + 12, y + 20), (x + 12, y + 30))
    f.arrow(x + 10, y - 19, x + 1, y - 13, head=8)
    f.wire((x + 12, 70), (x + 12, 30)); f.text(x + 22, 34, "+V_{CC}", "start", 14)
    f.wire((x + 12, 230), (x + 12, 270)); f.text(x + 22, 274, "−V_{CC}", "start", 14)
    f.wire((x + 12, 130), (x + 12, 170)); f.dot(x + 12, 150)
    f.wire((x + 12, 150), (330, 150)); f.res(330, 150, 330, 250, "R_{L} = 9 Ω"); f.ground(330, 250)
    f.wire((x - 28, 100), (130, 100), (130, 200), (x - 28, 200)); f.dot(130, 150)
    f.wire((60, 150), (130, 150)); f.term(56, 150); f.text(44, 155, "v_{i}", "end", 15)
    f.text(240, 96, "Q_{1}", "start", 13); f.text(240, 206, "Q_{2}", "start", 13)
    f.text(345, 135, "peak 12 V", "start", 13, color=BLUE, bold=True)
    F["p_pp"] = f

    # p_fb: negative feedback block diagram
    f = Fig(500, 200)
    f.arrow(20, 60, 86, 60); f.text(30, 50, "x_{s}", "start", 14)
    f.el.append(f'<circle cx="100" cy="60" r="14" fill="#fff"/>'); f.text(78, 52, "+", size=14, bold=True); f.text(110, 92, "−", size=16, bold=True)
    f.arrow(114, 60, 180, 60)
    block(f, 180, 60, 120, 50, "A = 1000"); f.arrow(300, 60, 470, 60); f.text(460, 50, "x_{o}", "end", 14); f.dot(400, 60)
    f.wire((400, 60), (400, 150)); f.arrow(400, 150, 300, 150)
    block(f, 180, 150, 120, 46, "β = 0.009"); f.wire((180, 150), (100, 150)); f.arrow(100, 150, 100, 74)
    F["p_fb"] = f

    # p_wien: Wien-bridge oscillator
    f = Fig(480, 320)
    f.opamp(260, 120)
    f.wire((260, 105), (230, 105), (230, 40)); f.dot(230, 40)
    f.res(230, 40, 350, 40, "R_{f}"); f.wire((350, 40), (350, 120))
    f.res(110, 40, 230, 40, "R_{1} = 10 kΩ"); f.ground(110, 40)
    f.wire((320, 120), (420, 120)); f.dot(350, 120); f.term(424, 120); f.text(436, 125, "v_{o}", "start", 15)
    f.wire((350, 120), (350, 290), (330, 290)); f.res(330, 290, 260, 290, "R"); f.wire((260, 290), (250, 290))
    f.cap(250, 290, 200, 290, "C"); f.wire((200, 290), (140, 290), (140, 135), (260, 135))
    f.dot(190, 135); f.wire((190, 135), (190, 165)); f.wire((165, 165), (215, 165))
    f.res(165, 165, 165, 235, None); f.text(150, 206, "R", "end", 14)
    f.cap(215, 165, 215, 235, None); f.text(232, 206, "C", "start", 14)
    f.wire((165, 235), (215, 235)); f.dot(190, 235); f.ground(190, 235)
    F["p_wien"] = f

    # p_colp: Colpitts tank circuit
    f = Fig(480, 240, dx=0)
    f.ind(140, 50, 340, 50, "L")
    f.wire((140, 50), (140, 70)); f.wire((340, 50), (340, 70))
    f.cap(140, 70, 140, 200, None); f.text(124, 140, "C_{1} = 300 pF", "end", 15)
    f.cap(340, 70, 340, 200, "C_{2} = 600 pF")
    f.wire((140, 200), (340, 200)); f.dot(240, 200); f.ground(240, 200)
    f.text(240, 125, "tank circuit", size=13, color=GREY)
    F["p_colp"] = f

    # ===================================================== Chapter 5 – op-amps and timers
    # o_inv: inverting amplifier
    f = Fig(440, 230, dx=20)
    f.opamp(220, 120)
    f.term(40, 105); f.text(28, 110, "0.6 V", "end", 14); f.wire((44, 105), (80, 105)); f.res(80, 105, 170, 105, "4 kΩ")
    f.wire((170, 105), (220, 105)); f.dot(190, 105)
    f.wire((190, 105), (190, 40)); f.res(190, 40, 320, 40, "20 kΩ"); f.wire((320, 40), (320, 120))
    f.wire((280, 120), (370, 120)); f.dot(320, 120); f.term(374, 120); f.text(386, 125, "v_{o}", "start", 15)
    f.wire((220, 135), (200, 135), (200, 190)); f.ground(200, 190)
    F["o_inv"] = f

    # o_noni: non-inverting amplifier fed through a divider
    f = Fig(470, 300)
    f.opamp(240, 120)
    f.term(40, 135); f.text(28, 140, "3 V", "end", 14); f.wire((44, 135), (70, 135)); f.res(70, 135, 170, 135, "1 kΩ")
    f.wire((170, 135), (240, 135)); f.dot(190, 135); f.res(190, 135, 190, 230, "2 kΩ"); f.ground(190, 230)
    f.wire((240, 105), (220, 105), (220, 40)); f.dot(220, 105)
    f.res(220, 40, 340, 40, "20 kΩ"); f.wire((340, 40), (340, 120))
    f.res(90, 40, 220, 40, "10 kΩ"); f.dot(220, 40); f.ground(90, 40)
    f.wire((300, 120), (400, 120)); f.dot(340, 120); f.term(404, 120); f.text(416, 125, "v_{o}", "start", 15)
    F["o_noni"] = f

    # o_sum: inverting summing amplifier with three inputs
    f = Fig(470, 270, dx=30)
    f.opamp(240, 130)
    rows = ((50, "1 V", "10 kΩ"), (115, "−2 V", "5 kΩ"), (180, "0.5 V", "2 kΩ"))
    for y, v, r in rows:
        f.term(40, y); f.text(28, y + 5, v, "end", 14); f.wire((44, y), (70, y)); f.res(70, y, 160, y, r); f.wire((160, y), (200, y))
    f.wire((200, 50), (200, 180)); f.dot(200, 115); f.wire((200, 115), (240, 115))
    f.dot(200, 50); f.wire((200, 50), (200, 32), (215, 32)); f.res(215, 32, 335, 32, None); f.text(275, 18, "R_{f} = 10 kΩ", size=14)
    f.wire((335, 32), (335, 130))
    f.wire((300, 130), (400, 130)); f.dot(335, 130); f.term(404, 130); f.text(416, 135, "v_{o}", "start", 15)
    f.wire((240, 145), (225, 145), (225, 230)); f.ground(225, 230)
    F["o_sum"] = f

    # o_555: 555 astable
    f = Fig(440, 320)
    f.el.append(f'<rect x="200" y="70" width="140" height="190" rx="8" fill="#eef3ff" stroke="{INK}" stroke-width="2"/>')
    f.text(270, 160, "555", size=22, bold=True); f.text(270, 182, "timer", size=13)
    f.wire((100, 30), (300, 30)); f.term(304, 30); f.text(314, 35, "+V_{CC}", "start", 14)
    f.wire((300, 30), (300, 70)); f.text(300, 88, "8", size=11); f.wire((240, 30), (240, 70)); f.text(240, 88, "4", size=11)
    f.res(100, 30, 100, 120, "R_{A} = 20 kΩ"); f.dot(100, 120); f.wire((100, 120), (200, 120)); f.text(212, 124, "7", size=11)
    f.res(100, 120, 100, 200, "R_{B} = 10 kΩ"); f.dot(100, 200)
    f.wire((100, 200), (200, 200)); f.text(212, 204, "6", size=11); f.wire((160, 200), (160, 230), (200, 230)); f.text(212, 234, "2", size=11); f.dot(160, 200)
    f.cap(100, 200, 100, 290, "C = 0.1 μF"); f.wire((100, 290), (270, 290)); f.wire((270, 260), (270, 290)); f.text(270, 252, "1", size=11); f.ground(185, 290)
    f.wire((340, 160), (400, 160)); f.text(328, 164, "3", size=11); f.term(404, 160); f.text(404, 188, "output", size=13)
    F["o_555"] = f

    # o_prec: precision half-wave rectifier (super diode)
    f = Fig(470, 260)
    f.opamp(180, 120)
    f.term(40, 135); f.text(28, 140, "v_{i}", "end", 15); f.wire((44, 135), (180, 135))
    f.wire((240, 120), (260, 120)); f.diode(260, 120, 340, 120, "D"); f.wire((340, 120), (400, 120)); f.dot(360, 120)
    f.term(404, 120); f.text(416, 125, "v_{o}", "start", 15)
    f.wire((360, 120), (360, 40), (150, 40), (150, 105), (180, 105))
    f.res(360, 120, 360, 220, "R_{L}"); f.ground(360, 220)
    f.text(60, 200, "v_{i} = 0.2 sin ωt", "start", 14, color=BLUE, bold=True)
    F["o_prec"] = f
    return F
