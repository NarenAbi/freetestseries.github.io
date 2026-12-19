# Generates data/tnpsc-ae-combined-02.js: Combined Subject Test 2 – Power Systems + Control Systems + Analog Electronics
# + Digital Electronics (TNPSC / TNEB AE Electrical syllabus units IV, VI and VII). 200 questions, 300 marks, 3 hours.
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


# ============================================================ 1. Power Systems
section("Power Systems")
Q("The daily load curve of a generating station is shown. The daily load factor of the station is",
  "58.3 %", "66.7 %", "75.0 %", "46.7 %",
  "Energy = 20×6 + 40×4 + 60×8 + 80×4 + 20×2 = 120 + 160 + 480 + 320 + 40 = 1120 MWh.\nAverage load = 1120/24 = 46.67 MW; maximum demand = 80 MW.\nLoad factor = 46.67/80 = ==58.3 %==.\n• Load factor = average load / maximum demand (always less than 1).\n• Area under the load curve = energy generated.", fig="p_load")
Q("For the daily load curve shown, the station has an installed capacity of 100 MW. Its plant capacity factor for the day is",
  "46.7 %", "58.3 %", "80 %", "53.3 %",
  "Average load = 1120 MWh / 24 h = 46.67 MW.\nPlant capacity factor = average load / installed capacity = 46.67/100 = ==46.7 %==.\n• Reserve capacity = installed capacity − maximum demand = 100 − 80 = 20 MW.", fig="p_load")
Q("In the single-line diagram shown, the line reactance of 34.85 Ω expressed in per unit on a 50 MVA, 132 kV base is",
  "0.1 pu", "0.2 pu", "0.05 pu", "0.4 pu",
  "Z_{base} = kV^{2}/MVA = 132^{2}/50 = 348.48 Ω.\nX_{pu} = 34.85/348.48 = ==0.1 pu==.\n• Base kV changes with the transformer ratio; base MVA is common throughout.", fig="p_sld")
Q("In the system shown (all per-unit values on a 50 MVA base), a symmetrical three-phase fault occurs at bus 3. Neglecting the motor and the pre-fault current, the fault MVA is",
  "125 MVA", "100 MVA", "250 MVA", "166.7 MVA",
  "Reactance from the generator up to bus 3 = X_{G} + X_{T1} + X_{line} = 0.2 + 0.1 + 0.1 = 0.4 pu.\nFault MVA = base MVA / X = 50/0.4 = ==125 MVA==.\n• Short-circuit MVA = base MVA / X_{pu} (total reactance up to the fault).", fig="p_sld")
Q("A string of three identical suspension discs is shown. The ratio of shunt (pin-to-earth) capacitance to self capacitance of each disc is 0.2. If the voltage across the top unit is V_{1} = 10 kV, the voltage across the unit nearest the line (V_{3}) is",
  "16.4 kV", "14.4 kV", "12 kV", "20 kV",
  "With k = 0.2: V_{2} = V_{1}(1 + k) = 12 kV.\nV_{3} = V_{2} + k(V_{1} + V_{2}) = 12 + 0.2 × 22 = ==16.4 kV==.\nString efficiency = (10 + 12 + 16.4)/(3 × 16.4) = 78 %.\n• The disc nearest the line conductor is the most stressed.", fig="p_string")
Q("An overhead line conductor is supported at equal levels as shown, over a span of 250 m. The conductor weighs 0.5 kg/m and the tension is 1250 kg. The sag is",
  "3.125 m", "6.25 m", "1.56 m", "2.5 m",
  "Sag d = wL^{2}/(8T) = 0.5 × 250^{2}/(8 × 1250) = 31 250/10 000 = ==3.125 m==.\n• For supports at equal levels: d = wL^{2}/8T (parabolic approximation).", fig="p_sag")
Q("For the overhead line shown, if the span is doubled while the conductor weight and the tension remain unchanged, the sag becomes",
  "Four times", "Twice", "Half", "Unchanged",
  "d = wL^{2}/(8T) ∝ L^{2}. Doubling L makes the sag ==four times==.\n• Sag ∝ (span)^{2}; sag ∝ 1/tension.", fig="p_sag")
Q("For the three-bus network shown (series admittances in per unit, line charging neglected), the element Y_{22} of the bus admittance matrix is",
  "−j15 pu", "−j10 pu", "+j15 pu", "−j5 pu",
  "Diagonal element = sum of admittances connected to the bus.\nY_{22} = y_{12} + y_{23} = −j5 + (−j10) = ==−j15 pu==.\n• Off-diagonal Y_{ij} = −y_{ij} (e.g. Y_{23} = +j10 pu).", fig="p_ybus")
Q("For the network shown, the off-diagonal element Y_{13} of the bus admittance matrix is",
  "+j4 pu", "−j4 pu", "−j9 pu", "+j9 pu",
  "Y_{13} = −y_{13} = −(−j4) = ==+j4 pu==.\n• Y_{11} = y_{12} + y_{13} = −j9 pu.\n• Y-bus is symmetric for networks without phase-shifting transformers.", fig="p_ybus")
Q("A 30-bus power system has 45 transmission lines. The percentage of zero elements (sparsity) in its bus admittance matrix is about",
  "86.7 %", "90 %", "75 %", "93.3 %",
  "Non-zero elements = diagonal + 2 × lines = 30 + 2 × 45 = 120.\nTotal elements = 30^{2} = 900 → zero elements = 780.\nSparsity = 780/900 = ==86.7 %==.")
Q("The power-angle curve of a generator connected to an infinite bus is shown. It initially delivers P_{m} = 0.5 P_{max} (δ_{0} = 30°). A three-phase fault at the generator terminals makes the electrical output zero until it is cleared. The critical clearing angle is about",
  "79.6°", "60°", "90°", "150°",
  "δ_{cr} = cos^{−1}[(π − 2δ_{0}) sin δ_{0} − cos δ_{0}], with δ_{0} = 30° = 0.5236 rad.\n= cos^{−1}[(2.094 × 0.5) − 0.866] = cos^{−1}(0.181) = ==79.6°==.\n• Equal area criterion: accelerating area = decelerating area.\n• δ_{max} = 180° − δ_{0} = 150° for this case.", fig="p_eac")
Q("The two-wire DC distributor shown is fed at A at 250 V. The loop resistance of the distributor is 0.2 Ω per 1000 m. The voltage at the far-end load (20 A) is",
  "246.6 V", "248.3 V", "243.2 V", "247.0 V",
  "Loop resistance per 100 m section = 0.02 Ω.\nSection currents: A–1 = 100 A, 1–2 = 50 A, 2–3 = 20 A.\nDrops: 100 × 0.02 + 50 × 0.02 + 20 × 0.02 = 2 + 1 + 0.4 = 3.4 V.\nFar-end voltage = 250 − 3.4 = ==246.6 V==.", fig="p_dist")
Q("For a fault on phase a, the three sequence networks are connected in series as shown. The type of fault is",
  "Single line-to-ground fault", "Line-to-line fault", "Double line-to-ground fault", "Three-phase fault",
  "Series connection gives I_{a1} = I_{a2} = I_{a0} → ==single line-to-ground (LG) fault==.\n• LL fault: positive and negative networks in parallel (no zero sequence).\n• LLG fault: all three networks in parallel.", fig="p_seqnet")
Q("For the nominal-π model of the medium transmission line shown (total series impedance Z and total shunt admittance Y), the constant A is",
  "1 + YZ/2", "1 + YZ/4", "Z", "Y(1 + YZ/4)",
  "Nominal π: A = D = ==1 + YZ/2==, B = Z, C = Y(1 + YZ/4).\n• Check: AD − BC = 1 for any passive reciprocal network.", fig="p_pi")
Q("The time–PSM curve of an IDMT relay at TMS = 1 is shown. If the relay is set at TMS = 0.2 and the fault current corresponds to a PSM of 10, the operating time is",
  "0.594 s", "2.97 s", "0.856 s", "0.297 s",
  "From the curve, t = 2.97 s at PSM 10 for TMS = 1.\nActual time = TMS × t = 0.2 × 2.97 = ==0.594 s==.\n• Operating time is directly proportional to the time multiplier setting.", fig="p_idmt")
Q("A 132 kV three-phase line uses suspension discs, each designed to withstand 11 kV. Ignoring string efficiency, the minimum number of discs needed in each string is",
  "7", "12", "6", "9",
  "Voltage across the string = phase voltage = 132/√3 = 76.2 kV.\nNumber of discs = 76.2/11 = 6.93 → ==7 discs== (more are used in practice to allow for unequal distribution).")
Q("A three-phase, 33 kV short transmission line delivers 10 MW at 0.8 power factor lagging. The resistance of each conductor is 5 Ω. The transmission efficiency is about",
  "93.3 %", "96.5 %", "90.1 %", "98.0 %",
  "I = P/(√3 V cos φ) = 10 × 10^{6}/(√3 × 33 000 × 0.8) = 218.7 A.\nLine loss = 3I^{2}R = 3 × 218.7^{2} × 5 = 0.717 MW.\nη = 10/(10 + 0.717) = ==93.3 %==.")
Q("A short line has R = 2 Ω and X = 4 Ω per phase. It supplies 100 A at 0.8 pf lagging with a receiving-end phase voltage of 6351 V. Using the approximate formula, the voltage regulation is about",
  "6.3 %", "3.8 %", "9.4 %", "2.5 %",
  "Drop ≈ I(R cos φ + X sin φ) = 100(2 × 0.8 + 4 × 0.6) = 400 V.\nRegulation = 400/6351 = ==6.3 %==.")
Q("For an overhead line, the visual critical voltage compared with the disruptive critical voltage is",
  "Higher, because a visible glow needs a stronger field than the start of ionisation", "Lower", "Equal", "Unrelated to conductor size",
  "Disruptive critical voltage: the field at the surface just reaches the breakdown strength of air (ionisation starts, no glow).\nVisual critical voltage: the glow becomes visible; it is ==higher== and depends also on the conductor radius: V_{v} = m_{v} g_{0} δ r (1 + 0.3/√(δr)) ln(D/r).\n• Corona loss starts above the disruptive critical voltage.")
Q("The inertia constant of a 100 MVA, 50 Hz generator is H = 5 MJ/MVA. Its angular momentum M in per unit (power in pu, δ in radians, time in seconds) is about",
  "0.0318", "0.1", "0.0159", "0.0637",
  "M = H/(πf) = 5/(π × 50) = 5/157.1 = ==0.0318 pu·s^{2}/rad==.\n• Swing equation: (H/πf) d^{2}δ/dt^{2} = P_{m} − P_{e}.")
