# Generates the four Power Systems chapter-wise tests (Level 1):
#   data/tnpsc-ae-power-systems-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit VI — Power Systems.
# New questions in the exam's style (figure-based numericals + short theory), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-power-systems-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))


# ============================================================ Chapter 1
chapter(1, "Generation, Economics & Per-Unit System",
        "Single-line diagram, per-unit quantities, hydro, thermal and nuclear stations, pumped storage, cogeneration, "
        "load curves, demand, load, diversity and capacity factors, tariffs, power factor economics and economic dispatch")

Q("The daily load curve of a power station is shown. The energy generated in the day and the average load are",
  "1680 MWh and 70 MW", "2400 MWh and 100 MW", "1680 MWh and 100 MW", "1440 MWh and 60 MW",
  "Energy = area under the load curve = (40 + 80 + 100 + 60) × 6 = ==1680 MWh==.\n"
  "Average load = 1680 / 24 = ==70 MW==.\n"
  "Tip: Load factor = 70 / 100 = 70 %, and the peak (100 MW) occurs between 12 h and 18 h.\n"
  "• Area under load curve = energy (MWh)\n• Average load = energy / hours", fig="g_load")
Q("In the single-line diagram shown, a common base of 100 MVA and 132 kV (on the line side) is chosen. The per-unit reactance of the line is",
  "0.344 pu", "0.034 pu", "0.6 pu", "0.172 pu",
  "Base impedance on the line side: Z_{base} = (kV)^{2} / MVA = 132^{2} / 100 = 174.24 Ω.\n"
  "X_{pu} = 60 / 174.24 = ==0.344 pu==.\n"
  "Tip: Ohmic values are converted with the base impedance of the zone in which they lie.\n"
  "• Z_{base} = kV^{2} / MVA\n• Z_{pu} = Z_{actual} / Z_{base}", fig="g_sld")

Q("A generator has a reactance of 0.12 pu on its own rating of 40 MVA, 11 kV. Its per-unit reactance on a new base of 100 MVA, 11.5 kV is about",
  "0.274 pu", "0.300 pu", "0.287 pu", "0.328 pu",
  "Z_{new} = Z_{old} × (MVA_{new} / MVA_{old}) × (kV_{old} / kV_{new})^{2}.\n"
  "= 0.12 × (100 / 40) × (11 / 11.5)^{2} = 0.3 × 0.915 = ==0.274 pu==.\n"
  "Tip: Per-unit impedance rises with the MVA base and falls with the square of the kV base.\n"
  "• Z_{pu} ∝ MVA_{base}\n• Z_{pu} ∝ 1 / kV_{base}^{2}")

Q("A transformer rated 25 MVA has a leakage reactance of 0.08 pu. Referred to its 66 kV winding, the actual reactance is about",
  "13.94 Ω", "1.39 Ω", "21.1 Ω", "8.71 Ω",
  "Z_{base} = 66^{2} / 25 = 174.24 Ω.\n"
  "X = 0.08 × 174.24 = ==13.94 Ω==.\n"
  "• Actual ohms = Z_{pu} × Z_{base}\n• The same pu value gives different ohms on the HV and LV sides")

Q("For a three-phase system, the base current corresponding to a base of 50 MVA and 132 kV is about",
  "218.7 A", "378.8 A", "126.3 A", "656.1 A",
  "I_{base} = MVA_{base} / (√3 × kV_{base}) = 50 × 10^{6} / (√3 × 132 × 10^{3}) = ==218.7 A==.\n"
  "Tip: In three-phase work, line-to-line kV and three-phase MVA are used as bases.\n"
  "• I_{base} = MVA / (√3 kV)\n• Z_{base} = kV^{2} / MVA")

Q("For the hydro-electric scheme shown, the electrical power output is about",
  "33.4 MW", "39.2 MW", "28.4 MW", "3.4 MW",
  "P = ρ g Q H η = 1000 × 9.81 × 50 × 80 × 0.85 W.\n"
  "= 33.35 × 10^{6} W ≈ ==33.4 MW==.\n"
  "Tip: Shortcut: P (kW) = 9.81 Q H η, with Q in m³/s and H in m.\n"
  "• P = 9.81 Q H η kW\n• Output depends on both head and discharge", fig="g_hydro")

QF("For a hydro plant with a low head (below about 30 m) and a large discharge, the most suitable turbine is",
   ["Kaplan turbine", "Pelton wheel", "Francis turbine", "Turgo impulse turbine"], 0,
   "Low head, large flow → propeller-type reaction turbine with adjustable blades: the ==Kaplan turbine==.\n"
   "Medium head → Francis. High head, small flow → Pelton (impulse).\n"
   "• High head: Pelton (impulse)\n• Medium head: Francis\n• Low head: Kaplan / propeller")

QF("In the steam power plant cycle shown, block X receives the exhaust steam from the turbine, turns it back into water and keeps a vacuum at the turbine exhaust. Block X is the",
   ["Condenser", "Economiser", "Superheater", "Deaerator"], 0,
   "The exhaust steam is condensed in the ==condenser== by circulating cooling water.\n"
   "The low back pressure (vacuum) raises the work done per kg of steam, so efficiency improves.\n"
   "• Condenser: steam → water, maintains vacuum\n• Cooling tower cools the condenser water", fig="g_steam")

Q("A thermal station uses 0.6 kg of coal per kWh generated. The calorific value of the coal is 25 000 kJ/kg. The overall efficiency of the station is",
  "24 %", "30 %", "20 %", "36 %",
  "1 kWh = 3600 kJ.\n"
  "Heat input per kWh = 0.6 × 25 000 = 15 000 kJ.\n"
  "η = 3600 / 15 000 = ==24 %==.\n"
  "Tip: Heat rate (kJ/kWh) = 3600 / η.\n"
  "• η_{overall} = 3600 / (coal per kWh × CV)\n• Thermal stations: about 25–35 % efficient")

QF("In a fast breeder reactor, the coolant normally used is",
   ["Liquid sodium", "Ordinary water", "Heavy water", "Carbon dioxide at low pressure"], 0,
   "Fast reactors run with a high power density and use fast neutrons, so a coolant that does not slow neutrons and carries heat well is needed: ==liquid sodium==.\n"
   "• Fast breeder: no moderator, liquid-metal (sodium) coolant\n• Breeds Pu-239 from U-238")

QF("The pressurised heavy water reactors (PHWR) used widely in India use",
   ["Natural uranium as fuel and heavy water as moderator and coolant", "Enriched uranium as fuel and graphite as moderator",
    "Thorium as fuel and light water as moderator", "Plutonium as fuel and sodium as coolant"], 0,
   "Heavy water absorbs very few neutrons, so a PHWR can run on ==natural uranium, with heavy water as both moderator and coolant==.\n"
   "• PHWR: natural U, D_{2}O moderator and coolant\n• BWR / PWR: enriched U, light water")

Q("In the pumped-storage plant shown, 1000 MWh of off-peak energy is used for pumping. The energy that can be returned to the grid during the peak is about",
  "748 MWh", "850 MWh", "880 MWh", "1000 MWh",
  "Overall cycle efficiency = η_{P} × η_{T} = 0.85 × 0.88 = 0.748.\n"
  "Energy returned = 1000 × 0.748 = ==748 MWh==.\n"
  "Tip: Although energy is lost, the plant is economical because cheap off-peak energy is turned into costly peak energy.\n"
  "• Overall efficiency = pumping η × generating η (about 70–75 %)", fig="g_pump")

QF("In a cogeneration plant working on a topping cycle,",
   ["Electricity is produced first and the rejected heat is then used for the process",
    "Process heat is produced first and the waste heat is then used to generate electricity",
    "Only electricity is produced at very high efficiency", "Steam is bought from outside to run the turbine"], 0,
   "Topping cycle: fuel → ==power generation first, then the exhaust/extracted heat feeds the process== (e.g. sugar mills, refineries).\n"
   "Bottoming cycle: high-temperature process first, its waste heat then makes power.\n"
   "• Cogeneration = combined heat and power (CHP)\n• Overall fuel utilisation can exceed 70–80 %")

Q("The annual load duration curve of a system is a straight line, as shown. The energy supplied in a year is",
  "657 GWh", "525.6 GWh", "1051.2 GWh", "328.5 GWh",
  "The area under the load duration curve is the energy.\n"
  "Average load = (120 + 30) / 2 = 75 MW.\n"
  "Energy = 75 × 8760 = 657 000 MWh = ==657 GWh==.\n"
  "• Load duration curve: loads arranged in descending order\n• Area = energy; average height = average load", fig="g_ldc")

Q("A 60 MW station has a maximum demand of 50 MW and an annual load factor of 60 %. Its plant capacity factor is",
  "50 %", "60 %", "83.3 %", "72 %",
  "Average load = 0.6 × 50 = 30 MW.\n"
  "Capacity factor = average load / installed capacity = 30 / 60 = ==50 %==.\n"
  "Tip: Capacity factor = load factor × (maximum demand / plant capacity) = 0.6 × 50/60.\n"
  "• Capacity factor = average load / rated capacity\n• Utilisation factor = maximum demand / rated capacity")

