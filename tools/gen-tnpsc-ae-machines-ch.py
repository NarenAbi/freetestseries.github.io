# Generates the four Electrical Machines chapter-wise tests (Level 1):
#   data/tnpsc-ae-machines-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit V — Electrical Machines.
# New questions in the exam's style (figure-based numericals + short theory), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-machines-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))


# ============================================================ Chapter 1
chapter(1, "DC Machines",
        "DC machine construction and windings, EMF and torque equations, armature reaction and commutation, "
        "generator characteristics and voltage build-up, DC motors, starting, speed control, braking, testing, losses and efficiency")

Q("The long-shunt compound generator shown delivers 95 A at 250 V. Neglecting brush drop, the generated EMF is",
  "265 V", "264.5 V", "259.5 V", "275 V",
  "Long shunt: the shunt field is connected across the terminals.\n"
  "I_{sh} = 250 / 50 = 5 A, so armature current I_{a} = 95 + 5 = 100 A.\n"
  "The armature current also flows through the series field.\n"
  "E_{g} = V + I_{a}(R_{a} + R_{se}) = 250 + 100 × 0.15 = ==265 V==.\n"
  "Tip: In long shunt, I_{a} flows through R_{se}; in short shunt, only I_{L} flows through R_{se}.\n"
  "• Generator: E_{g} = V + I_{a}R_{a} (+ series drop)\n• Long shunt: I_{se} = I_{a}; short shunt: I_{se} = I_{L}", fig="dc_lsc")

Q("The open-circuit characteristic of a DC shunt generator at rated speed is shown. If the total field-circuit resistance is 60 Ω, the no-load voltage to which the generator builds up is",
  "240 V", "255 V", "210 V", "300 V",
  "The generator builds up to the point where the OCC cuts the field-resistance line.\n"
  "Field line: E = 60 × I_{f}. At I_{f} = 4 A the line gives 240 V, and the OCC also gives 240 V.\n"
  "So the voltage builds up to ==240 V==.\n"
  "Tip: A steeper field line (higher R_{f}) cuts the OCC lower. At the critical resistance the line is tangent to the OCC and the voltage fails to build up.\n"
  "• Build-up stops where the OCC meets the R_{f} line\n• Critical resistance = slope of the OCC's initial straight part", fig="dc_occ")

Q("The 230 V shunt motor shown runs at 1000 rpm, taking an armature current of 50 A with the external resistance R short-circuited. Assuming constant load torque and constant flux, the value of R needed to reduce the speed to 800 rpm is",
  "0.86 Ω", "1.16 Ω", "0.64 Ω", "1.0 Ω",
  "Constant torque and constant flux → I_{a} stays 50 A.\n"
  "E_{b1} = 230 − 50 × 0.3 = 215 V. Speed ∝ E_{b}, so E_{b2} = 215 × 800 / 1000 = 172 V.\n"
  "230 − 50(0.3 + R) = 172 → 0.3 + R = 1.16 → R = ==0.86 Ω==.\n"
  "Tip: Armature-resistance control only lowers speed below normal, and it wastes power in R.\n"
  "• N ∝ E_{b} / Φ\n• Armature rheostat control: speed below rated, poor efficiency", fig="dc_rheo")

Q("The speed–torque characteristic of a separately excited DC motor is shown. Its speed when the load torque is 60 N·m is",
  "1350 rpm", "1300 rpm", "1400 rpm", "1250 rpm",
  "The characteristic is a straight line. Slope = (1500 − 1400) / 40 = 2.5 rpm per N·m.\n"
  "At 60 N·m: N = 1500 − 2.5 × 60 = ==1350 rpm==.\n"
  "• Separately excited / shunt motor: nearly constant speed, a slightly drooping straight line\n• Speed drop is due to I_{a}R_{a}", fig="dc_nt")

Q("The external characteristics of four DC generators are shown. Which curve belongs to a DC series generator?",
  "Curve D", "Curve A", "Curve B", "Curve C",
  "A series generator has no voltage at no load (only residual). As load current rises, the field current (= load current) rises, so the voltage rises.\n"
  "So the curve starting near zero and rising is ==Curve D==.\n"
  "Curve A = over-compound (rising), B = level (flat) compound, C = shunt (falling).\n"
  "• Series generator: rising characteristic, used as a booster\n• Shunt generator: voltage falls with load", fig="dc_ext")

Q("The power flow of a DC motor is shown. Its efficiency is",
  "90.9 %", "94.5 %", "96.4 %", "89.1 %",
  "Input = 220 × 50 = 11 000 W. Total losses = 600 + 400 = 1000 W.\n"
  "Output = 11 000 − 1000 = 10 000 W.\n"
  "η = 10 000 / 11 000 = ==90.9 %==.\n"
  "• η = output / input = (input − losses) / input\n• Losses: copper (variable), iron + friction (constant)", fig="dc_flow")

Q("For the shunt motor shown, the mechanical power developed in the armature is",
  "11.0 kW", "11.96 kW", "11.5 kW", "10.5 kW",
  "I_{sh} = 230 / 115 = 2 A, so I_{a} = 52 − 2 = 50 A.\n"
  "E_{b} = 230 − 50 × 0.2 = 220 V.\n"
  "Power developed = E_{b} I_{a} = 220 × 50 = ==11.0 kW== (the shaft output is this minus iron and friction losses).\n"
  "• Gross mechanical power = E_{b}I_{a}\n• Motor: E_{b} = V − I_{a}R_{a}", fig="dc_shm")

Q("In a brake test on a DC motor running at 1200 rpm, the spring-balance readings are as shown. The output of the motor is about",
  "4.93 kW", "2.47 kW", "7.40 kW", "3.95 kW",
  "Net force = (25 − 5) × 9.81 = 196.2 N. Torque = 196.2 × 0.2 = 39.24 N·m.\n"
  "ω = 2π × 1200 / 60 = 125.7 rad/s.\n"
  "Output = Tω = 39.24 × 125.7 = ==4.93 kW==.\n"
  "Tip: The brake test is a direct test — suitable only for small motors, because the whole output is wasted as heat.\n"
  "• T = (S_{1} − S_{2}) × 9.81 × r\n• P = 2πNT / 60", fig="dc_brake")

Q("The series motor shown runs at 800 rpm taking 40 A. Assuming flux proportional to current, its speed when the current falls to 20 A is",
  "1680 rpm", "1600 rpm", "840 rpm", "1760 rpm",
  "E_{b1} = 220 − 40 × 0.5 = 200 V; E_{b2} = 220 − 20 × 0.5 = 210 V.\n"
  "N ∝ E_{b} / Φ and Φ ∝ I: N_{2} = 800 × (210 / 200) × (40 / 20) = ==1680 rpm==.\n"
  "Tip: A series motor races at light load — never start it without load or drive it by belt.\n"
  "• Series motor: N ∝ E_{b} / I (unsaturated)\n• T ∝ I² before saturation", fig="dc_ser")

Q("A DC motor develops an armature (gross) torque of 100 N·m at 1000 rpm. Its iron and friction losses are 1.05 kW. The useful shaft torque is about",
  "90 N·m", "100 N·m", "89.5 N·m", "110 N·m",
  "ω = 2π × 1000/60 = 104.7 rad/s. Lost torque = 1050 / 104.7 = 10.0 N·m.\n"
  "Shaft torque = 100 − 10 = ==90 N·m== (shaft output = 90 × 104.7 ≈ 9.42 kW).\n"
  "• T_{sh} = T_{a} − (rotational losses)/ω\n• T_{a} = 9.55 E_{b}I_{a}/N")

Q("A 6-pole wave-wound DC generator has 300 armature conductors and a flux of 0.04 Wb per pole. Its generated EMF at 1000 rpm is",
  "600 V", "200 V", "1200 V", "300 V",
  "E = PΦZN / (60A), with A = 2 for wave winding.\n"
  "E = 6 × 0.04 × 300 × 1000 / (60 × 2) = ==600 V==.\n"
  "• Lap: A = P; Wave: A = 2\n• E = PΦZN / 60A")

