# Generates data/tnpsc-ae-full-mock-01.js: an original 200-question TNPSC AE (Electrical) Paper I mock.
# Q(question, correct, wrong1, wrong2, wrong3, explanation)  -> options are shuffled (seeded).
# K(question, [A, B, C, D], answer_index, explanation)        -> order kept (match / statement / A-R types).
# _{x} = subscript, ^{x} = superscript, \n = line break.
import json, random, re, html, sys, os, importlib.util
from collections import Counter

SECTIONS = []
def section(name):
    SECTIONS.append((name, []))
def Q(q, c, w1, w2, w3, e, fig=None):
    SECTIONS[-1][1].append(("shuffle", q, [c, w1, w2, w3], 0, e, fig))
def K(q, opts, a, e, fig=None):
    SECTIONS[-1][1].append(("keep", q, opts, a, e, fig))

AR = ["Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"]

# ---------------------------------------------------------------- 1. Electric Circuits (20)
section("Electric Circuits")
Q("For the circuit shown, the value of R_{L} for maximum power transfer and the maximum power delivered to it are",
  "3 Ω and 6.75 W", "4 Ω and 9 W", "3 Ω and 27 W", "16 Ω and 2.25 W",
  "Thevenin across R_{L}: V_{th} = 12 × 12/(4 + 12) = 9 V; R_{th} = 4 ∥ 12 = 3 Ω.\nR_{L} = R_{th} = ==3 Ω==; P_{max} = V_{th}^{2}/(4R_{th}) = 81/12 = ==6.75 W==.\n• Efficiency at maximum power transfer is only 50 %.\n• AC source: Z_{L} = Z_{th}* (complex conjugate).", fig="mpt")
Q("In the circuit shown, the voltage between points X and Y is",
  "30 V", "12 V", "18 V", "6 V",
  "I = 36/(3 + 6 + 9) = 2 A. X–Y spans the 6 Ω and 9 Ω resistors: V_{XY} = 2 × (6 + 9) = ==30 V== (equivalently 36 − drop in 3 Ω = 36 − 6).\n• Voltage division: V_{k} = V × R_{k}/ΣR.", fig="series_xy")
Q("The star network shown is converted into an equivalent delta network. Each arm of the delta is",
  "9 Ω", "1 Ω", "3 Ω", "6 Ω",
  "Balanced star → delta: R_{Δ} = 3R_{Y} = 3 × 3 = ==9 Ω==. (General: R_{AB} = R_{A} + R_{B} + R_{A}R_{B}/R_{C} = 3 + 3 + 3 = 9 Ω.)\n• Delta → star: R_{Y} = R_{Δ}/3.", fig="star3")
Q("A series RLC circuit has L = 10 mH and C = 1 μF. Its resonant frequency is approximately",
  "1.59 kHz", "15.9 kHz", "159 Hz", "10 kHz",
  "f_{r} = 1/(2π√(LC)) = 1/(2π√(10^{−2} × 10^{−6})) = 1/(2π × 10^{−4}) ≈ 1592 Hz ≈ 1.59 kHz.")
Q("A series RLC circuit has R = 10 Ω, L = 0.1 H and C = 10 μF. The quality factor at resonance is",
  "10", "100", "1", "0.1",
  "Q = (1/R)√(L/C) = (1/10)√(0.1/10^{−5}) = 0.1 × √10000 = 0.1 × 100 = 10.")
Q("Using the superposition theorem, the voltage V across the middle 10 Ω resistor in the circuit shown is",
  "15 V", "10 V", "5 V", "20 V",
  "20 V source alone (1 A source open): V' = 20 × 10/(10 + 10) = 10 V.\n1 A source alone (20 V source shorted): the two 10 Ω are in parallel (5 Ω) → V'' = 1 × 5 = 5 V.\nV = 10 + 5 = ==15 V==.\n• Superposition applies only to linear networks and cannot add powers directly.", fig="superpos")
Q("The Norton equivalent current of a network is the",
  "Current through the short-circuited output terminals", "Open-circuit voltage divided by the load resistance",
  "Current through the load resistance", "Current drawn from the source with the load removed",
  "I_{N} is the short-circuit current at the terminals; R_{N} = R_{Th} is the resistance seen with all independent sources set to zero.")
Q("The switch in the circuit shown closes at t = 0 (no initial current). The current i(t) for t ≥ 0 is",
  "3(1 − e^{−2t}) A", "3(1 − e^{−0.5t}) A", "3e^{−2t} A", "6(1 − e^{−2t}) A",
  "Final current = 12/4 = 3 A; τ = L/R = 2/4 = 0.5 s.\ni(t) = ==3(1 − e^{−2t}) A==.\n• RC circuit: τ = RC; in one τ the response completes 63.2 % of its change.", fig="rl_step")
Q("For the circuit shown, the current and the power factor are",
  "20 A and 0.6 lagging", "20 A and 0.8 lagging", "14.3 A and 0.6 lagging", "20 A and 0.6 leading",
  "|Z| = √(3^{2} + 4^{2}) = 5 Ω → I = 100/5 = ==20 A==; cos φ = R/|Z| = ==0.6 lagging== (inductive).\n• P = I^{2}R = 1200 W; Q = I^{2}X_{L} = 1600 VAR; S = 2000 VA.", fig="rl_series")
Q("For a reciprocal two-port network, the Z-parameters satisfy",
  "Z_{12} = Z_{21}", "Z_{11} = Z_{22}", "Z_{12} = −Z_{21}", "Z_{11}Z_{22} − Z_{12}Z_{21} = 1",
  "Reciprocity gives Z_{12} = Z_{21} (equivalently Y_{12} = Y_{21}, AD − BC = 1, h_{12} = −h_{21}). Z_{11} = Z_{22} is the condition for symmetry.")
Q("In a balanced star-connected system the line voltage is 400 V. The phase voltage is approximately",
  "231 V", "400 V", "693 V", "133 V",
  "In star, V_{ph} = V_{L}/√3 = 400/1.732 ≈ 231 V.")
Q("In the two-wattmeter method of measuring three-phase power, one wattmeter reads zero. The power factor of the load is",
  "0.5", "Zero", "Unity", "0.866",
  "W_{1} = V_{L}I_{L} cos(30° + φ). It is zero when 30° + φ = 90°, i.e. φ = 60°, so cos φ = 0.5.")
Q("For the square wave shown, the RMS value and the average value over a full cycle are respectively",
  "10 V and 0 V", "7.07 V and 0 V", "10 V and 6.37 V", "7.07 V and 6.37 V",
  "v^{2} = 100 at every instant → V_{rms} = ==10 V==; equal positive and negative areas → average over a full cycle = ==0 V==.\n• Form factor and peak factor of a square wave are both 1 (half-cycle average = 10 V).", fig="square")
Q("For the network graph shown, the number of independent loop (mesh) equations is",
  "4", "5", "3", "6",
  "Nodes n = 6, branches b = 9. Independent loops = links = b − n + 1 = 9 − 6 + 1 = ==4==; twigs = n − 1 = 5.", fig="graph6")
Q("At t = 0^{+}, an inductor with zero initial current behaves as",
  "An open circuit", "A short circuit", "A voltage source", "A resistor",
  "Current through an inductor cannot change instantaneously, so it stays zero at t = 0^{+}: the inductor acts as an open circuit. (An uncharged capacitor acts as a short circuit.)")
Q("The reciprocity theorem is NOT applicable to a network containing",
  "Unilateral elements such as diodes", "Resistors only", "Inductors and capacitors", "Mutually coupled coils",
  "Reciprocity holds for linear, bilateral, passive networks. Diodes and transistors are unilateral, so the theorem does not apply.")
Q("The Laplace transform of the unit step function u(t) is",
  "1/s", "1", "s", "1/s^{2}",
  "L{u(t)} = ∫_{0}^{∞} e^{−st} dt = 1/s. The unit impulse transforms to 1 and the unit ramp to 1/s^{2}.")
Q("The admittance of an impedance Z = 4 + j3 Ω is",
  "0.16 − j0.12 S", "0.16 + j0.12 S", "0.25 − j0.33 S", "0.2 − j0.2 S",
  "Y = 1/Z = (4 − j3)/(4^{2} + 3^{2}) = (4 − j3)/25 = 0.16 − j0.12 S. Conductance 0.16 S, susceptance −0.12 S (inductive).")
Q("The energy stored in an inductor of 2 H carrying a current of 3 A is",
  "9 J", "6 J", "18 J", "3 J",
  "W = ½LI^{2} = ½ × 2 × 3^{2} = 9 J.")
Q("A balanced delta-connected load has a resistance of 10 Ω per phase and is supplied at 400 V (line). The total power consumed is",
  "48 kW", "16 kW", "27.7 kW", "144 kW",
  "In delta V_{ph} = V_{L} = 400 V. I_{ph} = 400/10 = 40 A. Power per phase = 400 × 40 = 16 kW. Total = 3 × 16 = 48 kW.")

