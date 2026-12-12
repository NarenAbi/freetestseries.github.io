# Builds data/notes/circuits.js (Electrical Circuits quick-revision notes).
# Edit the content here and re-run:  python3 tools/gen-notes-circuits.py
import json, math, os

def F(label, eq): return f'<div class="formula"><span>{label}</span><b>{eq}</b></div>'
def grid(*fs): return '<div class="formula-grid">' + "".join(fs) + '</div>'
def call(kind, title, text): return f'<div class="callout {kind}"><b>{title}</b> {text}</div>'
def star(text): return call("star", "Most asked", text)
def tip(text): return call("tip", "Exam tip", text)
def trap(text): return call("trap", "Common trap", text)
def key(text): return call("key", "Remember", text)
def steps(title, items): return f'<ol class="steps" data-title="{title}">' + "".join(f"<li>{i}</li>" for i in items) + '</ol>'
def pts(*items): return '<ul class="points">' + "".join(f"<li>{i}</li>" for i in items) + '</ul>'
def h(t): return f'<h4>{t}</h4>'
def table(head, rows):
    th = "".join(f"<th>{c}</th>" for c in head)
    tb = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="note-table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>'
def quiz(*qa):
    return '<div class="quiz-set"><p>Quick check</p>' + "".join(
        f'<details class="quiz"><summary>{q}</summary><div class="ans">{a}</div></details>' for q, a in qa) + '</div>'
def hl(t): return f'<span class="hl">{t}</span>'
def fig(svg, cap): return f'<figure class="diagram">{svg}<figcaption>{cap}</figcaption></figure>'
def poly(pts_, cls): return f'<polyline class="{cls}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts_)}"/>'

# ---- Diagrams (drawn from the formulas, so the shapes are exact) ----
def svg_rc():
    T = 80
    ch = [(40 + t, 190 - 150 * (1 - math.exp(-t / T))) for t in range(0, 401, 4)]
    dc = [(40 + t, 190 - 150 * math.exp(-t / T)) for t in range(0, 401, 4)]
    y632, y368 = 190 - 150 * .632, 190 - 150 * .368
    return (f'<svg viewBox="-10 0 470 230" role="img" aria-label="RC charging and discharging curves">'
            f'<path class="ax" d="M40 20V190H445"/>'
            f'<path class="gd" d="M40 {y632:.1f}H120V190M40 {y368:.1f}H120M440 40V190"/>'
            + poly(ch, "c1") + poly(dc, "c2") +
            f'<text x="2" y="{y632+4:.1f}" class="t-b">63.2%</text><text x="2" y="{y368+4:.1f}" class="t-r">36.8%</text>'
            f'<text x="113" y="207">τ</text><text x="428" y="207">5τ</text><text x="285" y="62" class="t-b">charging: 1 − e<tspan baseline-shift="super" font-size="10">−t/τ</tspan></text>'
            f'<text x="250" y="176" class="t-r">discharging: e<tspan baseline-shift="super" font-size="10">−t/τ</tspan></text><text x="450" y="194">t</text></svg>')

def svg_mpt():
    p = [(40 + x * 100, 190 - 150 * 4 * x / (1 + x) ** 2) for x in [i / 50 for i in range(0, 201)]]
    e = [(40 + x * 100, 190 - 150 * x / (1 + x)) for x in [i / 50 for i in range(0, 201)]]
    return (f'<svg viewBox="-10 0 470 230" role="img" aria-label="Load power and efficiency against load resistance">'
            f'<path class="ax" d="M40 20V190H445"/><path class="gd" d="M140 40V190M40 40H140M40 115H140"/>'
            + poly(p, "c1") + poly(e, "c3") +
            f'<text x="131" y="207">R<tspan baseline-shift="sub" font-size="10">L</tspan>=R<tspan baseline-shift="sub" font-size="10">th</tspan></text>'
            f'<text x="150" y="36" class="t-b">P = P<tspan baseline-shift="sub" font-size="10">max</tspan></text><text x="2" y="119" class="t-g">50%</text>'
            f'<text x="360" y="60" class="t-g">efficiency η</text><text x="360" y="118" class="t-b">load power P</text><text x="430" y="212">R<tspan baseline-shift="sub" font-size="10">L</tspan></text></svg>')

def svg_res():
    Q = 5
    c = [(40 + (r - .5) * 400, 190 - 150 / math.sqrt(1 + Q * Q * (r - 1 / r) ** 2)) for r in [.5 + i / 200 for i in range(0, 201)]]
    f1, f2 = math.sqrt(1 + 1 / (4 * Q * Q)) - 1 / (2 * Q), math.sqrt(1 + 1 / (4 * Q * Q)) + 1 / (2 * Q)
    x1, x2, y7 = 40 + (f1 - .5) * 400, 40 + (f2 - .5) * 400, 190 - 150 * .7071
    return (f'<svg viewBox="-10 0 470 230" role="img" aria-label="Series resonance current curve with bandwidth">'
            f'<path class="ax" d="M40 20V190H445"/><path class="gd" d="M40 40H240M240 40V190M40 {y7:.1f}H{x2:.1f}M{x1:.1f} {y7:.1f}V190M{x2:.1f} {y7:.1f}V190"/>'
            + poly(c, "c1") +
            f'<path class="c2" d="M{x1:.1f} 202H{x2:.1f}M{x1:.1f} 197V207M{x2:.1f} 197V207"/><text x="{x2+8:.1f}" y="207" class="t-r">BW</text>'
            f'<text x="16" y="44">I<tspan baseline-shift="sub" font-size="10">0</tspan></text><text x="-8" y="{y7+4:.1f}" font-size="11">0.707I<tspan baseline-shift="sub" font-size="10">0</tspan></text>'
            f'<text x="{x1-8:.1f}" y="224">f₁</text><text x="232" y="224">f₀</text><text x="{x2-6:.1f}" y="224">f₂</text>'
            f'<text x="58" y="178">capacitive</text><text x="345" y="178">inductive</text><text x="450" y="194">f</text></svg>')

def svg_pt():
    a = math.atan2(140, 300)
    return (f'<svg viewBox="0 0 460 220" role="img" aria-label="Power triangle">'
            f'<path class="c1" d="M40 185H340"/><path class="c2" d="M340 185V45"/><path class="c3" d="M40 185L340 45"/>'
            f'<path class="ax" d="M100 185A60 60 0 0 0 {40+60*math.cos(a):.1f} {185-60*math.sin(a):.1f}"/>'
            f'<text x="150" y="207" class="t-b">P = VI cos φ (W)</text><text x="350" y="120" class="t-r">Q = VI sin φ</text><text x="350" y="138" class="t-r">(VAR)</text>'
            f'<text x="120" y="100" class="t-g">S = VI (VA)</text><text x="108" y="176">φ</text></svg>')

S = []
def sec(id_, title, weight, lead, *parts): S.append(dict(id=id_, title=title, weight=weight, lead=lead, html="".join(parts)))