Q("A 6-pole lap-wound DC generator delivers 300 A at 200 V. If the armature is reconnected as wave winding (same speed, flux and conductors), it will deliver",
  "600 V, 100 A", "200 V, 300 A", "600 V, 300 A", "66.7 V, 900 A",
  "Lap: A = 6 parallel paths; wave: A = 2.\n"
  "E ∝ 1/A → voltage rises 3 times to 600 V. Each path carries 300/6 = 50 A, so wave current = 2 × 50 = 100 A.\n"
  "Answer: ==600 V, 100 A== (power is unchanged).\n"
  "• Lap winding: high current, low voltage\n• Wave winding: high voltage, low current")

Q("A 220 V DC shunt motor (R_{a} = 0.2 Ω) runs at 900 rpm taking an armature current of 60 A. The field flux is reduced by 25 % while the load torque stays constant. The new speed is about",
  "1177 rpm", "1200 rpm", "1109 rpm", "1248 rpm",
  "Constant torque: ΦI_{a} = constant → I_{a2} = 60 / 0.75 = 80 A.\n"
  "E_{b1} = 220 − 60 × 0.2 = 208 V; E_{b2} = 220 − 80 × 0.2 = 204 V.\n"
  "N_{2} = 900 × (204 / 208) × (1 / 0.75) = ==1177 rpm==.\n"
  "Tip: Weakening the field raises speed but also raises armature current at the same torque.\n"
  "• N ∝ E_{b}/Φ; T ∝ ΦI_{a}")

QF("In a DC generator, the polarity of each interpole is the same as that of",
   ["The main pole just ahead of it in the direction of rotation", "The main pole just behind it",
    "The nearest south pole always", "The armature conductor under it"], 0,
   "Interpoles must induce an EMF that opposes the reactance voltage. In a generator the interpole has the ==polarity of the next main pole ahead (in the direction of rotation)==.\n"
   "In a motor it has the polarity of the main pole just behind.\n"
   "• Interpole winding is in series with the armature")

QF("The main purpose of a compensating winding in a DC machine is to",
   ["Neutralise the cross-magnetising armature reaction under the pole faces",
    "Improve commutation in the interpolar zone only", "Increase the field flux at no load", "Reduce eddy-current loss in the poles"], 0,
   "The compensating winding sits in slots on the pole faces and carries armature current in the opposite direction.\n"
   "It ==neutralises armature reaction under the pole faces==, preventing flashover in large or heavily loaded machines.\n"
   "• Compensating winding: in pole faces, in series with armature\n• Interpoles: between main poles, help commutation")

QF("Resistance commutation in DC machines is obtained mainly by using",
   ["Carbon brushes", "Copper brushes", "Interpoles", "Compensating winding"], 0,
   "==Carbon brushes== have high contact resistance, which forces the current in the coil under commutation to reverse in time.\n"
   "Interpoles give EMF (voltage) commutation.\n"
   "• Reactance voltage delays commutation and causes sparking\n• Remedies: resistance commutation and EMF commutation")

QF("Field's test is used to find the efficiency of",
   ["Two identical DC series motors", "A single DC shunt motor", "Two identical DC shunt machines", "A DC compound generator on no load"], 0,
   "Series motors cannot run on no load, so Swinburne's test is not possible.\n"
   "In ==Field's test, two identical series machines== are mechanically coupled with their fields in series, so field losses are equal and can be separated.\n"
   "• Swinburne's: no-load test for shunt machines\n• Hopkinson's: back-to-back test for two shunt machines")

QF("The retardation (running-down) test on a DC machine is used to find",
   ["The stray (iron + friction) losses", "The armature resistance", "The field resistance", "The brush contact drop"], 0,
   "The machine is run above normal speed and allowed to slow down. The rate of fall of speed gives the ==stray (rotational) losses==, and also the moment of inertia.\n"
   "• Stray losses = iron + friction + windage")

QF("In a 4-point starter, the no-volt release coil is connected",
   ["Across the supply through a protective resistance", "In series with the shunt field",
    "In series with the armature", "Across the armature only"], 0,
   "In a 3-point starter the no-volt coil is in series with the field, so field weakening for speed control may release the arm.\n"
   "In a 4-point starter it is ==connected across the supply through a resistance==, so field changes do not affect it.\n"
   "• 4-point starter suits motors with field speed control")

Q("A 230 V DC shunt motor has armature resistance 0.25 Ω and full-load armature current 40 A. The starting resistance needed to limit the starting current to 1.5 times full load is about",
  "3.58 Ω", "3.83 Ω", "5.50 Ω", "2.25 Ω",
  "Starting current = 1.5 × 40 = 60 A. At start E_{b} = 0.\n"
  "Total resistance = 230 / 60 = 3.833 Ω.\n"
  "R_{start} = 3.833 − 0.25 = ==3.58 Ω==.\n"
  "• At start E_{b} = 0, so I_{st} = V / (R_{a} + R_{st})")

QF("A diverter connected across the series field of a DC series motor",
   ["Increases the speed", "Decreases the speed", "Reverses the direction of rotation", "Reduces the armature current to zero"], 0,
   "The diverter takes part of the current away from the series field, so flux falls.\n"
   "N ∝ 1/Φ, so the speed ==increases==.\n"
   "• Field diverter → speed above normal\n• Armature diverter → speed below normal")

Q("A DC generator has constant losses of 1 kW. Its armature copper loss is 1.6 kW at the full-load current of 100 A. The armature current at which efficiency is maximum is about",
  "79 A", "62.5 A", "100 A", "50 A",
  "Maximum efficiency when variable (copper) loss = constant loss.\n"
  "I²R_{a} = 1000 W and 100²R_{a} = 1600 W → I = 100 × √(1000 / 1600) = ==79 A==.\n"
  "• η_{max} when copper loss = constant loss")

Q("The armature of an 8-pole DC machine runs at 900 rpm. The frequency of magnetic reversals in the armature core is",
  "60 Hz", "120 Hz", "30 Hz", "15 Hz",
  "f = PN / 120 = 8 × 900 / 120 = ==60 Hz==.\n"
  "Hysteresis loss ∝ f and eddy-current loss ∝ f², so iron loss in the armature depends on this frequency.\n"
  "• Iron losses in a DC machine occur in the rotating armature core")

Q("A DC shunt generator has a terminal voltage of 250 V on no load and 230 V on full load. Its voltage regulation is",
  "8.70 %", "8.00 %", "9.10 %", "7.36 %",
  "Regulation = (V_{NL} − V_{FL}) / V_{FL} = (250 − 230) / 230 = ==8.70 %==.\n"
  "• Regulation is referred to the full-load voltage")

Q("The critical field resistance of a DC shunt generator is 200 Ω at 1000 rpm. If its field resistance is 160 Ω, the critical speed is",
  "800 rpm", "1250 rpm", "640 rpm", "1000 rpm",
  "Critical resistance is proportional to speed (the OCC scales with speed).\n"
  "Critical speed = 1000 × 160 / 200 = ==800 rpm==. Below this speed the machine will not build up.\n"
  "• R_{crit} ∝ N\n• Build-up needs speed above critical speed")

QF("A cumulatively compounded DC motor is most suitable for",
   ["Presses and shears, where heavy loads come suddenly", "Constant-speed drives like lathes only",
    "Electric traction at very high starting torque only", "Loads where the speed must rise with load"], 0,
   "A cumulative compound motor has good starting torque (series field) and does not race at no load (shunt field).\n"
   "Used with a flywheel for ==presses, shears, rolling mills== with sudden heavy loads.\n"
   "• Shunt: constant speed; Series: high starting torque; Cumulative compound: both")

QF("In dynamic (rheostatic) braking of a DC shunt motor,",
   ["The armature is disconnected from supply and connected across a resistor, with the field kept excited",
    "The armature connections are reversed while running", "The motor feeds energy back to the supply",
    "The field winding is disconnected"], 0,
   "The running machine works as a generator: ==armature across a braking resistor, field still excited==. Kinetic energy is wasted as heat.\n"
   "Plugging = reversing armature connections; regenerative braking returns energy to the supply.\n"
   "• Braking torque falls as speed falls in dynamic braking")

