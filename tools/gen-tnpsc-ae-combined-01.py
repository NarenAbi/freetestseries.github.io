# Generates data/tnpsc-ae-combined-01.js: Combined Subject Test 1 – Electrical Circuits + Electric & Magnetic Fields
# + Electrical Machines (TNPSC / TNEB AE Electrical syllabus units I, II and V). 200 questions, 300 marks, 3 hours.
# New questions in the exam's style: same kinds of diagrams and numericals, new data and wording.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options in display order], correct_index, explanation) -> order kept
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
import json, random, re, html, sys, os, importlib.util
from collections import Counter

SECTIONS = []
def section(name): SECTIONS.append((name, []))
def Q(q, c, w1, w2, w3, e, fig=None): SECTIONS[-1][1].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None): SECTIONS[-1][1].append((q, opts, e, fig, ci))


# ============================================================ 1. Electrical Circuits
section("Electrical Circuits")
Q("In the circuit shown, the current I through the 12 Ω resistor is",
  "1 A", "2 A", "3 A", "0.5 A",
  "6 Ω ∥ 12 Ω = 4 Ω → total R = 4 + 4 = 8 Ω → source current = 24/8 = 3 A.\nVoltage across the parallel pair = 3 × 4 = 12 V → I = 12/12 = ==1 A==.\n• Current divider: I_{12} = 3 × 6/(6 + 12) = 1 A.", fig="c_sp")
Q("For the bridge network shown, the equivalent resistance seen by the 10 V battery is",
  "3.6 Ω", "2.5 Ω", "5 Ω", "4.2 Ω",
  "2/4 = 3/6 → the bridge is balanced, so no current flows in the 5 Ω arm (it can be removed).\nR = (2 + 4) ∥ (3 + 6) = 6 ∥ 9 = 54/15 = ==3.6 Ω==.\n• Balance condition: product of opposite arms equal (2 × 6 = 3 × 4).", fig="c_bridge")
Q("In the network shown, the current I through the middle 4 Ω resistor is",
  "3 A", "6 A", "1.5 A", "4 A",
  "Take the top middle node voltage V (bottom = 0):\n(V − 24)/4 + V/4 + (V − 12)/2 = 0 → V = 12 V.\nI = 12/4 = ==3 A==.\n• Nodal analysis needs (n − 1) equations; here just one.", fig="c_mesh")
Q("For the circuit shown, the node voltage V_{2} is",
  "16 V", "14 V", "12 V", "20 V",
  "Node V_{1}: V_{1}/2 + (V_{1} − V_{2})/2 = 6 → 2V_{1} − V_{2} = 12\nNode V_{2}: V_{2}/4 + (V_{2} − V_{1})/2 = 5 → 3V_{2} − 2V_{1} = 20\nAdding: 2V_{2} = 32 → ==V_{2} = 16 V== (and V_{1} = 14 V).\n• Current entering a node from a source = sum of currents leaving through resistors.", fig="c_nodal")
Q("The Thevenin equivalent of the network shown, across terminals A–B, is",
  "12 V in series with 4 Ω", "12 V in series with 2 Ω", "24 V in series with 4 Ω", "36 V in series with 8 Ω",
  "V_{th} = open-circuit voltage across 3 Ω = 36 × 3/(6 + 3) = 12 V (no current in 2 Ω).\nR_{th} = (6 ∥ 3) + 2 = 2 + 2 = 4 Ω → ==12 V, 4 Ω==.\n• Kill sources: voltage source → short, current source → open.", fig="c_thev")
Q("In the circuit shown, R_{L} is adjusted for maximum power transfer. The maximum power delivered to R_{L} is",
  "13.5 W", "22.5 W", "9 W", "18 W",
  "R_{th} = 10 ∥ 15 = 6 Ω; V_{th} = 30 × 15/25 = 18 V.\nP_{max} = V_{th}^{2}/(4R_{th}) = 324/24 = ==13.5 W== (at R_{L} = 6 Ω).\n• Efficiency at maximum power transfer = 50 %.", fig="c_mpt")
Q("The Norton current I_{N} (short-circuit current from A to B) of the network shown is",
  "7 A", "5 A", "3 A", "2 A",
  "With A–B shorted, the 20 V source drives 20/4 = 5 A into the short and the 2 A source adds its current.\nI_{N} = 5 + 2 = ==7 A==; R_{N} = 4 Ω (current source open).\n• Norton ↔ Thevenin: V_{th} = I_{N} R_{N} = 28 V.", fig="c_norton")
Q("Using superposition, the current I through the middle 5 Ω resistor of the circuit shown is",
  "2 A", "1 A", "3 A", "0 A",
  "10 V alone: I′ = 10/(5 + 5) = 1 A.\n2 A alone: it divides equally between the two 5 Ω → I″ = 1 A.\nI = 1 + 1 = ==2 A==.\n• Superposition holds only for linear circuits, and only for voltages and currents.", fig="c_super")
Q("In the circuit shown, the dependent source is a current-controlled voltage source of value 2i. The current i is",
  "1.5 A", "2 A", "1 A", "3 A",
  "KVL round the loop: 12 = 2i + 4i + 2i = 8i → i = ==1.5 A==.\n• A dependent source is never 'killed' while finding R_{th}; it stays in the circuit.", fig="c_dep")
Q("The delta network shown is converted into an equivalent star. The star resistances connected to A, B and C are respectively",
  "1 Ω, 1.5 Ω, 3 Ω", "1.5 Ω, 1 Ω, 3 Ω", "3 Ω, 1.5 Ω, 1 Ω", "2 Ω, 3 Ω, 6 Ω",
  "Sum = 3 + 6 + 9 = 18 Ω. Star arm = product of the two adjacent delta arms / sum.\nR_{A} = 3 × 6/18 = 1; R_{B} = 3 × 9/18 = 1.5; R_{C} = 6 × 9/18 = 3 → ==1, 1.5, 3 Ω==.\n• Equal delta R → star R = R/3.", fig="c_delta")
Q("The equivalent resistance between terminals A and B of the ladder network shown is",
  "4 Ω", "3 Ω", "5 Ω", "11 Ω",
  "1 Ω + 2 Ω = 3 Ω; 3 ∥ 6 = 2 Ω; plus the series 2 Ω → R_{AB} = ==4 Ω==.\nTip: reduce a ladder from the end farthest from the terminals.", fig="c_ladder")
Q("The switch in the circuit shown is closed at t = 0 with the capacitor uncharged. The time constant of the charging circuit is",
  "6 ms", "25 ms", "10 ms", "15 ms",
  "Capacitor sees R_{th} = 2 kΩ ∥ 3 kΩ = 1.2 kΩ.\nτ = R_{th}C = 1.2 × 10^{3} × 5 × 10^{−6} = ==6 ms==.\n• Final capacitor voltage = 10 × 3/5 = 6 V.", fig="c_rc")
Q("The switch in the circuit shown is closed at t = 0. The current i(t) for t ≥ 0 is",
  "4(1 − e^{−10t}) A", "4e^{−10t} A", "4(1 − e^{−0.1t}) A", "0.4(1 − e^{−10t}) A",
  "Final current = 20/5 = 4 A; τ = L/R = 0.5/5 = 0.1 s.\ni(t) = ==4(1 − e^{−10t}) A==.\n• Inductor current cannot change suddenly: i(0^{+}) = i(0^{−}) = 0.", fig="c_rl")
Q("In the circuit shown, the switch has been closed for a long time and is opened at t = 0. The inductor current for t > 0 is",
  "4e^{−20t} A", "4e^{−10t} A", "2e^{−20t} A", "4(1 − e^{−20t}) A",
  "Before opening: the inductor (steady DC → short) carries 24/6 = 4 A, the 12 Ω carries nothing.\nAfter opening, L discharges through 12 Ω: τ = 0.6/12 = 0.05 s.\ni_{L} = ==4e^{−20t} A==.\n• At DC steady state: L → short circuit, C → open circuit.", fig="c_rlopen")
Q("The 10 μF capacitor shown is charged to 12 V and then discharged through the two resistors by closing the switch. The energy dissipated in the 4 kΩ resistor is",
  "0.54 mJ", "0.72 mJ", "0.18 mJ", "0.36 mJ",
  "Stored energy = ½CV^{2} = ½ × 10 × 10^{−6} × 144 = 0.72 mJ.\nParallel resistors share energy as 1/R → 4 kΩ takes 12/(4 + 12) = ¾.\nE_{4k} = 0.75 × 0.72 = ==0.54 mJ==.", fig="c_capdis")
Q("For the series RLC circuit shown, the resonant frequency and quality factor are",
  "1000 rad/s and 4", "1000 rad/s and 0.25", "100 rad/s and 4", "159 rad/s and 40",
  "ω_{0} = 1/√(LC) = 1/√(0.02 × 50 × 10^{−6}) = 1/10^{−3} = 1000 rad/s.\nQ = ω_{0}L/R = 1000 × 0.02/5 = 4 → ==1000 rad/s, Q = 4==.\n• Bandwidth = R/L = 250 rad/s = ω_{0}/Q.", fig="c_rlcs")
Q("The active power drawn from the 100 V supply in the circuit shown is",
  "600 W", "1000 W", "800 W", "480 W",
  "Z = 6 + j(12 − 4) = 6 + j8 → |Z| = 10 Ω → I = 10 A.\nP = I^{2}R = 100 × 6 = ==600 W==.\n• Only the resistance consumes active power; Q = I^{2}(X_{L} − X_{C}) = 800 var.", fig="c_acs")
Q("The parallel RLC circuit shown is supplied at its resonant frequency. The supply current I_{s} is",
  "5 A", "0 A", "Infinite", "10 A",
  "At parallel resonance the L and C branch currents are equal and opposite, so they cancel.\nI_{s} = V/R = 100/20 = ==5 A== (minimum value).\n• Parallel resonance: admittance minimum, impedance maximum, current minimum.", fig="c_parres")
Q("The magnitude of the supply current I in the circuit shown is about",
  "22.4 A", "30 A", "10 A", "20 A",
  "I_{1} = 100/(3 + j4) = 12 − j16 A; I_{2} = 100/(8 − j6) = 8 + j6 A.\nI = 20 − j10 → |I| = √500 ≈ ==22.4 A==.\nTip: add branch currents as phasors, never as magnitudes (20 + 10 = 30 is wrong).", fig="c_acpar")
