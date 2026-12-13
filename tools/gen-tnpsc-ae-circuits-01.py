# Generates data/tnpsc-ae-circuits-01.js: Electrical Circuits – Test 1 (TNPSC AE / TNEB pattern).
# About half the questions are diagram questions (find R_eq, a voltage, a current, a Thevenin equivalent, ...).
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
import json, random, re, html, sys, os, importlib.util
from collections import Counter

SECTIONS = []
def section(name): SECTIONS.append((name, []))
def Q(q, c, w1, w2, w3, e, fig=None): SECTIONS[-1][1].append((q, [c, w1, w2, w3], e, fig))

AR = ["Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false", "(A) is false but (R) is true"]
def ARQ(a, r, correct, e):
    opts = AR[:]; c = opts.pop(correct)
    Q(f"Assertion (A): {a}\nReason (R): {r}", c, *opts, e)

# ============================================================ Electrical Circuits (100)
section("Electrical Circuits")
# ---- basics
Q("A copper wire is stretched so that its length becomes double, its volume remaining the same. Its resistance becomes",
  "Four times", "Two times", "Half", "Unchanged",
  "Volume constant: l → 2l, so A → A/2. R = ρl/A → ρ(2l)/(A/2) = ==4R==.\n• Stretched n times in length → n^{2}R.\n• Resistance of metals rises with temperature (positive α); carbon and semiconductors have negative α.")
Q("The internal resistances of an ideal voltage source and an ideal current source are respectively",
  "Zero and infinite", "Infinite and zero", "Zero and zero", "Infinite and infinite",
  "Ideal voltage source: terminal voltage independent of current → ==r = 0==. Ideal current source: current independent of load → ==r = ∞==.\n• Practical voltage source: E in series with small r; terminal voltage V = E − Ir.")
Q("Which of the following is a unilateral element?",
  "Diode", "Resistor", "Inductor", "Capacitor",
  "Unilateral: V–I behaviour depends on the direction of current → ==diode==, transistor. R, L, C are bilateral.\n• Linear: V–I graph a straight line through the origin. Active: can supply energy (sources); passive: R, L, C.")
Q("The hot resistance of a 60 W, 230 V lamp is about",
  "882 Ω", "3.83 Ω", "230 Ω", "13.8 kΩ",
  "R = V^{2}/P = 230^{2}/60 = 52 900/60 ≈ ==882 Ω==. The cold resistance of a filament is much lower.")
Q("Two lamps rated 100 W, 230 V and 40 W, 230 V are connected in series across 230 V. Then",
  "The 40 W lamp glows brighter", "The 100 W lamp glows brighter", "Both glow equally", "Neither lamp glows",
  "The 40 W lamp has the larger resistance (R = V^{2}/P). In series the current is the same, so P = I^{2}R is larger in it → ==40 W lamp brighter==.\n• In parallel (same voltage) the 100 W lamp is brighter.")
Q("The energy stored in a 4 H inductor carrying a steady current of 5 A is",
  "50 J", "20 J", "100 J", "10 J",
  "W = ½LI^{2} = 0.5 × 4 × 25 = ==50 J==.\n• Capacitor: W = ½CV^{2}.\n• Inductor current and capacitor voltage cannot change instantly.")
Q("The voltage across a 20 μF capacitor rises uniformly at 50 V/s. The current through it is",
  "1 mA", "0.4 mA", "2.5 mA", "10 mA",
  "i = C dv/dt = 20 × 10^{−6} × 50 = ==1 mA==.\n• Under steady DC, dv/dt = 0 → i = 0 (capacitor acts as an open circuit).")
Q("Find the equivalent resistance between terminals A and B of the network shown.",
  "10 Ω", "22 Ω", "6 Ω", "8 Ω",
  "6 Ω ∥ 12 Ω = 72/18 = 4 Ω. This is in series with 4 Ω and 2 Ω: R_{AB} = 4 + 4 + 2 = ==10 Ω==.\n• Two resistors in parallel: R = R_{1}R_{2}/(R_{1} + R_{2}).", fig="req1")
Q("In the circuit shown, the current I through the 6 Ω resistor is",
  "1 A", "2 A", "3 A", "0.5 A",
  "3 ∥ 6 = 2 Ω. Total R = 2 + 2 + 4 = 8 Ω → source current = 24/8 = 3 A.\nVoltage across the parallel pair = 3 × 2 = 6 V → I = 6/6 = ==1 A== (the 3 Ω takes 2 A).", fig="sp_current")
Q("The equivalent resistance R_{AB} of the ladder network shown is",
  "8 Ω", "26 Ω", "6 Ω", "10 Ω",
  "Start from the far end: 4 Ω + 8 Ω = 12 Ω, in parallel with 12 Ω → 6 Ω. Add the 2 Ω: R_{AB} = ==8 Ω==.\nTip: Always reduce a ladder from the end farthest from the terminals.", fig="ladder")
Q("In the circuit shown, the voltage V_{x} across the lower 3 Ω resistor is",
  "9 V", "18 V", "12 V", "6 V",
  "(3 + 3) ∥ 6 = 3 Ω → total 2 + 3 = 5 Ω → I = 30/5 = 6 A.\nVoltage across the parallel part = 6 × 3 = 18 V. The 3 Ω + 3 Ω branch carries 18/6 = 3 A → V_{x} = 3 × 3 = ==9 V==.", fig="vx")