QF("In a simplex lap winding, the back pitch Y_{B} and front pitch Y_{F} are related by",
   ["Y_{B} − Y_{F} = ±2", "Y_{B} + Y_{F} = 2", "Y_{B} = Y_{F}", "Y_{B} − Y_{F} = ±1"], 0,
   "In a simplex lap winding the coil returns to the next commutator segment, so ==Y_{B} and Y_{F} differ by 2== (progressive if Y_{B} > Y_{F}).\n"
   "In wave winding they are added: Y_{A} = (Y_{B} + Y_{F})/2.\n"
   "• Both pitches must be odd")

Q("A 4-pole wave winding has 49 commutator segments. The commutator pitch is",
  "24 or 25", "12 or 13", "49", "48 or 50",
  "For wave winding, Y_{C} = (C ± 1) / (P/2) = (49 ± 1) / 2 = ==24 or 25==.\n"
  "• Wave winding needs (C ± 1) divisible by pole pairs")

Q("A 4-pole lap-wound DC motor has 480 conductors and a flux of 25 mWb per pole. The torque developed when the armature current is 60 A is about",
  "114.6 N·m", "458.4 N·m", "57.3 N·m", "229.2 N·m",
  "T = PΦZI_{a} / (2πA), with A = P = 4 for lap winding.\n"
  "T = 4 × 0.025 × 480 × 60 / (2π × 4) = 2880 / 25.13 = ==114.6 N·m==.\n"
  "• T = 0.159 PΦZI_{a} / A\n• T ∝ ΦI_{a}")


# ============================================================ Chapter 2
chapter(2, "Transformers",
        "transformer construction and EMF equation, equivalent circuit and phasors, open- and short-circuit tests, losses, efficiency, "
        "all-day efficiency, voltage regulation, parallel operation, three-phase connections and vector groups, and the auto-transformer")

Q("For the equivalent circuit shown (referred to the secondary), the secondary no-load voltage required so that the terminal voltage is 230 V on the given load is about",
  "240.4 V", "242.0 V", "233.2 V", "246.0 V",
  "Approximate drop = I(R cos φ + X sin φ) = 200 (0.02 × 0.8 + 0.06 × 0.6) = 200 × 0.052 = 10.4 V.\n"
  "E_{2} ≈ 230 + 10.4 = ==240.4 V== (regulation ≈ 4.5 %).\n"
  "• Lagging pf: drop = I(R cos φ + X sin φ)\n• Leading pf: drop = I(R cos φ − X sin φ)", fig="tr_eq")

Q("Using the test results shown, the full-load efficiency of the transformer at 0.8 pf lagging is",
  "96.15 %", "96.90 %", "97.56 %", "95.24 %",
  "Core loss (OC test) = 60 W. Rated HV current = 5000 / 500 = 10 A, so the SC test is at full load: copper loss = 100 W.\n"
  "Output = 5 × 0.8 = 4 kW. η = 4000 / (4000 + 60 + 100) = ==96.15 %==.\n"
  "• OC test → core (iron) loss\n• SC test at rated current → full-load copper loss", fig="tr_tests")

Q("From the short-circuit test shown, the equivalent leakage reactance referred to the HV side is",
  "1.732 Ω", "2.0 Ω", "1.0 Ω", "0.433 Ω",
  "Z_{eq} = 20 / 10 = 2 Ω; R_{eq} = 100 / 10² = 1 Ω.\n"
  "X_{eq} = √(2² − 1²) = ==1.732 Ω== (referred to LV it is 1.732 / 4 = 0.433 Ω).\n"
  "• Z = V_{sc}/I_{sc}, R = P_{sc}/I_{sc}², X = √(Z² − R²)", fig="tr_tests")

Q("For the transformer whose test results are shown, maximum efficiency occurs at a load of about",
  "3.87 kVA", "3.0 kVA", "4.47 kVA", "2.5 kVA",
  "Maximum efficiency when copper loss = core loss: x = √(60 / 100) = 0.775.\n"
  "Load = 0.775 × 5 kVA = ==3.87 kVA==.\n"
  "• x = √(P_{i} / P_{cu,FL})", fig="tr_tests")

Q("A 100 kVA distribution transformer has a core loss of 0.8 kW and a full-load copper loss of 1.25 kW. Its daily load cycle is shown. The all-day efficiency is about",
  "97.36 %", "97.91 %", "98.67 %", "96.12 %",
  "Output energy = 100 × 6 + 50 × 10 = 1100 kWh.\n"
  "Core loss for 24 h = 0.8 × 24 = 19.2 kWh.\n"
  "Copper loss = 1.25 × 6 + 1.25 × (0.5)² × 10 = 7.5 + 3.125 = 10.625 kWh.\n"
  "η_{all-day} = 1100 / (1100 + 29.825) = ==97.36 %==.\n"
  "Tip: The core is energised all 24 hours, even at no load — that's why distribution transformers are designed for low core loss.\n"
  "• All-day η = output kWh / input kWh over 24 h", fig="tr_allday")

Q("Two single-phase transformers with the no-load EMFs and impedances shown are connected in parallel. The circulating current at no load is about",
  "12.1 A", "24.3 A", "25.0 A", "6.1 A",
  "|Z| = √(0.05² + 0.2²) = 0.206 Ω for each.\n"
  "I_{c} = (E_{A} − E_{B}) / (Z_{A} + Z_{B}) = 5 / 0.412 = ==12.1 A==.\n"
  "Tip: Even a small difference in voltage ratio gives a large circulating current — so ratios must be equal.\n"
  "• Circulating current loads the windings even at no load", fig="tr_par")

QF("The phasor diagram shows a loaded transformer secondary, with V_{2} larger than E_{2}. The load power factor and the regulation are",
   ["Leading pf, negative regulation", "Lagging pf, positive regulation",
    "Unity pf, zero regulation", "Lagging pf, negative regulation"], 0,
   "I_{2} leads V_{2}, so the load has a ==leading power factor==.\n"
   "With a leading load, the terminal voltage can rise above the no-load value, so the regulation is ==negative==.\n"
   "• Regulation is zero when cos φ = X/Z (leading)", fig="tr_phasor")

QF("The no-load current of a transformer is peaky (non-sinusoidal) as shown, although the flux is sinusoidal. The reason, and the main harmonic present, is",
   ["Non-linear B–H curve (saturation); third harmonic", "Eddy currents; second harmonic",
    "Leakage reactance; fifth harmonic", "Winding resistance; no harmonics"], 0,
   "To produce sinusoidal flux in a core with a ==non-linear B–H curve==, the magnetising current must be peaky.\n"
   "It contains mainly the ==third harmonic==.\n"
   "• Star–star without neutral: third harmonics distort the phase voltages", fig="tr_inrush")

Q("For the 5 MVA, 33 kV / 11 kV star–delta transformer shown, the current in each phase of the LV (delta) winding at full load is about",
  "151.5 A", "262.4 A", "87.5 A", "50.5 A",
  "Line current on LV = 5 × 10⁶ / (√3 × 11 000) = 262.4 A.\n"
  "In delta, phase current = line current / √3 = ==151.5 A== (= 5 × 10⁶ / (3 × 11 000)).\n"
  "• Delta: I_{ph} = I_{L} / √3, V_{ph} = V_{L}\n• Star: I_{ph} = I_{L}, V_{ph} = V_{L} / √3", fig="tr_yd")

Q("For the star–delta transformer shown, the ratio of HV phase turns to LV phase turns is",
  "1.732 : 1", "3 : 1", "1 : 1", "5.196 : 1",
  "HV phase voltage = 33 / √3 = 19.05 kV. LV phase voltage = 11 kV (delta).\n"
  "Turns ratio per phase = 19.05 / 11 = ==1.732 : 1== (line-voltage ratio is 3 : 1).\n"
  "• Turns ratio = ratio of PHASE voltages", fig="tr_yd")

Q("A 50 Hz single-phase transformer has a net core area of 150 cm² and a maximum flux density of 1.2 T. The number of primary turns for a 3300 V supply is about",
  "826", "413", "1652", "584",
  "E = 4.44 f N B_{m} A → N = 3300 / (4.44 × 50 × 1.2 × 0.015) = 3300 / 3.996 = ==826==.\n"
  "• E = 4.44 f N Φ_{m}\n• Φ_{m} = B_{m} × A")

