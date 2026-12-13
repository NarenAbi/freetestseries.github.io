# Generates data/tnpsc-ae-full-mock-04.js: Full Mock Test 4 (TNPSC AE Electrical, Code 400 pattern).
# Modelled on the 2025 Code 400 paper (Electronics → Renewable → Control → Measurements → Circuits →
# Power Electronics → Power Systems → DSP → Microprocessors → Machines → EM Fields): same areas, counts
# and styles, with new numbers and twists, many more diagram/graph questions, and off-syllabus items replaced.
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

# ============================================================ 1. Electronics (15)
section("Electronics")
Q("In a PAL (Programmable Array Logic) device,",
  "The AND array is programmable and the OR array is fixed", "Both AND and OR arrays are programmable",
  "The AND array is fixed and the OR array is programmable", "Both AND and OR arrays are fixed",
  "==PAL: programmable AND, fixed OR.== PLA: both programmable (most flexible). PROM: fixed AND (full decoder), programmable OR.\n• All three realise combinational logic in sum-of-products form.\n• A PLA is specified by inputs × product terms × outputs.")
Q("Which of the following statements about CMOS logic are correct?\n(1) Static power dissipation is very low.\n(2) Its noise margin is lower than that of TTL.\n(3) Its input impedance is very high.\n(4) Its fan-out is very low.",
  "(1) and (3) only", "(1) and (2) only", "(2) and (4) only", "(3) and (4) only",
  "CMOS draws current only while switching → ==very low static power==; gate input is an insulated MOS gate → ==very high input impedance==, so fan-out is large (≈50).\nIts noise margin (≈ 0.3 V_{DD}) is better than TTL (0.4 V), so (2) and (4) are false.\n• Dynamic power P = C V_{DD}^{2} f.\n• TTL is faster than standard CMOS; ECL is the fastest (non-saturating).")
Q("Any Boolean function of 4 variables can be realised with a single multiplexer of minimum size (using one variable and its complement at the data inputs)",
  "8 × 1", "16 × 1", "4 × 1", "2 × 1",
  "Use 3 variables on the select lines and feed the 4th variable as 0, 1, D or D′ → ==8 × 1 MUX== (2^{n−1} inputs).\n• Without this trick an n-variable function needs a 2^{n} × 1 MUX (16 × 1 for 4 variables).")
Q("For the inverting Schmitt trigger shown, the width of the hysteresis band (UTP − LTP) is",
  "4 V", "2 V", "24 V", "10 V",
  "Feedback fraction β = R_{1}/(R_{1} + R_{2}) = 10/60 = 1/6.\nUTP = +βV_{sat} = +2 V; LTP = −2 V → hysteresis = ==4 V==.\n• Hysteresis removes false triggering from noise; a Schmitt trigger converts a sine wave into a square wave.\n• Positive feedback is used (to the non-inverting input).", fig="schmitt")
Q("An RC phase-shift oscillator uses three identical sections with R = 10 kΩ and C = 0.01 μF. Its frequency of oscillation is about",
  "650 Hz", "1.59 kHz", "265 Hz", "6.5 kHz",
  "f = 1/(2πRC√6) = 1/(2π × 10^{4} × 10^{−8} × 2.449) = ==650 Hz==.\n• Each RC section gives 60° (total 180°); the amplifier gives another 180°.\n• Amplifier gain must be at least 29 (β = 1/29).\n• Wien-bridge oscillator: f = 1/(2πRC), gain ≥ 3.")
Q("For the op-amp circuit shown, the output voltage v_{o} and the input current i_{1} are",
  "−2.5 V and 0.25 mA", "+3 V and 0.25 mA", "−2.5 V and 0.05 mA", "+2.5 V and 0.25 mA",
  "Inverting amplifier: v_{o} = −(R_{f}/R_{1})v_{i} = −(10/2) × 0.5 = ==−2.5 V==.\nThe inverting input is a virtual ground, so i_{1} = v_{i}/R_{1} = 0.5 V/2 kΩ = ==0.25 mA==.\n• Non-inverting gain = 1 + R_{f}/R_{1} (would give +3 V here).\n• Input resistance of the inverting amplifier = R_{1}.", fig="inv_amp")
Q("The minimal sum-of-products expression for the function F(A, B, C) in the K-map shown is (′ denotes complement)",
  "C′ + AB′", "C′ + AB", "A + C′", "B′C′ + A",
  "Group the four corner-and-edge cells m0, m2, m4, m6 → ==C′== (quad). Pair m4, m5 → ==AB′==.\nF = C′ + AB′.\n• Cells in the first and last columns are adjacent (map wraps round).\n• A + C′ is wrong because it would also include m7 (A = 1, BC = 11), which is 0.", fig="kmap")
Q("In the circuit shown, the current I through the LED is about",
  "6.67 mA", "8 mA", "7.53 mA", "5.33 mA",
  "I = (12 − V_{F})/R = (12 − 2)/1.5 kΩ = ==6.67 mA==.\n• Typical forward voltage: red LED ≈ 1.8–2 V, blue/white ≈ 3 V; silicon diode 0.7 V (that value would give 7.53 mA).\n• LEDs are made of direct band-gap compounds such as GaAs, GaAsP and GaN — not silicon.", fig="led")
Q("Thermal runaway in a bipolar transistor is mainly caused by the increase, with temperature, of",
  "Reverse saturation current I_{CBO}", "Base–emitter voltage V_{BE}", "Base width", "Collector resistance",
  "I_{CBO} roughly ==doubles for every 10 °C rise==. More I_{C} → more heat → more I_{CBO}: a self-feeding loop (thermal runaway).\n• Cure: stabilisation (emitter resistor, voltage-divider bias) and heat sinks.\n• V_{BE} falls by about 2.5 mV/°C.\n• Stability factor S = ΔI_{C}/ΔI_{CBO}; ideal S = 1.")
Q("Light falls uniformly on an n-type semiconductor bar, generating electron–hole pairs at G = 10^{20} cm^{−3} s^{−1}. If the hole lifetime is 10 μs, the steady-state excess hole density is",
  "10^{15} cm^{−3}", "10^{25} cm^{−3}", "10^{14} cm^{−3}", "10^{−15} cm^{−3}",
  "In steady state generation = recombination: Δp = G τ_{p} = 10^{20} × 10 × 10^{−6} = ==10^{15} cm^{−3}==.\n• Diffusion length L_{p} = √(D_{p} τ_{p}).\n• Einstein relation: D/μ = kT/q ≈ 26 mV at 300 K.")
Q("Which of the following statements about the common-emitter (CE) amplifier are correct?\n(i) Output is 180° out of phase with the input.\n(ii) It gives the highest power gain of the three configurations.\n(iii) It has the highest input impedance of the three configurations.",
  "(i) and (ii) only", "(i) and (iii) only", "(ii) and (iii) only", "(i), (ii) and (iii)",
  "CE: phase reversal and ==highest power gain== (both current and voltage gain are high). The highest input impedance belongs to CC (emitter follower), so (iii) is false.\n• CB: lowest input impedance, current gain < 1, used at high frequency.\n• CC: voltage gain ≈ 1, used as a buffer.")
Q("A transistor has a common-base current gain α = 0.98. Its common-emitter current gain β is",
  "49", "0.98", "50", "98",
  "β = α/(1 − α) = 0.98/0.02 = ==49==.\n• α = β/(1 + β); γ (CC gain) = 1 + β = 50.\n• I_{E} = I_{B} + I_{C}.")
Q("An amplifier has an open-loop gain of 200. With a negative feedback factor β = 0.04, the closed-loop gain is about",
  "22.2", "8", "50", "25",
  "A_{f} = A/(1 + Aβ) = 200/(1 + 8) = ==22.2==.\n• Negative feedback reduces gain but increases bandwidth (by 1 + Aβ), stabilises gain and reduces distortion and noise.\n• When Aβ ≫ 1, A_{f} ≈ 1/β = 25.")
Q("A Darlington pair is made of two transistors each with β = 50. Its overall current gain is about",
  "2500", "100", "50", "51",
  "Overall gain β_{D} ≈ β_{1}β_{2} = 50 × 50 = ==2500==.\n• Both stages are emitter followers (CC–CC), so input impedance is very high and voltage gain ≈ 1.\n• Drawback: V_{BE} ≈ 1.4 V and higher leakage.")
Q("From the output characteristic of a transistor shown (I_{B} constant), the output resistance r_{o} in the active region is",
  "20 kΩ", "2.67 kΩ", "0.5 kΩ", "40 kΩ",
  "r_{o} = ΔV_{CE}/ΔI_{C} = (12 − 2) V/(4.5 − 4.0) mA = 10/0.5 = ==20 kΩ==.\n• The slope of the active-region line is due to base-width modulation (Early effect).\n• r_{o} ≈ V_{A}/I_{C}, where V_{A} is the Early voltage.", fig="ro_graph")

# ============================================================ 2. Renewable Energy (25)
section("Renewable Energy")
Q("The energy that a battery can store per unit mass is called its",
  "Specific energy (Wh/kg)", "Specific power (W/kg)", "Energy density (Wh/L)", "Cycle life",
  "==Specific energy = Wh/kg== (gravimetric). Energy density = Wh/L (volumetric). Specific power = W/kg (how fast energy can be delivered).\n• Li-ion ≈ 150–250 Wh/kg; lead-acid ≈ 30–40 Wh/kg.\n• Cycle life = number of charge–discharge cycles before capacity falls to 80 %.")
Q("In the wind-turbine power curve shown, the speeds marked V_{1}, V_{2} and V_{3} are respectively",
  "Cut-in, rated and cut-out speeds", "Rated, cut-in and cut-out speeds", "Cut-out, rated and cut-in speeds", "Cut-in, cut-out and rated speeds",
  "Power starts at the ==cut-in speed V_{1}== (≈3–4 m/s), reaches rated power at the ==rated speed V_{2}== (≈12–14 m/s) and is held constant by pitch control, and the turbine is shut down at the ==cut-out speed V_{3}== (≈25 m/s) for safety.\n• Between V_{1} and V_{2}, power ∝ v^{3}.", fig="wind_curve")
Q("For a hydrogen–oxygen fuel cell, ΔG = −237 kJ/mol and 2 electrons are transferred per molecule of H_{2}. The ideal (reversible) cell voltage is about",
  "1.23 V", "0.62 V", "2.46 V", "1.48 V",
  "E = −ΔG/(nF) = 237 000/(2 × 96 485) = ==1.23 V==.\n• 1.48 V is the thermoneutral voltage (using ΔH = −286 kJ/mol).\n• Practical cell voltage under load ≈ 0.6–0.8 V, so cells are stacked in series.")
Q("According to Betz's limit, the maximum fraction of the power in the wind that a turbine can extract is",
  "16/27 (59.3 %)", "1/2 (50 %)", "2/3 (66.7 %)", "8/27 (29.6 %)",
  "C_{p,max} = ==16/27 = 0.593==, reached when the downstream wind speed is one-third of the upstream speed.\n• Practical turbines achieve C_{p} ≈ 0.40–0.50.\n• Power extracted P = ½ρAv^{3}C_{p}.")
Q("Wind of speed 10 m/s and density 1.2 kg/m^{3} passes through a rotor swept area of 100 m^{2}. The power available in the wind is",
  "60 kW", "6 kW", "600 kW", "120 kW",
  "P = ½ρAv^{3} = 0.5 × 1.2 × 100 × 10^{3} = ==60 000 W = 60 kW==.\n• P ∝ v^{3}: doubling wind speed gives 8 times the power.\n• P ∝ A ∝ D^{2}.")
Q("If the rotor diameter of a wind turbine is doubled (wind speed unchanged), the power available becomes",
  "Four times", "Two times", "Eight times", "Half",
  "P = ½ρAv^{3} and A = πD^{2}/4 → P ∝ D^{2}. Doubling D → ==4 times== the power.\n• Doubling the wind speed → 8 times.\n• Air density falls with altitude and temperature, reducing power.")