# ---------------------------------------------------------------- 2. Electromagnetic Fields (14)
section("Electromagnetic Fields")
Q("Gauss's law in integral form states that",
  "∮D·dS = Q_{enclosed}", "∮E·dl = 0", "∮B·dS = μ_{0}I", "∮H·dl = Q_{enclosed}",
  "The net electric flux through any closed surface equals the free charge enclosed. In point form, ∇·D = ρ_{v}.")
Q("For any scalar field V, the curl of its gradient, ∇ × (∇V), is",
  "Zero", "∇^{2}V", "V", "Infinite",
  "The curl of a gradient is always zero. That is why a static electric field E = −∇V is conservative (irrotational).")
Q("A parallel-plate air capacitor has a plate area of 0.01 m^{2} and a separation of 1 mm. Its capacitance is approximately",
  "88.5 pF", "8.85 pF", "885 pF", "8.85 nF",
  "C = ε_{0}A/d = 8.854 × 10^{−12} × 0.01/0.001 = 88.5 × 10^{−12} F = 88.5 pF.")
Q("Two point charges of 1 μC each are placed 1 m apart in air. The force between them is",
  "9 × 10^{−3} N", "9 × 10^{3} N", "9 × 10^{−6} N", "1 × 10^{−3} N",
  "F = Q_{1}Q_{2}/(4πε_{0}r^{2}) = 9 × 10^{9} × 10^{−6} × 10^{−6}/1^{2} = 9 × 10^{−3} N (repulsive).")
Q("The electric field intensity due to an infinitely long uniform line charge varies with the distance r from the line as",
  "1/r", "1/r^{2}", "r", "Independent of r",
  "E = ρ_{L}/(2πε_{0}r). For a point charge E ∝ 1/r^{2}; for an infinite sheet E is independent of distance.")
Q("The magnetic flux density at the centre of a circular loop of radius r carrying a current I is",
  "μ_{0}I/(2r)", "μ_{0}I/(2πr)", "μ_{0}I/(4πr)", "μ_{0}Ir/2",
  "From the Biot–Savart law, B = μ_{0}I/(2r) at the centre of the loop. μ_{0}I/(2πr) is the field of a long straight wire.")
Q("The negative sign in Faraday's law, e = −dλ/dt, is a statement of",
  "Lenz's law", "Ampere's law", "Coulomb's law", "Gauss's law",
  "The induced EMF sets up a current whose effect opposes the change of flux that produced it (Lenz's law).")
Q("Displacement current density in Maxwell's equations is given by",
  "∂D/∂t", "σE", "∇ × H", "∂B/∂t",
  "J_{d} = ∂D/∂t. Maxwell added it to Ampere's law: ∇ × H = J + ∂D/∂t, which makes the equations consistent with the continuity equation.")
Q("The Poynting vector P = E × H represents",
  "Power flow per unit area", "Energy stored per unit volume", "Force per unit charge", "Charge flow per unit area",
  "Its unit is (V/m)(A/m) = W/m^{2}: the power density carried by an electromagnetic wave, in the direction of propagation.")
Q("The intrinsic impedance of free space is approximately",
  "377 Ω", "50 Ω", "75 Ω", "120 Ω",
  "η_{0} = √(μ_{0}/ε_{0}) = 120π ≈ 377 Ω.")
K("Consider the following statements about the boundary between two perfect dielectrics:\n1. The tangential component of E is continuous.\n2. The normal component of D is continuous when there is no surface charge.\nWhich of the statements are correct?",
  ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2,
  "Both follow from Maxwell's equations: E_{t1} = E_{t2}, and D_{n1} − D_{n2} = ρ_{s}, which is zero when there is no free surface charge.")
Q("An air-cored solenoid 0.5 m long has 1000 turns and a cross-sectional area of 10 cm^{2}. Its inductance is approximately",
  "2.51 mH", "25.1 mH", "0.251 mH", "1.26 mH",
  "L = μ_{0}N^{2}A/l = 4π × 10^{−7} × 10^{6} × 10^{−3}/0.5 = 2.51 × 10^{−3} H = 2.51 mH.")
Q("The energy density in an electrostatic field is",
  "½εE^{2}", "εE^{2}", "½μH^{2}", "½εE",
  "w_{E} = ½εE^{2} = ½D·E J/m^{3}. The magnetic energy density is ½μH^{2}.")
Q("The velocity of an electromagnetic wave in a lossless medium with ε_{r} = 9 and μ_{r} = 1 is",
  "1 × 10^{8} m/s", "3 × 10^{8} m/s", "9 × 10^{8} m/s", "0.33 × 10^{8} m/s",
  "v = c/√(μ_{r}ε_{r}) = 3 × 10^{8}/√9 = 1 × 10^{8} m/s.")

# ---------------------------------------------------------------- 3. Measurements and Instrumentation (16)
section("Measurements & Instrumentation")
Q("A permanent magnet moving coil (PMMC) instrument can be used to measure",
  "Direct current only", "Alternating current only", "Both AC and DC", "Only high-frequency AC",
  "The deflecting torque is proportional to the instantaneous current, so on AC the average torque is zero. PMMC instruments read DC only (AC needs a rectifier).")
Q("Moving iron instruments can be used for",
  "Both AC and DC", "DC only", "AC only", "Only radio frequencies",
  "The deflecting torque is proportional to I^{2}, so it acts in the same direction for either polarity. The scale is non-uniform (square law).")
Q("The galvanometer shown (10 Ω, 1 mA full-scale) is to be used as an ammeter of range 1 A. The shunt resistance required is about",
  "0.01 Ω", "0.1 Ω", "9.99 Ω", "1 Ω",
  "R_{sh} = I_{m}R_{m}/(I − I_{m}) = (0.001 × 10)/(1 − 0.001) ≈ ==0.01 Ω== (a low resistance in parallel).\n• Voltmeter: a high multiplier resistance in series, R_{s} = V/I_{m} − R_{m}.", fig="shunt")
Q("The Kelvin double bridge is used for measuring",
  "Low resistances (below 1 Ω)", "Medium resistances", "High resistances", "Insulation resistance",
  "The double bridge eliminates the effect of lead and contact resistances, which would otherwise swamp a very low resistance. Wheatstone's bridge is for medium resistances.")
Q("A megger is used to measure",
  "Insulation resistance", "Earth resistance only", "Very low resistance", "Inductance",
  "A megger (megohmmeter) applies a high DC voltage (500 V to 5 kV) to measure insulation resistance in megohms.")
K("Match List I (bridge) with List II (quantity measured) and select the correct answer:\nList I: (a) Kelvin double bridge (b) Schering bridge (c) Hay's bridge (d) Wien bridge\nList II: 1. Frequency 2. Inductance of high-Q coils 3. Low resistance 4. Capacitance and loss angle",
  ["a-4, b-3, c-1, d-2", "a-3, b-2, c-4, d-1", "a-3, b-4, c-2, d-1", "a-1, b-4, c-2, d-3"], 2,
  "Kelvin double bridge: low resistance (a-3). Schering bridge: capacitance and dissipation factor (b-4). Hay's bridge: inductance of high-Q (Q > 10) coils (c-2). Wien bridge: frequency (d-1).")
Q("Creeping in an induction-type energy meter is prevented by",
  "Drilling two diametrically opposite holes in the disc", "Using a stronger brake magnet only", "Increasing the supply voltage", "Shorting the current coil",
  "Creep is slow rotation of the disc on no load. Two holes on opposite sides of the spindle distort the eddy currents and stop the disc when a hole comes under the shunt magnet.")
Q("An energy meter has a constant of 1200 revolutions per kWh. A load of 2 kW is supplied for 30 minutes. The number of revolutions made by the disc is",
  "1200", "2400", "600", "3600",
  "Energy = 2 kW × 0.5 h = 1 kWh. Revolutions = 1 × 1200 = 1200.")
Q("The secondary of a current transformer should never be left open-circuited while the primary carries current, because",
  "A very high voltage is induced in the secondary", "The primary current will become zero", "The CT ratio will change permanently", "The secondary current becomes very large",
  "With the secondary open there is no demagnetising ampere-turns, so the whole primary current magnetises the core. The flux rises to saturation, inducing a dangerously high voltage and overheating the core.")
Q("The Lissajous pattern shown is obtained on a CRO with a 1 kHz signal applied to the horizontal plates. The frequency of the signal on the vertical plates is",
  "2 kHz", "500 Hz", "1 kHz", "4 kHz",
  "f_{y}/f_{x} = (points touching a horizontal line)/(points touching a vertical line) = 2/1 → f_{y} = ==2 kHz==.\n• Lissajous patterns measure frequency ratio and phase difference: sin φ = Y_{intercept}/Y_{max}.", fig="lissajous")