Q("The balanced star-connected load shown is fed from a 400 V, 3-phase supply. The line current is about",
  "23.1 A", "40 A", "13.3 A", "69.3 A",
  "V_{ph} = 400/√3 = 230.9 V; |Z_{ph}| = √(8^{2} + 6^{2}) = 10 Ω.\nI_{L} = I_{ph} = 230.9/10 ≈ ==23.1 A==.\n• Total power = 3I^{2}R = 3 × 23.1^{2} × 8 ≈ 12.8 kW; pf = 8/10 = 0.8 lag.", fig="c_3ph")
Q("In the two-wattmeter method shown, W_{1} reads 4 kW and W_{2} reads 2 kW. The power factor of the load is",
  "0.866", "0.5", "0.707", "0.6",
  "tan φ = √3 (W_{1} − W_{2})/(W_{1} + W_{2}) = √3 × 2/6 = 0.577 → φ = 30°.\npf = cos 30° = ==0.866==.\n• Total power = W_{1} + W_{2} = 6 kW.", fig="c_2w")
Q("For the T-network shown, the open-circuit impedance parameters z_{11} and z_{12} are",
  "6 Ω and 4 Ω", "2 Ω and 4 Ω", "6 Ω and 7 Ω", "5 Ω and 3 Ω",
  "z_{11} = series arm + shunt arm = 2 + 4 = 6 Ω; z_{12} = z_{21} = shunt arm = 4 Ω (z_{22} = 3 + 4 = 7 Ω).\n→ ==6 Ω and 4 Ω==.\n• z_{12} = z_{21} → the network is reciprocal.", fig="c_T")
Q("For the π-network shown (element values are admittances), the short-circuit admittance parameter y_{12} is",
  "−1 S", "1 S", "3 S", "−3 S",
  "For a π-network: y_{11} = 2 + 1 = 3 S, y_{22} = 3 + 1 = 4 S, y_{12} = y_{21} = −(series admittance) = ==−1 S==.\n• y-parameters are found with the ports short-circuited.", fig="c_pi")
Q("In the circuit shown, the voltage V_{ab} (potential of a with respect to b) is",
  "4 V", "−4 V", "8 V", "0 V",
  "Point a (above 4 Ω): V_{a} = 12 × 4/6 = 8 V.\nPoint b (above 3 Ω): V_{b} = 12 × 3/9 = 4 V.\nV_{ab} = 8 − 4 = ==4 V==.", fig="c_vab")
Q("In the circuit shown, the 10 V source sits between the two nodes with its + terminal at V_{1}. The node voltage V_{1} is",
  "6 V", "4 V", "−4 V", "10 V",
  "Supernode: V_{1} − V_{2} = 10.\nKCL on the supernode: V_{1}/2 + V_{2}/4 = 2 → V_{1}/2 + (V_{1} − 10)/4 = 2 → 3V_{1} = 18.\n==V_{1} = 6 V== (V_{2} = −4 V).\n• A voltage source between two non-reference nodes forms a supernode.", fig="c_supnode")
Q("The RMS value of the sawtooth voltage shown (peak 12 V) is about",
  "6.93 V", "6 V", "8.49 V", "4 V",
  "For a sawtooth (linear ramp): V_{rms} = V_{m}/√3 = 12/1.732 ≈ ==6.93 V==; average = V_{m}/2 = 6 V.\n• Form factor = 6.93/6 = 1.155.\n• Sine: V_{m}/√2; square: V_{m}.", fig="c_wave")
Q("For the network graph shown, the number of tree branches and the number of links are",
  "4 and 4", "5 and 3", "4 and 5", "3 and 5",
  "Nodes n = 5, branches b = 8.\nTree branches = n − 1 = 4; links = b − n + 1 = 4 → ==4 and 4==.\n• Number of links = number of independent loop (mesh) equations.", fig="c_graph")
Q("In the circuit shown, the current I through the 3 Ω resistor is",
  "4 A", "6 A", "2 A", "3 A",
  "2 ∥ 3 ∥ 6: 1/R = 1/2 + 1/3 + 1/6 = 1 → R = 1 Ω → V = 12 × 1 = 12 V.\nI_{3Ω} = 12/3 = ==4 A== (6 A in 2 Ω, 2 A in 6 Ω).", fig="c_cdiv")
Q("The load Z_{L} in the circuit shown is chosen to receive maximum power. The maximum power is about",
  "8.33 W", "12.5 W", "5 W", "6.25 W",
  "For maximum power Z_{L} = Z_{s}* = 3 − j4 Ω.\nThen I = 10/(3 + 3) = 1.667 A → P = I^{2} × 3 = ==8.33 W== (= V^{2}/4R_{s}).\n• If only a pure resistor is allowed: R_{L} = |Z_{s}| = 5 Ω.", fig="c_acmpt")
Q("The resonance curve of a series RLC circuit is shown. The quality factor of the circuit is",
  "10", "20", "100", "5",
  "Half-power points (0.707 I_{max}) are at 950 Hz and 1050 Hz → BW = 100 Hz.\nQ = f_{0}/BW = 1000/100 = ==10==.\n• Higher Q → sharper curve, narrower bandwidth.", fig="c_reso")
Q("The graph shows the step response of a series RL circuit with R = 5 Ω. The inductance of the coil is",
  "0.1 H", "0.02 H", "0.25 H", "1 H",
  "The current reaches 63.2 % of its final value (2.528 of 4 A) at t = τ = 20 ms.\nτ = L/R → L = 5 × 0.02 = ==0.1 H==.\n• Final current 4 A → supply voltage = 4 × 5 = 20 V.", fig="c_rlgraph")
Q("A copper wire is drawn out so that its length becomes three times the original, with its volume unchanged. Its resistance becomes",
  "9 times", "3 times", "1/3 times", "6 times",
  "Volume constant → area becomes A/3. R = ρl/A → (3l)/(A/3) = ==9 times==.\n• In general R ∝ l^{2} when a wire is stretched.")
Q("Three equal resistors connected in series across a supply take 30 W. If they are reconnected in parallel across the same supply, the power taken is",
  "270 W", "90 W", "10 W", "30 W",
  "Series: 3R; parallel: R/3 → resistance falls 9 times; P = V^{2}/R rises 9 times → ==270 W==.")
Q("Kirchhoff's current and voltage laws can be applied to",
  "Both linear and non-linear lumped circuits", "Only linear circuits", "Only DC circuits", "Only circuits with resistors",
  "KCL and KVL follow from conservation of charge and energy, so they hold for ==any lumped circuit, linear or non-linear, DC or AC==.\n• KCL → conservation of charge; KVL → conservation of energy.\n• Superposition and Thevenin need linearity.")
Q("A practical 12 V source has an internal resistance of 0.5 Ω. Its equivalent current source is",
  "24 A in parallel with 0.5 Ω", "6 A in parallel with 0.5 Ω", "24 A in series with 0.5 Ω", "12 A in parallel with 1 Ω",
  "I = V/R = 12/0.5 = 24 A, with the same 0.5 Ω placed in parallel → ==24 A ∥ 0.5 Ω==.\n• Ideal voltage source: zero internal R; ideal current source: infinite internal R.")
Q("A network has 9 branches and 5 nodes. The number of independent mesh (loop) equations is",
  "5", "4", "9", "14",
  "Independent loops = b − n + 1 = 9 − 5 + 1 = ==5==.\n• Independent node equations = n − 1 = 4.")
Q("The reciprocity theorem cannot be applied directly to a network that contains",
  "Dependent (controlled) sources", "Only resistors", "Resistors, inductors and capacitors", "Linear bilateral elements",
  "Reciprocity needs a linear, bilateral, passive network with a single independent source. ==Dependent sources== make it non-reciprocal.\n• Two-port test: z_{12} = z_{21}, y_{12} = y_{21}, AD − BC = 1.")
Q("The theorem that is most convenient for replacing several voltage sources (each with series resistance) connected in parallel by a single equivalent source is",
  "Millman's theorem", "Tellegen's theorem", "Reciprocity theorem", "Compensation theorem",
  "==Millman's theorem==: V = Σ(V_{k}G_{k}) / ΣG_{k}, R = 1/ΣG_{k}.\n• Tellegen: Σ v_{k} i_{k} = 0 (power balance), valid for any lumped network.")
Q("Tellegen's theorem states that, in any lumped network at any instant, the sum of the powers delivered to all branches is",
  "Zero", "Maximum", "Equal to the source power only", "Positive",
  "Σ v_{k} i_{k} = ==0==: power delivered by sources = power absorbed by the rest.\n• It depends only on KCL and KVL, so it holds for non-linear and time-varying elements too.")
Q("A source has internal impedance (6 + j8) Ω. If the load must be a pure resistance, the value of load resistance for maximum power is",
  "10 Ω", "6 Ω", "8 Ω", "14 Ω",
  "For a purely resistive load R_{L} = |Z_{s}| = √(36 + 64) = ==10 Ω==.\n• If the load can be complex: Z_{L} = Z_{s}* = 6 − j8 Ω.")
Q("The average value of a full-wave rectified sine wave of peak 100 V is about",
  "63.7 V", "31.8 V", "70.7 V", "50 V",
  "V_{avg} = 2V_{m}/π = 200/3.1416 ≈ ==63.7 V==.\n• Half-wave: V_{m}/π = 31.8 V.\n• RMS of full-wave = V_{m}/√2 = 70.7 V.")
Q("The RMS value of the voltage v = 10 + 10√2 sin ωt V is about",
  "14.14 V", "20 V", "10 V", "24.14 V",
  "V_{rms} = √(V_{dc}^{2} + V_{ac,rms}^{2}) = √(10^{2} + 10^{2}) = ==14.14 V==.\nTip: RMS values of different components add as squares.")
Q("Given v = 100 sin(314t + 30°) V and i = 5 sin(314t − 30°) A for a load, the average power consumed is",
  "125 W", "250 W", "216.5 W", "500 W",
  "φ = 30° − (−30°) = 60°.\nP = (V_{m}I_{m}/2) cos φ = (100 × 5/2) × 0.5 = ==125 W== (current lags → inductive load).")
Q("In a purely inductive AC circuit, the instantaneous power",
  "Varies at twice the supply frequency with zero average value", "Is constant and equal to VI", "Varies at the supply frequency with average VI/2", "Is always negative",
  "p = vi = V_{m}I_{m} sin ωt cos ωt = (V_{m}I_{m}/2) sin 2ωt → ==double frequency, average zero==: energy flows in and back out.\n• Pure L: current lags by 90°; pure C: current leads by 90°.")