Q("The fuel cell best suited for electric vehicles because of its low operating temperature (about 80 °C), quick start-up and high power density is the",
  "Proton exchange membrane fuel cell (PEMFC)", "Solid oxide fuel cell (SOFC)", "Molten carbonate fuel cell (MCFC)", "Phosphoric acid fuel cell (PAFC)",
  "==PEMFC== uses a polymer membrane electrolyte, works at ≈ 60–80 °C and starts fast — ideal for vehicles.\n• SOFC ≈ 800–1000 °C and MCFC ≈ 650 °C: high-temperature, for stationary power.\n• PAFC ≈ 200 °C; alkaline FC (AFC) was used in space missions.")
ARQ("Doubly-fed induction generators (DFIG) are widely used in large variable-speed wind turbines.",
    "The power converter of a DFIG handles only the slip power, about 25–30 % of the generator rating.", 0,
    "Both true. Because the rotor-side converter carries only the ==slip power==, a DFIG gives variable-speed operation with a small, cheap converter — the reason it is popular.\n• Induction generators also tolerate the varying rotor speed caused by changing wind.\n• Full-converter PMSG turbines need a converter rated for 100 % power.")
Q("A 100 Ah battery is discharged at a 0.5 C rate. The discharge current is",
  "50 A", "200 A", "100 A", "5 A",
  "C-rate: 1 C = current that discharges the full capacity in 1 h = 100 A. 0.5 C = ==50 A== (lasting about 2 h).\n• Higher discharge rates reduce the usable capacity (Peukert effect).\n• Depth of discharge (DoD) strongly affects cycle life.")
Q("The typical cut-in wind speed of a modern wind turbine is",
  "3 to 4 m/s", "10 to 12 m/s", "25 m/s", "0.5 m/s",
  "Turbines begin generating at about ==3–4 m/s== (cut-in), reach rated power at 12–14 m/s and shut down at about 25 m/s (cut-out).\n• Useful wind-power range: about 5 to 25 m/s.")
Q("In a brushless DC (BLDC) motor used in electric vehicles, commutation is done by",
  "An electronic inverter switched by rotor-position (Hall) sensors", "Brushes and a mechanical commutator", "Slip rings", "A centrifugal switch",
  "The permanent magnets are on the rotor and the windings on the stator; ==electronic commutation using rotor-position sensors== replaces brushes.\n• Advantages: high efficiency, high power density, low maintenance and low noise.\n• Its back-emf is trapezoidal (PMSM: sinusoidal).")
Q("Pitch control in a wind turbine is mainly used to",
  "Limit the power and speed above rated wind speed by turning the blades", "Keep the rotor facing the wind", "Measure the wind speed", "Store energy in the gearbox",
  "Turning the blades about their long axis changes the angle of attack → ==limits power above rated speed== and feathers the blades for shut-down.\n• Yaw control keeps the rotor facing the wind.\n• Stall control (fixed pitch) uses blade aerodynamics to limit power.")
Q("A wind turbine rotor of radius 40 m turns at 18 rpm in a wind of 10 m/s. Its tip-speed ratio is about",
  "7.5", "0.75", "75", "3.8",
  "Tip speed = ωR = (2π × 18/60) × 40 = 1.885 × 40 = 75.4 m/s.\nλ = tip speed/wind speed = 75.4/10 ≈ ==7.5==.\n• Three-blade turbines have optimum λ ≈ 6–8; fewer blades → higher optimum λ.")
Q("The instrument used to measure direct (beam) solar radiation is the",
  "Pyrheliometer", "Pyranometer", "Sunshine recorder", "Anemometer",
  "==Pyrheliometer== tracks the sun and measures beam radiation. Pyranometer measures global (beam + diffuse) radiation on a horizontal surface; with a shading ring it measures diffuse radiation.\n• Sunshine recorder (Campbell–Stokes) measures hours of bright sunshine.\n• Anemometer measures wind speed.")
Q("From the I–V characteristic of a solar cell shown, the fill factor is about",
  "0.77", "0.83", "0.92", "0.70",
  "FF = (V_{m}I_{m})/(V_{oc}I_{sc}) = (0.5 × 4.6)/(0.6 × 5) = 2.3/3.0 = ==0.77==.\n• Maximum power P_{m} = FF × V_{oc} × I_{sc} = 2.3 W.\n• Good silicon cells have FF ≈ 0.75–0.85; series resistance lowers FF.", fig="pv_iv")
Q("A 300 W solar module has an area of 1.6 m^{2}. Under standard test conditions (1000 W/m^{2}) its efficiency is",
  "18.75 %", "30 %", "1.875 %", "16 %",
  "η = P_{max}/(G × A) = 300/(1000 × 1.6) = ==18.75 %==.\n• STC: 1000 W/m^{2}, 25 °C cell temperature, AM 1.5.\n• Cell efficiency falls by about 0.4–0.5 % per °C rise in temperature.")
Q("To increase the current output of a solar PV array, the modules are connected in",
  "Parallel", "Series", "Series opposition", "Delta",
  "==Parallel → currents add==; series → voltages add.\n• Bypass diodes (across modules) limit hot-spot damage when cells are shaded; blocking diodes (in strings) prevent reverse current.")
Q("When the sun is directly overhead (at the zenith), the air mass is",
  "AM 1", "AM 0", "AM 1.5", "AM 2",
  "Air mass = 1/cos θ_{z}; with θ_{z} = 0 → ==AM 1==.\n• AM 0 = outside the atmosphere (solar constant ≈ 1367 W/m^{2}).\n• AM 1.5 (θ_{z} ≈ 48°) is used for standard testing of PV modules.")
Q("For a hydrogen fuel cell, ΔG = −237 kJ/mol and ΔH = −286 kJ/mol. Its maximum (ideal) thermodynamic efficiency is about",
  "83 %", "100 %", "50 %", "59.3 %",
  "η_{max} = ΔG/ΔH = 237/286 = ==0.83 (83 %)==.\n• Fuel cells are not limited by the Carnot efficiency because they convert chemical energy directly into electricity.\n• Practical efficiency ≈ 40–60 %.")
Q("A solar lantern uses a 9 W LED lamp for 5 hours a day from a 12 V battery. The battery capacity needed per day is",
  "3.75 Ah", "45 Ah", "4.5 Ah", "9 Ah",
  "Energy = 9 × 5 = 45 Wh/day; Ah = Wh/V = 45/12 = ==3.75 Ah/day==.\n• In design, divide further by the allowed depth of discharge and battery efficiency to size the battery.")
Q("As per the Indian classification of hydro power plants, a micro hydel plant has a capacity of",
  "Up to 100 kW", "101 kW to 2 MW", "2 MW to 25 MW", "Above 25 MW",
  "Micro: ==up to 100 kW==; mini: 101 kW – 2 MW; small hydro: up to 25 MW (MNRE).\n• Small hydro plants are usually run-of-river with little storage.")
Q("At the maximum power point of a PV module,",
  "dP/dV = 0", "dI/dV = 0", "V = V_{oc}", "I = I_{sc}",
  "P = VI is maximum where ==dP/dV = 0== (equivalently dI/dV = −I/V, used by incremental-conductance MPPT).\n• Perturb & Observe MPPT changes V and watches the change in P.\n• At V_{oc} and at I_{sc} the output power is zero.")
Q("Compared with a battery, a supercapacitor has",
  "Higher power density but lower energy density", "Higher energy density but lower power density", "Higher energy and power density", "Lower energy and power density",
  "Supercapacitors store charge electrostatically (double layer) → ==very high power density== and cycle life (> 10^{5} cycles), but ==low energy density== (≈ 5–10 Wh/kg).\n• Used with batteries in EVs for regenerative braking and peak power.\n• Energy E = ½CV^{2}.")
Q("The energy that can be extracted from a tidal basin in one tide is proportional to",
  "The square of the tidal range", "The tidal range", "The cube of the tidal range", "The square root of the tidal range",
  "Energy = ½ρgAR^{2} → ==∝ R^{2}== (R = tidal range, A = basin area).\n• Single-basin, double-basin and ebb/flood generation schemes are used.\n• Kislaya Guba (Russia) and La Rance (France) are well-known tidal plants.")
Q("Which of the following is NOT a renewable source of energy?",
  "Nuclear fission", "Geothermal", "Tidal", "Biomass",
  "==Nuclear fission uses uranium — a finite (non-renewable) fuel==, though it is low-carbon.\n• Renewable: solar, wind, hydro, tidal, wave, geothermal, biomass, ocean thermal (OTEC).")

# ============================================================ 3. Control Systems (15)
section("Control Systems")
Q("A system has the state model ẋ = Ax + Bu, y = Cx with A = [0 1; −2 −3], B = [0; 1] and C = [1 0]. Its transfer function Y(s)/U(s) is",
  "1/(s^{2} + 3s + 2)", "s/(s^{2} + 3s + 2)", "1/(s^{2} + 2s + 3)", "(s + 3)/(s^{2} + 3s + 2)",
  "G(s) = C(sI − A)^{−1}B + D. This is the phase-variable (controllable canonical) form, so the last row of A gives the denominator: s^{2} + 3s + 2, and with C = [1 0] the numerator is 1 → ==1/(s^{2} + 3s + 2)==.\n• Poles of the transfer function = eigenvalues of A.\n• Characteristic equation: |sI − A| = 0.")
Q("The eigenvalues of the system matrix A = [0 1; −6 −5] are",
  "−2 and −3", "2 and 3", "−1 and −6", "−5 and −1",
  "|λI − A| = λ(λ + 5) + 6 = λ^{2} + 5λ + 6 = 0 → ==λ = −2, −3==.\n• Sum of eigenvalues = trace (−5); product = determinant (6).\n• All eigenvalues in the left half → asymptotically stable.")
Q("For ẋ = Ax with A = [−1 0; 0 −2], the state transition matrix φ(t) is",
  "[e^{−t} 0; 0 e^{−2t}]", "[e^{t} 0; 0 e^{2t}]", "[e^{−t} e^{−2t}; 0 e^{−2t}]", "[e^{−2t} 0; 0 e^{−t}]",
  "For a diagonal A, φ(t) = e^{At} = ==diag(e^{−t}, e^{−2t})==.\n• In general φ(t) = L^{−1}[(sI − A)^{−1}].\n• Properties: φ(0) = I; φ^{−1}(t) = φ(−t); φ(t_{1} + t_{2}) = φ(t_{1})φ(t_{2}).")
Q("The open-loop transfer function of a unity-feedback system is G(s) = 3/[s(s + 1)(s + 2)]. The gain margin is",
  "2 (6 dB)", "6 (15.6 dB)", "0.5 (−6 dB)", "3 (9.5 dB)",
  "Phase crossover: ∠G = −180° → tan^{−1}ω + tan^{−1}(ω/2) = 90° → ω_{pc} = √2 rad/s.\n|G(j√2)| = 3/(√2 × √3 × √6) = 3/6 = 0.5 → GM = 1/0.5 = ==2 (≈ 6 dB)==.\n• The system becomes marginally stable at K = 6 (agrees with Routh).\n• GM > 1 (positive dB) → stable.")
Q("For the root locus of G(s)H(s) = K/[s(s + 4)(s + 5)], the asymptotes meet the real axis at",
  "−3", "−4.5", "+3", "−9",
  "Centroid σ = (Σ poles − Σ zeros)/(n − m) = (0 − 4 − 5 − 0)/3 = ==−3==.\n• Asymptote angles = (2q + 1)180°/(n − m) = 60°, 180°, 300°.\n• Root locus starts at open-loop poles (K = 0) and ends at zeros or infinity.")
Q("Adding a pole to the open-loop transfer function of a system generally",
  "Shifts the root locus to the right and reduces relative stability", "Shifts the root locus to the left and improves stability", "Has no effect on the root locus", "Removes the steady-state error completely",
  "An added open-loop pole ==pulls the root locus towards the right half plane== → more oscillatory, less stable.\n• Adding a zero pulls the locus to the left (like derivative/PD action) and improves stability.\n• An added pole at the origin (integral action) improves steady-state accuracy.")
Q("For the unity-feedback system shown, the steady-state error for a unit-ramp input is",
  "0.2", "0", "∞", "0.5",
  "Type-1 system. K_{v} = lim_{s→0} sG(s) = 10/2 = 5 → e_{ss} = 1/K_{v} = ==0.2==.\n• Type 0: finite step error, infinite ramp error; type 1: zero step error, finite ramp error; type 2: zero ramp error.\n• Step error = 1/(1 + K_{p}); parabolic error = 1/K_{a}.", fig="ctl_block")