Q("A thermocouple works on the principle of",
  "Seebeck effect", "Peltier effect", "Hall effect", "Piezoelectric effect",
  "When two dissimilar metals are joined and the junctions are at different temperatures, an EMF is produced (Seebeck effect).")
Q("A strain gauge of 120 Ω resistance has a gauge factor of 2. When subjected to a strain of 500 × 10^{−6}, the change in its resistance is",
  "0.12 Ω", "0.06 Ω", "1.2 Ω", "0.24 Ω",
  "ΔR = G × ε × R = 2 × 500 × 10^{−6} × 120 = 0.12 Ω.")
Q("A voltmeter with a sensitivity of 20 kΩ/V is used on its 50 V range. Its total resistance is",
  "1 MΩ", "20 kΩ", "400 Ω", "2.5 kΩ",
  "R = sensitivity × range = 20 kΩ/V × 50 V = 1 MΩ. A higher resistance means less loading of the circuit under test.")
Q("The maximum count that can be displayed by a 3½-digit digital voltmeter is",
  "1999", "999", "9999", "3999",
  "The half digit can only be 0 or 1, followed by three full digits, so the maximum reading is 1999.")
Q("Electrodynamometer instruments are used mainly as",
  "Wattmeters", "Ohmmeters", "Frequency meters only", "Megohmmeters",
  "With a fixed current coil and a moving pressure coil, the deflecting torque is proportional to VI cos φ, so they are the standard wattmeters for AC and DC.")
Q("An LVDT is a transducer used to measure",
  "Linear displacement", "Temperature", "Light intensity", "Humidity",
  "In a linear variable differential transformer the core displacement changes the coupling to two secondaries; their differential output is proportional to displacement. It is a passive inductive transducer.")

# ---------------------------------------------------------------- 4. Control Systems (16)
section("Control Systems")
Q("The closed-loop transfer function C(s)/R(s) of the block diagram shown is",
  "G_{1}G_{2}/(1 + G_{1}G_{2}H)", "G_{1}G_{2}/(1 − G_{1}G_{2}H)", "(G_{1} + G_{2})/(1 + G_{1}G_{2}H)", "G_{1}G_{2}H/(1 + G_{1}G_{2})",
  "Cascade blocks multiply: G = G_{1}G_{2}. Negative feedback: C/R = ==G/(1 + GH) = G_{1}G_{2}/(1 + G_{1}G_{2}H)==.\n• A transfer function is defined with zero initial conditions.\n• Moving a take-off point or summing point needs a compensating block.", fig="block")
Q("The type of the system with open-loop transfer function G(s)H(s) = 10/(s^{2}(s + 2)) is",
  "2", "3", "1", "0",
  "Type = number of poles at the origin of G(s)H(s) = 2. (The order is 3.)")
Q("The characteristic equation of a system is s^{3} + 2s^{2} + 3s + K = 0. The system is stable for",
  "0 < K < 6", "K > 6", "0 < K < 3", "K > 0",
  "Routh array: s^{3}: 1, 3; s^{2}: 2, K; s^{1}: (6 − K)/2; s^{0}: K. Stability needs 6 − K > 0 and K > 0, so 0 < K < 6.")
Q("A second-order system has the characteristic equation s^{2} + 6s + 25 = 0. Its damping ratio is",
  "0.6", "0.24", "0.5", "1.2",
  "ω_{n}^{2} = 25 → ω_{n} = 5 rad/s. 2ζω_{n} = 6 → ζ = 6/10 = 0.6 (underdamped).")
Q("The peak overshoot of a second-order system with a damping ratio of 0.6 is approximately",
  "9.5%", "25%", "60%", "1.5%",
  "M_{p} = e^{−πζ/√(1−ζ^{2})} = e^{−π × 0.6/0.8} = e^{−2.36} ≈ 0.095 = 9.5%.")
Q("The steady-state error of a type-1 unity feedback system for a unit step input is",
  "Zero", "Infinite", "1/(1 + K_{p})", "1/K_{v}",
  "For a type-1 system K_{p} = ∞, so e_{ss} = 1/(1 + K_{p}) = 0. For a ramp input the error is 1/K_{v}.")
Q("The branches of a root locus start at the",
  "Open-loop poles and end at the open-loop zeros", "Open-loop zeros and end at the open-loop poles", "Closed-loop poles and end at the closed-loop zeros", "Origin and end at infinity",
  "At K = 0 the closed-loop poles coincide with the open-loop poles; as K → ∞ they move to the open-loop zeros (finite or at infinity).")
Q("The Nyquist plot of a system crosses the negative real axis at −0.5. The gain margin is",
  "2 (6 dB)", "0.5 (−6 dB)", "1 (0 dB)", "−2",
  "GM = 1/|G(jω_{pc})H(jω_{pc})| = 1/0.5 = 2, i.e. 20 log 2 = 6 dB.")
Q("A phase-lead compensator is used mainly to",
  "Improve the transient response and increase the bandwidth", "Improve the steady-state accuracy only", "Reduce the bandwidth", "Increase the rise time",
  "The lead network adds positive phase near the gain crossover, increasing the phase margin and the bandwidth: faster response with less overshoot. A lag network improves the steady-state error.")
Q("The open-loop transfer function of a system is G(s)H(s) = K(s + 1)/(s(s + 2)(s + 4)). The number of branches of its root locus is",
  "3", "1", "2", "4",
  "Number of branches = number of open-loop poles (when P ≥ Z) = 3.")
Q("For a root locus with two more poles than zeros (P − Z = 2), the asymptotes make angles of",
  "±90°", "±60° and 180°", "0° and 180°", "±45°",
  "Asymptote angles = (2q + 1)180°/(P − Z) = 180°/2 = 90° and 3 × 180°/2 = 270° (i.e. ±90°).")
Q("The straight-line (asymptotic) Bode magnitude plot of an open-loop system is shown. Its transfer function is",
  "10/[s(1 + 0.1s)]", "10/[s(1 + 10s)]", "1/[s(1 + 0.1s)]", "10/[s^{2}(1 + 0.1s)]",
  "Initial slope −20 dB/dec → one pole at the origin. Corner at ω = 10 (slope becomes −40) → factor (1 + s/10) = (1 + 0.1s).\nAt ω = 1 the magnitude is 20 dB → K = 10. So G(s) = ==10/[s(1 + 0.1s)]==.\n• Each pole at the origin: −20 dB/dec; each zero: +20 dB/dec.", fig="bode")
Q("A second-order system has ζ = 0.5 and ω_{n} = 4 rad/s. Its settling time for the 2% tolerance band is",
  "2 s", "1 s", "4 s", "0.5 s",
  "t_{s} = 4/(ζω_{n}) = 4/(0.5 × 4) = 2 s. (For the 5% band, t_{s} = 3/(ζω_{n}) = 1.5 s.)")
Q("A unity feedback system has G(s) = 20/(s(s + 4)). The steady-state error for a unit ramp input is",
  "0.2", "0.05", "5", "Zero",
  "K_{v} = lim_{s→0} sG(s) = 20/4 = 5. e_{ss} = 1/K_{v} = 0.2.")
Q("In the state-space model ẋ = Ax + Bu, the poles of the system are given by",
  "The eigenvalues of A", "The elements of B", "The determinant of A", "The rank of the controllability matrix",
  "The characteristic equation is |sI − A| = 0, so the poles are the eigenvalues of A. The system is stable if all of them have negative real parts.")
Q("A synchro transmitter and control transformer pair is used in a control system as",
  "An error detector", "A power amplifier", "A rate generator", "A compensator",
  "The control transformer gives an output voltage proportional to the sine of the angular difference between the two shafts, i.e. it detects the position error.")

# ---------------------------------------------------------------- 5. Electrical Machines (28)
section("Electrical Machines")
Q("A 4-pole, lap-wound DC generator has 500 armature conductors and a flux of 0.02 Wb per pole. At 1200 rpm the generated EMF is",
  "200 V", "400 V", "100 V", "800 V",
  "E = φZNP/(60A). For lap winding A = P, so E = 0.02 × 500 × 1200/60 = 200 V.")
Q("A DC series motor should never be started without load because",
  "Its speed becomes dangerously high", "It will draw no current", "Its field will reverse", "It cannot develop any torque",
  "Speed ∝ 1/φ and in a series motor φ ∝ I_{a}. At no load the current and flux are very small, so the speed rises to a dangerous value.")
Q("A 230 V DC shunt motor has an armature resistance of 0.5 Ω and draws an armature current of 20 A. Its back EMF is",
  "220 V", "240 V", "210 V", "230 V",
  "E_{b} = V − I_{a}R_{a} = 230 − 20 × 0.5 = 220 V.")