Q("The reactance of a 50 μF capacitor at 60 Hz is about",
  "53 Ω", "5.3 Ω", "18.8 Ω", "0.019 Ω",
  "X_{C} = 1/(2πfC) = 1/(2π × 60 × 50 × 10^{−6}) = 1/0.01885 ≈ ==53 Ω==.\n• X_{C} ∝ 1/f; X_{L} = 2πfL ∝ f.")
Q("A load takes 800 W of active power and 600 var of reactive power. Its apparent power and power factor are",
  "1000 VA, 0.8", "1400 VA, 0.57", "1000 VA, 0.6", "200 VA, 0.8",
  "S = √(P^{2} + Q^{2}) = √(640000 + 360000) = 1000 VA; pf = P/S = ==0.8== → ==1000 VA, 0.8==.")
Q("The real part of the admittance Y of a circuit is called the",
  "Conductance", "Susceptance", "Reactance", "Resistance",
  "Y = G + jB: G = ==conductance==, B = susceptance (both in siemens).\n• Z = R + jX: R = resistance, X = reactance.")
Q("In a series RLC circuit at resonance, the voltage across the inductor is",
  "Q times the supply voltage", "Equal to the supply voltage", "Zero", "1/Q times the supply voltage",
  "At resonance I = V/R; V_{L} = I X_{L} = V (ω_{0}L/R) = ==Q × V==. So V_{L} and V_{C} can be much larger than the supply (voltage magnification).")
Q("A parallel tank circuit has L = 1 mH, C = 10 nF and coil resistance R = 10 Ω. Its dynamic impedance at resonance is",
  "10 kΩ", "1 kΩ", "100 kΩ", "100 Ω",
  "Z_{D} = L/(CR) = 10^{−3}/(10 × 10^{−9} × 10) = ==10 kΩ== (purely resistive).\n• Resonant frequency ≈ 1/(2π√LC) ≈ 50.3 kHz.")
Q("The resonant frequency of a series circuit with L = 10 mH and C = 1 μF is about",
  "1.59 kHz", "10 kHz", "159 Hz", "15.9 kHz",
  "f_{0} = 1/(2π√LC) = 1/(2π√(10^{−8})) = 1/(2π × 10^{−4}) ≈ ==1592 Hz==.")
Q("A series resonant circuit has a resonant frequency of 10 kHz and a quality factor of 50. Its bandwidth is",
  "200 Hz", "500 Hz", "20 Hz", "5 kHz",
  "BW = f_{0}/Q = 10000/50 = ==200 Hz==.\n• Half-power frequencies ≈ f_{0} ± BW/2 = 9.9 kHz and 10.1 kHz.")
Q("A series RLC circuit operated at a frequency above its resonant frequency behaves as",
  "An inductive circuit, with current lagging the voltage", "A capacitive circuit, with current leading", "A purely resistive circuit", "An open circuit",
  "Above f_{0}: X_{L} > X_{C} → net reactance inductive → ==current lags==.\n• Below f_{0}: capacitive. At f_{0}: resistive.")
Q("At the instant t = 0^{+} after a switch is closed, an initially uncharged capacitor behaves as",
  "A short circuit", "An open circuit", "A current source", "A resistor of value 1/C",
  "Capacitor voltage cannot change instantly: v_{C}(0^{+}) = 0 → it acts like a ==short circuit==.\n• At t → ∞ (DC): capacitor → open circuit.\n• Uncharged inductor at t = 0^{+}: open circuit.")
Q("For a series RLC circuit with L = 0.1 H and C = 10 μF, the value of R that gives critical damping is",
  "200 Ω", "100 Ω", "50 Ω", "400 Ω",
  "Critical damping: R = 2√(L/C) = 2√(0.1/10^{−5}) = 2√10^{4} = ==200 Ω==.\n• R < 200 Ω → underdamped (oscillatory); R > 200 Ω → overdamped.")
Q("The characteristic equation of a circuit is s^{2} + 4s + 8 = 0. Its natural response is",
  "Underdamped (decaying oscillation)", "Critically damped", "Overdamped", "Undamped (sustained oscillation)",
  "Roots = −2 ± j2 (complex with negative real part) → ==underdamped==.\n• ζ = 4/(2√8) = 0.707 < 1.")
Q("In the s-domain, an inductor L carrying an initial current I_{0} is represented by an impedance sL in series with a voltage source of",
  "L I_{0}", "I_{0}/s", "L I_{0}/s", "I_{0}/(sL)",
  "v = L di/dt → V(s) = sL I(s) − L i(0). So sL in series with a source of value ==L I_{0}==.\n• Equivalent parallel form: sL in parallel with a current source I_{0}/s.")
Q("Short-circuit admittance parameters of a two-port network are the",
  "y-parameters", "z-parameters", "h-parameters", "ABCD parameters",
  "y-parameters are measured with ports shorted (V_{1} = 0 or V_{2} = 0) → ==y-parameters==.\n• z: open-circuit; h: hybrid (transistor models); ABCD: transmission (cascading).")
Q("For a two-port network to be reciprocal, the transmission (ABCD) parameters must satisfy",
  "AD − BC = 1", "A = D", "B = C", "AD + BC = 1",
  "Reciprocity: ==AD − BC = 1== (z_{12} = z_{21}, y_{12} = y_{21}, h_{12} = −h_{21}).\n• Symmetry: A = D.")
Q("When two two-port networks are connected in series (inputs in series and outputs in series), the overall parameters are obtained by adding their",
  "z-parameters", "y-parameters", "ABCD parameters", "h-parameters",
  "Series connection → the same current flows, voltages add → ==[z] = [z]_{1} + [z]_{2}==.\n• Parallel → add y; cascade → multiply ABCD; series–parallel → add h.")
Q("In a balanced delta-connected load, the phase current is 10 A. The line current is about",
  "17.32 A", "10 A", "5.77 A", "30 A",
  "Delta: I_{L} = √3 I_{ph} = ==17.32 A==, and V_{L} = V_{ph}.\n• Line current lags the corresponding phase current by 30°.")
Q("A balanced 3-phase load draws 10 A from a 415 V supply at 0.8 power factor. The total power is about",
  "5.75 kW", "3.32 kW", "9.96 kW", "4.15 kW",
  "P = √3 V_{L} I_{L} cos φ = 1.732 × 415 × 10 × 0.8 ≈ ==5.75 kW==.")
Q("In the two-wattmeter method, if the balanced load is purely inductive (pf = 0), the two wattmeter readings are",
  "Equal in magnitude and opposite in sign", "Both zero", "Equal and positive", "One zero and the other maximum",
  "W_{1} = V_{L}I_{L} cos(30° − φ), W_{2} = V_{L}I_{L} cos(30° + φ). For φ = 90°: W_{1} = +½V_{L}I_{L}, W_{2} = −½V_{L}I_{L} → ==equal and opposite== (total P = 0).\n• pf = 0.5 → one reads zero; pf = 1 → both equal.")
Q("In a balanced 3-phase, 4-wire star system, the current in the neutral wire is",
  "Zero", "Equal to the line current", "√3 times the line current", "Three times the line current",
  "Three equal currents 120° apart add to ==zero==, so the neutral carries no current.\n• It carries current only for unbalanced loads.")
Q("The fundamental tie-set (loop) matrix of a network graph is used to write",
  "KVL equations", "KCL equations", "Ohm's law equations", "Power balance equations",
  "Each fundamental loop is formed by one link and tree branches → ==KVL==.\n• Fundamental cut-set matrix → KCL.")
Q("The energy stored in a 0.5 H inductor carrying a current of 4 A is",
  "4 J", "2 J", "8 J", "1 J",
  "W = ½LI^{2} = ½ × 0.5 × 16 = ==4 J== (stored in the magnetic field).")
Q("Capacitors of 4 μF and 12 μF are connected in series. The equivalent capacitance is",
  "3 μF", "16 μF", "8 μF", "0.33 μF",
  "Series: C = C_{1}C_{2}/(C_{1} + C_{2}) = 48/16 = ==3 μF==.\n• Capacitors in series combine like resistors in parallel.")
Q("The form factor of a square wave is",
  "1", "1.11", "1.414", "1.155",
  "Square wave: RMS = average = V_{m} → form factor = ==1== (peak factor also 1).\n• Sine: FF = 1.11, PF = 1.414.\n• Triangle: FF = 1.155, PF = 1.732.")
Q("In a 3-phase star connection with phase sequence RYB, the line voltage V_{RY}",
  "Leads the phase voltage V_{R} by 30°", "Lags V_{R} by 30°", "Is in phase with V_{R}", "Leads V_{R} by 120°",
  "V_{RY} = V_{R} − V_{Y} = √3 V_{ph} ∠30° → ==leads V_{R} by 30°==.\n• Star: V_{L} = √3 V_{ph}, I_{L} = I_{ph}.")
Q("The Thevenin resistance of a circuit that contains a dependent source is best found by",
  "Applying a test source at the terminals with independent sources killed and finding V_{test}/I_{test}", "Killing all sources including the dependent source",
  "Shorting the terminals and measuring voltage", "Adding all the resistances in series",
  "Dependent sources must stay active. ==R_{th} = V_{test}/I_{test}==, or R_{th} = V_{oc}/I_{sc}.\n• A circuit with only dependent sources has V_{th} = 0.")
Q("A resistance of 10 Ω and an inductive reactance of 10 Ω are in series across an AC supply. The power factor is",
  "0.707 lagging", "0.5 lagging", "1", "0.707 leading",
  "|Z| = √(100 + 100) = 14.14 Ω → pf = R/|Z| = ==0.707 lagging== (φ = 45°).")
Q("The time constant of a series RC circuit is the time taken by the capacitor voltage to reach, on charging,",
  "63.2 % of its final value", "36.8 % of its final value", "50 % of its final value", "100 % of its final value",
  "v_{C} = V(1 − e^{−t/τ}); at t = τ, v_{C} = 0.632 V → ==63.2 %==.\n• On discharge it falls to 36.8 % in one τ.\n• Practically settled after 5τ (99.3 %).")
Q("The h-parameter h_{21} of a two-port network represents the",
  "Short-circuit forward current gain", "Open-circuit reverse voltage gain", "Short-circuit input impedance", "Open-circuit output admittance",
  "h_{21} = I_{2}/I_{1} with V_{2} = 0 → ==short-circuit forward current gain== (h_{fe} of a transistor).\n• h_{11}: input impedance (Ω); h_{12}: reverse voltage gain; h_{22}: output admittance (S).")