# 1 -------------------------------------------------------------------------------------------
sec("basics", "Basic quantities & electrostatics", "1–3 Qs",
    "Charge, current, voltage, power, energy, and the electrostatics behind the capacitor.",
    grid(F("Current", "I = Q / t &nbsp;·&nbsp; i = dq/dt &nbsp;·&nbsp; q = ∫ i dt"),
         F("Voltage", "V = W / Q &nbsp;(1 V = 1 J/C)"),
         F("Power", "P = VI = I<sup>2</sup>R = V<sup>2</sup>/R"),
         F("Energy", "W = P t &nbsp;·&nbsp; 1 kWh = 3.6 × 10<sup>6</sup> J"),
         F("Electron charge", "e = 1.602 × 10<sup>−19</sup> C &nbsp;·&nbsp; 1 C = 6.24 × 10<sup>18</sup> e"),
         F("Drift current", "I = n A e v<sub>d</sub> &nbsp;·&nbsp; J = I/A = n e v<sub>d</sub>")),
    star(f"The {hl('area under an i–t graph is charge')} and the {hl('slope of a q–t graph is current')}."),
    key("Handy unit products: kΩ × mA = V · kΩ × μF = ms · MΩ × μF = s · mH ÷ Ω = ms · 1 hp = 746 W."),
    h("Passive sign convention"),
    pts(f"Current entering the <b>+</b> terminal: p = vi is power {hl('absorbed')}.",
        "A negative “absorbed power” means the element is actually <b>delivering</b> power (a source).",
        "In every circuit Σ p = 0: power supplied = power absorbed."),
    star("Two lamps of the same voltage rating: the <b>lower-wattage lamp has higher R</b> (R = V²/P). "
         "In <b>series</b> (same I) it glows <b>brighter</b>; in <b>parallel</b> (same V) the higher-wattage lamp glows brighter."),
    h("Electrostatics"),
    grid(F("Coulomb's law", "F = Q<sub>1</sub>Q<sub>2</sub> / (4πε<sub>0</sub>ε<sub>r</sub> r<sup>2</sup>)"),
         F("Constants", "1/(4πε<sub>0</sub>) = 9 × 10<sup>9</sup> · ε<sub>0</sub> = 8.854 × 10<sup>−12</sup> F/m"),
         F("Field", "E = F/q (N/C = V/m) · uniform E = V/d"),
         F("Potential of point charge", "V = Q / (4πε<sub>0</sub>ε<sub>r</sub> r) &nbsp;(scalar, ∝ 1/r)"),
         F("Parallel-plate capacitor", "C = ε<sub>0</sub>ε<sub>r</sub>A / d"),
         F("Energy in capacitor", "W = ½CV<sup>2</sup> = Q<sup>2</sup>/2C = ½QV")),
    pts("F ∝ 1/r² (double the distance → F/4); field ∝ 1/r²; potential ∝ 1/r.",
        f"Inside a charged conductor the field is {hl('zero')} and the potential is the same everywhere.",
        "C does not depend on the charge or the voltage — only on A, d and ε<sub>r</sub>. With n plates: C = (n − 1)ε<sub>0</sub>ε<sub>r</sub>A/d.",
        "ε<sub>r</sub> of air ≈ 1; dielectric strength of air ≈ 3 kV/mm."),
    quiz(("A current of 4 A flows for 3 minutes. Charge transferred?", "<b>720 C</b> — Q = It = 4 × 180 s. Always convert time to seconds."),
         ("Wire diameter is doubled with the same current. Drift velocity becomes?", "<b>One-fourth</b> — area becomes 4 times and v<sub>d</sub> = I/(nAe)."),
         ("Plate separation halved and area doubled. Capacitance becomes?", "<b>4 times</b> — C ∝ A/d = 2 ÷ ½."))
)

# 2 -------------------------------------------------------------------------------------------
sec("elements", "Circuit elements: R, L, C and sources", "2–4 Qs",
    "How each element behaves, its graph, and how elements are classified.",
    grid(F("Law of resistance", "R = ρ l / A &nbsp;(ρ in Ω·m)"),
         F("Stretched n times (same volume)", "R′ = n<sup>2</sup> R"),
         F("Temperature", "R<sub>t</sub> = R<sub>0</sub>(1 + α<sub>0</sub>t)"),
         F("α at t °C", "α<sub>t</sub> = α<sub>0</sub> / (1 + α<sub>0</sub>t)"),
         F("Copper", "R<sub>2</sub>/R<sub>1</sub> = (234.5 + t<sub>2</sub>)/(234.5 + t<sub>1</sub>)"),
         F("Conductance", "G = 1/R (S, ℧) · σ = 1/ρ (S/m)")),
    pts("Length doubled → 4R. Diameter doubled (same length) → R/4. At constant volume R ∝ 1/d⁴.",
        "Pure metals: R rises with temperature (PTC). Carbon, semiconductors, insulators, electrolytes: R falls (NTC). "
        f"{hl('Manganin, constantan, eureka')}: α ≈ 0 → standard resistors and shunts."),
    tip("On an <b>I–V graph</b> (I on the y-axis) slope = 1/R; on a <b>V–I graph</b> slope = R. Read the axes first."),
    trap("Ohm's law is <b>not</b> obeyed by diodes, transistors, arc lamps, electrolytes, gases, or a filament whose temperature changes."),
    h("Classification of elements"),
    table(["Type", "Test", "Examples"],
          [["Linear", "V–I straight line through origin", "R (constant temperature), air-core L, C"],
           ["Non-linear", "Curved V–I graph", "Diode, transistor, thermistor, iron-core coil"],
           ["Bilateral", "Same behaviour both directions (symmetric graph)", "R, L, C, transmission line"],
           ["Unilateral", "Different in the two directions", "Diode, transistor"],
           ["Active", "Can deliver energy; graph enters 2nd/4th quadrant", "Sources, generators, op-amp"],
           ["Passive", "Only absorbs or stores", "R, L, C"],
           ["Distributed", "R, L, C spread along length", "Transmission line"]]),
    star(f"Every linear element is bilateral, but a {hl('bilateral element need not be linear')} — a filament lamp is non-linear and bilateral."),
    h("Inductor and capacitor"),
    grid(F("Inductor", "v = L di/dt · W = ½LI<sup>2</sup>"),
         F("Inductance of coil", "L = μ<sub>0</sub>μ<sub>r</sub>N<sup>2</sup>A / l &nbsp;(∝ N²)"),
         F("Capacitor", "i = C dv/dt · q = Cv · W = ½CV<sup>2</sup>")),
    table(["", "Resistor", "Inductor", "Capacitor"],
          [["Energy", "Dissipated (I²Rt)", "Stored, magnetic ½LI²", "Stored, electric ½CV²"],
           ["DC steady state", "R", "<b>Short</b>", "<b>Open</b>"],
           ["At t = 0⁺ (no initial energy)", "R", "<b>Open</b>", "<b>Short</b>"],
           ["Cannot change suddenly", "—", "Current", "Voltage"],
           ["Series", "Add", "Add", "Reciprocals add"],
           ["Parallel", "Reciprocals add", "Reciprocals add", "Add"]]),
    key("Duality: L ↔ C, v ↔ i, short ↔ open, series ↔ parallel."),
    h("Sources"),
    table(["Source", "Internal resistance", "Behaviour"],
          [["Ideal voltage source", "Zero", "Constant terminal voltage"],
           ["Practical voltage source", "Small r in series", "V = E − Ir (falls with load)"],
           ["Ideal current source", "Infinite", "Constant current"],
           ["Practical current source", "Large r in parallel", "Current falls as load R rises"]]),
    pts("Dependent sources: VCVS (op-amp, μv<sub>x</sub>), CCVS (r i<sub>x</sub>), VCCS (FET, g<sub>m</sub>v<sub>x</sub>), "
        f"{hl('CCCS (BJT, βi<sub>x</sub>)')}."),
    trap("Never parallel two ideal voltage sources of different values, or series two ideal current sources of different values — it violates KVL/KCL."),
    quiz(("A diode is …", "<b>Non-linear and unilateral.</b>"),
         ("Energy stored in a 2 H inductor carrying 3 A?", "<b>9 J</b> — ½ × 2 × 3²."),
         ("A 10 Ω wire is drawn to 3 times its length. New R?", "<b>90 Ω</b> — n²R = 9 × 10."))
)