Q("Four feeders have individual maximum demands of 25 MW, 30 MW, 20 MW and 15 MW. The maximum demand on the station is 75 MW. The diversity factor is",
  "1.2", "0.83", "1.25", "1.33",
  "Diversity factor = sum of individual maximum demands / maximum demand on the station.\n"
  "= (25 + 30 + 20 + 15) / 75 = 90 / 75 = ==1.2==.\n"
  "Tip: A higher diversity factor means a smaller plant is needed, so the cost per unit falls.\n"
  "• Diversity factor ≥ 1\n• Demand factor ≤ 1")

QF("A three-part tariff (Doherty tariff) consists of",
   ["A fixed charge, a charge per kW of maximum demand and a charge per kWh of energy",
    "A charge per kWh only, at three different rates", "A charge per kVA, a charge per kVAR and a meter rent",
    "Peak, off-peak and night charges per kWh"], 0,
   "Three-part tariff = ==fixed sum (customer charge) + ₹ per kW of maximum demand + ₹ per kWh==.\n"
   "Two-part (Hopkinson) tariff = ₹ per kW of maximum demand + ₹ per kWh.\n"
   "• Fixed charge: meter, billing, service costs\n• Demand charge: plant capacity; energy charge: fuel")

Q("A consumer is billed under a two-part tariff of ₹ 300 per kW of maximum demand per year plus ₹ 4 per kWh. The maximum demand is 50 kW and the annual load factor is 40 %. The overall cost per kWh is about",
  "₹ 4.09", "₹ 4.34", "₹ 4.00", "₹ 7.00",
  "Energy = 50 × 0.4 × 8760 = 175 200 kWh.\n"
  "Bill = 300 × 50 + 4 × 175 200 = 15 000 + 700 800 = ₹ 7 15 800.\n"
  "Cost per kWh = 715 800 / 175 200 = ==₹ 4.09==.\n"
  "Tip: A better load factor spreads the fixed demand charge over more units, so the average cost falls.\n"
  "• Overall cost per kWh falls as load factor rises")

Q("Two units have incremental fuel costs IC_{1} = 0.02P_{1} + 16 and IC_{2} = 0.03P_{2} + 14 (₹/MWh, P in MW). Neglecting losses, for a total load of 300 MW the economic share of unit 1 is",
  "140 MW", "160 MW", "150 MW", "120 MW",
  "For economic dispatch, both units run at the same incremental cost λ.\n"
  "P_{1} = (λ − 16)/0.02, P_{2} = (λ − 14)/0.03, P_{1} + P_{2} = 300.\n"
  "Solving gives λ = 18.8 ₹/MWh, P_{1} = ==140 MW== and P_{2} = 160 MW.\n"
  "Check: 0.02 × 140 + 16 = 18.8 = 0.03 × 160 + 14.\n"
  "• Neglecting losses: equal incremental cost rule\n• With losses: IC × penalty factor equal")

QF("Which type of power station has the highest capital cost but the lowest running cost?",
   ["Hydro-electric station", "Diesel station", "Gas turbine station", "Steam station burning imported coal"], 0,
   "A ==hydro station== needs a dam, tunnels and penstocks (high capital cost) but uses free water as fuel (very low running cost).\n"
   "• Hydro: high capital, low running cost, long life\n• Diesel / gas: low capital, high fuel cost")

QF("In the single-line diagram symbols shown, the symbol of a circuit breaker is",
   ["B", "A", "C", "D"], 0,
   "A = two-winding transformer (two circles).\n==B = circuit breaker (square box)==.\n"
   "C = isolator / disconnecting switch (open blade).\nD = lightning arrester (to earth).\n"
   "• SLD: one line represents all three phases\n• Shows ratings, impedances and switching devices", fig="g_symbols")

QF("The main advantage of interconnecting power stations through a grid is that",
   ["The total reserve capacity needed is reduced", "The fault level of every bus is reduced",
    "Each station can work at a different frequency", "Transmission losses become zero"], 0,
   "With interconnection, stations help each other during outages and peaks, so ==less standby (reserve) plant is needed== and plants run more economically.\n"
   "The fault level actually rises with interconnection.\n"
   "• Grid: less reserve, better load factor, economic loading\n• Drawback: higher fault levels")

QF("Which factor is the MOST important when selecting a site for a large coal-fired steam station?",
   ["Availability of plenty of cooling water and easy coal transport", "A high head of water", "Distance from any railway line",
    "Location at the top of a hill"], 0,
   "A steam station needs large amounts of ==cooling water for the condensers and a cheap way to bring coal== (rail / pit-head).\n"
   "• Steam plant site: water, coal transport, ash disposal, land\n• Pit-head stations avoid coal transport")

QF("In a nuclear reactor, the reflector surrounding the core",
   ["Bounces back escaping neutrons into the core", "Absorbs excess neutrons to control power",
    "Cools the fuel rods", "Shields the operators from gamma rays"], 0,
   "The ==reflector sends leaking neutrons back into the core==, so less fuel is needed for criticality. It is usually made of the moderator material.\n"
   "Control rods absorb neutrons; the biological shield protects people.\n"
   "• Core, moderator, control rods, coolant, reflector, shield")

QF("In a reaction-turbine hydro plant, the draft tube is provided mainly to",
   ["Recover kinetic energy of the water leaving the turbine and allow the turbine to be set above tail-race level",
    "Prevent water hammer in the penstock", "Remove floating debris before the water enters the penstock",
    "Spill excess flood water safely"], 0,
   "The draft tube is a diverging tube from the runner outlet to the tail race. It ==recovers the exit kinetic energy as pressure head== and lets the turbine sit above tail water without losing head.\n"
   "• Draft tube: reaction turbines (Francis, Kaplan)\n• Trash rack: debris; spillway: flood water")

Q("The tariff charges ₹ 100 per kVA of maximum demand per year. A shunt capacitor bank costs ₹ 60 per kVAR per year (interest and depreciation). The most economical power factor to which the load should be raised is",
  "0.8", "0.6", "0.9", "0.95",
  "Most economical pf, cos φ_{2} = √(1 − (y / x)^{2}), where x = ₹/kVA and y = ₹/kVAR.\n"
  "= √(1 − (60 / 100)^{2}) = √0.64 = ==0.8==.\n"
  "Tip: Raising pf beyond this point costs more in capacitors than it saves in kVA charges.\n"
  "• Economical pf = √(1 − (y/x)^{2})\n• Unity pf is rarely economical")

Q("A 40 MW station runs at an annual load factor of 55 % with its maximum demand equal to the rated capacity. The energy generated in a year is about",
  "192.7 GWh", "175.2 GWh", "220.0 GWh", "350.4 GWh",
  "Average load = 0.55 × 40 = 22 MW.\n"
  "Energy = 22 × 8760 = 192 720 MWh ≈ ==192.7 GWh==.\n"
  "• Annual energy = maximum demand × load factor × 8760")

QF("Which of the following helps to improve the load factor of a power system?",
   ["Off-peak (time-of-day) tariffs that shift loads to night hours", "Adding more lighting load at the evening peak",
    "Increasing the maximum demand charge only for night users", "Running all motors only during the peak hours"], 0,
   "Load factor improves when the valleys of the load curve are filled. ==Time-of-day tariffs, night pumping and storage== shift load away from the peak.\n"
   "• Better load factor → lower cost per kWh\n• Methods: ToD tariff, pumped storage, staggering industry hours")

QF("One important advantage of the per-unit system is that",
   ["The per-unit impedances of machines of a given type lie in a narrow range, whatever their size",
    "All impedances become real numbers", "It removes the need for transformers in the network",
    "Fault currents become independent of the base chosen"], 0,
   "Machines of the same type have ==similar per-unit impedances over a wide range of ratings==, so missing data can be estimated and errors are easy to spot.\n"
   "• Per unit = actual / base\n• Transformer pu impedance is the same on both sides")

QF("In a hydro-electric station, the spillway is provided to",
   ["Discharge surplus flood water safely from the reservoir", "Reduce pressure rise in the penstock",
    "Convert kinetic energy into pressure energy", "Store water for the peak load"], 0,
   "The ==spillway passes surplus (flood) water== safely downstream, so the dam is not overtopped.\n"
   "Surge tank: pressure rise (water hammer) in the penstock.\n"
   "• Dam, spillway, intake, penstock, surge tank, turbine, draft tube, tail race")


# ============================================================ Chapter 2
chapter(2, "Transmission Lines, Cables, HVDC & Mechanical Design",
        "Line inductance and capacitance, short, medium and long lines, ABCD constants, regulation and efficiency, surge impedance and SIL, "
        "corona, insulators and string efficiency, sag, cables, HVDC transmission, series and shunt compensation")

Q("For the single-phase line shown, the loop inductance is about",
  "2.22 mH/km", "1.11 mH/km", "2.12 mH/km", "4.44 mH/km",
  "Loop inductance L = 0.4 ln(D / r′) mH/km, where r′ = 0.7788 r.\n"
  "r′ = 0.7788 × 1 cm = 0.7788 cm, D / r′ = 200 / 0.7788 = 256.8.\n"
  "L = 0.4 × ln 256.8 = 0.4 × 5.548 = ==2.22 mH/km==.\n"
  "Tip: Per conductor it is half of this, 0.2 ln(D/r′) mH/km.\n"
  "• L per conductor = 2 × 10^{−7} ln(D/r′) H/m\n• GMR of solid conductor r′ = 0.7788 r", fig="l_1ph")

