# Generates the six Measurements & Instrumentation chapter-wise tests (Level 1):
#   data/tnpsc-ae-measurements-ch1.js … ch6.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit III — Measurements and Instrumentation.
# New questions in the exam's style (figure-based numericals + short theory), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-measurements-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))


# ============================================================ Chapter 1
chapter(1, "Units, Standards, Characteristics & Errors",
        "Units and standards, static and dynamic characteristics, accuracy, precision, resolution, sensitivity, "
        "types of errors, limiting errors and statistical error analysis")

Q("A thermometer is suddenly plunged into a hot bath. Its reading follows the curve shown. The time constant of the thermometer is",
  "4 s", "8 s", "2 s", "20 s",
  "For a first-order instrument, the reading reaches 63.2 % of the final change in one time constant.\n"
  "From the graph, 63.2 °C is reached at t = ==4 s==.\n"
  "Tip: After 5τ (here 20 s) the reading is within 1 % of the final value.\n"
  "• First-order: y = Y(1 − e^{−t/τ})\n• 63.2 % in τ, about 99 % in 5τ", fig="e_first")

Q("A large set of readings follows the normal (Gaussian) error curve shown. The shaded area between −σ and +σ contains about",
  "68 % of all readings", "50 % of all readings", "95 % of all readings", "99.7 % of all readings",
  "For a normal distribution: ±σ → ==68.3 %==, ±2σ → 95.4 %, ±3σ → 99.7 % of the readings.\n"
  "Half of the readings (50 %) lie within ± probable error (0.6745σ).\n"
  "• ±σ: 68 %  • ±2σ: 95 %  • ±3σ: 99.7 %\n• σ is a measure of precision", fig="e_gauss")

Q("In the circuit shown, the true voltage across R₂ is 6 V. The voltmeter (resistance 10 kΩ) actually reads",
  "4 V", "6 V", "3 V", "5 V",
  "With the meter connected: R₂ ∥ R_{V} = 10 kΩ ∥ 10 kΩ = 5 kΩ.\n"
  "Reading = 12 × 5/(10 + 5) = ==4 V== instead of 6 V — this is the loading effect.\n"
  "Tip: Use a voltmeter whose resistance is very high compared with the circuit resistance.\n"
  "• Loading error is large when R_{V} is comparable to the circuit resistance\n• Higher Ω/V → less loading", fig="e_load")

Q("Four sets of shots on a target are shown. The set that is precise but NOT accurate is",
  "B", "A", "C", "D",
  "Precise = readings close to each other; accurate = readings close to the true value (centre).\n"
  "In ==B== the shots are tightly grouped but away from the centre → precise, not accurate.\n"
  "A: accurate and precise; C: accurate on average but not precise; D: neither.\n"
  "• Precision → repeatability\n• Accuracy → closeness to the true value", fig="e_target")

Q("The input–output calibration curve of an instrument is shown. The difference between the readings for increasing and decreasing input is called",
  "hysteresis", "drift", "dead zone", "non-linearity",
  "The output depends on whether the input is rising or falling, giving a loop → ==hysteresis==.\n"
  "It is caused by friction, backlash and magnetic hysteresis in the instrument.\n"
  "• Hysteresis → two different readings for the same input\n• Dead zone → no output for a small input change", fig="e_hyst")

Q("The number of base (fundamental) units in the SI system is",
  "7", "6", "5", "3",
  "SI has ==7== base units: metre, kilogram, second, ampere, kelvin, mole and candela.\n"
  "All other units (volt, ohm, watt …) are derived units.\n"
  "• 7 base units\n• Derived units are formed from base units")

Q("In the SI system, the base unit of luminous intensity is the",
  "candela", "lumen", "lux", "watt per steradian",
  "Luminous intensity → ==candela (cd)==. Lumen (luminous flux) and lux (illuminance) are derived units.\n"
  "• cd = base unit\n• 1 lux = 1 lumen/m^{2}")

Q("The correct order of standards, from the most accurate to the least accurate, is",
  "International → primary → secondary → working", "Primary → international → working → secondary",
  "Working → secondary → primary → international", "Secondary → primary → international → working",
  "==International standards== are the most accurate; primary standards (national labs) are checked against them, "
  "secondary standards against primary, and working standards are used daily in laboratories.\n"
  "• In India, primary standards are kept at NPL, New Delhi\n• Working standards → routine calibration")

Q("Since 2019, the SI unit ampere is defined by fixing the numerical value of the",
  "elementary charge e", "force between two parallel conductors", "permeability of free space only", "mass of the international prototype",
  "The 2019 redefinition fixes ==e = 1.602 176 634 × 10^{−19} C==, so 1 A = 1 C/s of such charges.\n"
  "The old definition was based on the force between two long parallel conductors.\n"
  "• Base units are now defined by fixed constants (h, e, k, …)")

Q("The output of a pressure gauge changes by 4 mV when the pressure changes by 2 kPa. Its static sensitivity is",
  "2 mV/kPa", "0.5 mV/kPa", "8 mV/kPa", "6 mV/kPa",
  "Static sensitivity = change in output/change in input = 4/2 = ==2 mV/kPa==.\n"
  "• Sensitivity = Δoutput/Δinput\n• Its inverse is the deflection factor")
Q("A 0–200 V voltmeter has a uniform scale of 100 divisions, and one-fifth of a division can be read. Its resolution is",
  "0.4 V", "2 V", "0.2 V", "4 V",
  "One division = 200/100 = 2 V. Resolution = 2/5 = ==0.4 V==.\n"
  "• Resolution = value of one division ÷ fraction that can be read")

Q("A recorder pen moves 5 mm when the input changes by 2 mV. Its deflection factor (inverse sensitivity) is",
  "0.4 mV/mm", "2.5 mm/mV", "10 mV/mm", "0.25 mV/mm",
  "Sensitivity = 5/2 = 2.5 mm/mV. Deflection factor = 1/sensitivity = 2/5 = ==0.4 mV/mm==.\n"
  "• Sensitivity = output/input\n• Deflection factor = input/output")

Q("A 0–150 V voltmeter has a guaranteed accuracy of ±1 % of full scale. When it reads 75 V, the true voltage lies between",
  "73.5 V and 76.5 V", "74.25 V and 75.75 V", "74 V and 76 V", "72 V and 78 V",
  "Error limit = 1 % of 150 = ±1.5 V (same at every point of the scale).\n"
  "True value = 75 ± 1.5 → ==73.5 V to 76.5 V== (that is ±2 % of the reading).\n"
  "Tip: Use the meter in the upper part of its scale for better accuracy.\n"
  "• FSD-based error is fixed in volts\n• % error grows at low readings")

Q("Energy is found from W = V × I × t. If V, I and t have limiting errors of ±1 %, ±1 % and ±0.5 % respectively, the limiting error in W is",
  "±2.5 %", "±1 %", "±0.5 %", "±1.5 %",
  "For a product, the relative limiting errors add: 1 + 1 + 0.5 = ==±2.5 %==.\n"
  "• Product or quotient → add % errors\n• Power of a quantity → multiply its % error by the power")

Q("Two resistors 100 Ω ± 2 % and 200 Ω ± 1 % are connected in series. The limiting error of the combination is",
  "±1.33 %", "±3 %", "±1.5 %", "±2 %",
  "Absolute errors: ±2 Ω and ±2 Ω → total ±4 Ω on 300 Ω.\n"
  "% error = 4/300 × 100 = ==±1.33 %==.\n"
  "• Sum → add absolute errors, then divide by the total")

Q("A meter reads 50.2 V when the true value is 50 V. The static correction is",
  "−0.2 V", "+0.2 V", "−0.4 %", "+0.4 %",
  "Static error = measured − true = +0.2 V. Static correction = true − measured = ==−0.2 V==.\n"
  "• Correction = −(error)\n• Add the correction to the reading to get the true value")

Q("Five readings of a quantity are 10, 12, 11, 9 and 13. The average deviation of these readings is",
  "1.2", "1", "2", "1.5",
  "Mean = 55/5 = 11. Deviations: 1, 1, 0, 2, 2 (ignoring sign).\n"
  "Average deviation = 6/5 = ==1.2==.\n"
  "• Average deviation indicates precision\n• Mean = sum ÷ number of readings")

Q("If the number of readings is increased four times, the standard deviation of the mean becomes",
  "half", "one-fourth", "twice", "unchanged",
  "Standard deviation of the mean σ_{m} = σ/√n. Making n four times → √4 = 2 → σ_{m} becomes ==half==.\n"
  "• Taking more readings reduces the random error of the mean")

Q("Consider the following statements about random errors: 1. They cannot be removed by calibration. 2. Their effect is reduced by taking the mean of many readings. Which is/are correct?",
  "Both 1 and 2", "1 only", "2 only", "Neither 1 nor 2",
  "Random errors come from unknown, changing causes, so calibration cannot remove them; averaging many readings reduces them → ==both are correct==.\n"
  "• Systematic errors → removed by calibration/correction\n• Random errors → treated statistically")

Q("A change in an instrument reading caused by a rise in room temperature or by a stray magnetic field is an example of",
  "environmental error", "gross error", "random error", "observational error",
  "Effects of temperature, humidity, pressure, and external electric or magnetic fields are ==environmental errors== (a type of systematic error).\n"
  "Remedies: shielding, air-conditioning, compensation.\n"
  "• Systematic errors: instrumental, environmental, observational")

Q("Parallax error in reading an analog meter is reduced by providing",
  "a mirror strip below a knife-edge pointer", "a swamping resistor", "eddy-current damping", "a taut-band suspension",
  "When the pointer and its image in the ==mirror== coincide, the eye is exactly above the pointer, so parallax is removed.\n"
  "• Parallax → observational error\n• Knife-edge pointer + mirror scale")

Q("The loading effect of a voltmeter on a circuit is least when the voltmeter resistance is",
  "very high compared with the circuit resistance", "equal to the circuit resistance",
  "very low compared with the circuit resistance", "equal to the source resistance",
  "A voltmeter draws less current when its resistance is ==very high==, so it disturbs the circuit least.\n"
  "An ammeter, on the other hand, should have very low resistance.\n"
  "• Voltmeter → high R  • Ammeter → low R")