# 3 -------------------------------------------------------------------------------------------
sec("laws", "Kirchhoff's laws, series–parallel & star–delta", "3–5 Qs",
    "The most-asked chapter: dividers, equivalent R/L/C, star–delta, bridges, source transformation.",
    star(f"{hl('KCL → conservation of charge')}; {hl('KVL → conservation of energy')}. Both hold for DC and AC, linear and non-linear lumped circuits."),
    grid(F("Series", "R<sub>eq</sub> = R<sub>1</sub> + R<sub>2</sub> + …"),
         F("Voltage divider", "V<sub>k</sub> = E · R<sub>k</sub> / ΣR"),
         F("Two in parallel", "R<sub>eq</sub> = R<sub>1</sub>R<sub>2</sub> / (R<sub>1</sub> + R<sub>2</sub>)"),
         F("Three in parallel", "R<sub>1</sub>R<sub>2</sub>R<sub>3</sub> / (R<sub>1</sub>R<sub>2</sub> + R<sub>2</sub>R<sub>3</sub> + R<sub>3</sub>R<sub>1</sub>)"),
         F("Current divider", "I<sub>1</sub> = I · R<sub>2</sub> / (R<sub>1</sub> + R<sub>2</sub>)"),
         F("n equal resistors", "R<sub>series</sub> / R<sub>parallel</sub> = n<sup>2</sup>")),
    pts("Series: R<sub>eq</sub> &gt; largest R; the largest R takes the largest voltage and power.",
        "Parallel: R<sub>eq</sub> &lt; smallest R; the smallest R takes the largest current and power. House wiring is parallel."),
    trap("In the current divider the <b>other</b> branch resistance goes on top: I<sub>1</sub> = I·R<sub>2</sub>/(R<sub>1</sub> + R<sub>2</sub>). In the voltage divider the <b>same</b> resistance goes on top."),
    h("L and C combinations"),
    pts("Inductors (no coupling) combine like resistors.",
        f"Capacitors combine {hl('opposite to resistors')}: parallel C = C<sub>1</sub> + C<sub>2</sub>; series 1/C = 1/C<sub>1</sub> + 1/C<sub>2</sub>.",
        "Series capacitors carry the same charge, so the <b>smaller C takes the larger voltage</b>: V<sub>1</sub> = E·C<sub>2</sub>/(C<sub>1</sub> + C<sub>2</sub>)."),
    h("Star ↔ delta"),
    grid(F("Δ → Y", "R<sub>a</sub> = R<sub>ab</sub>R<sub>ca</sub> / (R<sub>ab</sub> + R<sub>bc</sub> + R<sub>ca</sub>)"),
         F("Y → Δ", "R<sub>ab</sub> = R<sub>a</sub> + R<sub>b</sub> + R<sub>a</sub>R<sub>b</sub>/R<sub>c</sub>"),
         F("Balanced", "R<sub>Y</sub> = R<sub>Δ</sub> / 3 &nbsp;·&nbsp; C<sub>Y</sub> = 3C<sub>Δ</sub>")),
    star(f"Balanced {hl('R<sub>Y</sub> = R<sub>Δ</sub>/3')} is asked almost every year."),
    h("Bridges, symmetry and ladders"),
    pts("Wheatstone bridge balanced when <b>P/Q = R/S</b> (PS = QR): the middle arm carries no current — remove or short it.",
        "Infinite ladder of series R and shunt R: R<sub>in</sub> = R(1 + √5)/2 ≈ 1.618R.",
        "Cube of 12 equal resistors R: body diagonal <b>5R/6</b>, face diagonal <b>3R/4</b>, edge <b>7R/12</b>."),
    h("Source transformation"),
    pts("E in series with R ⇔ current source E/R in parallel with the same R (arrow towards +).",
        "A resistor across an ideal voltage source, or in series with an ideal current source, does not affect the rest of the circuit."),
    trap("An ideal source (no series/parallel R) cannot be transformed."),
    steps("How to solve: series–parallel reduction", [
        "Start from the end <b>farthest from the source</b>.",
        "Combine the obvious series or parallel pair and redraw.",
        "If a bridge is balanced, drop the middle arm; if not, convert one Δ to Y.",
        "Find the supply current, then work back with VDR / CDR."]),
    quiz(("5 Ω and 10 Ω in series across 50 V. Voltage across 10 Ω?", "<b>33.3 V</b> — 50 × 10/15."),
         ("10 A enters 2, 4, 10 and 20 Ω in parallel. Current in 2 Ω?", "<b>5.56 A</b> — G = 0.9 S, V = 11.1 V, I = 11.1/2."),
         ("3 μF and 6 μF in series?", "<b>2 μF</b> — 18/9."),
         ("Three 9 Ω resistors in delta equal a star of …", "<b>3 Ω each</b> — R<sub>Δ</sub>/3."))
)

# 4 -------------------------------------------------------------------------------------------
sec("analysis", "Nodal and mesh analysis", "2–3 Qs",
    "Two systematic recipes, plus supernode, supermesh and dependent sources.",
    grid(F("Nodal equations", "n − 1 &nbsp;(− 1 per voltage source between nodes)"),
         F("Mesh equations", "b − n + 1 &nbsp;(− 1 per current source)")),
    steps("How to solve: nodal analysis (KCL)", [
        "Pick the reference node (0 V) — usually the one with most branches.",
        "Name the other node voltages V<sub>1</sub>, V<sub>2</sub>, …",
        "At each node: Σ (V<sub>node</sub> − V<sub>neighbour</sub>)/R = source current entering.",
        "Solve the n − 1 equations; branch currents follow from Ohm's law."]),
    steps("How to solve: mesh analysis (KVL)", [
        "Draw a clockwise current in each mesh.",
        "KVL in each mesh; a shared resistor carries (own − neighbour) current.",
        "Solve; actual current in a shared branch = difference of the two mesh currents."]),
    pts(f"{hl('Supernode')}: an ideal voltage source between two non-reference nodes — apply KCL to both nodes together and add V<sub>a</sub> − V<sub>b</sub> = E.",
        f"{hl('Supermesh')}: a current source common to two meshes — write KVL round the outer loop (skip the source branch) and add I<sub>2</sub> − I<sub>1</sub> = I<sub>s</sub>.",
        "Dependent sources are <b>never killed</b>: keep them and add one equation for the controlling variable.",
        "By inspection: diagonal = sum of R (or G); off-diagonal = −(shared R or G). The matrix is <b>symmetric</b> without dependent sources."),
    star(f"{hl('Nodal analysis works for planar and non-planar networks; mesh analysis only for planar ones.')} The counts n − 1 and b − n + 1 are asked directly."),
    tip("Choose nodal when there are fewer nodes than meshes or many current sources; mesh when there are many voltage sources in series."),
    quiz(("7 branches, 4 nodes. Independent mesh equations?", "<b>4</b> — b − n + 1 = 7 − 4 + 1."),
         ("A 3 A source feeds a node with 6 Ω and 3 Ω to ground. Node voltage?", "<b>6 V</b> — 3 × (6 ∥ 3) = 3 × 2."),
         ("Mesh currents 3 A and 1 A (both clockwise) in a shared 5 Ω. Actual current?", "<b>2 A</b> — the difference."))
)