Q("The phase-lead network G_{c}(s) = (1 + 0.4s)/(1 + 0.1s) provides a maximum phase lead of about",
  "36.9° at 5 rad/s", "53.1° at 5 rad/s", "36.9° at 2.5 rad/s", "30° at 10 rad/s",
  "T = 0.4, α = 0.25. sin φ_{m} = (1 − α)/(1 + α) = 0.75/1.25 = 0.6 → φ_{m} = ==36.9°==, at ω_{m} = 1/(T√α) = 1/(0.4 × 0.5) = ==5 rad/s==.\n• Lead compensation improves transient response and bandwidth; lag compensation improves steady-state error.")
Q("The characteristic equation of a closed-loop system is s^{3} + 2s^{2} + 4s + K = 0. The system is stable for",
  "0 < K < 8", "K > 8", "0 < K < 4", "K < 2",
  "Routh array: s^{3}: 1, 4; s^{2}: 2, K; s^{1}: (8 − K)/2; s^{0}: K.\nNo sign change → K > 0 and 8 − K > 0 → ==0 < K < 8==.\n• At K = 8 the system oscillates at ω = √(K/2) = 2 rad/s (auxiliary equation 2s^{2} + 8 = 0).")
Q("In the force–voltage analogy, the mass M of a mechanical system corresponds to",
  "Inductance L", "Capacitance C", "Resistance R", "Conductance G",
  "Force–voltage (series RLC): M ↔ ==L==, B ↔ R, K ↔ 1/C, velocity ↔ current.\n• Force–current (parallel): M ↔ C, B ↔ 1/R, K ↔ 1/L, velocity ↔ voltage.")
Q("Which of the following statements about BIBO stability are correct?\n(1) If all poles lie in the left half of the s-plane, the system is stable.\n(2) A simple pole at the origin makes the system BIBO unstable.\n(3) A pole in the right half of the s-plane makes the system unstable.",
  "(1), (2) and (3)", "(1) only", "(1) and (3) only", "(2) and (3) only",
  "(1) and (3) are basic results. (2): a pole at the origin integrates a bounded step into an unbounded ramp → ==BIBO unstable== (marginally stable in the impulse sense). So all three are correct.\n• Simple non-repeated poles on the jω axis → marginally stable; repeated poles on the jω axis → unstable.")
Q("A discrete-time system is described by y(k + 1) − 0.5y(k) = u(k). Its pulse transfer function Y(z)/U(z) is",
  "1/(z − 0.5)", "z/(z − 0.5)", "1/(z + 0.5)", "(z − 0.5)",
  "Taking z-transforms (zero initial conditions): zY(z) − 0.5Y(z) = U(z) → ==Y/U = 1/(z − 0.5)==.\n• Stability in the z-plane: all poles inside the unit circle (here z = 0.5 → stable).\n• s-plane left half ↔ inside of unit circle (z = e^{sT}).")
Q("The final value of f(t) whose Laplace transform is F(s) = 10(s + 2)/[s(s^{2} + 4s + 5)] is",
  "4", "0", "10", "2",
  "All poles of sF(s) are in the left half (s^{2} + 4s + 5 → −2 ± j), so the final value theorem applies:\nf(∞) = lim_{s→0} sF(s) = 10 × 2/5 = ==4==.\n• Initial value: f(0^{+}) = lim_{s→∞} sF(s) = 0 here.\n• FVT fails if sF(s) has poles on the jω axis or in the right half.")
Q("For the block diagram shown, the closed-loop transfer function C(s)/R(s) is",
  "(G_{1} + G_{2})G_{3}/[1 + (G_{1} + G_{2})G_{3}]", "G_{1}G_{2}G_{3}/(1 + G_{1}G_{2}G_{3})",
  "(G_{1} + G_{2})G_{3}/[1 − (G_{1} + G_{2})G_{3}]", "(G_{1} + G_{2} + G_{3})/(1 + G_{3})",
  "Parallel blocks add: G_{1} + G_{2}. In series with G_{3}: G = (G_{1} + G_{2})G_{3}. With unity negative feedback: ==G/(1 + G)==.\n• Series blocks multiply; parallel blocks add; feedback loop → G/(1 ± GH).", fig="ctl_reduce")
Q("The closed-loop poles of a second-order system are shown in the s-plane. The damping ratio ζ and the undamped natural frequency ω_{n} are",
  "ζ = 0.6, ω_{n} = 5 rad/s", "ζ = 0.75, ω_{n} = 5 rad/s", "ζ = 0.6, ω_{n} = 4 rad/s", "ζ = 0.8, ω_{n} = 3 rad/s",
  "Poles: −3 ± j4. ω_{n} = distance from origin = √(3^{2} + 4^{2}) = ==5 rad/s==; ζ = cos θ = σ/ω_{n} = 3/5 = ==0.6==.\nω_{d} = 4 rad/s; peak overshoot = e^{−πζ/√(1−ζ^{2})} ≈ 9.5 %.\n• Settling time (2 %) = 4/(ζω_{n}) = 4/3 s.", fig="pz")

# ============================================================ 4. Measurements & Instrumentation (20)
section("Measurements & Instrumentation")
Q("An average-responding voltmeter, calibrated to read the rms value of a sine wave, is used to measure a symmetrical triangular wave. Its reading error is about",
  "−3.9 %", "+11 %", "0 %", "−11 %",
  "The meter reads 1.11 × (average). For a triangular wave, rms = 1.155 × average (form factor 1.155).\nError = (1.11 − 1.155)/1.155 = ==−3.9 %== (reads low).\n• For a square wave (FF = 1) the same meter reads +11 % high.\n• A true-rms meter reads correctly for any waveform.")
Q("An oscilloscope has a bandwidth of DC to 20 MHz. The fastest rise time it can display is about",
  "17.5 ns", "35 ns", "50 ns", "1.75 ns",
  "t_{r} ≈ 0.35/BW = 0.35/(20 × 10^{6}) = ==17.5 ns==.\n• For accurate display the scope rise time should be 3–5 times faster than the signal's.")
Q("A PMMC movement has a full-scale current of 50 μA. As a voltmeter, its sensitivity is",
  "20 kΩ/V", "50 kΩ/V", "2 kΩ/V", "200 kΩ/V",
  "Sensitivity S = 1/I_{fs} = 1/(50 × 10^{−6}) = ==20 000 Ω/V==.\n• Voltmeter resistance on a range = S × range (e.g. 20 kΩ/V × 10 V = 200 kΩ).\n• Higher sensitivity → less loading.")
Q("In the circuit shown, a voltmeter of sensitivity 20 kΩ/V on its 50 V range is connected across the lower 1 MΩ resistor. Its reading is about",
  "33.3 V", "50 V", "66.7 V", "25 V",
  "Meter resistance = 20 kΩ/V × 50 V = 1 MΩ. Lower arm = 1 MΩ ∥ 1 MΩ = 0.5 MΩ.\nReading = 100 × 0.5/(1 + 0.5) = ==33.3 V== (true value 50 V → loading error −33 %).\n• Loading is serious when meter resistance is comparable to the circuit resistance.", fig="loading")
Q("A 1 mA meter with internal resistance 100 Ω is to be used as a 0–100 V voltmeter. The series multiplier resistance needed is",
  "99.9 kΩ", "100 kΩ", "99.9 Ω", "100.1 kΩ",
  "R_{s} = V/I_{fs} − R_{m} = 100/0.001 − 100 = 100 000 − 100 = ==99 900 Ω==.\n• Shunt (ammeter): R_{sh} = R_{m}/(m − 1), m = I/I_{m}.")
Q("Power is calculated as P = V^{2}/R. If V is measured with a limiting error of ±1 % and R with ±0.5 %, the limiting error in P is",
  "±2.5 %", "±1.5 %", "±2 %", "±0.5 %",
  "For a product of powers, relative errors add with their exponents: δP/P = 2(δV/V) + δR/R = 2 × 1 + 0.5 = ==±2.5 %==.\n• For sums/differences, absolute errors add.")
Q("A 3½-digit digital voltmeter on its 2 V range has a resolution of",
  "1 mV", "10 mV", "0.1 mV", "2 mV",
  "A 3½-digit meter displays up to 1999 counts → on the 2 V range, 1 count = ==0.001 V = 1 mV==.\n• Resolution of an n-digit display = 1/10^{n}.\n• Sensitivity = smallest change detectable on the lowest range.")
Q("A Q-meter works on the principle of",
  "Series resonance", "Parallel resonance", "Mutual induction", "Self-balancing bridge",
  "At ==series resonance== the voltage across the capacitor = Q × applied voltage, so the voltmeter across C is calibrated directly in Q.\n• Used to measure Q, inductance, self-capacitance of coils.")
Q("Hay's bridge is preferred for the measurement of inductance of coils having",
  "High Q (Q > 10)", "Low Q (Q < 1)", "Medium Q (1 < Q < 10)", "Zero resistance",
  "Hay's bridge: ==high-Q coils (Q > 10)==. Maxwell's inductance–capacitance bridge: medium Q (1 < Q < 10).\n• Anderson's bridge: precise measurement of self-inductance over a wide range.\n• Owen's bridge: inductance in terms of capacitance.")
Q("The Schering bridge is used to measure",
  "Capacitance and dielectric loss (tan δ)", "Self-inductance", "Frequency", "Very low resistance",
  "==Schering bridge: capacitance and dissipation factor (tan δ) of insulation==, especially at high voltage.\n• Wien bridge: frequency (and as an oscillator).\n• Kelvin double bridge: resistance below 1 Ω.")
Q("Errors caused by friction in the bearings of a meter movement are classified as",
  "Instrumental errors (systematic)", "Environmental errors", "Gross errors", "Random errors",
  "Defects in the instrument itself — friction, worn springs, calibration — are ==instrumental errors==, a type of systematic error.\n• Systematic errors: instrumental, environmental, observational.\n• Gross errors: human mistakes; random errors: unknown causes, treated statistically.")
Q("The secondary of a current transformer must never be open-circuited while the primary is carrying current, because",
  "A very high voltage is induced and the core may saturate", "The primary current becomes zero", "The ratio error becomes zero", "The CT starts working as an autotransformer",
  "With the secondary open there is no back-mmf; the whole primary mmf magnetises the core → ==dangerous high secondary voltage and core saturation== (heating and permanent ratio error).\n• Always short the secondary before removing the burden.\n• CT burden is expressed in VA at rated secondary current (1 A or 5 A).")
Q("Resistances of the order of a few milli-ohms are best measured using",
  "Kelvin's double bridge", "Wheatstone bridge", "Megger", "Ohmmeter (series type)",
  "==Kelvin double bridge== eliminates lead and contact resistance → low resistances (< 1 Ω).\n• Wheatstone bridge: medium (1 Ω – 100 kΩ).\n• Megger / loss-of-charge method: high resistance and insulation.")
Q("An energy meter has a constant of 1200 revolutions per kWh. When a 2 kW load is supplied for 30 minutes, the disc makes",
  "1200 revolutions", "2400 revolutions", "600 revolutions", "40 revolutions",
  "Energy = 2 kW × 0.5 h = 1 kWh → revolutions = 1200 × 1 = ==1200==.\n• Creeping: slow rotation with no load, prevented by holes in the disc.\n• Braking (damping) torque is from a permanent magnet.")
Q("In an electrodynamometer wattmeter,",
  "The fixed coil is the current coil and the moving coil is the pressure coil", "The fixed coil is the pressure coil and the moving coil is the current coil",
  "Both coils are connected in series with the load", "Both coils are connected across the supply",
  "==Fixed (current) coil in series with the load==; moving (pressure) coil, with a high series resistance, across the supply.\n• It reads V I cos φ on both AC and DC.\n• Low-power-factor wattmeters use compensation for the pressure-coil current.")