Q("The equivalent resistance between A and B of the bridge network shown is",
  "3.6 Ω", "5 Ω", "4.5 Ω", "2.4 Ω",
  "Check balance: 2/4 = 3/6 → the bridge is ==balanced==, so the 5 Ω carries no current and can be removed.\nR_{AB} = (2 + 4) ∥ (3 + 6) = 6 ∥ 9 = 54/15 = ==3.6 Ω==.\n• Balance condition (Wheatstone): P/Q = R/S, i.e. product of opposite arms equal.", fig="bridge_bal")
Q("Three 9 Ω resistors are connected in delta as shown. The resistance measured between terminals A and B is",
  "6 Ω", "9 Ω", "3 Ω", "27 Ω",
  "Between A and B: 9 Ω directly, in parallel with the other two in series (18 Ω): 9 × 18/27 = ==6 Ω==.\n• Balanced delta → star: R_{Y} = R_{Δ}/3 = 3 Ω per arm; then R_{AB} = 3 + 3 = 6 Ω (same answer).", fig="delta")
Q("A balanced delta network of 30 Ω per arm is converted to an equivalent star. Each star arm is",
  "10 Ω", "90 Ω", "30 Ω", "15 Ω",
  "Balanced: R_{Y} = R_{Δ}/3 = ==10 Ω==; R_{Δ} = 3R_{Y}.\n• Unbalanced Δ→Y: R_{a} = R_{ab}R_{ca}/(R_{ab} + R_{bc} + R_{ca}).\n• Y→Δ: R_{ab} = R_{a} + R_{b} + R_{a}R_{b}/R_{c}.")
Q("The equivalent capacitance between A and B of the network shown is",
  "2 μF", "9 μF", "0.92 μF", "6 μF",
  "2 μF ∥ 4 μF = 6 μF (capacitors in parallel add). 6 μF in series with 3 μF: 6 × 3/9 = ==2 μF==.\n• Capacitors combine opposite to resistors: series → 1/C = Σ1/C_{i}; parallel → C = ΣC_{i}.", fig="cap_net")
# ---- Kirchhoff, dividers, sources
Q("Kirchhoff's current law and voltage law are based respectively on the conservation of",
  "Charge and energy", "Energy and charge", "Charge and momentum", "Mass and energy",
  "KCL: charge cannot accumulate at a node → ==conservation of charge==. KVL: net work around a closed loop is zero → ==conservation of energy==.\n• Both apply to linear and non-linear lumped networks.")
Q("Find the current I at the node shown.",
  "6 A", "2 A", "12 A", "4 A",
  "KCL: current entering = current leaving → 5 + 4 = 3 + I → I = ==6 A== (leaving the node).", fig="kcl")
Q("For the loop shown, the voltage V_{x} across the bottom resistor is",
  "8 V", "52 V", "2 V", "22 V",
  "KVL around the loop: source rise = sum of drops → 30 = 12 + 10 + V_{x} → V_{x} = ==8 V==.", fig="kvl")
Q("In the circuit shown, the voltage across the 4 Ω resistor is",
  "8 V", "4 V", "16 V", "18.7 V",
  "The 8 V battery opposes the 20 V battery: I = (20 − 8)/(2 + 4) = 2 A.\nV_{4Ω} = 2 × 4 = ==8 V==.\nTip: Batteries opposing → subtract emfs; aiding → add.", fig="two_batt")
Q("A current of 10 A divides between 3 Ω and 2 Ω resistors as shown. The current I_{2} in the 2 Ω resistor is",
  "6 A", "4 A", "5 A", "10 A",
  "Current division: I_{2} = I × R_{other}/(R_{1} + R_{2}) = 10 × 3/5 = ==6 A== (the smaller resistance takes more current).\n• Voltage division (series): V_{1} = V × R_{1}/(R_{1} + R_{2}).", fig="cdiv2")
Q("Find the potential of point A with respect to ground in the circuit shown.",
  "0 V", "6 V", "4 V", "−2 V",
  "Total voltage = 12 − (−6) = 18 V across 3 kΩ → I = 6 mA.\nV_{A} = 12 − 6 mA × 2 kΩ = 12 − 12 = ==0 V==.", fig="two_supply")
Q("The voltage V_{AB} between points A and B of the bridge shown is",
  "−3 V", "3 V", "0 V", "−5 V",
  "Left divider: V_{A} = 10 × 2/(2 + 2) = 5 V. Right divider: V_{B} = 10 × 4/(1 + 4) = 8 V.\nV_{AB} = V_{A} − V_{B} = 5 − 8 = ==−3 V== (B is at the higher potential).\n• The bridge is balanced only when V_{AB} = 0.", fig="bridge_v")
Q("Using source transformation, the load current I_{L} in the 4 Ω resistor of the circuit shown is",
  "1.5 A", "3 A", "2.25 A", "1 A",
  "3 A ∥ 6 Ω → 18 V in series with 6 Ω. Total series R = 6 + 2 + 4 = 12 Ω → I_{L} = 18/12 = ==1.5 A==.\n• V = IR and I = V/R convert between practical voltage and current sources (same R).", fig="src_tr")
# ---- mesh / nodal / graph
Q("A network has 9 branches and 5 nodes. The number of independent mesh (loop) equations is",
  "5", "4", "9", "14",
  "Mesh equations = b − n + 1 = 9 − 5 + 1 = ==5==. Node equations = n − 1 = 4.\nTip: Choose the method that gives fewer equations.")