# 5 -------------------------------------------------------------------------------------------
sec("theorems", "Network theorems", "3–5 Qs",
    "Thevenin, Norton, superposition and maximum power transfer — high-scoring and predictable.",
    h("Superposition"),
    pts("Response = algebraic sum of responses to each independent source acting alone.",
        f"Killing sources: {hl('voltage source → short')}, {hl('current source → open')}. Internal resistances stay; dependent sources stay."),
    trap("Superposition is <b>not valid for power</b> (P = I²R is not linear). Find the total current first, then the power."),
    h("Thevenin and Norton"),
    grid(F("Thevenin", "V<sub>th</sub> = open-circuit voltage; R<sub>th</sub> with sources killed"),
         F("Load current", "I<sub>L</sub> = V<sub>th</sub> / (R<sub>th</sub> + R<sub>L</sub>)"),
         F("Norton", "I<sub>N</sub> = short-circuit current = V<sub>th</sub>/R<sub>th</sub>; R<sub>N</sub> = R<sub>th</sub>"),
         F("With dependent sources", "R<sub>th</sub> = V<sub>oc</sub> / I<sub>sc</sub> (or apply a 1 A / 1 V test source)")),
    steps("How to solve: Thevenin in four moves", [
        "Remove the load and mark terminals a–b.",
        "Find V<sub>oc</sub> across a–b (KVL / divider) = V<sub>th</sub>.",
        "Kill independent sources; find R seen from a–b = R<sub>th</sub>.",
        "Put the load back: I<sub>L</sub> = V<sub>th</sub>/(R<sub>th</sub> + R<sub>L</sub>)."]),
    key("A network with only dependent sources has V<sub>th</sub> = 0. The load itself may be non-linear — only the replaced network must be linear."),
    h("Maximum power transfer"),
    grid(F("Condition (DC)", "R<sub>L</sub> = R<sub>th</sub>"),
         F("Maximum power", "P<sub>max</sub> = V<sub>th</sub><sup>2</sup> / 4R<sub>th</sub>"),
         F("AC, any load", "Z<sub>L</sub> = Z<sub>th</sub>* (complex conjugate)"),
         F("AC, pure resistor load", "R<sub>L</sub> = |Z<sub>th</sub>|")),
    fig(svg_mpt(), "Load power peaks at R<sub>L</sub> = R<sub>th</sub>, where efficiency is only 50 %."),
    star(f"TNPSC repeatedly asks the condition R<sub>L</sub> = R<sub>th</sub>, the value V²/4R and the {hl('50 % efficiency')}. MPT is used in communication circuits, never in power systems."),
    h("The other theorems"),
    table(["Theorem", "One-line statement", "Needs"],
          [["Reciprocity", "Swap source and ammeter → same reading", "Linear, bilateral, single source, no dependent source"],
           ["Millman", "E<sub>m</sub> = ΣE<sub>k</sub>G<sub>k</sub> / ΣG<sub>k</sub>, R<sub>m</sub> = 1/ΣG<sub>k</sub>", "Parallel voltage sources"],
           ["Tellegen", "Σ v<sub>k</sub>i<sub>k</sub> = 0 over all branches", f"{hl('Any lumped network')} (only KCL + KVL)"],
           ["Substitution", "Branch may be replaced by a source of its V or I", "Unique solution"],
           ["Compensation", "Change ΔZ ⇒ add source I·ΔZ (others killed)", "Linear"]]),
    quiz(("V<sub>th</sub> = 20 V, R<sub>th</sub> = 5 Ω. Maximum load power?", "<b>20 W</b> — 400/(4 × 5)."),
         ("Open-circuit voltage 12 V, short-circuit current 3 A. R<sub>th</sub>?", "<b>4 Ω</b> — V<sub>oc</sub>/I<sub>sc</sub>."),
         ("12 V with 3 Ω and 6 V with 6 Ω in parallel. Millman voltage?", "<b>10 V</b> — (4 + 1)/(⅓ + ⅙)."),
         ("Tellegen's theorem is valid for …", "<b>Any lumped network</b> — linear or not, active or passive."))
)

# 6 -------------------------------------------------------------------------------------------
sec("first-order", "First-order transients (RC and RL)", "2–4 Qs",
    "What happens just after a switch operates, and how long it takes to settle.",
    grid(F("Continuity", "i<sub>L</sub>(0⁺) = i<sub>L</sub>(0⁻) &nbsp;·&nbsp; v<sub>C</sub>(0⁺) = v<sub>C</sub>(0⁻)"),
         F("Time constants", "τ = R<sub>th</sub>C &nbsp;·&nbsp; τ = L / R<sub>th</sub>"),
         F("RC charging", "v<sub>C</sub> = V(1 − e<sup>−t/τ</sup>), i = (V/R)e<sup>−t/τ</sup>"),
         F("RC discharging", "v<sub>C</sub> = V<sub>0</sub>e<sup>−t/τ</sup>"),
         F("RL energising", "i = (V/R)(1 − e<sup>−t/τ</sup>), v<sub>L</sub> = Ve<sup>−t/τ</sup>"),
         F("Any first-order quantity", "x(t) = x(∞) + [x(0⁺) − x(∞)] e<sup>−t/τ</sup>")),
    fig(svg_rc(), "After one τ: 63.2 % of the change is done. After 5τ the transient is practically over."),
    table(["Time", "1τ", "2τ", "3τ", "4τ", "5τ"],
          [["Rising (% of final)", "63.2", "86.5", "95.0", "98.2", "99.3"],
           ["Decaying (% of initial)", "36.8", "13.5", "5.0", "1.8", "0.7"]]),
    table(["Element", "t = 0⁺, no stored energy", "t = 0⁺, stored energy", "t = ∞ (DC)"],
          [["Inductor", "Open circuit", "Current source I<sub>0</sub>", "Short circuit"],
           ["Capacitor", "Short circuit", "Voltage source V<sub>0</sub>", "Open circuit"]]),
    steps("How to solve: the three-number method", [
        "Find x(0⁺) — draw the circuit with L open / C short (if no stored energy).",
        "Find x(∞) — redraw with L short / C open.",
        "Find τ = R<sub>th</sub>C or L/R<sub>th</sub> (R seen by the L or C with sources killed).",
        "Write x(t) = x(∞) + [x(0⁺) − x(∞)]e<sup>−t/τ</sup>."]),
    star(f"Unit step response of series RL: {hl('i(t) = (1/R)(1 − e<sup>−Rt/L</sup>)')}. Time constants RC and L/R appear almost every year."),
    pts("RL switched on: v<sub>L</sub>(0⁺) = V (full supply) and initial di/dt = V/L.",
        "RC charging current is maximum (V/R) at t = 0.",
        "The initial slope, if continued, reaches the final value in exactly one τ.",
        "Half-life: t<sub>½</sub> = 0.693τ."),
    trap("Breaking an inductive circuit suddenly makes L di/dt very large → sparking. A freewheeling diode or discharge resistor gives the current a path."),
    quiz(("R = 1 MΩ, C = 1 μF. Time constant?", "<b>1 s</b>."),
         ("Coil 10 Ω, 1 H switched onto 100 V. Initial rate of rise of current?", "<b>100 A/s</b> — at t = 0, i = 0 so V = L di/dt."),
         ("12 V feeds 4 Ω in series with (2 Ω ∥ L), L de-energised. Battery current at 0⁺ and ∞?", "<b>2 A and 3 A</b> — L open: 12/6; L short: 12/4."),
         ("Doubling R in an RC circuit makes charging …", "<b>Twice as slow</b> — τ doubles."))
)