Q("A 132 kV, 50 Hz, 100 km three-phase line has its conductors at the corners of an equilateral triangle of side 4 m, each of radius 1 cm. The charging current per phase is about",
  "22.2 A", "38.5 A", "12.8 A", "7.4 A",
  "C_{n} = 0.0556 / ln(D/r) = 0.0556 / ln 400 = 0.00928 μF/km, so for 100 km C = 0.928 μF.\n"
  "V_{ph} = 132 / √3 = 76.2 kV.\n"
  "I_{c} = ωC V_{ph} = 314.16 × 0.928 × 10^{−6} × 76 210 ≈ ==22.2 A==.\n"
  "Tip: For capacitance the actual radius r is used, not 0.7788 r.\n"
  "• I_{c} = 2πfC_{n}V_{ph}\n• Charging current flows even at no load")
Q("The conductors of a transposed three-phase line are arranged horizontally as shown. The geometric mean distance (GMD) is about",
  "3.78 m", "4.00 m", "3.00 m", "4.24 m",
  "GMD = (D_{ab} × D_{bc} × D_{ca})^{1/3} = (3 × 3 × 6)^{1/3} = 54^{1/3} = ==3.78 m==.\n"
  "Tip: For flat spacing with equal gaps d, GMD = 1.26 d.\n"
  "• GMD = cube root of the three spacings\n• Used in L and C of transposed lines", fig="l_flat")

Q("The per-phase equivalent of a short three-phase line is shown. The receiving-end voltage is 6.35 kV per phase. The voltage regulation of the line is about",
  "7.6 %", "3.8 %", "1.3 %", "9.4 %",
  "V_{S} = V_{R} + I(cos φ − j sin φ)(R + jX) = 6351 + 100(0.8 − j0.6)(3 + j4).\n"
  "= 6351 + 480 + j140 → |V_{S}| ≈ 6832 V.\n"
  "Regulation = (6832 − 6351) / 6351 = ==7.6 %==.\n"
  "Tip: Approximate drop = I(R cos φ + X sin φ) = 100(2.4 + 2.4) = 480 V.\n"
  "• Regulation = (V_{S} − V_{R}) / V_{R}\n• At leading pf, regulation can be negative", fig="l_short")

Q("A three-phase line with a resistance of 5 Ω per phase delivers 6 MW to the load. The line current is 150 A. The transmission efficiency is about",
  "94.7 %", "92.5 %", "96.4 %", "89.1 %",
  "Line losses = 3 I^{2} R = 3 × 150^{2} × 5 = 337.5 kW.\n"
  "η = 6 / (6 + 0.3375) = ==94.7 %==.\n"
  "• η = P_{R} / (P_{R} + 3I^{2}R)\n• Losses fall as the square of current")

QF("For a medium line represented by the nominal-T circuit (total series impedance Z, total shunt admittance Y), the constant B is",
   ["Z(1 + YZ/4)", "Z", "Y(1 + YZ/4)", "1 + YZ/2"], 0,
   "Nominal-T: A = D = 1 + YZ/2, ==B = Z(1 + YZ/4)==, C = Y.\n"
   "Nominal-π: A = D = 1 + YZ/2, B = Z, C = Y(1 + YZ/4).\n"
   "• T and π swap the roles of B and C")

QF("For any passive, linear, bilateral two-port network such as a transmission line, the ABCD constants always satisfy",
   ["AD − BC = 1", "AB − CD = 1", "A + D = 1", "AD + BC = 0"], 0,
   "Reciprocity gives ==AD − BC = 1==. For a symmetrical line, A = D as well.\n"
   "• V_{S} = AV_{R} + BI_{R}, I_{S} = CV_{R} + DI_{R}\n• Short line: A = D = 1, B = Z, C = 0")

Q("A 345 kV line has an inductance of 0.9 mH/km and a capacitance of 0.01 μF/km. Its surge impedance loading is about",
  "397 MW", "300 MW", "520 MW", "1150 MW",
  "Z_{c} = √(L / C) = √(0.9 × 10^{−3} / 0.01 × 10^{−6}) = √90 000 = 300 Ω.\n"
  "SIL = V^{2} / Z_{c} = 345^{2} / 300 = ==397 MW==.\n"
  "• SIL = kV_{L}^{2} / Z_{c} MW\n• At SIL, the reactive power of L and C balance")

Q("A three-phase line has conductors of radius 1 cm spaced 2 m apart (equilateral). Taking g_{0} = 21.1 kV/cm (rms), surface factor 0.9 and air-density factor 1, the critical disruptive voltage per phase is about",
  "100.6 kV", "111.8 kV", "174.3 kV", "58.1 kV",
  "V_{c} = m_{0} g_{0} δ r ln(D/r) kV per phase.\n"
  "= 0.9 × 21.1 × 1 × 1 × ln 200 = 18.99 × 5.30 = ==100.6 kV==.\n"
  "Tip: Line voltage = √3 × 100.6 ≈ 174 kV.\n"
  "• V_{c} = m_{0}g_{0}δ r ln(D/r)\n• Corona starts above V_{c}; glow appears above V_{v}")

QF("When corona is present on a line, the line (corona) current is non-sinusoidal and contains mainly",
   ["Third harmonic", "Second harmonic", "DC component", "Fifth harmonic only"], 0,
   "Corona loss occurs only near the voltage peaks in each half-cycle, so the corona current is peaky and rich in the ==third harmonic==.\n"
   "• Corona: violet glow, hissing, ozone, power loss, radio interference\n• Advantage: it reduces steep surge fronts")

QF("The proximity effect in a transmission line or cable refers to",
   ["Uneven current distribution in a conductor due to the magnetic field of a nearby conductor",
    "Current crowding at the surface of an isolated conductor at high frequency",
    "Induced voltage in a nearby telephone line", "Charging current flowing near the receiving end"], 0,
   "Proximity effect = ==non-uniform current in a conductor caused by the flux of a neighbouring conductor==. It raises the effective AC resistance and matters most in cables with closely spaced cores.\n"
   "Skin effect is the crowding in an isolated conductor.\n"
   "• Both increase AC resistance\n• Both rise with frequency and conductor size")

Q("For the line span shown between supports at the same level, the sag is about",
  "5.63 m", "11.25 m", "4.50 m", "2.81 m",
  "Sag S = w l^{2} / (8T) = 0.7 × 300^{2} / (8 × 1400).\n"
  "= 63 000 / 11 200 = ==5.63 m==.\n"
  "• S = wl^{2}/8T (level supports)\n• Sag ∝ (span)^{2}, ∝ 1/T", fig="l_sag")

Q("A conductor is strung between supports at different levels, as shown. The difference in level is 5 m. The sag measured from the lower support is about",
  "1.81 m", "3.91 m", "5.00 m", "0.84 m",
  "Distance of the lowest point from the lower support: x_{1} = l/2 − T h / (w l) = 125 − (2000 × 5)/(1 × 250) = 85 m.\n"
  "Sag from lower support S_{1} = w x_{1}^{2} / (2T) = 85^{2} / 4000 = ==1.81 m==.\n"
  "Check: from the higher support x_{2} = 165 m, S_{2} = 165^{2}/4000 = 6.81 m and S_{2} − S_{1} = 5 m.\n"
  "• x_{1} = l/2 − Th/(wl)\n• S = wx^{2}/2T from each support", fig="l_unequal")

Q("A conductor weighs 1 kg/m. Ice loading adds 0.5 kg/m and the wind loading is 2 kg/m. The effective loading on the conductor is",
  "2.5 kg/m", "3.5 kg/m", "2.24 kg/m", "1.5 kg/m",
  "Ice acts vertically with the conductor weight; wind acts horizontally.\n"
  "w_{eff} = √((w + w_{ice})^{2} + w_{wind}^{2}) = √(1.5^{2} + 2^{2}) = √6.25 = ==2.5 kg/m==.\n"
  "Tip: The sag then lies in an inclined plane at angle tan^{−1}(2 / 1.5) to the vertical.\n"
  "• w_{eff} = √((w + w_{i})^{2} + w_{w}^{2})")

Q("A string of three suspension discs is shown. The shunt capacitance of each joint to the tower is 0.125 times the self-capacitance of a disc. The string efficiency is about",
  "84.3 %", "91.7 %", "78.2 %", "88.9 %",
  "With m = 0.125: V_{2} = V_{1}(1 + m) = 1.125 V_{1}.\n"
  "V_{3} = V_{1}(1 + 3m + m^{2}) = 1.3906 V_{1}.\n"
  "Total = 3.5156 V_{1}. Efficiency = 3.5156 / (3 × 1.3906) = ==84.3 %==.\n"
  "Tip: The disc nearest the line conductor carries the most voltage.\n"
  "• String efficiency = V / (n × V_{max})\n• Lower m → higher efficiency", fig="l_string")