Q("A strain gauge of resistance 120 Ω and gauge factor 2 is subjected to a strain of 500 × 10^{−6}. The change in its resistance is",
  "0.12 Ω", "0.06 Ω", "1.2 Ω", "0.24 Ω",
  "ΔR = GF × ε × R = 2 × 500 × 10^{−6} × 120 = ==0.12 Ω==.\n• Gauge factor GF = (ΔR/R)/(Δl/l); metal foil ≈ 2, semiconductor ≈ 100+.\n• A Wheatstone bridge (quarter/half/full) converts ΔR to voltage.")
Q("A thermistor generally has",
  "A large negative temperature coefficient of resistance", "A small positive temperature coefficient", "Zero temperature coefficient", "A linear resistance–temperature characteristic",
  "Most thermistors are ==NTC — resistance falls steeply and non-linearly with temperature== — giving very high sensitivity over a narrow range.\n• RTD (platinum): positive, nearly linear.\n• Thermocouple: self-generating (Seebeck effect).")
Q("The rms thermal (Johnson) noise voltage of a resistor R at absolute temperature T over bandwidth B is proportional to",
  "√(RTB)", "RTB", "√R only", "1/√B",
  "V_{n} = ==√(4kTRB)==, where k = Boltzmann's constant.\n• Thermal noise is white (flat spectrum) and caused by random motion of free electrons.\n• Shot noise arises from random arrival of carriers across a junction: I_{n} = √(2qIB).")
Q("Which transducer is used to measure linear displacement and gives an AC output whose phase indicates the direction of motion?",
  "LVDT", "Thermocouple", "Strain gauge", "Photodiode",
  "The ==LVDT== (linear variable differential transformer) has one primary and two secondaries connected in opposition; output magnitude ∝ displacement and its phase shows the direction.\n• Null at the central core position; very low friction and high resolution.")
Q("Two sinusoids of the same frequency are displayed on a dual-trace CRO as shown. The phase difference between them is",
  "45°", "90°", "22.5°", "30°",
  "One cycle (360°) = 8 divisions → 1 division = 45°. Shift = 1 division → ==45°==.\n• Lissajous method: sin φ = y_{0}/y_{max} from the ellipse.\n• A spectrum analyser shows amplitude versus frequency.", fig="dual_trace")

# ============================================================ 5. Electric Circuits (25)
section("Electric Circuits")
Q("In the two-wattmeter method of measuring 3-phase power, the readings are 8 kW and 4 kW. The total power and the power factor of the load are",
  "12 kW and 0.866", "12 kW and 0.5", "4 kW and 0.866", "12 kW and 0.707",
  "P = W_{1} + W_{2} = ==12 kW==. tan φ = √3(W_{1} − W_{2})/(W_{1} + W_{2}) = √3 × 4/12 = 0.577 → φ = 30° → pf = ==0.866==.\n• Equal readings → unity pf; one reading zero → pf 0.5; one negative → pf < 0.5.\n• Reactive power Q = √3(W_{1} − W_{2}).")
Q("A balanced delta-connected load of (8 + j6) Ω per phase is connected to a 400 V, 3-phase supply. The line current is",
  "69.3 A", "40 A", "23.1 A", "120 A",
  "|Z| = 10 Ω. Delta: V_{ph} = V_{L} = 400 V → I_{ph} = 40 A; I_{L} = √3 × 40 = ==69.3 A==.\n• Power = 3I_{ph}^{2}R = 3 × 1600 × 8 = 38.4 kW (pf 0.8 lagging).")
Q("A balanced star-connected load of 10 Ω resistance per phase is fed from a 400 V, 3-phase supply. The total power consumed is",
  "16 kW", "48 kW", "5.33 kW", "27.7 kW",
  "V_{ph} = 400/√3 = 231 V; P = 3V_{ph}^{2}/R = 3 × 231^{2}/10 = ==16 kW== (= V_{L}^{2}/R).\n• The same resistors in delta would take 3 times the power (48 kW).")
Q("In a balanced delta-connected load (positive sequence), the line current",
  "Is √3 times the phase current and lags it by 30°", "Is equal to the phase current", "Is √3 times the phase current and leads it by 30°", "Is 1/√3 times the phase current",
  "Delta: I_{L} = ==√3 I_{ph}, lagging the corresponding phase current by 30°==; V_{L} = V_{ph}.\n• Star: V_{L} = √3V_{ph}, leading the phase voltage by 30°; I_{L} = I_{ph}.")
Q("A series RLC circuit has R = 10 Ω, L = 0.1 H and C = 10 μF. Its resonant frequency, quality factor and bandwidth are",
  "1000 rad/s, 10 and 100 rad/s", "1000 rad/s, 100 and 10 rad/s", "100 rad/s, 10 and 100 rad/s", "1000 rad/s, 10 and 10 rad/s",
  "ω_{0} = 1/√(LC) = 1/√(10^{−6}) = ==1000 rad/s==; Q = ω_{0}L/R = 100/10 = ==10==; BW = R/L = ω_{0}/Q = ==100 rad/s==.\n• At resonance the voltage across L (or C) = Q × V.\n• Half-power frequencies: ω_{1}ω_{2} = ω_{0}^{2}.")
Q("Three voltages are v_{a} = V_{m} sin ωt, v_{b} = V_{m} sin(ωt + 120°) and v_{c} = V_{m} sin(ωt − 120°). The phase sequence is",
  "ACB", "ABC", "BAC", "CBA",
  "v_{c} lags v_{a} by 120° and v_{b} lags v_{a} by 240° (leads by 120°). The order in which they reach their peaks is a → c → b → ==ACB== (negative sequence).\n• Reversing any two supply lines reverses the phase sequence and the direction of an induction motor.")
Q("For a two-port network, the parameter z_{21} is defined as",
  "V_{2}/I_{1} with I_{2} = 0", "V_{1}/I_{2} with I_{1} = 0", "I_{2}/V_{1} with V_{2} = 0", "V_{2}/I_{2} with I_{1} = 0",
  "z-parameters are open-circuit parameters: ==z_{21} = V_{2}/I_{1} with port 2 open (I_{2} = 0)==.\n• Reciprocal: z_{12} = z_{21}; symmetric: z_{11} = z_{22}.\n• y-parameters are short-circuit parameters.")
Q("At very high frequencies, a capacitor in a circuit behaves as",
  "A short circuit", "An open circuit", "An inductor", "A large resistance",
  "X_{C} = 1/(2πfC) → 0 as f → ∞ → ==short circuit==. At DC (f = 0) it is an open circuit.\n• An inductor is the opposite: short at DC, open at very high frequency.")
Q("The star network shown is converted into an equivalent delta. The resistance between terminals A and B in the delta is",
  "6 Ω", "11 Ω", "18 Ω", "12 Ω",
  "R_{AB} = R_{A} + R_{B} + R_{A}R_{B}/R_{C} = 2 + 3 + (2 × 3)/6 = ==6 Ω==.\n(R_{BC} = 3 + 6 + 18/2 = 18 Ω; R_{CA} = 6 + 2 + 12/3 = 12 Ω.)\n• Delta → star: R_{A} = R_{AB}R_{CA}/(R_{AB} + R_{BC} + R_{CA}).", fig="star_unequal")
Q("A 20 μF capacitor is charged through a 5 kΩ resistor from a 100 V DC supply. The time constant and the capacitor voltage after one time constant are",
  "0.1 s and 63.2 V", "0.1 s and 36.8 V", "4 ms and 63.2 V", "0.25 s and 63.2 V",
  "τ = RC = 5000 × 20 × 10^{−6} = ==0.1 s==. v(τ) = 100(1 − e^{−1}) = ==63.2 V==.\n• After 5τ the capacitor is practically fully charged (99.3 %).\n• RL circuit: τ = L/R.")
Q("The current in a circuit leads the applied voltage by 60°. The power factor of the circuit is",
  "0.5 leading", "0.5 lagging", "0.866 leading", "0.866 lagging",
  "pf = cos 60° = ==0.5, leading== (current leads → capacitive circuit).\n• Pure capacitor: pf = 0 leading; pure inductor: pf = 0 lagging; pure resistor: unity.")
Q("For the circuit shown, the maximum power that can be delivered to the variable load R_{L} is",
  "6.25 W", "25 W", "12.5 W", "4 W",
  "Thevenin at R_{L}: V_{th} = 30 × 3/(6 + 3) = 10 V; R_{th} = (6 ∥ 3) + 2 = 2 + 2 = 4 Ω.\nP_{max} = V_{th}^{2}/(4R_{th}) = 100/16 = ==6.25 W== (at R_{L} = 4 Ω).\n• Efficiency at maximum power transfer = 50 %.", fig="mpt4")
Q("A network has a Norton current of 6 A and a Norton resistance of 3 Ω. When a 6 Ω load is connected, the load current is",
  "2 A", "3 A", "4 A", "1 A",
  "Current divider: I_{L} = I_{N} × R_{N}/(R_{N} + R_{L}) = 6 × 3/9 = ==2 A==.\n• If R_{L} = R_{N}, the load current is I_{N}/2.\n• V_{th} = I_{N}R_{N} = 18 V; I_{L} = 18/9 = 2 A (same).")
Q("For the network shown, the Thevenin equivalent at terminals a–b is",
  "12 V in series with 2 Ω", "8 V in series with 2 Ω", "12 V in series with 9 Ω", "16 V in series with 2 Ω",
  "V_{th}: KCL at a: (24 − V)/6 + 2 = V/3 → 4 − V/6 + 2 = V/3 → V = ==12 V==.\nR_{th}: short 24 V, open 2 A → 6 ∥ 3 = ==2 Ω==.\n• Without the 2 A source V_{th} would be 8 V; superposition gives 8 + 2 × 2 = 12 V.", fig="thev_is")
Q("Currents flow into and out of the network enclosed by the dashed boundary as shown. The current I is",
  "4 A", "12 A", "6 A", "2 A",
  "KCL applies to any closed surface (generalised node): current in = current out → 8 = 3 + 1 + I → ==I = 4 A==.\n• KCL is based on conservation of charge; KVL on conservation of energy.", fig="kcl_box")
Q("In a balanced star-connected system with positive phase sequence, the line voltage",
  "Leads the corresponding phase voltage by 30°", "Lags the corresponding phase voltage by 30°", "Is in phase with the phase voltage", "Leads the phase voltage by 120°",
  "V_{AB} = V_{AN} − V_{BN} = ==√3V_{ph}∠30°== relative to V_{AN} → leads by 30°.\n• In a balanced delta, line current lags phase current by 30°.")
Q("For the circuit shown, the current through the middle 2 Ω resistor (shared by both meshes) is",
  "3 A", "1 A", "2 A", "5 A",
  "Mesh 1: 4I_{1} − 2I_{2} = 10; Mesh 2: −2I_{1} + 6I_{2} = −10 (right source opposes I_{2}).\nSolving: I_{1} = 2 A, I_{2} = −1 A. Current in the middle 2 Ω = I_{1} − I_{2} = ==3 A== (downwards).\n• Number of mesh equations = b − n + 1.", fig="mesh2")
Q("An electric heater takes 1000 W from a 230 V supply. If the supply voltage falls by 10 %, the power taken (resistance unchanged) is",
  "810 W", "900 W", "1000 W", "1100 W",
  "P = V^{2}/R → P ∝ V^{2}: P' = 1000 × (0.9)^{2} = ==810 W==.\n• A 10 % voltage drop causes a 19 % power drop.\n• R = V^{2}/P = 230^{2}/1000 = 52.9 Ω.")
Q("A source has an internal impedance Z_{s} = (3 + j4) Ω. If the load must be purely resistive, maximum power is transferred when the load resistance is",
  "5 Ω", "3 Ω", "4 Ω", "7 Ω",
  "For a purely resistive load the condition is R_{L} = |Z_{s}| = √(3^{2} + 4^{2}) = ==5 Ω==.\n• If the load can be any impedance, Z_{L} = Z_{s}* = (3 − j4) Ω gives the absolute maximum.")
Q("In the circuit shown, the node voltage V (with respect to the ground) is",
  "14 V", "10 V", "12 V", "18 V",
  "KCL at the node: (20 − V)/4 + 2 = V/4 → 5 + 2 = V/2 → ==V = 14 V==.\n• Number of node equations = n − 1.\n• Check: current from the source = (20 − 14)/4 = 1.5 A; 1.5 + 2 = 3.5 A = 14/4 ✓.", fig="nodal1")