# 7 -------------------------------------------------------------------------------------------
sec("second-order", "Second-order RLC transients", "1–2 Qs",
    "With both L and C, energy swings between them; R decides whether it rings or settles.",
    grid(F("Series RLC characteristic eq.", "s<sup>2</sup> + (R/L)s + 1/(LC) = 0"),
         F("Damping factor (series)", "α = R / 2L"),
         F("Natural frequency", "ω<sub>0</sub> = 1/√(LC)"),
         F("Damping ratio (series)", "ζ = (R/2)√(C/L)"),
         F("Damped frequency", "ω<sub>d</sub> = √(ω<sub>0</sub><sup>2</sup> − α<sup>2</sup>)"),
         F("Critical R (series)", "R<sub>cr</sub> = 2√(L/C)")),
    table(["Case", "Condition", "Roots", "Response"],
          [["Overdamped", "ζ &gt; 1 · R &gt; 2√(L/C)", "Real, unequal", "Slow, no oscillation"],
           ["Critically damped", "ζ = 1 · R = 2√(L/C)", "Real, equal", "Fastest without overshoot"],
           ["Underdamped", "ζ &lt; 1 · R &lt; 2√(L/C)", "Complex −α ± jω<sub>d</sub>", "Decaying oscillation"],
           ["Undamped", "R = 0", "± jω<sub>0</sub>", "Sustained oscillation"]]),
    star(f"Critical resistance {hl('2√(L/C)')} (series). For <b>parallel</b> RLC it reverses: α = 1/2RC, critical R = ½√(L/C), and a <b>larger R means less damping</b>."),
    pts("Initial derivatives: di<sub>L</sub>/dt(0⁺) = v<sub>L</sub>(0⁺)/L · dv<sub>C</sub>/dt(0⁺) = i<sub>C</sub>(0⁺)/C.",
        "Order of a circuit = number of independent energy-storing elements."),
    quiz(("R = 4 Ω, L = 1 H, C = 0.25 F in series. Response?", "<b>Critically damped</b> — 2√(L/C) = 2√4 = 4 Ω = R."),
         ("s² + 2s + 10 = 0 represents …", "<b>Underdamped</b> — roots −1 ± j3."),
         ("L = 1 H, C = 1 μF. Critical R of a series RLC?", "<b>2000 Ω</b> — 2√(10⁶)."))
)

# 8 -------------------------------------------------------------------------------------------
sec("sinusoids", "Sinusoids, RMS and phasors", "2–3 Qs",
    "rms, average, form factor and peak factor — the single most-asked table of AC.",
    grid(F("Sinusoid", "v = V<sub>m</sub> sin(ωt + φ)"),
         F("Frequency", "f = 1/T · ω = 2πf"),
         F("Alternator", "f = PN / 120"),
         F("India", "50 Hz → T = 20 ms, ω = 314 rad/s")),
    table(["Waveform", "Average", "RMS", "Form factor", "Peak factor"],
          [["Sine (half-cycle avg)", "2V<sub>m</sub>/π = 0.637V<sub>m</sub>", "V<sub>m</sub>/√2 = 0.707V<sub>m</sub>", "<b>1.11</b>", "<b>1.414</b>"],
           ["Full-wave rectified", "2V<sub>m</sub>/π", "V<sub>m</sub>/√2", "1.11", "1.414"],
           ["Half-wave rectified", "V<sub>m</sub>/π = 0.318V<sub>m</sub>", "V<sub>m</sub>/2", "<b>1.57</b>", "<b>2</b>"],
           ["Square", "V<sub>m</sub>", "V<sub>m</sub>", "1", "1"],
           ["Triangular / sawtooth", "V<sub>m</sub>/2", "V<sub>m</sub>/√3", "1.155", "1.732"]]),
    grid(F("Form factor", "RMS / Average"), F("Peak (crest) factor", "Peak / RMS")),
    star(f"Memorise {hl('sine: 1.11 and 1.414')} and {hl('half-wave: 1.57 and 2')}."),
    pts("RMS = the DC value giving the same heat in the same R. Meters read RMS; 230 V supply → peak 325 V.",
        "Average of a full symmetrical cycle is zero, so AC average is taken over a half cycle.",
        "DC plus harmonics: V<sub>rms</sub> = √(V<sub>0</sub><sup>2</sup> + V<sub>1</sub><sup>2</sup> + V<sub>2</sub><sup>2</sup> + …) (RMS values of each)."),
    trap("Before comparing phases write both as <b>sine with positive amplitude</b>: cos θ = sin(θ + 90°), −sin θ = sin(θ + 180°)."),
    h("Phasors and complex numbers"),
    pts("Phasors rotate anticlockwise; one drawn anticlockwise from another <b>leads</b> it.",
        "Add/subtract in rectangular form (a + jb); multiply/divide in polar form (|A|∠θ).",
        "j = 1∠90°, j² = −1, 1/j = −j, j³ = −j."),
    quiz(("RMS value of v = 6 + 8√2 sin ωt?", "<b>10 V</b> — √(6² + 8²)."),
         ("Period of x(t) = sin 50πt?", "<b>1/25 s</b> — ω = 50π → f = 25 Hz."),
         ("v<sub>1</sub> = 10 sin(ωt + 30°), v<sub>2</sub> = 10 cos ωt. Which leads?", "<b>v<sub>2</sub> leads v<sub>1</sub> by 60°</b> — cos ωt = sin(ωt + 90°)."),
         ("A 6-pole alternator at 1000 rpm generates …", "<b>50 Hz</b> — 6 × 1000/120."))
)

# 9 -------------------------------------------------------------------------------------------
sec("ac-circuits", "Sinusoidal steady state: R, L, C on AC", "3–5 Qs",
    "Reactance, impedance, series and parallel AC circuits.",
    table(["Element", "Impedance", "Current vs voltage", "Power factor", "Average power"],
          [["R", "R", "In phase", "1", "VI"],
           ["L", "jωL = jX<sub>L</sub>", "<b>Lags 90°</b>", "0 lagging", "0"],
           ["C", "−jX<sub>C</sub> = 1/jωC", "<b>Leads 90°</b>", "0 leading", "0"]]),
    star(f"Memory aid {hl('CIVIL')}: in a <b>C</b>apacitor <b>I</b> leads <b>V</b>; <b>V</b> leads <b>I</b> in an inductor (<b>L</b>)."),
    grid(F("Reactances", "X<sub>L</sub> = 2πfL (∝ f) · X<sub>C</sub> = 1/2πfC (∝ 1/f)"),
         F("Series RLC", "Z = R + j(X<sub>L</sub> − X<sub>C</sub>)"),
         F("Magnitude & angle", "|Z| = √(R<sup>2</sup> + X<sup>2</sup>) · φ = tan<sup>−1</sup>(X/R)"),
         F("Power factor", "cos φ = R / |Z|"),
         F("Admittance", "Y = 1/Z = G + jB"),
         F("For Z = R + jX", "G = R/(R<sup>2</sup> + X<sup>2</sup>) · B = −X/(R<sup>2</sup> + X<sup>2</sup>)")),
    pts("DC (f = 0): X<sub>L</sub> = 0 (short), X<sub>C</sub> = ∞ (open). Very high f: L open, C short. Doubling f doubles X<sub>L</sub>, halves X<sub>C</sub>.",
        "X<sub>L</sub> &gt; X<sub>C</sub> → inductive (lagging); X<sub>C</sub> &gt; X<sub>L</sub> → capacitive (leading)."),
    trap(f"Series voltages add as {hl('phasors')}: V = √(V<sub>R</sub><sup>2</sup> + (V<sub>L</sub> − V<sub>C</sub>)<sup>2</sup>). Parallel branch currents too: I = √(I<sub>R</sub><sup>2</sup> + (I<sub>C</sub> − I<sub>L</sub>)<sup>2</sup>). Never add them arithmetically."),
    steps("How to solve: identify the element from v(t) and i(t)", [
        "Write both as sines (or both as cosines) with positive amplitudes.",
        "i leads by 90° → capacitor; i lags by 90° → inductor; in phase → resistor.",
        "|Z| = V<sub>m</sub>/I<sub>m</sub>; then L = |Z|/ω or C = 1/(ω|Z|)."]),
    quiz(("V<sub>R</sub> = 40, V<sub>L</sub> = 80, V<sub>C</sub> = 50 V in series. Supply voltage?", "<b>50 V</b> — √(40² + 30²)."),
         ("R branch 8 A and L branch 6 A in parallel. Line current?", "<b>10 A</b> — √(64 + 36)."),
         ("v = 10 sin t, i = 10 cos t. Element?", "<b>Capacitor</b> (1 F) — i leads by 90°, |Z| = 1 Ω = 1/ωC."),
         ("Z<sub>s</sub> = 6 + j8 Ω; best pure-resistor load?", "<b>10 Ω</b> — R<sub>L</sub> = |Z<sub>s</sub>|."))
)