Q("Most indicating instruments are designed with a damping ratio of about",
  "0.6 to 0.8 (slightly under-damped)", "zero", "1.5 to 2 (over-damped)", "exactly 5",
  "A damping ratio of about ==0.6–0.8== gives a quick response with only a small overshoot.\n"
  "Under-damping → oscillation; heavy over-damping → sluggish pointer.\n"
  "• Critical damping ζ = 1\n• Practical choice: slightly less than critical")

Q("Measuring lag of an instrument is",
  "the delay in its response to a change in the measured quantity", "the difference between the true and measured value",
  "the smallest change it can detect", "the shift of its zero with time",
  "==Measuring lag== is the retardation (delay) in the instrument's response — a dynamic characteristic.\n"
  "Speed of response, fidelity, lag and dynamic error are the dynamic characteristics.\n"
  "• Lag → delay  • Fidelity → faithful reproduction of changes")

Q("Zero drift of an instrument means that",
  "the whole calibration shifts by the same amount", "the sensitivity changes but the zero stays fixed",
  "the pointer oscillates about the final value", "the scale becomes non-linear",
  "In ==zero drift== every reading is shifted by the same amount (e.g., due to a slipped pointer or warming up).\n"
  "In span (sensitivity) drift the slope of the calibration curve changes.\n"
  "• Zero drift → offset  • Span drift → change of slope")

Q("Calibration of a measuring instrument means",
  "comparing it with a standard of higher accuracy and recording or correcting its errors",
  "adjusting the pointer to zero before use", "increasing the range of the instrument", "replacing worn-out parts",
  "==Calibration== checks the readings against a more accurate standard (traceable to national standards) and gives corrections.\n"
  "• Calibration → traceability to primary standards")

Q("A voltmeter reads 99 V when the true value is 100 V. Its relative accuracy is",
  "99 %", "1 %", "−1 %", "101 %",
  "Relative error = (99 − 100)/100 = −1 %. Relative accuracy = 1 − |error| = ==99 %==.\n"
  "• Accuracy (%) = 100 − |% error|")

Q("Match the units: (a) tesla (b) weber (c) henry (d) siemens with (1) inductance (2) magnetic flux density (3) conductance (4) magnetic flux.",
  "a-2, b-4, c-1, d-3", "a-4, b-2, c-1, d-3", "a-2, b-4, c-3, d-1", "a-1, b-3, c-2, d-4",
  "Tesla → flux density (Wb/m^{2}); weber → flux; henry → inductance; siemens → conductance. Answer: ==a-2, b-4, c-1, d-3==.\n"
  "• 1 T = 1 Wb/m^{2}\n• 1 S = 1/Ω")

Q("The ability of an instrument to give the same reading again and again for the same input is called",
  "repeatability (precision)", "accuracy", "linearity", "range",
  "Giving the same output for repeated identical inputs is ==repeatability==, a measure of precision.\n"
  "An instrument can be repeatable yet inaccurate if it has a fixed error.\n"
  "• Repeatability → precision\n• Accuracy needs calibration")

Q("An instrument has a range of −10 V to +50 V. Its span is",
  "60 V", "50 V", "40 V", "−10 V",
  "Span = upper limit − lower limit = 50 − (−10) = ==60 V==.\n"
  "• Range → the limits (−10 V to +50 V)\n• Span → their difference")

# ============================================================ Chapter 2
chapter(2, "Indicating Instruments: Current, Voltage & Resistance",
        "Deflecting, controlling and damping torques, PMMC, moving-iron, electrodynamometer, electrostatic, thermocouple and rectifier instruments, "
        "shunts and multipliers, multimeters, ohmmeters and megger")

Q("The two-range voltmeter shown uses a 1 mA, 100 Ω movement M. The value of R₂ needed for the 50 V range is",
  "40 kΩ", "50 kΩ", "49.9 kΩ", "9.9 kΩ",
  "Total resistance for 10 V = 10/1 mA = 10 kΩ; for 50 V = 50 kΩ.\n"
  "R₂ = 50 kΩ − 10 kΩ = ==40 kΩ== (and R₁ = 10 kΩ − 100 Ω = 9.9 kΩ).\n"
  "• Total R = V_{range}/I_{fsd}\n• Each step adds (V_{2} − V_{1})/I_{fsd}", fig="i_mult")

Q("In the series ohmmeter shown, R₁ is set so that the meter reads full scale when A and B are shorted. The resistance R_{x} that gives half-scale deflection is",
  "3 kΩ", "1.5 kΩ", "6 kΩ", "300 Ω",
  "Internal resistance = 3 V / 1 mA = 3 kΩ. Half-scale current (0.5 mA) needs total 6 kΩ, so R_{x} = ==3 kΩ==.\n"
  "Tip: The half-scale reading of a series ohmmeter equals its internal resistance.\n"
  "• Series ohmmeter: zero at full scale, ∞ at zero deflection\n• R_{half} = R_{internal}", fig="i_ohm")

Q("The graph shows deflection θ against current I for two instruments. Curve A (uniform scale) is typical of a",
  "PMMC instrument", "moving-iron instrument", "hot-wire instrument", "electrostatic voltmeter",
  "In a PMMC instrument T_{d} = NBAI ∝ I, so θ ∝ I → uniform scale → ==curve A==.\n"
  "Curve B (θ ∝ I^{2}) is the square law of moving-iron, hot-wire and thermocouple instruments.\n"
  "• PMMC → linear, uniform scale\n• Square-law instruments → crowded at the start", fig="i_curves")

Q("The full-wave rectifier voltmeter shown uses a 1 mA PMMC movement (DC sensitivity 1 kΩ/V). Its sensitivity on AC (RMS) is",
  "900 Ω/V", "1000 Ω/V", "450 Ω/V", "1.11 kΩ/V",
  "With full-wave rectification, I_{av} = 0.9 V_{rms}/R. So for the same deflection the AC sensitivity is 0.9 × DC sensitivity = ==900 Ω/V==.\n"
  "Half-wave rectification gives 0.45 × DC sensitivity.\n"
  "• Full-wave: S_{ac} = 0.9 S_{dc}\n• Half-wave: S_{ac} = 0.45 S_{dc}", fig="i_rect")

Q("The meter M shown (10 mA, 5 Ω) is to be used as a 0–1 A ammeter. The shunt resistance R_{sh} is about",
  "0.05 Ω", "0.5 Ω", "5 Ω", "0.005 Ω",
  "Voltage across meter at full scale = 10 mA × 5 Ω = 0.05 V.\n"
  "Shunt current = 1 − 0.01 = 0.99 A → R_{sh} = 0.05/0.99 ≈ ==0.05 Ω==.\n"
  "• R_{sh} = R_{m}/(m − 1), m = I/I_{m} = 100\n• Shunt is made of manganin", fig="i_shunt")

Q("A meter of 99 Ω resistance is shunted by a 1 Ω resistor. The multiplying power of the shunt is",
  "100", "99", "1/100", "10",
  "m = 1 + R_{m}/R_{sh} = 1 + 99/1 = ==100==. A 1 mA meter would then read 100 mA full scale.\n"
  "• m = 1 + R_{m}/R_{sh}")

Q("A voltmeter uses a 25 μA movement. On its 10 V range, the total voltmeter resistance is",
  "400 kΩ", "40 kΩ", "250 kΩ", "4 MΩ",
  "Sensitivity = 1/25 μA = 40 kΩ/V. Resistance = 40 kΩ/V × 10 V = ==400 kΩ==.\n"
  "• S = 1/I_{fsd} Ω/V\n• R_{V} = S × range")

Q("A moving-iron ammeter has dL/dθ = 5 μH/rad. The deflecting torque when it carries 2 A is",
  "10 μN·m", "20 μN·m", "5 μN·m", "2.5 μN·m",
  "T_{d} = ½ I^{2} dL/dθ = ½ × 4 × 5 μ = ==10 μN·m==.\n"
  "• MI torque ∝ I^{2} → works on AC and DC")

Q("A PMMC instrument has a coil of 100 turns and area 2 cm² in a field of 0.2 T. The deflecting torque at 10 mA is",
  "40 μN·m", "4 μN·m", "400 μN·m", "20 μN·m",
  "T = NBAI = 100 × 0.2 × 2 × 10^{−4} × 0.01 = ==40 × 10^{−6} N·m==.\n"
  "• T_{d} = NBAI = G·I")

Q("The controlling torque in a PMMC instrument is provided by",
  "two phosphor-bronze spiral springs", "gravity", "eddy currents", "air friction",
  "Two spiral hair-springs of ==phosphor bronze==, wound in opposite directions, give the controlling torque and also lead current into the coil.\n"
  "Taut-band suspension is used in very sensitive meters.\n"
  "• Control: springs  • Damping: eddy current (Al former)")

Q("The damping torque in a moving-iron instrument is usually obtained by",
  "air friction (a vane moving in a closed chamber)", "eddy currents in an aluminium former",
  "fluid friction in oil", "a permanent magnet acting on the pointer",
  "MI instruments use ==air-friction (pneumatic) damping==; eddy-current damping needs a permanent magnet, which would disturb the weak operating field.\n"
  "• PMMC → eddy-current damping\n• MI → air-friction damping")

Q("The error of a moving-iron voltmeter at higher frequencies, due to the coil inductance, is compensated by",
  "a capacitor connected across part of the series resistance", "a swamping resistance in series with the coil",
  "a second iron vane", "magnetic shielding",
  "At high frequency the coil reactance rises and the meter reads low. A ==capacitor across the series (multiplier) resistance== lowers the impedance and corrects it.\n"
  "• Frequency error in MI voltmeters → shunt capacitor\n• Hysteresis error → nickel-iron alloy vanes")

