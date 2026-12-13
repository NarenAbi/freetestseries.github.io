# Generates data/tnpsc-ae-full-mock-05.js: Full Mock Test 5 (TNPSC AE Electrical, Code 400 pattern).
# Modelled question-by-question on the TNMAWS 2024 Electrical Engineering (Degree standard) paper:
# same 200 questions in the same order and the same diagrams; theory questions keep their content
# (options shuffled, wording polished), numerical questions use new data, every answer re-worked.
# Where the official key or wording was wrong, the question is corrected (noted in the solution).
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options in display order], correct_index, explanation) -> order kept ("All of the above" etc.)
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
import json, random, re, html, sys, os, importlib.util
from collections import Counter

SECTIONS = []
def section(name): SECTIONS.append((name, []))
def Q(q, c, w1, w2, w3, e, fig=None): SECTIONS[-1][1].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None): SECTIONS[-1][1].append((q, opts, e, fig, ci))

# ============================================================ 1. Electric Circuits (Q1–20)
section("Electric Circuits")
Q("A circuit contains three unknown currents I_{1}, I_{2}, I_{3} flowing in independent loops. Which of the following statements is always true when applying mesh analysis to this circuit?",
  "The number of equations formed depends on the number of independent loops",
  "The sum of the currents around any closed loop in the circuit is zero",
  "Not all elements in a loop carry the same current",
  "Not all elements will have the same voltage drop",
  "Mesh analysis writes one KVL equation per independent loop (mesh), so ==the number of equations = number of independent loops== = b − n + 1.\n• KVL: the sum of voltages (not currents) around a closed loop is zero.\n• Nodal analysis needs n − 1 equations (KCL at each non-reference node).\n• A current source shared by two meshes → supermesh.")
Q("You are analysing a circuit of resistors and capacitors. Mesh analysis suits circuits with independent voltage sources, but what is its main limitation for circuits containing capacitors?",
  "The mesh-current equations become time-dependent (integro-differential) due to the reactive nature of capacitors",
  "Mesh analysis cannot handle circuits with any reactive elements",
  "Mesh analysis requires KCL equations at each node, which becomes complex with capacitors",
  "Mesh analysis cannot account for the phase differences introduced by capacitors",
  "A capacitor voltage is (1/C)∫i dt, so in the time domain the mesh equations become ==integro-differential (time-dependent)==. In the phasor or Laplace domain they become simple algebraic equations again.\n• Phasor impedance of C: 1/(jωC); in Laplace: 1/(sC).\n• Mesh analysis uses KVL, nodal analysis uses KCL.")
Q("An RLC circuit is excited by a step voltage. Which statement about the transient response is most accurate (underdamped case)?",
  "The response oscillates with a natural frequency determined by L and C",
  "The capacitor voltage reaches its final value immediately",
  "The current reaches its steady-state value instantaneously",
  "The transient response depends only on the resistance R",
  "For an underdamped RLC circuit the response is a decaying oscillation at ω_{d} = √(ω_{0}^{2} − α^{2}), where ==ω_{0} = 1/√(LC)==.\n• Series RLC: α = R/2L; ζ = (R/2)√(C/L).\n• Capacitor voltage and inductor current cannot change instantly.")
Q("A designer wants to minimise ringing (oscillations) in the transient response of a series RLC circuit. Which modification is most effective?",
  "Increase the resistance R", "Increase the inductance L", "Decrease the capacitance C", "Apply a DC voltage source",
  "Ringing falls as damping rises. Series RLC: ζ = (R/2)√(C/L), so ==increasing R== increases ζ.\n• ζ < 1 underdamped (rings), ζ = 1 critically damped (fastest without overshoot), ζ > 1 overdamped.\n• Critical resistance R_{c} = 2√(L/C).\n• Increasing L or decreasing C reduces ζ → more ringing.")
Q("A student accidentally swaps the positions of the inductor and the capacitor in a series RLC circuit. How will this change the transient response to a step voltage?",
  "It will not change — the same current flows through series elements in any order",
  "The circuit becomes critically damped regardless of component values",
  "The circuit becomes overdamped regardless of component values",
  "The settling time to reach steady state increases significantly",
  "In a series loop the order of elements does not matter: R, L and C carry the same current and the characteristic equation s^{2} + (R/L)s + 1/(LC) = 0 is unchanged. So ==the response is the same==.\nNote: the key printed with the source paper marked 'settling time increases'. That is not correct for a series circuit, so the option has been corrected here.\n• Damping depends only on R, L and C values: ζ = (R/2)√(C/L).")
Q("When applying Norton's theorem, the Norton current I_{N} is found by calculating the",
  "Short-circuit current flowing through the terminals of interest",
  "Open-circuit voltage across the terminals of interest",
  "Thevenin voltage across the terminals of interest",
  "Thevenin resistance of the circuit",
  "Short the load terminals: ==I_{N} = I_{sc}==. R_{N} = R_{th} (sources killed).\n• V_{th} = I_{N}R_{N}; R_{th} = V_{oc}/I_{sc}.\n• Norton: current source in parallel with R_{N}; Thevenin: voltage source in series with R_{th}.")
Q("Norton's and Thevenin's theorems give equivalent circuits for linear circuits. When would you prefer Norton's theorem?",
  "When the circuit has a low source impedance (and loads are in parallel)",
  "When the circuit has a high open-circuit voltage",
  "When the circuit contains nonlinear loads",
  "When the circuit has active loads",
  "A Norton equivalent (current source ∥ R_{N}) is convenient ==when loads are connected in parallel / low-impedance analysis==; currents simply add. Neither theorem applies to nonlinear loads.\n• Both theorems need a linear network.\n• Source transformation converts one into the other: V = I R.")
Q("In a two-phase AC system, the two phase voltages differ by an angle of",
  "90°", "180°", "120°", "0°",
  "A two-phase system has two voltages in quadrature: ==90°== apart.\n• Three-phase: 120°; six-phase: 60°.\n• In general a balanced n-phase system: 360°/n (two-phase is the exception, 90°).")
Q("The number of independent loop equations needed to solve a network is equal to",
  "The number of chords (links)", "The number of branches", "The number of nodes", "The number of nodes minus the number of branches",
  "Independent loop (mesh) equations = ==number of links (chords) = b − n + 1==.\n• Twigs (tree branches) = n − 1 = number of independent node equations.\n• Each link closes one fundamental loop (tie-set).")
Q("The total power delivered to a balanced three-phase delta-connected load is",
  "√3 V_{L}I_{L} cos φ", "V_{L}I_{L}", "3 V_{L}I_{L} cos φ", "V_{L}I_{L} cos φ",
  "P = 3V_{ph}I_{ph}cos φ. In delta V_{ph} = V_{L}, I_{ph} = I_{L}/√3, so ==P = √3 V_{L}I_{L} cos φ== (same expression for star).\n• Reactive power Q = √3 V_{L}I_{L} sin φ; S = √3 V_{L}I_{L}.\n• φ is the angle between phase voltage and phase current.")
Q("A circuit has impedance Z = (8 + j6) Ω and the applied voltage is 200∠30° V. The power factor is",
  "0.8 lagging", "0.6 lagging", "0.8 leading", "0.6 leading",
  "|Z| = √(8^{2} + 6^{2}) = 10 Ω; pf = R/|Z| = 8/10 = ==0.8 lagging== (positive reactance → inductive → current lags).\nThe voltage angle (30°) does not affect the power factor.\n• Current = 200∠30°/10∠36.87° = 20∠−6.87° A.\n• P = I^{2}R = 400 × 8 = 3.2 kW.")
Q("The matrix that describes how all the nodes and branches of an oriented (directed) graph are connected is the",
  "Incidence matrix", "Cut-set matrix", "Admittance matrix", "Voltage matrix",
  "The ==incidence matrix== A_{a} (n × b) has +1/−1/0 entries showing which branch leaves/enters which node.\n• Its rank is n − 1 (reduced incidence matrix).\n• Tie-set matrix → loops; cut-set matrix → cut-sets; KCL: A·I_{b} = 0.")
QF("Examples of two-port networks are",
   ["Filters", "Transformers", "Power transmission lines", "All of the above"], 3,
   "Each has an input port and an output port → ==all of them== are two-port networks.\n• Parameters: Z (open-circuit), Y (short-circuit), h (hybrid, transistors), ABCD (transmission lines, cascade).\n• Reciprocal: z_{12} = z_{21}, AD − BC = 1.")
Q("To obtain the largest possible power from a source, the load impedance is made equal (in magnitude, or as the complex conjugate) to the source impedance. This adjustment is called",
  "Impedance matching", "Impedance balancing", "Impedance neutralisation", "Impedance cancellation",
  "This is ==impedance matching== (maximum power transfer).\n• DC: R_{L} = R_{th}, P_{max} = V_{th}^{2}/4R_{th}, efficiency 50 %.\n• AC with complex load: Z_{L} = Z_{th}* (conjugate match).\n• A transformer is used to match impedances: Z_{in} = (N_{1}/N_{2})^{2}Z_{L}.")
Q("In the circuit shown, the current I in the 3 Ω resistor is",
  "0 A", "1.2 A", "2.4 A", "−1 A",
  "Left divider (2 Ω and 4 Ω): V_{mid} = 12 × 4/(2 + 4) = 8 V.\nRight branch (5 Ω and 10 Ω): V_{right} = 12 × 10/(5 + 10) = 8 V.\nBoth ends of the 3 Ω are at 8 V → the bridge is balanced (2/4 = 5/10) → ==I = 0 A==.\n• Balance condition: P/Q = R/S (product of opposite arms equal).\n• The resistor across a balanced bridge (here 3 Ω) can be removed or shorted without changing anything.", fig="bridge")
Q("A series RLC circuit is excited by e = E sin ωt, where LC < 1/ω^{2}. Then",
  "The current leads the applied voltage", "The current lags the applied voltage",
  "The current is in phase with the applied voltage", "The voltages across L and C are equal",
  "LC < 1/ω^{2} ⇒ ωL < 1/(ωC) ⇒ X_{C} > X_{L}: the circuit is capacitive, so ==current leads==. This happens below resonance (ω < ω_{0}).\n• At ω = ω_{0} = 1/√(LC): unity pf, V_{L} = V_{C}.\n• Above resonance (LC > 1/ω^{2}): inductive, current lags.")
Q("The current i(t) = [4 + 3√2 cos(t + 60°) + 3√2 cos(t − 60°)] A flows through a 3 Ω resistor. The average power dissipated is",
  "75 W", "102 W", "48 W", "150 W",
  "The two cosine terms have the same frequency, so add them as phasors (rms): 3∠60° + 3∠−60° = 3 cos 60° × 2 = 3∠0° A rms.\nI_{rms}^{2} = 4^{2} + 3^{2} = 25 → P = 25 × 3 = ==75 W==.\nTrap: squaring each term separately (16 + 9 + 9 = 34) gives 102 W — wrong, because same-frequency terms must be combined first.\n• For different frequencies: I_{rms} = √(I_{0}^{2} + I_{1}^{2} + I_{2}^{2} + …).")
Q("In the circuit shown, the switch has been closed for a long time and is opened at t = 0. The current through the 40 Ω resistor for t > 0 is",
  "3e^{−200t} A", "3e^{−t/200} A", "3e^{−100t} A", "1.5e^{−200t} A",
  "Before t = 0 (steady DC): the inductor is a short, so the 120 V source drives the right branch: i(0^{−}) = 120/40 = 3 A.\nAfter opening, the source is removed and L discharges through 40 + 25 + 15 = 80 Ω.\nτ = L/R = 0.4/80 = 5 ms → 1/τ = 200 s^{−1} → ==i(t) = 3e^{−200t} A==.\n• Inductor current cannot change instantly: i(0^{+}) = i(0^{−}).\n• RL: τ = L/R; RC: τ = RC; 5τ ≈ steady state.", fig="rlswitch")
Q("In the balanced three-phase, 50 Hz circuit shown, L = 20 mH. For what value of C will all the line currents be zero?",
  "1.52 mF", "0.507 mF", "4.56 mF", "1.52 μF",
  "Convert the star of C to an equivalent delta: C_{Δ} = C_{Y}/3. Each delta arm is then L in parallel with C/3.\nLine currents are zero when each arm is at parallel resonance (infinite impedance): ω^{2}L(C/3) = 1.\nC = 3/(ω^{2}L) = 3/((2π × 50)^{2} × 0.02) = 3/1973.9 = ==1.52 mF==.\n• Star → delta for capacitors: C_{Δ} = C_{Y}/3 (impedance Z_{Δ} = 3Z_{Y}).\n• Parallel LC at resonance draws no line current (tank circuit).", fig="delta_lc")