Q("The speed of a DC shunt motor can be raised above its rated (base) speed by",
  "Weakening the field flux", "Inserting resistance in the armature circuit", "Reducing the armature voltage", "Increasing the field current",
  "N ∝ E_{b}/φ. Inserting resistance in the field circuit reduces φ and raises the speed above base speed. Armature control gives speeds below base speed.")
Q("Commutation in DC machines is improved mainly by using",
  "Interpoles", "Equalizer rings", "Damper windings", "A larger air gap only",
  "Interpoles (commutating poles), connected in series with the armature, induce an EMF in the coil under commutation that neutralises the reactance voltage, giving sparkless commutation.")
Q("Swinburne's test on a DC machine is used to determine",
  "Constant (no-load) losses and hence efficiency", "Temperature rise at full load", "Armature reaction", "Commutation performance",
  "It is a no-load test on shunt and compound machines. The constant losses are measured and the efficiency at any load is predicted. It cannot be used on series motors.")
Q("The EMF induced in a transformer winding of 200 turns, with a maximum flux of 0.01 Wb at 50 Hz, is",
  "444 V", "222 V", "314 V", "888 V",
  "E = 4.44 f N φ_{m} = 4.44 × 50 × 200 × 0.01 = 444 V.")
Q("A transformer has an iron loss of 400 W and a full-load copper loss of 1600 W. Its maximum efficiency occurs at",
  "Half load", "Full load", "One-fourth load", "Twice full load",
  "Maximum efficiency occurs when copper loss = iron loss: x^{2} × 1600 = 400 → x = 0.5, i.e. at half load.")
Q("The open-circuit test on a transformer gives mainly the",
  "Core (iron) loss", "Full-load copper loss", "Equivalent resistance", "Leakage reactance",
  "On open circuit the current is small (no-load current), so copper loss is negligible and the wattmeter reads the core loss. The short-circuit test gives the copper loss and equivalent impedance.")
Q("Transformer cores are laminated in order to reduce",
  "Eddy current loss", "Hysteresis loss", "Copper loss", "Leakage flux",
  "Thin insulated laminations increase the resistance to eddy-current paths. Hysteresis loss is reduced by using silicon steel (CRGO).")
Q("The voltage regulation of a transformer can be negative when the load power factor is",
  "Leading", "Lagging", "Unity", "Zero lagging",
  "With a leading power factor the term I X sin φ becomes negative and can exceed I R cos φ, so the full-load secondary voltage can be higher than the no-load voltage.")
Q("A transformer has a turns ratio of 10:1 (primary:secondary). A 5 Ω load on the secondary, referred to the primary, appears as",
  "500 Ω", "50 Ω", "0.05 Ω", "5000 Ω",
  "Z′ = (N_{1}/N_{2})^{2} × Z_{L} = 10^{2} × 5 = 500 Ω.")
Q("All-day efficiency is an important rating for",
  "Distribution transformers", "Power transformers in generating stations", "Instrument transformers", "Auto-transformers used for starting",
  "Distribution transformers are energised all day but carry varying load, so the iron loss is present for 24 hours. All-day efficiency = output energy/input energy over 24 h.")
Q("Which of the following is NOT an essential condition for the parallel operation of single-phase transformers?",
  "Equal kVA ratings", "Same polarity", "Same voltage ratio", "Equal per-unit impedances",
  "Equal kVA ratings are not necessary: transformers of different ratings can share load in proportion to their ratings if their per-unit impedances are equal. Correct polarity is essential.")
Q("A 6-pole, 50 Hz induction motor runs at a slip of 4%. The frequency of the rotor current is",
  "2 Hz", "50 Hz", "4 Hz", "48 Hz",
  "f_{r} = s × f = 0.04 × 50 = 2 Hz. (Synchronous speed 1000 rpm; rotor speed 960 rpm.)")
Q("An induction motor has a rotor resistance of 0.04 Ω and a standstill rotor reactance of 0.2 Ω per phase. The slip at maximum torque is",
  "0.2", "0.04", "0.5", "0.02",
  "Maximum torque occurs when R_{2} = sX_{2}, so s_{m} = R_{2}/X_{2} = 0.04/0.2 = 0.2. The value of maximum torque does not depend on R_{2}.")
Q("The air-gap power of an induction motor is 10 kW and the slip is 5%. The rotor copper loss is",
  "500 W", "9500 W", "50 W", "1000 W",
  "Rotor copper loss = s × P_{ag} = 0.05 × 10000 = 500 W. Mechanical power developed = (1 − s)P_{ag} = 9.5 kW.")
Q("With a star-delta starter, the starting torque of a three-phase induction motor is",
  "One-third of the torque with direct-on-line starting", "Equal to the DOL starting torque", "One-half of the DOL starting torque", "√3 times the DOL starting torque",
  "In star each phase gets 1/√3 of the line voltage. Torque ∝ V^{2}, so the starting torque (and the line current) fall to 1/3 of the DOL value.")
Q("If the supply voltage of an induction motor is reduced by 10%, its torque at a given slip is reduced to about",
  "81% of the original", "90% of the original", "95% of the original", "70% of the original",
  "T ∝ V^{2}. (0.9)^{2} = 0.81, so the torque becomes 81% (a reduction of 19%).")
Q("A single-phase induction motor is not self-starting because",
  "The single winding produces a pulsating, not rotating, field", "The rotor resistance is too high", "The supply frequency is too low", "It has no rotor bars",
  "A pulsating field can be resolved into two equal fields rotating in opposite directions (double revolving field theory). At standstill their torques cancel, so an auxiliary winding is needed.")
Q("An induction generator, when connected to the grid,",
  "Draws its magnetising (reactive) power from the supply", "Supplies reactive power to the grid", "Runs below synchronous speed", "Needs DC excitation",
  "An induction generator runs above synchronous speed (negative slip) and delivers active power, but it needs lagging reactive power for magnetisation from the grid or capacitors.")
Q("The V-curves of a synchronous motor show the variation of",
  "Armature current with field current at constant load", "Speed with load", "Torque with load angle", "Power factor with speed",
  "At constant load, the armature current is minimum at unity power factor (normal excitation). Under-excitation gives lagging pf and over-excitation leading pf; the plot has a V shape.")
Q("An over-excited synchronous motor running on no load and used for power factor correction is called a",
  "Synchronous condenser", "Synchronous reactor", "Induction generator", "Phase advancer",
  "When over-excited, the synchronous motor draws a leading current and supplies reactive power to the system, like a capacitor bank with smoothly variable output.")
Q("An alternator winding has 3 slots per pole per phase and a slot angle of 20°. Its distribution factor is approximately",
  "0.96", "0.866", "1.0", "0.707",
  "k_{d} = sin(qβ/2)/(q sin(β/2)) = sin 30°/(3 sin 10°) = 0.5/(3 × 0.1736) ≈ 0.96.")
Q("The coils of an alternator are short-pitched by 30° (electrical). The pitch factor is",
  "0.966", "0.866", "0.5", "0.707",
  "k_{p} = cos(α/2) = cos 15° = 0.966. Short pitching reduces the EMF slightly but suppresses harmonics and saves copper.")
Q("The short-circuit ratio (SCR) of a synchronous generator is equal to",
  "The reciprocal of the per-unit synchronous reactance", "The per-unit synchronous reactance", "The ratio of armature to field resistance", "The ratio of short-circuit current to field current",
  "SCR = field current for rated voltage on open circuit/field current for rated current on short circuit = 1/X_{d} (pu). A high SCR means better stability and regulation but a larger, costlier machine.")
Q("Damper windings are provided on the rotor poles of a synchronous motor to",
  "Prevent hunting and help in starting", "Improve the power factor", "Reduce the armature reaction", "Increase the field current",
  "Currents induced in the damper bars oppose any oscillation of the rotor about synchronous speed (hunting). They also provide induction-motor starting torque.")
K("Assertion (A): A three-phase induction motor never runs at synchronous speed.\nReason (R): At synchronous speed there is no relative motion between the rotating field and the rotor conductors, so no EMF and no torque is produced.",
  AR, 0,
  "Both statements are true, and R is the reason for A: torque needs rotor current, which needs relative motion (slip).")

# ---------------------------------------------------------------- 6. Power Systems (28)
section("Power Systems")
Q("A power station has a maximum demand of 100 MW and generates 438 × 10^{6} kWh in a year. Its annual load factor is",
  "50%", "43.8%", "60%", "25%",
  "Average load = 438 × 10^{6}/8760 = 50000 kW = 50 MW. Load factor = 50/100 = 50%.")
Q("Among the following, the power plant with the lowest running (operating) cost is the",
  "Hydroelectric plant", "Diesel plant", "Gas turbine plant", "Coal-fired thermal plant",
  "A hydro plant needs no fuel, so its running cost is the lowest, though its capital cost is high.")