Q("A generator with H = 5 MJ/MVA (50 Hz) delivers 1.0 pu. A fault suddenly reduces its electrical output to 0.4 pu, the mechanical input remaining constant. The initial rotor acceleration is about",
  "18.85 rad/s^{2} (electrical)", "6.28 rad/s^{2} (electrical)", "31.4 rad/s^{2} (electrical)", "1.88 rad/s^{2} (electrical)",
  "Accelerating power P_{a} = 1.0 − 0.4 = 0.6 pu.\nd^{2}δ/dt^{2} = (πf/H) P_{a} = (157.1/5) × 0.6 = ==18.85 rad/s^{2}== (= 1080 electrical degrees/s^{2}).")
Q("An unloaded alternator with E = 1.0 pu has X_{1} = X_{2} = 0.2 pu. The fault current for a line-to-line fault at its terminals is",
  "4.33 pu", "5 pu", "2.5 pu", "8.66 pu",
  "I_{f} (LL) = √3 E/(X_{1} + X_{2}) = √3 × 1/0.4 = ==4.33 pu==.\n• Three-phase fault current here would be 1/0.2 = 5 pu.")
Q("In a three-phase system, I_{a} = 10 A while I_{b} = I_{c} = 0 (an open-circuited condition). The magnitude of each symmetrical component of I_{a} (I_{a0}, I_{a1}, I_{a2}) is",
  "3.33 A", "10 A", "5.77 A", "0",
  "I_{a0} = (I_{a} + I_{b} + I_{c})/3 = 10/3; I_{a1} = (I_{a} + aI_{b} + a^{2}I_{c})/3 = 10/3; I_{a2} = 10/3.\nAll three = ==3.33 A==.")
Q("For the operator a = 1∠120°, the value of 1 + a + a^{2} is",
  "0", "1", "3", "−1",
  "1 + (−0.5 + j0.866) + (−0.5 − j0.866) = ==0==.\n• a^{3} = 1; a^{2} = 1∠240° = 1∠−120°.")
Q("If the zero-sequence path of a system is open (for example, an ungrounded star-connected generator), a double line-to-ground fault behaves as a",
  "Line-to-line fault", "Single line-to-ground fault", "Three-phase fault", "Open-conductor fault",
  "With Z_{0} = ∞, the zero-sequence network carries no current and drops out of the parallel connection → the fault behaves as a ==line-to-line fault==.")
Q("In an 11 kV (line) system, neglecting damping, the maximum possible restriking voltage across a circuit breaker contact is about",
  "18 kV", "9 kV", "15.6 kV", "31 kV",
  "Peak phase voltage = 11 × √2/√3 = 8.98 kV.\nFor an undamped LC circuit, maximum restriking voltage = 2 × peak = ==≈ 18 kV==.\n• RRRV depends on the natural frequency 1/(2π√(LC)).")
Q("In a minimum-oil circuit breaker, the oil is used",
  "Only for arc extinction", "Only for insulation between live parts and earth", "For both arc extinction and insulation to earth", "Only for cooling the contacts",
  "In a minimum-oil (low-oil) breaker the small quantity of oil is used ==only for arc quenching==; insulation to earth is provided by porcelain and other solid insulation.\n• In a bulk-oil breaker the oil does both jobs.")
Q("In an air-blast circuit breaker, the arc is extinguished by",
  "A high-pressure blast of compressed air", "Oil vapour produced by the arc", "SF_{6} gas at high pressure", "A strong magnetic field in vacuum",
  "A ==blast of compressed air (20–30 kg/cm^{2})== is directed at the arc, cooling it and sweeping away the ionised gas.\n• Advantages: fast operation, no fire risk; drawback: needs a compressor plant and is noisy.")
Q("The protection used for an alternator against unbalanced loading (which overheats the rotor) is the",
  "Negative phase sequence relay", "Reverse power relay", "Buchholz relay", "Under-frequency relay",
  "Unbalanced loads produce negative-sequence currents that induce double-frequency currents in the rotor → overheating. The ==negative phase sequence relay== protects against this.")
Q("Over-fluxing protection of a large power transformer is provided by a relay that responds to the ratio of",
  "Voltage to frequency (V/f)", "Current to voltage (I/V)", "Primary to secondary current", "Real to reactive power",
  "Core flux ∝ V/f. A ==V/f relay== trips when the ratio exceeds about 1.1 pu, protecting the core from overheating.")
Q("In stepped distance protection of a transmission line, zone 1 of the distance relay is normally set to cover about",
  "80–90 % of the protected line", "100 % of the protected line", "120 % of the protected line", "50 % of the next line",
  "Zone 1 (instantaneous) covers ==80–90 % of the line== so that errors in CT/VT and relay never let it over-reach into the next section.\n• Zone 2: about 120–150 % with a time delay; zone 3: backup for the next line.")
Q("The fusing factor of a fuse is defined as",
  "Minimum fusing current / current rating of the fuse", "Current rating / minimum fusing current", "Prospective current / cut-off current", "Rated voltage / rated current",
  "Fusing factor = ==minimum fusing current / rated current==; it is always more than 1 (about 1.25–1.5 for HRC fuses).")
Q("The breakeven distance above which HVDC overhead transmission becomes cheaper than EHV AC transmission is about",
  "500–800 km", "50–80 km", "100–150 km", "2000–3000 km",
  "Converter stations make HVDC terminals costly, but the line itself is cheaper. The total costs break even at about ==500–800 km== for overhead lines (about 30–50 km for submarine cables).")
Q("A back-to-back HVDC link (both converters at the same station, no DC line) is mainly used to",
  "Interconnect two AC systems of different frequency or that are not synchronised", "Transmit bulk power over very long distances", "Supply power to remote islands", "Reduce corona loss on EHV lines",
  "A back-to-back link has no DC line. It is used for ==asynchronous interconnection== of two AC grids (e.g. 50 Hz and 60 Hz, or two regional grids), with full control of power flow.")
Q("The smoothing reactor connected in series with the DC line of an HVDC link mainly",
  "Reduces the ripple in the DC current and limits the rate of rise of fault current", "Supplies reactive power to the converter", "Filters the AC side harmonics", "Provides the earth return path",
  "The large series inductor ==smooths the DC current ripple and limits di/dt during DC line faults==; it also helps avoid commutation failure.\n• AC harmonic filters (and capacitor banks) supply converter reactive power.")
Q("A single-core cable has a conductor radius of 1 cm and an inner sheath radius of 2.5 cm. The voltage between the core and the sheath is 19 kV (rms). The maximum electric stress in the dielectric is about",
  "20.7 kV/cm (rms)", "7.6 kV/cm (rms)", "8.3 kV/cm (rms)", "47.5 kV/cm (rms)",
  "g_{max} = V/(r ln(R/r)) = 19/(1 × ln 2.5) = 19/0.916 = ==20.7 kV/cm==, at the conductor surface.\n• Stress is minimum at the sheath: g_{min} = V/(R ln(R/r)).")
Q("A three-phase, 11 kV, 50 Hz cable has a capacitance of 0.3 μF/km per phase (core to neutral). For a length of 10 km, the charging current per phase is about",
  "6 A", "10.4 A", "3.5 A", "1 A",
  "V_{ph} = 11 000/√3 = 6351 V; C = 0.3 × 10 = 3 μF.\nI_{c} = V_{ph} ωC = 6351 × 314.16 × 3 × 10^{−6} = ==≈ 6 A==.")
Q("In a steam power station, the superheater is used to",
  "Raise the temperature of steam above its saturation temperature, removing moisture", "Heat the feed water using flue gases", "Heat the combustion air", "Condense the exhaust steam",
  "The superheater ==dries the saturated steam and raises its temperature (to about 540 °C)==, improving turbine efficiency and reducing blade erosion.\n• Economiser: feed water heating; air preheater: combustion air heating; condenser: creates vacuum at the turbine exhaust.")
Q("A hydraulic turbine runs at 300 rpm, develops 10 000 kW and works under a head of 100 m. Its specific speed (metric) is about 95. The turbine is a",
  "Francis turbine", "Pelton wheel", "Kaplan turbine", "Propeller turbine",
  "N_{s} = N√P/H^{5/4} = 300 × 100/316.2 ≈ 95.\nSpecific speed ranges: Pelton ≈ 10–35, ==Francis ≈ 60–300==, Kaplan/propeller ≈ 300–1000.")
Q("A breeder reactor is one that",
  "Produces more fissile fuel than it consumes", "Uses only natural uranium without a moderator", "Uses heavy water as the coolant only", "Works only on fusion",
  "Fertile material (U-238 or Th-232) absorbs neutrons and is converted into fissile Pu-239 or U-233. A breeder ==produces more fissile material than it burns==.\n• Fast breeder reactors use no moderator and liquid sodium as coolant.")
Q("A generating plant costs Rs 10 lakh, has a useful life of 20 years and a salvage value of Rs 1 lakh. The annual depreciation by the straight-line method is",
  "Rs 45 000", "Rs 50 000", "Rs 55 000", "Rs 90 000",
  "Annual depreciation = (initial cost − salvage value)/life = (10 − 1) lakh/20 = ==Rs 45 000==.")
Q("The air density correction factor δ used in corona calculations, at a temperature of 25 °C and a pressure of 76 cm of mercury, is",
  "1.0", "0.85", "1.17", "0.5",
  "δ = 3.92b/(273 + t) = 3.92 × 76/(273 + 25) = 297.9/298 = ==1.0==.\n• Disruptive critical voltage V_{c} = m_{0} g_{0} δ r ln(D/r); lower δ (hot, high altitude) → lower V_{c} → more corona.")
Q("A single-phase overhead line has two conductors, each of radius 1 cm, spaced 1 m apart. The loop inductance of the line is about",
  "1.94 mH/km", "0.97 mH/km", "2.12 mH/km", "1.06 mH/km",
  "GMR r′ = 0.7788 × 1 = 0.7788 cm; D/r′ = 100/0.7788 = 128.4.\nInductance per conductor = 0.2 ln(D/r′) = 0.2 × 4.855 = 0.971 mH/km.\nLoop inductance = 2 × 0.971 = ==1.94 mH/km==.")
Q("A three-phase line has conductors of radius 1 cm placed at the corners of an equilateral triangle of side 2 m. The capacitance of each conductor to neutral is about",
  "0.0105 μF/km", "0.0210 μF/km", "0.0052 μF/km", "0.105 μF/km",
  "C_{n} = 2πε_{0}/ln(D/r) = 55.6 × 10^{−12}/ln(200) F/m = 55.6/5.298 pF/m = 10.5 pF/m = ==0.0105 μF/km==.")