Q("The circuit shown is supplied by a balanced three-phase source. The ratio of the line currents I_{A} : I_{B} : I_{C} is",
  "√3 : 1 : 1", "1 : √3 : 1", "2 : 1 : 1", "0 : 1 : 1",
  "R_{1} is across lines A–B and R_{2} across A–C (equal resistances).\nI_{B} = V_{BA}/R and I_{C} = V_{CA}/R, each of magnitude V_{L}/R, 60° apart.\nI_{A} = −(I_{B} + I_{C}) → |I_{A}| = 2 (V_{L}/R) cos 30° = √3 V_{L}/R.\n==I_{A} : I_{B} : I_{C} = √3 : 1 : 1==.\n• Two line-to-line loads sharing a line form an open-delta load.\n• Sum of two equal phasors 60° apart = √3 × each.", fig="r1r2")

# ============================================================ 2. Electromagnetic Fields (Q21–40)
section("Electromagnetic Fields")
Q("Two identical positive charges are a distance d apart. A small negative charge (magnitude less than one-fourth of either positive charge) is placed exactly midway between them. What happens to the resultant (net) force on each positive charge?",
  "It decreases (stays repulsive but smaller)", "It increases", "It remains the same", "It becomes zero for any value of the negative charge",
  "Each positive charge now feels repulsion from the other (kq^{2}/d^{2}) and attraction towards the centre charge (kqQ/(d/2)^{2} = 4kqQ/d^{2}). With Q < q/4 the net force is still outward but ==smaller==.\nNote: the force between the two positive charges themselves is unchanged (superposition); the question has been worded to ask for the net force, which is what the original key intended.\n• Coulomb: F = Q_{1}Q_{2}/(4πε_{0}ε_{r}r^{2}).\n• If Q = q/4 exactly, the net force on each positive charge is zero.")
Q("A uniformly charged infinite sheet has surface charge density σ (C/m^{2}). A point P is at distance d above the sheet. The electric field at P",
  "Points directly away from the sheet and has a magnitude proportional to σ but independent of d",
  "Points directly away from the sheet and has a magnitude proportional to σ and d",
  "Points directly towards the sheet and has a magnitude proportional to σ and d",
  "Points directly towards the sheet and has a magnitude independent of σ and d",
  "By Gauss's law, ==E = σ/(2ε_{0})==, normal to the sheet and pointing away from it (σ > 0). It does not depend on the distance d.\nNote: the source key chose 'proportional to σ and d'; the field of an infinite sheet is independent of d, so the options have been corrected.\n• Between two oppositely charged plates: E = σ/ε_{0}.\n• Line charge: E = λ/(2πε_{0}r); point charge: E = Q/(4πε_{0}r^{2}).")
Q("A parallel-plate capacitor with air as dielectric has a capacitance of 12 pF. If a dielectric with relative permittivity 4 completely fills the space between the plates, the new capacitance is",
  "48 pF", "3 pF", "12 pF", "16 pF",
  "C = ε_{0}ε_{r}A/d ∝ ε_{r} → C = 4 × 12 = ==48 pF==.\n• If the capacitor stays connected to the battery, Q rises 4 times; if isolated, V falls to 1/4.\n• Partial filling (slab t): C = ε_{0}A/[d − t + t/ε_{r}].")
Q("A long straight wire carries a current I. The magnetic field intensity H at a distance d from the wire is proportional to",
  "I/d", "I only", "I^{2}d", "I/d^{2}",
  "Ampere's law: H × 2πd = I → ==H = I/(2πd) ∝ I/d==.\n• B = μ_{0}I/(2πd).\n• Inside a solid wire (r < a): H = Ir/(2πa^{2}) (rises linearly).")
Q("A point charge Q is placed inside a hollow conducting sphere. The electric field intensity E inside the conducting material (the shell between the inner and outer surfaces) is",
  "Zero", "Dependent on the position of the charge", "Dependent on the material of the sphere", "A non-zero constant",
  "In electrostatic equilibrium ==E = 0 inside a conductor==. Charge −Q is induced on the inner surface and +Q on the outer surface.\n• The conductor is an equipotential body.\n• Field inside the cavity ≠ 0 (due to Q); field outside = Q/(4πε_{0}r^{2}).")
Q("A charged particle enters a uniform magnetic field (no electric field) with its velocity perpendicular to the field. The path of the particle is",
  "A circle", "A straight line", "A helix", "A parabola",
  "The magnetic force qvB is always perpendicular to the velocity, so it provides centripetal force → ==circular path== of radius r = mv/(qB).\n• If v has a component along B → helix.\n• Magnetic force does no work (speed constant).\n• Crossed E and B with v = E/B → particle goes straight (velocity selector).")
Q("A parallel-plate capacitor has an electrode area of 200 mm^{2} and a spacing of 0.2 mm, with air (ε_{0} = 8.85 × 10^{−12} F/m) between the plates. It is charged to 200 V. The stored energy is",
  "177 nJ", "177 pJ", "88.5 nJ", "354 nJ",
  "C = ε_{0}A/d = 8.85 × 10^{−12} × 200 × 10^{−6}/(0.2 × 10^{−3}) = 8.85 pF.\nW = ½CV^{2} = 0.5 × 8.85 × 10^{−12} × 200^{2} = 1.77 × 10^{−7} J = ==177 nJ==.\n• W = ½CV^{2} = ½QV = Q^{2}/2C.\n• Energy density in the field = ½ε_{0}E^{2}.")
Q("A long hollow cylindrical conductor has inner radius a = 0.02 m and outer radius b = 0.04 m and carries a uniformly distributed current I = 30 A. The magnetic flux density at r = 0.03 m from the axis is",
  "83.3 μT", "200 μT", "41.7 μT", "0",
  "Only the current inside radius r counts (Ampere's law):\nI_{enc} = I (r^{2} − a^{2})/(b^{2} − a^{2}) = 30 × (9 − 4)/(16 − 4) = 12.5 A.\nB = μ_{0}I_{enc}/(2πr) = 2 × 10^{−7} × 12.5/0.03 = ==83.3 μT==.\nTrap: using the full 30 A gives 200 μT.\n• r < a (hollow part): B = 0. r > b: B = μ_{0}I/(2πr).")
Q("A square loop of side 0.2 m is perpendicular to a magnetic field B(t) = 0.5 sin(10πt) T. The maximum induced emf in the loop is",
  "0.628 V", "0.314 V", "0.2 V", "1.256 V",
  "Flux φ = BA = 0.5 × 0.04 × sin(10πt). emf = −dφ/dt = −0.02 × 10π cos(10πt).\nMaximum emf = A B_{m} ω = 0.04 × 0.5 × 10π = ==0.628 V==.\n• Faraday's law: e = −N dφ/dt; Lenz's law gives the sign.\n• Transformer emf: E_{rms} = 4.44 f N φ_{m}.")
Q("A current in coil A induces an emf of 8 mV in a nearby coil B. If the distance between the coils is doubled (current in A unchanged), and the mutual inductance is assumed to vary inversely as the square of the distance, the induced emf in coil B becomes",
  "2 mV", "4 mV", "16 mV", "8 mV",
  "e_{B} = M di_{A}/dt and M ∝ 1/d^{2}. Doubling d makes M (and the emf) one-quarter: 8/4 = ==2 mV== (reduced to a quarter).\n• M = k√(L_{1}L_{2}); k falls as the coils move apart.\n• Mutual inductance is largest for coaxial, close-wound coils.")
QF("Static electric and magnetic fields are used in",
   ["Electrical machines", "Cathode ray oscilloscope", "Lightning arrestor", "All of the above"], 1,
   "A ==CRO== deflects its electron beam with static electric fields (deflection plates) and focuses it with static fields (electrostatic or magnetic focusing).\n• Machines and transformers rely on time-varying magnetic fields.\n• Electrostatic deflection sensitivity S = lL/(2dV_{a}).")
Q("Two long parallel conductors carry currents in opposite directions as shown. One carries 40 A; point C is d/2 to the right of the 40 A conductor, with d = 12 cm. If the current i is adjusted so that the magnetic field at C is zero, i is",
  "120 A", "80 A", "60 A", "160 A",
  "Distances from C: to the 40 A wire = d/2 = 6 cm; to the i wire = 3d/2 = 18 cm.\nOpposite currents and C outside the pair → the two fields at C oppose. For B = 0:\ni/(18) = 40/(6) → ==i = 120 A==.\n• B = μ_{0}I/(2πr) for a long wire.\n• Parallel currents attract; antiparallel currents repel (F/l = μ_{0}I_{1}I_{2}/(2πd)).", fig="wires")
Q("The electric field intensity at a point P due to an infinite uniform line charge of density λ C/m located at distance x from P in free space is",
  "E = λ/(2πε_{0}x)", "E = λ/(4πε_{0}x^{2})", "E = λ/(2πε_{0}x^{2})", "E = λx/(2πε_{0})",
  "Gauss's law on a cylinder of radius x and length l: E(2πxl) = λl/ε_{0} → ==E = λ/(2πε_{0}x)==, radially outward.\n• Point charge: Q/(4πε_{0}r^{2}); infinite sheet: σ/(2ε_{0}).\n• Potential of a line charge varies as ln(1/x).")
Q("The gilbert is the unit of",
  "Magnetomotive force", "Conductance", "Permittivity", "Electromotive force",
  "Gilbert = CGS unit of ==magnetomotive force== (1 Gb ≈ 0.796 ampere-turn).\n• SI unit of mmf: ampere-turn (AT).\n• Oersted = CGS unit of H; maxwell = CGS unit of flux; gauss = CGS unit of B.")
Q("Permeance is to reluctance as conductance is to",
  "Resistance", "Inductance", "Capacitance", "Ampere-turns",
  "Permeance = 1/reluctance, just as conductance = 1/==resistance==.\n• Magnetic Ohm's law: flux = mmf/reluctance.\n• Reluctance S = l/(μ_{0}μ_{r}A) AT/Wb.")
Q("A long solenoid of 1200 turns is 0.5 m long. If the exciting current is 2.5 A, the magnetising force at its centre is",
  "6000 AT/m", "3000 AT/m", "1500 AT/m", "600 AT/m",
  "H = NI/l = 1200 × 2.5/0.5 = ==6000 AT/m==.\n• B = μ_{0}μ_{r}H.\n• At the ends of a long solenoid the field is about half the centre value.")
Q("The magnetic field due to a conductor carrying direct current is",
  "Present both inside and outside the conductor", "Present only inside the conductor", "Present only outside the conductor", "Present neither inside nor outside the conductor",
  "Ampere's law gives H = Ir/(2πa^{2}) inside (rising with r) and H = I/(2πr) outside, so the field is ==present inside and outside==.\n• Maximum H is at the surface (r = a).\n• For a hollow tube carrying current, H = 0 in the hollow region.")
Q("The self-inductance of a coil of N turns, carrying current I that produces flux φ, is",
  "Nφ/I", "NI/φ", "Nφ", "NI",
  "Inductance = flux linkage per ampere: ==L = Nφ/I==.\n• Also L = N^{2}/S = μ_{0}μ_{r}N^{2}A/l.\n• Energy stored = ½LI^{2}.")
Q("The coefficient of coupling between two air-cored coils depends on",
  "The mutual inductance and the self-inductances of the two coils", "The mutual inductance between the coils only",
  "The self-inductances of the two coils only", "None of these",
  "==k = M/√(L_{1}L_{2})== — it needs both M and the two self-inductances.\n• 0 ≤ k ≤ 1; k = 1 is perfect coupling.\n• Series aiding: L = L_{1} + L_{2} + 2M; opposing: L_{1} + L_{2} − 2M.")
Q("A keeper (a soft-iron bar placed across the poles of a permanent magnet) is used to",
  "Provide a closed path for the flux", "Amplify the flux", "Restore lost flux", "Reverse the direction of the flux",
  "A keeper ==closes the magnetic circuit==, so the magnet does not demagnetise itself over time.\n• Permanent-magnet materials have high retentivity and high coercivity (e.g. Alnico, NdFeB).")

# ============================================================ 3. Measurements & Instrumentation (Q41–60)
section("Measurements & Instrumentation")
Q("Which errors are handled with statistical tools such as the arithmetic mean, mode and standard deviation?",
  "Random errors", "Parallax errors", "Observational errors", "Systematic errors",
  "==Random errors== vary unpredictably; taking many readings and using mean and standard deviation reduces their effect.\n• Systematic errors (instrumental, environmental) are corrected by calibration.\n• Probable error = 0.6745 σ.")
Q("The damping used in a permanent magnet moving coil (PMMC) instrument is",
  "Eddy-current damping", "Air-friction damping", "Fluid-friction damping", "Spring damping",
  "The coil is wound on an aluminium former; currents induced in it as it moves give ==eddy-current damping==.\n• PMMC: DC only, uniform (linear) scale, very sensitive.\n• Moving-iron instruments use air-friction damping (their field is too weak for eddy currents).")
Q("Which bridge is used to measure the effective resistance and self-inductance of an iron-cored coil (high Q)?",
  "Hay's bridge", "Schering bridge", "Wien bridge", "Wheatstone bridge",
  "==Hay's bridge== suits high-Q (Q > 10) coils such as iron-cored inductors.\n• Maxwell's inductance–capacitance bridge: medium Q (1–10).\n• Schering: capacitance and dielectric loss; Wien: frequency; Wheatstone: medium resistance.")