Q("The base impedance for a 132 kV, 100 MVA base is",
  "174.24 Ω", "1.32 Ω", "17.42 Ω", "76.2 Ω",
  "Z_{b} = (kV)^{2}/MVA = 132^{2}/100 = 17424/100 = 174.24 Ω.")
Q("In an ACSR conductor, the steel core is provided to",
  "Give mechanical (tensile) strength", "Carry most of the current", "Reduce the skin effect", "Reduce corona",
  "The aluminium strands carry the current; the galvanised steel core gives the tensile strength needed for long spans with less sag.")
K("Assertion (A): Bundled conductors are used on EHV lines to reduce corona loss.\nReason (R): Bundling increases the effective radius (GMR) of the phase conductor, reducing the voltage gradient at its surface.",
  AR, 0,
  "Both are true and R explains A. A larger effective radius lowers the surface gradient, raising the corona inception voltage. Bundling also reduces the line reactance.")
Q("Corona loss on an overhead line",
  "Increases in foul (wet or foggy) weather", "Decreases as the supply voltage increases", "Is greater for conductors of larger diameter", "Is independent of the air density",
  "Rain, fog and low air density reduce the critical disruptive voltage, so corona increases. A larger conductor radius raises the critical voltage and reduces corona.")
Q("An overhead conductor has a weight of 0.8 kg/m and is strung with a tension of 1500 kg over a span of 300 m between supports at equal levels. The sag is",
  "6 m", "12 m", "3 m", "60 m",
  "S = wL^{2}/(8T) = 0.8 × 300^{2}/(8 × 1500) = 72000/12000 = 6 m.")
Q("If the transmission voltage is doubled for the same power and power factor, the line losses become",
  "One-fourth", "One-half", "Double", "Four times",
  "For the same power, I ∝ 1/V, so the copper loss I^{2}R ∝ 1/V^{2}. Doubling V reduces the loss to 1/4.")
Q("In a string of suspension insulators, the voltage is greatest across the disc",
  "Nearest to the line conductor", "Nearest to the cross-arm", "In the middle of the string", "It is equal across all discs",
  "The shunt capacitances to the tower make the charging current through the discs increase towards the conductor, so the disc nearest the line is the most stressed.")
Q("The grading of underground cables is done to",
  "Obtain a more uniform dielectric stress", "Reduce the conductor resistance", "Increase the charging current", "Reduce the sheath losses",
  "Without grading, the stress is maximum at the conductor surface. Capacitance grading (layers of different permittivity) or intersheath grading makes it more uniform, allowing a smaller cable.")
Q("The insulation most widely used in modern high-voltage power cables is",
  "Cross-linked polyethylene (XLPE)", "Impregnated paper only", "Vulcanised rubber", "Varnished cambric",
  "XLPE has low dielectric loss, high thermal rating (90 °C), good mechanical strength and needs no oil, so it has largely replaced paper-insulated cables.")
Q("The most severe type of fault, normally used to decide circuit breaker ratings, is the",
  "Three-phase symmetrical fault", "Single line-to-ground fault", "Line-to-line fault", "Open-conductor fault",
  "The three-phase fault is the rarest (about 5%) but generally gives the largest fault current. It is a balanced fault, analysed with the positive-sequence network only.")
Q("A generator of reactance 0.1 pu on a 50 MVA base has a three-phase short circuit at its terminals. The fault level is",
  "500 MVA", "50 MVA", "5 MVA", "5000 MVA",
  "Fault MVA = base MVA/X_{pu} = 50/0.1 = 500 MVA.")
Q("Zero-sequence currents cannot flow in the lines connected to a",
  "Delta-connected winding", "Star winding with a solidly earthed neutral", "Star winding earthed through a resistance", "Zig-zag earthing transformer",
  "Zero-sequence currents are in phase in all three lines and need a return path. They can circulate inside a delta but cannot flow in the lines connected to it.")
Q("The Buchholz relay protects a power transformer against",
  "Internal incipient faults", "External short circuits", "Over-voltages due to lightning", "Overloading of the secondary",
  "It is a gas-operated relay in the pipe to the conservator. Slow gas accumulation from minor internal faults operates the alarm; a heavy oil surge from a major fault trips the breaker.")
Q("Merz-Price protection is a form of",
  "Differential (circulating current) protection", "Distance protection", "Over-current protection", "Earth-fault protection by core-balance CT",
  "It compares the currents entering and leaving the protected zone. For an internal fault the difference flows through the relay; for external faults it is zero.")
Q("An impedance-type distance relay operates when",
  "The measured V/I ratio falls below the set value", "The current exceeds a set value", "The voltage exceeds a set value", "The power flows in the reverse direction",
  "It measures Z = V/I up to the fault. A fault within the protected reach gives a low impedance, so the relay operates; the reach is fixed by the line impedance.")
Q("An IDMT relay has an operating time that is",
  "Inversely related to current, with a definite minimum time", "Constant for all currents", "Directly proportional to current", "Zero for all currents above pick-up",
  "Inverse Definite Minimum Time: the time falls as the current rises, but never below a minimum value at very high currents.")
Q("Vacuum circuit breakers are most widely used for",
  "Medium voltages, about 11 kV to 33 kV", "Extra high voltages above 400 kV", "Low-voltage DC circuits only", "HVDC transmission",
  "The arc in vacuum is sustained only by metal vapour from the contacts and is quenched at the first current zero. VCBs are compact and need little maintenance at 11–33 kV.")
Q("The transient voltage that appears across the contacts of a circuit breaker immediately after the arc is extinguished is called the",
  "Restriking voltage", "Recovery voltage", "Arc voltage", "Surge voltage",
  "The restriking voltage is the high-frequency transient right after current zero. It settles to the power-frequency recovery voltage.")
Q("Lightning arresters for the protection of a substation transformer should be placed",
  "As close as possible to the transformer", "At the far end of the line", "At the generating station only", "Midway between two towers",
  "The protection decreases with distance because of travelling-wave reflections, so the arrester is placed as close to the equipment as possible.")
Q("A Petersen coil (arc suppression coil) of inductance L connected in the neutral of a system with a phase-to-earth capacitance C per phase is tuned so that",
  "ωL = 1/(3ωC)", "ωL = 1/(ωC)", "ωL = 3/(ωC)", "ωL = 1/(√3 ωC)",
  "During an earth fault the coil current must cancel the capacitive current 3ωCV_{ph}. Since I_{L} = V_{ph}/(ωL), the condition is ωL = 1/(3ωC).")
Q("Compared with the Gauss-Seidel method, the Newton-Raphson method of load flow",
  "Converges in far fewer iterations", "Needs no Jacobian matrix", "Needs less memory", "Always diverges for large systems",
  "Newton-Raphson has quadratic convergence and typically converges in 3–5 iterations regardless of system size, though each iteration takes more computation.")
Q("Transient stability of a single machine connected to an infinite bus is studied using the",
  "Equal area criterion", "Routh-Hurwitz criterion", "Nyquist criterion", "Superposition theorem",
  "The equal area criterion compares the accelerating and decelerating areas on the power-angle curve to find whether the rotor swing stops, and gives the critical clearing angle.")
Q("For economic load dispatch among thermal units, neglecting transmission losses, the units are loaded so that they have equal",
  "Incremental fuel costs", "Outputs", "Efficiencies", "Fuel consumptions",
  "Minimum total cost requires dF_{1}/dP_{1} = dF_{2}/dP_{2} = … = λ.")
Q("In a two-part tariff, the consumer pays",
  "A charge based on maximum demand plus a charge based on energy consumed", "A flat monthly charge only", "A charge based on energy consumed only", "A charge based on the connected load only",
  "Fixed (demand) charges recover the capital cost, based on kW or kVA of maximum demand. Running charges are based on the kWh consumed.")
Q("The voltage on the healthy phases of an isolated-neutral system, during a single line-to-ground fault, rises to",
  "√3 times the phase voltage", "The phase voltage", "Twice the phase voltage", "Zero",
  "With the faulted phase at earth potential, the healthy phases rise to the line voltage, i.e. √3 × V_{ph}. This is one reason for neutral earthing.")
Q("The Ferranti effect is reduced by connecting",
  "Shunt reactors at the receiving end", "Shunt capacitors at the receiving end", "Series capacitors in the line", "Lightning arresters",
  "The Ferranti rise is due to the line charging current at light load. Shunt reactors absorb this reactive power and hold the receiving-end voltage down.")

# ---------------------------------------------------------------- 7. Analog and Digital Electronics (24)
section("Analog & Digital Electronics")
Q("In the circuit shown, the silicon diode is forward biased. The current I is about",
  "9.3 mA", "10 mA", "0.93 mA", "7 mA",
  "Using the constant-drop model (V_{γ} = 0.7 V for Si): I = (10 − 0.7)/1 kΩ = ==9.3 mA==.\n• Cut-in voltage: Si ≈ 0.7 V, Ge ≈ 0.3 V.", fig="diode_series")