Q("The fast decoupled load flow method is based on the fact that, in a transmission network,",
  "Real power depends mainly on voltage angles and reactive power mainly on voltage magnitudes", "Real power depends mainly on voltage magnitudes", "All bus voltages are equal to 1 pu", "Line resistance is much greater than reactance",
  "Because X ≫ R, ==P is strongly coupled to δ and Q to |V|==. The P–|V| and Q–δ sub-matrices of the Jacobian are neglected and the rest kept constant → very fast iterations.")
Q("The diagonal elements of the bus impedance matrix Z_{bus} are the",
  "Driving-point (Thevenin) impedances seen at the respective buses", "Self admittances of the buses", "Line series impedances", "Transfer impedances between buses",
  "Z_{ii} is the ==Thevenin impedance of the network seen at bus i== (to the reference). Hence the fault current at bus i for a three-phase fault = V_{f}/Z_{ii}.")
Q("In load frequency control, a control area has a governor speed regulation R = 0.05 pu and a load damping constant D = 1 pu. Its area frequency response characteristic β is",
  "21 pu", "20 pu", "1.05 pu", "19 pu",
  "β = D + 1/R = 1 + 1/0.05 = 1 + 20 = ==21 pu==.\n• Steady frequency deviation Δf = −ΔP_{L}/β.")
Q("When an economic load dispatch includes transmission losses, the incremental transmission loss of a plant is ∂P_{L}/∂P = 0.2. The penalty factor of that plant is",
  "1.25", "0.8", "1.2", "5",
  "Penalty factor L = 1/(1 − ∂P_{L}/∂P) = 1/(1 − 0.2) = ==1.25==.\n• Optimum dispatch: (dC/dP) × L is equal for all plants.")
Q("A synchronous condenser, when under-excited,",
  "Absorbs reactive power and lowers the bus voltage", "Supplies reactive power and raises the bus voltage", "Supplies real power to the system", "Behaves as a resistor",
  "Over-excited → leading current → supplies VAr (raises voltage). ==Under-excited → lagging current → absorbs VAr and lowers voltage== (used at light load).")
Q("Compared with a radial distributor, a ring main distributor gives",
  "Better reliability and smaller voltage fluctuation at the consumer end", "Higher voltage drop", "Lower cost of conductor in every case", "No need for protection",
  "Each load point can be fed from two sides, so a fault in one section does not interrupt supply and ==voltage drop and fluctuation are smaller==.")
Q("Kelvin's law states that the most economical cross-section of a conductor is the one for which",
  "The annual cost of energy wasted equals the annual interest and depreciation on the capital cost of the conductor", "The voltage drop is minimum", "The current density is maximum", "The conductor weight is minimum",
  "Kelvin's law: ==annual cost of energy loss = annual interest + depreciation on the conductor's capital cost==. This gives the economical conductor size.")
Q("A travelling voltage wave reaches the end of a line that is short-circuited. The voltage reflection coefficient at that end is",
  "−1", "+1", "0", "+2",
  "ρ = (Z_{L} − Z_{0})/(Z_{L} + Z_{0}); for Z_{L} = 0, ρ = ==−1==. The voltage at the shorted end is zero and the current doubles.")
Q("A zig-zag (earthing) transformer is used in a power system to",
  "Provide a neutral point for earthing a delta-connected (ungrounded) system", "Step up the generation voltage", "Reduce harmonics in the load current", "Measure the zero-sequence voltage",
  "A zig-zag transformer ==creates an artificial neutral== for a delta or ungrounded system; it offers low impedance to zero-sequence current and high impedance to positive-sequence current.")
Q("Modern gapless surge arresters use non-linear resistor blocks made of",
  "Zinc oxide (ZnO)", "Silicon carbide with series gaps", "Carbon", "Copper oxide",
  "==Metal-oxide (ZnO) blocks== have an extremely non-linear V–I characteristic, so no series spark gaps are needed.\n• Older valve-type arresters used silicon carbide with series gaps.")
Q("The basic insulation level (BIL) of power equipment is specified in terms of the crest value of a standard",
  "1.2/50 μs lightning impulse voltage", "50 Hz voltage applied for 1 minute", "250/2500 μs switching impulse only", "DC test voltage",
  "BIL is the ==crest value of the standard 1.2/50 μs lightning impulse== that the insulation must withstand. Insulation coordination makes the arrester protective level lower than the BIL.")

# ============================================================ 2. Control Systems
section("Control Systems")
Q("The closed-loop transfer function C(s)/R(s) of the block diagram shown is",
  "10/(s^{2} + 22s + 50)", "10/(s^{2} + 2s + 10)", "10/(s^{2} + 22s + 40)", "10/(s^{2} + 20s + 50)",
  "Inner loop: (10/s)/(1 + 2 × 10/s) = 10/(s + 20).\nForward path: 10/[(s + 20)(s + 2)] = 10/(s^{2} + 22s + 40).\nUnity feedback: T = 10/(s^{2} + 22s + 40 + 10) = ==10/(s^{2} + 22s + 50)==.\nTip: always reduce the innermost loop first.", fig="k_block")
Q("Using Mason's gain formula, the transfer function C/R of the signal flow graph shown is",
  "(G_{1}G_{2}G_{3} + G_{4})/(1 + G_{1}H_{1} + G_{3}H_{2} + G_{1}G_{3}H_{1}H_{2})", "(G_{1}G_{2}G_{3} + G_{4})/(1 + G_{1}H_{1} + G_{3}H_{2})", "G_{1}G_{2}G_{3}/(1 + G_{1}H_{1} + G_{3}H_{2} + G_{1}G_{3}H_{1}H_{2})", "(G_{1}G_{2}G_{3} + G_{4}H_{1})/(1 + G_{1}H_{1} + G_{3}H_{2})",
  "Forward paths: P_{1} = G_{1}G_{2}G_{3}, P_{2} = G_{4} (x_{1} → x_{4}).\nLoops: L_{1} = −G_{1}H_{1}, L_{2} = −G_{3}H_{2}; they do not touch → Δ = 1 + G_{1}H_{1} + G_{3}H_{2} + G_{1}G_{3}H_{1}H_{2}.\nBoth paths touch both loops (at x_{1} and x_{4}) → Δ_{1} = Δ_{2} = 1.\n==T = (G_{1}G_{2}G_{3} + G_{4})/Δ==.", fig="k_sfg")
Q("The unit step response of a standard second-order system is shown (peak value 1.2 at t = 0.88 s). The damping ratio and the undamped natural frequency are about",
  "ζ = 0.46, ω_{n} = 4 rad/s", "ζ = 0.2, ω_{n} = 3.6 rad/s", "ζ = 0.6, ω_{n} = 4.5 rad/s", "ζ = 0.46, ω_{n} = 3.6 rad/s",
  "M_{p} = 0.2 = e^{−πζ/√(1 − ζ^{2})} → ζ = 1.609/√(π^{2} + 1.609^{2}) = 0.456.\nt_{p} = π/(ω_{n}√(1 − ζ^{2})) → ω_{n} = π/(0.88 × 0.89) = 4.0 rad/s.\n==ζ ≈ 0.46, ω_{n} ≈ 4 rad/s==.", fig="k_step")
Q("The asymptotic Bode magnitude plot of a minimum-phase system is shown. Its transfer function is",
  "100/[(1 + 0.5s)(1 + 0.05s)]", "40/[(1 + 0.5s)(1 + 0.05s)]", "100/[s(1 + 0.05s)]", "100/[(1 + 2s)(1 + 20s)]",
  "Flat 40 dB at low ω → type 0, K = 10^{40/20} = 100.\nSlope changes by −20 dB/dec at ω = 2 → pole (1 + s/2) = (1 + 0.5s); again at ω = 20 → (1 + 0.05s).\n==G(s) = 100/[(1 + 0.5s)(1 + 0.05s)]==.", fig="k_bode")
Q("The open-loop poles of a unity feedback system G(s) = K/[s(s + 1)(s + 5)] are shown. The breakaway point of the root locus is at about",
  "s = −0.47", "s = −3.5", "s = −2", "s = −0.5 ± j0.5",
  "Characteristic equation: K = −(s^{3} + 6s^{2} + 5s).\ndK/ds = 0 → 3s^{2} + 12s + 5 = 0 → s = −0.47 or −3.53.\nThe root locus exists between 0 and −1 → breakaway at ==s ≈ −0.47==.", fig="k_pz")
Q("For the unity feedback system G(s) = K/[s(s + 1)(s + 5)], the root locus crosses the imaginary axis at",
  "ω = 2.24 rad/s, with K = 30", "ω = 1.41 rad/s, with K = 6", "ω = 5 rad/s, with K = 30", "ω = 2.24 rad/s, with K = 5",
  "s^{3} + 6s^{2} + 5s + K = 0. Routh s^{1} row: (30 − K)/6 = 0 → K = 30.\nAuxiliary equation 6s^{2} + 30 = 0 → s = ±j√5 → ==ω = 2.24 rad/s, K = 30==.")
Q("The polar plot of the open-loop transfer function of a unity feedback system crosses the negative real axis at −0.4, as shown. The gain margin is",
  "2.5 (about 8 dB)", "0.4 (−8 dB)", "1.4 (3 dB)", "4 (12 dB)",
  "GM = 1/|G(jω_{pc})| = 1/0.4 = ==2.5 ≈ 7.96 dB==. The gain can be raised 2.5 times before the plot passes through −1.", fig="k_nyq")
Q("The RC network shown has R_{1} = 1 MΩ, R_{2} = 0.25 MΩ and C = 1 μF. The maximum phase lead it can provide is about",
  "41.8°", "30°", "53.1°", "19.5°",
  "G_{c}(s) = α(1 + sT)/(1 + αsT) with T = R_{1}C = 1 s and α = R_{2}/(R_{1} + R_{2}) = 0.2.\nφ_{max} = sin^{−1}[(1 − α)/(1 + α)] = sin^{−1}(0.8/1.2) = ==41.8°==, at ω_{m} = 1/(T√α) = 2.24 rad/s.", fig="k_lead")
Q("The op-amp circuit shown is used as a controller. Its proportional gain K_{p} and integral gain K_{i} (magnitudes) are",
  "K_{p} = 10, K_{i} = 10 s^{−1}", "K_{p} = 10, K_{i} = 1 s^{−1}", "K_{p} = 0.1, K_{i} = 10 s^{−1}", "K_{p} = 1, K_{i} = 100 s^{−1}",
  "Feedback impedance Z_{f} = R_{2} + 1/(sC); input R_{1}.\nU/E = −Z_{f}/R_{1} = −(R_{2}/R_{1})(1 + 1/(sR_{2}C)) = −10(1 + 1/s) (since R_{2}C = 1 s).\n==K_{p} = 10, K_{i} = 10 s^{−1}== → a PI controller.", fig="k_pi")