QF("One simple way to improve the string efficiency of suspension insulators is to",
   ["Use longer cross-arms, which reduces the ratio of shunt to self capacitance",
    "Use shorter cross-arms so the string is closer to the tower", "Use fewer discs in the string",
    "Connect the line conductor directly to the cross-arm"], 0,
   "String efficiency depends on m = C_{shunt} / C_{self}. ==Longer cross-arms move the string away from the tower, reduce shunt capacitance and lower m==.\n"
   "Other methods: grading the discs (capacitance grading) and a guard ring.\n"
   "• Lower m → more even voltage → higher efficiency")

QF("Strain insulators are used on a transmission line",
   ["At dead ends, sharp curves and river crossings", "Only on straight runs of the line",
    "Only on distribution lines below 11 kV", "To support the earth wire on the tower peak"], 0,
   "Strain (tension) insulators take the ==full mechanical pull of the conductor at dead ends, sharp bends and long crossings==. On HV lines they are suspension discs mounted horizontally.\n"
   "• Pin: up to about 33 kV\n• Suspension: above 33 kV\n• Strain: dead ends and angle points")

QF("The safety factor of an insulator is defined as the ratio of",
   ["Puncture strength to flashover voltage", "Flashover voltage to working voltage",
    "Working voltage to puncture strength", "Dry flashover to wet flashover voltage"], 0,
   "Safety factor = ==puncture strength / flashover voltage==. It is kept high (about 10 for pin insulators) so that the insulator flashes over in air rather than being punctured.\n"
   "• Flashover: arc through air, insulator recovers\n• Puncture: insulator body permanently damaged")

Q("A single-core cable 2 km long has a ratio of inner sheath radius to conductor radius of 3. The insulation resistivity is 5 × 10^{12} Ω·m. Its insulation resistance is about",
  "437 MΩ", "874 MΩ", "219 MΩ", "1311 MΩ",
  "R_{ins} = (ρ / 2πl) ln(R / r) = (5 × 10^{12} / (2π × 2000)) × ln 3.\n"
  "= 3.98 × 10^{8} × 1.099 = ==437 MΩ==.\n"
  "Tip: Insulation resistance is inversely proportional to cable length.\n"
  "• R_{ins} = (ρ/2πl) ln(R/r)\n• Longer cable → lower insulation resistance")
Q("A single-core cable with the dimensions shown works at 66 kV between core and sheath. The maximum electric stress in the dielectric is about",
  "40.1 kV/cm", "13.4 kV/cm", "22.0 kV/cm", "60.1 kV/cm",
  "Maximum stress occurs at the conductor surface: g_{max} = V / (r ln(R / r)).\n"
  "r = 1.5 cm, R = 4.5 cm: g_{max} = 66 / (1.5 × ln 3) = 66 / 1.648 = ==40.1 kV/cm==.\n"
  "Minimum stress (at the sheath) = 66 / (4.5 × 1.099) = 13.4 kV/cm.\n"
  "• g = V / (x ln(R/r))\n• g_{max}/g_{min} = R/r", fig="l_cable")
Q("A single-core cable has a relative permittivity of 4 and a ratio of sheath radius to conductor radius of 3. Its capacitance is about",
  "0.201 μF/km", "0.096 μF/km", "0.402 μF/km", "0.087 μF/km",
  "C = 0.024 ε_{r} / log_{10}(R / r) μF/km.\n"
  "= 0.024 × 4 / log_{10} 3 = 0.096 / 0.477 = ==0.201 μF/km==.\n"
  "• C = 2πε_{0}ε_{r} / ln(R/r)\n• Charging current = ωCV per phase")
QF("Belted cables are normally used for three-phase working voltages up to about",
   ["11 kV", "66 kV", "132 kV", "220 kV"], 0,
   "In belted cables the field is not purely radial, so tangential stresses act along the paper layers. They are used only ==up to about 11 kV==.\n"
   "Screened (H-type, SL) cables: 22–66 kV. Oil-filled and gas-pressure cables: above 66 kV.\n"
   "• Belted ≤ 11 kV\n• H-type / SL: up to 66 kV")

QF("The HVDC link shown, with two conductors of the same polarity and an earth return, is called a",
   ["Homopolar link", "Bipolar link", "Monopolar link with metallic return", "Back-to-back link"], 0,
   "Both poles have the same polarity (usually negative, to reduce corona and radio interference) and the earth carries the return current: a ==homopolar link==.\n"
   "Bipolar: one + and one − pole. Monopolar: a single conductor.\n"
   "• Homopolar: same polarity, earth return\n• Negative polarity: lower corona", fig="l_hvdc")

QF("The characteristic harmonics produced on the AC side of a 12-pulse HVDC converter are of order",
   ["11, 13, 23, 25, …", "5, 7, 11, 13, …", "3, 9, 15, …", "2, 4, 6, …"], 0,
   "AC-side harmonics of a p-pulse converter are of order kp ± 1. For p = 12: ==11, 13, 23, 25, …==.\n"
   "DC-side harmonics are of order kp: 12, 24, …\n"
   "• 6-pulse: 5, 7, 11, 13 on the AC side\n• 12-pulse removes the 5th and 7th")

QF("In normal operation of a two-terminal HVDC link,",
   ["The rectifier works on constant-current control and the inverter on constant extinction-angle control",
    "Both converters work on constant-voltage control", "The inverter controls current and the rectifier sets the extinction angle",
    "Both converters operate at a firing angle of 90°"], 0,
   "Normally ==the rectifier holds the DC current constant (CC), while the inverter runs at a minimum constant extinction angle (CEA)== to avoid commutation failure and keep reactive demand low.\n"
   "• Rectifier: α < 90°; inverter: α > 90°\n• Current margin ensures a smooth hand-over")

Q("In the system shown, a series capacitor of 40 Ω is inserted in a line of reactance 100 Ω. Before compensation the maximum power transfer was 300 MW. With the capacitor, the maximum power transfer becomes",
  "500 MW", "420 MW", "180 MW", "750 MW",
  "P_{max} = V_{S}V_{R} / X, so P_{max} ∝ 1 / X.\n"
  "New X = 100 − 40 = 60 Ω.\n"
  "P_{max} = 300 × 100 / 60 = ==500 MW==.\n"
  "• Series capacitor reduces net reactance\n• Improves transfer capability and stability", fig="l_series")

QF("A STATCOM is",
   ["A shunt FACTS device using a voltage-source converter to supply or absorb reactive power",
    "A series capacitor switched by mechanical breakers", "A synchronous motor running at no load",
    "A phase-shifting transformer"], 0,
   "STATCOM = static synchronous compensator: a ==voltage-source converter connected in shunt== that supplies or absorbs reactive power quickly. It can keep its current even at low voltage.\n"
   "• Shunt FACTS: SVC, STATCOM\n• Series FACTS: TCSC, SSSC\n• Combined: UPFC")

QF("When a lossless transmission line delivers exactly its surge impedance loading,",
   ["The voltage magnitude is the same all along the line", "The receiving-end voltage is twice the sending-end voltage",
    "The line absorbs maximum reactive power", "The sending-end current is zero"], 0,
   "At SIL, the reactive power generated by line capacitance equals that absorbed by line inductance, so the line behaves like a pure resistance Z_{c} and ==the voltage profile is flat==.\n"
   "Below SIL the voltage rises along the line; above SIL it falls.\n"
   "• Flat voltage profile at SIL\n• No net reactive demand")

Q("The phase constant β of a lossless 50 Hz overhead line (wave velocity 3 × 10^{5} km/s) is about",
  "0.06° per km", "0.6° per km", "0.006° per km", "1.2° per km",
  "Wavelength λ = v / f = 3 × 10^{5} / 50 = 6000 km.\n"
  "β = 360° / λ = 360 / 6000 = ==0.06° per km==.\n"
  "Tip: So a 300 km line has a total angle βl = 18°.\n"
  "• β = ω√(LC)\n• λ = 6000 km at 50 Hz")

QF("Stockbridge dampers are fitted on overhead line conductors to",
   ["Reduce aeolian (wind-induced) vibration of the conductor", "Reduce corona loss",
    "Increase the string efficiency", "Limit the sag in summer"], 0,
   "Steady light winds cause high-frequency, low-amplitude aeolian vibration that can fatigue the strands near the clamps. ==Stockbridge dampers absorb this vibration==.\n"
   "Galloping (low frequency, large amplitude) is caused by ice-coated conductors.\n"
   "• Aeolian vibration → Stockbridge damper\n• Galloping → ice + wind")


# ============================================================ Chapter 3
chapter(3, "Load Flow, Faults & Stability",
        "Y-bus and Z-bus, load-flow methods, bus types, symmetrical faults, symmetrical components, unsymmetrical faults, "
        "neutral grounding, steady-state and transient stability, swing equation, equal area criterion, frequency and voltage control")

Q("For the three-bus network shown (line impedances in pu), the self-admittance Y_{11} of the bus admittance matrix is",
  "−j13 pu", "+j13 pu", "−j5 pu", "−j0.325 pu",
  "Line admittances: y_{12} = 1/j0.2 = −j5, y_{13} = 1/j0.125 = −j8.\n"
  "Y_{11} = y_{12} + y_{13} = −j5 − j8 = ==−j13 pu==.\n"
  "Off-diagonal terms are the negatives: Y_{12} = +j5, Y_{13} = +j8.\n"
  "• Y_{ii} = sum of admittances connected to bus i\n• Y_{ij} = − admittance between buses i and j", fig="f_ybus")