Q("A 3½-digit digital voltmeter is used on its 10 V range. The maximum voltage it can display on this range is about",
  "20 V (19.99 V)", "10 V (9.999 V)", "15 V", "5 V",
  "The extra ½ digit can only be 0 or 1, so a 3½-digit display reads up to 1999 counts. On the 10 V range the display goes up to 19.99 V ≈ ==20 V== (100 % over-range).\n• Resolution of 3½ digits = 1/2000 (or 1/10^{3} for 3 full digits).\n• 1 V range → up to 1.999 V.")
Q("Which of the following is a demerit of LEDs (used in displays and indicators)?",
  "Their luminous efficiency is low compared with other displays", "Their brightness depends on the current through them",
  "They are not affected by temperature", "They consume less power",
  "Compared with LCDs and some other displays, ==LED displays have lower luminous efficiency== and draw more current.\n• Merits: fast switching, long life, small size, low voltage.\n• LCDs draw very little power but need external light.")
Q("Transient (single-shot) signals can be observed using a",
  "Storage oscilloscope", "Sampling oscilloscope", "Wave analyser", "Spectrum analyser",
  "A ==storage (digital storage) oscilloscope== captures and holds one-off events.\n• A sampling oscilloscope needs a repetitive signal (very high frequencies).\n• Wave/spectrum analysers show frequency content.")
Q("A Bourdon tube acts as a ________ transducer and is used to measure ________.",
  "Primary, pressure", "Secondary, displacement", "Secondary, pressure", "Primary, displacement",
  "The Bourdon tube converts ==pressure== directly into displacement, so it is a ==primary transducer==. An LVDT or potentiometer then converts that displacement into an electrical signal (secondary transducer).\n• Other pressure sensors: diaphragm, bellows, strain-gauge.")
Q("The energy consumption of a single-phase AC circuit with a power factor of 0.8 must be monitored. Which meter is most suitable?",
  "Induction-type (energy) meter", "Dynamometer-type meter", "Moving-iron meter", "Electrolytic meter",
  "An ==induction-type energy meter== integrates power over time on AC (kWh), accounting for power factor.\n• Energy meter constant: revolutions per kWh.\n• Electrolytic meters work on DC only (ampere-hours).")
Q("A Wheatstone bridge is balanced when",
  "The voltage across the detector is zero", "The inductances in all four arms are equal",
  "The current through the detector is minimum but not zero", "The power dissipated in the bridge is maximum",
  "Balance means the two detector terminals are at the same potential: ==detector voltage (and current) = 0==, giving PS = QR.\n• Wheatstone bridge: 1 Ω to 100 kΩ; Kelvin double bridge: below 1 Ω; megger: insulation resistance.")
Q("When an inductance is measured with an AC bridge, which quantity is adjusted to a minimum (null)?",
  "The voltage across the detector", "The impedance of the source", "The current through the reference resistor", "The frequency of the applied voltage",
  "An AC bridge is balanced by adjusting arms until ==the detector voltage is zero (null)== — both magnitude and phase conditions must be met.\n• Detectors: headphones (audio), vibration galvanometer (power frequency), tuned amplifier.")
Q("A Schering bridge balances with standard capacitor C_{2} = 200 pF, R_{3} = 10 kΩ (non-inductive arm opposite the unknown) and R_{4} = 4 kΩ (shunted by C_{4}). The unknown capacitance C_{x} is",
  "80 pF", "500 pF", "800 pF", "50 pF",
  "Schering bridge balance: C_{x} = C_{2} × R_{4}/R_{3} = 200 × 4/10 = ==80 pF== (and r_{x} = R_{3}C_{4}/C_{2}).\nNote: the source question gave a 'detector resistance', which does not appear in the balance equation; the arm values have been stated correctly here.\n• Dissipation factor D = ωC_{4}R_{4}.\n• Used for capacitors, insulating materials and bushings at high voltage.")
Q("An instrument transformer is used with a measuring instrument mainly to",
  "Isolate the measuring instrument from the high voltage", "Increase the accuracy of the measurement",
  "Reduce the power consumed by the instrument", "Change the frequency of the signal",
  "CTs and PTs step currents/voltages down to standard values (5 A or 1 A, 110 V) and ==isolate the meters (and people) from the high-voltage circuit==; they also extend the range.\n• Never open-circuit a CT secondary while the primary carries current.\n• PT secondary must not be short-circuited.")
Q("A 200/5 A current transformer is used with an ammeter that reads 3.5 A on the secondary side. The current in the primary circuit is",
  "140 A", "87.5 A", "700 A", "175 A",
  "Current ratio = 200/5 = 40 → I_{p} = 40 × 3.5 = ==140 A==.\n• For a CT, I_{p}/I_{s} = N_{s}/N_{p} (the secondary has more turns).\n• Burden is expressed in VA at rated secondary current.")
Q("The voltage across a device may have significant harmonic content. Which instrument is most appropriate to study it?",
  "Spectrum analyser", "Analogue (average-responding) voltmeter", "Digital frequency meter", "Multimeter on its AC voltage range",
  "A ==spectrum analyser== shows the amplitude of each harmonic (frequency domain).\n• Average-responding meters are calibrated for pure sine waves (form factor 1.11) and read wrongly with harmonics; a true-RMS meter gives the correct RMS.\n• THD = √(V_{2}^{2} + V_{3}^{2} + …)/V_{1}.")
QF("The instrument used to measure electric power signals to assess whether loads can function properly with the supplied power (harmonics, sags, swells, flicker) is the",
   ["X–Y recorder", "Power quality analyser", "Smart meter", "All of the above"], 1,
   "A ==power quality analyser== records harmonics, voltage sags/swells, flicker, unbalance and transients.\n• Smart meters mainly record energy and demand for billing.")
Q("A typical (electrodynamometer-type) power factor meter has",
  "Both a voltage (pressure) coil and a current coil", "Only a voltage coil", "Only a current coil", "A Tesla coil",
  "A power factor meter compares the phase of voltage and current, so it has ==a fixed current coil and two moving pressure (voltage) coils== at right angles.\nNote: the key printed with the source paper said 'only current coil'; that is not correct, so the answer here follows the standard construction.\n• No controlling spring is used — the pointer stays where it was when disconnected.")
QF("Which instrument consists of a pair of servo systems (one for each axis)?",
   ["X–Y recorder", "True RMS meter", "Magnetic tape recorder", "None of the above"], 0,
   "An ==X–Y recorder== plots one variable against another; each pen axis is driven by its own self-balancing servo system.\n• Strip-chart recorders plot a variable against time.")
Q("Two-way communication in which only one party can transmit at a time is",
  "Half duplex", "Simplex", "Full duplex", "Multiplex",
  "==Half duplex==: both directions, one at a time (walkie-talkie).\n• Simplex: one direction only (radio broadcast).\n• Full duplex: both directions simultaneously (telephone).")
Q("The neper (Np) is",
  "Larger than a decibel", "Smaller than a decibel", "The same as a decibel", "Half of a decibel",
  "1 Np = 20 log_{10} e ≈ ==8.686 dB==, so the neper is larger.\n• Np uses natural log: N = ln(V_{2}/V_{1}).\n• dB = 10 log(P_{2}/P_{1}) = 20 log(V_{2}/V_{1}).")
Q("A synchro is a(n)",
  "Angular position transducer", "Linear displacement transducer", "Variable-capacitance transducer", "Synchronous speed transducer",
  "A synchro (transmitter–control transformer pair) senses and transmits ==angular position== and produces an error voltage proportional to the angular difference.\n• LVDT measures linear displacement; resolvers also measure angle.")

# ============================================================ 4. Control Systems (Q61–80)
section("Control Systems")
Q("A second-order system has a damping ratio of 0.7 and a time constant of 4 s. The system is",
  "Underdamped", "Overdamped", "Critically damped", "Undetermined without the natural frequency",
  "Damping is decided by ζ alone: 0 < ζ = 0.7 < 1 → ==underdamped== (small overshoot ≈ 4.6 %).\n• ζ = 0 undamped; ζ = 1 critically damped; ζ > 1 overdamped.\n• Peak overshoot M_{p} = e^{−πζ/√(1−ζ^{2})}.")
Q("In the Routh array, all the entries of a row are zero and the auxiliary equation has repeated roots on the jω-axis. The system is",
  "Unstable", "Absolutely stable", "Marginally stable", "Stable",
  "A zero row means roots symmetric about the origin (on the jω-axis or in mirror pairs). Repeated jω-axis roots give responses like t sin ωt that grow → ==unstable==.\nNote: the condition 'repeated roots' has been added to the source wording so that a single answer is correct (with simple, non-repeated jω roots the system is marginally stable).\n• Form the auxiliary equation from the row above, differentiate it and continue the array.")
Q("Among (i) Nyquist criterion, (ii) Bode plot, (iii) root locus and (iv) Routh–Hurwitz criterion, which are time-domain (s-plane) methods?",
  "(iii) and (iv)", "(i) and (ii)", "(i) and (iii)", "(ii) and (iv)",
  "==Root locus and Routh–Hurwitz== work with the characteristic equation in s (time-domain methods). Nyquist, Bode and Nichols plots are frequency-domain methods.\n• Routh gives absolute stability; frequency plots give gain and phase margins (relative stability).")
Q("An LTI system initially at rest gives the response y(t) = t e^{−2t} (t > 0) to a unit-step input. Its transfer function is",
  "s/(s + 2)^{2}", "1/(s + 2)^{2}", "1/[s(s + 2)^{2}]", "1/[s(s + 4)]",
  "Y(s) = L{t e^{−2t}} = 1/(s + 2)^{2}. Input R(s) = 1/s.\nH(s) = Y(s)/R(s) = ==s/(s + 2)^{2}==.\n• L{t e^{−at}} = 1/(s + a)^{2}.\n• Transfer function = Laplace of the impulse response = s × (step-response transform).")
Q("Zero initial condition means that the system is",
  "At rest, with no energy stored in any of its components", "Working with zero stored energy only", "Working with zero reference signal", "None of these",
  "Transfer functions assume ==zero initial conditions==: the system is at rest and all storage elements (L, C, masses, springs) hold no energy.\n• T(s) = C(s)/R(s) with all initial conditions zero.")
Q("How many feedback loops (individual loops) can be identified in the signal flow graph shown?",
  "12", "8", "6", "10",
  "Count every closed path:\n• Single-branch self-loop: B_{6} (1).\n• Adjacent loops: A_{1}B_{1}, A_{2}B_{2}, A_{3}B_{3}, A_{4}B_{4}, A_{5}B_{5} (5).\n• Loops through the forward bypasses: A_{6}B_{2}B_{1} and A_{7}B_{5}B_{4} (2).\n• Loops closed by B_{7} (X_{7} → X_{2}): from X_{2} to X_{7} there are 2 × 2 = 4 paths (A_{1}A_{2} or A_{6}, then A_{3}, then A_{4}A_{5} or A_{7}) → 4 loops.\nTotal = 1 + 5 + 2 + 4 = ==12==.\n• Mason's gain formula uses every loop and every set of non-touching loops.", fig="sfg")
Q("A root locus diagram shows",
  "How the closed-loop poles move as the open-loop gain K varies", "The response of a system to a step input",
  "The frequency response of the system", "The bandwidth of the system",
  "The root locus is the path of the ==closed-loop poles (roots of 1 + KG(s)H(s) = 0) as K varies from 0 to ∞==.\n• It starts at open-loop poles (K = 0) and ends at open-loop zeros or infinity.\n• Number of branches = number of open-loop poles.")
Q("A control system must have a large bandwidth (10 kHz) and a phase margin of 45°. Which compensator is most suitable?",
  "Lead compensator", "Lag compensator", "Proportional (K_{p}) only", "Integral (K_{i}) only",
  "A ==lead compensator== adds positive phase near crossover (raising phase margin) and increases bandwidth (faster response).\n• Lag compensator: improves steady-state error but reduces bandwidth.\n• Lead ≈ PD action; lag ≈ PI action.")
Q("A Bode plot shows a large time constant (a low corner frequency). How does this affect the time-domain performance?",
  "The system will have a slower rise time", "The system will have a faster rise time",
  "The system will have a higher steady-state error", "The system will be more oscillatory",
  "Large time constant ⇒ low bandwidth ⇒ ==slower rise time== (t_{r} ≈ 0.35/BW for a first-order system).\n• Bandwidth and rise time are inversely related.")
Q("In the analysis of a feedback control system, the root locus technique is mainly used to determine the",
  "Stability of the closed-loop system (for different gains)", "Steady-state error of the system",
  "Gain of the controller only", "Bandwidth of the system",
  "From the root locus we read the ==closed-loop stability== and the range of K for stability (where the locus crosses the jω-axis).\n• Crossing point and gain are found from the Routh array.")