Q("For the graph shown, the number of twigs and links respectively are",
  "4 and 4", "5 and 3", "4 and 5", "3 and 5",
  "Nodes n = 5, branches b = 8. Twigs = n − 1 = ==4==; links = b − n + 1 = ==4==.\n• Fundamental loops = links; fundamental cut-sets = twigs.\n• Rank of the incidence matrix = n − 1.", fig="graph")
Q("Nodal analysis can be applied to",
  "Both planar and non-planar networks", "Planar networks only", "Non-planar networks only", "Networks without current sources only",
  "==Nodal analysis works for any network==; mesh analysis needs a planar network.\n• Supernode: a voltage source between two non-reference nodes. Supermesh: a current source common to two meshes.")
Q("In the circuit shown, the current I through the 4 Ω resistor is",
  "1.4 A", "2.5 A", "1 A", "3.5 A",
  "Take the bottom node as reference and call the top node V.\n(V − 10)/2 + V/4 + (V − 4)/2 = 0 → 2V − 20 + V + 2V − 8 = 0 → V = 5.6 V.\nI = 5.6/4 = ==1.4 A==.", fig="twomesh")
Q("Find the node voltage V in the circuit shown.",
  "9.6 V", "12 V", "8 V", "6.4 V",
  "KCL at V (current source feeding in): V/4 + (V − 12)/6 = 2 → 3V + 2V − 24 = 24 → V = ==9.6 V==.", fig="nodal1")
Q("In the circuit shown, the current through the 4 Ω resistor is",
  "4 A", "2 A", "6 A", "3.33 A",
  "The 2 A source is common to both meshes → supermesh: i_{2} − i_{1} = 2.\nKVL around the outer loop: 20 = 2i_{1} + 4i_{2} = 2i_{1} + 4(i_{1} + 2) → i_{1} = 2 A, i_{2} = ==4 A==.", fig="supermesh")
Q("The circuit shown contains a current-controlled voltage source 3I. The current I is",
  "2 A", "3 A", "1 A", "6 A",
  "KVL: 18 = 2I + 4I + 3I = 9I → I = ==2 A==.\n• A dependent source is never 'killed' when finding R_{th}; use a test source instead.", fig="dep")
# ---- theorems
Q("The Thevenin equivalent across terminals a–b of the circuit shown is",
  "12 V in series with 2 Ω", "36 V in series with 9 Ω", "12 V in series with 9 Ω", "24 V in series with 2 Ω",
  "V_{th} = open-circuit voltage across 3 Ω = 36 × 3/(6 + 3) = ==12 V==.\nR_{th}: short the source → 6 ∥ 3 = ==2 Ω==.", fig="th1")
Q("The Thevenin equivalent across terminals a–b of the circuit shown is",
  "24 V in series with 9 Ω", "24 V in series with 6 Ω", "12 V in series with 9 Ω", "36 V in series with 3 Ω",
  "Open circuit: no current in the 3 Ω, so all 4 A flows in 6 Ω → V_{th} = 24 V.\nR_{th}: open the current source → 6 + 3 = ==9 Ω==.\n• Killing sources: voltage source → short, current source → open.", fig="th2")
Q("The Norton current I_{N} through the short circuit in the circuit shown is",
  "2 A", "4 A", "5 A", "0.8 A",
  "With the terminals shorted: 20 ∥ 4 = 3.33 Ω; total = 5 + 3.33 = 8.33 Ω → source current = 2.4 A.\nCurrent division into the 4 Ω branch: I_{N} = 2.4 × 20/(20 + 4) = ==2 A==.\n• R_{N} = R_{th} = (5 ∥ 20) + 4 = 8 Ω; V_{th} = I_{N}R_{N} = 16 V.", fig="norton")
Q("Using superposition, the current I through the middle 4 Ω resistor of the circuit shown is",
  "2.5 A", "0.5 A", "1.5 A", "1 A",
  "12 V alone (current source open): I' = 12/(4 + 4) = 1.5 A.\n2 A alone (voltage source shorted): 2 A splits equally between the two 4 Ω → I'' = 1 A.\nBoth flow downward: I = 1.5 + 1 = ==2.5 A==.\n• Superposition needs a linear network and cannot be used to add powers.", fig="superpos")
Q("The maximum power that can be delivered to the variable load R_{L} in the circuit shown is",
  "160 W", "250 W", "640 W", "80 W",
  "V_{th} = 100 × 40/(10 + 40) = 80 V; R_{th} = (10 ∥ 40) + 2 = 8 + 2 = 10 Ω.\nP_{max} = V_{th}^{2}/(4R_{th}) = 6400/40 = ==160 W== (at R_{L} = 10 Ω).\n• Efficiency at maximum power transfer = 50 %.", fig="mpt")
Q("Using Millman's theorem, the voltage V across the 1 Ω resistor in the circuit shown is",
  "4.5 V", "9 V", "6 V", "3 V",
  "V = ΣE_{k}G_{k}/ΣG_{k} = (12/2 + 6/2 + 0)/(1/2 + 1/2 + 1/1) = 9/2 = ==4.5 V==.", fig="millman")
Q("Norton's theorem replaces a linear active two-terminal network by",
  "A current source in parallel with a resistance", "A voltage source in series with a resistance", "A current source in series with a resistance", "A voltage source in parallel with a resistance",
  "==Norton: I_{N} ∥ R_{N}==; Thevenin: V_{th} in series with R_{th}; R_{N} = R_{th} and V_{th} = I_{N}R_{N}.")
Q("The superposition theorem cannot be used directly to find",
  "Power dissipated in an element", "Current in a branch", "Voltage across an element", "Node voltages",
  "Power ∝ I^{2} is ==non-linear==, so powers due to separate sources cannot be added. Find the total current first, then the power.")
