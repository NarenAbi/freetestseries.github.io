# Generates data/tnpsc-ae-full-mock-06.js: Full Mock Test 6 (TNPSC AE Electrical, Code 400 pattern).
# Modelled question-by-question on a TNPSC AE (EEE, code 400) paper: same areas, same kinds of diagrams,
# theory questions reworded or replaced by close variants, numericals with new data and re-worked answers.
# Questions outside the TNEB/TNPSC AE syllabus or with faulty keys were replaced by in-syllabus questions of the same level.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options in display order], correct_index, explanation) -> order kept
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
import json, random, re, html, sys, os, importlib.util
from collections import Counter

SECTIONS = []
def section(name): SECTIONS.append((name, []))
def Q(q, c, w1, w2, w3, e, fig=None): SECTIONS[-1][1].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None): SECTIONS[-1][1].append((q, opts, e, fig, ci))


# ============================================================ 1. Renewable Energy (Q1–20)
section("Renewable Energy & EV")
Q("The rating of a storage battery that tells how much charge it can deliver (for example, 150 A for 1 hour) is expressed in",
  "Ampere-hours (Ah)", "Amperes (A)", "Watts (W)", "Volts (V)",
  "Battery capacity = current × time it can be delivered → ==ampere-hours (Ah)==.\n• Energy stored (Wh) = Ah × battery voltage.\n• C-rate: discharge current = C-rate × Ah (1C for a 150 Ah battery = 150 A).")
Q("Which of the following is NOT an advantage of fuel cells?",
  "They produce a high level of noise during operation", "They have very few moving parts, so maintenance is low",
  "Their emission levels are very low", "They are modular and can be built in any size",
  "Fuel cells are static, electrochemical devices → silent operation. So ==high noise is NOT a feature== (it is a false statement).\n• Merits: high efficiency (40–60 %), low emissions (only water for H₂), modular, low maintenance.\n• Demerits: high cost, hydrogen storage and supply.")
Q("To get stable operation, a fuel cell is normally operated in which part of its V–I (polarisation) characteristic?",
  "The middle, nearly flat (ohmic) region", "The high-load (concentration loss) region", "The low-load (activation loss) region", "Any region, irrespective of load",
  "The V–I curve has three regions: activation (steep drop at low current), ohmic (nearly linear, flat) and concentration (sharp drop at high current). The operating point is set in ==the middle, near-flat ohmic region==.\n• Open-circuit (ideal) voltage of an H₂–O₂ cell ≈ 1.23 V; practical 0.6–0.8 V per cell.")
Q("In a lead-acid battery the vent plug is provided to",
  "Let out the gases produced during the chemical reaction", "Cool the battery", "Prevent corrosion of the terminals", "Admit oxygen from the atmosphere",
  "During charging, H₂ and O₂ gases are released. The vent plug ==lets these gases escape== while keeping the electrolyte in.\n• Specific gravity of a fully charged cell ≈ 1.28; discharged ≈ 1.18.\n• Cell voltage ≈ 2 V.")
Q("In the DC–DC converter shown, a 48 V battery supplies an input current of 5 A. At the output side the load voltage is 60 V and the load current is 3.6 A. The power lost in the converter is",
  "24 W", "36 W", "12 W", "18 W",
  "P_{in} = 48 × 5 = 240 W; P_{out} = 60 × 3.6 = 216 W.\nLoss = 240 − 216 = ==24 W== (efficiency = 216/240 = 90 %).\n• A converter that raises voltage (60 V > 48 V) is a boost converter: output current is less than input current.", fig="dcdc")
Q("Variable-speed wind turbines are mainly designed to achieve",
  "Maximum aerodynamic efficiency", "Minimum aerodynamic efficiency", "Maximum torque", "Minimum torque",
  "By changing rotor speed with wind speed, the tip-speed ratio is kept at its optimum value, so C_{p} stays at its maximum → ==maximum aerodynamic efficiency== (maximum power point tracking).\n• Fixed-speed turbines reach optimum C_{p} at only one wind speed.")
QF("Wind turbines with a large number of blades (like the American multi-blade water-pumping windmill) have",
   ["Low tip-speed ratio", "High starting torque", "Low tip-speed ratio but high starting torque", "Neither low tip-speed ratio nor high starting torque"], 2,
   "Many blades → high solidity → the rotor turns slowly (==low tip-speed ratio==) but gives ==high starting torque==, suitable for water pumping.\n• Two/three-blade rotors: high TSR (6–8), low starting torque, best for electricity generation.")
Q("The cup-type instrument used to measure wind speed at a wind-farm site is the",
  "Anemometer", "Wind vane", "Pyranometer", "Odometer",
  "Wind speed is measured by an ==anemometer== (cup, propeller, sonic types).\n• Wind vane → direction of wind.\n• Pyranometer → global solar radiation.")
Q("If the wind speed at a site doubles, the power available in the wind becomes",
  "8 times", "2 times", "4 times", "16 times",
  "P = ½ρAv^{3}, so power ∝ v^{3}. Doubling v gives 2^{3} = ==8 times== the power.\n• Power ∝ A ∝ D^{2} (doubling rotor diameter → 4 times power).\n• Betz limit: C_{p,max} = 16/27 = 0.593.")
Q("A micro-hydro scheme delivers 30 kW of electrical power with a head of 20 m and a water discharge of 0.2 m^{3}/s. Taking the density of water as 1000 kg/m^{3} and g = 10 m/s^{2}, the overall efficiency of the scheme is",
  "0.75", "0.60", "0.80", "0.70",
  "Water power = ρgQH = 1000 × 10 × 0.2 × 20 = 40 kW.\nη = 30/40 = ==0.75==.\n• P = 9.81 Q H η kW (with ρ = 1000 kg/m^{3}, g = 9.81).\n• Micro hydro: up to 100 kW; mini: 100 kW–2 MW; small: up to 25 MW (India).")
Q("The wind speed (about 25 m/s) at which a wind turbine is shut down to protect it from damage is called the",
  "Cut-out speed", "Cut-in speed", "Rated speed", "Mean speed",
  "Above the ==cut-out speed== (≈ 25 m/s) the turbine is braked/feathered for safety.\n• Cut-in ≈ 3–4 m/s (output begins); rated ≈ 12–15 m/s (rated power reached).")
Q("A wind turbine has blade length 40 m. Wind velocity = 10 m/s, air density = 1.25 kg/m^{3} and power coefficient = 0.4. The power developed by the turbine is about",
  "1.26 MW", "3.14 MW", "0.63 MW", "2.51 MW",
  "Blade length = rotor radius R = 40 m → A = πR^{2} = 5026.5 m^{2}.\nP = ½ρAv^{3}C_{p} = 0.5 × 1.25 × 5026.5 × 1000 × 0.4 ≈ ==1.26 MW==.\nTip: blade length is the radius, not the diameter.")
Q("A solar cell converts the energy of sunlight directly into electricity by the",
  "Photovoltaic effect", "Photoelectric emission of electrons into vacuum", "Thermoelectric (Seebeck) effect", "Piezoelectric effect",
  "A solar cell is a large-area p-n junction; light creates electron–hole pairs that the junction field separates → ==photovoltaic effect==.\n• Thermocouples use the Seebeck effect; photo-tubes use photoelectric emission.")
Q("A PV module has 36 silicon cells connected in series. If the open-circuit voltage of each cell is 0.6 V, the open-circuit voltage of the module is",
  "21.6 V", "0.6 V", "12 V", "36 V",
  "Series cells add their voltages: 36 × 0.6 = ==21.6 V==.\n• Such a module is used to charge a 12 V battery (V_{mp} ≈ 17 V).\n• Typical silicon cell: V_{oc} ≈ 0.5–0.6 V.")
Q("The power output of a single crystalline-silicon solar cell is of the order of",
  "1 W", "10 W", "50 W", "100 W",
  "One cell gives ≈ 0.5 V and a few amperes → about ==1 W== (≈ 1–5 W for large cells). Cells are grouped into modules for higher power.\n• Module: tens to hundreds of watts; array: kW to MW.")
Q("A PV module gives a maximum-power current of 9 A at 30 V. Its short-circuit current is 9.6 A and its open-circuit voltage is 37.5 V. The fill factor of the module is",
  "75 %", "80 %", "70 %", "83 %",
  "FF = (V_{mp} I_{mp}) / (V_{oc} I_{sc}) = (30 × 9) / (37.5 × 9.6) = 270/360 = ==0.75 = 75 %==.\n• Good silicon cells: FF ≈ 0.7–0.85.\n• Efficiency η = (FF V_{oc} I_{sc}) / (G × A).")
Q("Which of the following best describes energy conservation?",
  "Reducing energy consumption without compromising the quantity or quality of production",
  "Reducing energy consumption by reducing the output",
  "Increasing the output by consuming more energy",
  "Reducing energy consumption by stopping production during peak hours",
  "Energy conservation = ==using less energy for the same output== (same quantity and quality), e.g. efficient motors, LED lighting, VFDs.\n• Energy Conservation Act 2001 → Bureau of Energy Efficiency (BEE).")
QF("In a photovoltaic system, arrange the following from the LARGEST to the smallest unit: (i) Module (ii) Array (iii) Solar cell (iv) Array field",
   ["(iv), (ii), (i), (iii)", "(ii), (iv), (i), (iii)", "(iii), (i), (ii), (iv)", "(iv), (i), (ii), (iii)"], 0,
   "Smallest to largest: cell → module → array → array field. So largest to smallest is ==array field, array, module, cell== → (iv), (ii), (i), (iii).\n• 36 or 72 cells make a module; modules in series–parallel make an array.")
Q("Solar radiation that reaches the earth's surface after being scattered by the atmosphere, coming from all directions of the sky, is called",
  "Diffuse radiation", "Direct beam radiation", "Extraterrestrial radiation", "Reflected (albedo) radiation",
  "Scattered sunlight with no unique direction is ==diffuse radiation==.\n• Beam (direct) radiation reaches without change of direction.\n• Global (total) = beam + diffuse.\n• Diffuse radiation is measured by a pyranometer with a shading ring.")
Q("The hour angle at 2:00 p.m. (local solar time) is",
  "+30°", "−30°", "0°", "+15°",
  "ω = 15° × (solar time − 12 h) = 15 × (14 − 12) = ==+30°== (positive in the afternoon).\n• At solar noon ω = 0°.\n• The earth turns 15° per hour.")

# ============================================================ 2. Electronics (Q21–40)
section("Electronics")
Q("A J-K flip-flop with its J and K inputs tied together (and held HIGH) behaves as a",
  "T (toggle) flip-flop", "D (delay) flip-flop", "S-R flip-flop", "Latch with no change",
  "With J = K = 1 the output toggles on every clock → ==T flip-flop==.\n• D flip-flop: J = D, K = D′ (delay flip-flop).\n• T flip-flop divides the clock frequency by 2.")
Q("Simplify the Boolean expression A′BC(BD + CDE) + A′C′ (′ denotes complement).",
  "A′(BD + C′)", "A′(B′D + C′)", "A′(BDE + C′)", "A′(BD + C)",
  "A′BC·BD = A′BCD; A′BC·CDE = A′BCDE, which is absorbed by A′BCD.\nSo F = A′BCD + A′C′ = A′(BCD + C′) = A′(BD + C′) (using C′ + CX = C′ + X).\n==F = A′(BD + C′)==.\n• Absorption: X + XY = X.\n• X′ + XY = X′ + Y.")