Q("For a second-order system T(s) = Y(s)/U(s), the damping ratio ζ affects the step response's",
  "Settling time and overshoot", "Rise time only", "Steady-state value only", "Peak time only",
  "ζ changes ==both overshoot (M_{p} = e^{−πζ/√(1−ζ^{2})}) and settling time (t_{s} = 4/ζω_{n})== (and also rise and peak time).\n• Steady-state value depends on the DC gain, not on ζ.")
Q("Two blocks G_{1}(s) and G_{2}(s) are connected in cascade (Block 1 → Block 2 → output). The overall transfer function is",
  "G_{1}(s) G_{2}(s)", "G_{1}(s) + G_{2}(s)", "1/[G_{1}(s) G_{2}(s)]", "G_{1}(s)/G_{2}(s)",
  "Blocks in cascade multiply: ==G_{1}G_{2}==.\n• Parallel blocks add: G_{1} ± G_{2}.\n• Negative feedback: G/(1 + GH).")
Q("A unity feedback system has the characteristic equation s^{3} + 3s^{2} + 4s + 12 = 0. Using the Routh–Hurwitz criterion, the number of poles in the right half of the s-plane is",
  "0", "1", "2", "3",
  "Routh array: s^{3}: 1, 4 | s^{2}: 3, 12 | s^{1}: (3·4 − 12)/3 = 0 → zero row.\nAuxiliary equation 3s^{2} + 12 = 0 → s = ±j2. The third root is s = −3.\nNo sign change in the first column → ==0 right-half-plane poles== (the system is marginally stable, oscillating at 2 rad/s).\n• Factor check: (s + 3)(s^{2} + 4) = s^{3} + 3s^{2} + 4s + 12.")
Q("A closed-loop system has a gain margin of 6 dB and a phase margin of 45°. How does varying the gain K of G(s) affect stability?",
  "Increasing K can lead to instability if the margins become negative", "Increasing K always improves stability",
  "Decreasing K always reduces stability", "Decreasing K can lead to instability if the gain margin falls below 0 dB",
  "A 6 dB gain margin means K can be doubled before the system reaches the stability limit. ==Raising K further makes the margins negative → unstable==. Reducing K raises both margins.\n• GM (dB) = −20 log|GH| at the phase-crossover frequency.\n• PM = 180° + ∠GH at the gain-crossover frequency.")
Q("For the system Ẋ = AX with initial state X(0), the state transition matrix φ(t) is",
  "L^{−1}[(sI − A)^{−1}]", "(sI − A)^{−1}", "e^{At}X(0)", "L^{−1}[(sI − A)^{−1}X(0)]",
  "==φ(t) = e^{At} = L^{−1}[(sI − A)^{−1}]==. The zero-input response is X(t) = φ(t)X(0).\n• (sI − A)^{−1} is the resolvent matrix.\n• φ(0) = I; φ^{−1}(t) = φ(−t).")
Q("The natural frequency of a unity-feedback system with G(s) = 25/[s(s + 3)] is",
  "5 rad/s", "3 rad/s", "25 rad/s", "1.5 rad/s",
  "Closed loop: s^{2} + 3s + 25 = 0 → ω_{n}^{2} = 25 → ==ω_{n} = 5 rad/s==; 2ζω_{n} = 3 → ζ = 0.3.\n• Damped frequency ω_{d} = ω_{n}√(1 − ζ^{2}) = 4.77 rad/s.\n• Peak overshoot ≈ 37 % for ζ = 0.3.")
Q("For a stable (minimum-phase) system,",
  "Both gain margin and phase margin are positive", "Both GM and PM are negative", "GM is positive and PM is negative", "GM is negative and PM is positive",
  "A minimum-phase closed-loop system is stable when ==both GM and PM are positive==.\n• Typical design targets: GM ≥ 6 dB, PM ≈ 30°–60°.")
Q("The transfer function of a lead compensator is G_{c}(s) = (1 + 0.3s)/(1 + 0.1s). The maximum phase lead it can provide is",
  "30°", "45°", "60°", "15°",
  "G_{c} = (1 + Ts)/(1 + αTs) with T = 0.3 and α = 0.1/0.3 = 1/3.\nsin φ_{m} = (1 − α)/(1 + α) = (2/3)/(4/3) = 0.5 → ==φ_{m} = 30°==.\nIt occurs at ω_{m} = 1/(T√α) = 1/√(0.3 × 0.1) = 5.77 rad/s.\n• ω_{m} is the geometric mean of the two corner frequencies (3.33 and 10 rad/s).")
Q("The A matrix in ẋ = Ax for the system described by ÿ + 4ẏ + 5y = 0 (with x_{1} = y, x_{2} = ẏ) is",
  "[0 1; −5 −4]", "[0 1; −4 −5]", "[1 0; −5 −4]", "[0 −5; 1 −4]",
  "ẋ_{1} = x_{2}; ẋ_{2} = ÿ = −5x_{1} − 4x_{2}.\n==A = [0 1; −5 −4]== (companion / phase-variable form).\n• The last row holds the negatives of the coefficients, in reverse order.\n• Characteristic equation |sI − A| = s^{2} + 4s + 5 = 0.")
Q("The polar plot of a type-1, three-pole open-loop system is shown (it crosses the negative real axis at −1.6). The closed-loop system is",
  "Unstable, with two poles in the right half of the s-plane", "Always stable",
  "Marginally stable", "Unstable, with one pole in the right half of the s-plane",
  "The plot crosses the negative real axis beyond −1 (at −1.6), so the complete Nyquist plot encircles −1 + j0 twice clockwise. With no open-loop RHP poles, Z = N + P = 2 + 0 → ==two closed-loop poles in the right half-plane==.\n• If the crossing were between 0 and −1 the system would be stable; at exactly −1 marginally stable.\n• Gain margin here = 1/1.6 → −4.1 dB (negative).", fig="polar")

# ============================================================ 5. Electrical Machines (Q81–100)
section("Electrical Machines")
Q("A separately excited DC motor has a constant field current. Neglecting armature resistance, an increase in armature voltage will make the motor",
  "Increase its speed", "Maintain constant speed", "Decrease its speed", "Become unstable",
  "N ∝ (V − I_{a}R_{a})/φ ≈ V/φ. With φ constant, ==speed rises in proportion to V== (armature voltage control — constant torque, below base speed).\n• Field weakening gives speeds above base speed (constant power).")
Q("In a self-excited DC shunt generator, the field winding connections are accidentally reversed. The generated voltage will",
  "Decrease to almost zero (the machine fails to build up)", "Remain the same", "Increase in magnitude", "Reverse and build up normally",
  "The reversed field current opposes the residual magnetism, so the flux and the emf ==collapse to almost zero== — the generator fails to build up.\nNote: for a separately excited machine, reversing the field would just reverse the polarity; the question has been worded for a self-excited machine to make the answer definite.\n• Build-up needs residual flux, correct field polarity and R_{f} below the critical resistance.")
Q("A DC motor is controlled by field weakening. What is the main effect on speed?",
  "Speed increases", "Speed decreases", "Speed remains constant", "Speed fluctuates unpredictably",
  "N ∝ 1/φ → weakening the field ==raises the speed== above base speed (constant-power region).\n• Never open the field of a running shunt motor — speed rises dangerously.")
Q("A DC motor with interpoles sparks less at the brushes than one without, because interpoles",
  "Neutralise the reactance voltage and help commutation (reversal of coil current)", "Increase the brush contact area",
  "Reduce the armature leakage flux", "Increase the main field flux density",
  "Interpoles (commutating poles), in series with the armature, induce an emf in the commutating coil that ==cancels the reactance voltage== — giving sparkless (voltage) commutation.\n• Compensating windings in the pole faces neutralise armature reaction.\n• Interpole polarity: generator — same as the next main pole ahead; motor — same as the previous main pole.")
Q("A 3-phase induction motor runs at a slip of 3 %. If the rotor speed is 970 rpm, the synchronous speed is",
  "1000 rpm", "999.1 rpm", "1030 rpm", "941 rpm",
  "N = N_{s}(1 − s) → N_{s} = 970/0.97 = ==1000 rpm== (a 6-pole, 50 Hz motor).\n• Rotor frequency f_{r} = sf = 1.5 Hz.\n• N_{s} = 120f/P.")
Q("The critical (breakdown) slip of an induction motor is the slip at which the motor develops",
  "Maximum torque", "Minimum torque", "Zero torque", "Highest efficiency",
  "s_{m} = R_{2}/X_{2} gives ==maximum (breakdown) torque==. T_{max} is independent of R_{2}.\n• Adding rotor resistance moves s_{m} up (higher starting torque) without changing T_{max}.")
Q("Which quantity is NOT obtained from a blocked-rotor test on an induction motor?",
  "Motor torque", "Equivalent copper loss", "Equivalent resistance and reactance", "Input power on short circuit",
  "The blocked-rotor test (like a transformer short-circuit test) gives input power ≈ full-load copper loss, and the equivalent R and X. ==Output torque is not measured== (the rotor is locked).\n• No-load test gives core + friction and windage losses and magnetising branch.")
Q("The copper loss of a transformer at 60 % of full load is 720 W. Its full-load copper loss is",
  "2000 W", "1200 W", "432 W", "1000 W",
  "Copper loss ∝ (load)^{2}: P_{cu,FL} = 720/(0.6)^{2} = 720/0.36 = ==2000 W==.\nTrap: dividing by 0.6 (linear) gives 1200 W.\n• Core loss is constant; maximum efficiency occurs at load fraction x = √(P_{i}/P_{cu,FL}).")
Q("The all-day efficiency of a distribution transformer mainly depends on",
  "The load and its duration over the day", "The copper loss only", "The core loss only", "The reactive power delivered",
  "All-day efficiency = (output kWh in 24 h)/(input kWh in 24 h), so it depends on ==the load cycle (load and how long it lasts)==.\n• Distribution transformers are energised all day, so they are designed with low core loss (maximum efficiency at lower load).")
Q("If K is the phase voltage ratio of a Δ–Δ transformer bank, its line-to-line voltage ratio is",
  "K", "√3/K", "√3 K", "√K",
  "In delta, line voltage = phase voltage on both sides, so the line ratio = ==K==.\n• Y–Δ: √3K; Δ–Y: K/√3; Y–Y: K.\n• Δ–Δ banks can run in open delta (V–V) at 57.7 % of the rating.")
Q("Slip rings of three-phase (slip-ring) induction motors are usually made of",
  "Phosphor bronze", "Carbon", "Aluminium", "Silver",
  "Slip rings are made of ==phosphor bronze== (or brass) — hard and wear-resistant; the brushes are carbon/graphite.\n• Slip rings let external resistance be added to the rotor for high starting torque.")
Q("If R_{2} is the rotor resistance per phase, I_{2} the rotor current per phase and s the slip of a 3-phase induction motor, the power input to the rotor (air-gap power) is",
  "3I_{2}^{2}R_{2}/s", "3I_{2}^{2}R_{2}", "3I_{2}^{2}R_{2}(1 − s)/s", "3I_{2}^{2}R_{2}(s − 1)/s",
  "P_{ag} : P_{cu2} : P_{mech} = 1 : s : (1 − s). Rotor copper loss = 3I_{2}^{2}R_{2} = s P_{ag} → ==P_{ag} = 3I_{2}^{2}R_{2}/s==.\n• Gross mechanical power = 3I_{2}^{2}R_{2}(1 − s)/s.\n• Torque T = P_{ag}/ω_{s}.")
Q("The single-phase induction motor commonly used in ceiling fans is the",
  "Capacitor-start capacitor-run (permanent capacitor) motor", "Capacitor-start motor", "Split-phase motor", "Shaded-pole motor",
  "Ceiling fans use a ==capacitor-run (permanent split capacitor) motor== — quiet, good power factor, the capacitor stays in circuit.\n• Shaded-pole: table fans, hair dryers (very low starting torque).\n• Capacitor-start: compressors, pumps (high starting torque).")
Q("If the air gap of an induction motor is increased,",
  "The power factor is reduced", "The speed reduces", "The efficiency improves", "The breakdown torque increases",
  "A larger air gap needs more magnetising current (reluctance rises), so ==power factor falls==. The air gap is kept as small as mechanically possible.\n• Larger gap also raises the leakage reactance and reduces overload capacity.")
Q("A three-phase alternator is used to start and then run a three-phase induction motor on varying loads. The armature reactions experienced during starting and during running are respectively",
  "Demagnetising and cross-magnetising", "Magnetising and cross-magnetising", "Demagnetising in both cases", "Cross-magnetising in both cases",
  "At starting the motor draws a large current at very low lagging power factor → ==demagnetising== reaction. While running near normal power factor, the reaction is mainly ==cross-magnetising==.\n• Unity pf: cross-magnetising; zero pf lagging: demagnetising; zero pf leading: magnetising.")