Q("For the bridge rectifier shown (ideal diodes, 20 V peak input), the average output voltage across R_{L} is about",
  "12.7 V", "6.37 V", "14.1 V", "20 V",
  "Full-wave: V_{dc} = 2V_{m}/π = 2 × 20/π ≈ ==12.7 V== (half-wave would give V_{m}/π = 6.37 V).\n• Ripple factor of full-wave = 0.482; ripple frequency = 2f.\n• PIV per diode in a bridge = V_{m}.", fig="bridge_rect")
Q("In the Zener regulator shown, the current through the Zener diode is",
  "15 mA", "20 mA", "5 mA", "10 mA",
  "Series current I_{S} = (20 − 10)/500 = 20 mA; load current I_{L} = 10/2 kΩ = 5 mA.\nI_{Z} = I_{S} − I_{L} = ==15 mA==.\n• The Zener works in the reverse breakdown region, holding V_{L} = V_{Z}.", fig="zener")
Q("For the fixed-bias circuit shown, the collector–emitter voltage V_{CE} is",
  "6 V", "4 V", "10 V", "8 V",
  "I_{B} = (10 − 0.7)/465 kΩ = 20 μA → I_{C} = βI_{B} = 2 mA.\nV_{CE} = V_{CC} − I_{C}R_{C} = 10 − 2 × 2 = ==6 V== (active region).\n• Fixed bias is unstable with β changes; voltage-divider bias is preferred.", fig="bjt_fixed")
Q("A common-emitter amplifier produces a phase shift between input and output of",
  "180°", "0°", "90°", "270°",
  "An increase in base current increases the collector current and the drop across R_{C}, so the collector voltage falls: the output is inverted.")
Q("The emitter follower (common-collector) configuration has",
  "Voltage gain close to unity and high input impedance", "Very high voltage gain", "Low input impedance and high output impedance", "A phase shift of 180°",
  "It is used as a buffer: high input impedance, low output impedance, voltage gain ≈ 1 and no phase inversion.")
Q("Negative feedback in an amplifier",
  "Reduces the gain but increases the bandwidth", "Increases both gain and bandwidth", "Increases the gain and reduces the bandwidth", "Increases the distortion",
  "Gain falls by (1 + Aβ) and bandwidth rises by the same factor; the gain-bandwidth product is constant. Distortion and noise are reduced and the gain becomes stable.")
Q("According to the Barkhausen criterion, sustained oscillations require a loop gain Aβ of",
  "Unity, with a total phase shift of 0° or 360°", "Less than unity", "Unity, with a phase shift of 180°", "Zero",
  "The signal fed back must be in phase with, and equal to, the input: |Aβ| = 1 and ∠Aβ = 0° (or 360°).")
Q("In an op-amp RC phase-shift oscillator with three identical RC sections, the minimum gain of the amplifier must be",
  "29", "3", "1/29", "8",
  "At the oscillation frequency f = 1/(2πRC√6), the three-section RC network attenuates by 1/29 and adds 180°, so the amplifier gain must be at least 29.")
Q("For the op-amp circuit shown with v_{i} = 0.5 V, the output voltage is",
  "−5 V", "+5 V", "−5.5 V", "+5.5 V",
  "Inverting amplifier: v_{o} = −(R_{f}/R_{1})v_{i} = −(100/10) × 0.5 = ==−5 V==.\n• Non-inverting amplifier: gain = 1 + R_{f}/R_{1}.", fig="inverting")
Q("An op-amp has a slew rate of 0.5 V/μs. The maximum frequency of a 10 V peak sine wave it can reproduce without distortion is approximately",
  "7.96 kHz", "50 kHz", "796 Hz", "79.6 kHz",
  "f_{max} = SR/(2πV_{m}) = 0.5 × 10^{6}/(2π × 10) ≈ 7958 Hz ≈ 7.96 kHz.")
Q("A 555 timer in astable mode has R_{A} = R_{B} = 10 kΩ and C = 0.1 μF. The output frequency is approximately",
  "480 Hz", "720 Hz", "1.44 kHz", "240 Hz",
  "f = 1.44/((R_{A} + 2R_{B})C) = 1.44/(30 × 10^{3} × 0.1 × 10^{−6}) = 1.44/0.003 = 480 Hz.")
Q("The output voltage v_{o} of the op-amp circuit shown is",
  "−6 V", "+6 V", "−3 V", "−1.5 V",
  "Summing amplifier: v_{o} = −R_{f}(v_{1}/R_{1} + v_{2}/R_{2}) = −20k(1/10k + 2/10k) = ==−6 V==.\n• R at the input and C in feedback → integrator; C at the input and R in feedback → differentiator.", fig="summing")
Q("The decimal equivalent of the binary number 1101.1 is",
  "13.5", "13.1", "11.5", "27",
  "1101 = 8 + 4 + 0 + 1 = 13, and .1 = 1/2 = 0.5, so the value is 13.5.")
Q("The 2's complement of the 4-bit binary number 0101 is",
  "1011", "1010", "0110", "1101",
  "1's complement of 0101 is 1010; adding 1 gives 1011, which represents −5 in 4-bit 2's complement.")
Q("Which of the following is a universal gate?",
  "NAND", "XOR", "AND", "OR",
  "Any Boolean function can be built using only NAND gates (or only NOR gates), so they are called universal gates.")
Q("By De Morgan's theorem, (A + B)′ is equal to",
  "A′B′", "A′ + B′", "AB", "A + B",
  "The complement of a sum is the product of the complements: (A + B)′ = A′B′, and (AB)′ = A′ + B′.")
Q("The Boolean expression AB + AB′ simplifies to",
  "A", "B", "AB", "1",
  "AB + AB′ = A(B + B′) = A × 1 = A.")
Q("The sum output of a full adder with inputs A, B and C_{in} is",
  "A ⊕ B ⊕ C_{in}", "AB + BC_{in} + AC_{in}", "(A ⊕ B)C_{in}", "A + B + C_{in}",
  "Sum = A ⊕ B ⊕ C_{in}. The carry is AB + BC_{in} + AC_{in}.")
Q("In a JK flip-flop, when J = K = 1 and a clock pulse is applied, the output",
  "Toggles", "Is set to 1", "Is reset to 0", "Remains unchanged",
  "J = K = 1 complements the output on every clock pulse. J = K = 0 gives no change; J = 1, K = 0 sets; J = 0, K = 1 resets.")
Q("The minimum number of flip-flops needed to build a mod-12 counter is",
  "4", "3", "12", "6",
  "n flip-flops give 2^{n} states. 2^{3} = 8 < 12 ≤ 16 = 2^{4}, so 4 flip-flops are needed.")
Q("An 8-to-1 multiplexer needs",
  "3 select lines", "8 select lines", "2 select lines", "4 select lines",
  "With n select lines a multiplexer chooses one of 2^{n} inputs: 2^{3} = 8.")
Q("An 8-bit ADC has a full-scale input range of 0 to 5.12 V. Its resolution is",
  "20 mV", "40 mV", "10 mV", "2 mV",
  "Resolution = full scale/2^{n} = 5.12/256 = 0.02 V = 20 mV.")
Q("The Gray code equivalent of the binary number 1011 is",
  "1110", "1101", "1001", "0111",
  "The MSB is kept (1); each next bit is the XOR of adjacent binary bits: 1⊕0 = 1, 0⊕1 = 1, 1⊕1 = 0. Gray code = 1110.")

# ---------------------------------------------------------------- 8. Power Electronics and Drives (20)
section("Power Electronics & Drives")
Q("A conducting SCR is turned off by",
  "Reducing the anode current below the holding current", "Removing the gate signal", "Applying a negative gate pulse while it conducts heavily", "Increasing the gate current",
  "Once latched, the gate loses control. The SCR turns off only when its anode current falls below the holding current (and reverse voltage is maintained for the turn-off time).")
Q("For an SCR, the latching current is",
  "Greater than the holding current", "Less than the holding current", "Equal to the holding current", "Equal to the gate current",
  "Latching current is the minimum anode current needed to keep the SCR on immediately after the gate pulse is removed; it is typically 2–3 times the holding current.")
Q("A thyristor is protected against a high dv/dt by",
  "An RC snubber connected across it", "An inductor in series with it", "A fuse in series", "A diode in series with the gate",
  "The snubber limits the rate of rise of forward voltage, preventing false turn-on. A series inductor protects against high di/dt.")
Q("A single-phase half-wave controlled rectifier with a resistive load is fed from 230 V, 50 Hz and fired at α = 60°. The average output voltage is approximately",
  "77.6 V", "103.5 V", "155.3 V", "51.8 V",
  "V_{dc} = (V_{m}/2π)(1 + cos α), V_{m} = 230√2 = 325.3 V. V_{dc} = (325.3/6.283)(1 + 0.5) = 51.77 × 1.5 ≈ 77.6 V.")