Q("Electrodynamometer instruments have a low sensitivity mainly because",
  "their operating magnetic field (air-cored fixed coils) is weak", "they use permanent magnets",
  "they have a uniform scale", "they work on DC only",
  "The fixed coils have no iron core, so the field is only about 0.005–0.006 T — ==a weak field== gives a small torque/weight ratio.\n"
  "• Hence more power consumption than PMMC\n• Shielding needed against stray fields")
Q("A thermocouple-type ammeter is mainly used to measure",
  "high-frequency (RF) currents, reading the true RMS value", "direct currents only", "very large power-frequency currents", "charge",
  "The heater-thermocouple responds to the heating effect, so it reads ==true RMS== values and works up to very high frequencies.\n"
  "Its scale is square-law (non-uniform).\n"
  "• Thermocouple meter → RF current, true RMS\n• Square-law scale")

Q("Electrostatic voltmeters are preferred for high-voltage measurement because they",
  "draw no current on DC and very little on AC", "have a uniform scale", "are cheapest", "measure current also",
  "The moving plates form a capacitor, so ==no current flows on DC== and very little on AC — no loading and no power loss.\n"
  "• Electrostatic → voltage only, AC and DC, square-law scale")

Q("An electrodynamometer wattmeter has a uniform scale because its deflection is proportional to",
  "V I cos φ", "I^{2}", "V^{2}", "1/I",
  "T_{d} ∝ i_{1} i_{2} → average torque ∝ ==V I cos φ== (power), which is linear → uniform scale.\n"
  "As an ammeter or voltmeter (coils in series), T ∝ I^{2} → non-uniform scale.\n"
  "• Dynamometer: transfer instrument (same calibration for AC and DC)")

Q("An instrument with gravity control must be",
  "used in a vertical position", "used in a horizontal position", "used only on DC", "fitted with spiral springs as well",
  "The control weight works only when the moving system is ==vertical==; the scale is also non-uniform (sin θ law).\n"
  "• Gravity control → cheap, no fatigue, but must be vertical\n• Spring control → any position, uniform with PMMC")

Q("The main advantage of a taut-band suspension over pivot-and-jewel bearings is",
  "no friction, so higher sensitivity", "higher current rating", "lower cost", "use on AC only",
  "The moving coil hangs on two thin metal ribbons, so there is ==no bearing friction==; the ribbons also give controlling torque.\n"
  "• Taut band → very sensitive galvanometers and multimeters")

Q("In an ohmmeter of the shunt type, the scale reads zero ohms at",
  "the left-hand end (zero deflection)", "the right-hand end (full scale)", "half scale", "the centre",
  "In a shunt ohmmeter R_{x} is across the meter: R_{x} = 0 shorts the meter → ==zero deflection = 0 Ω==; R_{x} open → full scale.\n"
  "It is used for low resistances.\n"
  "• Series type: 0 Ω at full scale (right)\n• Shunt type: 0 Ω at the left")

Q("A megger gives a reading that is practically independent of the speed of its hand-driven generator because",
  "it is a ratio-type (cross-coil) instrument with no control springs", "the generator gives a constant voltage at any speed",
  "it uses a permanent magnet only", "its pointer is critically damped",
  "The deflection depends on the ratio of currents in the deflecting and controlling coils, so it ==does not depend on the applied voltage== or speed.\n"
  "Typical test voltages: 500 V, 1000 V, 2500 V.\n"
  "• Megger → insulation resistance\n• Two coils at an angle, no springs")

Q("A ballistic galvanometer is used to measure",
  "the quantity of electricity (charge) in a short pulse", "a steady direct current", "a high-frequency voltage", "power",
  "Its first throw is proportional to the ==charge== passed: θ₁ ∝ Q. It has a long period and very little damping.\n"
  "• Ballistic galvanometer → charge, flux (with search coil)")

Q("A rectifier-type AC voltmeter uses",
  "a PMMC movement with a diode bridge", "a moving-iron movement with a diode bridge", "an electrodynamometer with a capacitor", "a thermocouple and a PMMC meter",
  "A diode bridge converts AC to unidirectional current, which the ==PMMC movement== responds to (average value), with the scale marked in RMS for sine waves.\n"
  "• Reads correctly only for sinusoidal waveforms (form factor 1.11)")

Q("An average-responding voltmeter calibrated in RMS for sine waves is used to measure a triangular wave (form factor 1.155). Its reading is",
  "about 4 % low", "about 4 % high", "correct", "about 11 % high",
  "The meter multiplies the average by 1.11 instead of 1.155.\n"
  "Reading/true = 1.11/1.155 ≈ 0.96 → ==about 4 % low==.\n"
  "• Use a true RMS meter for non-sinusoidal waveforms\n• Sine: FF = 1.11; triangle: 1.155; square: 1")

Q("Moving-iron instruments of the repulsion type have",
  "two iron pieces (vanes) magnetised with the same polarity", "one soft-iron piece attracted into a coil",
  "a permanent magnet and a moving coil", "a disc rotated by eddy currents",
  "In the repulsion type, the fixed and moving vanes are magnetised with ==the same polarity== and repel each other, whatever the current direction.\n"
  "• Attraction type: iron is drawn into the coil\n• Both work on AC and DC")

Q("Consider the following statements about PMMC instruments: 1. They have a uniform scale. 2. They can be used directly on AC. 3. They have high sensitivity and low power consumption. Which are correct?",
  "1 and 3 only", "1, 2 and 3", "2 and 3 only", "1 and 2 only",
  "PMMC: uniform scale ✓, high sensitivity and low power ✓, but on AC the average torque is zero, so it ==cannot be used directly on AC== (needs a rectifier).\n"
  "• PMMC → DC only (directly)\n• Errors: ageing of magnet and springs, temperature")

Q("Match the instrument with its main use: (a) PMMC (b) Moving iron (c) Electrodynamometer (d) Induction type, with (1) AC energy meter (2) wattmeter (3) DC ammeter/voltmeter (4) cheap AC/DC ammeter.",
  "a-3, b-4, c-2, d-1", "a-4, b-3, c-2, d-1", "a-3, b-4, c-1, d-2", "a-2, b-4, c-3, d-1",
  "PMMC → precision DC meters; MI → robust, cheap AC/DC meters; dynamometer → wattmeter; induction → energy meter. Answer: ==a-3, b-4, c-2, d-1==.\n"
  "• Induction instruments work on AC only")

Q("When measuring a voltage across a high-resistance circuit with an analog multimeter, the loading error is least on the",
  "highest voltage range that still gives a readable deflection", "lowest voltage range", "current range", "ohms range",
  "Meter resistance = sensitivity (Ω/V) × range, so ==a higher range gives a higher meter resistance== and less loading (but a smaller deflection).\n"
  "• Compromise: highest range with a readable deflection")
Q("The 'ohms zero' adjustment of a multimeter must be reset from time to time mainly to compensate for",
  "the fall in the internal battery voltage with age", "changes in the test-lead colour", "the frequency of the supply", "wear of the pointer",
  "As the cell voltage falls, full-scale deflection with shorted leads is no longer reached; the ==zero-ohm adjustment== restores it.\n"
  "• Always short the leads and set zero before reading resistance\n• Never measure resistance in a live circuit")
Q("The pointer of an indicating instrument comes to rest when",
  "the controlling torque equals the deflecting torque", "the damping torque equals the deflecting torque",
  "the damping torque becomes maximum", "the controlling torque becomes zero",
  "At the final position ==T_{c} = T_{d}==. Damping torque exists only while the pointer moves and becomes zero at rest.\n"
  "• Three torques: deflecting, controlling, damping")

Q("A half-wave rectified sine wave with a peak of 31.4 V is applied to a PMMC voltmeter. The meter reads",
  "10 V", "22.2 V", "15.7 V", "31.4 V",
  "A PMMC meter reads the average value. For half-wave, V_{av} = V_{m}/π = 31.4/3.14 = ==10 V==.\n"
  "• PMMC → average value\n• Full-wave: V_{av} = 2V_{m}/π")

# ============================================================ Chapter 3
chapter(3, "Power, Power Factor, Energy & Instrument Transformers",
        "Wattmeters, power in single- and three-phase circuits, two-wattmeter method, power factor and frequency meters, "
        "phase sequence indicators, energy meters and their adjustments, current and potential transformers")

Q("Three-phase power is measured by the two-wattmeter method shown. The total power taken by the load is",
  "5 kW", "9 kW", "7 kW", "−5 kW",
  "Total power = W₁ + W₂ = 7 + (−2) = ==5 kW==.\n"
  "A negative reading means the load power factor is below 0.5 (the coil is reversed to read it).\n"
  "• P = W₁ + W₂\n• Q = √3 (W₁ − W₂)", fig="w_2w")

Q("The wattmeter shown is connected through a 200/5 A CT and a 6600/110 V PT and reads 250 W. The power in the line is",
  "600 kW", "60 kW", "10 kW", "6 MW",
  "Multiplying factor = CT ratio × PT ratio = 40 × 60 = 2400.\n"
  "Power = 250 × 2400 = ==600 kW==.\n"
  "• Actual power = reading × CT ratio × PT ratio", fig="w_ctpt")

Q("In the induction-type energy meter shown, the part marked X is a permanent magnet. Its purpose is to provide",
  "the braking torque", "the driving torque", "the friction compensation", "the creep prevention",
  "The ==braking magnet== induces eddy currents in the moving disc, giving a braking torque ∝ speed, so the speed becomes proportional to power.\n"
  "Its position is adjusted to calibrate the meter at full load.\n"
  "• Driving system: shunt + series magnets\n• Braking system: permanent magnet near the disc edge", fig="w_meter")

Q("In the circuit shown, the load takes 10 A at 0.5 power factor lagging from 230 V. The wattmeter reads",
  "1150 W", "2300 W", "1990 W", "4600 W",
  "Reading = V I cos φ = 230 × 10 × 0.5 = ==1150 W==.\n"
  "• Wattmeter reads V I cos φ\n• CC in series, PC in parallel with the load", fig="w_1w")