Q("A three-phase alternator driven by a DC shunt motor is synchronised to the grid. How can the real power exchanged with the grid be changed?",
  "By adjusting the field of the prime mover (DC motor)", "By adjusting the field of the alternator",
  "By changing the phase sequence of the grid", "By changing the phase sequence of the alternator",
  "Real power depends on the mechanical input (torque/load angle δ). Changing the ==DC motor's field== changes its speed setting and so the power input. Changing the alternator's excitation only changes reactive power.\n• P = (EV/X_{s}) sin δ.")
Q("A synchronous motor on an infinite bus takes power at lagging power factor. If its excitation is increased,",
  "The power factor of the motor improves (rises towards unity)", "The terminal voltage increases",
  "The load angle increases", "The power factor of the motor decreases",
  "An under-excited motor draws lagging current. Raising excitation reduces the lagging reactive current, so ==power factor rises== towards unity (then becomes leading).\n• The load angle actually decreases (E rises for the same power).\n• V-curves: armature current vs field current.")
Q("When does a three-phase synchronous motor supply reactive power for compensation (power factor improvement)?",
  "When over-excited", "When under-excited", "At minimum stator current", "At unity power factor",
  "An ==over-excited== synchronous motor draws leading current, i.e. supplies lagging VAr → synchronous condenser.\n• Under-excited: absorbs VAr (lagging pf).")
Q("When a three-phase synchronous motor runs at synchronous speed, its damper winding produces",
  "No torque", "Damping torque", "Eddy-current torque", "Torque aiding the developed torque",
  "At synchronous speed there is no relative motion, so no current is induced in the damper bars → ==no torque==. It acts only during hunting and starting.\n• Dampers suppress hunting and allow induction-motor starting.")
Q("If the excitation of a synchronous generator connected to the grid fails, it behaves as",
  "An induction generator", "A synchronous motor", "A synchronous generator", "An induction motor",
  "The prime mover keeps driving it slightly above synchronous speed; currents induced in the damper winding/rotor make it run as an ==induction generator==, drawing reactive power from the grid.\n• Loss-of-excitation (field-failure) relays protect against this.")

# ============================================================ 6. Power Systems (Q101–120)
section("Power Systems")
Q("A 100 km long 3-phase transmission line is loaded at 132 kV. If the line loss is 9 MW and the load is 120 MVA, the per-phase resistance of the line is about",
  "10.9 Ω", "1.09 Ω", "32.7 Ω", "0.109 Ω",
  "I = S/(√3V) = 120 × 10^{6}/(√3 × 132 × 10^{3}) = 524.9 A.\nLoss = 3I^{2}R → R = 9 × 10^{6}/(3 × 524.9^{2}) = ==10.9 Ω== per phase.\n• Line loss ∝ 1/(V^{2}cos^{2}φ) for given power.")
Q("The surge impedance of a 3-phase, 220 kV transmission line is 400 Ω. Its surge impedance loading (SIL) is",
  "121 MW", "550 MW", "40 MW", "210 MW",
  "SIL = V_{L}^{2}/Z_{c} = 220^{2}/400 = 48 400/400 = ==121 MW==.\n• At SIL, Q generated by line capacitance = Q absorbed by inductance → flat voltage profile.\n• Z_{c} = √(L/C) ≈ 400 Ω (overhead), 40–60 Ω (cable).")
Q("A balanced delta-connected load consumes P watts from a balanced supply. If the same load is reconnected in star to the same supply, the power consumed is",
  "P/3", "P", "3P", "2P",
  "In star each impedance gets V_{L}/√3 instead of V_{L}, so power per phase falls by 3 → ==P/3==.\n• Star–delta starting reduces starting current and torque to 1/3.")
Q("The zero-sequence current of a generator during a line-to-ground fault is j1.5 p.u. The current through the neutral during the fault is",
  "j4.5 p.u.", "j1.5 p.u.", "j0.5 p.u.", "j3.0 p.u.",
  "For an LG fault I_{a1} = I_{a2} = I_{a0}, and the neutral current I_{n} = 3I_{a0} = 3 × j1.5 = ==j4.5 p.u.== (equal to the fault current).\n• I_{f} = 3E/(Z_{1} + Z_{2} + Z_{0} + 3Z_{f}).\n• Zero-sequence current needs a return (neutral/ground) path.")
Q("Above which voltage level are underground cable systems generally not preferred (overhead lines used instead)?",
  "66 kV", "440 V", "11 kV", "33 kV",
  "Above about ==66 kV== cables become very expensive (insulation, charging current, cooling), so overhead lines are preferred; cables are used only where unavoidable (cities, river crossings).\n• Belted cables: up to 11 kV; screened (H-type, SL): up to 66 kV; pressure (oil/gas-filled): above 66 kV.")
Q("A system has a connected load of 150 kW, a peak load of 100 kW, a base load of 30 kW and an average load of 60 kW. Its load factor is",
  "60 %", "40 %", "66.7 %", "30 %",
  "Load factor = average load/peak load = 60/100 = ==60 %==.\n• Demand factor = maximum demand/connected load = 100/150 = 66.7 %.\n• Higher load factor → lower cost per unit generated.")
Q("The self-inductance of a long cylindrical conductor due to its internal flux linkages is 0.05 mH/km. If the diameter of the conductor is tripled, the internal inductance becomes",
  "0.05 mH/km", "0.15 mH/km", "0.45 mH/km", "0.0167 mH/km",
  "Internal inductance = μ_{0}/(8π) H/m = 0.05 mH/km, ==independent of the radius== — so it stays 0.05 mH/km.\n• Total inductance per conductor: L = 2 × 10^{−7} ln(D/r′) H/m with r′ = 0.7788r (GMR).")
Q("Pulverised coal is",
  "Coal broken into fine particles", "Coal that is free from ash", "Coal that does not produce smoke", "Coal that burns for a long time",
  "==Pulverised coal== is coal ground to a fine powder and blown into the furnace with air — rapid, efficient, controllable combustion.\n• Used in large thermal stations; needs mills and coal handling plant.")
Q("Two conductors, each of radius r, are spaced D apart. The capacitance between them is proportional to",
  "1/ln(D/r)", "ln(D/r)", "1/ln(r/D)", "ln(r/D)",
  "C_{ab} = πε_{0}/ln(D/r) F/m → ==C ∝ 1/ln(D/r)==.\n• Capacitance to neutral = 2πε_{0}/ln(D/r) (twice C_{ab}).\n• Larger spacing → smaller capacitance; larger radius → larger capacitance.")
Q("Suspension-type insulators are preferred for voltages above",
  "33 kV", "11 kV", "66 kV", "132 kV",
  "Pin insulators become uneconomical beyond ==33 kV==; above that, suspension (disc) strings are used.\n• About one disc per 11 kV (approx.).\n• String efficiency = V/(n × V_{disc nearest conductor}); improved by guard ring.")
Q("Part of the key diagram of a substation is shown. In this diagram, P represents a(n)",
  "Isolator", "Relay", "Circuit breaker", "Double-pole double-throw switch",
  "Order from the bus: ==P = isolator== (off-load disconnect switch), Q = circuit breaker (×), R = current transformer, S = power transformer.\n• An isolator is opened only after the circuit breaker has opened (no load current).", fig="keydiag")
Q("The reflection coefficient for a voltage wave travelling on an overhead line (surge impedance R_{0}) terminated in R_{L} is",
  "(R_{L} − R_{0})/(R_{L} + R_{0})", "(R_{L} + R_{0})/(R_{L} − R_{0})", "(R_{L} + R_{0})/(R_{L}R_{0})", "R_{L}R_{0}/(R_{L} − R_{0})",
  "Voltage reflection coefficient ==Γ = (R_{L} − R_{0})/(R_{L} + R_{0})==.\n• Open end (R_{L} = ∞): Γ = +1 (voltage doubles); short circuit: Γ = −1.\n• Refraction (transmission) coefficient = 2R_{L}/(R_{L} + R_{0}).")
Q("Which factor does NOT significantly affect the magnitude of the fault current in a short-circuit study?",
  "The fault-clearing time", "The type of fault (LG, LL, LLG, 3-phase)", "The system impedance (source and line reactances)", "The pre-fault voltage at the fault point",
  "Fault current depends on fault type, pre-fault voltage and impedances. ==Clearing time decides how long the current flows (energy, I^{2}t), not its magnitude==.\n• Symmetrical 3-phase fault: I_{f} = V/Z_{1}.")
Q("A 3-phase, 11 kV feeder is protected by a circuit breaker. A fault on one phase gives a fault current of 11 kA. From the following standard ratings, the minimum interrupting rating that can safely clear the fault is",
  "12.5 kA", "10 kA", "8 kA", "6.3 kA",
  "The breaking capacity must be at least the fault current: the smallest listed rating ≥ 11 kA is ==12.5 kA== (standard series 6.3, 8, 10, 12.5, 16, 20, 25 … kA).\n• Making capacity ≈ 2.55 × breaking capacity (peak).")
Q("A solid-state relay is preferred over an electromechanical relay for controlling a sensitive load mainly because of its",
  "Faster switching speed", "Higher power-handling capacity", "Lower cost", "Better ability to withstand high voltages",
  "Solid-state relays have ==fast, bounce-free, silent switching== and long life (no moving contacts).\n• Drawbacks: on-state voltage drop and heat, leakage current in the off state, sensitivity to surges.\n• Numerical relays add self-monitoring and communication.")
Q("A 3-phase, 50 Hz distribution system has a line voltage of 33 kV. The phase voltage is",
  "33/√3 ≈ 19.05 kV", "33√3 kV", "33 kV", "16.5 kV",
  "Star: V_{ph} = V_{L}/√3 = 33/1.732 = ==19.05 kV==.\n• 11 kV → 6.35 kV; 415 V → 240 V.")
Q("A distribution system experiences a 10 % voltage sag at peak load. Which action is most effective in improving voltage regulation?",
  "Installing a voltage regulator close to the area experiencing the sag", "Increasing the conductor size throughout the system",
  "Reducing the overall system load by 10 %", "Installing distributed generation at a substation far from the load",
  "Local correction is most effective: ==a voltage regulator (or capacitor/DG) near the affected area== raises the voltage where it is low.\n• Other aids: on-load tap changers, shunt capacitors, boosters, STATCOM/DVR.")
Q("Compared with AC distribution, which challenge is more prominent in DC distribution?",
  "Safety aspects (arc interruption, protection)", "Power-factor correction", "Reactive power management", "Transformer losses",
  "A DC current has no natural zero, so ==interrupting faults and arcs is harder== → protection and safety are the main challenges.\n• DC has no reactive power, no skin effect, no power-factor problems.")
Q("A power-system study shows possible voltage instability under certain load conditions in a deregulated market. Which action is most effective in mitigating it?",
  "Installing additional reactive power compensation equipment", "Stricter environmental regulation of generators",
  "Encouraging long-term power-purchase agreements", "Increasing the capacity of existing transmission lines",
  "Voltage instability is caused by a shortage of reactive power, so ==reactive compensation== (shunt capacitors, SVC, STATCOM, synchronous condensers) is the direct remedy.\n• P–V (nose) curves show the voltage-collapse point.")
Q("A community introduces a smart grid with automated meter reading and dynamic pricing. How does this help energy conservation?",
  "It provides real-time data for targeted energy-efficiency programmes", "It creates a more complex and expensive infrastructure",
  "It reduces the reliability and stability of the grid", "It eliminates the need for physical maintenance of power lines",
  "Smart meters give ==real-time consumption data== and price signals, so consumers shift and reduce demand (demand response).\n• AMI = advanced metering infrastructure; time-of-day tariffs flatten the load curve.")

# ============================================================ 7. Electronics (Q121–140)
section("Electronics")
Q("A silicon NPN transistor in the active region has I_{C} = 2.5 mA and I_{B} = 20 μA. Its current gain β is about",
  "125", "50", "8", "0.008",
  "β = I_{C}/I_{B} = 2.5 mA/20 μA = ==125==.\n• α = β/(1 + β) = 0.992.\n• I_{E} = I_{B} + I_{C} = 2.52 mA.")
Q("A Zener diode maintains a constant output voltage in a regulator. How does it work differently from an ordinary PN-junction diode here?",
  "It operates in reverse bias at a controlled breakdown voltage", "It has a lower forward voltage drop",
  "It can carry much higher current", "Ordinary diodes can regulate voltage equally well",
  "A Zener is heavily doped and operates ==in reverse breakdown at a fixed V_{Z}==; the voltage stays nearly constant over a wide current range.\n• Zener breakdown (below ≈ 5 V, negative temperature coefficient); avalanche breakdown (above ≈ 6 V, positive).\n• Series resistor R_{s} = (V_{in} − V_{Z})/(I_{Z} + I_{L}).")
Q("The number of diodes used in a full-wave bridge rectifier is",
  "4", "2", "1", "3",
  "A bridge rectifier uses ==4 diodes==; two conduct in each half-cycle.\n• PIV per diode = V_{m} (centre-tap: 2V_{m}).\n• Efficiency 81.2 %, ripple factor 0.48 (full wave).")