Q("A single-phase fully controlled bridge converter with a highly inductive load operates as a line-commutated inverter when the firing angle is",
  "Greater than 90°", "Less than 90°", "Exactly 0°", "Exactly 45°",
  "V_{dc} = (2V_{m}/π) cos α becomes negative for α > 90°. With a suitable DC source in the load, power then flows from DC to AC (inversion).")
Q("A three-phase fully controlled bridge rectifier is fed from a 400 V (line) supply. Its average output voltage at α = 0° is approximately",
  "540 V", "270 V", "400 V", "311 V",
  "V_{dc} = (3√2V_{L}/π) cos α = 1.35 × 400 × 1 = 540 V.")
Q("A buck (step-down) chopper is fed from 200 V and operated at a duty cycle of 0.4. The average output voltage is",
  "80 V", "120 V", "333 V", "200 V",
  "V_{o} = D × V_{s} = 0.4 × 200 = 80 V.")
Q("A boost converter operates from a 100 V supply with a duty cycle of 0.5. The output voltage is",
  "200 V", "50 V", "100 V", "150 V",
  "V_{o} = V_{s}/(1 − D) = 100/(1 − 0.5) = 200 V.")
Q("A freewheeling diode across an inductive load in a controlled rectifier",
  "Prevents the output voltage from becoming negative", "Increases the ripple in the load current", "Reduces the input power factor", "Is needed only with resistive loads",
  "It provides a path for the load current when the supply voltage reverses, so the output voltage does not go negative. This improves the power factor and load current continuity.")
Q("An IGBT combines the",
  "High input impedance of a MOSFET with the low conduction loss of a BJT", "Low input impedance of a BJT with the high conduction loss of a MOSFET", "Characteristics of a diode and an SCR", "Bidirectional conduction of a TRIAC with gate turn-off",
  "The IGBT is voltage-controlled at the gate like a MOSFET and has a low on-state voltage like a BJT, making it ideal for medium-power inverters and drives.")
Q("A power MOSFET is",
  "A voltage-controlled majority-carrier device", "A current-controlled minority-carrier device", "A four-layer latching device", "A bidirectional thyristor",
  "Conduction is by majority carriers only, so there is no storage time; it switches very fast. Its on-resistance has a positive temperature coefficient, which helps current sharing.")
Q("In a three-phase bridge inverter operating in 180° conduction mode, the number of switches conducting at any instant is",
  "Three", "Two", "Four", "Six",
  "Each switch conducts for 180°, and a new switch turns on every 60°, so three switches (one or two from each half) conduct at a time. In 120° mode, two conduct.")
Q("A cycloconverter converts",
  "AC at one frequency directly to AC at another frequency", "DC to AC", "AC to DC", "DC to DC",
  "It is a direct AC-to-AC frequency changer without a DC link, used for large low-speed drives such as cement mills and ship propulsion.")
Q("Integral cycle control of an AC voltage controller is best suited to",
  "Heating loads with a large time constant", "Speed control of DC motors", "Light dimmers", "Precise speed control of small motors",
  "The switch passes a number of whole cycles and then blocks some, so the average power is controlled. The resulting on-off flicker does not matter for heaters.")
Q("Pulse width modulation in inverters is used mainly to",
  "Control the output voltage and reduce lower-order harmonics", "Increase the output frequency only", "Eliminate the need for switching devices", "Increase the DC input voltage",
  "PWM varies the output voltage within the inverter and pushes harmonics to higher frequencies, where they are easily filtered.")
Q("In V/f control of an induction motor, the ratio of voltage to frequency is kept constant in order to",
  "Keep the air-gap flux constant", "Keep the slip constant", "Keep the rotor current zero", "Keep the speed constant",
  "Air-gap flux ∝ V/f. Keeping V/f constant avoids saturation at low frequency and keeps the maximum torque nearly constant over the speed range.")
Q("The static Kramer drive is used for speed control of",
  "Slip-ring induction motors", "DC series motors", "Synchronous motors", "Squirrel-cage induction motors",
  "Slip power from the rotor is rectified and fed back to the supply through an inverter. This is slip power recovery, giving sub-synchronous speed control with good efficiency.")
Q("Natural (line) commutation of thyristors is used in",
  "Phase-controlled rectifiers fed from an AC supply", "DC choppers", "Voltage source inverters fed from DC", "Self-commutated DC-DC converters",
  "In an AC-fed converter the supply voltage reverses every half cycle, reverse-biasing the thyristor and turning it off without extra circuits.")
Q("A DIAC is mainly used for",
  "Triggering a TRIAC", "Rectifying high currents", "Voltage regulation", "Amplifying signals",
  "The DIAC is a bidirectional trigger diode that breaks over at a fixed voltage, giving a sharp pulse for TRIAC gates in fan regulators and light dimmers.")
Q("The ripple frequency in the output of a three-phase half-wave rectifier fed from a 50 Hz supply is",
  "150 Hz", "50 Hz", "100 Hz", "300 Hz",
  "A three-pulse converter gives 3 pulses per cycle: 3 × 50 = 150 Hz. A three-phase full-wave (six-pulse) bridge gives 300 Hz.")

# ---------------------------------------------------------------- 9. Microprocessors and Microcontrollers (12)
section("Microprocessors & Microcontrollers")
Q("The 8085 microprocessor has 16 address lines. The maximum memory it can address is",
  "64 KB", "1 MB", "16 KB", "256 bytes",
  "2^{16} = 65536 locations = 64 KB.")
Q("The highest-priority, non-maskable interrupt of the 8085 is",
  "TRAP", "RST 7.5", "INTR", "RST 5.5",
  "TRAP cannot be masked and has the highest priority, followed by RST 7.5, RST 6.5, RST 5.5 and INTR.")
Q("The ALE signal of the 8085 is used to",
  "Demultiplex the address/data bus AD_{0}–AD_{7}", "Enable the ALU", "Reset the processor", "Acknowledge an interrupt",
  "ALE (Address Latch Enable) goes high during the first clock of a machine cycle so that the lower address byte on AD_{0}–AD_{7} can be latched.")
Q("The number of flags in the flag register of the 8085 is",
  "5", "8", "6", "9",
  "The flags are Sign, Zero, Auxiliary Carry, Parity and Carry.")
Q("The addressing mode of the 8085 instruction MVI A, 32H is",
  "Immediate addressing", "Direct addressing", "Register indirect addressing", "Implied addressing",
  "The data 32H is part of the instruction itself, which is immediate addressing.")
Q("When a PUSH instruction is executed in the 8085, the stack pointer is",
  "Decremented by 2", "Incremented by 2", "Decremented by 1", "Unchanged",
  "PUSH stores a register pair (2 bytes) on the stack, which grows downwards, so SP is decremented by 2. POP increments it by 2.")
Q("The 8086 microprocessor has 20 address lines. Its maximum addressable memory is",
  "1 MB", "64 KB", "16 MB", "4 GB",
  "2^{20} = 1048576 bytes = 1 MB.")
Q("In the 8086, if CS = 2000H and IP = 0100H, the physical address of the next instruction is",
  "20100H", "02100H", "21000H", "2100H",
  "Physical address = segment × 10H + offset = 20000H + 0100H = 20100H.")
Q("The 8051 microcontroller has on-chip",
  "4 KB ROM and 128 bytes RAM", "8 KB ROM and 256 bytes RAM", "64 KB ROM and 4 KB RAM", "No ROM and 128 bytes RAM",
  "The basic 8051 has 4 KB of on-chip program memory (ROM) and 128 bytes of internal data RAM, 4 I/O ports, 2 timers and a serial port.")
Q("Mode 2 of the 8051 timer is",
  "8-bit auto-reload mode", "13-bit timer mode", "16-bit timer mode", "Split timer mode",
  "In mode 2, TL counts and is reloaded automatically from TH on overflow, which is useful for baud-rate generation.")
Q("The Intel 8253/8254 chip is a",
  "Programmable interval timer", "Programmable DMA controller", "Programmable interrupt controller", "Programmable peripheral interface",
  "It has three independent 16-bit counters with six modes, used for delays, rate generation and square waves. The 8259 is the interrupt controller and the 8257 the DMA controller.")
Q("The 8255 programmable peripheral interface provides",
  "24 I/O lines in three 8-bit ports", "16 I/O lines in two ports", "8 I/O lines in one port", "32 I/O lines in four ports",
  "Ports A, B and C (8 bits each); port C can be split into two 4-bit halves.")

# ---------------------------------------------------------------- 10. Signals, DSP and Communication (8)
section("Signals, DSP & Communication")
Q("A band-limited signal has a highest frequency of 4 kHz. Its Nyquist sampling rate is",
  "8 kHz", "4 kHz", "2 kHz", "16 kHz",
  "f_{s} = 2f_{max} = 2 × 4 = 8 kHz. Sampling below this causes aliasing.")