Q("The bar-primary CT shown has a ratio of 400/5 A. The number of turns on its secondary is",
  "80", "400", "5", "40",
  "N₂/N₁ = I₁/I₂ = 400/5 = 80. With a single-turn (bar) primary, N₂ = ==80 turns==.\n"
  "• CT: N₁ I₁ = N₂ I₂\n• Standard secondary currents: 5 A and 1 A", fig="w_ct")

Q("By Blondel's theorem, the minimum number of wattmeters needed to measure power in an n-wire system is",
  "n − 1", "n", "n + 1", "2n",
  "Power in an n-conductor system can be measured with ==n − 1 wattmeters==, taking one conductor as the common point.\n"
  "3-phase 3-wire → 2 wattmeters; 3-phase 4-wire → 3 wattmeters.\n"
  "• Blondel's theorem: n − 1")

Q("In a balanced three-phase star load, a single wattmeter (current coil in one line, pressure coil between that line and neutral) reads 2 kW. The total power is",
  "6 kW", "2 kW", "3.46 kW", "4 kW",
  "The wattmeter measures one phase power. Total = 3 × 2 = ==6 kW== (balanced load).\n"
  "• Balanced load: P = 3 × one-phase reading")

Q("An energy meter with a constant of 3000 rev/kWh makes 50 revolutions in 1 minute. The load is",
  "1 kW", "3 kW", "0.5 kW", "2 kW",
  "Energy in 1 minute = 50/3000 kWh. Power = (50/3000) × 60 = ==1 kW==.\n"
  "• P (kW) = rev × 3600 / (K × t in seconds)")

Q("An energy meter of constant 600 rev/kWh should make 300 revolutions for a test load of 1 kW for 30 minutes. It actually makes 306 revolutions. Its error is",
  "+2 %", "−2 %", "+6 %", "−1.96 %",
  "Error = (306 − 300)/300 × 100 = ==+2 %== (meter runs fast).\n"
  "• % error = (registered − true)/true × 100")

Q("When the load current is small, the preferred connection of a wattmeter is",
  "current coil next to the load and pressure coil across the supply", "pressure coil next to the load and current coil on the supply side",
  "pressure coil in series with the load", "current coil across the supply",
  "With the CC next to the load the error is the CC copper loss (I^{2}R_{c}), which is ==negligible for small currents==.\n"
  "For heavy currents, connect the PC across the load instead.\n"
  "• Low current → PC on supply side\n• High current → PC on load side")

Q("A compensated wattmeter has a compensating coil connected",
  "in series with the pressure coil and wound with the current coil", "in parallel with the current coil",
  "in series with the current coil only", "across the supply",
  "The compensating coil carries the PC current and is wound ==along with the current coil== in opposition, cancelling the error due to PC current.\n"
  "• Removes PC current error\n• Used in LPF wattmeters")

Q("A large non-inductive resistance is connected in series with the pressure coil of a wattmeter so that",
  "the pressure-coil current is nearly in phase with the voltage", "the current coil is protected",
  "the meter reads reactive power", "the controlling torque increases",
  "A highly resistive PC circuit makes its current ==in phase with V==, so the torque is ∝ V I cos φ. PC inductance would cause error at low pf.\n"
  "• Error due to PC inductance → reads high on lagging pf")
Q("In an induction-type energy meter, the braking torque is proportional to",
  "the speed of the disc", "the square of the load current", "the supply voltage", "the power factor",
  "Eddy currents induced by the braking magnet ∝ disc speed, so ==braking torque ∝ speed==.\n"
  "At steady speed, driving torque (∝ power) = braking torque → speed ∝ power.\n"
  "• Revolutions counted ∝ energy")
Q("Friction in an induction energy meter is compensated by",
  "a light-load adjustment (shading loop) on the shunt magnet", "moving the braking magnet",
  "drilling holes in the disc", "increasing the series-magnet turns",
  "A small shading loop on the shunt magnet gives a ==small constant forward torque== that just balances friction (light-load adjustment).\n"
  "• Creep → stopped by holes or iron hook on the spindle")

Q("A maximum demand indicator of the Merz–Price type records",
  "the highest average power demanded over a fixed demand period (e.g., 30 minutes)",
  "the instantaneous peak current", "the total energy consumed", "the lowest power factor",
  "It records the ==maximum average demand== in a demand interval (15 or 30 min), used for MD-based tariffs.\n"
  "• MD indicator → kW (or kVA) demand charges")

Q("A reactive energy (kVArh) meter is basically an induction energy meter in which",
  "the pressure-coil flux is shifted by an extra 90°", "the current coil is removed", "the braking magnet is removed", "the disc is made of iron",
  "kVArh needs V I sin φ, so the voltage-coil flux is given an ==extra 90° phase shift== (using phase-shifting circuits or cross connection).\n"
  "• kWh → V I cos φ\n• kVArh → V I sin φ")
Q("A three-phase, two-element wattmeter consists of",
  "two separate driving elements acting on a common spindle, so it reads the total power directly",
  "one current coil and two pressure coils on separate spindles", "two wattmeters whose readings must be added by hand", "a single element connected in the neutral",
  "The torques of ==two elements on a common spindle== add, so the single pointer shows W₁ + W₂ (total 3-phase power).\n"
  "• Same principle as the two-wattmeter method")
Q("The rotating disc of an induction-type energy meter is made of",
  "aluminium", "soft iron", "copper-nickel alloy", "silicon steel",
  "==Aluminium== is light and a good conductor, so eddy currents are strong while the moving system stays light.\n"
  "• Light disc → low friction, good sensitivity")
Q("A rotating-type phase sequence indicator works like",
  "a small three-phase induction motor whose direction of rotation shows the sequence", "a single-phase wattmeter",
  "an electrostatic voltmeter", "a vibrating-reed meter",
  "Its three coils set up a rotating field; the disc turns ==in the direction of the phase sequence== (RYB or RBY).\n"
  "• Static type uses two lamps and a capacitor (or inductor)")

Q("Capacitor voltage transformers (CVTs) are used on EHV lines because they",
  "are cheaper than electromagnetic PTs at very high voltage and can also couple carrier (PLC) signals", "measure current as well",
  "need no secondary winding", "give zero ratio error at all burdens",
  "A capacitor divider steps the voltage down first; this is ==economical at EHV== and the same capacitors serve as coupling capacitors for power-line carrier communication.\n"
  "• CVT → 132 kV and above")
Q("The standard secondary voltage of a potential transformer in India is",
  "110 V", "230 V", "5 V", "1 V",
  "PT secondaries are rated ==110 V== (line), so standard 110 V meters and relays can be used.\n"
  "• CT secondary: 5 A or 1 A\n• PT secondary: 110 V")

Q("Ratio and phase-angle errors in a current transformer are mainly caused by",
  "the magnetising and core-loss (exciting) current", "the secondary winding resistance only",
  "the high primary voltage", "the frequency of the supply only",
  "Part of the primary ampere-turns is used to magnetise the core and supply core losses, so I₂ is not exactly I₁/n → ==exciting current== causes both errors.\n"
  "Remedy: high-permeability, low-loss cores (nickel-iron), low burden.\n"
  "• Error ∝ exciting current")

Q("The burden of a current transformer should be",
  "kept within its rated VA, as more burden increases the errors", "as high as possible",
  "zero at all times", "connected in series with the primary",
  "A larger burden needs a larger secondary EMF → more flux → more exciting current → ==more ratio and phase errors==.\n"
  "• Burden in VA at rated secondary current")

Q("Consider the following statements about current transformers: 1. The primary current is decided by the load, not by the CT burden. 2. The CT secondary is nearly short-circuited by the ammeter. Which is/are correct?",
  "Both 1 and 2", "1 only", "2 only", "Neither 1 nor 2",
  "The CT primary is in series with the line, so its current is fixed by the load; the low-resistance ammeter/relay coils nearly short the secondary → ==both are correct==.\n"
  "• CT works as a series transformer\n• PT works as a shunt transformer")

Q("In a single-phase induction energy meter, the speed of the disc is proportional to",
  "the true (active) power of the load", "the apparent power", "the reactive power", "the supply frequency only",
  "Driving torque ∝ V I cos φ and braking torque ∝ speed, so ==speed ∝ active power==, and total revolutions ∝ energy.\n"
  "• Meter constant K = revolutions per kWh")
Q("The reactive power of a balanced three-phase load measured by the two-wattmeter method, with readings W₁ = 5 kW and W₂ = 3 kW, is",
  "3.46 kVAR", "8 kVAR", "2 kVAR", "13.9 kVAR",
  "Q = √3 (W₁ − W₂) = 1.732 × 2 = ==3.46 kVAR==.\n"
  "• Q = √3 (W₁ − W₂)\n• tan φ = √3 (W₁ − W₂)/(W₁ + W₂)")

Q("In the two-wattmeter method, if the power factor of a balanced load falls below 0.5,",
  "one wattmeter reads negative", "both wattmeters read zero", "both readings become equal", "the total power becomes negative",
  "W₂ ∝ cos(30° + φ). For φ > 60° (pf < 0.5) this becomes negative → ==one wattmeter reads negative== and its PC or CC is reversed to read it.\n"
  "• pf = 1: W₁ = W₂  • pf = 0.5: one reads zero  • pf < 0.5: one negative")

Q("In a clamp-on (tong-tester) ammeter, the current-carrying conductor acts as",
  "the single-turn primary of a current transformer", "the secondary of a potential transformer",
  "the moving coil of a PMMC instrument", "the shunt of an ammeter",
  "The split core is clamped around the conductor, which forms the ==single-turn primary== of a CT; the meter reads the secondary current.\n"
  "• Current measured without breaking the circuit\n• DC clamp meters use a Hall sensor")

Q("A smart energy meter with time-of-day (ToD) metering is useful because it",
  "records energy separately in peak and off-peak hours so that different tariffs can be charged",
  "measures only reactive energy", "works without any supply", "eliminates the need for CTs on HT lines",
  "ToD metering stores energy in ==separate time slots==, so utilities can charge more in peak hours and less in off-peak hours.\n"
  "• Encourages shifting load to off-peak hours")