Q("While applying Thevenin's theorem, the independent sources are replaced by",
  "Short circuits for voltage sources and open circuits for current sources", "Open circuits for voltage sources and short circuits for current sources",
  "Short circuits for both", "Open circuits for both",
  "Ideal voltage source (r = 0) → ==short==; ideal current source (r = ∞) → ==open==. Internal resistances stay in the circuit.")
Q("The open-circuit voltage at a pair of terminals is 45 V and the short-circuit current is 3 A. The Thevenin resistance is",
  "15 Ω", "135 Ω", "48 Ω", "0.067 Ω",
  "R_{th} = V_{oc}/I_{sc} = 45/3 = ==15 Ω== (useful when the network has dependent sources).")
Q("The efficiency of power transfer under the maximum power transfer condition in a DC circuit is",
  "50 %", "100 %", "75 %", "25 %",
  "R_{L} = R_{th}: half the power is lost in R_{th} → ==50 %==. Power systems run at high efficiency, not at maximum power transfer.")
Q("An AC source has an internal impedance of (4 + j3) Ω. For maximum power transfer, the load impedance must be",
  "(4 − j3) Ω", "(4 + j3) Ω", "5 Ω", "(−4 + j3) Ω",
  "Complex load: ==Z_{L} = Z_{s}*== (complex conjugate) → reactances cancel. Then P_{max} = |V_{th}|^{2}/(4R_{th}).")
Q("An AC source has an internal impedance of (6 + j8) Ω. If the load is a pure variable resistance, maximum power is delivered when the load is",
  "10 Ω", "6 Ω", "8 Ω", "14 Ω",
  "Pure resistive load: ==R_{L} = |Z_{s}|== = √(6^{2} + 8^{2}) = 10 Ω.")
Q("The reciprocity theorem cannot be applied to networks containing",
  "Dependent sources or unilateral elements such as diodes", "Only resistors", "Resistors and inductors", "Resistors, inductors and capacitors",
  "Reciprocity needs a ==linear, bilateral== network with a single source. Dependent sources and diodes make it non-reciprocal.\n• Tellegen's theorem holds for any lumped network (depends only on topology).")
# ---- transients
Q("The time constant of a series RC circuit with R = 2 kΩ and C = 50 μF is",
  "0.1 s", "1 s", "10 ms", "40 μs",
  "τ = RC = 2000 × 50 × 10^{−6} = ==0.1 s==.\n• RL circuit: τ = L/R.\n• After 1τ: 63.2 % of the change done; after 5τ: about 99.3 % (steady state).")
Q("At the instant of switching (t = 0^{+}), an uncharged capacitor and an inductor carrying no initial current behave respectively as",
  "A short circuit and an open circuit", "An open circuit and a short circuit", "Both as short circuits", "Both as open circuits",
  "v_{C} and i_{L} cannot jump: v_{C}(0^{+}) = 0 → ==C acts as a short==; i_{L}(0^{+}) = 0 → ==L acts as an open==.\n• In DC steady state it is the reverse: C open, L short.")
Q("A capacitor charging through a resistor from a DC source reaches, after one time constant,",
  "63.2 % of its final voltage", "36.8 % of its final voltage", "50 % of its final voltage", "99.3 % of its final voltage",
  "v = V(1 − e^{−1}) = ==0.632V==. A discharging capacitor falls to 36.8 % in one τ.")
Q("A DC voltage of 24 V is suddenly applied to a series RL circuit with L = 3 H (initial current zero). The initial rate of rise of current is",
  "8 A/s", "72 A/s", "0.125 A/s", "24 A/s",
  "At t = 0^{+}, i = 0 so there is no drop in R and the whole voltage appears across L: di/dt = V/L = 24/3 = ==8 A/s==.")
Q("A series RLC circuit is critically damped when",
  "R = 2√(L/C)", "R = √(L/C)", "R = ½√(L/C)", "R = 2√(C/L)",
  "Roots of s^{2} + (R/L)s + 1/(LC) = 0 are equal when (R/2L)^{2} = 1/LC → ==R = 2√(L/C)==.\n• ζ = (R/2)√(C/L): ζ > 1 overdamped, ζ = 1 critical, ζ < 1 underdamped, ζ = 0 undamped (oscillatory).")
Q("The forced (steady-state) response of a circuit is due to",
  "The independent sources driving the circuit", "Only the initial energy stored in L and C", "Only the circuit resistances", "The switching action alone",
  "Complete response = natural (transient, from initial conditions/circuit elements) + ==forced (from the sources)==.")
Q("In the circuit shown, the switch has been closed for a long time and opens at t = 0. The inductor current for t > 0 is",
  "5e^{−4t} A", "5e^{−5t} A", "e^{−4t} A", "5e^{−0.25t} A",
  "Before t = 0 the inductor is a short across 8 Ω: i_{L}(0) = 10/2 = 5 A.\nAfter opening, L discharges through 8 Ω only: τ = L/R = 2/8 = 0.25 s.\ni_{L} = ==5e^{−4t} A==.", fig="rl_open")
Q("In the DC circuit shown (steady state), the capacitor voltage and stored energy are",
  "8 V and 0.32 mJ", "12 V and 0.72 mJ", "8 V and 0.64 mJ", "4 V and 0.08 mJ",
  "In steady state the capacitor is open: V_{C} = voltage across 4 Ω = 12 × 4/(2 + 4) = ==8 V==.\nW = ½CV^{2} = 0.5 × 10 × 10^{−6} × 64 = ==0.32 mJ==.", fig="dc_ss_c")