Q("For the unity feedback system shown, the closed-loop system is stable for",
  "0 < K < 162", "0 < K < 54", "0 < K < 18", "K > 162",
  "Characteristic equation: s^{3} + 9s^{2} + 18s + K = 0.\nRouth s^{1} row: (9 × 18 − K)/9 > 0 → K < 162; s^{0}: K > 0 → ==0 < K < 162==.", fig="k_unity")
Q("For the unity feedback system shown with K = 54, the steady-state error for a unit ramp input is",
  "0.333", "0.167", "3", "Zero",
  "Type 1 → K_{v} = lim s·G(s) = 54/(3 × 6) = 3.\ne_{ss} = 1/K_{v} = ==0.333==.", fig="k_unity")
Q("For the mechanical system shown, M = 2 kg, B = 8 N·s/m and K = 32 N/m. The undamped natural frequency and damping ratio are",
  "4 rad/s and 0.5", "16 rad/s and 0.25", "4 rad/s and 1", "2 rad/s and 0.5",
  "X/F = 1/(Ms^{2} + Bs + K) → s^{2} + 4s + 16.\nω_{n} = √(K/M) = 4 rad/s; ζ = B/(2√(KM)) = 8/16 = 0.5 → ==4 rad/s and 0.5==.", fig="k_msd")
Q("In the force–current analogy, the viscous friction coefficient B of a damper is analogous to",
  "Conductance (1/R)", "Resistance R", "Capacitance C", "Inductance L",
  "Force–current: F ↔ I, M ↔ C, ==B ↔ 1/R (conductance)==, K ↔ 1/L, velocity ↔ voltage.\n• Force–voltage: M ↔ L, B ↔ R, K ↔ 1/C.")
Q("Using the initial value theorem, the value f(0^{+}) for F(s) = (2s + 3)/(s^{2} + 4s + 5) is",
  "2", "0.6", "0", "3",
  "f(0^{+}) = lim_{s→∞} sF(s) = lim (2s^{2} + 3s)/(s^{2} + 4s + 5) = ==2==.")
Q("A second-order system has ω_{n} = 10 rad/s and ζ = 0.5. The rise time (0 to 100 %) of its unit step response is about",
  "0.24 s", "0.36 s", "0.12 s", "0.6 s",
  "ω_{d} = 10√(1 − 0.25) = 8.66 rad/s; θ = cos^{−1} 0.5 = 1.047 rad.\nt_{r} = (π − θ)/ω_{d} = (3.142 − 1.047)/8.66 = ==0.24 s==.\n• Peak time t_{p} = π/ω_{d} = 0.36 s.")
Q("A second-order system has ζ = 0.5 and ω_{n} = 6 rad/s. Its settling time for the 5 % tolerance band is",
  "1 s", "1.33 s", "0.67 s", "2 s",
  "t_{s} (5 %) = 3/(ζω_{n}) = 3/3 = ==1 s==.\n• For the 2 % band: t_{s} = 4/(ζω_{n}).")
Q("A system has the characteristic equation s^{2} + 5s + 4 = 0. The system is",
  "Overdamped", "Critically damped", "Underdamped", "Undamped",
  "ω_{n} = 2, 2ζω_{n} = 5 → ζ = 1.25 > 1 → ==overdamped== (real distinct roots −1 and −4).")
Q("A unity feedback system has G(s) = 9/[(s + 1)(s + 2)]. The steady-state error for a unit step input is about",
  "0.182", "0.222", "0.111", "Zero",
  "Type 0 → K_{p} = G(0) = 9/2 = 4.5.\ne_{ss} = 1/(1 + K_{p}) = 1/5.5 = ==0.182==.")
Q("For a closed-loop system T = G/(1 + GH), the sensitivity of T to changes in G, when GH = 9, is",
  "0.1", "0.9", "9", "1",
  "S_{G}^{T} = 1/(1 + GH) = 1/10 = ==0.1==. A 10 % change in G changes T by only 1 %.\n• Negative feedback reduces sensitivity to forward-path parameter changes.")
Q("For the characteristic equation s^{4} + s^{3} + 2s^{2} + 2s + 3 = 0, the number of roots in the right half of the s-plane is",
  "2", "0", "1", "3",
  "Rows: s^{4}: 1, 2, 3; s^{3}: 1, 2; s^{2}: 0 → replace by ε, 3; s^{1}: (2ε − 3)/ε → negative; s^{0}: 3.\nFirst column +, +, +, −, + → two sign changes → ==2 roots in the RHP==.\n• A zero in the first column (rest of the row non-zero) is replaced by a small ε.")
Q("The characteristic equation of a system is s^{3} + 4s^{2} + Ks + 8 = 0. The system is stable for",
  "K > 2", "K > 8", "0 < K < 2", "K > 32",
  "Routh s^{1} row: (4K − 8)/4 > 0 → ==K > 2== (s^{0} = 8 > 0 always).")
Q("For G(s)H(s) = K(s + 2)/(s^{2} + 2s + 2), the angle of departure of the root locus from the complex pole at s = −1 + j1 is",
  "135°", "45°", "−45°", "225°",
  "Angle from the other pole (−1 − j1) = 90°; angle from the zero at −2 = tan^{−1}(1/1) = 45°.\nφ_{d} = 180° − Σ(pole angles) + Σ(zero angles) = 180° − 90° + 45° = ==135°==.")
Q("The point s = −2 + j2 lies on the root locus of G(s)H(s) = K/[s(s + 4)]. The value of K at this point is",
  "8", "4", "16", "2√2",
  "Magnitude condition: K = |s| × |s + 4| = |−2 + j2| × |2 + j2| = √8 × √8 = ==8==.\n• Check: s^{2} + 4s + 8 = 0 → s = −2 ± j2.")
Q("The root locus of a system with real coefficients is always",
  "Symmetrical about the real axis", "Symmetrical about the imaginary axis", "Confined to the left half-plane", "A circle",
  "Complex roots of a polynomial with real coefficients occur in conjugate pairs, so the root locus is ==symmetrical about the real axis==.")
Q("The phase angle of G(jω) = 10/[jω(jω + 10)] at ω = 10 rad/s is",
  "−135°", "−90°", "−180°", "−45°",
  "∠G = −90° − tan^{−1}(ω/10) = −90° − 45° = ==−135°==.")
Q("In the Bode magnitude plot of a type-2 system, the initial (low-frequency) slope is",
  "−40 dB/decade", "−20 dB/decade", "0 dB/decade", "+40 dB/decade",
  "Each pole at the origin contributes −20 dB/decade → type 2 gives ==−40 dB/decade== at low frequency.")
Q("For the open-loop transfer function G(s)H(s) = 2/(s + 1), the phase margin is",
  "120°", "60°", "90°", "30°",
  "|G| = 2/√(1 + ω^{2}) = 1 → ω_{gc} = √3 rad/s.\n∠G = −tan^{−1}√3 = −60° → PM = 180° − 60° = ==120°==.")
Q("On the G(jω)-plane, the constant-M locus for M = 1 (closed-loop magnitude equal to 1) is",
  "The straight line Re = −½", "A circle centred at the origin", "The imaginary axis", "A circle through −1 + j0",
  "|G/(1 + G)| = 1 → |G| = |1 + G| → the points equidistant from 0 and −1 → ==the vertical line x = −½==.\n• Other M-loci are circles.")
Q("A second-order system has ζ = 0.4. Its resonant peak M_{r} is about",
  "1.36", "1.0", "2.5", "0.73",
  "M_{r} = 1/(2ζ√(1 − ζ^{2})) = 1/(0.8 × 0.917) = ==1.36== (valid for ζ < 0.707).")
Q("Increasing the bandwidth of a control system generally",
  "Reduces the rise time (faster response) but passes more noise", "Increases the rise time", "Reduces the steady-state error to zero", "Makes the system unstable",
  "Bandwidth ∝ 1/rise time. A wider bandwidth gives a ==faster response but lets more high-frequency noise through==.")
Q("A phase-lag compensator behaves essentially as a",
  "Low-pass filter", "High-pass filter", "Band-stop filter", "Differentiator",
  "Lag network (1 + sT)/(1 + βsT), β > 1, attenuates high frequencies → ==low-pass==. It improves steady-state accuracy but slows the response.\n• Lead network behaves as a high-pass filter.")
Q("In the Ziegler–Nichols (ultimate gain) tuning method, the ultimate gain is K_{u} = 10 and the ultimate period is T_{u} = 2 s. For a PID controller, the proportional gain K_{p} is",
  "6", "5", "4.5", "10",
  "Z–N closed-loop rules for PID: K_{p} = 0.6K_{u} = ==6==, T_{i} = T_{u}/2 = 1 s, T_{d} = T_{u}/8 = 0.25 s.\n• P only: 0.5K_{u}; PI: 0.45K_{u}.")
Q("Increasing the gain of a proportional controller in a type-0 system",
  "Reduces the steady-state error but reduces the relative stability", "Makes the steady-state error zero", "Increases the steady-state error", "Has no effect on the transient response",
  "e_{ss} = 1/(1 + K_{p}) falls as K rises but never becomes zero; higher gain ==increases overshoot and may lead to instability==.")
Q("The eigenvalues of the matrix A = [0 1 0; 0 0 1; −6 −11 −6] are (rows separated by semicolons)",
  "−1, −2 and −3", "1, 2 and 3", "−1, −1 and −6", "−6, −11 and −6",
  "A is in companion (phase-variable) form → |sI − A| = s^{3} + 6s^{2} + 11s + 6 = (s + 1)(s + 2)(s + 3).\nEigenvalues: ==−1, −2, −3==.")
Q("A system is described by ẋ = −2x + u, y = 3x + u. Its transfer function Y(s)/U(s) is",
  "(s + 5)/(s + 2)", "3/(s + 2)", "(s + 3)/(s + 2)", "(3s + 1)/(s + 2)",
  "G(s) = C(sI − A)^{−1}B + D = 3/(s + 2) + 1 = ==(s + 5)/(s + 2)==.\n• A non-zero D means a direct feed-through (numerator and denominator of equal order).")
Q("A system has A = [−1 1; 0 −2] and B = [0; 1]. The system is",
  "Completely state controllable", "Not controllable", "Controllable only if C = [1 0]", "Unstable",
  "AB = [1; −2]; Q_{c} = [B AB] = [0 1; 1 −2], det = −1 ≠ 0 → rank 2 → ==completely controllable==.")