# 10 ------------------------------------------------------------------------------------------
sec("ac-power", "AC power and power factor", "3–5 Qs",
    "Real, reactive, apparent and complex power; why and how pf is improved.",
    grid(F("Real power", "P = VI cos φ = I<sup>2</sup>R (W)"),
         F("From peaks", "P = (V<sub>m</sub>I<sub>m</sub>/2) cos(θ<sub>v</sub> − θ<sub>i</sub>)"),
         F("Reactive power", "Q = VI sin φ = I<sup>2</sup>X (VAR)"),
         F("Apparent power", "S = VI = √(P<sup>2</sup> + Q<sup>2</sup>) (VA)"),
         F("Complex power", "S = VI* = P + jQ"),
         F("Power factor", "cos φ = P / S = R / |Z|")),
    fig(svg_pt(), "The power triangle. Inductive loads absorb VAR (Q &gt; 0); capacitors supply VAR (Q &lt; 0)."),
    pts(f"Instantaneous power pulsates at {hl('twice the supply frequency')}.",
        "Only resistance consumes average power; pure L or C → P = 0.",
        "A wattmeter reads VI cos φ (real power); an energy meter reads kWh."),
    star("“Purely resistive load 5 W — apparent power?” → <b>5 VA</b>. “400 VA at pf 0.5 — real power?” → <b>200 W</b>."),
    h("Low power factor and its correction"),
    table(["Effect of low pf (same P and V)", "Why"],
          [["Larger current", "I = P / (V cos φ)"], ["More copper loss", "I²R ∝ 1/cos²φ"],
           ["Poor voltage regulation", "More line drop"], ["Bigger kVA rating of machines", "S = P / cos φ"]]),
    grid(F("Capacitor kVAR needed", "Q<sub>C</sub> = P(tan φ<sub>1</sub> − tan φ<sub>2</sub>)"),
         F("Capacitance (1-phase)", "C = P(tan φ<sub>1</sub> − tan φ<sub>2</sub>) / (ωV<sup>2</sup>)")),
    pts(f"Most common method: {hl('static capacitors in parallel (shunt)')}. Also an <b>over-excited</b> synchronous motor (synchronous condenser) or a phase advancer.",
        "Causes of low pf: lightly loaded induction motors, transformers at no load, arc/induction furnaces, chokes."),
    quiz(("v = 100 sin(ωt + 40°), i = 20 sin(ωt + 70°). Average power?", "<b>500√3 ≈ 866 W</b> — (100 × 20/2) cos 30°."),
         ("A 10 kVA load at 0.8 pf lagging. Reactive power?", "<b>6 kVAR</b> — S sin φ = 10 × 0.6."),
         ("P = 3 kW, Q = 4 kVAR. kVA and pf?", "<b>5 kVA, 0.6</b>."),
         ("A synchronous motor used for pf correction runs …", "<b>Over-excited</b> (leading pf)."))
)

# 11 ------------------------------------------------------------------------------------------
sec("resonance", "Resonance", "2–4 Qs",
    "When X<sub>L</sub> cancels X<sub>C</sub>: maximum or minimum current, Q-factor and bandwidth.".replace("<sub>", "").replace("</sub>", ""),
    grid(F("Resonant frequency", "f<sub>0</sub> = 1 / (2π√(LC))"),
         F("Q (series)", "Q = ω<sub>0</sub>L/R = 1/(ω<sub>0</sub>CR) = (1/R)√(L/C)"),
         F("Voltage magnification", "V<sub>L</sub> = V<sub>C</sub> = Q·V"),
         F("Bandwidth", "BW = f<sub>2</sub> − f<sub>1</sub> = f<sub>0</sub>/Q = R/(2πL) Hz"),
         F("Geometric mean", "f<sub>0</sub> = √(f<sub>1</sub>f<sub>2</sub>)"),
         F("Tank dynamic impedance", "Z<sub>D</sub> = L / (CR)")),
    fig(svg_res(), "Series resonance: current peaks at f₀; the half-power points f₁, f₂ (0.707 I₀) set the bandwidth."),
    star(f"{hl('BW = f<sub>0</sub>/Q')} and {hl('V<sub>C</sub> = QV')} are the two most-asked resonance formulas. Higher Q → sharper peak → narrower BW → better selectivity."),
    table(["Quantity", "Series RLC", "Parallel (tank)"],
          [["Impedance at f<sub>0</sub>", "Minimum = R", "Maximum (R ideal, L/CR tank)"],
           ["Current at f<sub>0</sub>", "Maximum", "Minimum"],
           ["Magnification", "Voltage (QV)", "Current (QI)"],
           ["Q", "ω<sub>0</sub>L/R", "R/ω<sub>0</sub>L (ideal R ∥ L ∥ C)"],
           ["Below f<sub>0</sub>", "Capacitive", "Inductive"],
           ["Name", "<b>Acceptor</b>", "<b>Rejector</b>"]]),
    pts("At resonance pf = 1 and V, I are in phase; V<sub>L</sub> and V<sub>C</sub> cancel each other.",
        "Practical tank (coil R–L ∥ C): f<sub>0</sub> = (1/2π)√(1/LC − R<sup>2</sup>/L<sup>2</sup>) — slightly <b>lower</b> than 1/2π√LC.",
        "Ideal parallel RLC bandwidth = 1/(2πRC) Hz."),
    quiz(("R = 10 Ω, L = 0.1 H, C = 10 μF, V = 100 V. V<sub>C</sub> at resonance?", "<b>1000 V</b> — ω<sub>0</sub> = 1000, Q = 100/10 = 10, V<sub>C</sub> = QV."),
         ("f<sub>0</sub> = 1 kHz and Q = 50. Bandwidth?", "<b>20 Hz</b>."),
         ("If both L and C are doubled, f<sub>0</sub> …", "<b>Halves</b> — f<sub>0</sub> ∝ 1/√(LC) = 1/√4."),
         ("If R in a series RLC increases, the bandwidth …", "<b>Increases</b> — BW = R/2πL."))
)