Q("For the function Y(A, B, C, D) = Σm(1, 3, 4, 6, 9, 11, 12, 14), the minimal expression is",
  "B ⊕ D", "B ⊙ D (XNOR)", "A ⊕ B", "B′D′",
  "Minterms 1, 3, 9, 11 have B = 0, D = 1 → B′D. Minterms 4, 6, 12, 14 have B = 1, D = 0 → BD′.\nY = B′D + BD′ = ==B ⊕ D==.\n• XNOR B ⊙ D = BD + B′D′ would be m(0, 2, 5, 7, 8, 10, 13, 15).")
Q("How many full adders are needed to build an 8-bit parallel (ripple-carry) adder?",
  "8", "4", "7", "9",
  "One full adder per bit → ==8 full adders== (n for n bits). If the LSB uses a half adder: 7 full + 1 half.\n• A full adder = 2 half adders + 1 OR gate.")
Q("A 5-bit (mod-32) ripple counter is built with J-K flip-flops each having a propagation delay of 20 ns. The maximum clock frequency that can be used is",
  "10 MHz", "50 MHz", "5 MHz", "20 MHz",
  "In a ripple counter the delays add: total = 5 × 20 = 100 ns.\nf_{max} = 1/100 ns = ==10 MHz==.\n• Synchronous counter: f_{max} = 1/(one flip-flop delay + gate delay).")
Q("Which of the following statements about logic gates is NOT true?",
  "There is no logical relationship between the input and output signals", "A gate is a digital circuit with one or more inputs and one output",
  "It follows a definite logical relationship between input and output", "It is an electronic circuit that implements a Boolean function",
  "Every logic gate has a fixed logical (Boolean) relationship between its inputs and output, so ==\"no logical relationship\" is false==.\n• NAND and NOR are universal gates.")
Q("The output of a logic gate is LOW only when all its inputs are HIGH. The gate is",
  "NAND", "NOR", "AND", "XOR",
  "Output 0 only for all-1 inputs → complement of AND → ==NAND==.\n• NOR: output 1 only when all inputs are 0.\n• XOR: output 1 for an odd number of 1s.")
Q("A Hartley oscillator uses",
  "A tapped inductor (tapped coil) in its tank circuit", "A tapped capacitor in its tank circuit", "Only RC networks", "A quartz crystal only",
  "Hartley: ==tapped inductance== (L_{1} + L_{2} with C); f = 1/[2π√((L_{1} + L_{2} + 2M)C)].\n• Colpitts: tapped capacitance (C_{1}, C_{2} with L).\n• RC phase shift / Wien bridge use RC networks.")
Q("In a 555 astable multivibrator R_{A} = 10 kΩ, R_{B} = 20 kΩ and C = 0.1 μF. The duty cycle of the output is",
  "60 %", "50 %", "33 %", "67 %",
  "D = (R_{A} + R_{B}) / (R_{A} + 2R_{B}) = 30/50 = ==60 %==.\n• f = 1.44 / [(R_{A} + 2R_{B})C] = 1.44/(50k × 0.1μ) = 288 Hz.\n• A 555 astable always has D > 50 % unless a diode bypasses R_{B}.")
Q("In a two-stage amplifier the input to the first stage is 0.5 V and the output of the second stage is 20 V. The overall voltage gain is",
  "40", "10", "20.5", "400",
  "Overall gain = V_{out}/V_{in} = 20/0.5 = ==40== (= A_{1} × A_{2}).\n• In dB the stage gains add: 20 log 40 ≈ 32 dB.")
Q("For the ideal op-amp circuit shown, the output voltage V_{o} is",
  "8 V", "6 V", "2 V", "−6 V",
  "Non-inverting amplifier: V_{o} = V_{in}(1 + R_{f}/R_{1}) = 2(1 + 3R/R) = ==8 V==.\n• Inverting gain would be −R_{f}/R_{1} = −3.", fig="noninv")
Q("A class-B push-pull amplifier has R_{L} = 8 Ω and V_{CC} = 16 V. If the input signal produces a peak output voltage of 8 V across the load, the AC output power is",
  "4 W", "8 W", "16 W", "2 W",
  "P_{o} = V_{m}^{2}/(2R_{L}) = 64/16 = ==4 W==.\n• DC input power = 2V_{CC}V_{m}/(πR_{L}) = 10.2 W; efficiency = (π/4)(V_{m}/V_{CC}) = 39 %.\n• Maximum efficiency of class B = 78.5 %.")
Q("An op-amp has a differential gain of 10 000 and a common-mode gain of 1. Its CMRR is",
  "80 dB", "40 dB", "100 dB", "60 dB",
  "CMRR = A_{d}/A_{cm} = 10 000 → 20 log 10^{4} = ==80 dB==.\n• Ideal op-amp: CMRR = ∞.\n• High CMRR means good rejection of common noise.")
Q("Which of the following is NOT an application of a precision diode (super diode) circuit?",
  "Schmitt trigger", "Half-wave precision rectifier", "Precision clipper", "Precision clamper",
  "Precision diode circuits (op-amp + diode) are used in rectifiers, clippers, clampers and peak detectors. A ==Schmitt trigger is a comparator with positive feedback==, not a precision diode application.")
Q("In the op-amp μA741, the letters \"μA\" are the identifying initials of the manufacturer",
  "Fairchild", "Motorola", "National Semiconductor", "Texas Instruments",
  "\"μA\" is the prefix used by ==Fairchild== (LM → National Semiconductor, MC → Motorola).\n• 741: 8-pin, slew rate ≈ 0.5 V/μs, A_{OL} ≈ 2 × 10^{5}.")
Q("A transistor has a collector current of 1.2 mA and β = 120. The base current is",
  "10 μA", "1 μA", "100 μA", "0.1 mA",
  "I_{B} = I_{C}/β = 1.2 mA / 120 = ==10 μA==.\n• α = β/(1 + β) = 0.9917.\n• I_{E} = I_{B} + I_{C} = 1.21 mA.")
Q("In a bridge rectifier the peak secondary voltage is 10.7 V and the cut-in voltage of each diode is 0.7 V. The peak inverse voltage across each diode is about",
  "10 V", "21.4 V", "9.3 V", "11.4 V",
  "In a bridge, a reverse-biased diode sees the peak voltage less the drop of the conducting diode: PIV = V_{m} − V_{γ} = 10.7 − 0.7 = ==10 V== (≈ V_{m} for ideal diodes).\n• Centre-tap full wave: PIV = 2V_{m}.\n• Half wave: PIV = V_{m}.")
Q("Compared with a BJT, a field-effect transistor (FET) has",
  "Very high input impedance and is a unipolar, voltage-controlled device", "Low input impedance and is a bipolar, current-controlled device",
  "Higher gain–bandwidth product and is current-controlled", "Larger thermal runaway problems",
  "FET: ==high input impedance, unipolar (majority carriers only), voltage-controlled==, less noise, no thermal runaway.\n• BJT: bipolar, current-controlled, higher gain–bandwidth.")
Q("The number of depletion layers in a PNP transistor is",
  "Two", "One", "Three", "Four",
  "A transistor has two junctions (emitter–base and collector–base), each with a depletion layer → ==two==.\n• Same for NPN and PNP.")
Q("The collector cut-off (leakage) current I_{CBO} of a transistor is mainly due to",
  "Minority carriers crossing the reverse-biased collector–base junction", "Majority carriers from the emitter",
  "Holes flowing from base to emitter", "Recombination in the emitter region",
  "I_{CBO} is the reverse saturation current of the collector–base junction, carried by ==minority carriers==; it roughly doubles for every 10 °C rise.\n• I_{CEO} = (1 + β) I_{CBO}.")

# ============================================================ 3. Electrical Machines (Q41–60)
section("Electrical Machines")
Q("A variable-reluctance stepper motor has 12 stator teeth and 10 rotor teeth. Its step angle is",
  "6°", "3°", "12°", "30°",
  "Step angle = (N_{s} − N_{r}) / (N_{s} N_{r}) × 360° = (2/120) × 360° = ==6°==.\n• Steps per revolution = 360/6 = 60.\n• Also β = 360°/(m N_{r}) with m = number of phases.")
Q("Compared with a wound-field synchronous motor, a permanent-magnet synchronous motor (PMSM) does NOT need",
  "DC field excitation and slip rings", "A three-phase stator winding", "A rotating magnetic field", "A supply frequency",
  "The rotor field comes from permanent magnets, so ==no DC excitation, field winding or slip rings== are needed → no rotor copper loss, high efficiency.\n• Its speed is still synchronous: N_{s} = 120f/P.\n• Excitation cannot be varied, so its power factor cannot be adjusted.")
Q("To eliminate the 3rd harmonic from the phase EMF of an alternator, the coils should be short-pitched by (electrical)",
  "60°", "30°", "36°", "120°",
  "The nth harmonic is removed when the chording angle α = 180°/n. For n = 3: α = ==60°== (coil span 2/3).\n• For 5th: 36°; for 7th: 25.7°.\n• k_{p} = cos(α/2) for the fundamental.")
Q("An alternator is connected to infinite bus bars with constant prime-mover input. If its field excitation is reduced (under-excited), it operates at",
  "A leading power factor", "A lagging power factor", "Unity power factor", "Zero power output",
  "Active power stays the same (input constant); reducing excitation makes the machine absorb reactive power, so it works at a ==leading power factor==.\n• Over-excited generator → lagging pf (supplies VAr).\n• An under-excited motor runs at lagging pf.")
Q("In a synchronous motor, hunting (oscillation of the rotor about its mean position) is reduced by",
  "The damper winding, which develops torque opposing the oscillation", "Increasing the supply frequency",
  "Removing the field excitation", "Using a laminated rotor without bars",
  "During hunting the rotor slips relative to the rotating field; currents are induced in the ==damper bars, which develop a torque opposing the swing== (like an induction motor).\n• Damper winding also helps the motor to start.")
Q("A 4-pole, 3-phase, 50 Hz, star-connected alternator has 48 slots with 10 conductors per slot, a full-pitch winding and 60° phase spread. If the flux per pole is 0.05 Wb (sinusoidal), the line voltage is about",
  "1473 V", "850 V", "888 V", "1538 V",
  "Slots/pole/phase m = 48/(4 × 3) = 4; slot angle β = 180 × 4/48 = 15°.\nk_{d} = sin(mβ/2)/(m sin(β/2)) = sin 30°/(4 sin 7.5°) = 0.958; k_{p} = 1.\nTurns/phase T = 48 × 10/(3 × 2) = 80.\nE_{ph} = 4.44 f Φ T k_{d} = 4.44 × 50 × 0.05 × 80 × 0.958 ≈ 850 V; E_{L} = √3 × 850 ≈ ==1473 V==.\n• E_{ph} = 4.44 f Φ T k_{w} with k_{w} = k_{p}k_{d}.")
Q("A 6-pole, 50 Hz single-phase induction motor runs with a slip of 4 %. Its speed is",
  "960 rpm", "1000 rpm", "1440 rpm", "940 rpm",
  "N_{s} = 120f/P = 1000 rpm; N = N_{s}(1 − s) = 1000 × 0.96 = ==960 rpm==.\n• Slip s = (N_{s} − N)/N_{s}.")
Q("An 11 kW, 400 V, 4-pole, 50 Hz induction motor has a full-load slip of 4 %. The full-load output (shaft) torque is about",
  "73 Nm", "70 Nm", "105 Nm", "7.3 Nm",
  "N = 1500 × 0.96 = 1440 rpm; ω = 2π × 1440/60 = 150.8 rad/s.\nT = P/ω = 11000/150.8 ≈ ==73 Nm==.\n• T (Nm) = 9550 × P(kW)/N(rpm).")
Q("A 400 kVA transformer has iron loss of 1 kW and full-load copper loss of 4 kW. Maximum efficiency occurs at a load of",
  "200 kVA", "400 kVA", "100 kVA", "300 kVA",
  "Maximum efficiency when Cu loss = iron loss: x = √(P_{i}/P_{cu,FL}) = √(1/4) = 0.5.\nLoad = 0.5 × 400 = ==200 kVA==.")