# ============================================================ 2. Electric & Magnetic Fields
section("Electric & Magnetic Fields")
Q("Two point charges of +4 μC and +16 μC are placed 0.6 m apart in air, as shown. The point on the line joining them where the electric field is zero lies at a distance of",
  "0.2 m from the 4 μC charge", "0.4 m from the 4 μC charge", "0.3 m from the 4 μC charge", "0.2 m from the 16 μC charge",
  "At the null point the two fields are equal: 4/x^{2} = 16/(0.6 − x)^{2} → 0.6 − x = 2x → x = ==0.2 m from the 4 μC charge==.\n• For like charges the null point lies between them, nearer the smaller charge.", fig="e_charges")
Q("Four equal charges of +1 nC sit at the corners of a square of side √2 m, as shown. The electric potential at the centre O is",
  "36 V", "9 V", "0 V", "18 V",
  "Distance from each corner to centre = half diagonal = (√2 × √2)/2 = 1 m.\nV = 4 × 9 × 10^{9} × 10^{−9}/1 = ==36 V== (potential is a scalar and adds directly).\n• The electric field at O is zero by symmetry.", fig="e_square")
Q("For the magnetic circuit shown (core of very high permeability, air gap 1 mm, 500 turns, 2 A), the flux density in the air gap is about",
  "1.26 T", "0.63 T", "2.51 T", "0.126 T",
  "With μ_{r} → ∞, all the mmf appears across the gap: H_{g} = NI/l_{g} = 1000/10^{−3} = 10^{6} A/m.\nB = μ_{0}H = 4π × 10^{−7} × 10^{6} ≈ ==1.26 T==.\n• Inductance L = N^{2}μ_{0}A/l_{g} = 0.314 H.", fig="e_gap")
Q("Two long parallel conductors 0.1 m apart in air each carry 100 A in the same direction, as shown. The force between them per metre length is",
  "0.02 N/m, attractive", "0.02 N/m, repulsive", "0.2 N/m, attractive", "0.002 N/m, repulsive",
  "F/l = μ_{0}I_{1}I_{2}/(2πd) = 2 × 10^{−7} × 100 × 100/0.1 = ==0.02 N/m==; currents in the same direction → ==attraction==.\n• This relation defines the ampere (2 × 10^{−7} N/m at 1 m, 1 A).", fig="e_wires")
Q("The two coils shown are connected in series with the dotted ends as marked. With L_{1} = 2 H, L_{2} = 8 H and coefficient of coupling 0.75, the total inductance is",
  "16 H", "4 H", "10 H", "13 H",
  "M = k√(L_{1}L_{2}) = 0.75 × 4 = 3 H.\nCurrent enters both dotted ends → series aiding: L = L_{1} + L_{2} + 2M = 2 + 8 + 6 = ==16 H==.\n• Series opposing: L_{1} + L_{2} − 2M = 4 H.", fig="e_coupled")
Q("In the coupled circuit shown, the current in coil 1 is i_{1} = 10 sin 100t A and the mutual inductance is 0.2 H. The peak value of the open-circuit voltage v_{2} is",
  "200 V", "20 V", "2 V", "2000 V",
  "v_{2} = M di_{1}/dt = 0.2 × 10 × 100 cos 100t = 200 cos 100t V → peak ==200 V==.\n• Dot rule: current entering a dotted end makes the other dotted end positive.", fig="e_mutual")
Q("In the B–H (hysteresis) loop shown, the points P and Q represent respectively",
  "Retentivity (residual flux density) and coercive force", "Saturation and permeability", "Coercive force and retentivity", "Permeability and hysteresis loss",
  "P (on the B-axis, H = 0) = ==residual flux density (retentivity)==; Q (on the H-axis, B = 0) = ==coercive force==.\n• Area of the loop ∝ hysteresis loss per cycle.\n• Soft iron: narrow loop (transformers); hard steel: wide loop (permanent magnets).", fig="e_bh")
Q("The parallel-plate capacitor shown has two dielectric layers between the plates. Its capacitance is about",
  "885 pF", "1770 pF", "443 pF", "590 pF",
  "Layers in series: C = ε_{0}A/(d_{1}/ε_{r1} + d_{2}/ε_{r2}) = 8.854 × 10^{−12} × 0.1/(0.5 × 10^{−3} + 0.5 × 10^{−3}).\nC = 8.854 × 10^{−13}/10^{−3} ≈ ==885 pF==.", fig="e_dielec")
Q("The straight conductor shown, 2 m long, moves at 4 m/s at right angles to a uniform field of 0.5 T. The EMF induced in it is",
  "4 V", "1 V", "16 V", "0.25 V",
  "e = Blv = 0.5 × 2 × 4 = ==4 V== (dynamically induced EMF).\n• Direction by Fleming's right-hand rule.", fig="e_moving")
Q("Two point charges of 4 μC and −6 μC are 0.3 m apart in air. The force between them is",
  "2.4 N, attractive", "2.4 N, repulsive", "0.72 N, attractive", "24 N, attractive",
  "F = 9 × 10^{9} × 4 × 10^{−6} × 6 × 10^{−6}/0.09 = 0.216/0.09 = ==2.4 N==; unlike charges → attraction.")
Q("If the distance between two point charges is halved, the force between them becomes",
  "Four times", "Twice", "Half", "One-fourth",
  "Coulomb's law F ∝ 1/r^{2} → r/2 gives ==4 times== the force.")
Q("Two charges placed in a medium of relative permittivity 4 experience, compared with the same charges in air at the same distance, a force that is",
  "One-fourth", "Four times", "Same", "Sixteen times",
  "F = Q_{1}Q_{2}/(4πε_{0}ε_{r}r^{2}) → ==one-fourth== for ε_{r} = 4.")
Q("The electric field intensity at a distance of 3 m from a point charge of 2 nC in free space is",
  "2 V/m", "6 V/m", "18 V/m", "0.67 V/m",
  "E = 9 × 10^{9} × 2 × 10^{−9}/9 = ==2 V/m==.")
Q("The potential at a distance of 0.5 m from a point charge of 5 nC in air is",
  "90 V", "180 V", "45 V", "22.5 V",
  "V = Q/(4πε_{0}r) = 9 × 10^{9} × 5 × 10^{−9}/0.5 = ==90 V==.\n• V ∝ 1/r, while E ∝ 1/r^{2}.")
Q("An infinitely long line charge of 20 nC/m lies in free space. The electric field at a perpendicular distance of 2 m from it is",
  "180 V/m", "90 V/m", "360 V/m", "45 V/m",
  "E = λ/(2πε_{0}r) = 2 × 9 × 10^{9} × 20 × 10^{−9}/2 = ==180 V/m==.\n• Line charge: E ∝ 1/r.")
Q("Two large parallel plates carry surface charge densities +ρ_{s} and −ρ_{s}. The electric field in the space between them is",
  "ρ_{s}/ε_{0}", "ρ_{s}/(2ε_{0})", "Zero", "2ρ_{s}/ε_{0}",
  "Each sheet gives ρ_{s}/(2ε_{0}); between the plates the fields add → ==ρ_{s}/ε_{0}==; outside they cancel (zero).\n• A single infinite sheet: ρ_{s}/(2ε_{0}), independent of distance.")
Q("A hollow conducting sphere of radius R carries a charge Q. The potential at any point inside it is",
  "Q/(4πε_{0}R), the same as at the surface", "Zero", "Q/(4πε_{0}r), varying with r", "Infinite at the centre",
  "Inside, E = 0, so no work is done moving a charge → potential is constant = surface value ==Q/(4πε_{0}R)==.\n• Outside: V = Q/(4πε_{0}r), as for a point charge.")
Q("A closed surface encloses charges of +5 μC and −2 μC. The total electric flux (ψ = ∮D·dS) leaving the surface is",
  "3 μC", "7 μC", "5 μC", "−2 μC",
  "Gauss's law: ψ = Q_{enclosed} = 5 − 2 = ==3 μC==.\n• In terms of E: ∮E·dS = Q/ε_{0}.")
Q("The flux density in a region is D = 2x a_{x} + 3y a_{y} + 4z a_{z} C/m^{2}. The volume charge density there is",
  "9 C/m^{3}", "24 C/m^{3}", "0", "2 + 3 + 4 = 9xyz C/m^{3}",
  "Gauss's law in point form: ρ_{v} = ∇·D = ∂(2x)/∂x + ∂(3y)/∂y + ∂(4z)/∂z = ==9 C/m^{3}==.")
Q("The potential in a region is V = 3x^{2}y − 2z volts. The magnitude of the electric field at the point (1, 1, 1) is",
  "7 V/m", "5 V/m", "√13 V/m", "11 V/m",
  "E = −∇V = −(6xy a_{x} + 3x^{2} a_{y} − 2 a_{z}). At (1, 1, 1): E = −6a_{x} − 3a_{y} + 2a_{z}.\n|E| = √(36 + 9 + 4) = ==7 V/m==.")
Q("The work done in moving a charge of 5 μC between two points on an equipotential surface at 100 V is",
  "Zero", "500 μJ", "5 μJ", "100 J",
  "W = Q(V_{B} − V_{A}) = Q × 0 = ==0==. Field lines are perpendicular to equipotential surfaces.")
Q("The potential due to an electric dipole, at a large distance r from it, varies as",
  "1/r^{2}", "1/r", "1/r^{3}", "r",
  "V = p cos θ/(4πε_{0}r^{2}) → ==1/r^{2}==; the dipole field E ∝ 1/r^{3}.")
Q("Under static conditions, the electric field just outside the surface of a perfect conductor is",
  "Normal to the surface, with zero tangential component", "Tangential to the surface", "Zero everywhere", "At 45° to the surface",
  "E inside a conductor is zero, so E_{t} = 0 at the surface; only the ==normal component D_{n} = ρ_{s}== remains.\n• Dielectric–dielectric boundary: E_{t} and D_{n} continuous (no free charge).")
Q("An electric field line passes from a dielectric of ε_{r} = 2 into one of ε_{r} = 6, making 45° with the normal in the first medium. The angle with the normal in the second medium is about",
  "71.6°", "18.4°", "45°", "60°",
  "tan θ_{1}/tan θ_{2} = ε_{r1}/ε_{r2} → tan θ_{2} = tan 45° × 6/2 = 3 → θ_{2} ≈ ==71.6°==.\n• The field bends away from the normal entering the higher-ε medium.")