QF("A transformer designed for 60 Hz is operated on 50 Hz at the same voltage. Then",
   ["Core flux rises by 20 % and core loss increases", "Core flux falls and core loss decreases",
    "Flux is unchanged and only copper loss changes", "Leakage reactance rises by 20 %"], 0,
   "Φ_{m} ∝ V/f. With V the same and f lower, flux rises by 60/50 = 1.2, i.e. ==20 % more flux==.\n"
   "Higher flux density means more core loss and magnetising current (leakage reactance actually falls).\n"
   "• Keep V/f constant to keep flux constant")

Q("With maximum flux density constant, the core loss of a transformer is 100 W at 25 Hz and 300 W at 50 Hz. The eddy-current loss at 50 Hz is",
  "200 W", "100 W", "150 W", "50 W",
  "P_{c} = Af + Bf². 25A + 625B = 100 and 50A + 2500B = 300.\n"
  "Double the first: 50A + 1250B = 200. Subtract: 1250B = 100 → B = 0.08.\n"
  "Eddy loss at 50 Hz = 0.08 × 2500 = ==200 W== (hysteresis = 100 W).\n"
  "• Hysteresis ∝ f; eddy ∝ f² (at constant B_{m})")

QF("Silicon is added to the steel used for transformer cores mainly to",
   ["Reduce hysteresis loss and raise resistivity", "Increase the flux density at saturation",
    "Increase the mechanical strength only", "Reduce copper loss"], 0,
   "Silicon steel (about 3–4 % Si) has a narrow hysteresis loop and higher resistivity.\n"
   "So it ==reduces hysteresis loss and eddy loss==. Laminations reduce eddy loss further.\n"
   "• Hysteresis loss → silicon steel, CRGO\n• Eddy loss → thin laminations")

QF("During the short-circuit test on a transformer, the iron loss is negligible because",
   ["The applied voltage, and hence the flux, is very small", "The secondary is open",
    "The current is very small", "The frequency is reduced"], 0,
   "Only 5–10 % of rated voltage is needed to circulate rated current, so ==flux is very small== and iron loss ∝ B² is negligible.\n"
   "So the wattmeter reads the full-load copper loss.\n"
   "• SC test: LV shorted, done on HV side")

QF("The polarity test on a single-phase transformer is carried out to",
   ["Know the relative polarity of terminals before parallel or three-phase connection", "Find the core loss",
    "Find the turns ratio exactly", "Check the insulation strength"], 0,
   "Wrong polarity in parallel operation puts a dead short across the windings.\n"
   "The polarity test tells the ==relative polarity (additive/subtractive) of the terminals==.\n"
   "• Same polarity is an essential condition for parallel operation")

QF("For parallel operation of two three-phase transformers, a condition that is ESSENTIAL (not merely desirable) is the same",
   ["Phase displacement (vector group)", "kVA rating", "Percentage impedance", "X/R ratio"], 0,
   "Different phase shifts (e.g. Yd1 with Yd11) give a large circulating current — so the same ==phase displacement== is essential, together with correct phase sequence and polarity.\n"
   "Equal kVA, impedance and X/R ratio are only desirable for proper load sharing.\n"
   "• Yd1 and Yd11 cannot be paralleled")

Q("Two 500 kVA transformers with percentage impedances of 4 % and 5 % (same X/R ratio) share a total load of 900 kVA. The load taken by the 4 % transformer is",
  "500 kVA", "400 kVA", "450 kVA", "540 kVA",
  "Load shares are inversely proportional to impedance: S_{A}/S_{B} = 5/4.\n"
  "S_{A} = 900 × 5/9 = ==500 kVA==; S_{B} = 400 kVA.\n"
  "Tip: The transformer with lower impedance takes more load, so it reaches full load first.\n"
  "• S_{A} = S × Z_{B} / (Z_{A} + Z_{B})")

Q("A 440 V / 330 V step-down auto-transformer replaces a two-winding transformer of the same rating. The copper needed in the auto-transformer, as a percentage of the two-winding transformer, is",
  "25 %", "75 %", "33.3 %", "57 %",
  "k = V_{2}/V_{1} = 330/440 = 0.75.\n"
  "Copper in auto-transformer = (1 − k) × copper in two-winding = ==25 %== (saving 75 %).\n"
  "• Saving is large when k is close to 1")

Q("A 10 kVA, 440 V / 330 V step-down auto-transformer delivers full load. The power transferred conductively (directly) is",
  "7.5 kVA", "2.5 kVA", "10 kVA", "5.0 kVA",
  "k = 0.75. Power transferred inductively = (1 − k) × S = 2.5 kVA.\n"
  "Conductively = k × S = ==7.5 kVA==.\n"
  "• Auto-transformer: no electrical isolation between windings")

QF("On-load tap changers of power transformers are generally provided on the HV winding because",
   ["The current there is lower, so switching is easier", "The HV winding has fewer turns",
    "The LV winding cannot be insulated", "It reduces core loss"], 0,
   "The HV winding carries ==less current==, so the tap-changing contacts handle less current, and its many turns give finer voltage steps.\n"
   "• On-load tap changers use a reactor or resistor to avoid shorting turns while changing taps")

QF("In a Yd1 three-phase transformer, the LV line voltage",
   ["Lags the HV line voltage by 30°", "Leads the HV line voltage by 30°",
    "Is in phase with the HV line voltage", "Lags the HV line voltage by 180°"], 0,
   "The clock number × 30° gives the LV position: 1 o'clock → ==LV lags HV by 30°==.\n"
   "Yd11 (11 o'clock) → LV leads by 30°.\n"
   "• Group 1: Yy0, Dd0; Group 2: Yy6, Dd6; Group 3: Yd1, Dy1; Group 4: Yd11, Dy11")

QF("The cooling code ONAN for a transformer means",
   ["Oil natural, air natural", "Oil natural, air forced", "Oil forced, air natural", "Oil normal, air normal"], 0,
   "First pair = internal medium and its circulation (Oil, Natural); second pair = external medium (Air, Natural): ==oil natural, air natural==.\n"
   "• ONAF: fans; OFAF: oil pumps + fans; OFWF: oil pumps + water cooling")

QF("The leakage reactance of a transformer is reduced by",
   ["Placing the LV and HV windings close together (concentric or sandwich windings)", "Increasing the air gap in the core",
    "Using thicker laminations", "Placing the HV and LV windings on separate limbs"], 0,
   "Leakage flux links one winding but not the other. ==Bringing the windings close together and sub-dividing them (concentric or sandwich)== reduces it.\n"
   "• Windings on separate limbs give large leakage reactance")

Q("A transformer has a per-unit resistance of 0.01 and per-unit reactance of 0.05. Its maximum possible voltage regulation (lagging pf) is about",
  "5.1 %", "6.0 %", "5.0 %", "4.0 %",
  "Regulation is maximum when the load angle equals the impedance angle (tan φ = X/R = 5, pf ≈ 0.196 lag).\n"
  "Maximum regulation = Z = √(0.01² + 0.05²) = 0.051 → ==5.1 %==.\n"
  "• Max regulation = per-unit impedance")

Q("A 50 kVA transformer has an iron loss of 400 W and full-load copper loss of 800 W. Its efficiency at half load, unity power factor, is about",
  "97.66 %", "98.43 %", "98.04 %", "96.15 %",
  "Output = 25 kW. Copper loss at half load = 800 × (0.5)² = 200 W.\n"
  "η = 25 000 / (25 000 + 400 + 200) = ==97.66 %==.\n"
  "• Copper loss ∝ (load)²; iron loss is constant")

Q("A 25 kVA, 2400 V / 240 V transformer has an equivalent impedance of 4.6 Ω referred to the HV side. Its per-unit impedance is about",
  "0.02", "0.2", "0.002", "0.046",
  "Base impedance (HV) = V² / S = 2400² / 25 000 = 230.4 Ω.\n"
  "Z_{pu} = 4.6 / 230.4 = ==0.02==. (The per-unit value is the same from either side.)\n"
  "• Z_{base} = V_{base}² / S_{base}")