Q("The short-circuit test on a transformer is performed mainly to determine its",
  "Full-load copper loss and equivalent impedance", "Core (iron) loss", "Insulation resistance", "Magnetising current only",
  "SC test (LV shorted, reduced voltage on HV) gives ==copper loss and R_{eq}, X_{eq}, Z_{eq}==.\n• OC test (HV open, rated voltage on LV) gives core loss and R_{0}, X_{0}.")
Q("When a 3-phase induction motor runs exactly at synchronous speed, its slip is",
  "Zero", "1", "0.5", "Negative",
  "s = (N_{s} − N)/N_{s}; at N = N_{s}, ==s = 0== and no torque is developed (no relative motion, no rotor EMF).\n• Blocked rotor (standstill): s = 1.\n• Generating (N > N_{s}): s < 0.")
Q("A 2-winding transformer with ratio 400/320 V is reconnected as an auto-transformer. The saving in copper compared with the two-winding transformer is",
  "80 %", "20 %", "50 %", "64 %",
  "Saving = K × (Cu of two-winding), where K = V_{2}/V_{1} = 320/400 = 0.8 → ==80 % saving==.\n• The saving depends on the transformation ratio; it is large when K is close to 1.")
Q("A 50 kVA, 2200/440 V, 50 Hz single-phase transformer has 80 turns on the secondary. The number of primary turns is",
  "400", "16", "800", "200",
  "N_{1} = N_{2} × V_{1}/V_{2} = 80 × 2200/440 = ==400 turns==.\n• V_{1}/V_{2} = N_{1}/N_{2} = I_{2}/I_{1}.")
Q("The synchronous speed of an 8-pole induction motor supplied at 60 Hz is",
  "900 rpm", "750 rpm", "1200 rpm", "720 rpm",
  "N_{s} = 120f/P = 120 × 60/8 = ==900 rpm==.\n• At 50 Hz an 8-pole machine runs at 750 rpm.")
Q("A DC motor that can give nearly constant (flat) speed from no load to full load, i.e., almost zero speed regulation, is the",
  "Differential compound motor", "Cumulative compound motor", "Series motor", "Separately excited motor with weakened field",
  "In a differential compound motor the series field weakens the shunt field as load rises, which raises speed and cancels the IR drop → ==nearly zero speed regulation== (but it is unstable on overload).\n• Series motor: speed falls steeply with load.")
Q("The direction of rotation of a DC shunt motor can be reversed by",
  "Reversing either the armature or the field connections (not both)", "Reversing both the armature and field connections",
  "Reversing the supply polarity", "Increasing the field resistance",
  "Torque ∝ ΦI_{a}; reversing only one of them reverses the torque → ==reverse armature OR field==. Reversing both (or the supply) keeps the same direction.\n• For a compound motor, reverse the armature (so both fields stay aiding).")
Q("In lap-wound DC armatures, equaliser rings are used to",
  "Carry the circulating currents and so relieve the brushes", "Reduce armature reaction", "Improve commutation by neutralising reactance voltage", "Reduce eddy-current loss",
  "Unequal EMFs in parallel paths cause circulating currents through brushes; ==equaliser rings connect equipotential points and carry these currents== away from the brushes.\n• Wave windings do not need equalisers.\n• Interpoles and compensating windings improve commutation.")
Q("A 220 V DC motor has armature resistance 0.4 Ω and back EMF 212 V. The armature current is",
  "20 A", "530 A", "8 A", "40 A",
  "I_{a} = (V − E_{b})/R_{a} = (220 − 212)/0.4 = ==20 A==.\n• Starting current (E_{b} = 0) would be 220/0.4 = 550 A → starter needed.")
Q("If the field-circuit resistance of a DC shunt generator is greater than its critical resistance, the generator",
  "Fails to build up voltage", "Builds up a very high voltage", "Runs as a motor", "Builds up voltage with reversed polarity",
  "Critical field resistance is the slope of the OCC's initial straight part. With R_{f} > R_{c}, ==the voltage does not build up== (stays near residual).\n• Other causes: no residual flux, wrong field connection, speed below critical speed.")
Q("The number of parallel paths in the armature winding of a 6-pole lap-wound DC machine is",
  "6", "2", "3", "12",
  "Lap winding: A = P = ==6==.\n• Wave winding: A = 2 for any number of poles.\n• E = PΦZN/(60A).")

# ============================================================ 4. Control Systems (Q61–80)
section("Control Systems")
Q("The compensating network shown (R_{1} in series; R_{2} in series with C as the shunt branch) is a",
  "Phase-lag network", "Phase-lead network", "Lead–lag network", "Notch network",
  "V_{2}/V_{1} = (1 + sR_{2}C)/(1 + s(R_{1} + R_{2})C). The pole 1/((R_{1} + R_{2})C) lies nearer to the origin than the zero 1/(R_{2}C), so the output lags the input → ==phase-lag network==.\n• Lead network: C across the series resistor R_{1}, R_{2} as shunt.\n• Lag improves steady-state error; lead improves transient response.", fig="lagnet")
Q("A phase-lag compensator is mainly used to",
  "Improve steady-state accuracy (reduce steady-state error)", "Increase the bandwidth", "Speed up the transient response", "Increase the phase margin by adding phase lead",
  "Lag compensation raises low-frequency gain → ==smaller steady-state error==, but it reduces bandwidth (slower response).\n• Lead compensation: increases bandwidth and phase margin, speeds up response.")
Q("The characteristic equation of a system is s^{4} + 2s^{3} + 3s^{2} + 4s + 5 = 0. The system is",
  "Unstable", "Stable", "Marginally stable", "Conditionally stable",
  "Routh: s^{4}: 1, 3, 5; s^{3}: 2, 4; s^{2}: (6 − 4)/2 = 1, 5; s^{1}: (4 − 10)/1 = −6; s^{0}: 5.\nFirst column 1, 2, 1, −6, 5 → two sign changes → two right-half-plane roots → ==unstable==.")
Q("While forming the Routh array, a whole row becomes zero. This indicates that",
  "There are roots symmetrically placed about the origin (e.g., on the jω-axis); the auxiliary equation is used", "The system is always stable",
  "One of the first-column elements must be replaced by ε", "The system has repeated roots at the origin only",
  "An all-zero row means ==symmetric roots (±jω or ±σ)==; form the auxiliary equation from the row above, differentiate it and continue.\n• A single zero in the first column (rest non-zero) → replace it by a small ε.")
Q("In the Nyquist criterion, if P = number of open-loop poles in the right half s-plane and Z = number of closed-loop poles in the right half, the number of counter-clockwise encirclements of (−1, j0) is",
  "N = P − Z", "N = Z − P", "N = P + Z", "N = 2P + Z",
  "Nyquist: ==N = P − Z== (counter-clockwise positive). For stability Z = 0, so N = P.\n• If the open loop is stable (P = 0), the plot must not encircle −1.")
Q("If a system has simple (non-repeated) poles on the jω-axis and all other poles in the left half s-plane, the system is",
  "Marginally stable", "Absolutely stable", "Unstable", "Conditionally stable",
  "Non-repeated jω-axis poles give sustained oscillations of constant amplitude → ==marginally stable==.\n• Repeated jω-axis poles or any RHP pole → unstable.")
Q("For the characteristic equation s^{3} + 5s^{2} + 6s + 10 = 0, the first-column entry in the s^{1} row of the Routh array is",
  "4", "6", "2", "10",
  "s^{3}: 1, 6; s^{2}: 5, 10; s^{1}: (5 × 6 − 1 × 10)/5 = ==4==; s^{0}: 10.\nNo sign change → stable.")
Q("A unity-feedback system has G(s) = 100 / [s(s + 20)]. The steady-state error for a unit ramp input is",
  "0.2", "0.5", "5", "0.05",
  "Type 1 → K_{v} = lim sG(s) = 100/20 = 5. e_{ss} = 1/K_{v} = ==0.2==.\n• Step error of a type-1 system = 0; parabolic error = ∞.")
Q("The corner frequency of the factor 1 / (1 + j0.25ω) is",
  "4 rad/s", "0.25 rad/s", "2 rad/s", "1 rad/s",
  "For 1/(1 + jωT), ω_{c} = 1/T = 1/0.25 = ==4 rad/s==. Beyond it the magnitude falls at −20 dB/decade.")
Q("The open-loop transfer function is G(s)H(s) = K / [s(s + 6)(s^{2} + 6s + 25)]. The centroid of the root-locus asymptotes is",
  "−3", "−4", "−2", "−6",
  "Poles: 0, −6, −3 ± j4 → sum = −12; zeros: none. n − m = 4.\nσ_{a} = (Σpoles − Σzeros)/(n − m) = −12/4 = ==−3==.\n• Asymptote angles: ±45°, ±135°.")
Q("The Laplace transform of the error of a system is E(s) = 24(s + 1) / [s(s + 3)(s + 4)]. The steady-state error is",
  "2", "24", "0", "1",
  "By the final value theorem e_{ss} = lim_{s→0} sE(s) = 24 × 1/(3 × 4) = ==2==.\n• FVT is valid only if sE(s) has all poles in the left half-plane.")
Q("The transfer function V_{o}(s)/V_{i}(s) of the op-amp circuit shown is",
  "−2(s + 1)^{2}/s", "2(s + 1)^{2}/s", "−(s + 1)^{2}/(2s)", "−2(s + 1)/s",
  "Input impedance Z_{1} = R_{1} ∥ (1/sC_{1}) = 1/(1 + s).\nFeedback Z_{f} = R_{2} + 1/(sC_{2}) = 2 + 2/s = 2(s + 1)/s.\nV_{o}/V_{i} = −Z_{f}/Z_{1} = ==−2(s + 1)^{2}/s== (a PID-type controller).", fig="opamp_tf")
Q("The transfer function of a system is 25 / (s^{2} + 10s + 25). The system is",
  "Critically damped", "Underdamped", "Overdamped", "Undamped",
  "ω_{n}^{2} = 25 → ω_{n} = 5; 2ζω_{n} = 10 → ζ = 1 → ==critically damped== (two equal roots at −5).")
Q("An inverted pendulum is said to be open-loop unstable because",
  "It falls over (moves away from equilibrium) even without any input", "Its input and output are never compared",
  "It cannot be stabilised by any controller", "It has no torque acting on it",
  "The upright position is an unstable equilibrium: any small disturbance makes it fall, ==even with no input==. Its open-loop transfer function has a pole in the right half-plane; feedback can stabilise it.")
Q("Peak time of an underdamped second-order system is the time taken by the response to reach",
  "The first peak (maximum overshoot) of the response", "50 % of the final value", "90 % of the final value", "Within 2 % of the final value",
  "t_{p} = π/ω_{d} = π/(ω_{n}√(1 − ζ^{2})) → time to the ==first (maximum) peak==.\n• Delay time: 50 % of final value; rise time: 0–100 % (underdamped) or 10–90 %.\n• Settling time (2 %) = 4/(ζω_{n}).")
Q("For G(s) = 10(s + 10) / [s(s + 2)(s + 5)], the Bode magnitude at ω = 0.1 rad/s is about",
  "40 dB", "20 dB", "60 dB", "0 dB",
  "At low frequency G ≈ (10 × 10)/(2 × 5) × 1/s = 10/s.\n|G(j0.1)| = 10/0.1 = 100 → ==40 dB==.\n• Initial slope −20 dB/decade (type 1).")