# 12 ------------------------------------------------------------------------------------------
sec("coupled", "Magnetically coupled circuits", "1–2 Qs",
    "Mutual inductance, coefficient of coupling, the dot rule and coupled coils.",
    grid(F("Coefficient of coupling", "M = k√(L<sub>1</sub>L<sub>2</sub>), 0 ≤ k ≤ 1"),
         F("Common core", "M = μ<sub>0</sub>μ<sub>r</sub>N<sub>1</sub>N<sub>2</sub>A / l"),
         F("Series aiding", "L = L<sub>1</sub> + L<sub>2</sub> + 2M"),
         F("Series opposing", "L = L<sub>1</sub> + L<sub>2</sub> − 2M"),
         F("Measuring M", "M = (L<sub>aiding</sub> − L<sub>opposing</sub>) / 4"),
         F("Parallel aiding / opposing", "(L<sub>1</sub>L<sub>2</sub> − M<sup>2</sup>) / (L<sub>1</sub> + L<sub>2</sub> ∓ 2M)"),
         F("Energy", "W = ½L<sub>1</sub>i<sub>1</sub><sup>2</sup> + ½L<sub>2</sub>i<sub>2</sub><sup>2</sup> ± M i<sub>1</sub>i<sub>2</sub>"),
         F("Ideal transformer", "V<sub>1</sub>/V<sub>2</sub> = n · I<sub>1</sub>/I<sub>2</sub> = 1/n · Z<sub>in</sub> = n<sup>2</sup>Z<sub>L</sub>")),
    key(f"Dot rule: both currents entering (or both leaving) the dotted ends → fluxes aid → {hl('+M')}; otherwise −M."),
    star("M = (L<sub>a</sub> − L<sub>o</sub>)/4 is the lab method and a favourite numerical; series aiding L<sub>1</sub> + L<sub>2</sub> + 2M is a repeat question."),
    pts("k = 1: tight (perfect) coupling, as in an ideal transformer; small k: loose coupling.", "M ∝ N<sub>1</sub>N<sub>2</sub> — doubling both turns makes M four times."),
    quiz(("Series aiding 1.2 H, series opposing 0.4 H. M?", "<b>0.2 H</b> — (1.2 − 0.4)/4."),
         ("L<sub>1</sub> = 4 mH, L<sub>2</sub> = 9 mH, k = 1. M?", "<b>6 mH</b> — √36."),
         ("Ideal 5:1 step-down transformer with 4 Ω load. Primary sees?", "<b>100 Ω</b> — n²R = 25 × 4."))
)

# 13 ------------------------------------------------------------------------------------------
sec("three-phase", "Three-phase circuits", "2–4 Qs",
    "Star and delta, three-phase power, and the two-wattmeter method.",
    pts("Three equal voltages 120° apart; phase sequence RYB. Swapping any two lines reverses the sequence (and motor direction).",
        f"Balanced load: total instantaneous power is {hl('constant')} — smooth torque. Needs less copper than single phase for the same power."),
    table(["", "Star (Y)", "Delta (Δ)"],
          [["Voltage", "V<sub>L</sub> = √3 V<sub>ph</sub>", "V<sub>L</sub> = V<sub>ph</sub>"],
           ["Current", "I<sub>L</sub> = I<sub>ph</sub>", "I<sub>L</sub> = √3 I<sub>ph</sub>"],
           ["30° shift", "V<sub>L</sub> leads V<sub>ph</sub> by 30°", "I<sub>L</sub> lags I<sub>ph</sub> by 30°"],
           ["Neutral (balanced)", "Neutral current = 0", "No neutral"]]),
    grid(F("Power", "P = √3 V<sub>L</sub>I<sub>L</sub> cos φ"),
         F("Reactive / apparent", "Q = √3 V<sub>L</sub>I<sub>L</sub> sin φ · S = √3 V<sub>L</sub>I<sub>L</sub>")),
    trap("√3 goes with <b>line</b> values, 3 with <b>phase</b> values. φ is the <b>load (phase) angle</b> — between phase voltage and phase current."),
    table(["Same impedances, same supply", "Result"],
          [["Delta vs star", "P<sub>Δ</sub> = 3P<sub>Y</sub> (line current also 3 times)"],
           ["One phase of 3-wire star opens", "Power → ½"], ["One phase of delta opens", "Power → ⅔"]]),
    h("Two-wattmeter method"),
    grid(F("Total power", "P = W<sub>1</sub> + W<sub>2</sub>"),
         F("Power factor angle", "tan φ = √3 (W<sub>1</sub> − W<sub>2</sub>) / (W<sub>1</sub> + W<sub>2</sub>)"),
         F("Readings", "W<sub>1</sub> = V<sub>L</sub>I<sub>L</sub>cos(30° − φ) · W<sub>2</sub> = V<sub>L</sub>I<sub>L</sub>cos(30° + φ)")),
    table(["Power factor", "Wattmeter readings"],
          [["1 (φ = 0°)", "W<sub>1</sub> = W<sub>2</sub>"], ["0.5 (φ = 60°)", "One reads <b>zero</b>"],
           ["Below 0.5", "One reads <b>negative</b> (reverse its current coil, subtract)"], ["0 (φ = 90°)", "W<sub>1</sub> = −W<sub>2</sub>, total zero"]]),
    star("Line/phase relations and the VA rating √3V<sub>L</sub>I<sub>L</sub> are asked every year, along with the star : delta power ratio 1 : 3."),
    quiz(("W<sub>1</sub> = 10 kW, W<sub>2</sub> = −2 kW. Total power?", "<b>8 kW</b> — algebraic sum."),
         ("One wattmeter reads zero. Power factor?", "<b>0.5</b> (φ = 60°)."),
         ("Delta load 3 + j4 Ω per phase on 120 V. Line current?", "<b>41.6 A</b> — I<sub>ph</sub> = 120/5 = 24 A, × √3."),
         ("415 V line, balanced star. Phase voltage?", "<b>240 V</b> — 415/√3."))
)

# 14 ------------------------------------------------------------------------------------------
sec("two-port", "Two-port networks", "1–2 Qs",
    "Four parameters describe a box with an input pair and an output pair.",
    table(["Set", "Equations", "Found with"],
          [["Z (open-circuit impedance)", "V<sub>1</sub> = z<sub>11</sub>I<sub>1</sub> + z<sub>12</sub>I<sub>2</sub>; V<sub>2</sub> = z<sub>21</sub>I<sub>1</sub> + z<sub>22</sub>I<sub>2</sub>", "Ports opened"],
           ["Y (short-circuit admittance)", "I<sub>1</sub> = y<sub>11</sub>V<sub>1</sub> + y<sub>12</sub>V<sub>2</sub>; I<sub>2</sub> = y<sub>21</sub>V<sub>1</sub> + y<sub>22</sub>V<sub>2</sub>", "Ports shorted"],
           ["h (hybrid)", "V<sub>1</sub> = h<sub>11</sub>I<sub>1</sub> + h<sub>12</sub>V<sub>2</sub>; I<sub>2</sub> = h<sub>21</sub>I<sub>1</sub> + h<sub>22</sub>V<sub>2</sub>", "h<sub>11</sub>, h<sub>21</sub>: output shorted; h<sub>12</sub>, h<sub>22</sub>: input open"],
           ["ABCD (transmission)", "V<sub>1</sub> = AV<sub>2</sub> − BI<sub>2</sub>; I<sub>1</sub> = CV<sub>2</sub> − DI<sub>2</sub>", "A, C: output open; B, D: output shorted"]]),
    table(["Set", "Reciprocal if", "Symmetrical if"],
          [["Z", "z<sub>12</sub> = z<sub>21</sub>", "z<sub>11</sub> = z<sub>22</sub>"],
           ["Y", "y<sub>12</sub> = y<sub>21</sub>", "y<sub>11</sub> = y<sub>22</sub>"],
           ["h", "h<sub>12</sub> = −h<sub>21</sub>", "Δh = h<sub>11</sub>h<sub>22</sub> − h<sub>12</sub>h<sub>21</sub> = 1"],
           ["ABCD", "AD − BC = 1", "A = D"]]),
    star(f"This {hl('reciprocity / symmetry table')} is the most-asked part. Any R, L, C, transformer network (no dependent source) is reciprocal."),
    table(["Interconnection", "Parameters that combine"],
          [["Series–series", "Z add"], ["Parallel–parallel", "Y add"], ["Series–parallel", "h add"], ["Cascade", "ABCD <b>multiply</b>"]]),
    pts("T network (Z<sub>a</sub>, Z<sub>b</sub> series, Z<sub>c</sub> shunt): z<sub>11</sub> = Z<sub>a</sub> + Z<sub>c</sub>, z<sub>22</sub> = Z<sub>b</sub> + Z<sub>c</sub>, z<sub>12</sub> = z<sub>21</sub> = Z<sub>c</sub>.",
        "Series impedance Z: ABCD = [1 Z; 0 1]. Shunt admittance Y: [1 0; Y 1].",
        "h-parameters model transistors; B is in ohms, C in siemens, A and D have no unit."),
    quiz(("y<sub>11</sub> = y<sub>22</sub> = 4 S, y<sub>12</sub> = y<sub>21</sub> = −3 S. The network is …", "<b>Reciprocal and symmetrical.</b>"),
         ("Parameters used for cascaded two-ports?", "<b>ABCD</b> — the matrices multiply."),
         ("h<sub>21</sub> is measured with …", "<b>Output short-circuited</b> (V<sub>2</sub> = 0)."))
)