Q("The circuit shown has reached steady state with a DC supply. The current I from the source and the capacitor voltage v_{C} are",
  "2 A and 8 V", "6 A and 0 V", "2 A and 4 V", "0 A and 12 V",
  "At DC steady state the ==inductor is a short circuit and the capacitor an open circuit==.\nI = 12/(2 + 4) = ==2 A==; v_{C} = voltage across 4 Ω = 2 × 4 = ==8 V==.\n• Energy stored: ½LI^{2} in L and ½Cv_{C}^{2} in C.", fig="dc_ss")
Q("The equivalent capacitance between terminals A and B of the network shown is",
  "2 μF", "9 μF", "1.33 μF", "4.5 μF",
  "C_{1} ∥ C_{2} = 4 + 2 = 6 μF; in series with C_{3}: (6 × 3)/(6 + 3) = ==2 μF==.\n• Capacitors in parallel add; in series, combine like resistors in parallel.", fig="caps_net")
Q("Two coupled coils with L_{1} = 4 H, L_{2} = 9 H and coefficient of coupling k = 0.5 are connected in series aiding. The total inductance is",
  "19 H", "7 H", "13 H", "16 H",
  "M = k√(L_{1}L_{2}) = 0.5 × 6 = 3 H. Series aiding: L = L_{1} + L_{2} + 2M = 4 + 9 + 6 = ==19 H==.\n• Series opposing: L_{1} + L_{2} − 2M = 7 H.\n• M = (L_{aiding} − L_{opposing})/4.")
Q("The equivalent resistance between terminals A and B of the network shown is",
  "2 Ω", "3 Ω", "1.5 Ω", "2.4 Ω",
  "Check balance: 2/4 = 1/2 → the bridge is ==balanced==, so no current flows in the 5 Ω and it can be removed.\nR_{AB} = (2 + 4) ∥ (1 + 2) = 6 ∥ 3 = ==2 Ω==.\n• Balance condition: product of opposite arms equal (2 × 2 = 4 × 1).", fig="req_bridge")
Q("In the parallel circuit shown, ammeter A_{1} (resistor branch) reads 3 A and A_{2} (capacitor branch) reads 4 A. Ammeter A reads",
  "5 A", "7 A", "1 A", "12 A",
  "Branch currents are 90° apart (I_{R} in phase with V, I_{C} leads by 90°), so they add as phasors: I = √(3^{2} + 4^{2}) = ==5 A==.\n• Power factor = I_{R}/I = 0.6 leading.\n• Arithmetic sum (7 A) is a common trap.", fig="ammeters")

# ============================================================ 6. Power Electronics & Drives (15)
section("Power Electronics & Drives")
Q("For a centrifugal fan or pump load, the load torque varies as",
  "The square of the speed", "The speed", "The cube of the speed", "The inverse of the speed",
  "Fan/pump torque T_{L} ∝ ==N^{2}==, so power ∝ N^{3}.\n• Because torque falls rapidly at low speed, simple stator-voltage control (AC voltage controller) is adequate for fans.\n• Constant-torque loads: hoists, conveyors; constant-power loads: traction at high speed.")
Q("In V/f control of an induction motor below base speed, the ratio V/f is kept constant in order to keep",
  "The air-gap flux constant", "The slip constant", "The stator current zero", "The rotor resistance constant",
  "E ≈ 4.44fNφ → φ ∝ V/f. Constant V/f keeps the ==air-gap flux (and maximum torque) constant==.\n• Above base speed, V stays at rated value and f is increased → field-weakening (constant power).\n• At low frequency, V is boosted to compensate stator resistance drop.")
Q("A chopper is used for regenerative braking of a separately excited DC motor from a 220 V supply. With the chopper switch on for 40 % of the period and an armature current of 50 A, the power returned to the supply is",
  "6.6 kW", "4.4 kW", "11 kW", "2.64 kW",
  "In regenerative braking (step-up action) the motor emf E = (1 − D)V_{s} = 0.6 × 220 = 132 V.\nPower returned = E × I_{a} = 132 × 50 = ==6.6 kW==.\n• Regenerative braking works in quadrant II (forward braking).")
Q("A single-phase fully controlled bridge converter with a highly inductive load produces the output voltage shown (α = 60°). If the supply is 230 V rms, the average output voltage is about",
  "103.5 V", "207 V", "155.3 V", "51.8 V",
  "V_{o} = (2V_{m}/π)cos α = (2 × 325.3/π) × cos 60° = 207 × 0.5 = ==103.5 V==.\n• For α > 90° the average voltage is negative → inverter mode (power flows back to AC).\n• A semi-converter cannot invert.", fig="fullconv")
Q("A 3-phase fully controlled bridge rectifier is fed from a 400 V (line) supply. The average output voltage at α = 0° is about",
  "540 V", "270 V", "360 V", "311 V",
  "V_{o} = (3√2V_{L}/π)cos α = 1.35 × 400 × 1 = ==540 V==.\n• Output ripple is 6 pulses per cycle (300 Hz on 50 Hz supply).\n• Each thyristor conducts for 120°.")
Q("In a dual converter (circulating-current mode), if converter 1 operates at α_{1} = 60°, converter 2 must operate at",
  "α_{2} = 120°", "α_{2} = 60°", "α_{2} = 180°", "α_{2} = 30°",
  "For equal average voltages: ==α_{1} + α_{2} = 180°== → α_{2} = 120° (one rectifies, the other inverts).\n• An inter-group reactor limits the circulating current.\n• Dual converters give four-quadrant DC drives.")
Q("When a motor is in regenerative braking, it operates in which quadrants of the speed–torque plane?",
  "II and IV", "I and III", "I and II", "III and IV",
  "Braking: torque opposes speed → ==quadrant II (forward braking) and quadrant IV (reverse braking)==.\n• Quadrant I: forward motoring; III: reverse motoring.")
Q("In a 3-phase bridge voltage source inverter with 180° conduction, the rms value of the output line voltage is",
  "0.816 V_{dc}", "0.707 V_{dc}", "0.471 V_{dc}", "0.408 V_{dc}",
  "180° mode: V_{L,rms} = √(2/3)V_{dc} = ==0.816 V_{dc}==; phase voltage = 0.471 V_{dc}.\n• 120° mode: V_{L,rms} = 0.707 V_{dc}, phase 0.408 V_{dc}.\n• In 180° mode three switches conduct at any time.")
Q("In single-pulse width modulation of an inverter, the 5th harmonic is eliminated when the pulse width is",
  "72°", "36°", "120°", "60°",
  "The nth harmonic is eliminated when the pulse width 2d = 360°/n → 2d = 360°/5 = ==72°==.\n• Third harmonic eliminated with pulse width 120°.\n• Sinusoidal PWM pushes harmonics to around the carrier frequency.")
Q("Power MOSFETs can be easily connected in parallel because",
  "Their on-state resistance has a positive temperature coefficient", "They are current-controlled devices", "They have a negative temperature coefficient of resistance", "They have very high on-state voltage",
  "If one MOSFET gets hotter, its R_{DS(on)} rises and it takes less current → ==natural current sharing==.\n• MOSFET: voltage-controlled, fastest switching, used at low voltage and high frequency.\n• IGBT: MOSFET input + BJT conduction → high input impedance and low on-state loss.")
Q("In the thyristor V–I characteristic shown, the regions marked X, Y and Z are respectively",
  "Forward blocking, forward conduction and reverse blocking", "Forward conduction, forward blocking and reverse blocking",
  "Reverse blocking, forward conduction and forward blocking", "Forward blocking, reverse blocking and forward conduction",
  "X: small leakage current below V_{BO} → ==forward blocking==. Y: low voltage, large current → ==forward conduction (on state)==. Z: negative voltage → ==reverse blocking== (avalanche beyond V_{BR}).\n• Latching current I_{L} > holding current I_{H}.\n• Gate current lowers the forward breakover voltage.", fig="scr_vi")
Q("The capacitance of the reverse-biased junction J_{2} of a thyristor is 25 pF. If a charging current of 5 mA can turn it on, the critical dv/dt is",
  "200 V/μs", "5 V/μs", "125 V/μs", "2000 V/μs",
  "i = C dv/dt → dv/dt = i/C = 5 × 10^{−3}/(25 × 10^{−12}) = 2 × 10^{8} V/s = ==200 V/μs==.\n• An RC snubber across the thyristor limits dv/dt; a series inductor limits di/dt.")
Q("A diode has a reverse recovery time t_{rr} = 3 μs and the rate of fall of its current is 20 A/μs. The stored charge Q_{RR} is",
  "90 μC", "60 μC", "180 μC", "30 μC",
  "Q_{RR} = ½(di/dt)t_{rr}^{2} = 0.5 × 20 × 9 = ==90 μC==. Peak reverse current I_{RR} = (di/dt)t_{rr} = 60 A.\n• Fast-recovery and Schottky diodes have very small t_{rr}.")
Q("Forced commutation of thyristors is essential in",
  "DC choppers fed from a DC source", "Phase-controlled rectifiers on an AC supply", "AC voltage controllers", "Line-commutated inverters",
  "With a DC supply the anode current never falls to zero by itself, so an external circuit must turn the thyristor off → ==forced commutation== (chopper, DC-fed inverters).\n• AC supply circuits use natural (line) commutation.\n• Load commutation needs a leading power factor load.")
Q("An RC snubber connected across a thyristor protects it mainly against",
  "High dv/dt", "High di/dt", "Overcurrent", "Gate over-voltage",
  "The capacitor slows the rise of anode voltage → ==dv/dt protection==; R limits the capacitor discharge current at turn-on.\n• di/dt protection: series inductor.\n• Overcurrent: fast-acting fuse (I^{2}t coordination).")

# ============================================================ 7. Power Systems (30)
section("Power Systems")
Q("SF_{6} gas is an excellent arc-quenching medium mainly because it is",
  "Strongly electronegative and absorbs free electrons", "A good conductor of heat only", "Lighter than air", "Highly inflammable",
  "SF_{6} ==captures free electrons to form heavy negative ions==, so the arc space quickly regains dielectric strength (≈ 2.5–3 times air).\n• It is non-toxic, non-inflammable and chemically stable, but a strong greenhouse gas.")
Q("A circuit breaker has a symmetrical breaking current of 20 kA (rms). Its making current is about",
  "51 kA (peak)", "35.4 kA (peak)", "28.3 kA (peak)", "20 kA (peak)",
  "Making current = 2.55 × symmetrical breaking current = 2.55 × 20 = ==51 kA (peak)== (√2 × 1.8 doubling factor).\n• Breaking capacity (MVA) = √3 × V × I_{break}.\n• Short-time rating: current carried for a short period (e.g. 1 s or 3 s).")
Q("Load frequency control (LFC) in a power system mainly regulates",
  "Real power and frequency through the turbine governor", "Reactive power and voltage through the exciter", "Transformer tap position", "Line charging current",
  "==P–f loop==: frequency changes with real-power imbalance; the governor adjusts turbine input.\n• Q–V loop: automatic voltage regulator (excitation).\n• The two loops are nearly decoupled.")
Q("The daily load curve of a power station is shown. The load factor of the station is",
  "66.7 %", "50 %", "60 %", "75 %",
  "Energy = 20 × 6 + 40 × 12 + 60 × 6 = 120 + 480 + 360 = 960 MWh → average load = 960/24 = 40 MW.\nLoad factor = average/maximum = 40/60 = ==66.7 %==.\n• Area under the load curve = energy generated.", fig="load_curve")
Q("A 50-bus power system has 100 transmission lines. The percentage of zero elements in its Y-bus matrix is",
  "90 %", "80 %", "96 %", "92 %",
  "Non-zero elements = n + 2l = 50 + 200 = 250 out of n^{2} = 2500.\nSparsity = (2500 − 250)/2500 = ==90 %==.\n• Diagonal elements are always non-zero; Y_{ij} ≠ 0 only if a line joins i and j.")