Q("The transfer function V_{o}/V_{i} of an ideal op-amp integrator with input resistor R and feedback capacitor C is",
  "−1/(sRC)", "−sRC", "1 + 1/(sRC)", "−R/(sC)",
  "Inverting configuration: V_{o}/V_{i} = −Z_{f}/Z_{1} = −(1/sC)/R = ==−1/(sRC)==.\n• Differentiator: −sRC.\n• Gain-limited integrator: −(R_{f}/R)/(1 + sR_{f}C).")
Q("A unity-feedback system has G(s) = 25 / [s(s + 6)]. The closed-loop system is",
  "Underdamped", "Critically damped", "Overdamped", "Undamped",
  "C.E.: s^{2} + 6s + 25 = 0 → ω_{n} = 5, 2ζω_{n} = 6 → ζ = 0.6 → ==underdamped== (0 < ζ < 1).\n• Roots −3 ± j4.")
Q("In the force–voltage analogy of a mechanical system, mass (M) is analogous to",
  "Inductance (L)", "Capacitance (C)", "Resistance (R)", "Reciprocal of inductance (1/L)",
  "Force–voltage: F ↔ V, velocity ↔ current, ==M ↔ L==, B ↔ R, K ↔ 1/C, displacement ↔ charge.\n• Force–current: F ↔ I, velocity ↔ voltage, M ↔ C, B ↔ 1/R, K ↔ 1/L, displacement ↔ flux linkage.")
Q("For the block diagram shown, the overall transfer function C(s)/R(s) is",
  "1/(s^{2} + 9s + 17)", "1/(s^{2} + 7s + 17)", "1/(s^{2} + 9s + 10)", "1/(s^{2} + 7s + 12)",
  "Let x be the signal after the second summer: C = x/(s + 5) and x = e/(s + 2) − C, with e = R − x.\nSubstituting x = (s + 5)C: (s + 5)(s + 2)C = R − (s + 5)C − (s + 2)C.\nC[s^{2} + 7s + 10 + 2s + 7] = R → ==C/R = 1/(s^{2} + 9s + 17)==.\n• Mason check: forward path 1/((s + 2)(s + 5)); loops −1/(s + 2) and −1/(s + 5) touch each other, so Δ = 1 + 1/(s + 2) + 1/(s + 5).", fig="blocks")

# ============================================================ 5. Electromagnetic Fields (Q81–100)
section("Electromagnetic Fields")
Q("The total current I crossing a surface S, in terms of the current density vector J, is",
  "I = ∫_{S} J · dS", "I = ∮ J · dl", "I = ∫_{S} J × dS", "I = J / A",
  "Current is the flux of current density through a surface: ==I = ∫_{S} J · dS = ∫ J · n̂ dA==.\n• For uniform J normal to area A: I = JA.\n• Continuity: ∇ · J = −∂ρ_{v}/∂t.")
Q("The expression dH = I dL sinθ / (4πR^{2}) for the magnetic field of a small current element is given by",
  "Biot–Savart law", "Ampere's circuital law", "Faraday's law", "Gauss's law",
  "This is the ==Biot–Savart law== (magnetic analogue of Coulomb's law).\n• Field at the centre of a circular loop: H = I/(2a).\n• Infinite straight wire: H = I/(2πr).")
Q("Ampere's circuital law states that",
  "∮ H · dl = I_{enclosed}", "∮ E · dl = −dΦ/dt", "∮ D · dS = Q_{enclosed}", "∮ B · dS = 0",
  "The line integral of H around any closed path equals the ==current enclosed==: ∮ H · dl = I_{enc} (point form ∇ × H = J).\n• Gauss (electric): ∮ D · dS = Q.\n• Faraday: ∮ E · dl = −dΦ/dt.")
Q("The equivalent reactance of the two coupled coils A and B connected as shown (note the dot positions) is",
  "X_{L1} + X_{L2} − 2X_{M}", "X_{L1} + X_{L2} + 2X_{M}", "X_{L1} + X_{L2} − X_{M}", "X_{L1} + X_{L2} + X_{M}",
  "The current enters the dotted end of A but leaves through the dotted end of B (it enters B at the undotted end), so the fluxes oppose → ==series opposing: X_{L1} + X_{L2} − 2X_{M}==.\n• Series aiding: X_{L1} + X_{L2} + 2X_{M}.\n• M = k√(L_{1}L_{2}).", fig="coils")
Q("Which statement about ferromagnetic materials is NOT true?",
  "They have a fixed (constant) value of relative permeability", "They have a large magnetic susceptibility",
  "The energy lost per cycle is proportional to the area of the hysteresis loop", "They become paramagnetic above the Curie temperature",
  "μ_{r} of a ferromagnetic material depends on H (B–H curve is non-linear, saturates), so ==\"fixed μ_{r}\" is false==.\n• Examples: iron, nickel, cobalt; μ_{r} ≫ 1.\n• Above the Curie temperature they lose ferromagnetism.")
Q("In the analogy between electric and magnetic circuits, electrical resistance is analogous to",
  "Reluctance", "Permeance", "Flux", "MMF",
  "EMF ↔ MMF, current ↔ flux, ==resistance ↔ reluctance== (S = l/(μA)), conductance ↔ permeance, conductivity ↔ permeability.")
Q("A current of 3 A flows through an inductor of 200 mH. The energy stored in its magnetic field is",
  "0.9 J", "0.6 J", "1.8 J", "0.3 J",
  "W = ½LI^{2} = 0.5 × 0.2 × 9 = ==0.9 J==.\n• Energy density in a magnetic field = ½μH^{2} = B^{2}/(2μ).")
Q("For any scalar field V, the value of ∇ × (∇V) is",
  "Zero", "∇^{2}V", "1", "∇V",
  "The curl of a gradient is always ==zero== (a gradient field is irrotational / conservative).\n• Divergence of a curl is also zero: ∇ · (∇ × A) = 0.\n• ∇ · (∇V) = ∇^{2}V (Laplacian).")
Q("A parallel-plate capacitor has plate area 0.01 m^{2}, plate separation 1 mm and a dielectric of ε_{r} = 5. Its capacitance is about (ε_{0} = 8.85 × 10^{−12} F/m)",
  "443 pF", "44.3 pF", "4.43 nF", "88.5 pF",
  "C = ε_{0}ε_{r}A/d = 8.85 × 10^{−12} × 5 × 0.01 / 10^{−3} = 4.425 × 10^{−10} F ≈ ==443 pF==.\n• C ∝ ε_{r}A/d.")
Q("Two point charges repel each other with a force F. If the distance between them is halved, the force becomes",
  "4F", "2F", "F/2", "F/4",
  "Coulomb's law: F ∝ 1/r^{2}. Halving r → F × 4 = ==4F== (inverse-square, not linear).\n• The forces on the two charges are equal and opposite, along the line joining them.")
QF("Assertion [A]: The vector field E = y a_{x} + x a_{y} is both solenoidal and irrotational.\nReason [R]: For this field ∇ · E = 0 and ∇ × E = 0.",
   ["Both [A] and [R] are true and [R] is the correct explanation of [A]", "Both [A] and [R] are true but [R] is not the correct explanation of [A]",
    "[A] is true but [R] is false", "[A] is false but [R] is true"], 0,
   "∇ · E = ∂(y)/∂x + ∂(x)/∂y = 0 → solenoidal. ∇ × E = (∂x/∂x − ∂y/∂y) a_{z} = 0 → irrotational.\nSo ==both are true and R explains A==.\n• Solenoidal ⇔ ∇ · F = 0; irrotational ⇔ ∇ × F = 0.")
Q("Under static conditions, the electric field intensity inside a charged conducting sphere is",
  "Zero", "Maximum at the centre", "Uniform and non-zero", "Equal to its value on the surface",
  "All charge resides on the surface of a conductor; by Gauss's law the enclosed charge inside is zero, so ==E = 0 inside== and the potential is constant throughout.")
Q("A conductor moves with velocity 8 m/s perpendicular to a magnetic field of flux density 5 units. The magnitude of the motional electric field (E = v × B) is",
  "40 units", "13 units", "1.6 units", "3 units",
  "Motional field E = v × B → |E| = vB = 8 × 5 = ==40 units==.\n• Motional EMF e = Blv; Lorentz force F = q(E + v × B).")
Q("Which of the following is always true (for static and time-varying fields)?",
  "∇ · B = 0", "∇ · D = 0", "∇ × E = 0", "∇ × H = 0",
  "Magnetic monopoles do not exist, so ==∇ · B = 0== always (Maxwell's equation).\n• ∇ · D = ρ_{v} (zero only in charge-free regions).\n• ∇ × E = −∂B/∂t; ∇ × H = J + ∂D/∂t.")
Q("Which law can be derived from Gauss's law by applying it to a point charge with a spherical Gaussian surface?",
  "Coulomb's law", "Faraday's law", "Ampere's law", "Ohm's law",
  "∮ D · dS = Q → D(4πr^{2}) = Q → E = Q/(4πεr^{2}); the force on a second charge gives ==Coulomb's law==.")
Q("In a linear, isotropic dielectric, the relation between electric flux density D and electric field intensity E is",
  "Linear (D = εE)", "Inversely linear", "Non-linear (square law)", "Exponential",
  "==D = εE = ε_{0}ε_{r}E== — directly proportional (linear).\n• Similarly B = μH and J = σE.")
Q("Which of the following vector operations is mathematically meaningless?",
  "Curl (Div A)", "Div (Curl A)", "Grad (Div A)", "Curl (Grad V)",
  "Div A is a scalar and curl can act only on a vector, so ==Curl (Div A) is meaningless==.\n• Div (Curl A) = 0; Curl (Grad V) = 0; Grad (Div A) is a valid vector.")
Q("The electric flux density in a charge-free region is D = 8x a_{x} − 3y a_{y} + Kz a_{z} μC/m^{2}. The value of K is",
  "−5", "5", "−11", "11",
  "Charge-free → ∇ · D = 0: 8 − 3 + K = 0 → ==K = −5==.\n• ∇ · D = ρ_{v} (Gauss's law, point form).")
Q("A charge Q_{1} = 50 μC at the origin experiences a repulsive force of 9 N due to a charge Q_{2} placed at (3, 4, 0) m in free space. Q_{2} is",
  "500 μC", "50 μC", "250 μC", "900 μC",
  "R = √(3^{2} + 4^{2}) = 5 m.\nF = Q_{1}Q_{2}/(4πε_{0}R^{2}) → 9 = 9 × 10^{9} × 50 × 10^{−6} × Q_{2}/25 → Q_{2} = 5 × 10^{−4} C = ==500 μC==.\n• 1/(4πε_{0}) = 9 × 10^{9} N·m^{2}/C^{2}.")
Q("The divergence of F = 10 a_{x} + 3xy a_{y} + 2xz^{2} a_{z} at the point (2, 1, −1) is",
  "−2", "2", "14", "6",
  "∇ · F = ∂(10)/∂x + ∂(3xy)/∂y + ∂(2xz^{2})/∂z = 0 + 3x + 4xz.\nAt (2, 1, −1): 6 + 4(2)(−1) = ==−2==.")

# ============================================================ 6. DSP & Communication (Q101–110)
section("DSP & Communication")
Q("In a PCM system, if the code-word length is increased by 3 bits, the signal-to-quantisation-noise ratio improves by a factor of",
  "64", "8", "6", "9",
  "SQNR ∝ 2^{2n} = 4^{n}. Adding 3 bits: 4^{3} = ==64== (i.e. 6 dB per bit → 18 dB).\n• SQNR (dB) ≈ 1.76 + 6.02n for a full-scale sine wave.")
Q("The even part of a continuous-time signal x(t) is given by",
  "[x(t) + x(−t)]/2", "[x(t) − x(−t)]/2", "x(t) · x(−t)", "x(t) + x(−t)",
  "Any signal x(t) = x_{e}(t) + x_{o}(t), with ==x_{e}(t) = [x(t) + x(−t)]/2== and x_{o}(t) = [x(t) − x(−t)]/2.\n• Even: x(−t) = x(t); odd: x(−t) = −x(t).")