# 15 ------------------------------------------------------------------------------------------
sec("graph-filters", "Network graph and filters", "0–2 Qs",
    "Counting twigs and links, and the basic frequency-selective filters.",
    table(["Term", "Meaning", "Count"],
          [["Tree", "Connects all nodes, no closed loop", "—"], ["Twigs", "Branches of the tree", "<b>n − 1</b>"],
           ["Links (chords)", "Branches not in the tree", "<b>b − n + 1</b>"], ["Trees of a complete graph", "—", "n<sup>n−2</sup>"]]),
    pts("Fundamental loops = links; fundamental cut-sets = twigs.",
        "Complete incidence matrix: n × b, each column has one +1 and one −1, rank n − 1. Reduced: (n − 1) × b.",
        "Tie-set matrix (b − n + 1) × b gives KVL; cut-set matrix (n − 1) × b gives KCL."),
    h("Filters"),
    grid(F("RC filter cut-off", "f<sub>c</sub> = 1/(2πRC)"),
         F("RL filter cut-off", "f<sub>c</sub> = R/(2πL)"),
         F("Constant-k low-pass", "f<sub>c</sub> = 1/(π√(LC))"),
         F("Constant-k high-pass", "f<sub>c</sub> = 1/(4π√(LC))"),
         F("Design impedance", "R<sub>0</sub> = √(L/C)")),
    pts("At cut-off the output is 0.707 of maximum (−3 dB, half power).",
        "RC with output across C → low-pass; across R → high-pass.",
        f"A {hl('π-filter')} in power supplies is C–L–C (two shunt capacitors, one series inductor)."),
    quiz(("8 branches, 5 nodes. Twigs and links?", "<b>4 twigs, 4 links</b>."),
         ("Number of trees of a complete graph of 4 nodes?", "<b>16</b> — 4²."),
         ("RC filter with R = 1 kΩ, C = 1 μF. Cut-off?", "<b>≈ 159 Hz</b> — 1/(2π × 10⁻³)."))
)

# 16 ------------------------------------------------------------------------------------------
sec("last-day", "Last-day revision: 25 one-liners & exam strategy", "Revise before the exam",
    "Read this the night before. If you know every line below, you are ready for Unit I.",
    pts("KCL → charge · KVL → energy.", "1 kWh = 3.6 MJ · 1 C = 6.24 × 10¹⁸ electrons.",
        "Wire stretched n times → n²R.", "α<sub>t</sub> = α<sub>0</sub>/(1 + α<sub>0</sub>t).",
        "Diode: non-linear, unilateral · filament lamp: non-linear, bilateral.",
        "DC steady state: L short, C open · t = 0⁺ (uncharged): L open, C short.",
        "R<sub>Y</sub> = R<sub>Δ</sub>/3 · bridge balanced when PS = QR.",
        "Nodal n − 1 · mesh b − n + 1 · nodal works for non-planar too.",
        "Kill sources: V → short, I → open; dependent sources stay.",
        "Superposition not valid for power.", "MPT: R<sub>L</sub> = R<sub>th</sub>, P<sub>max</sub> = V²/4R, η = 50 %; AC Z<sub>L</sub> = Z<sub>th</sub>*.",
        "Tellegen: any lumped network.", "τ = RC, L/R · 63.2 % at 1τ · 99.3 % at 5τ.",
        "Series RLC critical R = 2√(L/C) · ζ = (R/2)√(C/L).",
        "Sine: FF 1.11, PF 1.414 · half-wave: 1.57, 2.", "f = PN/120 · ω = 2πf.",
        "CIVIL: C — I leads V; L — V leads I.", "P = VI cos φ · S² = P² + Q² · S = VI*.",
        "pf correction: shunt capacitors / over-excited synchronous motor.",
        "f<sub>0</sub> = 1/2π√LC · Q = ω<sub>0</sub>L/R · V<sub>C</sub> = QV · BW = f<sub>0</sub>/Q.",
        "Series = acceptor (Z min) · parallel = rejector (Z max = L/CR).",
        "M = k√(L<sub>1</sub>L<sub>2</sub>) · series aiding L<sub>1</sub> + L<sub>2</sub> + 2M · M = (L<sub>a</sub> − L<sub>o</sub>)/4.",
        "Star V<sub>L</sub> = √3V<sub>ph</sub> · delta I<sub>L</sub> = √3I<sub>ph</sub> · P = √3V<sub>L</sub>I<sub>L</sub>cos φ · P<sub>Δ</sub> = 3P<sub>Y</sub>.",
        "Two-wattmeter: one zero → pf 0.5; one negative → pf &lt; 0.5.",
        "Reciprocal: z<sub>12</sub> = z<sub>21</sub>, h<sub>12</sub> = −h<sub>21</sub>, AD − BC = 1 · cascade → ABCD multiply."),
    steps("Exam-hall strategy for the circuits questions", [
        "There is <b>no calculator</b> — numbers are chosen to work out quickly. If your working gets messy, re-check the formula.",
        "Spend about <b>45 seconds</b> per question; mark long numericals and return to them.",
        "Check units in the options — TNPSC often pairs a correct number with a wrong unit.",
        "Eliminate options with limiting cases: R → 0, R → ∞, f → 0, f → ∞.",
        "There is <b>no negative marking</b>: never leave a question blank, and avoid option (E) “Answer not known” unless you truly cannot eliminate anything."]),
    tip("Now test yourself: take the <b>Electrical Circuits – Test 1</b> on the Tests tab and re-read the topics of any question you miss.")
)

note = {
    "slug": "circuits",
    "subject": "Electrical Circuits",
    "intro": "Unit I of TNPSC AE Paper I in one crisp page: every formula boxed, the most-asked facts starred, "
             "a solving method for each problem type, common traps, and a quick check after every topic.",
    "examQs": "25",
    "legend": True,
    "sections": S,
}
out = os.path.join(os.path.dirname(__file__), "..", "data", "notes", "circuits.js")
with open(out, "w", encoding="utf-8") as f:
    f.write("// Quick revision notes: Electrical Circuits. Generated by tools/gen-notes-circuits.py — edit that file, not this one.\n")
    f.write('(window.NOTE_DATA = window.NOTE_DATA || {})["circuits"] = ' + json.dumps(note, ensure_ascii=False, indent=1) + ";\n")
print(len(S), "sections,", sum(s["html"].count('class="formula"') for s in S), "formulas,",
      sum(s["html"].count("<details") for s in S), "quiz questions")