Q("In the DC circuit shown, the steady-state current i_{L} through the ideal inductor is",
  "6 A", "2.4 A", "4 A", "0 A",
  "In DC steady state the ideal inductor is a short circuit, so it shorts the 6 Ω resistor: i_{L} = 24/4 = ==6 A==.", fig="dc_ss_l")
Q("In the circuit shown, the capacitor is uncharged before the switch closes at t = 0. The source current i at t = 0^{+} and at t = ∞ is",
  "5 A and 2 A", "2 A and 5 A", "0 A and 2 A", "5 A and 0 A",
  "t = 0^{+}: C is a short (shorting 3 Ω) → i = 10/2 = ==5 A==.\nt = ∞: C is open → i = 10/(2 + 3) = ==2 A==.", fig="init_final")
Q("The time constant of the capacitor circuit shown is",
  "10 ms", "20 ms", "40 ms", "5 ms",
  "R seen by the capacitor (source shorted) = 4 kΩ ∥ 4 kΩ = 2 kΩ.\nτ = R_{th}C = 2000 × 5 × 10^{−6} = ==10 ms==.\nTip: Always use the Thevenin resistance seen from the capacitor's terminals.", fig="tau")
Q("The graph shows the voltage of a capacitor charging through a 1 kΩ resistor from a 10 V source. The capacitance is",
  "2 μF", "6.32 μF", "0.5 μF", "20 μF",
  "The voltage reaches 63.2 % of 10 V (6.32 V) at t = τ = 2 ms.\nC = τ/R = 2 × 10^{−3}/1000 = ==2 μF==.", fig="charge_curve")
Q("After the switch closes in the circuit shown, the transient response is",
  "Overdamped", "Critically damped", "Underdamped", "Undamped",
  "Critical resistance = 2√(L/C) = 2√(1/10^{−6}) = 2 kΩ. R = 4 kΩ > 2 kΩ → ==overdamped== (real, unequal roots; no oscillation).", fig="rlc_damp")
# ---- AC
Q("A voltage is given by v = 325 sin 314t volts. Its RMS value and frequency are",
  "230 V and 50 Hz", "325 V and 314 Hz", "230 V and 100 Hz", "460 V and 50 Hz",
  "V_{rms} = V_{m}/√2 = 325/1.414 ≈ ==230 V==; f = ω/2π = 314/6.28 = ==50 Hz==.")
Q("The form factor and peak factor of a sinusoidal wave are respectively",
  "1.11 and 1.414", "1.414 and 1.11", "1.57 and 2", "1 and 1",
  "Form factor = rms/average = 0.707/0.637 = ==1.11==; peak (crest) factor = peak/rms = ==1.414==.\n• Half-wave rectified sine: FF 1.57, PF 2. Square wave: 1 and 1. Triangular: 1.155 and 1.732.")
Q("The RMS value of v = 3 + 4√2 sin ωt volts is",
  "5 V", "7 V", "3 V", "4 V",
  "V_{rms} = √(V_{dc}^{2} + V_{1,rms}^{2}) = √(9 + 16) = ==5 V== (the sine part has rms 4 V).")
Q("The average value of a half-wave rectified sine wave of peak value V_{m} is",
  "V_{m}/π", "2V_{m}/π", "V_{m}/2", "V_{m}/√2",
  "Average over a full cycle = (1/2π)∫_{0}^{π} V_{m} sin θ dθ = ==V_{m}/π== (0.318V_{m}); its rms value is V_{m}/2.\n• Full-wave rectified: average 2V_{m}/π, rms V_{m}/√2.")
Q("For the periodic pulse waveform shown, the average and RMS values are respectively",
  "2.5 V and 5 V", "5 V and 2.5 V", "2.5 V and 7.07 V", "10 V and 5 V",
  "Duty ratio D = 1/4. V_{avg} = DV_{m} = ==2.5 V==; V_{rms} = √D V_{m} = 0.5 × 10 = ==5 V==.", fig="pulse")
Q("The RMS value of the sawtooth waveform shown is about",
  "6.93 V", "6 V", "8.49 V", "4 V",
  "Linear ramp from 0 to V_{m}: V_{rms} = V_{m}/√3 = 12/1.732 = ==6.93 V==; V_{avg} = V_{m}/2 = 6 V.", fig="saw")
Q("The phasor diagram of a circuit is shown. The circuit and its power factor are",
  "Capacitive (R–C), 0.866 leading", "Inductive (R–L), 0.866 lagging", "Capacitive (R–C), 0.5 leading", "Inductive (R–L), 0.5 lagging",
  "I leads V by 30° → ==capacitive==; pf = cos 30° = ==0.866 leading==.\n• CIVIL: in a Capacitor I leads V; V leads I in an inductor (L).", fig="phasor")
Q("The voltage and current waveforms of a single element are shown. The element is",
  "A pure inductor", "A pure capacitor", "A pure resistor", "A series RC combination",
  "The current reaches its peak 90° after the voltage → ==i lags v by 90°== → pure inductance (average power zero).", fig="wave_lag")
Q("The capacitive reactance of a 50 μF capacitor at 50 Hz is about",
  "63.7 Ω", "15.7 kΩ", "31.8 Ω", "0.016 Ω",
  "X_{C} = 1/(2πfC) = 1/(314 × 50 × 10^{−6}) = ==63.7 Ω==. X_{L} = 2πfL.")