Q("A delta modulator with step size Δ = 0.02π V is used for m(t) = cos(2π × 1000 t) V. The minimum sampling rate to avoid slope-overload distortion is",
  "100 kHz", "2 kHz", "10 kHz", "50 kHz",
  "No slope overload if Δ f_{s} ≥ max|dm/dt| = 2πf_{m}A_{m}.\nf_{s} ≥ 2π × 1000 × 1 / (0.02π) = ==100 kHz==.\n• Too small Δ → slope overload; too large Δ → granular noise.")
Q("In the OSI reference model, routing of packets between networks is done by the",
  "Network layer", "Data-link layer", "Transport layer", "Physical layer",
  "The ==network layer (layer 3)== handles logical addressing (IP) and routing.\n• OSI has 7 layers; TCP/IP model has 4 (or 5) layers.\n• Data-link: framing, MAC; transport: end-to-end delivery (TCP/UDP).")
Q("An FM signal has a peak frequency deviation of 75 kHz and a modulating frequency of 15 kHz. By Carson's rule the bandwidth is",
  "180 kHz", "150 kHz", "90 kHz", "210 kHz",
  "BW = 2(Δf + f_{m}) = 2(75 + 15) = ==180 kHz== = 2Δf(1 + 1/β), β = 5.\n• Commercial FM: Δf = 75 kHz, f_{m} = 15 kHz.")
Q("A PCM system multiplexes 12 channels, one of which is used for identification and synchronisation. Each channel is sampled at 8 kHz and coded with 8 bits. The number of bits per frame and the serial data rate are",
  "96 bits, 768 kbps", "88 bits, 704 kbps", "96 bits, 96 kbps", "12 bits, 768 kbps",
  "Bits/frame = 12 channels × 8 bits = 96. Frames per second = sampling rate = 8000.\nData rate = 96 × 8000 = ==768 kbps==.\n• T1: 24 × 8 + 1 = 193 bits/frame → 1.544 Mbps.")
Q("A signal x(t) has Fourier transform X(ω). The magnitude of the Fourier transform of the delayed signal y(t) = x(t − t_{d}) is",
  "|X(ω)|", "|ω| |X(ω)|", "|X(ω)| e^{−jωt_{d}}", "|X(ω − t_{d})|",
  "Time shift: Y(ω) = X(ω)e^{−jωt_{d}}; |e^{−jωt_{d}}| = 1, so ==|Y(ω)| = |X(ω)|== — only the phase changes (linear phase).\n• Differentiation multiplies by jω: d/dt x(t − t_{d}) → |ω||X(ω)|.")
Q("In the bilinear transformation used to design IIR digital filters, the jΩ axis of the s-plane maps onto",
  "The unit circle of the z-plane", "The real axis of the z-plane", "The origin of the z-plane", "The imaginary axis of the z-plane",
  "s = (2/T)(z − 1)/(z + 1) maps the ==jΩ axis onto the unit circle== |z| = 1, and the left half s-plane inside it (stable → stable, no aliasing).\n• Frequency warping: Ω = (2/T) tan(ω/2) → pre-warping needed.")
Q("The fundamental period of x(n) = cos(πn/4) + cos(πn/6) is",
  "24", "8", "12", "48",
  "cos(πn/4): N_{1} = 2π/(π/4) = 8. cos(πn/6): N_{2} = 12.\nN = LCM(8, 12) = ==24==.\n• A discrete sinusoid is periodic only if ω/2π is rational.")
Q("The first five points of the 8-point DFT of a real sequence are {1, 0.5 − j0.2, 0, 0.3 + j0.1, 0.4}. The remaining three points X(5), X(6), X(7) are",
  "0.3 − j0.1, 0, 0.5 + j0.2", "0.3 + j0.1, 0, 0.5 − j0.2", "0.5 + j0.2, 0, 0.3 − j0.1", "0.3 − j0.1, 0.4, 0.5 + j0.2",
  "For a real sequence X(N − k) = X*(k): X(5) = X*(3) = 0.3 − j0.1, X(6) = X*(2) = 0, X(7) = X*(1) = 0.5 + j0.2 → ==0.3 − j0.1, 0, 0.5 + j0.2==.\n• X(0) and X(N/2) are real.")

# ============================================================ 7. Microprocessors (Q111–120)
section("Microprocessors")
QF("Match the 8085 instructions with their addressing modes:\n(a) MOV A, M  (b) LXI H, 2400H  (c) LDA 3050H  (d) CMA\n1. Direct  2. Register  3. Implicit  4. Register indirect  5. Immediate",
   ["(a) 4, (b) 5, (c) 1, (d) 3", "(a) 5, (b) 4, (c) 1, (d) 3", "(a) 4, (b) 5, (c) 3, (d) 1", "(a) 2, (b) 5, (c) 1, (d) 3"], 0,
   "MOV A, M → memory addressed by HL → register indirect (4). LXI H, 2400H → data in instruction → immediate (5). LDA 3050H → address in instruction → direct (1). CMA → operand implied (accumulator) → implicit (3).\n==(a) 4, (b) 5, (c) 1, (d) 3==.")
Q("The number of address lines needed to access a 16 KB memory chip is",
  "14", "16", "12", "10",
  "16 KB = 16 × 1024 = 2^{14} locations → ==14 address lines==.\n• 8 KB → 13; 64 KB → 16 (full 8085 address space).")
Q("In the 8279 keyboard/display interface, the eight lines RL_{0}–RL_{7} are",
  "Return lines that sense the keyboard (input) columns", "Scan lines that drive both keyboard and display", "Display output lines", "Data bus lines",
  "==RL_{0}–RL_{7} are return lines== (inputs from keyboard columns/sensors).\n• SL_{0}–SL_{3}: scan lines common to keyboard and display.\n• OUT A_{0}–A_{3}, OUT B_{0}–B_{3}: display outputs.")
Q("The size of the keyboard FIFO/sensor RAM in the 8279 is",
  "8 × 8 (8 bytes)", "16 × 8 (16 bytes)", "4 × 8", "64 × 8",
  "8279 has an ==8-byte FIFO/sensor RAM== for key codes and a 16-byte display RAM.\n• It is an 8-bit (data bus) programmable device.")
Q("RS-232C signal levels are not directly compatible with TTL logic, so the interface uses",
  "A level converter such as MAX232 (or 1488/1489)", "An 8255 PPI", "An optocoupler only", "A DAC",
  "RS-232 uses −3 to −15 V for logic 1 and +3 to +15 V for logic 0 (negative logic), whereas TTL uses 0/5 V. A ==level converter (MAX232, MC1488/1489)== is required.\n• USART 8251 provides the serial data.")
Q("The opcode-fetch machine cycle of the 8085 normally takes",
  "4 T-states", "3 T-states", "6 T-states", "2 T-states",
  "Opcode fetch = ==4 T-states== (some instructions 6). Memory read / write and I/O read / write cycles = 3 T-states each.")
Q("An input device in an 8085 system is memory-mapped at address 2050H. Which instruction sequence reads its data into the accumulator?",
  "LXI H, 2050H followed by MOV A, M", "LXI H, 2050H followed by MOV M, A", "IN 50H", "LXI H, 2050H followed by OUT 50H",
  "A memory-mapped device is accessed with memory instructions: point HL to it and use ==MOV A, M== (or LDA 2050H).\n• MOV M, A would write (output) to the device.\n• IN/OUT are used only for I/O-mapped (isolated) devices.")
Q("PIC microcontrollers use which architecture?",
  "Harvard architecture with a RISC instruction set", "Von Neumann architecture with a CISC instruction set", "Von Neumann architecture with a RISC instruction set", "Harvard architecture with a CISC instruction set",
  "PIC uses ==Harvard architecture (separate program and data buses) with RISC== (about 35 instructions in mid-range PIC16).\n• 8051 also uses Harvard memory organisation but is CISC.\n• ARM: RISC, load–store architecture.")
Q("Registers A and C contain 32H and 7AH respectively. After execution of MOV C, A the contents of A and C are",
  "32H and 32H", "7AH and 7AH", "32H and 7AH", "7AH and 32H",
  "MOV C, A copies A into C; the source is unchanged → ==A = 32H, C = 32H==.\n• MOV affects no flags.")
Q("In the 8051, after executing MOV A, #0B8H followed by ADD A, #58H, the status of the carry (CY), auxiliary carry (AC) and parity (P) flags is",
  "CY = 1, AC = 1, P = 1", "CY = 1, AC = 1, P = 0", "CY = 0, AC = 1, P = 1", "CY = 1, AC = 0, P = 1",
  "B8H + 58H = 110H → A = 10H, CY = 1. Lower nibbles 8 + 8 = 16 > 15 → AC = 1.\nA = 0001 0000 has one 1 (odd) → P = 1 (8051 parity = 1 for odd count).\n==CY = 1, AC = 1, P = 1==.")

# ============================================================ 8. Power Electronics & Drives (Q121–140)
section("Power Electronics & Drives")
Q("A separately excited DC motor is fed from a 250 V supply through a chopper. Its armature resistance is 0.5 Ω and it draws 20 A at 1200 rpm with full supply voltage. To run it at 600 rpm with the same load torque, the chopper on-time is 2.6 ms. The chopping frequency is",
  "200 Hz", "100 Hz", "385 Hz", "260 Hz",
  "At 1200 rpm: E_{b} = 250 − 20 × 0.5 = 240 V. Constant torque → same I_{a} = 20 A.\nAt 600 rpm: E_{b} = 120 V → V_{a} = 120 + 10 = 130 V.\nα = 130/250 = 0.52 → T = T_{on}/α = 2.6/0.52 = 5 ms → f = ==200 Hz==.")
Q("A DC chopper operates from a 200 V supply at 2 kHz and delivers an average output of 150 V. The OFF time of the switch is",
  "125 μs", "375 μs", "250 μs", "500 μs",
  "α = 150/200 = 0.75; T = 1/2000 = 500 μs.\nT_{off} = (1 − α)T = 0.25 × 500 = ==125 μs== (T_{on} = 375 μs).")
Q("In the rotor circuit of a slip-ring induction motor a fixed resistance of 3 Ω is always present and an extra 6 Ω is shorted by a chopper. The chopper works at 250 Hz and its switch is OFF for 2 ms in each cycle. The effective rotor-circuit resistance is",
  "6 Ω", "9 Ω", "4.5 Ω", "7.5 Ω",
  "T = 1/250 = 4 ms; the extra 6 Ω is in circuit only during the OFF time (2 ms).\nR_{eff} = 3 + 6 × (T_{off}/T) = 3 + 6 × 0.5 = ==6 Ω==.\n• R_{eff} = R + R_{ext}(1 − α).")
Q("Stator voltage control of an induction motor is most suitable (gives acceptable efficiency) for loads whose torque varies as",
  "T ∝ ω^{2} (fans and pumps)", "T = constant", "T ∝ ω", "T ∝ 1/ω",
  "Reducing stator voltage reduces torque ∝ V^{2}; with ==fan/pump loads (T ∝ ω^{2})== the slip stays small, so losses are acceptable.\n• For constant-torque loads, V/f control is preferred.")
Q("A drive running in the reverse direction and developing motoring torque in the same (reverse) direction operates in",
  "Quadrant III (reverse motoring)", "Quadrant II (forward braking)", "Quadrant IV (reverse braking)", "Quadrant I (forward motoring)",
  "Quadrant I: +ω, +T forward motoring. II: +ω, −T forward braking. ==III: −ω, −T reverse motoring==. IV: −ω, +T reverse braking.\n• Braking: torque opposes the motion (power flows back).")