Q("A power system has 25 buses and 40 transmission lines (no two lines between the same pair of buses). The number of non-zero elements in its Y-bus matrix is",
  "105", "65", "80", "625",
  "Each bus gives one diagonal element: 25.\n"
  "Each line gives two off-diagonal elements (Y_{ij} and Y_{ji}): 2 × 40 = 80.\n"
  "Non-zero elements = 25 + 80 = ==105== out of 625, so the matrix is about 83 % sparse.\n"
  "• Non-zero = n + 2 × (number of lines)\n• Y-bus is symmetric and highly sparse")
Q("In a 30-bus system, bus 1 is the slack bus and 6 buses are generator (PV) buses. The size of the Jacobian matrix in a polar Newton–Raphson load flow is",
  "52 × 52", "58 × 58", "46 × 46", "60 × 60",
  "Unknown angles: all buses except the slack = 29.\n"
  "Unknown voltage magnitudes: only PQ buses = 29 − 6 = 23.\n"
  "Size = 29 + 23 = 52, so the Jacobian is ==52 × 52==.\n"
  "Shortcut: 2(n − 1) − m = 58 − 6 = 52, where m = number of PV buses.\n"
  "• Jacobian order = 2(n − 1) − (number of PV buses)")

QF("The main feature of the fast decoupled load-flow method is that",
   ["The matrices B′ and B″ are constant, so they are factorised only once",
    "It needs no iterations at all", "It solves the load flow with the full Jacobian recalculated every iteration",
    "It can only be used for radial distribution systems"], 0,
   "Using P–δ and Q–V decoupling and some approximations, ==B′ and B″ are constant real matrices== that are factorised once. Each iteration is very fast, though it needs a few more iterations than NR.\n"
   "• NR: quadratic convergence, fewest iterations\n• FDLF: fastest overall, used in online studies")

QF("During a load-flow solution, a PV (generator) bus is found to need more reactive power than its upper limit. The bus is then",
   ["Treated as a PQ bus with Q fixed at its limit", "Converted into a slack bus",
    "Disconnected from the network", "Kept as PV, and its real power is reduced"], 0,
   "A PV bus can hold its voltage only while Q stays within limits. If a limit is violated, ==Q is fixed at that limit and the bus is treated as a PQ bus==; its voltage is then allowed to change.\n"
   "• PV bus: P and |V| specified\n• PQ bus: P and Q specified\n• Slack: |V| and δ specified")

QF("When building the Z-bus matrix, a branch of impedance Z_{b} is added from a NEW bus to the reference bus. The new Z-bus is",
   ["The old Z-bus with a new row and column of zeros, and Z_{b} as the new diagonal element",
    "The old Z-bus with Z_{b} added to every diagonal element", "Unchanged in size, with Z_{b} subtracted from all elements",
    "Found only by inverting the full Y-bus again"], 0,
   "A new bus joined only to the reference has no coupling with other buses, so the old matrix is ==bordered by zeros, with Z_{b} on the new diagonal==.\n"
   "• Type 1: new bus to reference\n• Type 2: new bus to an old bus\n• Types 3, 4: old bus to reference / old bus to old bus (size unchanged)")

Q("For the system shown, a three-phase fault occurs at the HV bus (33 kV). Taking 30 MVA as base and neglecting prefault current, the fault current is about",
  "2.10 kA", "1.31 kA", "5.51 kA", "3.50 kA",
  "Total reactance to the fault = 0.15 + 0.1 = 0.25 pu, so I_{f} = 1 / 0.25 = 4 pu.\n"
  "Base current at 33 kV = 30 × 10^{6} / (√3 × 33 × 10^{3}) = 524.9 A.\n"
  "I_{f} = 4 × 524.9 ≈ ==2.10 kA==.\n"
  "• I_{f}(pu) = 1 / X_{total}\n• Fault MVA = base MVA / X_{pu}", fig="f_sld")

Q("For the two generators connected to a common bus as shown, the three-phase short-circuit capacity at the bus is about",
  "233 MVA", "175 MVA", "300 MVA", "133 MVA",
  "Choose 20 MVA base: X_{G1} = 0.1 × 20/10 = 0.2 pu, X_{G2} = 0.15 pu.\n"
  "Parallel: X = 0.2 × 0.15 / 0.35 = 0.0857 pu.\n"
  "SC MVA = 20 / 0.0857 = ==233 MVA==.\n"
  "Check: 10/0.1 + 20/0.15 = 100 + 133.3 = 233 MVA (in parallel, the short-circuit MVAs add).\n"
  "• SC MVA = base MVA / X_{pu}\n• Sources in parallel: SC MVAs add", fig="f_par")

Q("A bus has a fault level of 400 MVA. On a 20 MVA base, the series reactance that must be inserted in the feeder to limit the fault level beyond the reactor to 250 MVA is",
  "0.03 pu", "0.08 pu", "0.05 pu", "0.13 pu",
  "Source reactance = 20 / 400 = 0.05 pu.\n"
  "Required total reactance = 20 / 250 = 0.08 pu.\n"
  "Reactor = 0.08 − 0.05 = ==0.03 pu==.\n"
  "• Current-limiting reactors reduce fault level\n• X_{total} = base MVA / desired fault MVA")

Q("In a three-phase system, I_{a} = 9 A while I_{b} = I_{c} = 0. The zero-sequence component of current is",
  "3 A", "9 A", "0 A", "5.2 A",
  "I_{0} = (I_{a} + I_{b} + I_{c}) / 3 = 9 / 3 = ==3 A==.\n"
  "Here I_{1} = I_{2} = I_{0} = 3 A as well, just as in a line-to-ground fault on phase a.\n"
  "• I_{0} = (I_{a} + I_{b} + I_{c})/3\n• I_{1} = (I_{a} + aI_{b} + a^{2}I_{c})/3")

Q("A solidly grounded generator has X_{1} = X_{2} = 0.15 pu and X_{0} = 0.05 pu. With E = 1 pu, the line-to-ground fault current at its terminals is about",
  "8.57 pu", "6.67 pu", "2.86 pu", "20 pu",
  "LG fault: I_{f} = 3E / (X_{1} + X_{2} + X_{0}) = 3 / (0.15 + 0.15 + 0.05) = 3 / 0.35 = ==8.57 pu==.\n"
  "Compare: the three-phase fault current = 1/0.15 = 6.67 pu, so here the LG fault is more severe.\n"
  "• LG: sequence networks in series\n• I_{f} = 3I_{a1}")

Q("A generator has X_{1} = 0.3 pu and X_{2} = 0.2 pu. With E = 1 pu, the line-to-line fault current is about",
  "3.46 pu", "2.0 pu", "6.0 pu", "1.73 pu",
  "LL fault: I_{f} = √3 E / (X_{1} + X_{2}) = 1.732 / 0.5 = ==3.46 pu==.\n"
  "Zero sequence is absent because the fault does not involve ground.\n"
  "• LL: positive and negative networks in parallel (opposed)\n• No zero-sequence current")

QF("For a solidly grounded alternator with X_{1} = X_{2}, the line-to-ground fault current is greater than the three-phase fault current when",
   ["X_{0} < X_{1}", "X_{0} > X_{1}", "X_{0} = 2X_{1}", "X_{0} is infinite"], 0,
   "I_{LG} = 3E / (2X_{1} + X_{0}) and I_{3φ} = E / X_{1}.\n"
   "I_{LG} > I_{3φ} when 3X_{1} > 2X_{1} + X_{0}, i.e. ==X_{0} < X_{1}==, which is normally true for generators.\n"
   "Tip: That is why the generator neutral is often grounded through a reactance or resistance.\n"
   "• I_{LG} = 3E/(X_{1} + X_{2} + X_{0})\n• I_{3φ} = E/X_{1}")

QF("For a transformer connected star (solidly grounded neutral) on the HV side and delta on the LV side, the zero-sequence equivalent circuit is",
   ["Connected to the reference on the star side, and open towards the delta-side bus",
    "A series path between the two buses", "Open on both sides", "Shorted to reference on the delta side only"], 0,
   "Zero-sequence current can flow in the grounded star winding and circulate inside the delta, but cannot leave the delta. So the transformer's zero-sequence reactance is ==connected from the star-side bus to the reference, while the delta-side bus is isolated==.\n"
   "• Yg–Yg: series path\n• Yg–Δ: shunt to reference on the Yg side\n• Y (ungrounded) or Δ–Δ: open")

Q("A 50 Hz overhead system has a capacitance of 1 μF per phase to earth. The inductance of the Petersen coil needed to neutralise the capacitive earth-fault current is about",
  "3.38 H", "10.13 H", "1.13 H", "0.34 H",
  "Resonant grounding: ωL = 1 / (3ωC), so L = 1 / (3ω^{2}C).\n"
  "= 1 / (3 × 314.16^{2} × 1 × 10^{−6}) = ==3.38 H==.\n"
  "• Petersen coil: L = 1/(3ω^{2}C)\n• Removes arcing grounds on lines")