Q("When the supply frequency is doubled, the inductive reactance and capacitive reactance become respectively",
  "Double and half", "Half and double", "Double and double", "Unchanged and double",
  "X_{L} ∝ f → ==doubles==; X_{C} ∝ 1/f → ==halves==. At DC (f = 0): X_{L} = 0 (short), X_{C} = ∞ (open).")
Q("In the series R–L circuit shown, the voltmeters read 60 V across R and 80 V across L. The supply voltage is",
  "100 V", "140 V", "20 V", "70 V",
  "V_{R} and V_{L} are 90° apart: V = √(60^{2} + 80^{2}) = ==100 V==; pf = V_{R}/V = 0.6 lagging.\nTip: Never add AC voltmeter readings arithmetically.", fig="voltmeters")
Q("In the parallel circuit shown, the branch currents are 4 A (R), 8 A (L) and 5 A (C). The supply current is",
  "5 A", "17 A", "7 A", "13 A",
  "I = √(I_{R}^{2} + (I_{L} − I_{C})^{2}) = √(16 + 9) = ==5 A== (I_{L} and I_{C} are 180° apart).", fig="ammeters")
Q("The impedance Z_{ab} of the network shown is",
  "(10 − j10) Ω", "(10 + j10) Ω", "(10 + j5) Ω", "(10 − j3.33) Ω",
  "j10 ∥ (−j5) = (j10)(−j5)/(j10 − j5) = 50/(j5) = −j10 Ω.\nZ_{ab} = ==10 − j10 Ω== = 14.14∠−45° Ω (capacitive).", fig="acz")
Q("The power consumed by the circuit shown is",
  "300 W", "400 W", "500 W", "625 W",
  "Z = √(12^{2} + 16^{2}) = 20 Ω → I = 100/20 = 5 A.\nP = I^{2}R = 25 × 12 = ==300 W==. (Q = I^{2}X_{L} = 400 VAR, S = 500 VA, pf = 0.6 lag.)", fig="ac_rl")
Q("From the power triangle shown, the reactive power and power factor are",
  "6 kVAR and 0.8", "2 kVAR and 0.8", "6 kVAR and 0.6", "18 kVAR and 0.8",
  "Q = √(S^{2} − P^{2}) = √(100 − 64) = ==6 kVAR==; pf = P/S = 8/10 = ==0.8==.\n• S = VI (VA), P = VI cos φ (W), Q = VI sin φ (VAR).", fig="ptri")
Q("In a purely capacitive AC circuit, the current",
  "Leads the voltage by 90°", "Lags the voltage by 90°", "Is in phase with the voltage", "Leads the voltage by 45°",
  "i = C dv/dt → ==current leads by 90°==; average power is zero.")
Q("The admittance of an impedance Z = (3 + j4) Ω is",
  "(0.12 − j0.16) S", "(0.12 + j0.16) S", "(3 − j4) S", "(0.33 + j0.25) S",
  "Y = 1/Z = (3 − j4)/(3^{2} + 4^{2}) = ==0.12 − j0.16 S== (conductance G = 0.12 S, susceptance B = −0.16 S).")
Q("For V = 100∠30° V and I = 5∠−30° A, the complex power S = VI* gives",
  "250 W and 433 VAR (lagging)", "433 W and 250 VAR (lagging)", "500 W and 0 VAR", "250 W and 433 VAR (leading)",
  "S = VI* = 100∠30° × 5∠30° = 500∠60° VA = ==250 + j433==. Positive Q → inductive (lagging) load.")
Q("Capacitors used for power-factor improvement of a load are connected",
  "In parallel with the load", "In series with the load", "Between neutral and earth", "In series with the supply fuse",
  "==Shunt capacitors== supply part of the lagging VAR, reducing line current and losses. C = P(tan φ_{1} − tan φ_{2})/(ωV^{2}).")
# ---- resonance
Q("The resonant frequency of a series circuit with L = 10 mH and C = 10 μF is about",
  "503 Hz", "159 Hz", "1590 Hz", "50 Hz",
  "f_{0} = 1/(2π√(LC)) = 1/(2π√(10^{−7})) = 1/(2π × 3.16 × 10^{−4}) ≈ ==503 Hz==.")
Q("The resonance curve of a series RLC circuit is shown. The quality factor of the circuit is",
  "25", "50", "12.5", "0.04",
  "Bandwidth = f_{2} − f_{1} = 10.2 − 9.8 = 0.4 kHz. Q = f_{0}/BW = 10/0.4 = ==25==.\n• f_{0} = √(f_{1}f_{2}) (geometric mean).\n• At the half-power points the current is 0.707 I_{m} and the power is half.", fig="res_curve")
Q("A coil of resistance 10 Ω and inductance 1 mH is connected in parallel with a 0.1 μF capacitor, as shown. The dynamic impedance at resonance is",
  "1 kΩ", "10 Ω", "100 kΩ", "100 Ω",
  "Z_{D} = L/(CR) = 10^{−3}/(0.1 × 10^{−6} × 10) = ==1000 Ω== (purely resistive and maximum).\n• Tank resonance: f_{0} = (1/2π)√(1/LC − R^{2}/L^{2}).", fig="tank")
Q("At parallel resonance, a parallel RLC (tank) circuit has",
  "Maximum impedance and minimum line current", "Minimum impedance and maximum line current", "Zero impedance", "Maximum line current at unity pf",
  "Parallel resonance → ==rejector circuit==: impedance maximum, line current minimum, current magnification Q. Series resonance → acceptor: impedance minimum, voltage magnification.")