Q("If the plate area of a parallel-plate capacitor is halved and the gap between the plates is doubled, its capacitance becomes",
  "One-fourth", "Half", "Same", "Four times",
  "C = εA/d → (A/2)/(2d) = ==¼ of the original==.\n• Filling the gap with a dielectric of ε_{r} multiplies C by ε_{r}.")
Q("The capacitance of an isolated metal sphere of radius 18 cm in air is",
  "20 pF", "2 pF", "200 pF", "18 pF",
  "C = 4πε_{0}r = 0.18/(9 × 10^{9}) = ==20 pF==.\n• C ∝ r for an isolated sphere.")
Q("The energy stored per unit volume in an electrostatic field E in a medium of permittivity ε is",
  "½εE^{2}", "εE^{2}", "½εE", "E^{2}/(2ε)",
  "w_{e} = ==½εE^{2}== = ½D·E (J/m^{3}).\n• Magnetic: w_{m} = ½μH^{2} = ½B·H.")
Q("A dielectric has an electric susceptibility of 3. Its relative permittivity is",
  "4", "3", "2", "1/3",
  "ε_{r} = 1 + χ_{e} = ==4==; polarisation P = ε_{0}χ_{e}E.")
Q("For a coaxial cable, C = 2πε/ln(b/a) per metre. If the ratio of outer to inner radius b/a is increased, the capacitance per unit length",
  "Decreases", "Increases", "Remains unchanged", "Becomes zero",
  "ln(b/a) increases → ==C decreases==.\n• Inductance per unit length (μ/2π) ln(b/a) increases.")
Q("Air has a dielectric strength of about 3 kV/mm. The highest voltage that can be applied across a uniform 2 mm air gap between parallel plates without breakdown is about",
  "6 kV", "1.5 kV", "3 kV", "60 kV",
  "Uniform field: E = V/d → V = 3 kV/mm × 2 mm = ==6 kV==.\n• Dielectric strength = maximum field a material withstands without breakdown (air ≈ 3 kV/mm, i.e. 30 kV/cm peak).")
Q("According to the Biot–Savart law, the magnetic field dH due to a current element I dl at a distance r is proportional to",
  "I dl sin θ / r^{2}", "I dl / r", "I dl cos θ / r^{2}", "I dl r^{2}",
  "dH = I dl sin θ/(4πr^{2}) → ==I dl sin θ/r^{2}==.\n• Field is maximum at θ = 90° and zero along the line of the element.")
Q("The magnetic field intensity at a distance of 0.4 m from a long straight conductor carrying 20 A is about",
  "7.96 A/m", "50 A/m", "15.9 A/m", "3.98 A/m",
  "H = I/(2πr) = 20/(2π × 0.4) ≈ ==7.96 A/m==; H ∝ 1/r.\n• B = μ_{0}H = 10 μT in air.")
Q("A circular loop of radius 0.2 m carries 10 A. The flux density at its centre in air is about",
  "31.4 μT", "62.8 μT", "15.7 μT", "3.14 μT",
  "B = μ_{0}I/(2a) = 4π × 10^{−7} × 10/0.4 ≈ ==31.4 μT== (H = I/2a = 25 A/m).")
Q("A 0.5 m long air-cored solenoid has 1000 turns and carries 2 A. The flux density inside it is about",
  "5.03 mT", "2.51 mT", "10.05 mT", "0.5 mT",
  "B = μ_{0}NI/l = 4π × 10^{−7} × 1000 × 2/0.5 ≈ ==5.03 mT==.\n• At the ends of a long solenoid B is half the central value.")
Q("A toroid of mean radius 0.1 m has 500 turns carrying 2 A. The magnetic field intensity inside the core is about",
  "1592 A/m", "10000 A/m", "796 A/m", "3183 A/m",
  "H = NI/(2πr) = 1000/(2π × 0.1) ≈ ==1592 A/m==; the field outside an ideal toroid is zero.")
Q("A closed path encloses two conductors, one carrying 5 A upward and the other 3 A downward. The value of ∮H·dl around the path is",
  "2 A", "8 A", "15 A", "Zero",
  "Ampere's circuital law: ∮H·dl = net current enclosed = 5 − 3 = ==2 A==.\n• Point form: ∇ × H = J.")
Q("The net magnetic flux leaving any closed surface is",
  "Always zero", "Equal to the current enclosed", "Equal to the charge enclosed", "Infinite",
  "Magnetic flux lines are closed loops (no monopoles) → ==∮B·dS = 0== (Maxwell: ∇·B = 0).\n• Compare: ∮D·dS = Q_{enc} (Gauss).")
Q("A conductor 0.6 m long carries 10 A in a uniform field of 0.5 T, at 30° to the field. The force on it is",
  "1.5 N", "3 N", "2.6 N", "0.75 N",
  "F = BIl sin θ = 0.5 × 10 × 0.6 × 0.5 = ==1.5 N==.\n• Direction by Fleming's left-hand rule.")
Q("A charged particle moves with velocity v exactly parallel to a uniform magnetic field B. The magnetic force on it is",
  "Zero", "Maximum", "qvB", "qvB/2",
  "F = q(v × B) = qvB sin 0° = ==0==.\n• Perpendicular entry → circular path of radius r = mv/(qB).\n• The magnetic force never does work (it is always ⊥ v).")
Q("The rule used to find the direction of the EMF induced in a conductor moving in a magnetic field (generator action) is",
  "Fleming's right-hand rule", "Fleming's left-hand rule", "Cork-screw rule", "Ampere's swimming rule",
  "==Right hand → generators==: First finger = Field, thuMb = Motion, seCond finger = induced current/EMF.\n• Left hand → force on a current-carrying conductor (motors).")
Q("The flux linking a coil of 250 turns changes uniformly by 0.06 Wb in 2 s. The EMF induced in the coil is",
  "7.5 V", "15 V", "30 V", "3.75 V",
  "e = N dΦ/dt = 250 × 0.06/2 = ==7.5 V==.")
Q("Lenz's law, which fixes the direction of an induced EMF, is a consequence of the law of conservation of",
  "Energy", "Charge", "Momentum", "Mass",
  "The induced current opposes the change that causes it; otherwise energy would be created from nothing → ==conservation of energy==.\n• It gives the negative sign in e = −N dΦ/dt.")
Q("A magnetic path 0.4 m long has a cross-section of 4 cm^{2} and relative permeability 1000. Its reluctance is about",
  "7.96 × 10^{5} AT/Wb", "7.96 × 10^{8} AT/Wb", "1.26 × 10^{5} AT/Wb", "3.18 × 10^{5} AT/Wb",
  "S = l/(μ_{0}μ_{r}A) = 0.4/(4π × 10^{−7} × 1000 × 4 × 10^{−4}) ≈ ==7.96 × 10^{5} AT/Wb==.\n• Flux = mmf/reluctance (Ohm's law of magnetic circuits).")
Q("A coil of 200 turns is wound on a magnetic circuit of reluctance 4 × 10^{5} AT/Wb. Its self-inductance is",
  "0.1 H", "0.05 H", "1 H", "0.01 H",
  "L = N^{2}/S = 40000/(4 × 10^{5}) = ==0.1 H==.\n• L ∝ N^{2}: doubling the turns makes L four times.")
Q("Two coils have self-inductances of 16 mH and 25 mH and a mutual inductance of 10 mH. The coefficient of coupling is",
  "0.5", "0.4", "0.25", "0.8",
  "k = M/√(L_{1}L_{2}) = 10/√400 = 10/20 = ==0.5==.\n• k = 1 → all flux links both coils; k = 0 → no coupling.")
Q("A material with relative permeability slightly less than one is",
  "Diamagnetic", "Paramagnetic", "Ferromagnetic", "Ferrimagnetic",
  "μ_{r} < 1 (slightly) → ==diamagnetic== (copper, bismuth, water).\n• Paramagnetic: slightly > 1 (aluminium, air).\n• Ferromagnetic: ≫ 1 (iron, nickel, cobalt).")
Q("Eddy current loss in a magnetic core is reduced mainly by",
  "Using thin insulated laminations", "Using a solid core", "Increasing the frequency", "Using hard steel",
  "P_{e} ∝ B_{m}^{2}f^{2}t^{2} → thin ==laminations== (small t) cut the eddy paths.\n• Hysteresis loss (∝ B_{m}^{1.6}f) is reduced by silicon steel with a narrow loop.")
Q("Which Maxwell equation states that a time-varying magnetic field produces a circulating electric field?",
  "∇ × E = −∂B/∂t", "∇·D = ρ_{v}", "∇·B = 0", "∇ × H = J",
  "==∇ × E = −∂B/∂t== is the point form of Faraday's law.\n• ∇ × H = J + ∂D/∂t adds the displacement current.")
Q("The term ∂D/∂t added by Maxwell to Ampere's law is called the",
  "Displacement current density", "Conduction current density", "Convection current density", "Polarisation current",
  "J_{d} = ∂D/∂t = ==displacement current density==; it is what 'flows' through a capacitor gap and allows electromagnetic waves.")
Q("A charge of 2 C is moved through a potential difference of 50 V. The work done is",
  "100 J", "25 J", "50 J", "200 J",
  "W = QV = 2 × 50 = ==100 J==.\n• 1 volt = 1 joule per coulomb.")
Q("The magnetic flux density inside a material is 1.2 T when the magnetising force is 1000 A/m. The relative permeability of the material is about",
  "955", "1200", "1.2", "9550",
  "μ = B/H = 1.2 × 10^{−3}; μ_{r} = μ/μ_{0} = 1.2 × 10^{−3}/(4π × 10^{−7}) ≈ ==955==.")
# ============================================================ 3. Electrical Machines
section("Electrical Machines")
# ---- figure questions
Q("The torque–slip curve of a 3-phase induction motor is shown. Regions A (from s = 1 to s_{m}) and B (from s_{m} to s = 0) are respectively the",
  "Unstable region and stable region", "Stable region and unstable region", "Braking region and generating region", "Generating region and motoring region",
  "In B (low slip) torque rises as speed falls, so the motor recovers from a load increase → ==stable==. In A, a load increase lowers torque further → ==unstable==.\n• In the stable region T ∝ s (nearly linear); at high slip T ∝ 1/s.\n• Normal running slip: 2–5 %.", fig="m_ts")
Q("The open-circuit characteristic of a DC shunt generator at rated speed is shown, with the tangent drawn at the origin. The critical field resistance is",
  "120 Ω", "240 Ω", "60 Ω", "480 Ω",
  "Critical resistance = slope of the tangent to the OCC through the origin = 240 V/2 A = ==120 Ω==.\n• If the field circuit resistance exceeds this value, the generator will not build up voltage.", fig="m_occ")