Q("The power-angle curve of a generator connected to an infinite bus is shown. It delivers a mechanical input of 1.2 pu. The steady operating angle at point a is about",
  "36.9°", "30.0°", "53.1°", "143.1°",
  "P_{e} = P_{max} sin δ, so sin δ_{0} = 1.2 / 2.0 = 0.6.\n"
  "δ_{0} = sin^{−1}(0.6) = ==36.9°==.\n"
  "The other crossing at 143.1° is an unstable point.\n"
  "• Stable when dP_{e}/dδ > 0 (δ < 90°)\n• Steady-state limit: δ = 90°", fig="f_pd")

Q("A generator with an internal EMF of 1.25 pu feeds an infinite bus of 1.0 pu through a total reactance of 0.5 pu, running at a load angle of 30°. The synchronising power coefficient is about",
  "2.17 pu/rad", "1.25 pu/rad", "2.50 pu/rad", "1.08 pu/rad",
  "P_{max} = EV / X = 1.25 / 0.5 = 2.5 pu.\n"
  "Synchronising power coefficient P_{s} = dP/dδ = P_{max} cos δ = 2.5 × cos 30° = ==2.17 pu/rad==.\n"
  "Tip: P_{s} falls to zero at δ = 90°, the steady-state limit.\n"
  "• P_{s} = P_{max} cos δ\n• Larger P_{s} → stiffer, more stable coupling")
Q("In the system shown, one of the two parallel lines is opened (no fault). The new maximum power that can be transferred is about",
  "1.83 pu", "2.75 pu", "1.38 pu", "2.20 pu",
  "Before: X = 0.2 + (0.4 ∥ 0.4) = 0.2 + 0.2 = 0.4 pu, so P_{max} = 1.1 / 0.4 = 2.75 pu.\n"
  "After one line opens: X = 0.2 + 0.4 = 0.6 pu.\n"
  "P_{max} = 1.1 × 1.0 / 0.6 = ==1.83 pu==.\n"
  "• Losing a line raises X and lowers P_{max}\n• Double-circuit lines improve stability", fig="f_2line")

Q("Two generators in the same station swing together: G1 is 100 MVA with H = 4 MJ/MVA and G2 is 50 MVA with H = 6 MJ/MVA. On a 100 MVA base, the equivalent inertia constant is",
  "7 MJ/MVA", "10 MJ/MVA", "5 MJ/MVA", "4.67 MJ/MVA",
  "Coherent machines are combined by adding their stored energies.\n"
  "Total energy = 100 × 4 + 50 × 6 = 700 MJ.\n"
  "H_{eq} = 700 / 100 = ==7 MJ/MVA==.\n"
  "• H_{eq} = Σ(H_{i} × S_{i}) / S_{base}\n• Stored energy = H × MVA rating")
Q("A 50 Hz generator with H = 4 MJ/MVA suddenly has an accelerating power of 0.4 pu. Its initial rotor acceleration is about",
  "15.7 elec. rad/s²", "7.85 elec. rad/s²", "31.4 elec. rad/s²", "5.0 elec. rad/s²",
  "Swing equation: (H / πf) d^{2}δ/dt^{2} = P_{a}.\n"
  "d^{2}δ/dt^{2} = πf P_{a} / H = π × 50 × 0.4 / 4 = ==15.7 elec. rad/s²==.\n"
  "• M = H/(πf) in pu·s²/elec. rad\n• P_{a} = P_{m} − P_{e}")

QF("In the equal area criterion diagram shown, if the fault is cleared later (δ_{c} is increased),",
   ["Area A_{1} increases and the available area A_{2} decreases, so the system moves towards instability",
    "Both A_{1} and A_{2} increase equally, so stability is not affected", "A_{1} decreases and A_{2} increases",
    "δ_{max} moves to 90°"], 0,
   "A_{1} (accelerating area) is the area from δ_{0} to δ_{c}, so it grows as clearing is delayed. A_{2} (decelerating area) lies from δ_{c} to δ_{max}, so it shrinks.\n"
   "So ==A_{1} increases and A_{2} decreases==; beyond the critical clearing angle the machine loses synchronism.\n"
   "• Fast breakers and relays → smaller A_{1}\n• Critical clearing angle: A_{1} = A_{2} (max)", fig="f_eac")
Q("A generator delivers power at δ_{0} = 25° to an infinite bus. A three-phase fault at its terminals reduces the electrical output to zero, and the same network is restored on clearing. The critical clearing angle is about",
  "87°", "79.6°", "65°", "95°",
  "cos δ_{c} = (π − 2δ_{0}) sin δ_{0} − cos δ_{0}, with δ_{0} in radians in the bracket.\n"
  "= (3.1416 − 0.8727) × 0.4226 − 0.9063 = 0.9589 − 0.9063 = 0.0526.\n"
  "δ_{c} = cos^{−1}(0.0526) ≈ ==87°==.\n"
  "• Formula valid when P_{e} = 0 during the fault and the same network after clearing\n• δ_{max} = 180° − δ_{0}")

QF("The swing curve of a machine (δ plotted against time) after a disturbance is obtained by",
   ["Solving the swing equation step by step, for example by the point-by-point method",
    "Reading the open-circuit characteristic of the machine", "A load-flow study at the final operating point only",
    "Measuring the insulation resistance of the stator"], 0,
   "The swing equation is non-linear, so ==δ(t) is found by step-by-step numerical integration (point-by-point, Euler, Runge–Kutta)==.\n"
   "If δ reaches a maximum and comes back, the system is stable; if δ keeps increasing, it is unstable.\n"
   "Tip: The critical clearing TIME is read from the swing curve at the critical clearing angle.\n"
   "• EAC: quick check for one machine vs infinite bus\n• Swing curve: gives the critical clearing time")

Q("Two generators run in parallel at 50 Hz with the droop characteristics shown. When the load increases by 60 MW, the new system frequency is about",
  "49.73 Hz", "49.40 Hz", "49.85 Hz", "49.50 Hz",
  "Stiffness: G1 = 300 / (0.05 × 50) = 120 MW/Hz, G2 = 200 / (0.04 × 50) = 100 MW/Hz.\n"
  "Δf = 60 / (120 + 100) = 0.273 Hz, so f = 50 − 0.273 = ==49.73 Hz==.\n"
  "Shares: G1 = 120 × 0.273 = 32.7 MW, G2 = 27.3 MW.\n"
  "• Lower droop → larger share\n• β = rating / (R × f) MW/Hz", fig="f_droop")

QF("In load frequency control, the integral controller is added to the governor loop so that",
   ["The steady-state frequency error becomes zero", "The speed of response becomes infinite",
    "The droop of each governor becomes zero", "Reactive power is shared equally"], 0,
   "With only droop control a frequency error remains. The ==integral of the error (or ACE) keeps adjusting the set point until the error is zero==.\n"
   "• Primary control: governor droop (fast)\n• Secondary control: integral / AGC (zero error)")

QF("Between two buses connected by a line with X much greater than R, reactive power mainly flows",
   ["From the bus with higher voltage magnitude to the bus with lower voltage magnitude",
    "From the bus with leading angle to the bus with lagging angle", "Only towards the generator bus",
    "In the same direction as real power always"], 0,
   "Q ≈ V(V_{1} − V_{2}) / X, so ==reactive power flows from the higher voltage magnitude to the lower==.\n"
   "Real power P ≈ V_{1}V_{2} sin δ / X flows from the leading angle to the lagging angle.\n"
   "• P ↔ δ (frequency)\n• Q ↔ |V| (voltage)")

Q("A generator rated 100 MW in a 50 Hz system has a speed regulation of 0.05 pu. Expressed in Hz per MW, its regulation is",
  "0.025 Hz/MW", "0.05 Hz/MW", "2.5 Hz/MW", "0.5 Hz/MW",
  "R = 0.05 × 50 Hz / 100 MW = ==0.025 Hz/MW==.\n"
  "This means a 40 MW load change alters the frequency by 1 Hz on this machine alone.\n"
  "• R (Hz/MW) = R_{pu} × f / rating\n• Stiffness β = 1/R")

QF("Single-pole auto-reclosing improves the transient stability of a line because",
   ["The two healthy phases keep transferring power while the faulted phase is open",
    "It increases the inertia of the generator", "It removes the need for any protection",
    "It doubles the line reactance during the fault"], 0,
   "Most line faults are single line-to-ground. ==Opening only the faulted phase lets the two healthy phases carry synchronising power==, and quick reclosing restores the full line.\n"
   "• Other methods: fast breakers, higher voltage, series capacitors, fast excitation\n• Most faults are transient (temporary)")

QF("The P–V (nose) curve of a load bus is used mainly to study",
   ["Voltage stability and the maximum loadability of the bus", "Rotor angle swings after a fault",
    "The frequency response of governors", "Harmonic distortion of load current"], 0,
   "As load rises, the bus voltage falls until the tip of the 'nose', which marks the ==voltage stability limit (maximum loadability)==. Beyond it, voltage collapse can occur.\n"
   "• Voltage stability depends on reactive power support\n• Remedies: capacitors, SVC, STATCOM, tap changers")