Q("An impedance of 0.5 Ω on the LV side of an 11 000 V / 440 V transformer, referred to the HV side, is",
  "312.5 Ω", "12.5 Ω", "0.0008 Ω", "7812.5 Ω",
  "Turns ratio = 11 000 / 440 = 25.\n"
  "Referred to HV: 0.5 × 25² = ==312.5 Ω==.\n"
  "• Referring to the higher-voltage side multiplies impedance by (turns ratio)²")

QF("The no-load power factor of a power transformer is generally",
   ["Low, about 0.1 to 0.3 lagging", "Unity", "Leading", "About 0.8 lagging"], 0,
   "The no-load current is mostly magnetising current, which lags V by 90°; the small core-loss part is in phase.\n"
   "So the no-load pf is ==very low (0.1–0.3) lagging==.\n"
   "• I_{0} ≈ 2–5 % of rated current")

QF("The magnetising inrush current of a transformer is highest when it is switched on at the instant when the supply voltage is",
   ["Zero", "At its positive peak", "At its negative peak", "At 0.707 of its peak"], 0,
   "Switching at ==voltage zero== needs the flux to swing up to 2Φ_{m} (plus residual), driving the core deep into saturation.\n"
   "Inrush can reach several times rated current and is rich in second harmonic.\n"
   "• Differential relays use 2nd-harmonic restraint to avoid tripping on inrush")


# ============================================================ Chapter 3
chapter(3, "Induction Machines",
        "rotating magnetic field, slip, equivalent circuit and power flow, torque–slip characteristics, no-load and blocked-rotor tests, "
        "starting and speed control, single-phase induction motors, linear induction motors, hysteresis and reluctance motors")

Q("The torque–slip curve of an induction motor is shown, with maximum torque at s = 0.25. The ratio of starting torque to maximum torque is about",
  "0.47", "0.25", "0.50", "0.94",
  "T / T_{max} = 2 / (s/s_{m} + s_{m}/s). At start s = 1:\n"
  "T_{st} / T_{max} = 2 / (1/0.25 + 0.25) = 2 / 4.25 = ==0.47==.\n"
  "• s_{max} = R_{2} / X_{2}\n• T / T_{max} = 2 s s_{m} / (s² + s_{m}²)", fig="im_ts")

Q("For the motor whose torque–slip curve is shown (s_{max} = 0.25), to make the starting torque equal to the maximum torque, the rotor resistance must be made",
  "4 times", "2 times", "0.25 times", "16 times",
  "For T_{st} = T_{max}, s_{max} must become 1, i.e. R_{2} = X_{2}.\n"
  "s_{max} ∝ R_{2}: from 0.25 to 1 → R_{2} must be ==4 times==. T_{max} itself does not change.\n"
  "• Max torque does not depend on rotor resistance", fig="im_ts")

Q("Using the per-phase approximate equivalent circuit shown, the stator current is about",
  "21.5 A", "18.4 A", "23.0 A", "54.8 A",
  "R_{2}′/s = 0.4 / 0.04 = 10 Ω. Total R = 0.5 + 10 = 10.5 Ω; total X = 1 + 1 = 2 Ω.\n"
  "Z = √(10.5² + 2²) = 10.69 Ω → I = 230 / 10.69 = ==21.5 A==.\n"
  "• Load resistance part = R_{2}′(1 − s)/s", fig="im_eq")

Q("For the three-phase motor whose per-phase circuit is shown, the gross mechanical power developed is about",
  "13.3 kW", "13.9 kW", "4.45 kW", "0.56 kW",
  "I² = 230² / 114.25 = 463 A². Air-gap power = 3 × 463 × 10 = 13.9 kW.\n"
  "Mechanical power = (1 − s) × P_{ag} = 0.96 × 13.9 = ==13.3 kW== (rotor copper loss = 0.56 kW).\n"
  "• P_{ag} : P_{cu2} : P_{mech} = 1 : s : (1 − s)", fig="im_eq")

Q("The power flow of a three-phase induction motor is shown. The shaft output is",
  "46.0 kW", "46.56 kW", "47.44 kW", "44.56 kW",
  "Air-gap power = 50 − 2 = 48 kW. Rotor copper loss = s × P_{ag} = 0.03 × 48 = 1.44 kW.\n"
  "Gross mechanical power = 48 − 1.44 = 46.56 kW. Output = 46.56 − 0.56 = ==46.0 kW== (η = 92 %).\n"
  "• Rotor Cu loss = s × air-gap power", fig="im_flow")

Q("From the no-load test data shown, the core (iron) loss of the motor is",
  "765.6 W", "1065.6 W", "900 W", "1200 W",
  "Stator copper loss at no load = 3 × 8² × 0.7 = 134.4 W.\n"
  "Core loss = 1200 − 134.4 − 300 = ==765.6 W==.\n"
  "• No-load input = stator Cu loss + core loss + friction & windage", fig="im_tests")

Q("From the blocked-rotor test data shown, the rotor resistance referred to the stator, per phase, is",
  "0.8 Ω", "1.5 Ω", "2.47 Ω", "0.7 Ω",
  "Per phase: R_{eq} = 1800 / (3 × 20²) = 1.5 Ω.\n"
  "R_{2}′ = R_{eq} − R_{1} = 1.5 − 0.7 = ==0.8 Ω==.\n"
  "(Z = (100/√3) / 20 = 2.89 Ω, so X_{eq} = √(2.89² − 1.5²) ≈ 2.47 Ω.)\n"
  "• Blocked-rotor test ≈ short-circuit test of a transformer", fig="im_tests")

QF("The torque–speed curves shown are obtained from a variable-frequency drive (f_{1} > f_{2} > f_{3}), with the same maximum torque. The method of speed control is",
   ["Constant V/f control", "Rotor resistance control", "Stator voltage control", "Pole changing"], 0,
   "Synchronous speed changes with f while maximum torque stays the same — this needs constant flux, i.e. ==constant V/f==.\n"
   "Stator voltage control lowers T_{max} (∝ V²); rotor resistance control keeps T_{max} but changes s_{max}.\n"
   "• V/f control: smooth, wide range, used in VFDs", fig="im_vf")

QF("The single-phase motor shown has a capacitor and a switch S in series with the auxiliary winding. This motor is a",
   ["Capacitor-start motor", "Permanent-split capacitor motor", "Resistance split-phase motor", "Shaded-pole motor"], 0,
   "The capacitor is in the circuit only during starting; switch S (a centrifugal switch) opens at about 75 % speed.\n"
   "So it is a ==capacitor-start motor==, giving high starting torque (auxiliary current leads by nearly 90°).\n"
   "• Permanent-split: capacitor always in circuit, no switch", fig="im_cap")

Q("The rotor EMF of a 4-pole, 50 Hz induction motor has a frequency of 1.5 Hz. The rotor speed is",
  "1455 rpm", "1500 rpm", "1450 rpm", "1470 rpm",
  "s = f_{r} / f = 1.5 / 50 = 0.03. N_{s} = 120 × 50 / 4 = 1500 rpm.\n"
  "N = 1500 (1 − 0.03) = ==1455 rpm==.\n"
  "• f_{r} = s f")

Q("A three-phase induction motor on a 50 Hz supply runs at 720 rpm at full load. The number of poles is",
  "8", "6", "10", "4",
  "Full-load speed is a little below synchronous speed. The nearest N_{s} above 720 rpm is 750 rpm.\n"
  "P = 120 × 50 / 750 = ==8 poles== (slip = 4 %).\n"
  "• N_{s} = 120f / P")

Q("An induction motor runs with 3 % slip at rated voltage. If the voltage falls to 90 % and the load torque stays the same, the new slip is about",
  "3.7 %", "3.3 %", "2.4 %", "4.1 %",
  "In the low-slip region, T ∝ s V². For constant torque: s_{2} = s_{1} × (V_{1}/V_{2})².\n"
  "s_{2} = 3 % × (1/0.9)² = ==3.7 %==.\n"
  "• Low slip: T ∝ sV²/R_{2}")