Q("The speed–torque characteristics of three DC motors are shown. Curves 1, 2 and 3 correspond respectively to",
  "Series, shunt and cumulative compound motors", "Shunt, series and compound motors", "Compound, shunt and series motors", "Series, compound and shunt motors",
  "1: speed falls steeply, very high at light load → ==series==.\n2: almost constant speed → ==shunt==.\n3: between the two → ==cumulative compound==.\n• Series motor: T ∝ I_{a}^{2}, never start on no load.", fig="m_dcchar")
Q("The inverted V-curve (power factor versus field current) of a synchronous motor at constant load is shown. In regions X and Y the motor operates at",
  "Lagging pf (under-excited) and leading pf (over-excited)", "Leading pf and lagging pf", "Unity pf in both", "Lagging pf in both",
  "Left of the peak the field is weak, so the motor draws magnetising (lagging) current → ==under-excited, lagging==. Right of the peak → ==over-excited, leading==.\n• The peak (pf = 1) is at normal excitation; the V-curve (I_{a} vs I_{f}) has its minimum there.", fig="m_invv")
Q("In the approximate equivalent circuit of a transformer shown, R_{0} and X_{0} represent",
  "The core-loss component and the magnetising component of the no-load current", "The winding resistance and leakage reactance", "The copper loss and the leakage flux", "The load resistance and reactance",
  "The shunt branch carries the no-load current: R_{0} → ==core (iron) loss==, X_{0} → ==magnetising== current. Both are found from the open-circuit test.\n• R_{1}, X_{1} (series) are found from the short-circuit test.", fig="m_eqc")
Q("The efficiency curve of a transformer shown has its maximum at 60 % of full load. If the full-load copper loss is 500 W, the iron loss is",
  "180 W", "300 W", "500 W", "833 W",
  "η is maximum when copper loss = iron loss: x^{2} P_{cu,FL} = P_{i} → P_{i} = 0.6^{2} × 500 = ==180 W==.\n• Load at η_{max} = full load × √(P_{i}/P_{cu,FL}).", fig="m_eff")
Q("The DC shunt motor shown takes 42 A from a 220 V supply. Its back EMF is",
  "212 V", "220 V", "211.6 V", "228 V",
  "I_{sh} = 220/110 = 2 A → I_{a} = 42 − 2 = 40 A.\nE_{b} = V − I_{a}R_{a} = 220 − 40 × 0.2 = ==212 V==.", fig="m_shunt")
Q("The equivalent circuit of an induction motor per phase is shown. The value of the load resistance R_{2}′(1 − s)/s that represents mechanical output is",
  "4.75 Ω", "5 Ω", "0.25 Ω", "0.0125 Ω",
  "R_{2}′(1 − s)/s = 0.25 × 0.95/0.05 = 0.25 × 19 = ==4.75 Ω==.\n• Power in this resistance = gross mechanical power = (1 − s) × air-gap power.", fig="m_imeq")
# ---- transformers
Q("A transformer winding of 200 turns is supplied at 50 Hz and carries a maximum core flux of 5 mWb. The RMS EMF induced in the winding is",
  "222 V", "314 V", "157 V", "444 V",
  "E = 4.44 f N Φ_{m} = 4.44 × 50 × 200 × 0.005 = ==222 V==.\n• Voltage per turn = 1.11 V.")
Q("A 2200/220 V single-phase transformer has 1000 turns on the primary. The number of secondary turns is",
  "100", "10", "1000", "10000",
  "N_{2} = N_{1} × V_{2}/V_{1} = 1000 × 220/2200 = ==100==.\n• Current ratio is the inverse: I_{2}/I_{1} = N_{1}/N_{2} = 10.")
Q("The full-load current on the secondary of a 10 kVA, 2000/200 V single-phase transformer is",
  "50 A", "5 A", "500 A", "20 A",
  "I_{2} = 10000/200 = ==50 A==; I_{1} = 10000/2000 = 5 A.")
Q("A 200 kVA transformer has an iron loss of 1 kW and a full-load copper loss of 4 kW. Maximum efficiency occurs at a load of",
  "100 kVA", "50 kVA", "200 kVA", "141 kVA",
  "x = √(P_{i}/P_{cu,FL}) = √(1/4) = 0.5 → load = 0.5 × 200 = ==100 kVA==.")
Q("A 250 kVA transformer has an iron loss of 2 kW and a full-load copper loss of 3 kW. Its full-load efficiency at 0.8 pf is about",
  "97.56 %", "98.8 %", "96.2 %", "97.0 %",
  "Output = 250 × 0.8 = 200 kW; losses = 2 + 3 = 5 kW.\nη = 200/205 = ==97.56 %==.")
Q("A transformer has a per-unit resistance of 0.02 and per-unit reactance of 0.03. Its approximate voltage regulation at 0.8 pf lagging is",
  "3.4 %", "1.6 %", "5 %", "0.2 %",
  "Regulation ≈ ε_{r} cos φ + ε_{x} sin φ = 2 × 0.8 + 3 × 0.6 = ==3.4 %==.\n• For leading pf: ε_{r} cos φ − ε_{x} sin φ (can be negative).")
Q("The voltage regulation of a transformer is zero when the load power factor is",
  "Leading, with tan φ = R/X", "Lagging, with tan φ = R/X", "Unity", "Zero lagging",
  "ε_{r} cos φ − ε_{x} sin φ = 0 → ==tan φ = R/X, leading pf==.\n• Regulation is maximum at a lagging pf with tan φ = X/R.")
Q("If both the voltage and the frequency applied to a transformer are increased by 10 % (V/f constant), the eddy current loss increases by about",
  "21 %", "10 %", "0 %", "33 %",
  "V/f constant → B_{m} constant. P_{e} ∝ B_{m}^{2}f^{2} → 1.1^{2} = 1.21 → ==21 % increase==; hysteresis loss (∝ f) rises by 10 %.")
Q("For two single-phase transformers to be connected in parallel, the condition that must be satisfied without exception is",
  "Correct polarity", "Equal kVA ratings", "Equal X/R ratios", "Identical size",
  "Wrong ==polarity== makes a dead short circuit through the windings.\n• Desirable: same voltage ratio, same % impedance and X/R ratio.\n• 3-phase: also same phase sequence and same phase shift (vector group).")
Q("Two transformers rated 600 kVA and 400 kVA with equal per-unit impedances share a total load of 500 kVA. Their loads are",
  "300 kVA and 200 kVA", "250 kVA and 250 kVA", "200 kVA and 300 kVA", "350 kVA and 150 kVA",
  "With equal p.u. impedance, load divides in proportion to rating: 500 × 600/1000 = ==300 kVA== and 200 kVA.\n• Load shared is inversely proportional to the ohmic impedance.")
Q("An auto-transformer steps 500 V down to 400 V. The saving in copper compared with a two-winding transformer of the same output is",
  "80 %", "20 %", "50 %", "25 %",
  "k = V_{2}/V_{1} = 400/500 = 0.8. Copper in auto-transformer = (1 − k) × two-winding → ==saving = k = 80 %==.\n• Saving is large when the ratio is close to 1.\n• Drawback: no electrical isolation.")
Q("Three 50 kVA single-phase transformers are connected in delta–delta. If one is taken out for repair (open delta), the load that can still be supplied is about",
  "86.6 kVA", "100 kVA", "150 kVA", "50 kVA",
  "Open-delta capacity = √3 × 50 = ==86.6 kVA== = 57.7 % of 150 kVA.\n• Utilisation of the two remaining units = 86.6 %.")
Q("In a Dyn11 transformer, the secondary (LV) line voltage",
  "Leads the primary line voltage by 30°", "Lags the primary line voltage by 30°", "Is in phase with the primary", "Is 180° out of phase with the primary",
  "'11' = 11 o'clock position → LV leads HV by ==30°==; D = HV delta, y = LV star, n = neutral brought out.\n• Dyn1: LV lags by 30°.")
Q("The Scott connection of transformers is used to",
  "Convert a 3-phase supply to a 2-phase supply", "Convert 3-phase to single phase", "Convert 3-phase to 6-phase for rectifiers", "Connect two transformers in parallel",
  "Two single-phase transformers (main and teaser) give ==3-phase → 2-phase== (e.g. for electric furnaces).\n• The teaser primary is tapped at 86.6 % (√3/2) of the main primary turns.")
Q("Transformers are rated in kVA rather than kW because",
  "Their losses depend on voltage and current, not on the load power factor", "They never feed resistive loads", "kVA is a smaller unit", "Their output does not depend on current",
  "Copper loss depends on current and iron loss on voltage; neither depends on pf → ==rating in kVA==.")
Q("A delta-connected tertiary winding is provided in a star–star transformer mainly to",
  "Provide a path for third-harmonic currents and stabilise the neutral", "Increase the output voltage", "Reduce copper loss", "Improve cooling",
  "Third-harmonic magnetising currents circulate in the delta, so the phase voltages stay sinusoidal and unbalanced loads are handled → ==suppresses third harmonics, stabilises neutral==.")
Q("A transformer has a full-load copper loss of 900 W. At half load, its copper loss is",
  "225 W", "450 W", "900 W", "112.5 W",
  "Copper loss ∝ (load)^{2} → (0.5)^{2} × 900 = ==225 W==; iron loss stays constant at all loads.")
Q("Compared with a core-type transformer, a shell-type transformer has",
  "Windings surrounded by the core, giving better mechanical support and less leakage", "Windings on two separate limbs only", "No laminations", "More leakage flux",
  "In the shell type the core surrounds the windings (sandwich coils) → ==better short-circuit strength, low leakage==; used for low-voltage, high-current work.\n• Core type: windings surround the core; easier insulation for high voltages.")
# ---- DC machines
Q("A 4-pole DC generator has 600 armature conductors and a flux of 20 mWb per pole, running at 1000 rpm. The generated EMF with lap winding and with wave winding are respectively",
  "200 V and 400 V", "400 V and 200 V", "200 V and 200 V", "100 V and 400 V",
  "E = PΦZN/(60A). Lap (A = P = 4): 4 × 0.02 × 600 × 1000/240 = ==200 V==. Wave (A = 2): ==400 V==.\n• Lap → high current, low voltage; wave → high voltage, low current.")