Q("The transconductance g_{m} of a FET in its small-signal model depends on",
  "Both the drain current and the gate-to-source voltage", "The drain current only", "The gate-to-source voltage only", "Only on whether it is a JFET or a MOSFET",
  "JFET: g_{m} = g_{m0}(1 − V_{GS}/V_{P}) = (2/|V_{P}|)√(I_{DSS}I_{D}) → it depends on ==the operating point (I_{D} and V_{GS})==.\n• MOSFET: g_{m} = 2I_{D}/(V_{GS} − V_{T}).\n• r_{d} = 1/g_{d}; μ = g_{m}r_{d}.")
Q("In a common-emitter (CE) amplifier, the input signal is applied to the",
  "Base", "Collector", "Emitter", "Emitter and collector",
  "CE: input between ==base== and emitter, output between collector and emitter (180° phase shift).\n• CB: input at emitter; CC (emitter follower): input at base, output at emitter.")
Q("In a negative-feedback amplifier, if the open-loop gain falls by 20 %, the closed-loop gain will",
  "Decrease by less than 20 %", "Increase by 20 %", "Decrease by more than 20 %", "Remain exactly unchanged",
  "dA_{f}/A_{f} = (dA/A) × 1/(1 + Aβ) → the change is ==reduced by the factor (1 + Aβ)==, so it falls by much less than 20 %.\n• Negative feedback: stable gain, more bandwidth, less distortion and noise.")
Q("A voltage follower uses an op-amp with full negative feedback. This configuration gives",
  "Unity voltage gain (gain of 1)", "High voltage gain", "Low input impedance", "High output impedance",
  "Output tied to the inverting input: β = 1 → ==A_{f} = 1==. It is a buffer with very high input and very low output impedance.\n• Non-inverting amplifier gain = 1 + R_{f}/R_{1} (follower: R_{f} = 0 or R_{1} = ∞).")
Q("For the transistor amplifier shown, g_{m} = 20 mS and β = 100. The input resistance R_{in} seen from the base node is about",
  "3.33 kΩ", "5 kΩ", "10 kΩ", "2.5 kΩ",
  "r_{π} = β/g_{m} = 100/0.02 = 5 kΩ (R_{E} is bypassed by C_{E}).\nR_{in} = 20 k ∥ 20 k ∥ 5 k = 10 k ∥ 5 k = ==3.33 kΩ==.\n• g_{m} = I_{C}/V_{T}; here I_{C} = 0.02 × 26 mV = 0.52 mA.\n• Unbypassed R_{E} would raise the input resistance to r_{π} + (β + 1)R_{E}.", fig="ce_amp")
Q("For the circuit shown, with an ideal op-amp, the output voltage V_{out} in terms of V_{1}, V_{2} and V_{3} is",
  "3V_{1} + 2V_{2} − 4V_{3}", "2V_{1} + 3V_{2} − 4V_{3}", "0.6V_{1} + 0.4V_{2} − 4V_{3}", "2.4V_{1} + 1.6V_{2} − V_{3}",
  "Non-inverting input (Millman): V_{+} = (V_{1}/2 + V_{2}/3)/(1/2 + 1/3) = 0.6V_{1} + 0.4V_{2}.\nSuperposition: V_{out} = (1 + 4/1)V_{+} − (4/1)V_{3} = 5(0.6V_{1} + 0.4V_{2}) − 4V_{3} = ==3V_{1} + 2V_{2} − 4V_{3}==.\n• Inverting gain −R_{f}/R_{in}; non-inverting gain 1 + R_{f}/R_{in}.", fig="opamp3")
Q("In the circuit shown, the op-amp is ideal. If V_{1} = 30 mV and V_{2} = 90 mV, the output voltage V_{out} is",
  "300 mV", "450 mV", "600 mV", "60 mV",
  "Matched difference amplifier: V_{out} = (R_{f}/R_{1})(V_{2} − V_{1}) = (100/20)(90 − 30) mV = ==300 mV==.\n• V_{+} = V_{2} × 100/120; output = V_{+}(1 + 5) − 5V_{1}.\n• CMRR is ideal only when the resistor ratios match.", fig="diffamp")
Q("Express F = B(A + B + C) in canonical product-of-sums (POS) form. (′ denotes complement)",
  "(A + B + C)(A + B + C′)(A′ + B + C)(A′ + B + C′)", "(A + B′ + C)(A + B′ + C′)(A′ + B′ + C)(A′ + B′ + C′)",
  "(A + B + C)(A + B′ + C)(A′ + B + C)(A′ + B′ + C)", "(A + B + C)(A′ + B + C′)(A + B′ + C)(A′ + B′ + C′)",
  "Absorption: B(A + B + C) = B. F = 0 whenever B = 0 → minterms 0, 1, 4, 5 are the zeros.\nMaxterms (variable = 0 → uncomplemented): M0 = (A + B + C), M1 = (A + B + C′), M4 = (A′ + B + C), M5 = (A′ + B + C′).\n==F = ΠM(0, 1, 4, 5)==.\n• SOP uses the 1s (minterms); POS uses the 0s (maxterms).")
Q("The Boolean expression A′B + AC + BC simplifies to",
  "A′B + AC", "A′B + AC + B", "A′B + BC", "AC + BC",
  "Consensus theorem: XY + X′Z + YZ = XY + X′Z. Here X = A, Y = C, Z = B: the term BC is redundant → ==A′B + AC==.\n• Check: BC = BC(A + A′) = ABC + A′BC, both already covered by AC and A′B.")
Q("The minimal output expression for the Karnaugh map shown is",
  "A + C", "A + B", "A′ + C", "A + C′",
  "Row A = 1 is all 1s → group of four = A.\nColumns BC = 01 and 11 (C = 1) are all 1s → group of four = C.\n==F = A + C==. The only 0s are at A = 0, C = 0 (m0 and m2), which matches.\n• Groups of 4 remove two variables; always use the largest groups.", fig="kmap")
Q("The output f of the 4 : 1 multiplexer shown (S_{1} = x is the MSB) is",
  "x′y + xy′ (= x ⊕ y)", "x + y", "xy", "xy + x′y′",
  "Inputs: I_{0} = 0, I_{1} = 1, I_{2} = 1, I_{3} = 0.\nf = x′y′·0 + x′y·1 + xy′·1 + xy·0 = ==x′y + xy′ = x ⊕ y== (XOR).\n• A 4:1 MUX realises any 2-variable function by tying its data inputs to 0/1.", fig="mux")
Q("The expression (A′B + AB′ + BC′)(A′B′ + A′B + BC′) simplifies to",
  "A′B + BC′", "A′BC′ + ABC", "AB′ + BC′", "A′B′C′ + ABC′",
  "Second bracket: A′B′ + A′B = A′, so it is A′ + BC′.\nProduct: (A′B + AB′ + BC′)(A′ + BC′) = A′B + 0 + A′BC′ + A′BC′ + AB′BC′(=0) + BC′ = A′B + BC′.\nTruth table check: true for 010, 011, 110 → ==A′B + BC′==.\n• X·X = X; X·X′ = 0; X + XY = X.")
QF("Which logic family uses field-effect transistors?",
   ["TTL", "CMOS", "Both TTL and CMOS", "Neither TTL nor CMOS"], 1,
   "==CMOS== uses complementary p-channel and n-channel MOSFETs. TTL and ECL use bipolar transistors.\n• CMOS: lowest power, high fan-out, high noise margin; ECL: fastest (non-saturated).")
Q("The logic levels of a gate circuit are 1 = +5 V and 0 = 0 V. What type of logic is this?",
  "Voltage mode, positive logic", "Current mode, positive logic", "Current mode, negative logic", "Voltage mode, negative logic",
  "Levels are voltages, and the higher voltage represents 1 → ==voltage-mode positive logic==.\n• Negative logic: higher level = 0 (a positive-logic AND becomes a negative-logic OR).")
Q("The components of the configurable logic blocks (CLBs) of an FPGA are",
  "Flip-flops and look-up tables (LUTs)", "PLDs and RAM", "Logic gates and PLAs", "Multiplexers and ALUs only",
  "Each CLB contains ==LUTs (to implement any small Boolean function) and flip-flops (registers)==, plus carry logic and multiplexers.\n• FPGA = CLBs + programmable interconnect + I/O blocks; CPLD = PAL-like macrocells.")
Q("Whatever the input waveform, the output of a Schmitt trigger is",
  "Rectangular (square)", "Sinusoidal", "Trapezoidal", "Triangular",
  "A Schmitt trigger switches between ±V_{sat} at two threshold levels, so its output is ==rectangular==.\n• Hysteresis = UTP − LTP; removes noise-induced multiple switching.")
Q("The circuit represented in the figure is a(n)",
  "Voltage follower", "Adder", "Clamper", "Non-inverting amplifier with gain 2",
  "The input goes to the non-inverting terminal (B) and the output is connected directly to the inverting terminal (A) → ==voltage follower (buffer)==, gain = 1.\n• Used for impedance isolation between stages.", fig="follower")

# ============================================================ 8. Power Electronics & Drives (Q141–160)
section("Power Electronics & Drives")
Q("The reverse recovery charge Q_{R} of a power diode with reverse recovery time t_{rr} and peak reverse current I_{RM} is (triangular approximation)",
  "½ I_{RM} t_{rr}", "I_{RM} t_{rr}", "4 I_{RM} t_{rr}", "I_{RM}^{2} t_{rr}",
  "Q_{R} = area of the (triangular) reverse-recovery current = ==½ I_{RM} t_{rr}==.\n• I_{RM} ≈ √(2Q_{R} di/dt); softness factor S = t_{b}/t_{a}.\n• Fast-recovery diodes have small t_{rr} (choppers, inverters).")
Q("Match the power devices (i) IGBT, (ii) MOSFET, (iii) GTO and (iv) SCR with the symbols (A)–(D) shown.",
  "(i)-(C), (ii)-(D), (iii)-(A), (iv)-(B)", "(i)-(A), (ii)-(B), (iii)-(D), (iv)-(C)", "(i)-(D), (ii)-(C), (iii)-(B), (iv)-(A)", "(i)-(A), (ii)-(C), (iii)-(D), (iv)-(B)",
  "(A) thyristor with a barred gate → GTO; (B) diode with a gate → SCR; (C) transistor with an insulated gate (C, E terminals) → IGBT; (D) G, D, S with a body arrow → MOSFET.\n==(i)-(C), (ii)-(D), (iii)-(A), (iv)-(B)==.\n• GTO can be turned off by a negative gate current; SCR cannot.\n• IGBT = MOSFET input + BJT output (voltage-controlled).", fig="devices")
Q("The hard-drive (strong turn-on) condition of a power BJT in terms of base current is described by the",
  "Overdrive factor", "Reverse-bias safe operating area", "Unsafe operating area", "Current gain",
  "Overdrive factor ODF = I_{B}/I_{BS} (actual base current/base current just needed for saturation). ==ODF > 1== drives the BJT hard into saturation, lowering V_{CE(sat)}.\n• Forced β = I_{CS}/I_{B} < β.")
QF("The pulse number of a phase-controlled rectifier is defined as the",
   ["Number of distinct gate pulses supplied per input cycle", "Number of pulsations (ripples) in the DC output per input cycle",
    "Both (a) and (b)", "Neither (a) nor (b)"], 2,
   "Pulse number = number of output voltage pulses per input cycle, which also equals the number of distinct firing pulses → ==both==.\n• 1-phase full converter: 2-pulse; 3-phase full converter: 6-pulse.\n• Higher pulse number → lower ripple, higher ripple frequency.")
Q("A single-phase full converter fed from 230 V, 50 Hz gives 180 V at no load. With a constant load current of 12 A, the overlap angle due to source inductance is 5°. The source inductance is about",
  "2.0 mH", "4.0 mH", "1.0 mH", "2.0 H",
  "V_{m} = 230√2 = 325.3 V; V_{do} = 2V_{m}/π = 207.1 V. cos α = 180/207.1 = 0.869 → α = 29.6°.\nOverlap (current reverses from +I_{d} to −I_{d}): cos α − cos(α + μ) = 2ωL_{s}I_{d}/V_{m}.\ncos 29.6° − cos 34.6° = 0.869 − 0.823 = 0.0463.\nL_{s} = 0.0463 × 325.3/(2 × 314.16 × 12) = ==2.0 mH==.\nNote: the source key used I_{d} instead of 2I_{d} (giving twice the value); in a single-phase bridge the source current changes by 2I_{d} during overlap.\n• Voltage drop due to overlap ΔV = 2ωL_{s}I_{d}/π.")
Q("The average output voltage of a three-phase full converter at firing angle α, with continuous load current, fed from a source of peak line voltage V_{ml}, is",
  "(3V_{ml}/π) cos α", "(2V_{ml}/π) cos α", "(3V_{ml}/π)(1 + cos α)", "(3V_{ml}/2π)(1 + cos α)",
  "Six-pulse converter: ==V_{o} = (3V_{ml}/π) cos α== = 1.35 V_{L} cos α.\n• Inverting mode for α > 90°.\n• 3-phase semiconverter: (3V_{ml}/2π)(1 + cos α).")