Q("A single-phase half-bridge inverter feeds a resistive load of 5 Ω from a 100 V DC supply. The RMS value of the fundamental output voltage and the fundamental output power are about",
  "45 V, 405 W", "50 V, 500 W", "90 V, 1620 W", "45 V, 500 W",
  "Half bridge: output is a square wave of ±E/2 = ±50 V.\nV_{1,rms} = (4 × 50/π)/√2 = 0.45 E = ==45 V==; P_{1} = 45^{2}/5 ≈ ==405 W==.\n• Full bridge: V_{1,rms} = 0.9E.")
QF("Assertion [A]: An online UPS provides zero transfer time.\nReason [R]: In an online UPS the load is always fed through the inverter, so no switching from mains to battery mode is needed when the mains fails.",
   ["Both [A] and [R] are true and [R] is the correct explanation of [A]", "Both [A] and [R] are true but [R] is not the correct explanation of [A]",
    "[A] is true but [R] is false", "[A] is false but [R] is true"], 0,
   "In an online (double-conversion) UPS the inverter always supplies the load; the battery is floated on the DC link. When mains fails there is nothing to switch → ==zero transfer time; R explains A==.\n• Offline UPS: static switch transfers to inverter, a few ms break.")
Q("Inherent protection against a short circuit at the output is provided by a",
  "Current source inverter", "Voltage source inverter", "Cycloconverter", "AC voltage controller",
  "A CSI is fed through a large DC-link inductor, so a short circuit cannot raise the current quickly → ==CSI has inherent short-circuit protection==.\n• VSI: a large capacitor at input; a shoot-through or output short is dangerous.")
Q("The DC–DC converter that produces an average output voltage HIGHER than the DC input voltage (same polarity) is the",
  "Boost converter", "Buck converter", "Cuk converter (inverting)", "Half-wave rectifier",
  "Boost: V_{o} = V_{s}/(1 − D) > V_{s} → ==boost converter==.\n• Buck: V_{o} = DV_{s} < V_{s}.\n• Buck-boost and Cuk: V_{o} = −DV_{s}/(1 − D) (reversed polarity).")
Q("For a chopper with duty cycle α and OFF time T_{OFF}, the chopping frequency is",
  "(1 − α)/T_{OFF}", "α/T_{OFF}", "T_{OFF}/(1 − α)", "1/(α T_{OFF})",
  "T_{OFF} = (1 − α)T → f = 1/T = ==(1 − α)/T_{OFF}==. Similarly f = α/T_{ON}.")
Q("A three-phase full-wave diode bridge rectifier is supplied with a line voltage of 400 V (rms). Its maximum (average) DC output voltage is",
  "540 V", "360 V", "566 V", "270 V",
  "V_{dc} = 3√2 V_{L}/π = 1.35 V_{L} = 1.35 × 400 = ==540 V==.\n• Three-phase half-wave: V_{dc} = 1.17 V_{ph}.")
Q("A single-phase AC voltage controller feeds a 10 Ω resistive load from a 230 V, 50 Hz supply. The maximum average thyristor current (at α = 0) is about",
  "10.35 A", "16.26 A", "23 A", "7.32 A",
  "Each thyristor conducts one half-cycle: I_{T,avg} = V_{m}/(πR) = (√2 × 230)/(π × 10) = 325.3/31.42 ≈ ==10.35 A==.\n• Thyristor RMS current at α = 0: V_{m}/(2R) = 16.26 A.")
Q("A single-phase half-wave controlled rectifier feeds a 10 Ω resistive load from a 230 V, 50 Hz supply. For a firing angle of 60°, the average output current is about",
  "7.76 A", "5.18 A", "10.35 A", "15.5 A",
  "V_{dc} = (V_{m}/2π)(1 + cos α) = (325.3/6.283) × 1.5 = 77.6 V.\nI_{dc} = 77.6/10 ≈ ==7.76 A==.")
Q("A rectifier draws current with a displacement factor of 0.8 and a distortion factor (I_{1}/I_{rms}) of 0.9. Its input power factor is",
  "0.72 lagging", "0.8 lagging", "0.9 lagging", "0.89 lagging",
  "Input pf = distortion factor × displacement factor = 0.9 × 0.8 = ==0.72 lagging==.\n• If the supply current is purely sinusoidal, distortion factor = 1 and pf = displacement factor.")
Q("Which of the following three-phase AC-to-DC converters requires a neutral connection?",
  "Three-phase half-wave converter", "Three-phase semi-converter", "Three-phase full converter", "Three-phase diode bridge",
  "In a ==three-phase half-wave (M-3) converter== the load is returned to the supply neutral.\n• Bridge circuits (semi, full, diode) use only the three lines.")
Q("Thyristors with a peak repetitive voltage rating of 1500 V are used in a single-phase mid-point (centre-tap) converter. With a factor of safety of 2.5, the maximum RMS secondary voltage per half of the transformer is about",
  "212 V", "300 V", "424 V", "600 V",
  "In a mid-point converter each SCR must block 2V_{m}. With FOS 2.5: 2V_{m} × 2.5 = 1500 → V_{m} = 300 V.\nV_{rms} = 300/√2 ≈ ==212 V==.\n• In a bridge converter each SCR blocks only V_{m}.")
Q("In the circuit shown, the latching current of the SCR is 8 mA. The minimum width of gate pulse needed to turn the SCR on properly is",
  "20 μs", "10 μs", "40 μs", "2 ms",
  "With an R-free inductive circuit, i = (V/L)t. The gate pulse must last until i reaches I_{L}:\nt = I_{L}L/V = 8 × 10^{−3} × 0.5/200 = ==20 μs==.\n• Latching current > holding current.", fig="scr")
Q("Among IGBT, MOSFET, power diode and thyristor, which statement is correct?",
  "MOSFET is a majority-carrier device; IGBT, diode and thyristor are minority-carrier devices", "All four are majority-carrier devices",
  "All four are minority-carrier devices", "IGBT and MOSFET are majority-carrier devices; diode and thyristor are minority-carrier devices",
  "The MOSFET conducts by majority carriers only (no storage time, fastest switching). ==IGBT, diode and thyristor involve minority-carrier injection== (conductivity modulation).")
Q("An inductor is connected in series with a thyristor mainly to",
  "Limit di/dt during turn-on", "Limit dv/dt across it", "Reduce the gate current", "Keep it conducting after the gate signal is removed",
  "A series inductor ==limits the rate of rise of current (di/dt)== at turn-on, avoiding local hot spots.\n• An RC snubber across the thyristor limits dv/dt.")
Q("A DIAC is mainly used",
  "To trigger a TRIAC (as a bidirectional trigger diode)", "As a high-power rectifier", "As a voltage regulator", "As a unidirectional switch for DC choppers",
  "A DIAC is a two-terminal bidirectional breakover device used ==for triggering TRIACs== in lamp dimmers and fan regulators.\n• TRIAC ≡ two SCRs in inverse parallel with a common gate.")

# ============================================================ 9. Power Systems (Q141–160)
section("Power Systems")
Q("The instrument used to measure the level of illumination (in lux) at a working plane is the",
  "Lux meter", "Power analyser", "Megger", "Tachometer",
  "Illumination (lux = lumen/m^{2}) is measured with a ==lux meter== (photocell-based).\n• Megger: insulation resistance; tachometer: speed.")
Q("When a long transmission line is on no load or light load, the receiving-end voltage exceeds the sending-end voltage. This is called the",
  "Ferranti effect", "Skin effect", "Proximity effect", "Corona effect",
  "Line charging current through the series inductance raises the receiving-end voltage → ==Ferranti effect== (more for long lines and higher voltages).\n• Controlled by shunt reactors.")
Q("Which statement about SF_{6} gas used in circuit breakers is FALSE?",
  "It is highly toxic in its pure form", "Its dielectric strength is 2 to 3 times that of air at atmospheric pressure",
  "It is electronegative — its molecules capture free electrons", "Its arc time constant is very small, so it interrupts current quickly",
  "Pure SF_{6} is ==non-toxic==, colourless, odourless and non-flammable (its arc by-products can be toxic).\n• Electronegative → rapid recovery of dielectric strength.\n• It is a strong greenhouse gas.")
Q("A three-phase circuit breaker is rated 1500 MVA, 33 kV. Its symmetrical breaking current is about",
  "26.2 kA", "45.5 kA", "15.2 kA", "1500 A",
  "Breaking capacity (MVA) = √3 × V × I → I = 1500/(√3 × 33) ≈ ==26.2 kA==.\n• Making current = 2.55 × symmetrical breaking current (peak).")
Q("Arcing grounds on overhead lines are prevented by connecting a suitable",
  "Inductor (Petersen coil) between neutral and earth", "Capacitor between neutral and earth", "Circuit breaker in each phase", "Resistor in series with each line",
  "A ==Petersen coil (arc suppression coil)== in the neutral supplies an inductive current that cancels the capacitive earth-fault current, so the arc extinguishes: X_{L} = X_{C}/3.")
Q("A Buchholz relay is used for the protection of",
  "Oil-immersed transformers against internal faults", "Alternators against loss of excitation", "Transmission lines against phase faults", "Induction motors against overload",
  "The Buchholz relay is a gas-actuated relay in the pipe between tank and conservator of ==oil-immersed transformers== (above ~500 kVA): it detects incipient and severe internal faults.")
Q("The bus admittance matrix (Y_{bus}) of a large power system is NOT",
  "A full (dense) matrix", "Symmetric (without phase shifters)", "A square matrix", "Diagonally dominant in general",
  "Each bus connects to only a few others, so most off-diagonal elements are zero → Y_{bus} is ==sparse, not full==.\n• Y_{ii} = sum of admittances at bus i; Y_{ij} = −y_{ij}.")
Q("The LEAST frequently occurring fault on a power system is",
  "Three-phase (symmetrical) fault", "Single line-to-ground fault", "Line-to-line fault", "Double line-to-ground fault",
  "Occurrence: LG ≈ 70–80 % (most common), LL ≈ 10–15 %, LLG ≈ 10 %, ==3-phase ≈ 2–5 % (least common, but most severe)==.")
Q("An overcurrent relay with a current setting of 50 % is connected through a CT of ratio 600 : 5. If the fault current is 3000 A, the plug-setting multiplier is",
  "10", "5", "25", "20",
  "Relay current = 3000 × 5/600 = 25 A. Pick-up = 0.5 × 5 = 2.5 A.\nPSM = 25/2.5 = ==10==.")
Q("A 20-bus power system has one slack bus and 4 voltage-controlled (PV) buses. The size of the Jacobian matrix in the Newton–Raphson load flow (polar form) is",
  "34 × 34", "38 × 38", "30 × 30", "36 × 36",
  "Unknowns: δ at all buses except slack = 19; |V| at PQ buses = 20 − 1 − 4 = 15.\nSize = 19 + 15 = ==34 × 34== (= 2(n − 1) − n_{PV}).")
Q("A 50 Hz, 200 MVA turbo-alternator has an inertia constant H = 5 MJ/MVA. The kinetic energy stored in its rotor at synchronous speed is",
  "1000 MJ", "40 MJ", "500 MJ", "200 MJ",
  "Stored energy = H × S = 5 × 200 = ==1000 MJ==.\n• Swing equation: M = GH/(πf).")
Q("A string of two identical suspension discs (capacitance C each) has a pin-to-earth (shunt) capacitance of C/3 at the junction. The string efficiency is",
  "87.5 %", "75 %", "66.7 %", "50 %",
  "m = C_{shunt}/C = 1/3. V_{2} = V_{1}(1 + m) = (4/3)V_{1}; V = V_{1} + V_{2} = (7/3)V_{1}.\nη = V/(n × V_{2}) = (7/3)/(2 × 4/3) = ==87.5 %==.\n• Improved by guard ring, longer cross-arm, capacitance grading.")