Q("In a DC generator, armature reaction shifts the magnetic neutral axis",
  "In the direction of rotation", "Against the direction of rotation", "By 90° electrical always", "Not at all",
  "Cross-magnetising armature mmf distorts the main field → MNA moves ==forward (with rotation)== in a generator, backward in a motor.\n• Effects: cross-magnetising and demagnetising (when brushes are shifted).")
Q("Interpoles in a DC machine are connected",
  "In series with the armature, to improve commutation", "In parallel with the field, to increase flux", "In series with the shunt field", "Across the brushes",
  "Interpole mmf must follow the load current, so they are ==in series with the armature==; they neutralise reactance voltage in the commutating zone.\n• Compensating windings (in pole faces) cancel cross-magnetising reaction under the poles.")
Q("A DC shunt generator delivers 50 A at 220 V. Its armature resistance is 0.1 Ω and field resistance 110 Ω. The generated EMF is",
  "225.2 V", "225 V", "220 V", "214.8 V",
  "I_{sh} = 220/110 = 2 A → I_{a} = 50 + 2 = 52 A.\nE_{g} = V + I_{a}R_{a} = 220 + 5.2 = ==225.2 V==.\n• Generator: E = V + I_{a}R_{a}; motor: E_{b} = V − I_{a}R_{a}.")
Q("Which of the following is NOT a reason for a self-excited DC shunt generator failing to build up voltage?",
  "The generator is running on no load (external load disconnected)", "There is no residual magnetism in the poles", "The field winding connection is reversed relative to the residual flux", "The field circuit resistance is above the critical value",
  "Build-up needs residual flux, correct field polarity, field resistance below critical and speed above critical. ==Being on no load does not prevent build-up== (a very low load resistance does).")
Q("A DC shunt motor runs at 1000 rpm with a back EMF of 200 V. If the flux is reduced to 80 % and the back EMF becomes 180 V, the new speed is",
  "1125 rpm", "900 rpm", "1250 rpm", "720 rpm",
  "N ∝ E_{b}/Φ → N_{2} = 1000 × (180/200)/0.8 = ==1125 rpm==.\n• Weakening the field raises the speed.")
Q("A DC motor develops a back EMF of 220 V with an armature current of 50 A at 1000 rpm. The torque developed is about",
  "105 N·m", "11 N·m", "110 N·m", "52.5 N·m",
  "P = E_{b}I_{a} = 11 kW; ω = 2π × 1000/60 = 104.7 rad/s.\nT = 11000/104.7 ≈ ==105 N·m==.\n• T = 9.55 P/N.")
Q("Before magnetic saturation, the torque of a DC series motor is proportional to",
  "The square of the armature current", "The armature current", "The square root of the armature current", "The inverse of the armature current",
  "Φ ∝ I_{a} → T ∝ ΦI_{a} ∝ ==I_{a}^{2}==; after saturation T ∝ I_{a}.\n• Shunt motor: T ∝ I_{a}.")
Q("Field-flux control of a DC shunt motor gives",
  "Speeds above the rated speed, at nearly constant power", "Speeds below the rated speed, at constant torque", "Speeds only below the base speed", "No change in speed",
  "Reducing Φ raises N → ==above base speed, constant power== (torque falls as speed rises).\n• Armature voltage control → below base speed, constant torque.")
Q("The test in which two identical DC shunt machines are mechanically coupled and electrically connected so that one works as motor and the other as generator is",
  "Hopkinson's (back-to-back) test", "Swinburne's test", "Brake test", "Field's test",
  "==Hopkinson's test== needs power only for the losses, so large machines can be tested at full load.\n• Field's test: for two identical series machines.")
Q("A 220 V DC shunt motor has an armature resistance of 0.5 Ω and a rated armature current of 20 A. The external resistance needed to limit the starting armature current to twice the rated value is",
  "5 Ω", "5.5 Ω", "11 Ω", "10.5 Ω",
  "At start E_{b} = 0 → total R = 220/40 = 5.5 Ω → external R = 5.5 − 0.5 = ==5 Ω==.\n• Without a starter, the current would be 220/0.5 = 440 A.")
Q("A DC machine has maximum efficiency when",
  "Variable (copper) losses equal the constant losses", "Copper loss is zero", "Iron loss is zero", "Armature current is maximum",
  "dη/dI = 0 gives ==I_{a}^{2}R_{a} = constant losses==.")
Q("Dummy coils are sometimes used in the armature winding of DC machines to",
  "Give mechanical balance when the number of slots does not suit a wave winding", "Improve commutation", "Reduce armature reaction", "Increase the EMF",
  "Unused (==dummy==) coils keep the armature mechanically balanced in a wave winding; they are not connected to the commutator.\n• Equaliser rings are used in lap winding to avoid circulating currents.")
Q("The back EMF of a DC motor",
  "Opposes the applied voltage and automatically regulates the armature current", "Aids the applied voltage", "Is zero at rated speed", "Is independent of speed",
  "E_{b} = PΦZN/(60A) opposes V; I_{a} = (V − E_{b})/R_{a} adjusts itself to the load → ==self-regulating==.\n• At start E_{b} = 0, hence the need for a starter.")
# ---- induction machines
Q("A 4-pole, 50 Hz induction motor runs at 1440 rpm. The slip and the frequency of rotor currents are",
  "0.04 and 2 Hz", "0.04 and 48 Hz", "0.4 and 20 Hz", "0.96 and 2 Hz",
  "N_{s} = 120 × 50/4 = 1500 rpm → s = 60/1500 = 0.04.\nf_{r} = sf = ==2 Hz== → ==0.04 and 2 Hz==.")
Q("The air-gap power of an induction motor is 25 kW at a slip of 3 %. The rotor copper loss is",
  "750 W", "24.25 kW", "250 W", "1.5 kW",
  "Rotor copper loss = s × P_{g} = 0.03 × 25000 = ==750 W==; gross mechanical power = 24.25 kW.\n• P_{g} : P_{cu2} : P_{m} = 1 : s : (1 − s).")
Q("A 6-pole, 50 Hz induction motor has rotor resistance 0.2 Ω and standstill reactance 1 Ω per phase. The speed at which maximum torque occurs is",
  "800 rpm", "200 rpm", "1000 rpm", "960 rpm",
  "s_{m} = R_{2}/X_{2} = 0.2 → N = N_{s}(1 − s_{m}) = 1000 × 0.8 = ==800 rpm==.")
Q("The maximum torque developed by a 3-phase induction motor",
  "Is independent of rotor resistance", "Is directly proportional to rotor resistance", "Is inversely proportional to rotor resistance", "Is proportional to the square of rotor resistance",
  "T_{max} = kE_{2}^{2}/(2X_{2}) → ==independent of R_{2}==; only the slip at which it occurs (s_{m} = R_{2}/X_{2}) changes.\n• Starting torque is maximum when R_{2} = X_{2}.")
Q("If the supply voltage of an induction motor falls to 80 % of rated value, the torque at a given slip becomes",
  "64 % of the original", "80 % of the original", "89 % of the original", "40 % of the original",
  "T ∝ V^{2} → 0.8^{2} = ==0.64==.")
Q("Compared with direct-on-line starting, a star–delta starter reduces the starting line current and starting torque to",
  "One-third of the DOL values", "One-half of the DOL values", "1/√3 of the DOL values", "Two-thirds of the DOL values",
  "Phase voltage falls to 1/√3 → phase current 1/√3; line current in star vs delta → ==1/3==; torque ∝ V^{2} → ==1/3==.\n• Used for delta-run motors only.")
Q("An auto-transformer starter with a 60 % tapping is used for an induction motor. The starting torque, as a fraction of the DOL starting torque, is",
  "0.36", "0.6", "0.77", "0.18",
  "Motor voltage = 0.6 V → T_{st} ∝ V^{2} = ==0.36== of DOL; supply line current is also 0.36 of DOL.")
Q("Rotor resistance starting is possible only for",
  "Slip-ring (wound-rotor) induction motors", "Squirrel-cage induction motors", "Synchronous motors", "Single-phase induction motors",
  "External resistance can be inserted only through slip rings → ==wound-rotor motors==; it raises starting torque and reduces starting current.")
Q("Crawling of a squirrel-cage induction motor (running stably at about 1/7 of synchronous speed) is caused by",
  "The 7th space harmonic in the air-gap flux", "The 3rd time harmonic in the supply", "Too large an air gap", "High rotor resistance",
  "The 7th harmonic field rotates at N_{s}/7 and produces an asynchronous torque dip → ==crawling==.\n• Cogging (failure to start) occurs when stator and rotor slot numbers are equal; skewing the rotor slots reduces both.")
Q("The no-load and blocked-rotor tests on an induction motor are used to obtain the",
  "Parameters of the equivalent circuit and the circle diagram", "Speed–torque curve directly by loading", "Winding temperature rise", "Insulation resistance",
  "No-load test → core + friction losses, magnetising branch. Blocked-rotor test → copper loss, R_{eq}, X_{eq} → ==equivalent circuit and circle diagram==.")
Q("The magnetic field produced by a balanced 3-phase current in a 3-phase winding is",
  "Of constant magnitude (1.5 Φ_{m}) rotating at synchronous speed", "Pulsating along a fixed axis", "Of varying magnitude rotating at slip speed", "Stationary in space",
  "Resultant flux = ==1.5 Φ_{m}== rotating at N_{s} = 120f/P.\n• A single-phase winding gives a pulsating field (two half-amplitude rotating fields).")
Q("A 400 V, 50 Hz induction motor is run under constant V/f control. To operate it at 25 Hz, the supply voltage should be about",
  "200 V", "400 V", "100 V", "800 V",
  "V/f = 400/50 = 8 V/Hz → V = 8 × 25 = ==200 V==. This keeps the air-gap flux constant.\n• At very low f a small voltage boost is added to cover the stator IR drop.")
Q("In a double-cage induction motor, the outer cage has",
  "High resistance and low reactance, giving high starting torque", "Low resistance and high reactance", "Low resistance and low reactance", "High resistance and high reactance",
  "At start (f_{r} = f) current flows mainly in the outer cage (==high R, low X==) → high starting torque; at running speed the inner low-R cage carries the current → good efficiency.")
Q("A linear induction motor has a pole pitch of 0.25 m and is fed at 50 Hz. Its synchronous linear speed is",
  "25 m/s", "12.5 m/s", "50 m/s", "100 m/s",
  "v_{s} = 2τf = 2 × 0.25 × 50 = ==25 m/s== (independent of the number of poles).\n• Used in transport (maglev, conveyors); large air gap → low pf and efficiency.")