Q("A buck converter has an input of 24 V and an average output of 12 V. The switching frequency is 20 kHz and the inductor peak-to-peak ripple current is 1.5 A. The required filter inductance is",
  "200 μH", "100 μH", "400 μH", "200 mH",
  "D = V_{o}/V_{s} = 0.5. ΔI = (V_{s} − V_{o})D/(fL) → L = (24 − 12) × 0.5/(20 000 × 1.5) = ==200 μH==.\n• For a 30 mV output ripple: C = ΔI/(8fΔV) = 1.5/(8 × 20 000 × 0.03) = 312.5 μF.\nNote: the source key value (66.67 μH) does not satisfy this formula; the answer here is worked from first principles.\n• Ripple current is largest at D = 0.5.")
Q("A single-phase full-bridge inverter using sinusoidal PWM (modulation index ≤ 1) must give a 230 V (RMS) fundamental output to a resistive load. The minimum DC input voltage required is about",
  "325 V", "230 V", "163 V", "460 V",
  "With sine PWM (linear range) the peak of the fundamental = m_{a}V_{dc} ≤ V_{dc}. So V_{dc} ≥ 230√2 = ==325 V==.\nNote: the source question did not state the inverter type, which makes its answer ambiguous; it has been specified here.\n• Square-wave full bridge: V_{1,rms} = 0.9V_{dc}; half bridge gives half of a full bridge.")
Q("A buck converter steps 12 V DC down to 5 V. If its duty cycle is increased, the output voltage and the inductor ripple current will",
  "Output voltage increases; ripple current increases", "Output voltage increases; ripple current decreases",
  "Output voltage decreases; ripple current increases", "Output voltage decreases; ripple current decreases",
  "V_{o} = DV_{s} rises with D. Ripple ΔI = V_{s}D(1 − D)/(fL) rises as D goes from 0.42 towards 0.5 → ==both increase== (ripple peaks at D = 0.5).\n• Here D = 5/12 = 0.42.")
Q("A DC–DC converter must step a 12 V battery down to supply a 3.3 V microcontroller. The most suitable topology is",
  "Buck converter", "Boost converter", "Buck–boost converter", "It depends only on the microcontroller model",
  "Step-down → ==buck== (V_{o} = DV_{s}, D = 3.3/12 = 0.275), high efficiency.\n• Boost: V_{s}/(1 − D); buck–boost: −DV_{s}/(1 − D) (inverted).")
Q("A single-phase full-wave bridge rectifier with a resistive load has a peak voltage of 200 V. The RMS voltage across the load is",
  "141.4 V", "127.3 V", "200 V", "100 V",
  "Full-wave output has the same RMS as the sine wave: V_{rms} = V_{m}/√2 = 200/√2 = ==141.4 V==.\n• Average = 2V_{m}/π = 127.3 V; form factor 1.11.\n• Half-wave: V_{rms} = V_{m}/2.")
Q("A solar panel produces a variable DC voltage (higher than 12 V). Which circuit can convert it to a regulated 12 V DC suitable for charging a battery efficiently?",
  "A buck converter", "A voltage divider", "A Zener diode regulator", "A passive filter",
  "A ==buck converter== with feedback (duty-cycle control) regulates the output efficiently (> 90 %). Dividers and Zener regulators waste power and cannot handle charging currents.\n• Charge controllers also implement MPPT.")
Q("An AC motor requires simple variable speed control. Which basic power-electronic method can achieve this?",
  "A TRIAC for phase-angle control of the supply voltage", "A variable resistor in series with the motor",
  "Connecting the motor directly to a DC source", "A passive filter to control the motor speed",
  "==TRIAC phase control== varies the RMS voltage (fan regulators, universal motors).\n• Induction motors: V/f control with inverters for wide speed range.")
Q("A UPS uses pulse-width modulation (PWM) in its inverter stage. The main benefit of PWM here is to",
  "Regulate the output voltage (and shape it close to a sine wave) by adjusting the pulse widths", "Completely isolate input and output power",
  "Limit inrush current drawn from the battery", "Synchronise the output with the grid",
  "PWM controls the ==output voltage magnitude (by pulse width) and reduces low-order harmonics==, so a small filter gives a near-sinusoidal output.\n• Sine PWM: V_{1} ∝ modulation index m_{a}.")
Q("An AC voltage controller (integral-cycle control) feeds a 20 Ω resistive load from 230 V, 50 Hz. The thyristors are ON for 40 cycles and OFF for 60 cycles. The average current of each thyristor is about",
  "2.07 A", "4.14 A", "5.18 A", "7.27 A",
  "Duty k = 40/100 = 0.4. I_{m} = 230√2/20 = 16.26 A.\nEach thyristor conducts half-cycles only when ON: I_{T,avg} = k I_{m}/π = 0.4 × 16.26/3.1416 = ==2.07 A==.\n• Load RMS current = (V/R)√k = 11.5 × 0.632 = 7.27 A.\n• Thyristor RMS current = k^{1/2} I_{m}/2.")
Q("A step-down DC chopper with an input of 200 V feeds a resistive load. When the chopper is ON its voltage drop is 2 V; the chopping frequency is 5 kHz. The efficiency of the chopper is",
  "99 %", "98 %", "99.5 %", "90 %",
  "P_{out} = D(V_{s} − V_{ch})^{2}/R; P_{in} = DV_{s}(V_{s} − V_{ch})/R.\nη = (V_{s} − V_{ch})/V_{s} = 198/200 = ==99 %== (independent of duty ratio, load and frequency).")
Q("A three-phase voltage source inverter in 180° conduction mode feeds a balanced star-connected resistive load from V_{dc}. The peak of the fundamental component of the phase voltage is",
  "2V_{dc}/π", "V_{dc}/π", "3V_{dc}/π", "4V_{dc}/π",
  "Phase voltage is a six-step wave (levels V_{dc}/3, 2V_{dc}/3). Its fundamental peak = ==2V_{dc}/π== (≈ 0.637V_{dc}).\n• Line voltage fundamental peak = 2√3V_{dc}/π.\n• 120° mode: phase voltage fundamental peak = √3V_{dc}/π.")
Q("Which method of speed control is NOT possible in a three-phase squirrel-cage induction motor drive?",
  "Rotor emf injection (slip-power recovery)", "Stator voltage control", "V/f control", "Pole changing",
  "A squirrel-cage rotor is short-circuited with no slip rings, so ==rotor resistance control or rotor emf injection is impossible== — these need a slip-ring motor.\n• Static Kramer/Scherbius drives inject rotor emf (slip-ring motors).")
Q("Besides constant-speed operation, synchronous motor drives offer which advantage?",
  "High (adjustable, even leading) power factor", "Lower cost", "Better starting torque", "Simpler control",
  "By adjusting excitation, a synchronous motor can run at ==unity or leading power factor==.\n• Synchronous motors are not self-starting (need damper winding or VFD).")
Q("In which application must the drive have high acceleration (and frequent starting/stopping)?",
  "Lifts and hoists", "Oil expellers", "Flour mills", "Centrifugal pumps",
  "==Lifts and hoists== start and stop frequently and need high accelerating torque.\n• Pumps and fans: load torque ∝ speed^{2}.\n• Traction uses DC series or induction motors with high starting torque.")

# ============================================================ 9. Microprocessors (Q161–170)
section("Microprocessors")
Q("The 8085 has a 16-bit address bus and an 8-bit I/O address. The maximum memory it can address directly and the number of I/O ports it can address (I/O-mapped) are",
  "64 KB and 256", "1 MB and 256", "64 KB and 65 536", "16 KB and 256",
  "16 address lines → 2^{16} = 65 536 bytes = ==64 KB==. IN/OUT use an 8-bit port address → ==256 input and 256 output ports== (the 8-bit address appears on both A_{15}–A_{8} and AD_{7}–AD_{0}).\nNote: the source question was garbled; it has been rewritten to test the same addressing idea.\n• AD_{7}–AD_{0} is multiplexed (address/data), separated using ALE.")
Q("The 8086 overlaps instruction fetch (BIU) and execution (EU). If fetching an instruction takes 4 clock cycles and executing it takes 6, what is the minimum number of clock cycles for three consecutive instructions with no stalls?",
  "22 cycles", "30 cycles", "18 cycles", "24 cycles",
  "The first fetch takes 4 cycles; after that each fetch overlaps the previous execution (6 ≥ 4).\nTotal = 4 + 3 × 6 = ==22 cycles== (without overlap: 3 × 10 = 30).\nNote: the source key for the two-instruction version (13 cycles) ignored the second execution; the question has been re-worked with correct pipelining.\n• 8086 has a 6-byte instruction queue (8088: 4 bytes).")
Q("The 8051 uses a single 8-bit accumulator (A) for most arithmetic and logical operations. Compared with a general-purpose register-file design, this choice",
  "Simplifies instruction design but may limit flexibility", "Increases register count, adding complexity",
  "Offers no performance difference at all", "Always reduces clock cycles for every operation",
  "Accumulator-based architecture keeps instructions short and simple, but ==every operation must pass through A==, adding extra moves (less flexible).\nNote: the source said '16-bit accumulator'; the 8051 accumulator is 8-bit (DPTR is the 16-bit register).\n• 8051 has 4 register banks of R0–R7.")
Q("During a subroutine CALL in the 8085, what happens to the program counter (PC)?",
  "It is loaded with the subroutine's starting address (the return address is pushed on the stack)", "It remains unchanged",
  "It is incremented to point to the next instruction only", "It is loaded with the return address taken from the stack",
  "CALL pushes the return address (address of the next instruction) onto the stack and ==loads PC with the subroutine address==; RET pops the return address back into PC.\nNote: the source key chose 'loaded with the return address' — that happens at RET, not at CALL.\n• CALL takes 18 T-states; SP decreases by 2.")
Q("In x86 processors running in protected mode (80286 onwards), if a program tries to access memory outside its segment limit, what happens?",
  "An exception (interrupt) is generated, signalling a protection violation", "The instruction executes normally",
  "The data at that location is silently corrupted", "The processor resets immediately",
  "The segment-limit check raises a ==general protection fault (exception 13)==, handled by the OS.\nNote: the basic 8086 (real mode) has no memory protection; the question has been specified for protected mode.\n• 8086 segments are 64 KB, with no limit checking.")
Q("In the 8085 instructions MOV A, B and MVI B, 10H, the addressing modes are respectively",
  "Register and immediate", "Direct and immediate", "Register and direct", "Indirect and register",
  "MOV A, B copies register to register → ==register addressing==. MVI B, 10H loads the data given in the instruction → ==immediate addressing==.\n• Direct: LDA 2050H; register indirect: MOV A, M; implied: CMA.")
Q("An 8086 instruction takes 8 clock cycles in total to fetch and execute. With a 5 MHz clock, the time taken is",
  "1.6 μs", "0.625 μs", "40 μs", "1.25 μs",
  "T = 1/5 MHz = 0.2 μs per cycle → 8 × 0.2 = ==1.6 μs==.\n• 8086 standard clock: 5, 8 or 10 MHz (from 8284 clock generator).")
Q("The 8051 instruction used to convert the binary sum of two BCD numbers (in A) into BCD form is",
  "DA A", "DAA", "ADDC A, R0", "SETB C",
  "8051: ==DA A== (decimal adjust accumulator after ADD/ADDC).\nNote: DAA is the 8085/8086 mnemonic; the key printed with the source paper chose 'DAA', but for the 8051 the instruction is DA A.\n• It adds 06H/60H when a nibble exceeds 9 or a carry/auxiliary carry occurs.")
Q("In the 8086, the extra segment (ES) is",
  "An additional data segment used by string instructions (as the destination)", "A combination of the code and stack segments",
  "The segment containing a program's instructions", "The segment used only for the stack",
  "ES is an ==additional data segment==; string instructions use ES:DI as the destination (DS:SI is the source).\n• CS:IP → code; SS:SP → stack; DS → data.\n• Physical address = segment × 16 + offset.")
Q("In the 8086, an inter-segment jump is a",
  "Far jump", "Short jump", "Near jump", "Conditional jump only",
  "Inter-segment = to another code segment → ==far jump== (both CS and IP change).\n• Near jump: intra-segment (IP only, ±32 KB); short jump: −128 to +127 bytes.")

# ============================================================ 10. DSP & Communication (Q171–180)
section("DSP & Communication")
Q("An efficient algorithm for computing the N-point DFT of an N-point sequence is the",
  "Radix-2 FFT", "IDFT", "DTFT", "Convolution sum",
  "The ==FFT== reduces complex multiplications from N^{2} to (N/2) log_{2}N.\n• N = 1024: 1 048 576 → 5120 multiplications.\n• Radix-2 needs N = 2^{m}; DIT and DIF are the two forms.")