Q("A metering CT is given a low instrument security factor (ISF) so that, during a heavy fault current,",
  "the CT core saturates and protects the connected meters", "the CT gives a very accurate output", "the CT secondary opens automatically", "the meter reads the fault current exactly",
  "A metering CT is made to ==saturate at a few times rated current==, limiting the secondary current and protecting the meters. Protection CTs must not saturate, so they have a high accuracy-limit factor.\n"
  "• Metering CT → low ISF (e.g., < 5)\n• Protection CT → high accuracy-limit factor (e.g., 5P10)")

# ============================================================ Chapter 4
chapter(4, "Bridges & Measurement of R, L, C and Frequency",
        "Measurement of low, medium and high resistance, Wheatstone and Kelvin double bridges, potentiometer, megger and earth tester, "
        "AC bridges (Maxwell, Hay, Anderson, Owen, De Sauty, Schering, Wien), detectors, Q-meter and frequency measurement")

Q("The Wheatstone bridge shown is balanced (no current in G). The unknown resistance X is",
  "350 Ω", "3.5 Ω", "35 Ω", "3500 Ω",
  "At balance P/Q = R/X → X = R × Q/P = 35 × 100/10 = ==350 Ω==.\n"
  "• Balance: P/Q = R/X\n• Suits medium resistances (1 Ω to 100 kΩ)", fig="b_wh")

Q("The Maxwell inductance–capacitance bridge shown is balanced. The values of L_{x} and R_{x} are",
  "0.1 H and 200 Ω", "0.2 H and 100 Ω", "0.1 H and 400 Ω", "0.25 H and 200 Ω",
  "L_{x} = R₂R₃C₁ = 400 × 500 × 0.5 × 10^{−6} = ==0.1 H==.\n"
  "R_{x} = R₂R₃/R₁ = 400 × 500/1000 = ==200 Ω==.\n"
  "• Maxwell L–C: L = R₂R₃C₁, R = R₂R₃/R₁\n• Best for medium-Q coils (1 < Q < 10)", fig="b_max")

Q("The Schering bridge shown is balanced. The unknown capacitance C_{x} is",
  "50 pF", "200 pF", "100 pF", "500 pF",
  "C_{x} = C₂ × R₄/R₃ = 100 pF × 500/1000 = ==50 pF==.\n"
  "Also r_{x} = R₃C₄/C₂ and dissipation factor D = ωC₄R₄.\n"
  "• Schering → capacitance and loss angle (dielectric loss)\n• Used at high voltage for insulation testing", fig="b_sch")

Q("The Wien bridge shown balances at a frequency of about",
  "159 Hz", "1 kHz", "50 Hz", "318 Hz",
  "With equal R and C in both arms, balance occurs at f = 1/(2πRC) = 1/(2π × 10^{3} × 10^{−6}) = 1000/6.28 ≈ ==159 Hz==, and R₃ = 2R₄.\n"
  "• Wien bridge → frequency measurement, harmonic distortion analysers\n• f = 1/(2πRC)", fig="b_wien")

Q("In the Kelvin double bridge shown, the inner ratio p/q is kept equal to the outer ratio P/Q so that",
  "the effect of the link (connecting lead) resistance r is eliminated", "the galvanometer becomes more sensitive",
  "the battery current is reduced", "it can measure inductance also",
  "With p/q = P/Q, the link resistance r drops out of the balance equation: R = S·P/Q → ==effect of r is eliminated==.\n"
  "• Kelvin double bridge → low resistances (about 1 μΩ to 1 Ω)\n• Uses four-terminal resistors", fig="b_kelvin")

Q("Low-value standard resistors are made with four terminals (two current and two potential terminals) so that",
  "contact and lead resistances are kept out of the measured value", "they can carry AC also",
  "their temperature coefficient becomes zero", "they can be used as shunts only",
  "Current enters through the current terminals; the voltage is taken across the potential terminals, so ==contact and lead resistances are excluded==.\n"
  "• Used in Kelvin double bridge and potentiometer methods")
Q("In the loss-of-charge method, a 1 μF capacitor discharging through a high resistance R falls to 36.8 % of its initial voltage in 100 s. R is",
  "100 MΩ", "10 MΩ", "1 MΩ", "1000 MΩ",
  "v = V e^{−t/RC}; 36.8 % means t = RC. So R = t/C = 100/10^{−6} = ==100 MΩ==.\n"
  "• Loss of charge → very high resistance (insulation)\n• R = t / [C ln(V/v)]")

Q("A potentiometer wire is standardised with a 1.0186 V standard cell balanced at 509.3 cm. An unknown EMF balances at 600 cm. The unknown EMF is",
  "1.2 V", "1.0186 V", "0.6 V", "2 V",
  "Potential gradient = 1.0186/509.3 = 0.002 V/cm.\n"
  "Unknown EMF = 600 × 0.002 = ==1.2 V==.\n"
  "• Potentiometer draws no current at balance → very accurate\n• Weston standard cell: 1.0186 V")

Q("A DC potentiometer is very accurate because",
  "at balance no current is drawn from the source being measured", "it uses a highly sensitive PMMC meter",
  "it works with very high voltage", "its wire has zero resistance",
  "It is a ==null method==: at balance the galvanometer current is zero, so the source's internal resistance causes no drop.\n"
  "• Used to calibrate voltmeters, ammeters and wattmeters")

Q("Hay's bridge balances at ω = 5000 rad/s with C₄ = 0.1 μF and R₄ = 100 Ω in the standard arm. The Q-factor of the coil is",
  "20", "10", "50", "0.05",
  "For Hay's bridge Q = 1/(ωC₄R₄) = 1/(5000 × 10^{−7} × 100) = 1/0.05 = ==20==.\n"
  "• Hay's bridge → high-Q coils (Q > 10)\n• Series R–C in the standard arm")

Q("A Schering bridge balances at ω = 1000 rad/s with R₄ = 100 Ω and C₄ = 0.1 μF. The dissipation factor of the capacitor is",
  "0.01", "0.1", "0.001", "10",
  "D = ωC₄R₄ = 1000 × 10^{−7} × 100 = ==0.01==.\n"
  "• D = tan δ (loss angle)\n• A good capacitor has a very small D")

Q("A coil in a Q-meter is tuned to resonance with 20 mV injected in the circuit. The voltmeter across the tuning capacitor reads 2 V. The Q of the coil is",
  "100", "10", "40", "1000",
  "At series resonance, V_{C} = Q × V_{injected} → Q = 2/0.02 = ==100==.\n"
  "• Q-meter works on series resonance\n• Q = V_{C}/E")

Q("The Owen bridge is preferred for measuring inductance over a wide range because",
  "its balance is independent of frequency and needs only a variable resistor and a fixed capacitor",
  "it measures capacitance also at high voltage", "it does not need any detector", "it works only at DC",
  "Owen's bridge uses standard capacitors and gives balance equations ==independent of frequency==, covering a wide range of inductance.\n"
  "• Owen → wide-range inductance (also incremental inductance)")

Q("The bridge commonly used for measuring mutual inductance is the",
  "Heaviside–Campbell bridge", "Wien bridge", "De Sauty bridge", "Kelvin double bridge",
  "The ==Heaviside–Campbell== equal-ratio bridge (or Carey Foster bridge) measures mutual inductance.\n"
  "• Wien → frequency  • De Sauty → loss-free capacitors")

Q("The main limitation of the De Sauty bridge is that it",
  "can measure only loss-free (perfect) capacitors", "needs a very high supply voltage", "works only at DC", "cannot measure capacitance",
  "With only resistances and capacitors in simple arms, the De Sauty bridge cannot balance a lossy capacitor — it suits ==perfect capacitors== only.\n"
  "Modified De Sauty or Schering bridge is used for lossy capacitors.\n"
  "• De Sauty: C₁/C₂ = R₂/R₁")

Q("In AC bridges, the Wagner earth device is used to",
  "eliminate the effect of stray capacitances to earth", "increase the supply frequency", "measure earth resistance", "remove harmonics from the source",
  "The ==Wagner earth== brings the detector junction to earth potential, so stray capacitances between the bridge and earth do not upset the balance.\n"
  "• Shielding + Wagner earth → accurate high-frequency bridges")

Q("For an AC bridge working at about 1 kHz (audio range), the most convenient detector is",
  "a pair of headphones (or an electronic null detector)", "a vibration galvanometer", "a ballistic galvanometer", "a moving-iron ammeter",
  "The ear is very sensitive around 1 kHz, so ==headphones== are a simple null detector; vibration galvanometers suit power frequency.\n"
  "• 50 Hz → vibration galvanometer\n• 1 kHz → headphones or tuned amplifier")

Q("To measure a high resistance by the ammeter–voltmeter method, the correct connection is",
  "voltmeter across the series combination of ammeter and R", "voltmeter directly across R, ammeter in the supply line",
  "ammeter across R", "voltmeter in series with R",
  "For high R the ammeter drop is negligible but voltmeter current would be large compared with the current in R, so ==connect the voltmeter across ammeter + R==.\n"
  "• Low R → voltmeter directly across R\n• High R → voltmeter across (A + R)")

Q("An earth tester uses alternating current (via a current reverser) in the soil mainly to avoid",
  "electrolytic polarisation effects", "magnetic saturation of the core", "skin effect in the electrodes", "heating of the soil",
  "Direct current through the moist soil causes ==electrolytic polarisation== (back EMF), giving wrong readings; reversing the current avoids it.\n"
  "• Earth tester → three-terminal method with auxiliary electrodes")

Q("In the substitution method of measuring resistance, the accuracy depends mainly on",
  "the accuracy of the standard variable resistance and steady supply", "the accuracy of the ammeter scale",
  "the resistance of the connecting leads only", "the frequency of the supply",
  "The unknown is replaced by a standard resistor until the ammeter reads the same; the ammeter is only an indicator, so accuracy depends on ==the standard resistor and a steady supply==.\n"
  "• Substitution → medium resistances")
Q("The Anderson bridge is a modification of the",
  "Maxwell inductance–capacitance bridge", "Wien bridge", "Schering bridge", "Kelvin double bridge",
  "Anderson's bridge is a ==modified Maxwell L–C bridge== that measures self-inductance in terms of a standard capacitor; it is accurate even for low-Q coils.\n"
  "• Anderson → precise inductance, low-Q coils")