Q("The mechanical power developed by an induction motor is 38.8 kW and its rotor copper loss is 1.2 kW. The slip is",
  "3 %", "3.1 %", "2.9 %", "4 %",
  "Air-gap power = 38.8 + 1.2 = 40 kW.\n"
  "s = rotor Cu loss / air-gap power = 1.2 / 40 = ==3 %==.\n"
  "• P_{mech} = (1 − s) P_{ag}")

Q("An induction motor takes 6 times full-load current on direct-on-line starting, and its full-load slip is 4 %. With a star–delta starter, the starting torque as a fraction of full-load torque is",
  "0.48", "1.44", "0.83", "0.16",
  "DOL: T_{st}/T_{fl} = (I_{st}/I_{fl})² × s_{fl} = 36 × 0.04 = 1.44.\n"
  "Star–delta reduces starting torque to one-third: 1.44 / 3 = ==0.48==.\n"
  "• Star–delta: starting current and torque both 1/3 of DOL values")

Q("An induction motor takes 5 times full-load current at full voltage. An auto-transformer starter is to limit the supply current at start to 2 times full-load current. The tapping required is about",
  "63.2 %", "40 %", "80 %", "50 %",
  "With tapping x, supply current = x² × I_{sc}.\n"
  "x² × 5 = 2 → x = √0.4 = ==63.2 %==.\n"
  "• Auto-transformer starter: line current and torque ∝ x²")

Q("A slip-ring induction motor with N_{s} = 1500 rpm is slowed to 1200 rpm by rotor-resistance control, at constant torque. Neglecting other losses, the highest possible efficiency of the rotor is",
  "80 %", "96 %", "20 %", "90 %",
  "Rotor efficiency = P_{mech}/P_{ag} = 1 − s. Here s = (1500 − 1200)/1500 = 0.2.\n"
  "η_{rotor} = 1 − 0.2 = ==80 %== — 20 % of the air-gap power is wasted in the rotor resistance.\n"
  "• Rotor resistance control: simple, but poor efficiency at low speeds")

Q("An induction motor has a standstill rotor EMF of 120 V per phase, rotor resistance 0.3 Ω and standstill rotor reactance 1.5 Ω per phase. At 4 % slip, the rotor current is about",
  "15.7 A", "16.0 A", "78.4 A", "3.1 A",
  "Running rotor EMF = sE_{2} = 0.04 × 120 = 4.8 V; running reactance = sX_{2} = 0.06 Ω.\n"
  "I_{2} = 4.8 / √(0.3² + 0.06²) = 4.8 / 0.306 = ==15.7 A==.\n"
  "• I_{2} = sE_{2} / √(R_{2}² + (sX_{2})²)")

QF("A three-phase induction motor is supplied at the rated voltage but at a frequency 10 % ABOVE rated. Then",
   ["Synchronous speed rises and the maximum torque falls", "Synchronous speed falls and the maximum torque rises",
    "Both synchronous speed and maximum torque rise", "Nothing changes"], 0,
   "N_{s} ∝ f, so it rises. Flux ∝ V/f falls, so the ==maximum torque falls== (T_{max} ∝ (V/f)²).\n"
   "• Keep V/f constant to keep torque capability constant")

Q("A 6-pole and a 4-pole induction motor are connected in cumulative cascade on a 50 Hz supply. The approximate speed of the set is",
  "600 rpm", "3000 rpm", "1000 rpm", "1500 rpm",
  "Cumulative cascade: N = 120f / (P_{1} + P_{2}) = 120 × 50 / 10 = ==600 rpm==.\n"
  "Differential cascade: 120f / (P_{1} − P_{2}) = 3000 rpm.\n"
  "• Cascade gives extra speeds from two motors")

Q("An 8-pole, 50 Hz induction motor runs at 735 rpm. The speed of the rotor magnetic field relative to the stator is",
  "750 rpm", "15 rpm", "735 rpm", "0 rpm",
  "Rotor currents have frequency sf and their field moves at sN_{s} = 15 rpm relative to the rotor.\n"
  "Relative to the stator: 735 + 15 = ==750 rpm== — the stator and rotor fields are always stationary w.r.t. each other.\n"
  "• This is why a steady torque is produced at any speed")

Q("The air-gap power of a 4-pole, 50 Hz three-phase induction motor is 30 kW. The electromagnetic torque developed is about",
  "191 N·m", "199 N·m", "95.5 N·m", "382 N·m",
  "Torque = P_{ag} / ω_{s}, where ω_{s} = 2π × 1500/60 = 157.1 rad/s.\n"
  "T = 30 000 / 157.1 = ==191 N·m==. (Air-gap power is also called torque in synchronous watts.)\n"
  "• T = P_{ag}/ω_{s} = P_{mech}/ω_{r}")

QF("The circle diagram of an induction motor is drawn using",
   ["No-load and blocked-rotor test data (with stator resistance)", "Load test data only",
    "Open-circuit characteristic", "Retardation test data"], 0,
   "The circle diagram is built from the ==no-load test and blocked-rotor test== results plus stator resistance. From it, current, pf, output, torque and slip at any load can be found graphically.")

Q("An induction motor has a full-load slip of 4 % and develops maximum torque at a slip of 20 %. The ratio of full-load torque to maximum torque is about",
  "0.385", "0.200", "0.500", "0.770",
  "T/T_{max} = 2 / (s/s_{m} + s_{m}/s) = 2 / (0.04/0.2 + 0.2/0.04) = 2 / 5.2 = ==0.385==.\n"
  "(So the motor can carry about 2.6 times full-load torque before it stalls.)\n"
  "• T/T_{max} = 2 s s_{m} / (s² + s_{m}²)")

QF("In a single-phase induction motor running at slip s with respect to the forward field, the slip with respect to the backward field is",
   ["2 − s", "s", "1 − s", "1 + s"], 0,
   "By double-revolving field theory, the backward field rotates at −N_{s}. Slip = (−N_{s} − N)/(−N_{s}) = ==2 − s==.\n"
   "• At standstill both slips are 1 → equal and opposite torques → no starting torque")

QF("The direction of rotation of a shaded-pole motor is",
   ["From the unshaded part to the shaded part of the pole", "From the shaded part to the unshaded part",
    "Reversible by interchanging the supply leads", "Decided by the direction of the starting push"], 0,
   "Flux in the shaded part lags the flux in the unshaded part, so the field moves ==from the unshaded to the shaded part==, and the rotor follows.\n"
   "It cannot be reversed by swapping supply leads.\n"
   "• Low starting torque, low efficiency — used in small fans")

Q("A linear induction motor has a pole pitch of 0.3 m and is fed at 60 Hz. If the slip is 0.1, the speed of the moving part is about",
  "116.6 km/h", "129.6 km/h", "64.8 km/h", "58.3 km/h",
  "Synchronous linear speed v_{s} = 2τf = 2 × 0.3 × 60 = 36 m/s = 129.6 km/h.\n"
  "v = v_{s}(1 − s) = 129.6 × 0.9 = ==116.6 km/h==.\n"
  "• LIM speed is independent of the number of poles")

QF("Compared with a rotary induction motor of similar rating, a linear induction motor has",
   ["Lower efficiency and power factor, due to the large air gap and end effects", "Higher efficiency and power factor",
    "Zero slip at all loads", "No need of a three-phase supply"], 0,
   "The large air gap needs high magnetising current and the open ends cause end effects, so a LIM has ==lower efficiency and pf==.\n"
   "• Uses: traction (maglev), conveyors, sliding doors")

QF("The torque–speed characteristic of a hysteresis motor is",
   ["Nearly constant torque from standstill up to synchronous speed", "Zero torque at standstill",
    "Torque rising steadily with speed", "Same as a DC series motor"], 0,
   "Hysteresis torque depends on the area of the rotor's hysteresis loop, not on slip, so the torque is ==nearly constant from zero to synchronous speed==. It starts smoothly and runs quietly at synchronous speed.\n"
   "• Uses: electric clocks, timers, tape drives")