QF("The condition(s) for circular convolution of two sequences is (are)",
   ["One of the sequences should be periodic", "Both the sequences must consist of the same number of samples",
    "Either (a) or (b)", "Both (a) and (b)"], 3,
   "N-point circular convolution treats both sequences as periodic with period N, and both must have N samples (pad with zeros if needed) → ==both==.\n• Linear convolution length = L + M − 1; circular convolution equals linear when N ≥ L + M − 1.")
QF("Zero padding",
   ["Adds dummy (zero) samples", "Increases the number of samples", "Both (a) and (b)", "None of the above"], 2,
   "Zero padding ==appends zeros, increasing the sequence length== → the DFT samples the spectrum more finely (it does not add new information or improve true resolution).")
Q("Identify the basic continuous-time signal shown in the figure.",
  "Unit sinc function", "Unit parabolic function", "Unit signum function", "Sinusoidal signal",
  "Peak of 1 at t = 0, zeros at t = ±1, ±2, … and decaying ripples → ==sinc(t) = sin(πt)/(πt)==.\n• The Fourier transform of a rectangular pulse is a sinc; the ideal low-pass filter has a sinc impulse response.", fig="sinc")
Q("In a TDM receiver, the different channels are separated by",
  "Use of AND gates (time-synchronised gating)", "Integration", "Differentiation", "Use of OR gates",
  "Each channel is picked out by gating the received stream with a synchronised timing pulse — ==AND gates==.\n• FDM channels are separated by band-pass filters.")
Q("The quantisation noise in PCM depends on",
  "Both the number of quantisation levels and the step size", "The number of quantisation levels only",
  "The step size only", "The sampling rate",
  "Quantisation noise power = Δ^{2}/12, and Δ = (range)/L → it depends on ==step size and number of levels==.\n• SNR ≈ 1.76 + 6.02n dB (each extra bit adds ≈ 6 dB).")
Q("In delta modulation, slope overload distortion can be reduced by",
  "Increasing the step size", "Decreasing the step size", "Keeping the step size constant", "Making the step size zero",
  "Slope overload occurs when the signal slope exceeds Δ f_{s}. ==Increasing Δ (or f_{s})== lets the staircase follow faster changes. Too large a step increases granular noise.\n• Adaptive DM varies Δ to balance both.")
Q("The Address Resolution Protocol (ARP) is used for",
  "Finding the MAC address that corresponds to an IP address", "Finding the IP address from DNS",
  "Finding the IP address of the default gateway", "Finding the IP address that corresponds to a MAC address",
  "ARP maps a known ==IP address → MAC (hardware) address== on a local network.\n• RARP does the reverse (MAC → IP); DNS maps names → IP addresses.")
Q("The protocol data unit (PDU) of the application layer in the Internet protocol stack is the",
  "Message", "Segment", "Datagram", "Frame",
  "Application layer → ==message==; transport → segment (TCP)/datagram (UDP); network → packet/datagram; data link → frame; physical → bits.")
Q("Which of the following is NOT a client–server application?",
  "Ping", "Internet chat", "Web browsing", "E-mail",
  "==Ping== is a network utility using ICMP echo request/reply between hosts, not a client–server application service.\n• Web (HTTP), e-mail (SMTP/POP/IMAP) and chat use client–server models.")

# ============================================================ 11. Renewable Energy & EV (Q181–200)
section("Renewable Energy & EV")
Q("The actual output of a plant over a given period divided by the maximum possible output (at rated capacity) over that period is the",
  "Capacity factor", "Utilisation factor", "All-time efficiency", "Diversity factor",
  "==Capacity (plant) factor== = actual energy/(rated capacity × time).\n• Utilisation factor = maximum demand/rated capacity.\n• Typical: solar PV 18–22 %, wind 25–35 %, coal 60–80 %.")
Q("India's national target (announced in 2021 under the Panchamrit commitments) for installed non-fossil-fuel electricity capacity by 2030 is",
  "500 GW", "175 GW", "100 GW", "1000 GW",
  "India aims for ==500 GW of non-fossil capacity by 2030== and net-zero emissions by 2070.\nNote: the source question asked for the current installed RE capacity, a figure that changes every month; it has been replaced with the fixed national target.\n• Earlier target: 175 GW renewables by 2022 (100 GW solar, 60 GW wind).")
Q("'One sun' means solar radiation with a power density of",
  "1 kW/m^{2}", "1 W/m^{2}", "1 kW/km^{2}", "1 MW/m^{2}",
  "One sun = ==1000 W/m^{2}== — the standard test condition (STC) irradiance, with 25 °C cell temperature and AM 1.5.\n• Solar constant (outside the atmosphere) ≈ 1367 W/m^{2}.")
Q("The measurement and mapping of solar energy resources over the earth is done using a",
  "Pyranometer", "Anemometer", "Tide gauge", "Hygrometer",
  "A ==pyranometer== measures global (total) solar radiation on a horizontal surface; a pyrheliometer measures direct beam radiation.\n• Anemometer: wind speed; sunshine recorder: sunshine hours.")
Q("Larger autonomy (more days of storage) in a standalone solar energy system results in",
  "A lower average daily depth of discharge (DoD)", "A higher average daily depth of discharge", "No change in average daily DoD", "A smaller battery bank",
  "More autonomy means a bigger battery bank for the same daily load, so each day uses a smaller fraction → ==lower daily DoD== (longer battery life).\n• Battery capacity = (daily load × days of autonomy)/(DoD × system voltage × efficiency).")
Q("The principle of moving the operating point of a solar PV system in the direction in which power increases is called",
  "Hill climbing", "Maximum power transfer", "Maximum energy harvest", "Valley falling",
  "==Hill climbing== (perturb and observe): perturb the voltage; if power rises keep going, otherwise reverse.\n• Incremental conductance: at MPP dP/dV = 0, i.e. dI/dV = −I/V.")
Q("A standalone solar system uses a boost converter for MPPT. How does the boost converter help achieve maximum power?",
  "It steps up the panel voltage so that the panel can operate close to its MPP voltage while matching the battery", "It reduces the panel voltage to match the battery voltage",
  "It converts DC power from the panel into AC power", "It stores the excess solar energy",
  "By adjusting its duty ratio, the converter changes the effective load seen by the panel (R_{in} = (1 − D)^{2}R_{L}), so the panel ==operates at its MPP voltage== while the output matches the higher battery/DC-bus voltage.\n• Buck converters are used when the panel MPP voltage is above the battery voltage.")
Q("Battery degradation in electric vehicles is mainly caused by",
  "Both high charge and high discharge currents", "High discharge currents only", "High charge currents only", "Depth of discharge only",
  "High currents in ==both directions== heat the cells and stress the electrodes (lithium plating while charging, mechanical stress while discharging).\n• Other factors: high temperature, deep DoD, high state of charge for long periods.")
Q("A vehicle-to-grid (V2G) system allows",
  "Two-way power flow between the EV and the grid", "Only one-way charging of the EV from the grid",
  "Faster charging of the EV than standard charging", "Wireless charging of the EV",
  "V2G uses a ==bidirectional charger== so the EV can also feed energy back to the grid (peak support, frequency regulation).\n• G2V: grid charges vehicle; V2H: vehicle supplies a home.")
Q("An electric vehicle with a 75 kWh battery uses 30 kWh on a trip. If the charging efficiency is 80 %, the energy that must be drawn from the grid to recharge the battery is",
  "37.5 kWh", "24 kWh", "30 kWh", "45 kWh",
  "Grid energy = energy to restore/efficiency = 30/0.8 = ==37.5 kWh==.\nTrap: multiplying (30 × 0.8 = 24 kWh) is wrong; losses make the grid energy larger.\n• Battery capacity (75 kWh) does not enter the calculation.")
Q("A lithium-ion battery pack must deliver a peak power of 18 kW at a nominal voltage of 96 V. The minimum current rating required for the battery management system is",
  "187.5 A", "375 A", "93.75 A", "1728 A",
  "I = P/V = 18 000/96 = ==187.5 A==.\n• BMS functions: cell balancing, SoC/SoH estimation, over-current, over/under-voltage and thermal protection.")
Q("A 20 F supercapacitor is charged to 16 V. The energy stored is",
  "2560 J", "320 J", "5120 J", "2.56 Wh",
  "W = ½CV^{2} = 0.5 × 20 × 16^{2} = ==2560 J== (≈ 0.71 Wh).\n• Supercapacitors: very high capacitance, low voltage per cell (≈ 2.7 V), so cells are stacked in series.")
Q("Compared with batteries, supercapacitors in electric vehicles offer",
  "Lower energy density but higher power density", "Higher energy density but lower power density",
  "Similar energy and power densities", "No use in EVs because of safety concerns",
  "Supercapacitors deliver bursts of power quickly (regenerative braking, acceleration) → ==high power density, low energy density==, very long cycle life.\n• Batteries: high energy density, lower power density.")
Q("Which of the following fuel cells is suitable for low-temperature operation?",
  "Hydrogen (proton exchange membrane) fuel cell", "Lithium-ion cell", "Molten carbonate fuel cell", "Solid oxide fuel cell",
  "The ==hydrogen PEM fuel cell== operates at about 60–80 °C — ideal for vehicles.\n• Molten carbonate ≈ 650 °C; solid oxide ≈ 800–1000 °C (high temperature).\n• Li-ion is a battery, not a fuel cell.")
Q("Which machine is most suitable for a variable-speed wind turbine?",
  "Doubly fed induction machine (DFIG)", "DC shunt machine", "Squirrel-cage induction machine (directly connected)", "DC series machine",
  "A ==DFIG== allows about ±30 % speed variation with a converter rated only for slip power (~30 %).\n• PMSG with a full-rated converter is the other common choice.\n• A directly connected squirrel-cage generator is (nearly) fixed-speed.")
Q("The cut-in and cut-out wind speeds of a typical wind turbine are about",
  "3 m/s and 25 m/s respectively", "3 m/s and 12 m/s respectively", "Both less than 10 m/s", "10 m/s and 35 m/s respectively",
  "Cut-in ≈ ==3–4 m/s==; rated ≈ 12–14 m/s; cut-out ≈ ==25 m/s== (shut down for safety).\n• Wind power P = ½ρAv^{3}C_{p}; Betz limit C_{p,max} = 0.593.")
Q("In a DFIG wind energy system, the rotor-side converter operates as a ________ when the wind (rotor) speed is above synchronous speed.",
  "Rectifier", "Inverter", "Neither rectifier nor inverter", "Disconnected converter",
  "Above synchronous speed (negative slip) slip power flows out of the rotor, so the rotor-side converter ==rectifies== it and the grid-side converter inverts it to the grid.\n• Sub-synchronous: rotor-side converter acts as an inverter (feeds power into the rotor).")
Q("Which of the following is true for a supercapacitor?",
  "Its capacitance is very high but its voltage rating is low", "Its capacitance is high and its voltage rating is also high",
  "Its capacitance and voltage rating are equal to those of a normal capacitor", "Both its capacitance and voltage rating are low",
  "Supercapacitors (EDLC) have ==huge capacitance (farads to thousands of farads) but low cell voltage (≈ 2.5–2.7 V)==.\n• Energy density ≈ 5–10 Wh/kg; power density very high.")
Q("Which of the following stores energy in kinetic form?",
  "Flywheels", "Fuel cells", "Pumped storage plants", "Compressed air storage",
  "A ==flywheel== stores rotational kinetic energy E = ½Iω^{2}.\n• Pumped storage and compressed air store potential/pressure energy; fuel cells convert chemical energy.")
Q("An electric vehicle has a state of charge of 90 % and the domestic load is at peak demand. Which mode of operation is recommended?",
  "Vehicle to home (V2H)", "Grid to vehicle (G2V)", "Off-grid mode", "Vehicle to grid (V2G)",
  "With a nearly full battery during the home's peak demand, the EV should ==supply the home (V2H)==, reducing the peak drawn from the grid.\n• V2G is used when the grid (not just one home) needs support.")


# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figs05", os.path.join(_here, "figs-full-mock-05.py"))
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
  "id": "tnpsc-ae-full-mock-05", "exam": "TNPSC AE",
  "title": "Full Mock Test 5",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "Full-length model test on the TNPSC AE (Electrical) Code 400 pattern, the paper also used for TNEB (TNPDCL) Assistant Engineer posts: 200 questions, 300 marks, 3 hours.",
    "This paper follows the TNMAWS 2024 Electrical Engineering (Degree standard) question paper question by question, in the same order and with the same diagrams. Theory questions keep the same concepts; numerical questions use new values.",
    "All questions carry equal marks (1½ each). There is no negative marking.",
    "Each question has options (A) to (D) and (E) Answer not known. Choose (E) if you do not know the answer.",
    "Use the section tabs or the question palette to move between subjects. The timer keeps running even if you close the page.",
    "After you submit, every solution shows the worked answer and a short Quick recap of related exam points."
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Full Mock Test 5 – modelled on the TNMAWS 2024 Electrical (Degree) paper: same questions and diagrams, new numbers.\n"
       "// Generated by tools/gen-tnpsc-ae-full-mock-05.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-full-mock-05\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