Q("A capacitor-start single-phase induction motor is preferred for compressors and pumps because",
  "The capacitor makes the auxiliary current lead by nearly 90°, giving high starting torque", "It has no starting winding", "It runs at synchronous speed", "It takes no starting current",
  "Phase displacement between main and auxiliary currents near 90° → ==high starting torque== (3–4.5 × full load).\n• A centrifugal switch disconnects the auxiliary winding at about 75 % speed.")
Q("The shaded-pole induction motor is used for small fans and hair dryers because it",
  "Is simple and cheap, though its starting torque and efficiency are low", "Has a very high starting torque", "Can be easily reversed", "Has a very high efficiency",
  "Shading coils give a weak moving field → ==low starting torque, low efficiency, but very cheap and rugged==; direction is fixed by the shading position.")
Q("A motor that can run on both AC and DC supply is the",
  "Universal (AC series) motor", "Capacitor-run motor", "Shaded-pole motor", "Reluctance motor",
  "A series motor's field and armature currents reverse together, so torque stays one way → ==universal motor== (mixers, drills, vacuum cleaners; high speed).")
Q("A hysteresis motor is suitable for clocks and record players because it",
  "Runs at synchronous speed quietly, with a constant torque from standstill", "Has very high starting current", "Needs DC excitation", "Runs below synchronous speed",
  "Hysteresis torque is nearly constant from start to N_{s} → ==smooth, noiseless synchronous running==.\n• Reluctance motor: synchronous speed, salient rotor, no DC excitation.")
Q("An induction machine works as an induction generator when",
  "It is driven above synchronous speed (negative slip) and supplied with reactive power", "It runs below synchronous speed", "Its rotor is locked", "Its slip is between 0 and 1",
  "s < 0 → power flows back to the supply → ==generator==; magnetising (reactive) power must come from the grid or capacitors (used in wind turbines).")
Q("The air gap of an induction motor is kept as small as possible in order to",
  "Reduce the magnetising current and improve the power factor", "Increase the starting torque", "Reduce the friction loss", "Increase the speed",
  "Air gap has high reluctance; a small gap needs ==less magnetising current → better pf==.")
Q("Plugging of an induction motor (for quick stopping) is done by",
  "Interchanging two supply leads while the motor is running", "Switching off the supply", "Connecting DC to the stator", "Increasing the rotor resistance",
  "Reversed phase sequence → slip becomes ≈ 2 → strong braking torque → ==plugging==; supply must be cut near zero speed.\n• DC injection = dynamic braking.")
# ---- synchronous machines
Q("An 8-pole alternator runs at 750 rpm. The frequency of the generated EMF is",
  "50 Hz", "60 Hz", "100 Hz", "25 Hz",
  "f = PN/120 = 8 × 750/120 = ==50 Hz==.")
Q("To eliminate the 5th harmonic from the EMF of an alternator, the coil should be short-pitched by",
  "1/5 of the pole pitch (36° electrical)", "1/3 of the pole pitch", "1/7 of the pole pitch", "1/2 of the pole pitch",
  "cos(5α/2) = 0 → α = 36° = 180°/5 → ==chorded by 1/5==.\n• Coil span 4/5 of pole pitch.")
Q("An alternator has 4 slots per pole per phase with a slot angle of 15° (electrical). Its distribution factor is about",
  "0.958", "0.866", "0.991", "0.924",
  "k_{d} = sin(mβ/2)/(m sin(β/2)) = sin 30°/(4 sin 7.5°) = 0.5/0.522 ≈ ==0.958==.")
Q("The EMF per phase of an alternator is given by",
  "4.44 f Φ T_{ph} k_{p} k_{d}", "4.44 f Φ T_{ph}", "PΦZN/(60A)", "2.22 f Φ Z k_{p}",
  "E_{ph} = ==4.44 f Φ T_{ph} k_{p} k_{d}== (T_{ph} = turns per phase; k_{w} = k_{p}k_{d} is the winding factor).")
Q("An alternator has a synchronous reactance of 0.8 p.u. Its short-circuit ratio is",
  "1.25", "0.8", "0.64", "1.56",
  "SCR = 1/X_{s(pu)} (unsaturated) = 1/0.8 = ==1.25==.\n• High SCR → better voltage regulation and stability, but larger and costlier machine.")
Q("The synchronous impedance (EMF) method of finding the voltage regulation of an alternator gives a value that is",
  "Higher than the actual (pessimistic)", "Lower than the actual (optimistic)", "Exactly equal to the actual", "Always zero",
  "Saturation is ignored, so X_{s} is overestimated → ==pessimistic (higher) regulation==.\n• MMF (Ampere-turn) method → optimistic. ZPF (Potier) method → most accurate.")
Q("Which of the following is NOT a necessary condition for synchronising an alternator with the infinite bus?",
  "Equal kVA ratings", "Equal terminal voltage", "Equal frequency", "Same phase sequence",
  "Conditions: same voltage, frequency, phase sequence and phase angle. ==kVA rating need not be equal==.\n• Checked by synchroscope or the dark/bright lamp method.")
Q("When an alternator is connected to an infinite bus, increasing its field excitation mainly changes its",
  "Reactive power output (power factor)", "Active power output", "Frequency", "Speed",
  "Excitation controls ==reactive power== (over-excited → supplies lagging VAr); active power is changed only by the prime-mover input (governor).")
Q("A cylindrical-rotor alternator has E = 1.5 p.u., V = 1.0 p.u. and X_{s} = 1.2 p.u. The maximum power it can deliver (steady-state limit) is",
  "1.25 p.u.", "1.8 p.u.", "1.5 p.u.", "0.8 p.u.",
  "P_{max} = EV/X_{s} = 1.5 × 1/1.2 = ==1.25 p.u.== (at δ = 90°).\n• P = (EV/X_{s}) sin δ.")
Q("A synchronous motor is not self-starting. It is commonly started by",
  "Using damper (amortisseur) windings so that it starts as an induction motor", "Applying DC to the stator", "Connecting a capacitor in series", "Reversing the field",
  "The rotating field moves too fast for the rotor to follow. ==Damper windings== give induction-motor starting; DC field is applied near synchronous speed.\n• Damper windings also suppress hunting.")
Q("In a salient-pole synchronous machine, the direct-axis and quadrature-axis reactances are related as",
  "X_{d} > X_{q}", "X_{d} < X_{q}", "X_{d} = X_{q}", "X_{q} = 0",
  "The d-axis path (through the pole) has a small gap → low reluctance → ==X_{d} > X_{q}== (Blondel's two-reaction theory).\n• Cylindrical rotor: X_{d} = X_{q} = X_{s}.\n• Slip test is used to find X_{d} and X_{q}.")
Q("Hunting in a synchronous machine refers to",
  "Oscillation of the rotor about its steady synchronous position after a sudden load change", "Running below synchronous speed", "Failure to start", "Overheating of the field winding",
  "==Rotor oscillation== about the new load angle (periodic speed swing); reduced by damper windings and flywheels.")
Q("A brushless DC (BLDC) motor differs from a conventional DC motor in that",
  "It uses electronic commutation controlled by rotor position sensors", "It has a commutator and carbon brushes", "It runs only on AC mains", "It has a wound rotor with slip rings",
  "Permanent-magnet rotor, wound stator; an inverter switches the phases using Hall sensors → ==electronic commutation== (no brush wear, high efficiency).")
Q("A 3-phase variable-reluctance stepper motor has 8 rotor teeth. Its step angle and the number of steps per revolution are",
  "15° and 24", "45° and 8", "30° and 12", "7.5° and 48",
  "Step angle = 360°/(m N_{r}) = 360/(3 × 8) = ==15°== → 360/15 = ==24 steps==.")
Q("In electrical machines, friction, windage and core losses are together called",
  "Constant (stray) losses", "Variable losses", "Copper losses", "Dielectric losses",
  "They hardly change with load → ==constant losses==; copper losses vary with the square of load current.")
Q("A 3-phase, 4-pole induction motor is supplied at 60 Hz. Its synchronous speed is",
  "1800 rpm", "1500 rpm", "3600 rpm", "1200 rpm",
  "N_{s} = 120f/P = 120 × 60/4 = ==1800 rpm==.")
# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsc1", os.path.join(_here, "figs-combined-01.py"))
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

def counts(seed):
    r = random.Random(seed); c = Counter()
    for _, items in SECTIONS:
        for q, opts, e, fig, ci in items:
            if ci is None:
                o = [0, 1, 2, 3]; r.shuffle(o); c[o.index(0)] += 1
            else: c[ci] += 1
    return c
if len(sys.argv) > 2: seed = int(sys.argv[2])
else:
    seed = min(range(1, 20000), key=lambda s: (max(counts(s).values()) - min(counts(s).values()), s))
print("seed", seed, dict(counts(seed)))
rng = random.Random(seed)
sections, answers, total, nfig, npts = [], Counter(), 0, 0, 0
for name, items in SECTIONS:
    qs = []
    for q, opts, e, fig, ci in items:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        assert "==" in e, ("no highlight", q)
        if ci is None:
            order = [0, 1, 2, 3]; rng.shuffle(order)
            opts = [opts[i] for i in order]; a = order.index(0)
        else: a = ci
        answers["ABCD"[a]] += 1
        item = {"type": "mcq", "marks": 1.5, "text": rich(q), "options": [rich(o) for o in opts], "answer": a, "explanation": expl(e)}
        if fig: item["figures"] = [FIG[fig]]; nfig += 1
        npts += "\n• " in e
        qs.append(item)
    total += len(qs)
    sections.append({"name": name, "questions": qs})
    print(f"{name:34s} {len(qs)}")
print("total", total, "figures", nfig, "with recap", npts, "answers", dict(sorted(answers.items())))
assert total == 200

test = {
  "id": "tnpsc-ae-combined-01", "exam": "TNPSC AE",
  "title": "Combined Subject Test 1 – Circuits, Fields & Machines",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "This combined test covers Electrical Circuits, Electric & Magnetic Fields and Electrical Machines, designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus, to give you the actual exam experience.",
    "200 questions · 300 marks · 3 hours. Each question carries 1½ marks. There is no negative marking.",
    "Each question has options (A) to (D) and (E) Answer not known.",
    "Keep calm and be patient. Read each question carefully, understand it, and then give your answer. All the best!"
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Combined Subject Test 1 – Electrical Circuits + Electric & Magnetic Fields + Electrical Machines.\n"
       "// Generated by tools/gen-tnpsc-ae-combined-01.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-combined-01\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