Q("An alternator with emf 1.0 pu has X_{d}″ = 0.2 pu, X_{d}′ = 0.3 pu and X_{d} = 1.0 pu. The sub-transient short-circuit current at its terminals is",
  "5 pu", "3.33 pu", "1 pu", "0.2 pu",
  "I″ = E/X_{d}″ = 1/0.2 = ==5 pu==. Transient I′ = 1/0.3 = 3.33 pu; steady state I = 1/1.0 = 1 pu.\n• X_{d}″ < X_{d}′ < X_{d}, so I″ > I′ > I.\n• Circuit-breaker breaking current is based on sub-transient reactance.")
Q("A 100 MW power station delivers an average load of 40 MW. Its plant capacity factor is",
  "40 %", "60 %", "250 %", "100 %",
  "Capacity factor = average load/installed capacity = 40/100 = ==40 %==.\n• Load factor uses maximum demand instead of installed capacity.\n• Utilisation factor = maximum demand/installed capacity.")
Q("In a vacuum circuit breaker, the arc is extinguished quickly because",
  "The metal vapour condenses rapidly and the dielectric strength recovers fast", "Oil cools the arc", "SF_{6} absorbs electrons", "Compressed air blows the arc away",
  "In vacuum the arc exists only in ==metal vapour from the contacts==, which condenses within microseconds at current zero → very fast dielectric recovery.\n• VCBs are used mainly for medium voltages (3.3–33 kV); compact and low maintenance.")
Q("A lightning (surge) arrester is connected",
  "Between the line and earth, close to the equipment protected", "In series with the line", "Between neutral and the phase in series", "Only at the generating station",
  "The arrester is a ==shunt device between line and earth==: it conducts when the surge voltage exceeds its rating and diverts the surge to earth, then reseals.\n• Metal-oxide (ZnO) arresters are now standard.\n• Overhead earth (ground) wires shield lines from direct strokes.")
Q("Merz–Price circulating-current (differential) protection of an alternator protects mainly against",
  "Internal stator phase-to-phase and phase-to-earth faults", "Overload", "Loss of excitation", "Unbalanced loading",
  "The relay compares currents at both ends of each stator winding; any difference means an ==internal fault==.\n• Through-faults and normal load do not operate it.\n• Percentage (biased) differential relays avoid false tripping due to CT mismatch.")
Q("The mho (admittance) distance relay is best suited for the protection of",
  "Long transmission lines", "Short transmission lines", "Transformers", "Generators",
  "The mho relay is inherently directional and least affected by power swings → ==long lines==.\n• Reactance relay: short lines (unaffected by arc resistance).\n• Impedance relay: medium lines.")
Q("The Buchholz relay is used to protect",
  "Oil-immersed transformers against internal (incipient) faults", "Alternators against loss of field", "Transmission lines against lightning", "Induction motors against single phasing",
  "Fitted in the pipe between the tank and conservator, it detects ==gas from slow internal faults== (alarm) and oil surge from severe faults (trip).\n• Used for transformers above about 500 kVA.")
Q("A cable has a reactance of 0.6 Ω per phase at 11 kV. On a base of 100 MVA, its percentage reactance is about",
  "49.6 %", "4.96 %", "496 %", "54.5 %",
  "%X = X × MVA_{base} × 100/kV^{2} = 0.6 × 100 × 100/121 = ==49.6 %==.\n• Per-unit X = X/Z_{base}, Z_{base} = kV^{2}/MVA = 1.21 Ω.")
Q("In the single-line diagram shown, a 3-phase fault occurs at F. The fault MVA is",
  "100 MVA", "200 MVA", "400 MVA", "50 MVA",
  "Both reactances are on the same 20 MVA base: X_{total} = 10 + 10 = 20 %.\nFault MVA = base MVA × 100/%X = 20 × 100/20 = ==100 MVA==.\n• Current-limiting reactors are added to reduce fault MVA.", fig="sld")
Q("A synchronous condenser is",
  "An over-excited synchronous motor running without mechanical load", "A static capacitor bank", "An induction motor with capacitor start", "A synchronous generator with low excitation",
  "An ==over-excited synchronous motor on no load== draws leading current, supplying reactive power; under-excited it absorbs reactive power.\n• It gives smooth, continuous voltage control (unlike switched capacitors).")
Q("Capacitance grading of a cable is achieved by",
  "Using layers of dielectrics with different permittivities", "Using a single homogeneous dielectric", "Increasing the conductor resistance", "Earthing the sheath at both ends",
  "Placing the ==highest-permittivity dielectric nearest the conductor== makes the stress more uniform.\n• Intersheath grading uses metallic intersheaths at suitable potentials.\n• Grading allows a smaller cable for the same voltage.")
Q("The surge tank in a hydroelectric plant is provided to",
  "Protect the penstock from water hammer", "Store water for peak loads", "Remove silt from water", "Increase the head",
  "Sudden load rejection closes the turbine gates → pressure rise (==water hammer==). The surge tank absorbs it and also supplies water when load increases.\n• It is placed as close to the turbine as practicable, at the end of the low-pressure tunnel.")
Q("The voltages across the three discs of a suspension insulator string are shown. The string efficiency is about",
  "80.6 %", "96.8 %", "64.5 %", "100 %",
  "Total voltage = 8 + 9.6 + 12.4 = 30 kV.\nString efficiency = V/(n × V_{disc nearest line}) = 30/(3 × 12.4) = ==80.6 %==.\n• The disc nearest the line carries the highest voltage because of shunt capacitance to the tower.\n• Guard rings and longer cross-arms improve string efficiency.", fig="string")
Q("The Ferranti effect is observed in",
  "Long transmission lines on light load or no load", "Short lines on heavy load", "Distribution transformers", "DC transmission lines",
  "On light load the line's charging current flowing through its inductance makes ==receiving-end voltage exceed sending-end voltage==.\n• Shunt reactors at the receiving end limit the rise.")
Q("A conductor weighing 0.6 kg/m is strung across a 200 m span with a tension of 1200 kg. The sag (supports at equal level) is",
  "2.5 m", "5 m", "1.25 m", "10 m",
  "S = wl^{2}/(8T) = 0.6 × 200^{2}/(8 × 1200) = 24 000/9600 = ==2.5 m==.\n• Ice and wind loading increase the effective weight per metre.\n• Tension is taken as ultimate strength/factor of safety.")
Q("A power station has a maximum demand of 20 MW and an annual load factor of 50 %. The energy generated in a year is",
  "87.6 × 10^{6} kWh", "175.2 × 10^{6} kWh", "43.8 × 10^{6} kWh", "10 × 10^{6} kWh",
  "Energy = MD × LF × 8760 = 20 000 kW × 0.5 × 8760 h = ==87.6 × 10^{6} kWh==.\n• Average load = 10 MW.")
Q("In symmetrical short-circuit calculations, which of the following are usually neglected?\n(i) Pre-fault load currents\n(ii) Resistances of lines and machines\n(iii) Shunt capacitance of lines",
  "(i), (ii) and (iii)", "(i) only", "(ii) only", "(ii) and (iii) only",
  "Fault currents are much larger than load currents and are mainly limited by reactance → ==all three are neglected== (pre-fault voltages taken as 1 pu).\n• Magnetising branches of transformers are also neglected.")
Q("The moderator in a nuclear reactor is used to",
  "Slow down fast neutrons", "Absorb excess neutrons", "Transfer heat to the boiler", "Shield the operators from radiation",
  "Fission needs thermal (slow) neutrons; the ==moderator (graphite, heavy water, water) slows them== by elastic collisions.\n• Control rods (cadmium, boron) absorb neutrons.\n• Fast breeder reactors need no moderator.")
Q("The sum of the individual maximum demands of the consumers is 60 MW and the maximum demand on the station is 40 MW. The diversity factor is",
  "1.5", "0.67", "2.4", "20",
  "Diversity factor = Σ individual maximum demands/system maximum demand = 60/40 = ==1.5== (always ≥ 1).\n• Higher diversity → lower plant capacity needed and lower cost per unit.")
Q("In load flow studies, the quantities specified at the slack (swing) bus are",
  "Voltage magnitude and phase angle", "Real and reactive power", "Real power and voltage magnitude", "Reactive power and phase angle",
  "Slack bus: ==|V| and δ== specified (δ = 0, reference); P and Q are calculated.\n• PV (generator) bus: P and |V| specified.\n• PQ (load) bus: P and Q specified.")
Q("A hydro plant uses 100 m^{3}/s of water under a net head of 50 m with an overall efficiency of 90 %. Its output is about",
  "44.1 MW", "49 MW", "4.41 MW", "441 MW",
  "P = ρgQHη = 1000 × 9.81 × 100 × 50 × 0.9 = ==44.1 × 10^{6} W==.\n• Theoretical power (η = 1) = 49 MW.\n• High-head: Pelton; medium: Francis; low-head: Kaplan.")
Q("In a monopolar HVDC link, the return path is normally through",
  "Earth or sea", "A second conductor at negative polarity", "The neutral of the AC system", "Two conductors of the same polarity",
  "Monopolar: one conductor (usually negative) with ==earth/sea return==. Bipolar: two conductors, +ve and −ve; homopolar: two conductors of the same polarity with earth return.\n• HVDC is economical beyond the break-even distance (≈ 600–800 km overhead).")
Q("A 220 kV, 3-phase line has a surge impedance of 400 Ω. Its surge impedance loading is",
  "121 MW", "550 MW", "220 MW", "210 MW",
  "SIL = V_{L}^{2}/Z_{c} = 220^{2}/400 = 48 400/400 = ==121 MW==.\n• At SIL the line's reactive power generated equals that absorbed — flat voltage profile.\n• Z_{c} = √(L/C) ≈ 400 Ω for overhead lines.")
Q("A guard ring is fitted on a suspension insulator string to",
  "Improve the string efficiency by equalising the voltage across discs", "Increase the mechanical strength", "Reduce the sag", "Earth the line during faults",
  "The guard ring (grading ring) is connected to the line; its capacitance to the discs ==equalises the voltage distribution==, improving string efficiency.\n• Arcing horns protect the discs from flashover damage.")
Q("A generator reactance is 0.1 pu on its own rating of 50 MVA, 11 kV. On a base of 100 MVA, 11 kV, its per-unit reactance is",
  "0.2 pu", "0.05 pu", "0.1 pu", "0.4 pu",
  "Z_{new} = Z_{old} × (MVA_{new}/MVA_{old}) × (kV_{old}/kV_{new})^{2} = 0.1 × (100/50) × 1 = ==0.2 pu==.\n• Per-unit impedance of a transformer is the same on both sides.")

# ============================================================ 8. DSP & Communication (5)
section("DSP & Communication")
Q("In FIR filter design by windowing, the rectangular window gives",
  "The narrowest main lobe but the highest side lobes", "The widest main lobe and the lowest side lobes", "No Gibbs oscillations", "An infinite impulse response",
  "Rectangular: ==narrowest main lobe (sharp transition) but highest side lobes== (−13 dB; stop-band attenuation only ≈ 21 dB) → Gibbs oscillations.\n• Hamming (≈ 53 dB) and Blackman (≈ 74 dB) give better attenuation with wider transition.")
Q("The method of IIR filter design that maps the entire jΩ axis onto the unit circle once and avoids aliasing is",
  "Bilinear transformation", "Impulse invariance", "Windowing", "Frequency sampling",
  "==Bilinear transformation== s = (2/T)(z − 1)/(z + 1) gives one-to-one mapping → no aliasing, but frequency warping (corrected by pre-warping).\n• Impulse invariance suffers from aliasing → suitable only for low-pass/band-pass.")
Q("The 4-point DFT of x(n) = {1, 1, 1, 1} is",
  "{4, 0, 0, 0}", "{1, 1, 1, 1}", "{0, 0, 0, 4}", "{4, 4, 4, 4}",
  "X(k) = Σ x(n)e^{−j2πkn/4}. For k = 0 the sum is 4; for k ≠ 0 the four equally spaced phasors cancel → ==X = {4, 0, 0, 0}==.\n• DFT of δ(n) is {1, 1, 1, 1} (duality).\n• An N-point FFT needs (N/2)log_{2}N complex multiplications.")
Q("In the OSI reference model, framing and error detection on a single link are functions of the",
  "Data link layer", "Network layer", "Transport layer", "Physical layer",
  "==Data link layer==: framing, physical (MAC) addressing, error detection (CRC) and flow control on one link.\n• Network layer: routing across multiple links (source-to-destination packets).\n• Transport: end-to-end delivery; Presentation: encryption and compression.")