Q("A system has A = [−1 0; 0 −2] and C = [1 0]. The system is",
  "Not completely observable", "Completely observable", "Uncontrollable and observable", "Marginally stable",
  "Q_{o} = [C; CA] = [1 0; −1 0] → det = 0 → rank 1 → ==not completely observable== (the state x_{2} does not appear in the output).")
Q("The z-transform of the unit step sequence u(k) is",
  "z/(z − 1)", "1/(z − 1)", "z/(z + 1)", "1",
  "Z[u(k)] = Σ z^{−k} = 1/(1 − z^{−1}) = ==z/(z − 1)== for |z| > 1.")
Q("The transfer function of a zero-order hold (ZOH) with sampling period T is",
  "(1 − e^{−sT})/s", "1/s", "e^{−sT}", "(1 − e^{−sT})/s^{2}",
  "The ZOH output is a pulse of width T: u(t) − u(t − T) → ==(1 − e^{−sT})/s==.")
Q("A sampled-data (discrete) system is stable if all the poles of its pulse transfer function lie",
  "Inside the unit circle of the z-plane", "In the left half of the z-plane", "Outside the unit circle", "On the real axis of the z-plane",
  "z = e^{sT} maps the left half s-plane into ==the interior of the unit circle |z| < 1==.")
Q("A discrete system is described by y(k + 2) + 3y(k + 1) + 2y(k) = u(k). The system is",
  "Unstable, since its poles are at z = −1 and z = −2", "Stable, since its poles are at z = −1 and z = −2", "Stable, since its poles are at z = 1 and z = 2", "Marginally stable with poles at z = ±j",
  "Y/U = 1/(z^{2} + 3z + 2) → poles at z = −1 and −2. The pole at −2 lies outside the unit circle → ==unstable==.")
Q("In the s-plane to z-plane mapping z = e^{sT}, the imaginary (jω) axis of the s-plane maps onto",
  "The unit circle |z| = 1", "The real axis of the z-plane", "The origin z = 0", "The point z = 1 only",
  "s = jω → z = e^{jωT}, |z| = 1 → ==the unit circle==. The origin s = 0 maps to z = 1.")
Q("To apply the Routh criterion to a discrete-time system, the characteristic equation in z is first transformed using",
  "The bilinear (w) transformation z = (1 + w)/(1 − w)", "The Laplace transform", "The substitution z = s", "Partial fractions",
  "The ==bilinear (w) transformation== maps the inside of the unit circle onto the left half of the w-plane, so Routh's test can be used. Jury's test works directly in z.")
Q("AC servomotors are designed with a high rotor resistance mainly to obtain",
  "A linear torque–speed characteristic with negative slope (good damping)", "A high efficiency", "A high starting current", "Constant speed at all loads",
  "High R_{2}/X_{2} gives maximum torque near standstill and a ==nearly linear, negatively sloped torque–speed curve==, which provides stable, well-damped operation.")
Q("Adding tachogenerator (velocity) feedback to a position control system",
  "Increases the damping, reducing overshoot", "Reduces the damping", "Increases the type number", "Has no effect on the transient response",
  "Rate feedback adds a term proportional to velocity in the loop → ==effective damping increases== and overshoot falls (but the ramp error increases).")
Q("Which of the following is an open-loop control system?",
  "A traffic signal operated by a fixed timer", "A room air-conditioner with a thermostat", "Automatic voltage regulator of an alternator", "A float-controlled water tank",
  "A ==fixed-timer traffic signal== does not measure the traffic; the output does not affect the control action → open loop. The others measure the output and correct it (closed loop).")
Q("A first-order system with time constant T is given a unit step input. At t = 2T, its output reaches about",
  "86.5 % of the final value", "63.2 % of the final value", "95 % of the final value", "98.2 % of the final value",
  "c(t) = 1 − e^{−t/T} → at t = 2T: 1 − e^{−2} = ==0.865 (86.5 %)==.\n• t = T: 63.2 %; 3T: 95 %; 4T: 98.2 %.")

# ============================================================ 3. Analog Electronics
section("Analog Electronics")
Q("In the circuit shown, the silicon diode has a cut-in voltage of 0.7 V. The current I through the 2.2 kΩ resistor is",
  "6.5 mA", "6.8 mA", "4.1 mA", "2.7 mA",
  "With the diode removed, the voltage across 3.3 kΩ would be 15 × 3.3/5.5 = 9 V > 0.7 V, so the diode conducts and clamps the node at 0.7 V.\nI = (15 − 0.7)/2.2 kΩ = ==6.5 mA==.\n• Diode current = 6.5 − 0.7/3.3 = 6.29 mA.", fig="a_diode")
Q("For the Zener regulator shown, the current through the Zener diode is",
  "12 mA", "18 mA", "6 mA", "15 mA",
  "I_{S} = (30 − 12)/1 kΩ = 18 mA; I_{L} = 12/2 kΩ = 6 mA.\nI_{Z} = 18 − 6 = ==12 mA== (power in the Zener = 144 mW).", fig="a_zener")
Q("A 10 sin ωt input is applied to the clipper shown. Assuming an ideal diode, the output voltage v_{o} swings between",
  "+4 V and −10 V", "+10 V and −4 V", "+4 V and −4 V", "+14 V and −6 V",
  "The diode conducts when v_{o} tries to exceed +4 V, clamping the output at +4 V. For lower voltages the diode is off and v_{o} = v_{i}.\nOutput: ==+4 V to −10 V== (with a silicon diode the top level is 4.7 V).", fig="a_clip")
Q("For the voltage-divider bias circuit shown, the collector-emitter voltage V_{CE} is about",
  "4.3 V", "6.4 V", "2.9 V", "7.1 V",
  "V_{th} = 18 × 10/50 = 3.6 V; R_{th} = 40 ∥ 10 = 8 kΩ.\nI_{B} = (3.6 − 0.7)/(8 + 151 × 1) kΩ = 18.2 μA → I_{C} = 2.74 mA, I_{E} = 2.75 mA.\nV_{CE} = 18 − 2.74 × 4 − 2.75 × 1 = ==≈ 4.3 V==.", fig="a_vdb")
Q("For the fixed-bias circuit shown, the collector-emitter voltage V_{CE} is",
  "3 V", "6 V", "9 V", "1.5 V",
  "I_{B} = (12 − 0.7)/377 kΩ = 30 μA; I_{C} = βI_{B} = 3 mA.\nV_{CE} = 12 − 3 mA × 3 kΩ = ==3 V==.\n• Fixed bias has poor stability: S = 1 + β.", fig="a_fixed")
Q("For the ideal op-amp circuit shown, the output voltage v_{o} is",
  "−2 V", "−10 V", "+2 V", "−8 V",
  "Inverting summer: v_{o} = −(40/10 × 1.5 + 40/20 × (−2)) = −(6 − 4) = ==−2 V==.", fig="a_summer")
Q("For the ideal op-amp circuit shown, the output voltage v_{o} is",
  "12 V", "18 V", "15 V", "6 V",
  "V_{+} = 3 × 20/(10 + 20) = 2 V.\nNon-inverting gain = 1 + 50/10 = 6 → v_{o} = ==12 V==.", fig="a_noninv")
Q("For the difference amplifier shown (ideal op-amp), the output voltage v_{o} is",
  "5 V", "−5 V", "25 V", "1 V",
  "With equal resistor ratios: v_{o} = (R_{f}/R_{1})(V_{2} − V_{1}) = 5 × (5 − 4) = ==5 V==.", fig="a_diff")
Q("The 555 timer shown works as an astable multivibrator. Its output frequency is about",
  "583 Hz", "980 Hz", "1.44 kHz", "292 Hz",
  "f = 1.44/[(R_{A} + 2R_{B})C] = 1.44/[(4.7 + 20) kΩ × 0.1 μF] = 1.44/2.47 ms = ==≈ 583 Hz==.\n• Duty cycle = (R_{A} + R_{B})/(R_{A} + 2R_{B}) = 14.7/24.7 = 59.5 %.", fig="a_555")
Q("The RC phase-shift oscillator shown uses three identical sections with R = 6.5 kΩ and C = 10 nF. Its frequency of oscillation is about",
  "1 kHz", "2.45 kHz", "408 Hz", "6.5 kHz",
  "f = 1/(2πRC√6) = 1/(2π × 6.5 × 10^{3} × 10 × 10^{−9} × 2.449) = 1/(1.0 × 10^{−3}) = ==≈ 1 kHz==.\n• The amplifier gain must be at least 29 (each RC section gives 60°).", fig="a_rcosc")
Q("The output characteristics of a transistor with the DC load line are shown. The collector load resistance R_{C} is",
  "2 kΩ", "6 kΩ", "1 kΩ", "4 kΩ",
  "The load line meets V_{CE} at V_{CC} = 12 V and I_{C} at V_{CC}/R_{C} = 6 mA.\nR_{C} = 12 V/6 mA = ==2 kΩ==. The Q-point at the middle (6 V, 3 mA) gives maximum symmetrical swing.", fig="a_char")
Q("For the centre-tapped full-wave rectifier shown (ideal diodes, 15 V peak across each half of the secondary), the peak inverse voltage across each diode is",
  "30 V", "15 V", "21.2 V", "9.55 V",
  "When one diode conducts, the reverse-biased diode sees the full secondary: PIV = ==2V_{m} = 30 V==.\n• DC output = 2V_{m}/π = 9.55 V.\n• For a bridge rectifier, PIV = V_{m}.", fig="a_ctfw")
Q("The Einstein relation connecting the diffusion constant D and the mobility μ of carriers in a semiconductor is",
  "D/μ = kT/q = V_{T}", "Dμ = V_{T}", "D/μ = q/kT", "D = μ^{2}V_{T}",
  "==D/μ = kT/q = V_{T}== (≈ 26 mV at 300 K) for both electrons and holes.")
Q("An n-type silicon sample has a donor concentration of 10^{16} cm^{−3} and electron mobility 1350 cm^{2}/V·s. Its resistivity is about",
  "0.46 Ω·cm", "2.16 Ω·cm", "4.6 Ω·cm", "0.046 Ω·cm",
  "σ = n q μ_{n} = 10^{16} × 1.6 × 10^{−19} × 1350 = 2.16 S/cm.\nρ = 1/σ = ==0.46 Ω·cm==.")