QF("Match the protective relay (List I) with the equipment it mainly protects (List II):\n(a) Buchholz relay  (b) Negative phase sequence relay  (c) Distance relay  (d) Translay relay\n1. Feeder  2. Transformer  3. Transmission line  4. Generator",
   ["(a) 2, (b) 4, (c) 3, (d) 1", "(a) 2, (b) 1, (c) 3, (d) 4", "(a) 4, (b) 2, (c) 1, (d) 3", "(a) 2, (b) 4, (c) 1, (d) 3"], 0,
   "Buchholz → transformer; negative sequence (unbalance) → generator rotor heating; distance (impedance/mho) → transmission line; Translay (pilot-wire) → feeder.\n==(a) 2, (b) 4, (c) 3, (d) 1==.")
Q("The insulation resistance of a 1 km length of cable is 500 MΩ. The insulation resistance of 2 km of the same cable is",
  "250 MΩ", "500 MΩ", "1000 MΩ", "125 MΩ",
  "The insulation resistance paths are in parallel along the length, so R_{ins} = (ρ/2πl) ln(R/r) ∝ 1/l → 500/2 = ==250 MΩ==.\n• Conductor resistance and capacitance are ∝ l.")
Q("In an HVDC transmission line there is",
  "Neither charging current nor skin effect", "Charging current but no skin effect", "Skin effect but no charging current", "Both charging current and skin effect",
  "With DC, f = 0 → no capacitive charging current (except at switching) and ==no skin effect== → full use of conductor area.\n• Also no Ferranti effect and no stability limit on line length.")
Q("For a line loaded with ice and wind, the resultant weight per metre and the vertical sag are respectively (w_{c} = conductor weight, w_{i} = ice, w_{w} = wind, s = slant sag, θ = angle of resultant)",
  "√[(w_{c} + w_{i})^{2} + w_{w}^{2}] and s cos θ", "√[(w_{c} + w_{w})^{2} + w_{i}^{2}] and s cos θ",
  "√[(w_{c} + w_{i})^{2} + w_{w}^{2}] and s sin θ", "(w_{c} + w_{i} + w_{w}) and s",
  "Ice adds to the vertical weight and wind acts horizontally: ==w = √[(w_{c} + w_{i})^{2} + w_{w}^{2}]==, tan θ = w_{w}/(w_{c} + w_{i}).\nSlant sag s = wl^{2}/(8T); vertical sag = ==s cos θ==.")
Q("A 200 MVA generator has an inertia constant of 5 MJ/MVA. Its inertia constant on a 100 MVA base is",
  "10 MJ/MVA", "2.5 MJ/MVA", "5 MJ/MVA", "20 MJ/MVA",
  "Stored energy is fixed: H_{new} = H_{old} × S_{old}/S_{new} = 5 × 200/100 = ==10 MJ/MVA==.")
Q("The per-unit impedance of an element is 0.3. If both the base kV and the base MVA are doubled, the new per-unit impedance is",
  "0.15", "0.3", "0.6", "0.075",
  "Z_{pu} ∝ MVA_{base}/kV_{base}^{2}. New = 0.3 × (2)/(2)^{2} = ==0.15==.")
Q("A generating station has a maximum demand of 40 MW, a load factor of 60 % and a plant capacity factor of 48 %. The reserve capacity of the plant is",
  "10 MW", "8 MW", "16 MW", "20 MW",
  "Average load = 0.6 × 40 = 24 MW. Plant capacity = 24/0.48 = 50 MW.\nReserve = 50 − 40 = ==10 MW==.")
Q("A 10 kVA, 11/0.4 kV single-phase transformer has a leakage reactance of 0.8 Ω referred to the LV side. Its per-unit leakage reactance is",
  "0.05 pu", "0.02 pu", "0.5 pu", "0.016 pu",
  "Z_{base,LV} = kV^{2}/MVA = 0.4^{2}/0.01 = 16 Ω.\nX_{pu} = 0.8/16 = ==0.05 pu== (same value from either side).")

# ============================================================ 10. Measurements & Instrumentation (Q161–180)
section("Measurements & Instrumentation")
Q("A 10-bit DAC has a full-scale output of 10.23 V. Its resolution is",
  "10 mV", "1 mV", "20 mV", "5 mV",
  "Resolution = V_{FS}/(2^{n} − 1) = 10.23/1023 = ==10 mV== per step.\n• Percentage resolution = 1/(2^{n} − 1) × 100 ≈ 0.1 %.")
Q("A dual-slope ADC integrates the unknown input for a fixed time of 100 ms. The de-integration with a reference of 5 V takes 40 ms. The unknown voltage is",
  "2 V", "12.5 V", "0.5 V", "8 V",
  "In a dual-slope ADC V_{x}T_{1} = V_{ref}T_{2} → V_{x} = 5 × 40/100 = ==2 V==.\n• Result is independent of R and C values; excellent noise rejection (T_{1} = multiple of mains period).")
Q("A typical LED used in a display needs about",
  "1.5–2 V and 10–20 mA", "25 V and 20 mA", "1.5 V and 500 mA", "25 V and 100 mA",
  "An LED drops about ==1.5–2 V (red ≈ 1.8 V) at 10–20 mA==; a series resistor limits the current.\n• LCDs consume much less power (μW) but need ambient light.")
Q("In an LVDT, a core of high-permeability nickel–iron (hydrogen-annealed) is used in order to",
  "Produce low harmonics and low null voltage", "Produce a high null voltage", "Reduce sensitivity", "Increase the noise",
  "High permeability, annealed nickel–iron gives a linear response with ==low harmonics and a low residual (null) voltage==.\n• LVDT: one primary, two secondaries in series opposition.")
Q("Which of the following is a primary sensing element that directly converts pressure into displacement?",
  "Bourdon tube", "LVDT", "Strain gauge", "Rotameter",
  "A ==Bourdon tube== (C-type, spiral, helical) straightens under pressure; the tip displacement is the measure.\n• LVDT and strain gauge are secondary (electrical) transducers; a rotameter measures flow.")
Q("In an LVDT, as the core moves from the null position, the two secondary voltages",
  "Change unequally — one increases and the other decreases", "Remain equal and independent of core position",
  "Both increase equally", "Are always in phase quadrature",
  "Moving the core couples more flux to one secondary and less to the other, so the voltages ==vary unequally==; their difference (series opposition) gives the output, whose phase shows the direction.")
Q("The threshold of an instrument is defined as",
  "The smallest input change from zero that gives a detectable output", "The largest input it can measure",
  "The smallest change in input that can be detected anywhere on the scale", "The drift in the zero reading",
  "Threshold = ==minimum input (starting from zero) needed to produce a detectable output==.\n• Resolution: smallest detectable change of input at any point on the scale.\n• Dead zone: range of input with no response.")
Q("The inductance of a moving-iron instrument is L = (8 + 4θ − θ^{2}) μH, θ being the deflection in radians. The spring constant is 4 × 10^{−6} Nm/rad. The deflection for a current of 2 A is",
  "1 rad (≈ 57.3°)", "2 rad (≈ 114.6°)", "0.5 rad (≈ 28.6°)", "1.5 rad (≈ 86°)",
  "Deflecting torque = ½I^{2} dL/dθ = ½ × 4 × (4 − 2θ) × 10^{−6}; controlling torque = Kθ = 4θ × 10^{−6}.\n2(4 − 2θ) = 4θ → 8 = 8θ → ==θ = 1 rad ≈ 57.3°==.")
Q("In a Wheatstone bridge at balance, the unknown resistance is R_{x} = R_{2}R_{3}/R_{1}, with R_{1} = 40 Ω, R_{2} = 60 Ω and R_{3} = 100 Ω. If R_{3} has a tolerance of ±10 %, the range of R_{x} is",
  "135 Ω to 165 Ω", "140 Ω to 160 Ω", "145 Ω to 155 Ω", "120 Ω to 180 Ω",
  "Nominal R_{x} = 60 × 100/40 = 150 Ω. A ±10 % error in R_{3} gives ±10 % in R_{x} → ==135 Ω to 165 Ω==.")
Q("A true-RMS meter responds to",
  "The square root of the mean of the squares of the instantaneous values", "The average of the instantaneous values",
  "The peak value of the waveform", "The instantaneous value only",
  "A true-RMS meter (thermal or electronic) measures ==√(mean of i^{2})== — correct for any waveform.\n• Average-responding meters are calibrated in rms only for sine waves (form factor 1.11).")
Q("The bridge best suited for measuring frequency (and widely used in audio oscillators) is the",
  "Wien bridge", "Schering bridge", "Kelvin double bridge", "Hay's bridge",
  "==Wien bridge==: f = 1/(2π√(R_{1}R_{2}C_{1}C_{2})).\n• Schering: capacitance and dielectric loss (tan δ).\n• Kelvin double bridge: low resistance; Hay's: high-Q inductance.")
Q("Find the resistance R and inductance L of the coil in the bridge shown at balance.",
  "200 Ω, 60 mH", "60 Ω, 200 mH", "1125 Ω, 60 mH", "200 Ω, 600 mH",
  "This is Maxwell's inductance–capacitance bridge. At balance:\nR = R_{2}R_{3}/R_{4} = 500 × 300/750 = 200 Ω; L = R_{2}R_{3}C_{4} = 500 × 300 × 0.4 × 10^{−6} = 0.06 H.\n==R = 200 Ω, L = 60 mH==.\n• Q = ωC_{4}R_{4}; suits medium-Q coils (1 < Q < 10).", fig="maxwell")
Q("The deflecting torque of a moving-iron instrument is given by",
  "½ I^{2} dL/dθ", "I dL/dθ", "½ L I^{2}", "BINA",
  "From energy considerations T_{d} = ==½ I^{2} dL/dθ== → T ∝ I^{2}, so MI meters read on AC and DC with a non-uniform (square-law) scale.\n• PMMC: T = BINA (uniform scale, DC only).")
Q("An energy meter reads 360 000 kWh in a month of 30 days and the maximum demand recorded is 1000 kW. The monthly load factor is",
  "0.5", "0.36", "0.6", "0.25",
  "Average load = 360 000/(30 × 24) = 500 kW.\nLoad factor = average/maximum = 500/1000 = ==0.5==.")
Q("Phantom (fictitious) loading is used in testing energy meters because",
  "It allows meters of large current rating to be tested with low power consumption", "It isolates the current and potential circuits of the meter",
  "It improves the accuracy of the meter", "It is used only for meters of very low current rating",
  "The pressure coil gets rated voltage and the current coil is fed from a separate low-voltage source → ==large-current meters can be tested without wasting power==.")
Q("A 1 mA meter has an internal resistance of 100 Ω. The shunt needed to extend its range to 5 mA is",
  "25 Ω", "20 Ω", "400 Ω", "50 Ω",
  "m = 5; R_{sh} = R_{m}/(m − 1) = 100/4 = ==25 Ω==.\n• Multiplier for a voltmeter: R_{se} = R_{m}(m − 1).")
Q("In a single-phase induction-type energy meter, the lag adjustment ensures that",
  "The pressure-coil flux lags the applied voltage by exactly 90°", "The current-coil flux lags the applied voltage by 90°",
  "The pressure-coil flux is in phase with the voltage", "The current-coil flux lags the current by 90°",
  "Correct registration needs the shunt (pressure-coil) flux to lag V by ==exactly 90°==; the lag (shading) band adjusts this.\n• Creep is prevented by holes drilled in the disc.")