QF("The steady-state stability limit of a simple generator–infinite bus system is reached when the load angle δ is",
   ["90°", "45°", "30°", "180°"], 0,
   "P = P_{max} sin δ has its peak at ==δ = 90°==. Beyond it, extra input gives less output and synchronism is lost.\n"
   "• Synchronising power coefficient = P_{max} cos δ, zero at 90°\n• Practical operation: δ of about 30°–40°")


# ============================================================ Chapter 4
chapter(4, "Transients, Protection, Circuit Breakers & Distribution",
        "Travelling waves, lightning and switching surges, arresters and insulation coordination, restriking voltage, circuit breakers, "
        "fuses, relays, feeder, transformer, generator and line protection, AC and DC distribution")

Q("A surge of 200 kV travels along a cable and reaches its junction with an overhead line, as shown. The voltage transmitted into the overhead line is",
  "360 kV", "180 kV", "160 kV", "400 kV",
  "Transmitted voltage = 2Z_{2} / (Z_{1} + Z_{2}) × V = 2 × 450 / (50 + 450) × 200.\n"
  "= 1.8 × 200 = ==360 kV==.\n"
  "Reflected = 360 − 200 = +160 kV.\n"
  "• Going from low Z to high Z, the voltage rises (up to 2V)\n• Transmission coefficient = 2Z_{2}/(Z_{1} + Z_{2})", fig="t_junc")

Q("A line of surge impedance 400 Ω is terminated in a resistance of 1200 Ω, as shown. The reflection coefficient for voltage at the termination is",
  "+0.5", "−0.5", "+1.5", "+0.33",
  "Γ = (R − Z_{c}) / (R + Z_{c}) = (1200 − 400) / (1200 + 400) = 800 / 1600 = ==+0.5==.\n"
  "• Open end Γ = +1; short circuit Γ = −1\n• R = Z_{c}: no reflection", fig="t_term")

Q("A surge travels along a 30 km cable whose insulation has a relative permittivity of 2.25. The time taken to travel the full length is",
  "150 μs", "100 μs", "225 μs", "67 μs",
  "v = c / √ε_{r} = 3 × 10^{8} / 1.5 = 2 × 10^{8} m/s.\n"
  "t = 30 000 / (2 × 10^{8}) = ==150 μs==.\n"
  "• Overhead line: v ≈ c\n• Cable: v = c/√ε_{r}")
Q("A transformer has a basic insulation level (BIL) of 650 kV. The lightning arrester protecting it has a protective level of 520 kV. The protective margin is",
  "25 %", "20 %", "80 %", "125 %",
  "Protective margin = (BIL − protective level) / protective level = (650 − 520) / 520 = ==25 %==.\n"
  "Tip: A margin of at least 20 % is usually kept for lightning surges.\n"
  "• Insulation coordination: arrester level < equipment BIL\n• BIL is defined with the 1.2/50 μs impulse")

QF("When lightning strikes a tower or earth wire, back flashover across the line insulators is reduced by",
   ["Keeping the tower-footing resistance low", "Increasing the tower-footing resistance",
    "Removing the earth wire", "Using fewer discs in the string"], 0,
   "The tower-top voltage rises to about I × R_{footing}. A ==low footing resistance (counterpoise, ground rods)== keeps this voltage low, so the insulators do not flash over from tower to line.\n"
   "• Earth wire shields the phase conductors\n• Counterpoise wires lower the footing resistance")

Q("In the circuit shown, the breaker interrupts a fault current at current zero. With L = 4 mH and C = 0.01 μF and no damping, the restriking voltage reaches its first peak after about",
  "19.9 μs", "6.3 μs", "39.7 μs", "125 μs",
  "v_{r} = V_{m}(1 − cos ω_{n}t) peaks when ω_{n}t = π, i.e. t = π√(LC).\n"
  "√(LC) = √(4 × 10^{−3} × 0.01 × 10^{−6}) = 6.32 μs.\n"
  "t = π × 6.32 = ==19.9 μs== (natural frequency ≈ 25.2 kHz).\n"
  "• t_{peak} = π√(LC)\n• Average RRRV = 2V_{m} / t_{peak}", fig="t_cb")
Q("In a 132 kV system, the maximum possible peak restriking voltage across the breaker contacts (taking the restriking voltage as twice the peak phase voltage) is about",
  "215.6 kV", "107.8 kV", "186.7 kV", "264 kV",
  "Peak phase voltage = 132 × √2 / √3 = 107.8 kV.\n"
  "Peak restriking voltage = 2 × 107.8 = ==215.6 kV==.\n"
  "• v_{r} = V_{m}(1 − cos ω_{n}t), peak 2V_{m}\n• Damping (resistance) reduces this peak")

Q("A circuit breaker has a symmetrical breaking current of 25 kA. Its asymmetrical breaking current (taking a factor of 1.6) is",
  "40 kA", "63.75 kA", "25 kA", "15.6 kA",
  "Asymmetrical breaking current = 1.6 × symmetrical = 1.6 × 25 = ==40 kA==.\n"
  "Making current = 2.55 × symmetrical breaking current (peak).\n"
  "• Asymmetrical breaking ≈ 1.6 × symmetrical\n• Making current ≈ 2.55 × symmetrical")

Q("A circuit breaker has a short-time current rating of 25 kA for 3 seconds. Its equivalent short-time rating for 1 second is about",
  "43.3 kA", "75 kA", "25 kA", "14.4 kA",
  "The heating (I^{2}t) must be the same: I_{1}^{2} × 1 = 25^{2} × 3.\n"
  "I_{1} = 25 × √3 = ==43.3 kA==.\n"
  "• Short-time rating: current carried for a set time without damage (I^{2}t)\n• Standard durations: 1 s and 3 s")
QF("In an oil circuit breaker, the arc decomposes the oil, and the gas formed is mainly",
   ["Hydrogen", "Nitrogen", "Oxygen", "Sulphur hexafluoride"], 0,
   "The arc decomposes the oil into gases, about 70 % of which is ==hydrogen==. Hydrogen has high thermal conductivity, which cools and helps extinguish the arc.\n"
   "• Bulk-oil and minimum-oil breakers\n• Drawbacks: fire risk, carbon formation")

Q("An overcurrent relay is fed by a CT of ratio 400/1 A and has a plug setting of 75 %. The minimum primary fault current that will just make the relay pick up is",
  "300 A", "400 A", "533 A", "75 A",
  "Pick-up (relay side) = 0.75 × 1 A = 0.75 A.\n"
  "Primary current = 0.75 × 400 = ==300 A==.\n"
  "Tip: For a fault of 4800 A, the PSM would be 4800 / 300 = 16.\n"
  "• Primary pick-up = plug setting × CT primary rating\n• PSM = fault current / primary pick-up")
Q("An IDMT relay with the characteristic shown has a CT ratio of 300/5 A, a plug setting of 100 % and a time multiplier setting of 0.4. For a fault current of 3000 A, its operating time is",
  "1.2 s", "3.0 s", "0.4 s", "2.0 s",
  "Relay current = 3000 × 5 / 300 = 50 A. PSM = 50 / 5 = 10.\n"
  "From the curve, at PSM 10, t = 3 s (for TMS = 1).\n"
  "Operating time = 0.4 × 3 = ==1.2 s==.\n"
  "• t = TMS × t(PSM) from the curve\n• IDMT: inverse at low PSM, definite at high PSM", fig="t_idmt")

QF("On the R–X diagram shown, the characteristic of a plain impedance relay is",
   ["A — a circle centred at the origin", "B — a circle passing through the origin", "C — a straight line parallel to the R-axis",
    "None of these"], 0,
   "A plain impedance relay operates when |Z| < Z_{set}, whatever the angle, so its characteristic is ==a circle centred at the origin (A)==. It is non-directional and needs a separate directional unit.\n"
   "B (circle through the origin) is the mho relay; C (line parallel to R) is the reactance relay.\n"
   "• Impedance: circle at origin\n• Mho: circle through origin (directional)\n• Reactance: X = constant line", fig="t_rx")

QF("In three-zone distance protection, the second zone is normally set to reach about",
   ["120 %–150 % of the protected line", "50 % of the protected line", "80 %–90 % of the protected line",
    "250 % of the protected line"], 0,
   "Zone 1: 80–90 % of the line, instantaneous.\n==Zone 2: about 120–150 %==, covering the rest of the line plus part of the next, with a short time delay (≈ 0.3 s).\n"
   "Zone 3: back-up for the next line, longer delay.\n"
   "• Zone 1 never reaches 100 %, to avoid overreach")

QF("For differential protection of a star–delta power transformer, the CTs are connected",
   ["In delta on the star side and in star on the delta side", "In star on both sides",
    "In delta on both sides", "In star on the star side and in delta on the delta side"], 0,
   "The CTs must correct the 30° phase shift and block zero-sequence current on the earthed star side. So ==CTs are in delta on the star-connected winding and in star on the delta-connected winding==.\n"
   "• Inverse connection of CTs\n• Harmonic restraint prevents tripping on inrush")