Q("A silicon sample (n_{i} = 1.5 × 10^{10} cm^{−3}) is doped with 10^{15} donors/cm^{3}. The hole concentration at room temperature is",
  "2.25 × 10^{5} cm^{−3}", "1.5 × 10^{10} cm^{−3}", "10^{15} cm^{−3}", "4.4 × 10^{4} cm^{−3}",
  "Mass action law: np = n_{i}^{2} → p = (1.5 × 10^{10})^{2}/10^{15} = ==2.25 × 10^{5} cm^{−3}==.")
Q("As the donor concentration in an n-type semiconductor is increased, the Fermi level",
  "Moves closer to the conduction band", "Moves closer to the valence band", "Stays at the middle of the band gap", "Moves into the valence band",
  "More free electrons → E_{F} rises ==towards the conduction band==. In p-type material it moves towards the valence band.")
Q("The Hall effect is used to find",
  "The type of a semiconductor and its carrier concentration", "The band gap of a semiconductor", "The breakdown voltage of a diode", "The lifetime of minority carriers",
  "The sign of the Hall voltage gives ==n- or p-type==, and R_{H} = 1/(nq) gives the carrier concentration; with conductivity it also gives the mobility.")
Q("For a silicon diode (η = 1) at room temperature (V_{T} = 26 mV), increasing the forward voltage by 60 mV increases the forward current by a factor of about",
  "10", "2", "60", "e",
  "I ∝ e^{V/V_{T}} → ratio = e^{60/26} = e^{2.31} = ==≈ 10==.\n• Rule: about 60 mV per decade of current.")
Q("A varactor diode works on the principle that",
  "Its depletion (transition) capacitance varies with the reverse bias voltage", "Its resistance becomes negative in forward bias", "It emits light under forward bias", "It conducts heavily in reverse breakdown",
  "Under reverse bias, the depletion width W increases with voltage and C_{T} = εA/W falls → ==voltage-variable capacitance==, used in tuning circuits.")
Q("Compared with Zener breakdown, avalanche breakdown",
  "Occurs in lightly doped junctions and has a positive temperature coefficient", "Occurs in heavily doped junctions and has a negative temperature coefficient", "Occurs below 4 V", "Does not depend on doping",
  "Avalanche: lightly doped, wide depletion, V_{Z} > ~6 V, ==positive temperature coefficient==.\nZener: heavily doped, narrow depletion, V_{Z} < ~4 V, negative temperature coefficient.")
Q("A tunnel diode shows a negative-resistance region because",
  "Its very heavy doping makes the depletion layer extremely thin, allowing quantum tunnelling", "It is lightly doped", "It operates only in reverse breakdown", "It has no PN junction",
  "Doping of about 10^{19}–10^{20} cm^{−3} makes the junction ==so thin that electrons tunnel through==; as forward voltage rises, tunnelling falls → negative resistance (used in microwave oscillators).")
Q("Light is emitted by an LED because of",
  "Recombination of electrons and holes at a forward-biased junction", "Reverse breakdown of the junction", "Heating of the junction", "Tunnelling of electrons",
  "In a forward-biased direct band-gap junction (GaAs, GaAsP), ==electrons recombine with holes and release energy as photons==.")
Q("The maximum rectification efficiencies of half-wave and full-wave rectifiers (resistive load) are respectively",
  "40.6 % and 81.2 %", "50 % and 100 %", "81.2 % and 40.6 %", "28.7 % and 69.3 %",
  "η = P_{dc}/P_{ac}: half-wave = 4/π^{2} = ==40.6 %==; full-wave = 8/π^{2} = ==81.2 %==.")
Q("A full-wave rectifier with a capacitor filter of 1000 μF supplies a DC load current of 100 mA from a 50 Hz supply. The peak-to-peak ripple voltage is about",
  "1 V", "2 V", "0.5 V", "0.1 V",
  "V_{r(pp)} = I_{dc}/(2fC) = 0.1/(2 × 50 × 1000 × 10^{−6}) = ==1 V==.\n• For half-wave: I_{dc}/(fC).")
Q("A 10 V peak sine wave is applied to a positive clamper (ideal diode). The output waveform swings between",
  "0 V and +20 V", "−10 V and +10 V", "−20 V and 0 V", "0 V and +10 V",
  "A positive clamper charges the capacitor to 10 V and shifts the signal up by 10 V → negative peak at 0 V, positive peak at ==+20 V==.\n• A clamper shifts the DC level; the shape and peak-to-peak value do not change.")
Q("A BJT operates in the saturation region when",
  "Both the emitter-base and collector-base junctions are forward biased", "Both junctions are reverse biased", "The emitter-base junction is forward and the collector-base junction is reverse biased", "The emitter-base junction is reverse and the collector-base junction is forward biased",
  "Saturation: ==both junctions forward biased== (V_{CE} ≈ 0.2 V).\nActive: EB forward, CB reverse. Cut-off: both reverse. Inverse active: EB reverse, CB forward.")
Q("The Early effect (base-width modulation) in a BJT causes",
  "The collector current to rise slightly with V_{CE} in the active region", "The base current to become zero", "Thermal runaway", "The transistor to saturate",
  "Increasing V_{CB} widens the CB depletion region and narrows the effective base → β and I_{C} rise slightly → ==finite output resistance r_{o} = V_{A}/I_{C}==.")
Q("The h-parameter h_{ie} of a transistor in the CE configuration represents the",
  "Input resistance with the output short-circuited", "Output admittance with the input open-circuited", "Reverse voltage gain", "Forward current gain",
  "h_{ie} = v_{be}/i_{b} with v_{ce} = 0 → ==input resistance, output shorted==.\n• h_{fe}: current gain; h_{re}: reverse voltage ratio; h_{oe}: output admittance (input open).")
Q("A CE amplifier has h_{fe} = 100, h_{ie} = 1 kΩ and an effective AC load of 2 kΩ. Neglecting h_{re} and h_{oe}, its voltage gain is",
  "−200", "−100", "−50", "+200",
  "A_{v} = −h_{fe} R_{L}/h_{ie} = −100 × 2/1 = ==−200== (the minus sign shows the 180° phase shift).")
Q("A BJT is biased at a collector current of 1 mA at room temperature. Its transconductance g_{m} is about",
  "38.5 mS", "26 mS", "1 mS", "3.85 mS",
  "g_{m} = I_{C}/V_{T} = 1 mA/26 mV = ==38.5 mS==.\n• r_{π} = β/g_{m}.")
Q("Two identical non-interacting amplifier stages, each with an upper cut-off frequency of 1 MHz, are cascaded. The overall upper cut-off frequency is about",
  "644 kHz", "500 kHz", "1 MHz", "1.41 MHz",
  "f_{H(n)} = f_{H}√(2^{1/n} − 1) = 1 MHz × √(√2 − 1) = 1 × 0.644 = ==644 kHz==.\n• Cascading reduces bandwidth (lower cut-off rises, upper cut-off falls).")
Q("An op-amp has a unity-gain bandwidth (gain-bandwidth product) of 1 MHz. When used as an amplifier with a closed-loop gain of 100, its bandwidth is",
  "10 kHz", "100 kHz", "1 MHz", "1 kHz",
  "BW = GBW/gain = 1 MHz/100 = ==10 kHz==.")
Q("Voltage-shunt (shunt-shunt) negative feedback in an amplifier",
  "Decreases both the input and the output impedance", "Increases both the input and the output impedance", "Increases the input impedance and decreases the output impedance", "Decreases the input impedance and increases the output impedance",
  "Shunt mixing at input → Z_{in} falls; voltage sampling at output → Z_{out} falls → ==both decrease== (a trans-resistance amplifier).\n• Voltage-series: Z_{in} ↑, Z_{out} ↓; current-series: both ↑; current-shunt: Z_{in} ↓, Z_{out} ↑.")
Q("An amplifier with open-loop gain A = 500 uses negative feedback with β = 0.02. If A changes by 10 %, the closed-loop gain changes by about",
  "0.91 %", "10 %", "1.1 %", "0.02 %",
  "dA_{f}/A_{f} = (dA/A)/(1 + Aβ) = 10 %/(1 + 10) = ==0.91 %==. Closed-loop gain = 500/11 = 45.5.")
Q("A Wien bridge oscillator uses R = 10 kΩ and C = 0.01 μF in both arms. Its frequency of oscillation and the minimum amplifier gain required are",
  "1.59 kHz and 3", "1.59 kHz and 29", "15.9 kHz and 3", "650 Hz and 3",
  "f = 1/(2πRC) = 1/(2π × 10^{4} × 10^{−8}) = ==1.59 kHz==; feedback factor at f_{0} = 1/3 → gain ≥ ==3==.")
Q("A Colpitts oscillator has L = 10 μH and C_{1} = C_{2} = 200 pF. Its frequency of oscillation is about",
  "5.03 MHz", "3.56 MHz", "2.52 MHz", "7.1 MHz",
  "C_{eq} = C_{1}C_{2}/(C_{1} + C_{2}) = 100 pF.\nf = 1/(2π√(LC_{eq})) = 1/(2π√(10^{−5} × 10^{−10})) = ==5.03 MHz==.")
Q("The maximum theoretical efficiency of a transformer-coupled class A power amplifier is",
  "50 %", "25 %", "78.5 %", "100 %",
  "Transformer coupling removes the DC power in the load → η_{max} = ==50 %==.\n• Series-fed (resistive load) class A: 25 %; class B: 78.5 %.")
Q("In a push-pull amplifier, the output is free from",
  "Even harmonics", "Odd harmonics", "All harmonics", "Crossover distortion in class B operation",
  "The two halves work in antiphase, so ==even harmonics cancel== in the output transformer; odd harmonics remain.")
Q("A power transistor dissipates 10 W. The total thermal resistance from junction to ambient is 5 °C/W and the ambient temperature is 25 °C. The junction temperature is",
  "75 °C", "50 °C", "125 °C", "30 °C",
  "T_{j} = T_{a} + P_{D} θ_{ja} = 25 + 10 × 5 = ==75 °C==.\n• A larger heat sink lowers θ_{ja}.")
Q("The concept of a 'virtual ground' at the inverting input of an op-amp in an inverting amplifier means that this input is",
  "At ground potential but draws no current to ground", "Physically connected to ground", "At the supply voltage", "Floating at any potential",
  "With very high open-loop gain, V_{−} ≈ V_{+} = 0 → the node is ==at 0 V, yet no current flows into it== (ideal infinite input impedance).")
Q("A square wave applied to an op-amp integrator gives an output that is a",
  "Triangular wave", "Square wave", "Sine wave", "Train of spikes",
  "The integral of a constant is a ramp; alternate positive and negative levels give ==rising and falling ramps → triangular wave==.\n• A differentiator turns a triangular wave into a square wave.")