QF("In a resistance split-phase induction motor, the auxiliary (starting) winding has",
   ["High resistance and low reactance compared to the main winding", "Low resistance and high reactance",
    "The same resistance and reactance as the main winding", "A capacitor in series"], 0,
   "Thin wire and fewer turns give the auxiliary winding ==high R/X==, so its current is more in phase with the voltage than the main current, giving a phase split of about 25–30°.\n"
   "• Moderate starting torque; the auxiliary winding is cut out by a centrifugal switch")

QF("The pole-changing method of speed control is used with",
   ["Squirrel-cage induction motors", "Slip-ring induction motors",
    "Synchronous motors with DC field", "DC compound motors"], 0,
   "A cage rotor automatically forms the same number of poles as the stator, so ==pole changing suits squirrel-cage motors==. A slip-ring rotor would need its winding reconnected too.\n"
   "• Gives only fixed speeds, e.g. 1500/750 rpm with consequent poles")

# ============================================================ Chapter 4
chapter(4, "Synchronous Machines & Special Motors",
        "alternator construction and EMF equation, pitch and distribution factors, armature reaction, voltage regulation (EMF, MMF, ZPF), "
        "salient-pole machines, parallel operation and load sharing, synchronous motors, V-curves and pf correction, BLDC, stepper and servo motors")

Q("For the cylindrical-rotor alternator shown, supplying full-load current at 0.8 pf lagging, the excitation EMF E is about",
  "1.61 pu", "1.80 pu", "1.28 pu", "1.48 pu",
  "I = 1∠−36.87° = 0.8 − j0.6. jX_{s}I = j0.8 (0.8 − j0.6) = 0.48 + j0.64.\n"
  "E = 1 + 0.48 + j0.64 = 1.48 + j0.64 → |E| = ==1.61 pu==.\n"
  "Regulation = (1.61 − 1)/1 ≈ 61 %.\n"
  "• E = V + I(R_{a} + jX_{s})", fig="sm_eq")

Q("For the alternator shown (same operating condition), the load angle δ between E and V is about",
  "23.4°", "36.9°", "30.0°", "15.6°",
  "E = 1.48 + j0.64 pu. δ = tan⁻¹ (0.64 / 1.48) = ==23.4°==.\n"
  "• δ is the angle between E and V; it rises with active power", fig="sm_eq")

Q("The power–angle curve of a synchronous machine is shown, with P_{max} = 2 pu. When it delivers 1 pu, its load angle is",
  "30°", "60°", "45°", "90°",
  "P = P_{max} sin δ → sin δ = 1/2 → δ = ==30°==.\n"
  "Tip: The steady-state stability limit is at δ = 90° for a cylindrical rotor.\n"
  "• P = (EV / X_{s}) sin δ", fig="sm_pd")

Q("From the OCC and SCC of the alternator shown, the short-circuit ratio is about",
  "0.67", "1.5", "0.33", "1.0",
  "SCR = field current for rated voltage on open circuit / field current for rated current on short circuit = 4 / 6 = ==0.67==.\n"
  "Saturated X_{s} ≈ 1/SCR = 1.5 pu.\n"
  "• High SCR: better stability, smaller regulation, but a larger, costlier machine", fig="sm_occ")

Q("Two alternators A and B with the governor droop characteristics shown share a total load of 25 MW. The load taken by A is",
  "15 MW", "10 MW", "12.5 MW", "16.7 MW",
  "Both start at 50.5 Hz. Droop: A = 2/20 = 0.1 Hz/MW; B = 2.25/15 = 0.15 Hz/MW.\n"
  "Same frequency: 0.1 P_{A} = 0.15 P_{B} and P_{A} + P_{B} = 25 → P_{B} = 10 MW, P_{A} = ==15 MW== (f = 49.0 Hz).\n"
  "Tip: The machine with the flatter (smaller) droop takes the larger share.\n"
  "• Active-power sharing is set by governors, not by excitation", fig="sm_share")

QF("The power–angle curve of a salient-pole synchronous machine is shown. Curve Y (green) represents",
   ["Reluctance power, proportional to sin 2δ", "Excitation power, proportional to sin δ",
    "Copper loss", "Reactive power"], 0,
   "For a salient pole machine: P = (EV/X_{d}) sin δ + (V²/2)(1/X_{q} − 1/X_{d}) sin 2δ.\n"
   "The second term is the ==reluctance power (∝ sin 2δ)==. It exists even with zero excitation, because X_{d} ≠ X_{q}.\n"
   "• Salient pole: maximum power at δ less than 90°", fig="sm_salient")

QF("In a slip test on a salient-pole alternator, the readings are as shown (per-phase values). The direct- and quadrature-axis reactances are",
   ["X_{d} = 10 Ω, X_{q} = 6 Ω", "X_{d} = 6 Ω, X_{q} = 10 Ω", "X_{d} = 9 Ω, X_{q} = 6.67 Ω", "X_{d} = 6.67 Ω, X_{q} = 9 Ω"], 0,
   "X_{d} = V_{max} / I_{min} = 100 / 10 = 10 Ω; X_{q} = V_{min} / I_{max} = 90 / 15 = 6 Ω.\n"
   "Answer: ==X_{d} = 10 Ω, X_{q} = 6 Ω==. Always X_{d} > X_{q}.\n"
   "• Slip test: rotor driven slightly off synchronous speed, field open", fig="sm_slip")

Q("A 50 Hz alternator has 120 turns per phase, a flux of 0.06 Wb per pole and a winding factor of 0.92. The EMF per phase is about",
  "1471 V", "1598 V", "2548 V", "735 V",
  "E_{ph} = 4.44 f Φ T k_{w} = 4.44 × 50 × 0.06 × 120 × 0.92 = ==1471 V==.\n"
  "• k_{w} = k_{p} × k_{d}")

Q("The coils of an alternator armature winding span 8/9 of a pole pitch. The pitch factor is about",
  "0.985", "0.940", "0.966", "0.996",
  "Short-pitch angle α = 180° / 9 = 20°.\n"
  "k_{p} = cos(α/2) = cos 10° = ==0.985==.\n"
  "• Short pitching reduces harmonics and saves copper")

Q("A 3-phase, 4-pole alternator has 36 slots. The distribution factor of its winding is about",
  "0.960", "0.966", "0.985", "0.910",
  "Slots per pole per phase m = 36 / (4 × 3) = 3. Slot angle β = 180° × 4 / 36 = 20°.\n"
  "k_{d} = sin(mβ/2) / (m sin(β/2)) = sin 30° / (3 sin 10°) = 0.5 / 0.521 = ==0.960==.")

Q("A hydro-electric alternator runs at 300 rpm to generate 50 Hz. The number of poles is",
  "20", "10", "24", "16",
  "P = 120f / N = 120 × 50 / 300 = ==20 poles==.\n"
  "Low-speed hydro turbines need many poles — so salient-pole rotors are used.")

QF("The sustained (steady) short-circuit current of an alternator is limited mainly by its",
   ["Synchronous reactance", "Armature resistance", "Field resistance", "Sub-transient reactance only"], 0,
   "Right after the fault, sub-transient and transient reactances limit the current. In steady state, armature reaction fully demagnetises the field, so the current is limited by the ==synchronous reactance== — often less than 2–3 times full-load current.\n"
   "• X_{d}″ < X_{d}′ < X_{d}")

QF("A synchronous motor fitted with a damper winding is started",
   ["As an induction motor using the damper winding, then DC field is applied near synchronous speed",
    "Directly with DC field applied at standstill", "By injecting DC into the stator", "Only by a pony motor"], 0,
   "A synchronous motor has no starting torque. The ==damper bars work as a squirrel cage==, so it starts as an induction motor; near synchronous speed the DC field is switched on and it pulls into step.\n"
   "• Damper winding also suppresses hunting")

QF("While synchronising an alternator, the synchroscope pointer is rotating fast in the 'FAST' (clockwise) direction. This means",
   ["The incoming machine's frequency is higher than the bus frequency", "The incoming machine's frequency is lower",
    "The voltages are unequal", "The phase sequence is wrong"], 0,
   "The pointer speed shows the frequency difference; clockwise (FAST) means the ==incoming machine is faster (higher frequency)==.\n"
   "Close the breaker when the pointer moves slowly and is at 12 o'clock.\n"
   "• Conditions: same voltage, frequency, phase sequence and phase")