Q("In a percentage differential relay, the two CT secondary currents are 5.0 A and 4.5 A during a disturbance. The slope (bias) setting is 10 %. The relay will",
  "Operate, because the differential current exceeds 10 % of the average through current",
  "Not operate, because the differential current is below the bias", "Operate only if the currents are equal",
  "Not operate, because percentage relays work only on DC",
  "Differential current = 5.0 − 4.5 = 0.5 A. Average (restraining) current = (5.0 + 4.5)/2 = 4.75 A.\n"
  "Threshold = 10 % × 4.75 = 0.475 A. Since 0.5 > 0.475, ==the relay operates==.\n"
  "• Operating coil: I_{1} − I_{2}\n• Restraining coil: (I_{1} + I_{2})/2\n• Bias prevents tripping on CT mismatch")

QF("Loss of field (excitation) of a large alternator is detected by",
   ["An offset mho relay looking into the machine", "A Buchholz relay", "A negative-sequence relay",
    "A reverse-power relay"], 0,
   "When excitation fails, the generator draws reactive power and the impedance seen at its terminals moves into the fourth quadrant. An ==offset mho relay== detects this.\n"
   "• Unbalanced load → negative-sequence relay\n• Motoring → reverse-power relay")

Q("An 11 kV generator has its neutral earthed through a 5 Ω resistor. The restricted earth-fault relay operates for a primary earth-fault current of 250 A. Neglecting winding impedance, the percentage of the stator winding protected is about",
  "80.3 %", "19.7 %", "90.0 %", "65.0 %",
  "For a fault at a fraction x from the neutral, I_{f} = x × (11 000/√3) / 5 = x × 1270 A.\n"
  "Relay just operates when x × 1270 = 250 → x = 0.197, so 19.7 % near the neutral is unprotected.\n"
  "Protected = 100 − 19.7 = ==80.3 %==.\n"
  "• Higher neutral resistance → less winding protected\n• The part near the neutral is hardest to protect")

QF("In time-graded overcurrent protection of a radial feeder,",
   ["The relay nearest the source has the longest operating time", "The relay farthest from the source has the longest operating time",
    "All relays have the same operating time", "Only the relay at the load end is time-delayed"], 0,
   "Each relay is set to wait a discrimination time (≈ 0.3–0.5 s) longer than the next relay downstream. So ==the relay nearest the source is the slowest==.\n"
   "Drawback: the heaviest faults (near the source) are cleared most slowly. IDMT relays reduce this problem.\n"
   "• Grading by time, by current or both")

QF("A numerical relay differs from an electromechanical relay mainly because it",
   ["Samples the input signals and uses a microprocessor to calculate and decide", "Uses an induction disc to produce torque",
    "Works only on DC quantities", "Has no settings that can be changed"], 0,
   "A numerical relay ==samples the CT/VT signals, converts them to digital values and uses a microprocessor algorithm== to decide on tripping. It offers many functions, self-checking, recording and communication in one box.\n"
   "• Generations: electromechanical → static → numerical\n• Low burden on CTs")

QF("An HRC fuse protecting a circuit with a prospective short-circuit current of 40 kA blows before the first peak, limiting the current to 8 kA. Here 8 kA is called the",
   ["Cut-off current", "Prospective current", "Fusing current", "Minimum fusing current"], 0,
   "Prospective current = the current that would flow if the fuse were replaced by a link.\n"
   "==Cut-off current== = the peak actually reached before the fuse element melts and the arc starts.\n"
   "• HRC fuses are current-limiting\n• Fusing factor = minimum fusing current / rated current")

Q("A two-wire DC distributor, fed at end A at 230 V, supplies the loads shown. The loop resistance is 0.3 Ω per km. The voltage at the far end is",
  "222.8 V", "225.5 V", "227.3 V", "221.0 V",
  "Section currents: A–1 = 90 A, 1–2 = 50 A, 2–3 = 20 A. Each section = 0.15 km × 0.3 = 0.045 Ω.\n"
  "Drops: 4.05 + 2.25 + 0.9 = 7.2 V.\n"
  "Far-end voltage = 230 − 7.2 = ==222.8 V==.\n"
  "• Fed at one end: lowest voltage at the far end\n• Each section carries all loads beyond it", fig="t_dc1")
Q("A two-wire DC distributor is fed at both ends at 220 V, as shown. The loop resistance is 0.2 Ω per km. The minimum voltage on the distributor is",
  "218.5 V", "218.7 V", "219.0 V", "217.0 V",
  "Let A supply I_{A}. Taking moments about B: I_{A} × 400 = 60 × 300 + 80 × 100 → I_{A} = 65 A, I_{B} = 75 A.\n"
  "Load 1 takes 60 A, so 5 A flows on towards load 2. Load 2 is fed from both sides, so it is the lowest point.\n"
  "Drop from B: 75 × 0.1 km × 0.2 = 1.5 V. Minimum voltage = 220 − 1.5 = ==218.5 V==.\n"
  "Check from A: 65 × 0.02 + 5 × 0.04 = 1.3 + 0.2 = 1.5 V.\n"
  "• Equal end voltages: I_{A} by taking moments\n• Lowest voltage at the load fed from both sides", fig="t_dc2")

Q("A uniformly loaded DC distributor 400 m long is fed at one end. It takes 0.5 A per metre, and its loop resistance is 0.1 mΩ per metre. The total voltage drop at the far end is",
  "4 V", "8 V", "2 V", "16 V",
  "For a uniform load fed at one end: drop = i r L^{2} / 2.\n"
  "= 0.5 × 0.0001 × 400^{2} / 2 = ==4 V==.\n"
  "Tip: This equals the drop if the whole load (200 A) were concentrated at the middle of the line.\n"
  "• Uniform load, one end: irL^{2}/2\n• Fed at both ends (equal voltages): irL^{2}/8 at the centre")

Q("A three-phase four-wire star-connected load draws the line currents shown. The current in the neutral wire is",
  "10 A", "70 A", "0 A", "17.3 A",
  "I_{N} = I_{R} + I_{Y} + I_{B} = 30∠0° + 20∠−120° + 20∠120°.\n"
  "20∠−120° + 20∠120° = −20∠0°, so I_{N} = 30 − 20 = ==10 A==.\n"
  "• Balanced load → I_{N} = 0\n• Neutral carries the phasor sum of line currents", fig="t_neutral")

QF("In a distribution system,",
   ["Feeders are designed mainly for current-carrying capacity and distributors mainly for voltage drop",
    "Feeders are designed mainly for voltage drop and distributors for current capacity",
    "Both are designed only for voltage drop", "Consumers are connected directly to feeders"], 0,
   "A feeder has no tappings, so its current is the same throughout: it is designed for ==current capacity==. A distributor has many tappings and voltage must stay within limits (± 6 %), so it is designed for ==voltage drop==.\n"
   "• Feeder: no tappings\n• Distributor: tappings to consumers\n• Service mains: to consumer terminals")

QF("Arcing grounds (intermittent arcs causing high overvoltages) occur mainly in",
   ["Systems with an ungrounded (isolated) neutral", "Systems with a solidly grounded neutral",
    "DC distribution systems", "Systems grounded through a correctly tuned Petersen coil"], 0,
   "In an ==isolated-neutral system== an earth fault draws a capacitive current that makes the arc strike and restrike repeatedly, building up voltages of 5–6 times normal.\n"
   "Cure: neutral grounding (solid, resistance or resonant grounding).\n"
   "• Isolated neutral: healthy phases rise to √3 V on an earth fault")

QF("A directional overcurrent relay uses the system voltage as a",
   ["Polarising (reference) quantity to sense the direction of fault power", "Restraining quantity to slow down the relay",
    "Source of tripping energy for the breaker", "Means of measuring the fault distance"], 0,
   "The relay compares the phase of the current with the ==voltage (polarising quantity)==, so it operates only when the fault current flows in the set direction.\n"
   "• Used in ring mains and parallel feeders\n• Voltage collapse at close-in faults: memory action helps")

QF("A protection-class current transformer is marked 5P10. This means",
   ["Its composite error does not exceed 5 % up to 10 times rated current", "Its ratio error is 10 % at 5 times rated current",
    "It is rated 5 A secondary with a 10 VA burden only", "It can carry 5 times rated current for 10 seconds"], 0,
   "In 5P10: 5 = accuracy class (composite error 5 %), P = protection, 10 = accuracy limit factor.\n"
   "So ==the composite error stays within 5 % up to 10 times rated primary current==.\n"
   "• Metering CTs: class 0.2, 0.5, 1 (must saturate early)\n• Protection CTs must not saturate on faults")
QF("For a circuit breaker interrupting a short-circuit, the recovery voltage is highest when the power factor of the fault current is",
   ["Zero (purely inductive)", "Unity", "0.8 lagging", "0.5 leading"], 0,
   "At current zero, the system voltage is at its instantaneous value. With a purely inductive fault (==pf zero==) the voltage is at its peak at current zero, so the recovery voltage, and the duty on the breaker, is highest.\n"
   "• Recovery voltage ∝ sin φ\n• Short-circuit currents are mostly highly inductive")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-power-systems-ch.py"))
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
    tid = "tnpsc-ae-power-systems-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Power Systems · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Power Systems, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-power-systems-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