Q("An inverting Schmitt trigger uses an op-amp with output saturation levels of ±15 V and a positive-feedback divider of R_{1} = 10 kΩ (to ground) and R_{2} = 40 kΩ (from the output). The upper threshold voltage is",
  "+3 V", "+3.75 V", "+1.5 V", "+6 V",
  "β = R_{1}/(R_{1} + R_{2}) = 10/50 = 0.2.\nV_{UT} = +βV_{sat} = ==+3 V==; V_{LT} = −3 V; hysteresis = 6 V.")
Q("In a logarithmic amplifier using an op-amp, the element placed in the feedback path is a",
  "Diode or transistor (PN junction)", "Capacitor", "Resistor only", "Inductor",
  "The exponential I–V law of a ==PN junction in the feedback path== makes v_{o} ∝ −ln(v_{i}). Placing it at the input gives an antilog amplifier.")
Q("A 555 timer in monostable mode uses R = 47 kΩ and C = 10 μF. The width of the output pulse is about",
  "0.52 s", "0.33 s", "0.47 s", "1.04 s",
  "T = 1.1RC = 1.1 × 47 × 10^{3} × 10 × 10^{−6} = ==0.517 s==.")
Q("In a phase-locked loop (PLL),",
  "The lock range is wider than the capture range", "The capture range is wider than the lock range", "The lock and capture ranges are always equal", "The VCO is not needed",
  "Once locked, the PLL can track over a wider band than the band over which it can first acquire lock → ==lock range > capture range==.")
Q("A bistable multivibrator",
  "Has two stable states and changes state only when triggered", "Has no stable state", "Has one stable state and one quasi-stable state", "Produces a continuous square wave without any trigger",
  "Bistable (flip-flop): ==two stable states==, needs a trigger to switch. Monostable: one stable state. Astable: none (free-running).")
Q("A three-op-amp instrumentation amplifier has R = 10 kΩ in each of the two feedback resistors of the input stage, R_{G} = 1 kΩ, and a unity-gain difference stage. Its differential gain is",
  "21", "11", "20", "10",
  "A = 1 + 2R/R_{G} = 1 + 20/1 = ==21==. Gain is set by a single resistor R_{G}; CMRR is very high.")
Q("An LM317 adjustable regulator uses R_{1} = 240 Ω (between output and adjust) and R_{2} = 720 Ω (adjust to ground). Neglecting the adjust current, the output voltage is",
  "5 V", "3.75 V", "1.25 V", "6.25 V",
  "V_{o} = 1.25(1 + R_{2}/R_{1}) = 1.25(1 + 3) = ==5 V==.")
Q("An n-channel enhancement MOSFET has a threshold voltage of 2 V and a conduction parameter k = 0.5 mA/V^{2}. In saturation with V_{GS} = 4 V, the drain current is",
  "2 mA", "1 mA", "4 mA", "8 mA",
  "I_{D} = k(V_{GS} − V_{T})^{2} = 0.5 × (4 − 2)^{2} = ==2 mA==.\n• An enhancement MOSFET has no channel (I_{D} = 0) for V_{GS} < V_{T}.")
Q("An opto-coupler (opto-isolator), consisting of an LED and a phototransistor in one package, is mainly used to",
  "Transfer a signal while providing electrical isolation between two circuits", "Amplify light", "Regulate voltage", "Generate high-frequency oscillations",
  "The signal crosses the gap as light → ==electrical (galvanic) isolation== of several kV between, for example, a microcontroller and a power circuit.")

# ============================================================ 4. Digital Electronics
section("Digital Electronics")
Q("The output Y of the logic circuit shown is (′ denotes complement)",
  "ABC", "(AB)′ + C", "A + B + C′", "(ABC)′",
  "NAND output = (AB)′; NOT output = C′.\nY = [(AB)′ + C′]′ = AB · C = ==ABC== (De Morgan).", fig="d_gates")
Q("The circuit shown, built only with two-input NAND gates, realises the function",
  "A + B (OR)", "AB (AND)", "(A + B)′ (NOR)", "A ⊕ B (XOR)",
  "Each input NAND with its inputs tied is an inverter → A′ and B′.\nY = (A′B′)′ = A + B → ==OR gate== (3 NAND gates).", fig="d_nand")
Q("The minimal sum-of-products expression for the Karnaugh map shown is (′ denotes complement)",
  "D′ + A′B", "D′ + B", "C′D′ + A′B", "A′ + D′",
  "Columns CD = 00 and CD = 10 are all 1 → an 8-cell group = D′.\nRow AB = 01 is all 1 → a 4-cell group = A′B.\n==F = D′ + A′B==.", fig="d_kmap")
Q("For the 4 : 1 multiplexer shown (S_{1} = A is the MSB), the output Y is (′ denotes complement)",
  "A′(B ⊕ C) + AB", "A′B′C + AB′", "A ⊕ B ⊕ C", "A′(B ⊙ C) + AB",
  "Y = A′B′·I_{0} + A′B·I_{1} + AB′·I_{2} + AB·I_{3} = A′B′C + A′BC′ + 0 + AB.\nA′B′C + A′BC′ = A′(B ⊕ C) → ==Y = A′(B ⊕ C) + AB==.", fig="d_mux")
Q("The three-bit counter shown is driven by a 64 kHz clock. The frequency of the waveform at Q_{2} is",
  "8 kHz", "16 kHz", "21.3 kHz", "32 kHz",
  "Each toggle flip-flop divides by 2 → Q_{0} = 32 kHz, Q_{1} = 16 kHz, Q_{2} = ==8 kHz== (mod-8 ripple counter).", fig="d_ripple")
Q("The counter shown uses negative-edge-triggered flip-flops, with Q of each stage driving the clock of the next. It works as a",
  "3-bit asynchronous (ripple) up counter", "3-bit synchronous up counter", "3-bit ripple down counter", "3-bit ring counter",
  "Negative-edge clocking from Q gives each stage toggling when the previous stage goes 1 → 0 → the count ==increases (up counter)==; the clock ripples through, so it is asynchronous.\n• Clocking from Q′ (or positive edge from Q) gives a down counter.", fig="d_ripple")
Q("The clock, J and K waveforms applied to a negative-edge-triggered JK flip-flop are shown. Q is 0 initially. The values of Q after the falling clock edges 1 to 7 (dashed lines) are",
  "1, 0, 0, 0, 1, 0, 0", "1, 1, 0, 0, 1, 0, 0", "1, 0, 1, 0, 1, 0, 1", "0, 1, 0, 0, 1, 1, 0",
  "Edge 1: J = 1, K = 0 → set, Q = 1. Edge 2: J = K = 1 → toggle, Q = 0. Edge 3: J = 0, K = 1 → reset, 0. Edge 4: J = K = 0 → hold, 0. Edge 5: toggle → 1. Edge 6: toggle → 0. Edge 7: hold → 0.\n==Q = 1, 0, 0, 0, 1, 0, 0==.", fig="d_jktime")
Q("A 3-to-8 decoder and an OR gate are connected as shown (A = MSB). The function F is",
  "A ⊕ B ⊕ C", "A + B + C", "AB + BC + CA", "(A ⊕ B ⊕ C)′",
  "F = Σm(1, 2, 4, 7): the minterms with an odd number of 1s → ==F = A ⊕ B ⊕ C== (the sum output of a full adder).", fig="d_dec")
Q("The CMOS circuit shown (two p-MOS in series between V_{DD} and Y, two n-MOS in parallel between Y and ground) is a",
  "Two-input NOR gate", "Two-input NAND gate", "Two-input AND gate", "Two-input XOR gate",
  "Y = 1 only when both p-MOS are ON (A = B = 0); any 1 input turns an n-MOS ON and pulls Y low → ==NOR==.\n• NAND: p-MOS in parallel, n-MOS in series.", fig="d_cmos")
Q("The 4-bit serial-in serial-out shift register shown is clocked at 1 MHz. The delay between a bit entering at D_{in} and appearing at the output is",
  "4 μs", "1 μs", "8 μs", "0.25 μs",
  "The bit moves one stage per clock; it reaches the output after 4 clock pulses = 4 × 1 μs = ==4 μs==.\n• A SISO register is used as a digital delay line.", fig="d_shift")
Q("The octal number (725)_{8} in decimal is",
  "469", "725", "479", "365",
  "7 × 64 + 2 × 8 + 5 = 448 + 16 + 5 = ==469==.")
Q("The hexadecimal number (3A7)_{16} in decimal is",
  "935", "937", "3107", "919",
  "3 × 256 + 10 × 16 + 7 = 768 + 160 + 7 = ==935==.")
Q("The decimal number 47 in BCD (8421 code) is",
  "0100 0111", "0010 1111", "0101 0111", "0100 1000",
  "Each decimal digit is coded separately: 4 → 0100, 7 → 0111 → ==0100 0111==.\n• Binary 47 = 101111 (not the same as BCD).")
Q("When two BCD digits are added and the sum exceeds 9 (or a carry is produced), the correction needed is to",
  "Add 0110 (6) to the sum", "Subtract 0110 from the sum", "Add 0011 (3) to the sum", "Take the 2's complement of the sum",
  "There are 6 invalid codes (1010–1111) → ==add 6 (0110)== to skip them and generate the correct BCD carry.")
Q("The Excess-3 code of the decimal digit 5 is",
  "1000", "0101", "0111", "1001",
  "Excess-3 = BCD + 3 → 5 + 3 = 8 → ==1000==. Excess-3 is a self-complementing code.")
Q("The 8-bit 2's complement representation of −25 is",
  "11100111", "11100110", "10011001", "00011001",
  "+25 = 00011001 → 1's complement 11100110 → add 1 → ==11100111==.")
Q("The range of signed integers that can be represented with 8 bits in 2's complement form is",
  "−128 to +127", "−127 to +127", "−128 to +128", "0 to 255",
  "n bits: −2^{n−1} to 2^{n−1} − 1 → ==−128 to +127== (only one representation of zero).")
Q("The Boolean expression A(A′ + B) simplifies to",
  "AB", "A", "A + B", "B",
  "AA′ + AB = 0 + AB = ==AB==.")
Q("The Boolean expression (A + B)(A + B′) simplifies to",
  "A", "B", "AB", "1",
  "(A + B)(A + B′) = A + BB′ = A + 0 = ==A== (distributive law A + BC = (A + B)(A + C)).")
Q("The dual of the Boolean expression A + BC is",
  "A(B + C)", "A′(B′ + C′)", "A + B + C", "(A + B)C",
  "Dual: interchange + and ·, 0 and 1 (variables unchanged) → ==A · (B + C)==.")