Q("At a frequency below its resonant frequency, a series RLC circuit behaves as",
  "A capacitive circuit", "An inductive circuit", "A purely resistive circuit", "An open circuit",
  "Below f_{0}: X_{C} > X_{L} → ==capacitive== (leading pf). Above f_{0}: inductive.")
Q("A series resonant circuit has f_{0} = 2 kHz and Q = 40. Its bandwidth is",
  "50 Hz", "80 kHz", "20 Hz", "500 Hz",
  "BW = f_{0}/Q = 2000/40 = ==50 Hz==. Higher Q → sharper (more selective) resonance.\n• BW = R/(2πL) for series RLC.")
Q("A series RLC circuit with Q = 25 is supplied with 8 V at its resonant frequency. The voltage across the capacitor is",
  "200 V", "8 V", "3.2 V", "33 V",
  "At resonance V_{C} = V_{L} = QV = 25 × 8 = ==200 V== (voltage magnification).")
# ---- coupled circuits
Q("Two coupled coils are connected in series as shown (note the dot positions). The equivalent inductance between A and B is",
  "7 mH", "19 mH", "13 mH", "10 mH",
  "M = k√(L_{1}L_{2}) = 0.5 × √36 = 3 mH.\nCurrent enters the dot of L_{1} but leaves through the dot of L_{2} → ==series opposing==: L = 4 + 9 − 2 × 3 = ==7 mH==.\n• Series aiding: L_{1} + L_{2} + 2M = 19 mH.", fig="coupled")
Q("Two coils of 25 mH and 16 mH have a coefficient of coupling of 0.5. Their mutual inductance is",
  "10 mH", "20 mH", "41 mH", "5 mH",
  "M = k√(L_{1}L_{2}) = 0.5 × √400 = ==10 mH==. k ≤ 1 (k = 1: perfect coupling).")
Q("Two coupled coils in series give 19 H when aiding and 7 H when opposing. The mutual inductance is",
  "3 H", "6 H", "12 H", "4 H",
  "L_{aid} − L_{opp} = 4M → M = (19 − 7)/4 = ==3 H==.")
Q("The input impedance Z_{in} of the ideal transformer circuit shown (turns ratio 5 : 1) is",
  "200 Ω", "40 Ω", "1.6 Ω", "0.32 Ω",
  "Z_{in} = (N_{1}/N_{2})^{2} Z_{L} = 25 × 8 = ==200 Ω==.\n• Impedance matching: choose n = √(R_{source}/R_{load}).", fig="xfmr")
# ---- three phase
Q("The total power drawn by the balanced star-connected resistive load shown is",
  "16 kW", "48 kW", "9.24 kW", "5.33 kW",
  "V_{ph} = 400/√3 = 231 V → I_{ph} = 23.1 A.\nP = 3V_{ph}^{2}/R = 3 × 231^{2}/10 = V_{L}^{2}/R = 160 000/10 = ==16 kW==.\n• Same resistors in delta on the same supply draw 3 times the power (48 kW).", fig="star")
Q("The line current drawn by the balanced delta load shown is",
  "34.64 A", "20 A", "11.55 A", "60 A",
  "Delta: V_{ph} = V_{L} = 400 V → I_{ph} = 400/20 = 20 A → I_{L} = √3 × 20 = ==34.64 A==.", fig="delta_load")
Q("In the two-wattmeter method shown, the readings are W_{1} = 5 kW and W_{2} = −1 kW. The total power drawn by the load is",
  "4 kW", "6 kW", "5 kW", "−4 kW",
  "P = W_{1} + W_{2} = 5 + (−1) = ==4 kW== (a negative reading means pf < 0.5).\n• tan φ = √3(W_{1} − W_{2})/(W_{1} + W_{2}) = √3 × 6/4 → pf ≈ 0.36.\n• Equal readings → pf 1; one reading zero → pf 0.5.", fig="twowatt")
Q("The total active power of a balanced three-phase load, in terms of line voltage V_{L} and line current I_{L}, is",
  "√3 V_{L}I_{L} cos φ", "3 V_{L}I_{L} cos φ", "V_{L}I_{L} cos φ", "√3 V_{L}I_{L} sin φ",
  "P = 3V_{ph}I_{ph} cos φ = ==√3 V_{L}I_{L} cos φ== for both star and delta, where φ is the angle between phase voltage and phase current.\n• Reactive power Q = √3 V_{L}I_{L} sin φ.")
Q("In the two-wattmeter method on a balanced load, one wattmeter reads zero. The load power factor is",
  "0.5", "Zero", "Unity", "0.866",
  "W_{2} = V_{L}I_{L} cos(30° + φ) = 0 → φ = 60° → pf = ==0.5==.")
Q("In a three-phase, four-wire system supplying a balanced star load, the neutral current is",
  "Zero", "√3 times the line current", "Equal to the line current", "Three times the line current",
  "The three balanced phase currents add to ==zero== (phasor sum), so the neutral carries no current.")
Q("A balanced delta load is reconnected in star across the same three-phase supply. The power drawn becomes",
  "One-third", "Three times", "√3 times", "Unchanged",
  "Phase voltage falls by √3, so phase power falls by 3: ==P_{Y} = P_{Δ}/3==.")