Q("For a coil with a high Q (Q > 10), the inductance given by Hay's bridge reduces to",
  "L_{x} = R₂R₃C₄, independent of frequency", "L_{x} = R₂R₃/C₄", "L_{x} = C₄/(R₂R₃)", "L_{x} = ωR₂R₃C₄",
  "L_{x} = R₂R₃C₄/(1 + 1/Q^{2}). For Q > 10, 1/Q^{2} < 0.01, so ==L_{x} ≈ R₂R₃C₄==.\n"
  "• Hay's bridge → high-Q coils\n• Maxwell's bridge → medium-Q coils")
Q("Consider the following statements about the Kelvin double bridge: 1. It is used for resistances below 1 Ω. 2. It eliminates the effect of lead and contact resistances. 3. It is an AC bridge for inductance. Which are correct?",
  "1 and 2 only", "1, 2 and 3", "2 and 3 only", "1 and 3 only",
  "The Kelvin double bridge is a ==DC bridge for low resistance== that removes lead/contact resistance effects; it does not measure inductance.\n"
  "• Statements 1 and 2 are correct")

Q("When a Wien bridge is used to measure frequency, the supply should be",
  "a pure sine wave, free from harmonics", "a square wave", "DC with a small ripple", "any waveform, since harmonics do not matter",
  "The bridge balances at only one frequency; harmonics are not balanced and prevent a sharp null, so the source must be ==free from harmonics==.\n"
  "• Same property is used in harmonic distortion analysers")
Q("A metre bridge (slide-wire bridge) balances at 40 cm from the left end when the unknown X is in the left gap and a 30 Ω standard is in the right gap. X is",
  "20 Ω", "45 Ω", "12 Ω", "75 Ω",
  "X/R = l/(100 − l) → X = 30 × 40/60 = ==20 Ω==.\n"
  "• Metre bridge is a form of Wheatstone bridge\n• Best accuracy when balance is near the middle")
Q("For an AC bridge with arm impedances Z₁Z₄ = Z₂Z₃ at balance, if two adjacent arms are pure resistances, the other two adjacent arms must have",
  "impedances of the same nature (both inductive or both capacitive)", "one inductive and one capacitive arm",
  "pure resistances only", "zero impedance",
  "With two adjacent resistive arms, the phase-angle condition needs the other two adjacent arms to have ==the same kind of reactance==.\n"
  "• Opposite arms resistive → other opposite arms must be of opposite nature")

Q("In the fall-of-potential method of earth resistance measurement, the potential electrode is placed at about",
  "62 % of the distance between the earth electrode and the current electrode", "10 % of that distance",
  "exactly at the current electrode", "twice the distance of the current electrode",
  "At about ==62 %== of the distance, the measured value equals the true earth resistance (outside the resistance areas of both electrodes).\n"
  "• Three electrodes: earth under test, potential, current")
Q("A Q-meter coil resonates at 1 MHz with 100 pF. If the frequency is changed to 2 MHz, the capacitance needed for resonance (ignoring self-capacitance) is",
  "25 pF", "50 pF", "200 pF", "400 pF",
  "f ∝ 1/√C. Doubling f needs C to fall by 4 times → 100/4 = ==25 pF==.\n"
  "• f = 1/(2π√(LC))")

Q("Match the instrument with what it measures: (a) Megger (b) Earth tester (c) Kelvin double bridge (d) Q-meter, with (1) earth resistance (2) Q-factor of a coil (3) insulation resistance (4) low resistance.",
  "a-3, b-1, c-4, d-2", "a-1, b-3, c-4, d-2", "a-3, b-1, c-2, d-4", "a-4, b-1, c-3, d-2",
  "Megger → insulation; earth tester → earth resistance; Kelvin double bridge → low resistance; Q-meter → Q. Answer: ==a-3, b-1, c-4, d-2==.\n• Megger: insulation resistance (MΩ) at 500 V–5 kV DC\n• Kelvin double bridge: below 1 Ω")
Q("The Carey Foster slide-wire bridge is used to",
  "compare two nearly equal resistances accurately", "measure insulation resistance", "measure frequency", "measure capacitance at high voltage",
  "It measures the ==small difference between two nearly equal resistances==, using the bridge wire length.\n"
  "• Carey Foster → precise comparison of standards")

# ============================================================ Chapter 5
chapter(5, "Electronic Instruments, Oscilloscopes, Recorders & Displays",
        "Electronic and digital voltmeters, digital multimeters, true RMS meters, frequency counters, spectrum and power quality analysers, "
        "CRO and DSO, Lissajous patterns, strip-chart, X–Y, magnetic and digital data recorders, LED and LCD displays")

Q("The CRO display shown has Volts/div = 5 V and Time/div = 0.5 ms. The frequency and peak value of the signal are",
  "500 Hz and 10 V", "250 Hz and 20 V", "500 Hz and 20 V", "2 kHz and 10 V",
  "One cycle = 4 div × 0.5 ms = 2 ms → f = ==500 Hz==.\n"
  "Peak-to-peak = 4 div × 5 V = 20 V → peak = ==10 V== (RMS ≈ 7.07 V).\n"
  "• T = divisions × time/div\n• V_{p} = (p-p divisions/2) × volts/div", fig="c_cro")

Q("The Lissajous pattern shown is obtained when a 100 Hz signal is applied to the horizontal plates. The frequency of the vertical signal is",
  "150 Hz", "66.7 Hz", "300 Hz", "200 Hz",
  "f_{y}/f_{x} = (number of horizontal tangencies)/(number of vertical tangencies) = 3/2.\n"
  "f_{y} = 100 × 3/2 = ==150 Hz==.\n"
  "• Count where the figure touches the top edge and the side edge\n• Equal frequencies → ellipse, circle or line", fig="c_liss")

Q("To display the digit 4 on the seven-segment display shown, the segments that must be lit are",
  "b, c, f and g", "a, b, c and g", "b, c, e and g", "a, f, g and c",
  "The digit 4 uses the two right segments (b, c), the upper-left (f) and the middle (g) → ==b, c, f, g==.\n"
  "• 8 lights all seven segments\n• 1 uses only b and c", fig="c_seg")

Q("In the block diagram of a digital frequency counter shown, the block X that converts the input signal into clean rectangular pulses is the",
  "Schmitt trigger", "sample-and-hold circuit", "D/A converter", "integrator",
  "A ==Schmitt trigger== squares up the input so that each cycle gives one clean pulse for the counter.\n"
  "The crystal time base opens the main gate for an exact time (e.g., 1 s).\n"
  "• f = count ÷ gate time", fig="c_counter")

Q("A spectrum analyser shows lines at 1, 3, 5 and 7 kHz with amplitudes falling as 1, 1/3, 1/5, 1/7 (as shown). The input signal is most likely a",
  "1 kHz square wave", "1 kHz sine wave", "1 kHz sawtooth wave", "7 kHz square wave",
  "Only ==odd harmonics== with amplitude ∝ 1/n → a square wave whose fundamental is 1 kHz.\n"
  "A sawtooth has all harmonics (1/n); a pure sine has only one line.\n"
  "• Spectrum analyser: amplitude vs frequency", fig="c_spec")

Q("A pulse with a true rise time of 24 ns is viewed on an oscilloscope whose own rise time is 7 ns. The rise time seen on the screen is about",
  "25 ns", "31 ns", "17 ns", "24 ns",
  "Rise times combine as root-sum-square: √(24^{2} + 7^{2}) = √(576 + 49) = √625 = ==25 ns==.\n"
  "• t_{r(scope)} = 0.35/BW\n• Scope should be 3–5 times faster than the signal")
Q("A 3½-digit DVM is used on its 200 mV range. The smallest change it can display is",
  "0.1 mV", "1 mV", "0.01 mV", "10 mV",
  "A 3½-digit meter shows up to 1999 counts. On 200 mV range: 199.9 mV → last digit = ==0.1 mV==.\n"
  "• Resolution = range/2000 for 3½ digits")

Q("A frequency counter counts 1000 cycles during a gate time of 0.1 s. The frequency and the ±1 count error are",
  "10 kHz and ±0.1 %", "1 kHz and ±0.1 %", "10 kHz and ±1 %", "100 kHz and ±0.01 %",
  "f = 1000/0.1 = ==10 kHz==. ±1 count in 1000 = ==±0.1 %==.\n"
  "• Longer gate time → more counts → smaller ±1 count error\n• Low frequencies are better measured as period")

Q("A digital storage oscilloscope samples at 1 MSa/s and stores 10 000 samples. The length of time captured is",
  "10 ms", "1 ms", "100 ms", "10 μs",
  "Time = samples/sample rate = 10 000/10^{6} = ==10 ms==.\n"
  "• Record length = memory depth ÷ sampling rate")

Q("A CRT has deflection plates of length 2 cm, spacing 0.5 cm, screen distance 20 cm and accelerating voltage 1000 V. Its deflection sensitivity is",
  "0.4 mm/V", "4 mm/V", "0.04 mm/V", "2 mm/V",
  "S = L l /(2 d V_{a}) = (0.2 × 0.02)/(2 × 0.005 × 1000) = 0.004/10 = 4 × 10^{−4} m/V = ==0.4 mm/V==.\n"
  "• Higher V_{a} → brighter trace but lower sensitivity")

Q("The crest factor of a waveform is defined as",
  "peak value ÷ RMS value", "RMS value ÷ average value", "average value ÷ peak value", "peak value ÷ average value",
  "Crest factor = ==peak/RMS== (1.414 for a sine wave). Form factor = RMS/average (1.11 for a sine wave).\n"
  "• True RMS meters specify a maximum crest factor")
Q("A function generator in a laboratory typically provides",
  "sine, square and triangular waves over a wide frequency range", "only DC voltages", "only high-voltage pulses", "only a fixed 50 Hz sine wave",
  "A ==function generator== produces sine, square and triangular (often also ramp/pulse) waves with adjustable frequency and amplitude.\n"
  "• Triangle from an integrator, sine by shaping the triangle")