QF("In the dark-lamp method of synchronising, the three lamps become bright and dark one after another (in rotation) instead of together. This shows",
   ["The phase sequence is wrong", "The frequencies are exactly equal",
    "The voltages are equal and correct", "The incoming machine is in phase"], 0,
   "With correct phase sequence, all three lamps flicker together. If they brighten ==one after another==, the ==phase sequence is wrong== — two leads must be interchanged.\n"
   "• Lamps flicker at the difference frequency")

QF("For an alternator connected to an infinite bus, increasing the prime-mover (steam) input while keeping excitation constant",
   ["Increases the active power output and the load angle δ", "Increases only the reactive power",
    "Increases the bus frequency", "Decreases the load angle"], 0,
   "On an infinite bus frequency and voltage are fixed. More mechanical input ==raises active power and the load angle δ==.\n"
   "Changing excitation changes only the reactive power (pf).")

Q("A synchronous motor takes 150 A at unity power factor. With the same load, its excitation is raised until the pf becomes 0.8 leading. The new armature current is",
  "187.5 A", "120 A", "150 A", "250 A",
  "Active component stays the same (same load): I cos φ = 150.\n"
  "I = 150 / 0.8 = ==187.5 A== — armature current is minimum at unity pf (bottom of the V-curve).\n"
  "• Over-excited → leading pf; under-excited → lagging pf")

Q("A factory load of 800 kW at 0.8 pf lagging is supplied together with a synchronous motor taking 200 kW. The leading kVAR the motor must supply to raise the overall pf to 0.95 lagging is about",
  "271 kVAR", "600 kVAR", "329 kVAR", "337 kVAR",
  "Total P = 1000 kW. Allowed kVAR at 0.95 pf = 1000 × tan(cos⁻¹ 0.95) = 1000 × 0.329 = 329 kVAR.\n"
  "Load kVAR = 800 × 0.75 = 600 kVAR. Motor must supply 600 − 329 = ==271 kVAR leading==.\n"
  "(Motor kVA = √(200² + 271²) ≈ 337 kVA.)\n"
  "• Over-excited synchronous motor supplies leading kVAR")

Q("A 12-pole synchronous motor is fed from a variable-frequency inverter at 40 Hz. Its speed is",
  "400 rpm", "500 rpm", "480 rpm", "333 rpm",
  "N = 120f / P = 120 × 40 / 12 = ==400 rpm==.\n"
  "A synchronous motor's speed changes only with supply frequency.")

Q("An alternator generates an EMF of 7000 V per phase at no load. When full load is applied (with the same excitation and speed) the terminal voltage is 6600 V per phase. Its voltage regulation is",
  "6.06 %", "5.71 %", "4.00 %", "6.60 %",
  "Regulation = (E − V)/V = (7000 − 6600)/6600 = ==6.06 %==.\n"
  "• Lagging load → positive regulation; leading load can give negative regulation")

QF("The zero power factor characteristic (ZPF) and the OCC are used in the Potier method to find",
   ["The armature leakage (Potier) reactance and armature reaction", "The field resistance",
    "Core loss of the alternator", "The moment of inertia"], 0,
   "The Potier triangle between the OCC and ZPF curves gives the ==armature leakage (Potier) reactance== and the armature-reaction MMF.")

QF("In a brushless excitation system of a large alternator,",
   ["An AC exciter on the shaft feeds the field through a rotating diode rectifier", "A DC generator feeds the field through slip rings",
    "The field is fed from batteries through brushes", "Permanent magnets replace the field winding"], 0,
   "An ==AC exciter (rotating armature) and a rotating diode rectifier== on the same shaft feed DC directly to the field — no slip rings or brushes.\n"
   "• Less maintenance, no brush sparking")

QF("The synchronising power coefficient of a synchronous machine is maximum when the load angle δ is",
   ["0°", "45°", "90°", "180°"], 0,
   "P_{syn} = dP/dδ = (EV / X_{s}) cos δ, which is maximum at ==δ = 0°== and zero at 90°.\n"
   "• Larger P_{syn} → stiffer coupling, better stability")

QF("The torque–speed characteristic of a BLDC motor is similar to that of a",
   ["Permanent-magnet (separately excited) DC motor — a straight, drooping line", "DC series motor",
    "Synchronous motor — constant speed at any load", "Hysteresis motor"], 0,
   "With constant PM flux, T ∝ I and speed ∝ back EMF, so the BLDC motor behaves like a ==PM DC motor with a linear, drooping speed–torque line==.\n"
   "• Speed is controlled by the DC-link voltage (PWM)")

Q("A stepper motor has a step angle of 2.5° and is driven at 600 pulses per second. Its speed is",
  "250 rpm", "150 rpm", "1500 rpm", "25 rpm",
  "Steps per revolution = 360 / 2.5 = 144.\n"
  "Speed = 600 / 144 rev/s = 4.167 rps = ==250 rpm==.\n"
  "• Speed (rpm) = step angle × pps × 60 / 360")

QF("In a switched reluctance motor, the torque developed",
   ["Is proportional to i² dL/dθ, so it does not depend on the current direction", "Depends on the direction of current",
    "Needs permanent magnets on the rotor", "Is produced by rotor bar currents"], 0,
   "T = ½ i² dL/dθ — the rotor moves to the position of minimum reluctance. Since torque ∝ i², it ==does not depend on current direction==, so simple unipolar converters are used.\n"
   "• No windings or magnets on the rotor; noisy with torque ripple")

Q("A 1000 kVA alternator has constant losses of 15 kW and full-load copper loss of 20 kW. Its full-load efficiency at 0.8 pf is about",
  "95.81 %", "96.62 %", "97.56 %", "94.20 %",
  "Output = 1000 × 0.8 = 800 kW. Losses = 15 + 20 = 35 kW.\n"
  "η = 800 / 835 = ==95.81 %==.")

QF("For a salient-pole synchronous machine, the maximum power occurs at a load angle",
   ["Less than 90°", "Exactly 90°", "More than 90°", "Of 180°"], 0,
   "The reluctance term (sin 2δ) adds to the excitation term below 90°, so the peak occurs at ==δ < 90°== (often 60°–75°).\n"
   "• Cylindrical rotor: P_{max} at δ = 90°")

QF("The armature of a large alternator is placed on the stator mainly because",
   ["High-voltage armature windings are easier to insulate and connect without slip rings", "The rotor would overheat",
    "It reduces the number of poles", "It improves the power factor"], 0,
   "A stationary armature allows ==easy insulation for high voltage and direct connection to the load==. Only the low-voltage DC field needs two slip rings.\n"
   "• Rotating field also has less weight and inertia")

QF("The main difference between a BLDC motor and a PMSM (permanent-magnet synchronous motor) is that the BLDC motor has",
   ["Trapezoidal back EMF and is fed with quasi-square-wave currents", "Sinusoidal back EMF and sinusoidal currents",
    "A wound field on the rotor", "A mechanical commutator"], 0,
   "Both have PM rotors and stator windings. The ==BLDC motor has trapezoidal back EMF== and is driven by 120° square-wave (six-step) currents; the PMSM has sinusoidal back EMF and is fed sinusoidal currents (vector control).\n"
   "• BLDC uses: fans, EVs, drones, computer drives")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-machines-ch.py"))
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

def counts(items, seed):
    r = random.Random(seed); c = Counter({0: 0, 1: 0, 2: 0, 3: 0})
    for q, opts, e, fig, ci in items:
        if ci is None:
            o = [0, 1, 2, 3]; r.shuffle(o); c[o.index(0)] += 1
        else: c[ci] += 1
    return c

outdir = sys.argv[1]
for ch in CHAPTERS:
    items = ch["qs"]
    seed = min(range(1, 20000), key=lambda s: (max(counts(items, s).values()) - min(counts(items, s).values()), s))
    rng = random.Random(seed)
    qs, answers, nfig = [], Counter(), 0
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
        qs.append(item)
    assert len(qs) == 30, (ch["n"], len(qs))
    tid = "tnpsc-ae-machines-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Electrical Machines · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Electrical Machines, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-machines-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