# ---- two-port, filters
Q("For the T-network shown, the open-circuit impedance parameters z_{11} and z_{22} are",
  "8 Ω and 10 Ω", "2 Ω and 4 Ω", "6 Ω and 6 Ω", "12 Ω and 12 Ω",
  "z_{11} = 2 + 6 = ==8 Ω==; z_{22} = 4 + 6 = ==10 Ω==; z_{12} = z_{21} = 6 Ω (shunt arm) → reciprocal, not symmetrical.", fig="tnet")
Q("For the π-network shown, the short-circuit admittance parameter y_{11} is",
  "0.6 S", "0.1 S", "0.5 S", "−0.5 S",
  "y_{11} = Y_{shunt,1} + Y_{series} = 0.1 + 0.5 = ==0.6 S==; y_{12} = y_{21} = −0.5 S; y_{22} = 0.7 S.", fig="pinet")
Q("Z-parameters and Y-parameters of a two-port network are also called respectively",
  "Open-circuit impedance and short-circuit admittance parameters", "Short-circuit impedance and open-circuit admittance parameters",
  "Hybrid and transmission parameters", "Transmission and hybrid parameters",
  "Z: found with the ports ==open==; Y: found with the ports ==shorted==. h-parameters → transistor models; ABCD → transmission lines.")
Q("In terms of h-parameters, a two-port network is reciprocal when",
  "h_{12} = −h_{21}", "h_{12} = h_{21}", "h_{11} = h_{22}", "h_{11}h_{22} − h_{12}h_{21} = 1",
  "Reciprocity: z_{12} = z_{21}, y_{12} = y_{21}, ==h_{12} = −h_{21}==, AD − BC = 1.\n• Symmetry: z_{11} = z_{22}, y_{11} = y_{22}, Δh = 1, A = D.")
Q("When two two-port networks are connected in cascade, the overall parameters are obtained by",
  "Multiplying their ABCD matrices", "Adding their Z matrices", "Adding their Y matrices", "Adding their h matrices",
  "Cascade → ==ABCD multiply==. Series–series → Z add; parallel–parallel → Y add; series–parallel → h add.")
Q("The circuit shown is a",
  "Low-pass filter with cut-off about 1.59 kHz", "High-pass filter with cut-off about 1.59 kHz", "Low-pass filter with cut-off about 10 kHz", "Band-pass filter centred at 1.59 kHz",
  "Output across C: at high f, C is a short → output falls → ==low-pass==.\nf_{c} = 1/(2πRC) = 1/(2π × 10^{3} × 10^{−7}) ≈ ==1.59 kHz== (output = 0.707 of input, −3 dB).\n• Output across R → high-pass with the same f_{c}.", fig="rcfilter")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsc1", os.path.join(_here, "figs-circuits-01.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
from mockfig import render
FIG = render(_m.figs(), _here, os.path.join(_here, ".figcache"))

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'([_^])\{([^}]*)\}', lambda m: ('<sub>%s</sub>' if m.group(1) == '_' else '<sup>%s</sup>') % m.group(2), s)
    return re.sub(r'==(.+?)==', r'<mark class="key">\1</mark>', s)
def rich(s):
    return inline(s).replace("\n", "<br>")
def expl(s):
    body, pts = [], []
    for line in s.split("\n"):
        if line.startswith("• "): pts.append(line[2:])
        elif line.startswith("Tip: "): body.append('<span class="tip">💡 Tip: %s</span>' % inline(line[5:]))
        else: body.append(inline(line))
    out = "<br>".join(body).replace("</span><br>", "</span>")
    if pts:
        out += '<div class="pts"><b>📌 Quick recap</b><ul>' + "".join("<li>%s</li>" % inline(p) for p in pts) + "</ul></div>"
    return out

seed = int(sys.argv[2]) if len(sys.argv) > 2 else 31
rng = random.Random(seed)
sections, answers, total, nfig, npts = [], Counter(), 0, 0, 0
for name, items in SECTIONS:
    qs = []
    for q, opts, e, fig in items:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        assert "==" in e, ("no highlight", q)
        order = [0, 1, 2, 3]; rng.shuffle(order)
        opts = [opts[i] for i in order]; a = order.index(0)
        answers["ABCD"[a]] += 1
        item = {"type": "mcq", "marks": 1.5, "text": rich(q), "options": [rich(o) for o in opts], "answer": a, "explanation": expl(e)}
        if fig: item["figures"] = [FIG[fig]]; nfig += 1
        npts += "\n• " in e
        qs.append(item)
    total += len(qs)
    sections.append({"name": name, "questions": qs})
    print(f"{name:34s} {len(qs)}")
print("total", total, "figures", nfig, "with recap", npts, "answers", dict(sorted(answers.items())))
assert total == 100

test = {
  "id": "tnpsc-ae-circuits-01", "exam": "TNPSC AE",
  "title": "Electrical Circuits – Test 1",
  "duration": 90, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "100 questions on Electrical Circuits, the subject of Unit I of the TNPSC AE (Electrical) Code 400 paper, also used for TNEB (TNPDCL) Assistant Engineer posts. Each question carries 1½ marks (total 150 marks); 90 minutes.",
    "About half the questions are diagram questions, as in the real paper: study the circuit or graph and find the resistance, voltage, current, power or equivalent asked for.",
    "Each question has five options, (A) to (E). Choose (E) Answer not known if you do not know the answer. There is no negative marking.",
    "The timer keeps running even if you close the page. The test submits itself when the time is over.",
    "After you submit, every solution shows the worked steps and a short Quick recap of related exam points."
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) – Electrical Circuits – Test 1 (rebuilt with diagram questions).\n"
       "// Generated by tools/gen-tnpsc-ae-circuits-01.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-circuits-01\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