Q("The Nyquist sampling rate for the signal x(t) = cos 200πt + sin 500πt is",
  "500 Hz", "250 Hz", "700 Hz", "1000 Hz",
  "Frequencies: 100 Hz and 250 Hz. f_{max} = 250 Hz → Nyquist rate = 2f_{max} = ==500 Hz==.\n• Sampling below the Nyquist rate causes aliasing; an anti-aliasing low-pass filter is used before the ADC.")

# ============================================================ 9. Microprocessors (5)
section("Microprocessors")
Q("After the following 8085 program is executed, the contents of registers A and B are\nMVI A, 05H\nMOV B, A\nADD B\nRLC\nHLT",
  "A = 14H, B = 05H", "A = 0AH, B = 05H", "A = 14H, B = 0AH", "A = 0AH, B = 0AH",
  "A = 05H; B = 05H; ADD B → A = 0AH (0000 1010); RLC rotates left → 0001 0100 = ==14H==. B remains ==05H==.\n• RLC: bit 7 → CY and bit 0; RAL rotates through carry.\n• ADD affects all flags; MOV and MVI affect none.")
Q("In the 8255 PPI, bidirectional handshake operation (Mode 2) is available for",
  "Port A only", "Port B only", "Port C only", "Ports A and B",
  "Mode 0: simple I/O (all ports). Mode 1: strobed I/O with handshake (ports A and B, using port C lines). ==Mode 2: bidirectional — port A only==.\n• Port C can be used in bit set/reset (BSR) mode.")
Q("In the 8085, the interrupt that is non-maskable and has the highest priority is",
  "TRAP (vector 0024H)", "RST 7.5 (vector 003CH)", "INTR", "RST 5.5 (vector 002CH)",
  "==TRAP is non-maskable, edge-and-level triggered, highest priority, vector 0024H==.\nPriority: TRAP > RST 7.5 > RST 6.5 > RST 5.5 > INTR.\n• RST 7.5 is edge triggered; RST 6.5 and 5.5 are level triggered.\n• SIM and RIM handle masking.")
Q("In the 8086, if CS = 2000H and IP = 0100H, the physical address of the next instruction is",
  "20100H", "02100H", "2100H", "21000H",
  "Physical address = segment × 10H + offset = 20000H + 0100H = ==20100H==.\n• The 8086 has a 20-bit address bus → 1 MB memory; each segment is up to 64 KB.\n• BIU forms addresses; EU executes; 6-byte instruction queue.")
Q("The Intel 8253/8254 programmable interval timer has",
  "Three independent 16-bit counters with six modes", "Two 8-bit counters with four modes", "One 16-bit counter with six modes", "Three 8-bit counters with two modes",
  "8253/8254: ==three 16-bit down-counters, six modes== (mode 3: square-wave generator).\n• 8259: programmable interrupt controller (8 levels, cascadable to 64).\n• 8279: keyboard/display controller; 8257: DMA controller.")

# ============================================================ 10. Electrical Machines (25)
section("Electrical Machines")
Q("A 4-pole, 50 Hz induction motor runs with a slip of 4 %. Its speed is",
  "1440 rpm", "1500 rpm", "1560 rpm", "1380 rpm",
  "N_{s} = 120f/P = 1500 rpm; N = N_{s}(1 − s) = 1500 × 0.96 = ==1440 rpm==.\n• Rotor current frequency = sf = 2 Hz.")
Q("A 6-pole alternator running at 1000 rpm supplies a 4-pole induction motor that runs with a slip of 3 %. The motor speed is",
  "1455 rpm", "1500 rpm", "970 rpm", "1000 rpm",
  "f = PN/120 = 6 × 1000/120 = 50 Hz. Motor N_{s} = 120 × 50/4 = 1500 rpm → N = 1500 × 0.97 = ==1455 rpm==.\n• Supply frequency is fixed by the alternator's poles and speed.")
Q("The rotor of a 50 Hz induction motor runs with 4 % slip. The frequency of the rotor current is",
  "2 Hz", "50 Hz", "48 Hz", "0.04 Hz",
  "f_{r} = s f = 0.04 × 50 = ==2 Hz==.\n• At standstill (s = 1) the rotor frequency equals supply frequency.\n• Rotor emf and reactance are also proportional to slip: E_{2r} = sE_{2}, X_{2r} = sX_{2}.")
Q("The air-gap power of an induction motor is 10 kW and the slip is 4 %. The rotor copper loss and the gross mechanical power are",
  "400 W and 9.6 kW", "4 kW and 6 kW", "400 W and 10 kW", "9.6 kW and 400 W",
  "P_{g} : P_{cu2} : P_{m} = 1 : s : (1 − s). P_{cu2} = 0.04 × 10 = ==400 W==; P_{m} = 0.96 × 10 = ==9.6 kW==.\n• Mechanical load is represented by R_{2}(1 − s)/s in the equivalent circuit.")
Q("In the torque–slip characteristic of an induction motor shown, the slip at the point of maximum torque P is given by",
  "s_{m} = R_{2}/X_{2}", "s_{m} = X_{2}/R_{2}", "s_{m} = R_{2}X_{2}", "s_{m} = 1",
  "Maximum torque occurs when R_{2} = sX_{2} → ==s_{m} = R_{2}/X_{2}==.\n• T_{max} is independent of rotor resistance (only its position changes).\n• Starting torque is maximum when R_{2} = X_{2} (s_{m} = 1), achieved by adding rotor resistance in slip-ring motors.", fig="ts_curve")
Q("If the rotor resistance of a slip-ring induction motor is increased, the maximum torque",
  "Remains unchanged but occurs at a higher slip", "Increases", "Decreases", "Occurs at a lower slip",
  "T_{max} = kE_{2}^{2}/(2X_{2}) — ==independent of R_{2}==; only s_{m} = R_{2}/X_{2} increases (lower speed).\n• Adding rotor resistance increases starting torque and reduces starting current.")
Q("The family of curves shown, of armature current versus field current of a synchronous motor at different loads, is known as",
  "V-curves", "Inverted V-curves", "Open-circuit characteristics", "Torque–speed curves",
  "Plot of I_{a} vs I_{f} at constant load → ==V-curves==; the minimum of each curve is at unity pf.\n• Plot of power factor vs I_{f} → inverted V-curves.\n• Right of the minimum: over-excited (leading pf); left: under-excited (lagging pf).", fig="vcurve")
Q("An over-excited synchronous motor operates at",
  "Leading power factor", "Lagging power factor", "Unity power factor always", "Zero power factor always",
  "Over-excitation (E > V) → the motor draws ==leading current== and supplies reactive power, so it can correct plant power factor.\n• Under-excited → lagging pf.")
Q("Hunting in synchronous machines is reduced by",
  "Damper windings in the pole faces", "Increasing the air gap", "Using a commutator", "Reducing the field current",
  "Currents induced in the ==damper (amortisseur) windings== oppose rotor oscillations about synchronous speed.\n• Damper windings also help to start a synchronous motor as an induction motor.")
Q("A 3-phase, 50 Hz alternator has 200 turns per phase, a flux of 0.02 Wb per pole and a winding factor of 0.96. The emf per phase is about",
  "852 V", "888 V", "426 V", "1704 V",
  "E = 4.44 f φ T k_{w} = 4.44 × 50 × 0.02 × 200 × 0.96 = ==852 V==.\n• Winding factor k_{w} = pitch factor k_{p} × distribution factor k_{d}.\n• Short pitching reduces harmonics.")
Q("A single-phase induction motor is not self-starting because",
  "The pulsating stator field produces two equal and opposite rotating fields at standstill", "It has no rotor winding", "Its slip is zero at standstill", "Its rotor resistance is very high",
  "By ==double-revolving-field theory==, the pulsating field = two half-amplitude fields rotating in opposite directions; at standstill their torques cancel.\n• Split-phase, capacitor-start and shaded-pole arrangements create a rotating field for starting.\n• A centrifugal switch disconnects the starting winding at ≈ 75 % speed.")
Q("A capacitor-start induction motor develops a high starting torque because the capacitor",
  "Makes the starting-winding current lead the main-winding current by nearly 90°", "Reduces the slip to zero", "Increases the supply voltage", "Reduces the rotor resistance",
  "Torque ∝ I_{m}I_{s} sin α; the capacitor makes the ==phase difference α ≈ 90°==, giving high starting torque.\n• Split-phase motor: α ≈ 25–30° (moderate torque).\n• Capacitor-run motors also improve pf and efficiency.")
Q("A variable-reluctance stepper motor has 12 stator teeth and 8 rotor teeth. Its step angle is",
  "15°", "30°", "45°", "7.5°",
  "Step angle = (N_{s} − N_{r}) × 360°/(N_{s}N_{r}) = 4 × 360/96 = ==15°==.\n• Steps per revolution = 360/15 = 24.\n• Speed (rpm) = step angle × pulse rate × 60/360 — set by the pulse frequency.")
Q("A universal motor is",
  "A series motor that works on both AC and DC", "A shunt motor that works on DC only", "An induction motor with a commutator", "A synchronous motor that works on AC only",
  "==Series-wound commutator motor, works on AC and DC==, high speed and high starting torque — used in mixers, drills and vacuum cleaners.\n• Its field and armature currents reverse together, so torque stays unidirectional on AC.")
Q("A single-phase transformer has 200 primary turns and is connected to a 230 V, 50 Hz supply. The maximum core flux is about",
  "5.18 mWb", "1.15 Wb", "10.4 mWb", "23 mWb",
  "E = 4.44 f N φ_{m} → φ_{m} = 230/(4.44 × 50 × 200) = 230/44 400 = ==5.18 mWb==.\n• Flux is set by V/f, not by load current.")
Q("A transformer has an iron loss of 400 W and a full-load copper loss of 1600 W. Its efficiency is maximum at",
  "Half load", "Full load", "One-fourth load", "Twice full load",
  "Maximum efficiency when copper loss = iron loss: x^{2} × 1600 = 400 → x = ==0.5 (half load)==.\n• Distribution transformers are designed for maximum efficiency at lower loads (high all-day efficiency).")
Q("The open-circuit test on a transformer is usually performed on the",
  "Low-voltage side, and gives the core loss", "High-voltage side, and gives the copper loss", "Low-voltage side, and gives the copper loss", "High-voltage side, and gives the core loss",
  "OC test at rated voltage on the ==LV side (HV open) → core (iron) loss== and magnetising branch R_{0}, X_{0}.\n• SC test at rated current on the HV side (LV shorted) → full-load copper loss and equivalent impedance.")
Q("All-day efficiency is an important figure of merit for",
  "Distribution transformers", "Power transformers at generating stations", "Instrument transformers", "Auto-transformers in starters",
  "Distribution transformers are energised 24 h but lightly loaded most of the time; ==all-day efficiency = output energy/input energy over 24 h==.\n• They are designed with low iron loss.")
Q("Three 100 kVA single-phase transformers are connected in delta–delta. If one transformer is removed and the bank is run in open delta, the maximum load it can supply is about",
  "173.2 kVA", "200 kVA", "300 kVA", "150 kVA",
  "Open-delta capacity = √3 × (rating of one) = √3 × 100 = ==173.2 kVA== (57.7 % of 300 kVA).\n• Utilisation factor of the two transformers = 86.6 %.")
Q("A transformer has a per-unit resistance of 2 % and a per-unit reactance of 4 %. Its approximate voltage regulation at full load, 0.8 pf lagging, is",
  "4 %", "1.6 %", "0.8 %", "6 %",
  "Regulation ≈ ε_{r} cos φ + ε_{x} sin φ = 2 × 0.8 + 4 × 0.6 = ==4 %==.\n• At leading pf, regulation can become zero or negative: zero when tan φ = ε_{r}/ε_{x}.")
Q("A 4-pole lap-wound DC generator has 500 armature conductors and a flux of 0.02 Wb per pole. At 1200 rpm, the generated emf is",
  "200 V", "400 V", "100 V", "50 V",
  "E = φZNP/(60A) with A = P for lap: E = 0.02 × 500 × 1200/60 = ==200 V==.\n• Wave winding (A = 2) would give 400 V.\n• Lap: high current, low voltage; wave: high voltage, low current.")