Q("The Z-transform of the unit impulse δ(n) is",
  "1", "z", "1/(1 − z^{−1})", "0",
  "Z{δ(n)} = Σ δ(n)z^{−n} = z^{0} = 1, with the whole z-plane as the region of convergence.")
Q("An important advantage of FIR filters over IIR filters is that FIR filters",
  "Are always stable and can have exactly linear phase", "Need fewer coefficients for the same sharpness", "Use feedback", "Have poles anywhere in the z-plane",
  "FIR filters have no feedback; all poles are at the origin, so they are always stable. With symmetric coefficients they have linear phase. IIR filters need fewer coefficients.")
Q("The number of stages in a radix-2 FFT for N = 8 points is",
  "3", "8", "4", "2",
  "Stages = log_{2}N = log_{2}8 = 3. The FFT needs (N/2)log_{2}N complex multiplications instead of N^{2} for the direct DFT.")
Q("An AM wave has a maximum amplitude of 15 V and a minimum amplitude of 5 V. Its modulation index is",
  "0.5", "0.33", "2", "0.75",
  "m = (V_{max} − V_{min})/(V_{max} + V_{min}) = (15 − 5)/(15 + 5) = 0.5.")
Q("The bandwidth of a DSB-AM signal with a maximum modulating frequency of 5 kHz is",
  "10 kHz", "5 kHz", "2.5 kHz", "20 kHz",
  "BW = 2f_{m} = 2 × 5 = 10 kHz (upper and lower sidebands).")
Q("In the OSI reference model, routing of packets between networks is the function of the",
  "Network layer", "Data link layer", "Transport layer", "Physical layer",
  "The network layer (layer 3) handles logical addressing and routing. The data link layer handles framing and MAC within a link.")
Q("The Fourier series of a periodic signal with even symmetry contains",
  "Only cosine terms (and possibly a DC term)", "Only sine terms", "Only odd harmonics", "Only even harmonics",
  "For an even function x(t) = x(−t), all sine coefficients b_{n} are zero. Odd functions contain only sine terms; half-wave symmetry gives only odd harmonics.")

# ---------------------------------------------------------------- 11. Renewable Energy and Utilization (14)
section("Renewable Energy & Utilization")
Q("The open-circuit voltage of a typical crystalline silicon solar cell is about",
  "0.6 V", "1.5 V", "6 V", "0.1 V",
  "A silicon cell gives about 0.5–0.6 V on open circuit, so many cells are connected in series in a module (e.g. 36 or 72 cells).")
Q("The fill factor of a solar cell is defined as",
  "P_{max}/(V_{oc} × I_{sc})", "V_{oc}/I_{sc}", "I_{sc}/V_{oc}", "(V_{oc} × I_{sc})/P_{max}",
  "It measures how square the I-V curve is; typical values are 0.7–0.85.")
Q("Maximum power point tracking (MPPT) in a solar PV system is used to",
  "Operate the PV array at the voltage that gives maximum power", "Track the movement of the sun mechanically", "Keep the battery fully discharged", "Limit the PV current to zero",
  "The maximum power point shifts with irradiance and temperature. The MPPT controller adjusts the converter duty cycle to keep the array at that point.")
Q("If the wind speed doubles, the power available in the wind becomes",
  "8 times", "2 times", "4 times", "16 times",
  "P = ½ρAV^{3}, so P ∝ V^{3}: 2^{3} = 8.")
Q("Wind at 10 m/s passes through a rotor swept area of 100 m^{2}. Taking air density as 1.2 kg/m^{3}, the power available in the wind is",
  "60 kW", "6 kW", "120 kW", "600 kW",
  "P = ½ρAV^{3} = 0.5 × 1.2 × 100 × 10^{3} = 60000 W = 60 kW. A turbine can extract at most 59.3% of this (Betz limit).")
Q("A fuel cell converts",
  "Chemical energy directly into electrical energy", "Heat energy into electrical energy", "Mechanical energy into electrical energy", "Electrical energy into chemical energy",
  "In a hydrogen-oxygen fuel cell the electrochemical reaction produces electricity, heat and water directly, without combustion, so it is not limited by the Carnot efficiency.")
Q("Ocean thermal energy conversion (OTEC) makes use of the",
  "Temperature difference between warm surface water and cold deep water", "Rise and fall of the tides", "Kinetic energy of the waves", "Salinity difference between sea and river water",
  "OTEC runs a heat engine on a temperature difference of about 20 °C between the surface and water about 1000 m deep.")
Q("The main constituent of biogas is",
  "Methane", "Hydrogen", "Carbon monoxide", "Nitrogen",
  "Biogas from anaerobic digestion contains about 55–65% methane and 35–45% carbon dioxide.")
Q("A lamp of 200 candela is placed 2 m vertically above a surface. The illuminance on the surface directly below the lamp is",
  "50 lux", "100 lux", "400 lux", "25 lux",
  "E = I/d^{2} = 200/2^{2} = 50 lux (inverse square law; cos θ = 1 directly below).")
Q("The SI unit of luminous flux is the",
  "Lumen", "Lux", "Candela", "Watt",
  "Luminous flux is measured in lumens. Illuminance is in lux (lm/m^{2}) and luminous intensity in candela (lm/sr).")
Q("DC series motors are preferred for electric traction mainly because they",
  "Develop a high starting torque", "Run at constant speed", "Need no starter", "Have a high power factor",
  "Torque ∝ I_{a}^{2} at low load, so they give a very high starting torque, and their speed falls automatically on gradients, sharing load well.")
Q("Dielectric heating is used for heating",
  "Non-conducting materials such as wood and plastics", "Steel billets", "Copper bars", "Aluminium sheets",
  "A high-frequency electric field causes dielectric loss inside an insulating material, heating it uniformly. Conducting metals are heated by induction heating.")
Q("Resistance welding works on the principle of",
  "Heat produced by I^{2}R at the contact between the workpieces", "Heat from an electric arc", "Heat from a gas flame", "Heat from electron bombardment",
  "A large current through the contact resistance of the pressed workpieces heats the spot to welding temperature (spot, seam, butt and projection welding).")
Q("A 60 W incandescent lamp is replaced by a 9 W LED lamp. Both are used for 5 hours a day for 30 days. The energy saved is",
  "7.65 kWh", "9 kWh", "1.53 kWh", "76.5 kWh",
  "Saving = (60 − 9) W × 5 h × 30 days = 51 × 150 = 7650 Wh = 7.65 kWh.")

# ---------------------------------------------------------------- build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figs01", os.path.join(_here, "figs-full-mock-01.py"))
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
        else: body.append(inline(line))
    out = "<br>".join(body)
    if pts:
        out += '<div class="pts"><b>📌 Quick recap</b><ul>' + "".join("<li>%s</li>" % inline(p) for p in pts) + "</ul></div>"
    return out

rng = random.Random(74)
sections, answers, total = [], Counter(), 0
for name, items in SECTIONS:
    qs = []
    for kind, q, opts, a, e, fig in items:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        if kind == "shuffle":
            order = [0, 1, 2, 3]; rng.shuffle(order)
            new = [opts[i] for i in order]; a = order.index(0); opts = new
        answers["ABCD"[a]] += 1
        qs.append({"type": "mcq", "marks": 1.5, "text": rich(q), "options": [rich(o) for o in opts],
                   "answer": a, "explanation": expl(e)})
        if fig: qs[-1]["figures"] = [FIG[fig]]
    total += len(qs)
    sections.append({"name": name, "questions": qs})
    print(f"{name:40s} {len(qs)}")
print("total", total, "answers", dict(sorted(answers.items())))
assert total == 200

test = {
  "id": "tnpsc-ae-full-mock-01", "exam": "TNPSC AE",
  "title": "TNPSC AE Electrical – Full Mock Test 1 (Paper I)",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "A complete 200-question practice paper covering all 11 subjects of the TNPSC AE (Electrical) syllabus — 300 marks, 3 hours.",
    "Treat this like the real exam: sit somewhere quiet, keep a pen and rough paper ready, and give it your full three hours. Every paper you finish makes the exam hall feel more familiar.",
    "All questions carry equal marks (1½ each). There is no negative marking, so attempt every question you can.",
    "Each question has options (A) to (D) and (E) Answer not known. Choose (E) only if you really cannot work it out.",
    "Use the section tabs or the question palette to move between subjects. The timer keeps running even if you close the page.",
    "After you submit, every solution is explained step by step with a Quick recap of related points — reading them is like revising the whole syllabus once more."
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Full Mock Test 1 – original questions modelled on the Paper I (degree standard) pattern.\n"
       "// Generated by gen.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-full-mock-01\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