Q("The number of different Boolean functions possible with three variables is",
  "256", "8", "64", "512",
  "A truth table has 2^{3} = 8 rows; each row output can be 0 or 1 → 2^{8} = ==256== functions (in general 2^{2^n}).")
Q("The function F(A, B, C) = Σm(0, 2, 5, 7) written as a product of maxterms is",
  "ΠM(1, 3, 4, 6)", "ΠM(0, 2, 5, 7)", "ΠM(1, 3, 5, 7)", "ΠM(2, 4, 6, 7)",
  "Maxterms are the missing minterm numbers → ==ΠM(1, 3, 4, 6)==.")
Q("The function F(A, B, C, D) = Σm(0, 1, 2, 3, 8, 9, 10, 11) simplifies to (′ denotes complement)",
  "B′", "A′", "C′", "A′B′ + AB′C",
  "All eight minterms have B = 0 (0000–0011, 1000–1011) → an 8-cell group → ==F = B′==.")
Q("With don't-care conditions, F(A, B, C, D) = Σm(1, 3, 7, 11, 15) + d(0, 2, 5). The minimal SOP expression is (′ denotes complement)",
  "CD + A′D", "CD + A′B′", "CD + B′D", "C + A′D",
  "Quad CD = 11 column: m3, m7, m15, m11 → CD.\nQuad m1, m3, m5(d), m7 → A′D.\n==F = CD + A′D== (don't-cares 0 and 2 are left out as they are not needed).")
Q("The borrow output of a half subtractor (A − B) is",
  "A′B", "AB′", "A ⊕ B", "AB",
  "Borrow = 1 only for A = 0, B = 1 → ==A′B==; difference = A ⊕ B.")
Q("In a 1-bit magnitude comparator with inputs A and B, the output for A > B is",
  "AB′", "A′B", "A ⊙ B", "A + B′",
  "A > B only when A = 1 and B = 0 → ==AB′==. A < B: A′B; A = B: A ⊙ B (XNOR).")
Q("A priority encoder differs from an ordinary encoder in that",
  "When several inputs are active, it gives the code of the highest-priority input", "It has more outputs than inputs", "It converts binary to decimal", "It needs a clock",
  "If two or more inputs are HIGH at once, a priority encoder outputs ==the code of the input with the highest priority== and usually has a 'valid' output.")
Q("An even-parity generator for a 4-bit data word is built with",
  "XOR gates", "AND gates", "NOR gates only", "Flip-flops",
  "Parity bit P = A ⊕ B ⊕ C ⊕ D makes the total number of 1s even → ==XOR gates==.")
Q("The minimum number of multiplexers needed to build a 32 : 1 multiplexer using 8 : 1 and 4 : 1 multiplexers is",
  "5", "4", "6", "8",
  "First level: 32/8 = 4 multiplexers of 8 : 1; second level: one 4 : 1 to select among them → ==5==.")
Q("The Gray code 1101 corresponds to the binary number",
  "1001", "1011", "1110", "0110",
  "b_{3} = g_{3} = 1; b_{2} = b_{3} ⊕ g_{2} = 0; b_{1} = b_{2} ⊕ g_{1} = 0; b_{0} = b_{1} ⊕ g_{0} = 1 → ==1001==.")
Q("The characteristic equation of a JK flip-flop is (′ denotes complement)",
  "Q_{n+1} = JQ_{n}′ + K′Q_{n}", "Q_{n+1} = J + K′Q_{n}", "Q_{n+1} = JK + Q_{n}", "Q_{n+1} = J′Q_{n} + KQ_{n}′",
  "==Q_{n+1} = JQ′ + K′Q==.\n• D: Q_{n+1} = D; T: Q_{n+1} = T ⊕ Q; SR: Q_{n+1} = S + R′Q (SR = 0).")
Q("In an SR latch built with NOR gates, the input condition S = 0, R = 0",
  "Holds the previous state (no change)", "Sets Q to 1", "Resets Q to 0", "Is the forbidden state",
  "NOR latch: S = R = 0 → ==no change==; S = 1 → set; R = 1 → reset; S = R = 1 is not allowed.\n• For a NAND latch (active-low inputs), S = R = 0 is the forbidden input.")
Q("In the excitation table of a JK flip-flop, the transition of Q from 0 to 1 requires",
  "J = 1, K = X (don't care)", "J = 1, K = 1", "J = X, K = 0", "J = 0, K = 1",
  "0 → 1 can be obtained by set (J = 1, K = 0) or toggle (J = 1, K = 1) → ==J = 1, K = X==.\n• 1 → 0: J = X, K = 1.")
Q("The hold time of a flip-flop is the minimum time for which",
  "The data input must remain stable after the active clock edge", "The data must be stable before the clock edge", "The clock must remain HIGH", "The output takes to change after the clock edge",
  "Hold time: data must stay stable ==after== the clock edge. Set-up time: stable ==before== the edge. Propagation delay: clock edge to output change.")
Q("The main advantage of a synchronous counter over a ripple counter is that",
  "All flip-flops change together, so there is no cumulative propagation delay", "It uses fewer gates", "It needs no clock", "It can count only up",
  "All stages share the same clock → the delay is one flip-flop delay plus gating, ==not the sum of all stage delays== → higher maximum clock frequency and no decoding glitches.")
Q("A ring counter made with 4 flip-flops has",
  "4 states", "8 states", "16 states", "2 states",
  "A single 1 circulates through the 4 flip-flops → ==4 states== (n states for n flip-flops).\n• A Johnson counter with n flip-flops has 2n states.")
Q("A mod-6 ripple counter is made from a 3-bit binary up counter by clearing all flip-flops when the count reaches 110. The NAND gate driving the CLEAR inputs is fed from",
  "Q_{2} and Q_{1}", "Q_{1} and Q_{0}", "Q_{2} and Q_{0}", "Q_{2}, Q_{1} and Q_{0}",
  "Count 6 = 110 is the first state with Q_{2} = Q_{1} = 1 → a NAND of ==Q_{2} and Q_{1}== resets the counter to 000 (states 0–5 remain).")
Q("A standard TTL gate has V_{OH(min)} = 2.4 V and V_{IH(min)} = 2.0 V. Its HIGH-state noise margin is",
  "0.4 V", "2.0 V", "2.4 V", "0.8 V",
  "NM_{H} = V_{OH(min)} − V_{IH(min)} = 2.4 − 2.0 = ==0.4 V==.\n• NM_{L} = V_{IL(max)} − V_{OL(max)} = 0.8 − 0.4 = 0.4 V.")
Q("A TTL gate can sink 16 mA in the LOW state, while each standard TTL input draws 1.6 mA when LOW. The LOW-state fan-out is",
  "10", "16", "8", "20",
  "Fan-out = I_{OL}/I_{IL} = 16/1.6 = ==10==.")
Q("Two TTL gate outputs can be connected together to form a wired-AND connection only if the gates have",
  "Open-collector outputs (with a pull-up resistor)", "Totem-pole outputs", "Schmitt-trigger inputs", "Three-state outputs that are both enabled",
  "Wiring totem-pole outputs can short V_{CC} to ground. ==Open-collector outputs with a common pull-up== give a safe wired-AND.")
Q("A CMOS gate drives a load capacitance of 50 pF at 1 MHz from a 5 V supply. Its dynamic power dissipation is about",
  "1.25 mW", "0.25 mW", "12.5 mW", "250 μW",
  "P_{D} = CV^{2}f = 50 × 10^{−12} × 25 × 10^{6} = ==1.25 mW==.\n• CMOS power grows with frequency; static power is almost zero.")
Q("A three-state (tri-state) buffer, when its enable input is inactive, presents at its output",
  "A high-impedance (floating) state", "Logic 0", "Logic 1", "The complement of the input",
  "Disabled tri-state output is ==high impedance==, effectively disconnected, so several devices can share a bus.")
Q("Dynamic RAM (DRAM) needs periodic refreshing because",
  "Each bit is stored as charge on a tiny capacitor, which leaks away", "Its flip-flops lose their state", "It is read-only", "Its data is stored magnetically",
  "A DRAM cell is one transistor and ==one capacitor whose charge leaks== → refresh every few milliseconds.\n• SRAM uses flip-flops (no refresh, faster, costlier).")
Q("The number of 1K × 8 memory chips needed to build an 8K × 16 memory is",
  "16", "8", "32", "4",
  "Chips = (8K/1K) × (16/8) = 8 × 2 = ==16==.")
Q("In a PROM used as a programmable logic device,",
  "The AND array is fixed (a full decoder) and the OR array is programmable", "Both AND and OR arrays are programmable", "The AND array is programmable and the OR array is fixed", "Neither array is programmable",
  "PROM: ==fixed AND (all minterms), programmable OR==. PLA: both programmable. PAL: programmable AND, fixed OR.")
Q("A 6-bit R-2R ladder DAC has a step size of 0.1 V. For the digital input 101010, the analog output is",
  "4.2 V", "2.1 V", "6.3 V", "4.0 V",
  "101010 in binary = 32 + 8 + 2 = 42.\nV_{o} = 42 × 0.1 V = ==4.2 V== (full scale = 63 × 0.1 = 6.3 V).\n• An R-2R ladder needs only two resistor values, whatever the number of bits.")
Q("A 3-bit flash (parallel) ADC needs",
  "7 comparators", "3 comparators", "8 comparators", "6 comparators",
  "A flash ADC needs 2^{n} − 1 comparators → 2^{3} − 1 = ==7==. It is the fastest ADC but the comparator count doubles with each bit.")
Q("An 8-bit successive-approximation ADC uses a 1 MHz clock and needs one clock per bit. Its conversion time is",
  "8 μs", "256 μs", "1 μs", "255 μs",
  "SAR ADC conversion time = n clock periods = 8 × 1 μs = ==8 μs==, independent of the input level.\n• A counter-type ADC may need up to 2^{n} − 1 clocks.")


# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsc2", os.path.join(_here, "figs-combined-02.py"))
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
  "id": "tnpsc-ae-combined-02", "exam": "TNPSC AE",
  "title": "Combined Subject Test 2 – Power Systems, Control Systems & Electronics",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "This combined test covers Power Systems, Control Systems, Analog Electronics and Digital Electronics, designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus, to give you the actual exam experience.",
    "200 questions · 300 marks · 3 hours. Each question carries 1½ marks. There is no negative marking.",
    "Each question has options (A) to (D) and (E) Answer not known.",
    "Keep calm and be patient. Read each question carefully, understand it, and then give your answer. All the best!"
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Combined Subject Test 2 – Power Systems + Control Systems + Analog Electronics + Digital Electronics.\n"
       "// Generated by tools/gen-tnpsc-ae-combined-02.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-combined-02\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