Q("Three resistors of 100 Ω, 200 Ω and 300 Ω, each with ±1 % tolerance, are connected in series. The limiting error of the combination is",
  "±6 Ω", "±3 Ω", "±12 Ω", "±1 Ω",
  "In series the absolute errors add: ±(1 + 2 + 3) = ==±6 Ω== (±1 % of 600 Ω).")
QF("PMMC instruments have",
   ["Non-uniform scale", "High sensitivity", "Uniform scale", "Both high sensitivity and uniform scale"], 3,
   "PMMC: T = BINA ∝ I → ==uniform scale and high sensitivity==, low power, eddy-current damping; used only on DC.")
Q("A step input of 10 A is applied to an ammeter. The pointer swings to 10.3 A and finally settles at 10.05 A. The percentage error of the instrument is",
  "0.5 %", "3 %", "0.05 %", "2.5 %",
  "Static error is taken on the final steady reading: (10.05 − 10)/10 × 100 = ==0.5 %==.\n• Overshoot = (10.3 − 10.05)/10.05 ≈ 2.5 % (dynamic, not the error).")

# ============================================================ 11. Electric Circuits (Q181–200)
section("Electric Circuits")
Q("A star network has resistances R_{a} = 6 Ω, R_{b} = 6 Ω and R_{c} = 3 Ω. The equivalent delta resistances R_{ab}, R_{bc}, R_{ca} are",
  "24 Ω, 12 Ω, 12 Ω", "12 Ω, 24 Ω, 24 Ω", "15 Ω, 9 Ω, 9 Ω", "24 Ω, 6 Ω, 6 Ω",
  "R_{ab} = R_{a} + R_{b} + R_{a}R_{b}/R_{c} = 6 + 6 + 12 = 24 Ω.\nR_{bc} = 6 + 3 + 18/6 = 12 Ω; R_{ca} = 3 + 6 + 18/6 = 12 Ω → ==24, 12, 12 Ω==.")
Q("Which statement about a balanced star-connected three-phase system is INCORRECT?",
  "Line current is √3 times the phase current", "Line voltage is √3 times the phase voltage",
  "Line voltages lead the respective phase voltages by 30°", "The neutral current is zero",
  "In star, ==I_{L} = I_{ph}== (not √3 I_{ph}); V_{L} = √3 V_{ph} and leads by 30°.\n• In delta: V_{L} = V_{ph}, I_{L} = √3 I_{ph}, line current lags phase current by 30°.")
Q("The delta network shown is converted into its equivalent star. The resistances R_{1}, R_{2} and R_{3} (in ohms) are respectively",
  "4, 2 and 2", "2, 4 and 2", "2, 2 and 4", "4, 4 and 2",
  "Sum = 10 + 10 + 5 = 25 Ω.\nR_{1} (at a) = R_{ab}R_{ac}/25 = 100/25 = 4; R_{2} (at b) = R_{ab}R_{bc}/25 = 50/25 = 2; R_{3} (at c) = R_{ac}R_{bc}/25 = 2.\n==4, 2 and 2 Ω==.", fig="delta_wye")
Q("The Z-parameters of the T network shown are",
  "Z_{11} = 14 kΩ, Z_{12} = Z_{21} = 10 kΩ, Z_{22} = 16 kΩ", "Z_{11} = 16 kΩ, Z_{12} = Z_{21} = 10 kΩ, Z_{22} = 14 kΩ",
  "Z_{11} = 14 kΩ, Z_{12} = Z_{21} = 4 kΩ, Z_{22} = 16 kΩ", "Z_{11} = 4 kΩ, Z_{12} = Z_{21} = 10 kΩ, Z_{22} = 6 kΩ",
  "Z_{11} (port 2 open) = 4 + 10 = 14 kΩ; Z_{22} = 6 + 10 = 16 kΩ; Z_{12} = Z_{21} = shunt arm = 10 kΩ.\n==Z_{11} = 14, Z_{12} = Z_{21} = 10, Z_{22} = 16 kΩ== (reciprocal network).", fig="tnet")
Q("The h-parameters h_{12} and h_{22} are obtained by",
  "Opening the input terminals", "Shorting the output terminals", "Shorting the input terminals", "Opening the output terminals",
  "h_{12} = V_{1}/V_{2} and h_{22} = I_{2}/V_{2} with ==I_{1} = 0 (input open)==.\n• h_{11} and h_{21} are found with the output shorted (V_{2} = 0).")
Q("For a reciprocal two-port network described by ABCD (transmission) parameters,",
  "AD − BC = 1", "A = D", "B = C", "AD + BC = 1",
  "Reciprocity: ==AD − BC = 1== (z_{12} = z_{21}, y_{12} = y_{21}, h_{12} = −h_{21}).\n• Symmetry: A = D (z_{11} = z_{22}).")
Q("In the circuit shown, the capacitor is initially uncharged and the switch closes at t = 0. The voltage across R at t = 0 and at t = 2 s is",
  "200 V and 73.6 V", "0 V and 126.4 V", "200 V and 126.4 V", "0 V and 73.6 V",
  "τ = RC = 10^{6} × 2 × 10^{−6} = 2 s. At t = 0 the capacitor acts as a short, so v_{R} = 200 V; v_{R} = 200e^{−t/τ}.\nAt t = 2 s (one τ): 200 × 0.368 = 73.6 V → ==200 V and 73.6 V==.\n• v_{C} = 200(1 − e^{−t/2}) = 126.4 V at t = 2 s.", fig="rc")
Q("The time constant of a series RC circuit with R = 10 kΩ and C = 100 μF is",
  "1 s", "0.1 s", "10 s", "1 ms",
  "τ = RC = 10^{4} × 10^{−4} = ==1 s==.\n• Series RL: τ = L/R.\n• After 5τ the transient is practically over (99.3 %).")
Q("A series RC circuit with R = 5 Ω and C = 0.04 F is connected to a 50 V DC source at t = 0 (capacitor uncharged). The voltage across the resistor is",
  "50e^{−5t} V", "50(1 − e^{−5t}) V", "50e^{−0.2t} V", "50(1 − e^{−0.2t}) V",
  "τ = RC = 0.2 s → 1/τ = 5. Current i = (V/R)e^{−t/τ}, so v_{R} = ==50e^{−5t} V== (and v_{C} = 50(1 − e^{−5t})).")
Q("Which statement is INCORRECT for a parallel (tank) RLC circuit at resonance?",
  "The current drawn from the source is maximum", "The impedance is maximum (purely resistive)",
  "The supply current is in phase with the voltage", "The circulating current in L and C can be much larger than the supply current",
  "At parallel resonance the admittance is minimum → impedance maximum → ==supply current is MINIMUM==, not maximum (rejector circuit).\n• Series resonance: impedance minimum, current maximum (acceptor circuit).")
Q("In a balanced three-phase system, the source and load neutrals may be joined by a zero-impedance wire in the per-phase equivalent circuit, even if the actual neutral has impedance, because in a balanced circuit the neutral",
  "Carries no current", "Carries the maximum current", "Carries the minimum non-zero current", "Carries three times the phase current",
  "For balanced currents I_{a} + I_{b} + I_{c} = 0, so the ==neutral carries no current== and there is no voltage across any neutral impedance.")
Q("For the series RLC circuit shown, the quality factor Q is",
  "10", "100", "1", "31.6",
  "Q = (1/R)√(L/C) = (1/10)√(0.1/10^{−5}) = (1/10) × 100 = ==10==.\n• ω_{0} = 1/√(LC) = 1000 rad/s; bandwidth = R/L = 100 rad/s; Q = ω_{0}/BW = 10.", fig="rlc")
Q("In a series RLC circuit operating ABOVE its resonant frequency, the current",
  "Lags the supply voltage", "Leads the supply voltage", "Is in phase with the supply voltage", "Is zero",
  "Above resonance X_{L} > X_{C} → circuit is inductive → ==current lags==.\n• Below resonance: capacitive, current leads.")
Q("A series RLC circuit resonates at f_{0}. If L is doubled and C is halved, the new resonant frequency is",
  "f_{0}", "2f_{0}", "f_{0}/2", "f_{0}/√2",
  "f_{0} = 1/(2π√(LC)); the product LC = 2L × C/2 = LC is unchanged → ==f_{0}==.\n• Doubling both L and C → f_{0}/2.")
Q("Three resistors of 6 Ω each are connected in parallel. The effective resistance is",
  "2 Ω", "18 Ω", "3 Ω", "6 Ω",
  "n equal resistors in parallel: R/n = 6/3 = ==2 Ω==.\n• In series: nR = 18 Ω.")
Q("The Norton current I_{N} flowing from terminal A to terminal B (terminals shorted) in the circuit shown is",
  "−3 A", "3 A", "−5 A", "5 A",
  "With A–B shorted, the 2 Ω carries no current. The 3 V/3 Ω branch drives 3/3 = 1 A up into the top node; the 4 A source takes 4 A down from it.\nI_{N} (A → B) = 1 − 4 = ==−3 A== (i.e. 3 A from B to A).", fig="norton")
Q("Find the current flowing through the middle 6 Ω resistor in the network shown.",
  "5 A", "7.5 A", "2.5 A", "10 A",
  "Right side: 8 + 4 = 12 Ω in parallel with the middle 6 Ω = 4 Ω; plus 2 Ω = 6 Ω.\nThis 6 Ω is in parallel with the first 6 Ω, so the 15 A splits equally: 7.5 A into the 2 Ω.\nAt the middle node: I_{6Ω} = 7.5 × 12/(6 + 12) = ==5 A== (2.5 A goes through 8 Ω and 4 Ω).", fig="ladder")
Q("Using the superposition theorem, find the current i in the circuit shown.",
  "9 A", "6 A", "3 A", "12 A",
  "Dependent sources stay in the circuit for each step.\n12 V alone (3 A open): V_{x} = i_{1}; KVL 12 − 4i_{1} + 3V_{x} = V_{x} → 12 − 4i_{1} + 3i_{1} = i_{1} → i_{1} = 6 A.\n3 A alone (12 V shorted): V_{x} = i_{2} + 3 and −4i_{2} + 3V_{x} = V_{x} → 2V_{x} = 4i_{2} → i_{2} + 3 = 2i_{2} → i_{2} = 3 A.\ni = 6 + 3 = ==9 A==.", fig="superpos")
Q("In the circuit shown, the current through the 2 Ω resistor is",
  "4 A", "8 A", "2 A", "5 A",
  "Millman: V_{AB} = (12/4 + 20/4)/(1/4 + 1/4 + 1/2) = 8/1 = 8 V.\nI = 8/2 = ==4 A==.\n• Or Norton: I_{N} = 3 + 5 = 8 A, R_{N} = 2 Ω → current divides equally with the 2 Ω load.", fig="millman")
Q("The superposition theorem cannot be used directly to calculate",
  "Power dissipated in an element", "Voltage across an element", "Current through an element", "Response of a linear bilateral network",
  "Power is proportional to I^{2} (non-linear), so powers due to individual sources cannot be added → ==not applicable to power==.\n• It applies only to linear networks (voltages and currents).")
# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figs06", os.path.join(_here, "figs-full-mock-06.py"))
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
  "id": "tnpsc-ae-full-mock-06", "exam": "TNPSC AE",
  "title": "Full Mock Test 6",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "This test series is designed strictly as per the TNPSC AE (Electrical) exam syllabus, to give you the actual exam experience.",
    "200 questions · 300 marks · 3 hours. Each question carries 1½ marks. There is no negative marking.",
    "Each question has options (A) to (D) and (E) Answer not known.",
    "Keep calm and be patient. Read each question carefully, understand it, and then give your answer. All the best!"
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Full Mock Test 6 – modelled on a TNPSC AE (EEE) paper: same areas and kinds of diagrams, new numbers.\n"
       "// Generated by tools/gen-tnpsc-ae-full-mock-06.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-full-mock-06\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