Q("A voltage has a fundamental of 100 V, a 3rd harmonic of 30 V and a 5th harmonic of 40 V (RMS values). Its total harmonic distortion (THD) is",
  "50 %", "70 %", "35 %", "7 %",
  "THD = √(30^{2} + 40^{2})/100 = √2500/100 = 50/100 = ==50 %==.\n"
  "• THD = √(ΣV_{n}^{2})/V_{1}\n• Measured by distortion or power quality analysers")
Q("A ramp-type digital voltmeter converts the unknown voltage into",
  "a time interval, which is measured by counting clock pulses", "a frequency proportional to the square of the voltage",
  "a charge stored on a capacitor only", "a binary code by successive approximation",
  "The ramp starts at a known rate; the gate stays open from the start until the ramp equals V_{in} → ==time ∝ voltage==, counted with a clock.\n"
  "• Simple, but affected by ramp non-linearity and noise")
Q("A digital voltmeter of the successive-approximation type is preferred when",
  "fast conversion is needed", "the best noise rejection is needed", "no reference voltage is available", "very slow signals only are measured",
  "SAR conversion takes only n clock cycles for n bits → ==fast==, with good resolution.\n"
  "• Flash → fastest  • SAR → fast  • Dual-slope → slow but accurate")

Q("The time-base (horizontal) circuit of a CRO produces a",
  "sawtooth voltage", "square wave", "sine wave", "triangular voltage with equal slopes",
  "A ==sawtooth== sweeps the spot at constant speed from left to right and then flies back quickly.\n"
  "• Trigger circuit synchronises the sweep with the signal\n• Blanking hides the flyback")

Q("The trigger level control of a CRO is adjusted to",
  "start every sweep at the same point of the signal, giving a steady display", "change the brightness of the trace",
  "change the vertical gain", "focus the electron beam",
  "When each sweep starts at the same level and slope of the signal, successive traces overlap → ==a stable, stationary waveform==.\n"
  "• Trigger source: internal, external or line\n• Wrong trigger setting → running (unstable) display")

Q("A sampling oscilloscope is used to observe",
  "very high-frequency repetitive signals", "single non-repetitive transients", "DC voltages only", "low-frequency audio signals only",
  "It takes one sample per cycle at a slightly later point each time, rebuilding a ==repetitive high-frequency== waveform at a lower frequency.\n"
  "• Single-shot transients → storage oscilloscope/DSO")

Q("Galvanometer-type (light-beam/UV) oscillographic recorders are used mainly for recording",
  "fast-changing signals up to a few kHz", "very slow DC signals only", "one variable against another", "digital data only",
  "The tiny mirror galvanometer has a very small inertia, so ==fast signals up to a few kHz== can be written on UV-sensitive paper.\n"
  "• Potentiometric recorder → slow signals, high accuracy")
Q("In direct recording on magnetic tape, the playback head output is proportional to",
  "the rate of change of flux, so it rises with frequency and needs equalisation", "the flux itself, so it is flat with frequency",
  "the tape speed only", "the bias current only",
  "Playback EMF e = N dφ/dt ∝ frequency, so the output ==rises with frequency== (and DC gives no output); an equaliser corrects this.\n"
  "• Direct recording → no DC response")
Q("A magnetic tape moves at 0.5 m/s past a head that can record a minimum wavelength of 10 μm. The highest frequency that can be recorded is",
  "50 kHz", "5 kHz", "500 kHz", "20 kHz",
  "f = v/λ = 0.5/(10 × 10^{−6}) = ==50 kHz==.\n"
  "• Higher tape speed → higher bandwidth")

Q("The typical forward voltage drop of a red LED used in displays is about",
  "1.6 to 2 V", "0.3 V", "0.7 V", "5 to 6 V",
  "LED materials such as GaAsP have a larger band gap than silicon, so the forward drop is about ==1.6–2 V== (higher for blue/white LEDs).\n"
  "• A series resistor limits each segment current to about 10–20 mA")
Q("Liquid crystal displays are driven with AC (square wave) rather than DC because DC",
  "causes electrolytic decomposition and shortens the life of the liquid crystal", "does not produce any display", "consumes too much power", "makes the display flicker",
  "A DC voltage causes ==electro-chemical breakdown== of the liquid crystal; an AC drive (tens of Hz) gives long life.\n"
  "• LCD types: dynamic scattering, field-effect (twisted nematic)")

Q("A 5 × 7 dot-matrix display is preferred over a seven-segment display when",
  "letters (alphanumeric characters) must be shown", "only digits 0–9 are needed", "lowest cost is the only need", "no decoder is available",
  "A ==dot matrix== can form all letters and symbols, while seven segments show digits and only a few letters.\n"
  "• 5 × 7 = 35 dots per character")

Q("A strip-chart recorder of the potentiometric (null-balance) type is preferred over the galvanometer type because it",
  "is more accurate and can record slow DC signals with high sensitivity", "responds to very high frequencies",
  "has no moving parts", "needs no power supply",
  "The self-balancing servo gives ==high accuracy and sensitivity== for slowly varying signals (e.g., temperature).\n"
  "• Galvanometer type → faster, lower accuracy")

Q("Compared with direct or FM analog tape recording, digital tape recording",
  "gives higher accuracy and is not affected by tape-speed variation or noise", "has a wider analog bandwidth for the same tape speed",
  "cannot record DC levels", "needs no A/D converter",
  "Only 0s and 1s are stored, so ==amplitude noise and speed fluctuations do not change the data== — high accuracy.\n"
  "• Needs ADC for recording and DAC for playback")
Q("The intensity of the CRO trace can be varied by a signal applied to the",
  "control grid (Z-axis input)", "vertical deflection plates", "horizontal deflection plates", "aquadag coating",
  "The ==Z-axis== input changes the grid voltage and hence the beam current, modulating brightness.\n"
  "• Aquadag collects secondary electrons from the screen")

Q("A digital multimeter has a very high input impedance (about 10 MΩ) on its voltage ranges. The main advantage is",
  "very little loading of the circuit under test", "higher current range", "better resistance measurement", "less battery consumption",
  "High input impedance draws negligible current, so the ==loading effect is very small==.\n"
  "• Analog 20 kΩ/V meter on 10 V range: only 200 kΩ")

Q("Consider the following statements about a DSO: 1. It can capture a single-shot transient. 2. It needs a sampling rate at least twice the highest signal frequency. 3. It cannot store waveforms. Which are correct?",
  "1 and 2 only", "1, 2 and 3", "2 and 3 only", "1 and 3 only",
  "A DSO digitises and ==stores== the waveform, so it captures transients; by the sampling theorem f_{s} ≥ 2f_{max}. Statement 3 is wrong.\n"
  "• Practical f_{s} ≈ 5–10 × signal frequency")

Q("A Q-meter, wave analyser and distortion analyser all belong to the group of",
  "electronic measuring instruments", "electromechanical indicating instruments", "integrating instruments", "recording instruments",
  "They use electronic circuits (oscillators, amplifiers, filters) → ==electronic instruments==.\n"
  "• Wave analyser → amplitude of each harmonic (narrow-band)\n• Distortion analyser → total harmonic distortion")

# ============================================================ Chapter 6
chapter(6, "Transducers, Data Acquisition, A/D–D/A & Data Transmission",
        "Classification of transducers, measurement of temperature, pressure, flow rate, displacement, acceleration and noise level, "
        "data acquisition systems, A/D and D/A converters, and data transmission (telemetry)")

Q("The output of an LVDT against core displacement is shown (4 V at 10 mm). If the output is 1.2 V with 0° phase, the core has moved",
  "3 mm to the right of the null position", "3 mm to the left of the null position", "1.2 mm to the right", "12 mm to the right",
  "Sensitivity = 4 V/10 mm = 0.4 V/mm → displacement = 1.2/0.4 = 3 mm. A 0° phase shows the ==right== side (positive) of null.\n"
  "Tip: The magnitude gives the amount; the phase gives the direction.\n"
  "• LVDT: one primary, two secondaries in series opposition\n• Output is zero (ideally) at the null position", fig="t_lvdt")

Q("The resistance–temperature line of a platinum RTD is shown. Its temperature coefficient of resistance α (at 0 °C) is",
  "0.0039 /°C", "0.039 /°C", "0.39 /°C", "0.00039 /°C",
  "R_{T} = R₀(1 + αT) → 139 = 100(1 + 100α) → α = 39/10 000 = ==0.0039 /°C==.\n"
  "• Platinum RTD: Pt-100 (100 Ω at 0 °C)\n• Nearly linear, very stable", fig="t_rtd")

Q("Two resistance–temperature curves P and Q are shown. Curve P belongs to",
  "an NTC thermistor", "a platinum RTD", "a copper RTD", "a PTC thermistor",
  "Resistance falling steeply and non-linearly with temperature → ==NTC thermistor== (curve P). Curve Q (linear rise) is an RTD.\n"
  "• Thermistor → highest sensitivity, non-linear, narrow range\n• RTD → linear, accurate", fig="t_curves")

Q("In the data acquisition system shown, the block X that amplifies, filters and scales the transducer output before multiplexing is the",
  "signal conditioning unit", "sample-and-hold circuit", "D/A converter", "display unit",
  "==Signal conditioning== includes amplification, filtering, isolation and linearisation, so the signal suits the ADC range.\n"
  "• Order: transducer → signal conditioning → MUX → S/H → ADC → computer", fig="t_das")
Q("In the capacitive transducer shown, the gap is reduced from 2 mm to 1.5 mm. The capacitance increases by about",
  "33 %", "25 %", "50 %", "75 %",
  "C = εA/d → C ∝ 1/d. New/old = 2/1.5 = 1.33 → increase of ==33 %==.\n"
  "• C ∝ A, C ∝ ε, C ∝ 1/d\n• Change of gap → non-linear; change of area → linear", fig="t_cap")