Q("A 220 V DC shunt motor (R_{a} = 0.5 Ω) runs at 1000 rpm taking an armature current of 40 A. If the armature current falls to 20 A (flux constant), the speed becomes",
  "1050 rpm", "1000 rpm", "952 rpm", "1100 rpm",
  "E_{1} = 220 − 40 × 0.5 = 200 V; E_{2} = 220 − 20 × 0.5 = 210 V. N ∝ E (φ constant): N_{2} = 1000 × 210/200 = ==1050 rpm==.\n• Shunt motors have nearly constant speed (good speed regulation).")
Q("A DC series motor should never be started without load because",
  "Its speed becomes dangerously high", "It will not develop any torque", "It draws no current", "Its field winding will burn",
  "At light load the current and flux are small, and N ∝ E/φ → ==dangerously high speed== (runaway).\n• Series motors have high starting torque — used in traction, cranes and hoists.\n• Belt drive is avoided for series motors.")
Q("For the open-circuit characteristic (O.C.C.) of a DC shunt generator shown, the slope of the tangent to the curve at the origin represents the",
  "Critical field resistance", "Armature resistance", "Load resistance", "Residual voltage",
  "A shunt generator builds up only if the field-circuit resistance is less than the ==critical field resistance== — the slope of the tangent to the O.C.C. at the origin.\n• Build-up also needs residual magnetism and correct field connection.\n• Critical speed: speed at which the given field resistance becomes critical.", fig="occ")
Q("Swinburne's (no-load) test cannot be performed on a",
  "DC series motor", "DC shunt motor", "DC compound motor", "Separately excited DC machine",
  "Swinburne's test runs the machine on no load to find constant losses; a ==series motor would run away== on no load.\n• Series machines are tested by the field test (two identical machines coupled).\n• Hopkinson's test: regenerative, two identical shunt machines.")

# ============================================================ 11. Electromagnetic Fields (20)
section("Electromagnetic Fields")
Q("A closed surface encloses point charges of +5 nC, −2 nC and +3 nC. The total electric flux (Ψ) leaving the surface is",
  "6 nC", "10 nC", "0", "4 nC",
  "Gauss's law: Ψ = ∮D·dS = Q_{enclosed} = 5 − 2 + 3 = ==6 nC==.\n• Charges outside the surface contribute nothing to the net flux.\n• Gauss's law is easiest to use when the charge distribution is symmetrical.")
Q("The electric field intensity due to an infinitely long uniform line charge varies with radial distance r as",
  "1/r", "1/r^{2}", "r", "Independent of r",
  "E = ρ_{L}/(2πε_{0}r) → ==∝ 1/r==.\n• Point charge: E ∝ 1/r^{2}.\n• Infinite sheet: E = ρ_{s}/(2ε_{0}), independent of distance.")
Q("The electric field intensity due to an infinite sheet of uniform charge density ρ_{s} in free space is",
  "ρ_{s}/(2ε_{0}) and independent of distance", "ρ_{s}/ε_{0} and inversely proportional to distance", "ρ_{s}/(4πε_{0}) and ∝ 1/r^{2}", "Zero",
  "E = ==ρ_{s}/(2ε_{0}) a_{n}==, the same at every distance (D = ρ_{s}/2).\n• Between two oppositely charged parallel plates: E = ρ_{s}/ε_{0}; outside: zero.")
Q("Two point charges of 2 μC and 5 μC are placed 30 cm apart in air. The force between them is",
  "1 N", "0.1 N", "10 N", "0.3 N",
  "F = 9 × 10^{9} × Q_{1}Q_{2}/r^{2} = 9 × 10^{9} × 10 × 10^{−12}/0.09 = ==1 N== (repulsive).\n• In a medium of relative permittivity ε_{r}, the force falls to F/ε_{r}.")
Q("The potential at a distance of 0.9 m from a point charge of 1 nC in free space is",
  "10 V", "90 V", "11.1 V", "1 V",
  "V = Q/(4πε_{0}r) = 9 × 10^{9} × 10^{−9}/0.9 = ==10 V==.\n• Potential is a scalar: potentials of several charges add algebraically.\n• E = −∇V.")
Q("A 10 μF capacitor is charged to 100 V. The energy stored in it is",
  "0.05 J", "0.1 J", "1 mJ", "500 J",
  "W = ½CV^{2} = 0.5 × 10 × 10^{−6} × 10^{4} = ==0.05 J==.\n• Energy density in an electric field = ½εE^{2} J/m^{3}.")
Q("For a parallel-plate capacitor, if the plate separation is doubled and a dielectric of twice the permittivity is inserted, the capacitance",
  "Remains the same", "Doubles", "Halves", "Becomes four times",
  "C = ε_{0}ε_{r}A/d: doubling ε_{r} doubles C; doubling d halves it → ==unchanged==.\n• C does not depend on the charge or the voltage.")
Q("At the boundary between two perfect dielectrics with no free surface charge, the quantities that are continuous are",
  "Tangential E and normal D", "Normal E and tangential D", "Normal E and normal D", "Tangential D and tangential E",
  "Boundary conditions: ==E_{t1} = E_{t2}== and ==D_{n1} = D_{n2}== (when ρ_{s} = 0).\n• Hence D_{t1}/D_{t2} = ε_{1}/ε_{2} and E_{n1}/E_{n2} = ε_{2}/ε_{1}.\n• Magnetic: H_{t} continuous (no surface current), B_{n} always continuous.")
Q("An electric field in medium 1 (ε_{r1} = 2) meets the boundary at 30° to the normal, as shown. The angle θ_{2} that the field makes with the normal in medium 2 (ε_{r2} = 6) is",
  "60°", "30°", "10.9°", "45°",
  "Refraction law: tan θ_{1}/tan θ_{2} = ε_{r1}/ε_{r2} → tan θ_{2} = (6/2) tan 30° = 3 × 0.577 = 1.732 → ==θ_{2} = 60°==.\n• The field bends away from the normal in the medium of higher permittivity.", fig="refract")
Q("The magnetic field intensity at a distance of 0.5 m from a long straight conductor carrying 10 A is about",
  "3.18 A/m", "20 A/m", "6.37 A/m", "1.59 A/m",
  "H = I/(2πr) = 10/(2π × 0.5) = 10/3.14 = ==3.18 A/m==.\n• B = μ_{0}H = 4 × 10^{−6} T here.\n• Direction by the right-hand (cork-screw) rule.")
Q("A circular loop of radius 0.1 m carries a current of 5 A. The magnetic field intensity at its centre is",
  "25 A/m", "50 A/m", "7.96 A/m", "2.5 A/m",
  "H = I/(2a) = 5/(2 × 0.1) = ==25 A/m==.\n• On the axis at distance z: H = Ia^{2}/[2(a^{2} + z^{2})^{3/2}].")
Q("A long solenoid of 500 turns and length 0.5 m carries a current of 2 A. The magnetic field intensity inside it is",
  "2000 A/m", "1000 A/m", "500 A/m", "4000 A/m",
  "H = NI/l = 500 × 2/0.5 = ==2000 A/m== (uniform inside, nearly zero outside).\n• Toroid: H = NI/(2πρ) inside, zero outside.\n• MMF = NI = 1000 AT.")
Q("The point (differential) form of Ampere's circuital law for static fields is",
  "∇ × H = J", "∇ · B = 0", "∇ · D = ρ_{v}", "∇ × E = −∂B/∂t",
  "==∇ × H = J== (static); with time-varying fields ∇ × H = J + ∂D/∂t.\n• Integral form: ∮H·dl = I_{enclosed}.\n• ∇·B = 0: no magnetic monopoles.")
Q("Faraday's law of electromagnetic induction in point form is",
  "∇ × E = −∂B/∂t", "∇ × H = J", "∇ · D = ρ_{v}", "∇ · J = −∂ρ_{v}/∂t",
  "==∇ × E = −∂B/∂t==; integral form emf = −dΦ/dt (Lenz's law gives the minus sign).\n• ∇·J = −∂ρ_{v}/∂t is the continuity equation.")
Q("Maxwell introduced displacement current density in Ampere's law, which is given by",
  "∂D/∂t", "σE", "∂B/∂t", "ρ_{v}v",
  "Displacement current density J_{d} = ==∂D/∂t==; it allows current 'through' a capacitor.\n• Conduction current density J_{c} = σE; convection current density = ρ_{v}v.\n• In good conductors J_{c} ≫ J_{d}.")
Q("A conductor 0.5 m long carrying 10 A lies at right angles to a uniform magnetic field of 0.8 T. The force on it is",
  "4 N", "40 N", "2 N", "0.4 N",
  "F = BIL sin θ = 0.8 × 10 × 0.5 × 1 = ==4 N==.\n• Direction by Fleming's left-hand rule (motor): thumb = force, first finger = field, second finger = current.\n• Lorentz force on a charge: F = q(E + v × B).")
Q("Two coils have self-inductances of 4 H and 9 H and a mutual inductance of 3 H. Their coefficient of coupling is",
  "0.5", "0.25", "0.75", "1",
  "k = M/√(L_{1}L_{2}) = 3/√36 = ==0.5==.\n• k = 1: perfect (tight) coupling; k ≤ 1 always.\n• Mutual inductance is maximum when the coils are coaxial and close (facing each other).")
Q("A magnetic circuit has a mean length of 0.5 m, a cross-section of 5 × 10^{−4} m^{2} and relative permeability 1000. Its reluctance is about",
  "7.96 × 10^{5} AT/Wb", "7.96 × 10^{2} AT/Wb", "1.59 × 10^{6} AT/Wb", "3.98 × 10^{5} AT/Wb",
  "S = l/(μ_{0}μ_{r}A) = 0.5/(4π × 10^{−7} × 1000 × 5 × 10^{−4}) = 0.5/(6.28 × 10^{−7}) = ==7.96 × 10^{5} AT/Wb==.\n• Permeance = 1/S. Flux = MMF/S (magnetic Ohm's law).")
Q("For a diamagnetic material, the magnetic susceptibility χ_{m} is",
  "Small and negative", "Small and positive", "Large and positive", "Zero",
  "Diamagnetic (bismuth, copper, water): ==χ_{m} small and negative==, μ_{r} slightly < 1.\n• Paramagnetic (aluminium): small positive. Ferromagnetic (iron): large positive, with hysteresis.\n• Magnetisation M = χ_{m}H; B = μ_{0}(H + M).")
Q("The Poynting vector, which gives the power flow per unit area of an electromagnetic wave, is",
  "E × H, in W/m^{2}", "E · H, in W", "D × B, in J/m^{3}", "E × B, in V/m",
  "Poynting vector ==P = E × H (W/m^{2})==, pointing in the direction of propagation.\n• Intrinsic impedance of free space η_{0} = E/H = 120π ≈ 377 Ω.\n• Average power density of a plane wave = E_{0}^{2}/(2η).")


# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figs04", os.path.join(_here, "figs-full-mock-04.py"))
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

seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2188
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
assert total == 200

test = {
  "id": "tnpsc-ae-full-mock-04", "exam": "TNPSC AE",
  "title": "Full Mock Test 4",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "Full-length model test on the TNPSC AE (Electrical) Code 400 pattern, the paper also used for TNEB (TNPDCL) Assistant Engineer posts: 200 questions, 300 marks, 3 hours.",
    "Questions follow the subjects, order and style of the 2025 question paper (it starts with Electronics and ends with Electromagnetic Fields), with new numbers and twists and 31 diagram and graph questions — circuits, K-map, block diagrams, waveforms and characteristic curves.",
    "All questions carry equal marks (1½ each). There is no negative marking.",
    "Each question has options (A) to (D) and (E) Answer not known. Choose (E) if you do not know the answer.",
    "Use the section tabs or the question palette to move between subjects. The timer keeps running even if you close the page.",
    "After you submit, every solution shows the worked answer and a short Quick recap of related exam points."
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Full Mock Test 4 – modelled on the 2025 Code 400 paper pattern (modified, not copied).\n"
       "// Generated by tools/gen-tnpsc-ae-full-mock-04.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-full-mock-04\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