Q("A 300 Ω strain gauge changes by 0.6 Ω when the strain is 1000 × 10⁻⁶. Its gauge factor is",
  "2", "0.2", "20", "1",
  "GF = (ΔR/R)/ε = (0.6/300)/0.001 = 0.002/0.001 = ==2==.\n"
  "• GF = (ΔR/R)/(Δl/l)\n• Metal gauges: GF ≈ 2; semiconductor gauges: 100 or more")

Q("For a metal wire strain gauge with a Poisson's ratio of 0.3 (neglecting the piezoresistive effect), the gauge factor is",
  "1.6", "0.6", "1.3", "2.6",
  "GF = 1 + 2ν = 1 + 0.6 = ==1.6==.\n"
  "• GF = 1 + 2ν + (piezoresistive term)")

Q("A thermocouple has a sensitivity of 50 μV/°C. With the hot junction at 220 °C and the cold junction at 20 °C, its EMF is",
  "10 mV", "11 mV", "1 mV", "12 mV",
  "EMF = sensitivity × temperature difference = 50 μV × 200 = ==10 mV==.\n"
  "• Thermocouple → Seebeck effect, active transducer\n• Cold-junction compensation is needed")

Q("A piezoelectric crystal 1 mm thick has a voltage sensitivity of 0.04 V·m/N. Under a pressure of 0.5 MN/m², the output voltage is",
  "20 V", "2 V", "200 V", "40 V",
  "E = g t p = 0.04 × 0.001 × 0.5 × 10^{6} = ==20 V==.\n"
  "• E = g·t·p\n• Piezoelectric → dynamic quantities only")

Q("A toothed rotor with 60 teeth produces 1200 pulses per second in a magnetic pick-up. The shaft speed is",
  "1200 rpm", "20 rpm", "72 000 rpm", "600 rpm",
  "Speed = 1200/60 = 20 rev/s = 20 × 60 = ==1200 rpm==.\n"
  "• rps = pulses per second ÷ number of teeth")

Q("In an orifice-plate (or venturi) flowmeter, the flow rate is proportional to",
  "the square root of the differential pressure", "the differential pressure", "the square of the differential pressure", "the pipe temperature",
  "Bernoulli's equation gives v ∝ √Δp, so ==Q ∝ √Δp==. A square-root extractor is used to get a linear reading.\n"
  "• Differential-pressure meters: orifice, venturi, flow nozzle, Pitot tube")
Q("An electromagnetic flowmeter has a field of 0.1 T across a pipe of 0.1 m diameter. For a flow velocity of 2 m/s, the induced EMF is",
  "20 mV", "2 mV", "200 mV", "0.2 V",
  "e = B d v = 0.1 × 0.1 × 2 = 0.02 V = ==20 mV==.\n"
  "• Works on Faraday's law\n• Liquid must be conducting; no obstruction to flow")

Q("A 10-bit ADC has a full-scale input of 10.24 V. Its resolution (1 LSB) is",
  "10 mV", "1 mV", "20 mV", "0.1 V",
  "1 LSB = 10.24/2^{10} = 10.24/1024 = ==10 mV==.\n"
  "• Resolution = V_{FS}/2^{n}")

Q("A 4-bit DAC has a step size of 0.5 V. For the input 1011, the output is",
  "5.5 V", "5 V", "6.5 V", "4.5 V",
  "1011 = 11 → V_{o} = 11 × 0.5 = ==5.5 V==.\n"
  "• V_{o} = (decimal value) × step size")

Q("An 8-bit DAC has a step size of 10 mV. Its full-scale output is",
  "2.55 V", "2.56 V", "0.8 V", "1.28 V",
  "Maximum input 11111111 = 255 → 255 × 10 mV = ==2.55 V==.\n"
  "• Full scale = (2^{n} − 1) × step")

Q("An 8-bit counter-type (digital ramp) ADC uses a 2 MHz clock. Its maximum conversion time is about",
  "128 μs", "4 μs", "256 μs", "16 μs",
  "Worst case = 2^{8} clock periods = 256 × 0.5 μs = ==128 μs==.\n"
  "• Counter ADC: up to 2^{n} clocks\n• SAR ADC: only n clocks")

Q("A 12-bit successive-approximation ADC uses a clock period of 1 μs (one clock per bit). Its conversion time is",
  "12 μs", "4096 μs", "1 μs", "24 μs",
  "SAR ADC tests one bit per clock → n clocks = 12 × 1 μs = ==12 μs==, the same for every input.\n"
  "• SAR: fixed conversion time n·T_{clk}")
Q("If the sound pressure doubles, the sound pressure level increases by about",
  "6 dB", "3 dB", "2 dB", "10 dB",
  "SPL = 20 log(p/p₀). Doubling p → 20 log 2 = 20 × 0.3 = ==6 dB==.\n"
  "• Noise level → sound level meter with condenser microphone, dB(A) weighting")

Q("A transducer that converts temperature directly into a voltage without an external power supply is the",
  "thermocouple", "RTD", "thermistor", "strain gauge",
  "A ==thermocouple== generates its own EMF (Seebeck effect), so it is an active (self-generating) transducer.\n"
  "• Active: thermocouple, piezoelectric, photovoltaic, tachogenerator\n• Passive: RTD, thermistor, strain gauge, LVDT")

Q("For measuring very high temperatures (above about 1400 °C) where contact is not possible, the instrument used is a",
  "radiation or optical pyrometer", "platinum RTD", "bimetallic thermometer", "thermistor",
  "Pyrometers measure the ==radiation== emitted by a hot body, so they need no contact and work at very high temperatures.\n"
  "• Thermistor: up to about 300 °C\n• RTD: up to about 650 °C")

Q("A McLeod gauge is used to measure",
  "very low pressures (vacuum)", "high pressures above 1000 bar", "liquid flow rate", "temperature",
  "The ==McLeod gauge== compresses a known volume of low-pressure gas and measures the rise — used for vacuum, and to calibrate other vacuum gauges.\n"
  "• Vacuum: McLeod, Pirani, ionisation, thermocouple gauges")
Q("A seismic accelerometer is designed so that its natural frequency is",
  "much higher than the frequency of the vibration being measured", "much lower than the vibration frequency",
  "equal to the vibration frequency", "zero",
  "Then the mass displacement is proportional to acceleration → ==natural frequency ≫ vibration frequency==.\n"
  "• Vibrometer (displacement pick-up): natural frequency ≪ vibration frequency")

Q("The output voltage of a Hall-effect sensor is proportional to",
  "the product of magnetic flux density and current (B × I)", "the square of temperature", "the rate of change of pressure", "the frequency only",
  "Hall voltage V_{H} = R_{H} B I/t ∝ ==B × I==, so with fixed current it measures field (or a current via its field).\n"
  "• Hall sensors → DC clamp meters, position sensing")

Q("The main advantage of the 4–20 mA current loop for transmitting transducer signals is that",
  "it is not affected by line resistance and shows a broken wire as 0 mA (live zero)", "it needs no power supply",
  "it can carry several signals on one pair", "it is faster than any voltage signal",
  "A current signal is ==not reduced by line resistance== and is less affected by noise; 4 mA as zero helps detect an open circuit (0 mA).\n"
  "• Used in industrial telemetry")

Q("In a time-division multiplexed (TDM) telemetry system, several signals are",
  "sampled one after another and sent over the same channel", "sent on different carrier frequencies at the same time",
  "added together and sent as one analog signal", "transmitted only by landlines",
  "In ==TDM== each signal gets its own time slot on a single channel; in FDM each signal gets its own frequency band.\n"
  "• PCM telemetry → digital, noise-immune")

Q("In a multi-channel data acquisition system, the multiplexer is used to",
  "connect many input channels, one at a time, to a single ADC", "convert digital data back to analog",
  "amplify each transducer signal", "store the data permanently",
  "The ==multiplexer== switches the conditioned signals in turn to the S/H and ADC, so one converter serves many channels.\n"
  "• Saves cost of many ADCs")
Q("Consider the following statements about LVDTs: 1. They have high sensitivity and very little friction. 2. They measure linear displacement. 3. Their output is DC. Which are correct?",
  "1 and 2 only", "1, 2 and 3", "2 and 3 only", "1 and 3 only",
  "The core moves freely (no contact) → low friction, high resolution; it measures ==linear displacement==. Its output is AC (needs a phase-sensitive demodulator for DC). Statement 3 is wrong.\n"
  "• Core: nickel-iron (high permeability)\n• Residual voltage at null due to harmonics and stray capacitance")

Q("Match the quantity with the transducer: (a) Liquid flow (b) Acceleration (c) Low pressure (vacuum) (d) Angular position, with (1) Pirani gauge (2) Synchro (3) Rotameter (4) Piezoelectric pick-up.",
  "a-3, b-4, c-1, d-2", "a-4, b-3, c-1, d-2", "a-3, b-4, c-2, d-1", "a-1, b-4, c-3, d-2",
  "Rotameter → flow; piezoelectric pick-up → acceleration; Pirani → vacuum; synchro → angular position. Answer: ==a-3, b-4, c-1, d-2==.\n• Pirani gauge: low pressure via the thermal conductivity of gas\n• Synchro: transmitter–receiver pair for angular position")

Q("A rotameter is a",
  "variable-area flowmeter with a float in a tapered tube", "differential-pressure flowmeter with a fixed orifice",
  "turbine-type flowmeter", "electromagnetic flowmeter",
  "The float rises in a tapered tube until the flow area balances its weight; its height shows the flow → ==variable-area== meter.\n"
  "• Orifice/venturi → variable head (differential pressure)")
Q("A capacitor (condenser) microphone is used in sound level meters because it",
  "has a flat frequency response and high stability", "needs no polarising voltage", "has a very low output impedance", "measures only DC signals",
  "Condenser microphones give a ==flat, wide frequency response== and are very stable, so they are used for accurate noise measurement.\n"
  "• Noise level → dB, with A-weighting for the human ear")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-measurements-ch.py"))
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
    tid = "tnpsc-ae-measurements-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Measurements & Instrumentation · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Measurements & Instrumentation, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-measurements-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
