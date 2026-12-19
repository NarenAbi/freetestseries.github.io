# Generates the four Electrical Circuits chapter-wise tests (Level 1):
#   data/tnpsc-ae-circuits-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit I — Electrical Circuits.
# New questions in the exam's style (figure-based numericals + short theory), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-circuits-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):   # options are shuffled here too (none of them depends on position)
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))


# ============================================================ Chapter 1
chapter(1, "DC Circuits & Network Analysis",
        "circuit elements, series–parallel circuits, voltage and current division, source transformation, star–delta, "
        "Kirchhoff's laws, mesh and nodal analysis (supermesh, supernode, dependent sources), network graphs, and energy in L and C")

Q("In the circuit shown, the current I through the 12 Ω resistor is",
  "2.5 A", "7.5 A", "5 A", "3.75 A",
  "The 2 Ω and 4 Ω are in series: 6 Ω. This is in parallel with 12 Ω: 12 × 6 / 18 = 4 Ω.\n"
  "Total resistance = 4 + 4 = 8 Ω, so supply current = 60 / 8 = 7.5 A.\n"
  "Current divider: I = 7.5 × 6 / (12 + 6) = ==2.5 A==.\n"
  "Tip: In a current divider, the current in one branch = total current × (other branch) / (sum of both).\n"
  "• Reduce series parts first, then parallel parts\n• I_{1} = I × R_{2} / (R_{1} + R_{2})", fig="c1_ser")

Q("The current through the 3 Ω resistor in the circuit shown is",
  "6 A", "9 A", "3 A", "4 A",
  "Equivalent conductance = 1/2 + 1/3 + 1/6 = 1 S, so R_{eq} = 1 Ω.\n"
  "Voltage across all three = 18 A × 1 Ω = 18 V.\n"
  "Current in 3 Ω = 18 / 3 = ==6 A== (2 Ω takes 9 A and 6 Ω takes 3 A; total 18 A ✓).\n"
  "Tip: For many parallel branches, find the common voltage first — then each current is V / R.\n"
  "• Parallel branches share the same voltage\n• Current divides in inverse ratio of resistance", fig="c1_cdiv")

Q("A load R_{L} = 8 kΩ is connected across the lower resistor of the divider shown. The output voltage V_{out} is",
  "8 V", "12 V", "6 V", "16 V",
  "The load is in parallel with the lower 8 kΩ: 8 ‖ 8 = 4 kΩ.\n"
  "V_{out} = 24 × 4 / (8 + 4) = ==8 V==.\n"
  "Without the load the output would be 12 V — loading always lowers the output of a divider.\n"
  "• Loaded divider: combine R_{L} with the lower resistor first\n• V_{out} = V × R_{lower‖L} / (R_{upper} + R_{lower‖L})", fig="c1_vdiv")

Q("Using the branch currents marked in the figure, the current I_{x} leaving node Q is",
  "7 A", "5 A", "9 A", "3 A",
  "KCL at P: current entering = current leaving → 10 = 4 + I_{PQ}, so I_{PQ} = 6 A (from P to Q).\n"
  "KCL at Q: entering = 6 + 2 = 8 A; leaving = 1 + I_{x}.\n"
  "I_{x} = 8 − 1 = ==7 A==.\n"
  "Tip: Write KCL at the node where only one current is unknown, then move to the next node.\n"
  "• KCL: Σ currents entering = Σ currents leaving\n• KCL follows from conservation of charge", fig="c1_kcl")

Q("In the single-loop circuit shown, the current I is",
  "2 A", "4 A", "3 A", "1 A",
  "Both sources have + at the top. The 30 V source drives current clockwise; the 10 V source opposes it.\n"
  "KVL: 30 − 10 = I (2 + 3 + 5) → 20 = 10 I → I = ==2 A== (clockwise, in the direction shown).\n"
  "Tip: In a single loop, net EMF = sum of aiding sources − sum of opposing sources.\n"
  "• KVL: Σ voltage rises = Σ voltage drops around a closed loop\n• KVL follows from conservation of energy", fig="c1_kvl")

Q("In the network shown, the current I through the 2 Ω resistor is",
  "1.75 A", "3.5 A", "5.25 A", "2.625 A",
  "Right branch = 4 + 2 = 6 Ω. It is in parallel with 3 Ω: 3 × 6 / 9 = 2 Ω.\n"
  "Total = 6 + 2 = 8 Ω, supply current = 42 / 8 = 5.25 A.\n"
  "Current in the right branch: I = 5.25 × 3 / (3 + 6) = ==1.75 A==.\n"
  "Check by mesh analysis: 9I_{1} − 3I_{2} = 42 and −3I_{1} + 9I_{2} = 0 → I_{2} = 1.75 A ✓.\n"
  "• Mesh equation: (sum of R in mesh) × own current − (shared R) × neighbour current = source EMF", fig="c1_mesh")

Q("Using nodal analysis, the node voltage V in the circuit shown is",
  "15 V", "12 V", "18 V", "9 V",
  "KCL at node V (currents leaving): (V − 12)/4 + V/4 − 4.5 = 0.\n"
  "Multiply by 4: V − 12 + V − 18 = 0 → 2V = 30 → V = ==15 V==.\n"
  "Tip: A current source pointing INTO the node is written as −I in the 'currents leaving' equation.\n"
  "• Nodal analysis: (n − 1) equations for n nodes\n• Choose the node with most branches as reference", fig="c1_node")

Q("In the circuit shown, the 6 V source lies between nodes V_{1} and V_{2}. The node voltage V_{1} is",
  "14 V", "8 V", "12 V", "18 V",
  "The voltage source joins two non-reference nodes, so V_{1} and V_{2} form a supernode, with V_{1} − V_{2} = 6.\n"
  "KCL for the supernode: 9 = V_{1}/2 + V_{2}/4.\n"
  "Substitute V_{1} = V_{2} + 6: 9 = 3 + 0.5V_{2} + 0.25V_{2} → V_{2} = 8 V, so V_{1} = ==14 V==.\n"
  "• Supernode: a voltage source between two non-reference nodes\n• Use one KCL for the supernode + one constraint equation", fig="c1_snode")

Q("The circuit shown contains a voltage-controlled current source 0.5 V_{x} (in A). The voltage V_{x} is",
  "4 V", "6.67 V", "5 V", "2 V",
  "KCL at the top node (currents leaving): (V_{x} − 10)/2 + V_{x}/4 + 0.5V_{x} = 0.\n"
  "0.5V_{x} − 5 + 0.25V_{x} + 0.5V_{x} = 0 → 1.25V_{x} = 5 → V_{x} = ==4 V==.\n"
  "Without the dependent source the answer would be 6.67 V — never ignore a dependent source.\n"
  "• Write the controlling variable in terms of node voltages\n• Dependent sources are never 'killed' like independent sources", fig="c1_dep")

Q("The equivalent resistance between terminals A and B of the network shown is",
  "3.6 Ω", "4.5 Ω", "3 Ω", "5.4 Ω",
  "Check balance: 6 / 3 = 4 / 2 = 2 → the bridge is balanced, so no current flows in the 9 Ω arm.\n"
  "Remove 9 Ω: R_{AB} = (6 + 3) ‖ (4 + 2) = 9 ‖ 6 = 54 / 15 = ==3.6 Ω==.\n"
  "Tip: Always test the bridge ratio first — a balanced bridge saves a star–delta conversion.\n"
  "• Balance condition: P/Q = R/S\n• The middle arm of a balanced bridge can be removed or shorted", fig="c1_bridge")

Q("For the network graph shown, the number of links (chords) in any tree is",
  "4", "5", "3", "6",
  "Nodes n = 6, branches b = 9.\n"
  "Twigs (tree branches) = n − 1 = 5. Links = b − n + 1 = 9 − 6 + 1 = ==4==.\n"
  "This is also the number of independent loop (mesh) equations.\n"
  "• Twigs = n − 1\n• Links = b − n + 1 = number of fundamental loops\n• Fundamental cut-sets = n − 1", fig="c1_graph")

Q("In steady state, the charge stored on capacitor C_{3} in the circuit shown is",
  "16 μC", "24 μC", "8 μC", "48 μC",
  "C_{2} ‖ C_{3} = 2 + 4 = 6 μF. In series with C_{1}: C_{eq} = 3 × 6 / 9 = 2 μF.\n"
  "Total charge Q = 2 μF × 12 V = 24 μC (same on C_{1} and on the parallel pair).\n"
  "Voltage across the pair = 24 / 6 = 4 V, so Q_{3} = 4 μF × 4 V = ==16 μC==.\n"
  "Tip: Capacitors combine opposite to resistors — parallel ones add directly.\n"
  "• Series capacitors carry equal charge\n• Parallel capacitors share equal voltage", fig="c1_cap")

Q("The circuit shown is in DC steady state. The energy stored in the 0.5 H inductor is",
  "1 J", "0.5 J", "2 J", "4 J",
  "In DC steady state the inductor acts as a short and the capacitor as an open circuit.\n"
  "So the 4 Ω + C branch carries no current. Current = 20 / (2 + 8) = 2 A through L.\n"
  "W_{L} = ½ L I^{2} = ½ × 0.5 × 2^{2} = ==1 J==.\n"
  "• DC steady state: L → short, C → open\n• W_{L} = ½LI^{2}, W_{C} = ½CV^{2}", fig="c1_lc")

Q("For the same circuit in DC steady state, the voltage across the 10 μF capacitor is",
  "16 V", "20 V", "0 V", "10.67 V",
  "No current flows in the capacitor branch, so the 4 Ω has no drop.\n"
  "The capacitor voltage equals the voltage across the 8 Ω resistor: 2 A × 8 Ω = ==16 V==.\n"
  "• A capacitor branch with no current has no drop in its series resistor\n• V_{C} = voltage of the parallel branch", fig="c1_lc")

Q("Three equal resistors of 7 Ω each are connected in star. The resistance of each arm of the equivalent delta is",
  "21 Ω", "2.33 Ω", "7 Ω", "14 Ω",
  "For a balanced network, R_{Δ} = 3 R_{Y} = 3 × 7 = ==21 Ω==.\n"
  "• Balanced: R_{Δ} = 3R_{Y}, R_{Y} = R_{Δ}/3")

Q("A delta network has arms of 10 Ω, 20 Ω and 30 Ω. In the equivalent star, the arm connected to the junction of the 10 Ω and 20 Ω resistors is",
  "3.33 Ω", "6.67 Ω", "10 Ω", "5 Ω",
  "Delta → star: R = (product of the two delta arms meeting at that node) / (sum of all three).\n"
  "R = 10 × 20 / (10 + 20 + 30) = 200 / 60 = ==3.33 Ω==.\n"
  "• Δ → Y: R_{a} = R_{ab}R_{ca} / (R_{ab} + R_{bc} + R_{ca})\n• Y → Δ: R_{ab} = (R_{a}R_{b} + R_{b}R_{c} + R_{c}R_{a}) / R_{c}")

Q("A 20 V source with 4 Ω series resistance is converted to an equivalent current source. The equivalent is",
  "5 A source in parallel with 4 Ω", "80 A source in parallel with 4 Ω", "5 A source in series with 4 Ω", "20 A source in parallel with 4 Ω",
  "Source transformation: I = V / R = 20 / 4 = 5 A, with the same 4 Ω now in parallel.\n"
  "So the equivalent is a ==5 A source in parallel with 4 Ω==.\n"
  "• V in series with R ⇔ V/R in parallel with R\n• Both give the same terminal behaviour to any load")

Q("Kirchhoff's laws are NOT valid when",
  "the circuit dimensions are comparable with the wavelength of the signal", "the circuit contains non-linear elements",
  "the circuit contains dependent sources", "the circuit is supplied with AC",
  "KCL and KVL hold for lumped circuits — linear or non-linear, AC or DC, with or without dependent sources.\n"
  "They fail for distributed circuits, i.e. when ==the circuit dimensions are comparable with the wavelength== (e.g. long lines, microwave circuits).\n"
  "• KCL and KVL are valid for lumped-parameter circuits\n• Distributed circuits need field / transmission-line analysis")

Q("Which of the following elements is both non-linear and unilateral?",
  "PN junction diode", "Carbon resistor", "Air-cored inductor", "Paper capacitor",
  "A ==PN junction diode== has a curved V–I graph (non-linear) and conducts differently in the two directions (unilateral).\n"
  "R, air-cored L and C are linear and bilateral.\n"
  "• Linear: obeys superposition, straight-line V–I\n• Bilateral: same behaviour for both directions of current")

Q("Which of the following is an active element?",
  "Current-controlled current source", "Resistor", "Inductor", "Capacitor",
  "An active element can deliver net energy to a circuit. Sources — independent or dependent, such as a ==current-controlled current source== — are active.\n"
  "R, L and C are passive (R absorbs energy, L and C only store and return it).\n"
  "• Active: sources, transistors, op-amps (with supply)\n• Passive: R, L, C")

Q("A planar network has 8 nodes and 13 branches. The number of independent node equations is",
  "7", "6", "8", "5",
  "Independent node equations = n − 1 = 8 − 1 = ==7==.\n"
  "Independent mesh equations would be b − n + 1 = 13 − 8 + 1 = 6.\n"
  "Tip: Pick the method that gives fewer equations.\n"
  "• Nodal: n − 1 equations\n• Mesh: b − n + 1 equations")

Q("Nodal analysis is generally preferred to mesh analysis when",
  "the number of node equations is less than the number of loop equations", "the network has only voltage sources",
  "the network is planar and has few loops", "the network has series elements only",
  "Choose the method with fewer equations. Nodal analysis is preferred ==when the number of node equations (n − 1) is less than the number of loop equations (b − n + 1)==, "
  "when there are many current sources, and for non-planar networks (mesh analysis works only for planar networks).\n"
  "• Mesh analysis → planar networks only\n• Nodal analysis → planar and non-planar networks")

Q("A connected graph has 5 nodes and 8 branches. The order of its reduced incidence matrix is",
  "4 × 8", "5 × 8", "8 × 4", "4 × 4",
  "Complete incidence matrix: rows = nodes, columns = branches → 5 × 8.\n"
  "Reduced incidence matrix drops one (reference) node row → ==4 × 8==.\n"
  "• Each column of the complete incidence matrix has one +1 and one −1\n• Reduced matrix: (n − 1) × b")

Q("The number of possible trees of a fully connected graph with 4 nodes (every node joined to every other) is",
  "16", "12", "8", "4",
  "Cayley's formula for a complete graph: number of trees = n^{n − 2} = 4^{2} = ==16==.\n"
  "In general it is det(A A^{T}), where A is the reduced incidence matrix.\n"
  "• Number of trees = det(A·A^{T})\n• Complete graph: n^{n−2}")

Q("A coil has a voltage of 10 V across it when its current changes at the rate of 50 A/s. Its inductance is",
  "0.2 H", "5 H", "500 H", "0.5 H",
  "v = L di/dt → L = v / (di/dt) = 10 / 50 = ==0.2 H==.\n"
  "• v_{L} = L di/dt\n• Steady DC current → no voltage across an ideal inductor")

Q("A 2 μF capacitor charged to 100 V is connected across an identical uncharged 2 μF capacitor. The energy lost in the transfer is",
  "5 mJ", "10 mJ", "2.5 mJ", "0 mJ",
  "Initial energy = ½ × 2 × 10^{−6} × 100^{2} = 10 mJ.\n"
  "Charge is conserved: 200 μC shared by 4 μF → common voltage 50 V.\n"
  "Final energy = ½ × 4 × 10^{−6} × 50^{2} = 5 mJ → energy lost = ==5 mJ== (half, lost as heat and radiation in the wires).\n"
  "• Charge is conserved when capacitors share charge; energy is not\n• Equal capacitors → half the energy is lost")

Q("A capacitor stores energy W when charged to a voltage V. If the voltage is made three times, the energy stored becomes",
  "9W", "3W", "6W", "W/3",
  "W = ½ C V^{2}, so energy ∝ V^{2}. Tripling V gives 3^{2} = ==9W==.\n"
  "• W_{C} = ½CV^{2} = Q^{2}/2C = QV/2")

Q("A copper coil has a resistance of 50 Ω at 20 °C. If α_{20} = 0.004 /°C, its resistance at 70 °C is",
  "60 Ω", "54 Ω", "70 Ω", "45 Ω",
  "R_{2} = R_{1}[1 + α_{1}(t_{2} − t_{1})] = 50 [1 + 0.004 × 50] = 50 × 1.2 = ==60 Ω==.\n"
  "• Metals: positive temperature coefficient\n• Carbon, semiconductors, electrolytes: negative temperature coefficient")

Q("Resistors of 2 Ω, 4 Ω, 8 Ω and 8 Ω are connected in parallel. The equivalent resistance is",
  "1 Ω", "22 Ω", "0.5 Ω", "2 Ω",
  "G = 1/2 + 1/4 + 1/8 + 1/8 = 0.5 + 0.25 + 0.125 + 0.125 = 1 S → R = ==1 Ω==.\n"
  "The equivalent of parallel resistors is always smaller than the smallest one (2 Ω).\n"
  "• Parallel: conductances add\n• Series: resistances add")

Q("A 1 kW, 230 V heater element is shortened by cutting off 20 % of its length. The power taken by the remaining element at 230 V is",
  "1.25 kW", "0.8 kW", "1.2 kW", "1.56 kW",
  "R ∝ length, so the new resistance is 0.8R.\n"
  "P = V^{2}/R ∝ 1/R → P = 1 / 0.8 = ==1.25 kW==.\n"
  "Tip: At constant voltage, less resistance means more power.\n"
  "• R = ρl/A\n• P = V^{2}/R at constant voltage")

# ============================================================ Chapter 2
chapter(2, "Network Theorems (DC & AC)",
        "Thevenin, Norton, superposition, maximum power transfer (DC and AC), reciprocity, Millman, substitution, "
        "compensation and duality, including circuits with dependent sources")

Q("The Thevenin voltage V_{Th} across terminals a–b of the circuit shown is",
  "18 V", "12 V", "6 V", "24 V",
  "With a–b open, the 3 A source current must flow through the 2 Ω resistor (from a towards the middle node).\n"
  "Middle node X (currents leaving): (X − 18)/6 + X/3 − 3 = 0 → X/2 = 6 → X = 12 V.\n"
  "V_{ab} = X + 3 × 2 = 12 + 6 = ==18 V==.\n"
  "• V_{Th} = open-circuit voltage at the terminals\n• A current source fixes the current in its series branch", fig="t_th")

Q("For the same circuit, the Thevenin resistance R_{Th} seen from terminals a–b is",
  "4 Ω", "2 Ω", "6 Ω", "11 Ω",
  "Kill the sources: 18 V → short, 3 A → open.\n"
  "Looking in: 2 Ω in series with (6 ‖ 3) = 2 + 2 = ==4 Ω==.\n"
  "• Voltage source → short circuit\n• Current source → open circuit", fig="t_th")

Q("The Norton equivalent of the circuit shown, across terminals A–B, is",
  "2.5 A in parallel with 4 Ω", "5 A in parallel with 4 Ω", "2.5 A in parallel with 2 Ω", "3.33 A in parallel with 3 Ω",
  "Short A–B: 3 ‖ 2 = 1.2 Ω, total 6 + 1.2 = 7.2 Ω, supply current = 30 / 7.2 = 4.17 A.\n"
  "I_{N} = 4.17 × 3 / (3 + 2) = 2.5 A.\n"
  "R_{N} = 2 + (6 ‖ 3) = 4 Ω. Answer: ==2.5 A in parallel with 4 Ω==.\n"
  "Check: V_{Th} = 30 × 3/9 = 10 V and 10 / 4 = 2.5 A ✓.\n"
  "• I_{N} = short-circuit current = V_{Th}/R_{Th}\n• R_{N} = R_{Th}", fig="t_no")

Q("Using superposition, the current I through the 6 Ω resistor in the circuit shown is",
  "3.2 A", "1.2 A", "2 A", "0.8 A",
  "12 V alone (5 A open): I' = 12 / (4 + 6) = 1.2 A (downward).\n"
  "5 A alone (12 V shorted): current divides between 4 Ω and 6 Ω → I'' = 5 × 4 / (4 + 6) = 2 A (downward).\n"
  "Total I = 1.2 + 2 = ==3.2 A==.\n"
  "• Take one independent source at a time; add the results with signs\n• Superposition gives currents and voltages — not power", fig="t_sp")

Q("In the circuit shown, R_{L} is adjusted for maximum power transfer. The value of R_{L} is",
  "10 Ω", "5 Ω", "15 Ω", "20 Ω",
  "Thevenin resistance seen by R_{L} (40 V shorted): 5 + (10 ‖ 10) = 5 + 5 = 10 Ω.\n"
  "Maximum power transfer → R_{L} = R_{Th} = ==10 Ω==.\n"
  "• DC: R_{L} = R_{Th}\n• Efficiency at maximum power = 50 %", fig="t_mpt")

Q("For the circuit shown, the maximum power that can be delivered to R_{L} is",
  "10 W", "20 W", "40 W", "5 W",
  "V_{Th} = 40 × 10 / (10 + 10) = 20 V (no current in 5 Ω when open), R_{Th} = 10 Ω.\n"
  "P_{max} = V_{Th}^{2} / 4R_{Th} = 400 / 40 = ==10 W==.\n"
  "• P_{max} = V_{Th}^{2}/4R_{Th}", fig="t_mpt")

Q("The circuit shown contains a dependent current source 0.5 V_{ab} (in A). The Thevenin resistance across a–b is",
  "1 Ω", "2 Ω", "3 Ω", "0.5 Ω",
  "Open circuit: (V − 12)/6 + V/3 + 0.5V = 0 → V(1/6 + 1/3 + 1/2) = 2 → V_{oc} = 2 V.\n"
  "Short circuit: V_{ab} = 0, so the 3 Ω and the dependent source carry nothing → I_{sc} = 12 / 6 = 2 A.\n"
  "R_{Th} = V_{oc} / I_{sc} = 2 / 2 = ==1 Ω==.\n"
  "The trap answer 6 ‖ 3 = 2 Ω ignores the dependent source.\n"
  "• With dependent sources: R_{Th} = V_{oc}/I_{sc}, or apply a test source", fig="t_dep")

Q("In the circuit shown, the source and the ideal ammeter are interchanged. The ammeter reading will then be",
  "2 A", "3 A", "1.33 A", "2.67 A",
  "Original: 12 ‖ 6 = 4 Ω, total 8 Ω, I = 24 / 8 = 3 A, ammeter = 3 × 12 / 18 = 2 A.\n"
  "By the reciprocity theorem, interchanging the source and the ammeter in a linear bilateral network gives the same reading: ==2 A==.\n"
  "(Check: source in the right branch → 12 ‖ 4 = 3 Ω, total 9 Ω, I = 2.67 A, current in 4 Ω = 2.67 × 12/16 = 2 A ✓.)\n"
  "• Reciprocity: V/I ratio unchanged when source and response are interchanged\n• Valid only for linear bilateral networks with a single source", fig="t_rec")

Q("Using Millman's theorem, the open-circuit voltage V of the three parallel sources shown is",
  "10.29 V", "10 V", "12 V", "9.33 V",
  "V = Σ(V/R) / Σ(1/R) = (10/1 + 12/2 + 8/4) / (1 + 0.5 + 0.25) = 18 / 1.75 = ==10.29 V==.\n"
  "• Millman: V = (V_{1}G_{1} + V_{2}G_{2} + …) / (G_{1} + G_{2} + …)\n• Equivalent resistance = 1 / ΣG", fig="t_mill")

Q("For the AC circuit shown, the load impedance across a–b for maximum power transfer is",
  "5 − j5 Ω", "5 + j5 Ω", "7.07 Ω", "10 − j10 Ω",
  "Z_{Th} = 10 ‖ j10 = j100 / (10 + j10) = 5 + j5 Ω.\n"
  "For maximum power, Z_{L} = Z_{Th}* = ==5 − j5 Ω== (complex conjugate).\n"
  "If only a pure resistance were allowed, R_{L} = |Z_{Th}| = 7.07 Ω.\n"
  "• AC, R and X both adjustable: Z_{L} = Z_{Th}*\n• Only R adjustable: R_{L} = |Z_{Th}|", fig="t_ac")

Q("For the same AC circuit with the conjugate-matched load, the maximum power delivered to the load is",
  "250 W", "500 W", "125 W", "1000 W",
  "V_{Th} = 100 × j10 / (10 + j10) = 70.7∠45° V, R_{Th} = 5 Ω.\n"
  "P_{max} = |V_{Th}|^{2} / 4R_{Th} = 5000 / 20 = ==250 W==.\n"
  "• P_{max} = |V_{Th}|^{2}/4R_{Th} (V_{Th} in rms)", fig="t_ac")

Q("In the circuit shown, the current I through the 2 Ω resistor is",
  "3.5 A", "3 A", "2.5 A", "4 A",
  "18 V alone: 2 ‖ 6 = 1.5 Ω, total 4.5 Ω, I = 4 A → I' = 4 × 6/8 = 3 A.\n"
  "6 V alone: 3 ‖ 2 = 1.2 Ω, total 7.2 Ω, I = 0.833 A → I'' = 0.833 × 3/5 = 0.5 A.\n"
  "Both act downward through 2 Ω: I = 3 + 0.5 = ==3.5 A==.\n"
  "Check by nodal: (V − 18)/3 + V/2 + (V − 6)/6 = 0 → V = 7 V → I = 3.5 A ✓.\n"
  "• Superposition: kill other voltage sources by shorting them", fig="t_sp2")

Q("For the circuit shown, the maximum power that can be transferred to R_{L} is",
  "36 W", "54 W", "72 W", "18 W",
  "Source transformation: 6 A ‖ 6 Ω → 36 V in series with 6 Ω.\n"
  "R_{Th} = 6 + 3 = 9 Ω, V_{Th} = 36 V.\n"
  "P_{max} = 36^{2} / (4 × 9) = 1296 / 36 = ==36 W== (at R_{L} = 9 Ω).\n"
  "• Convert current sources to voltage sources to find V_{Th} quickly", fig="t_mpti")

Q("Using Thevenin's theorem, the current through the 5.2 Ω resistor connected between C and D is",
  "0.2 A", "0.38 A", "0.4 A", "0.1 A",
  "Remove 5.2 Ω. V_{C} = 10 × 6/(4 + 6) = 6 V; V_{D} = 10 × 4/(6 + 4) = 4 V → V_{Th} = 2 V.\n"
  "R_{Th} (battery shorted) = (4 ‖ 6) + (6 ‖ 4) = 2.4 + 2.4 = 4.8 Ω.\n"
  "I = 2 / (4.8 + 5.2) = ==0.2 A==.\n"
  "Tip: Thevenin's theorem is the fastest way to find the galvanometer current of an unbalanced bridge.\n"
  "• I = V_{Th} / (R_{Th} + R_{L})", fig="t_bridge")

Q("Thevenin's theorem cannot be applied directly to replace a part of a network that contains",
  "a non-linear element such as a diode", "dependent sources", "only current sources", "AC sources",
  "Thevenin's theorem needs the replaced part to be linear. It cannot directly replace a part containing ==a non-linear element such as a diode==.\n"
  "Dependent sources, current sources and AC sources are all allowed (use phasors for AC).\n"
  "• The load itself may be non-linear; the part being replaced must be linear")

Q("When a 10 Ω load is connected to a network, its terminal voltage is 10 V; with a 20 Ω load it is 12 V. The Thevenin voltage of the network is",
  "15 V", "14 V", "12 V", "16 V",
  "V = V_{Th} R/(R + R_{Th}).\n"
  "10 Ω: 10(10 + R_{Th}) = 10V_{Th} → V_{Th} = 10 + R_{Th}.\n"
  "20 Ω: 12(20 + R_{Th}) = 20V_{Th} → 240 + 12R_{Th} = 200 + 20R_{Th} → R_{Th} = 5 Ω.\n"
  "V_{Th} = 10 + 5 = ==15 V==.\n"
  "• Two load tests give two equations in V_{Th} and R_{Th}")

Q("When maximum power is transferred from a DC source to a resistive load, the power lost in the source's internal resistance is",
  "equal to the load power", "half the load power", "zero", "twice the load power",
  "At maximum power R_{L} = R_{Th}, so the same current flows through two equal resistances — the power lost inside is ==equal to the load power==.\n"
  "That is why efficiency is only 50 % at maximum power transfer.\n"
  "• Power systems aim at high efficiency, not maximum power transfer\n• Communication circuits aim at maximum power transfer")

Q("An AC source of 50 V (rms) has an internal impedance of 8 + j6 Ω. The maximum power it can deliver to a conjugate-matched load is about",
  "78.1 W", "125 W", "156.3 W", "62.5 W",
  "With Z_{L} = 8 − j6 Ω, the loop is purely resistive (16 Ω).\n"
  "P_{max} = V^{2}/4R_{s} = 2500 / 32 = ==78.1 W==.\n"
  "• Conjugate match: P_{max} = |V_{s}|^{2}/4R_{s} — only the resistive part matters")

Q("In a linear circuit, two sources acting alone produce currents of 2 A and 3 A in the same direction through a 4 Ω resistor. The power dissipated in the resistor when both act together is",
  "100 W", "52 W", "20 W", "16 W",
  "Currents add: I = 2 + 3 = 5 A. P = I^{2}R = 25 × 4 = ==100 W==.\n"
  "Adding the individual powers (16 + 36 = 52 W) is wrong — power is not linear.\n"
  "• Superposition applies to voltage and current, not to power")

Q("The reciprocity theorem is applicable to",
  "linear bilateral networks without dependent sources", "all non-linear networks", "networks with dependent sources only",
  "unilateral networks only",
  "Reciprocity holds for ==linear bilateral networks without dependent sources== (passive R, L, C, M networks).\n"
  "Networks with dependent sources, diodes or transistors are generally non-reciprocal.\n"
  "• Reciprocal two-port: z_{12} = z_{21}, y_{12} = y_{21}, AD − BC = 1")

Q("A branch has a 5 Ω resistor carrying 2 A. According to the substitution theorem, the branch can be replaced by",
  "a 10 V ideal voltage source of correct polarity", "a 2.5 V ideal voltage source", "a 0.4 A ideal current source", "an open circuit",
  "Substitution theorem: a branch can be replaced by a source equal to its voltage or current, without changing the rest of the network.\n"
  "Branch voltage = 2 × 5 = 10 V → ==a 10 V ideal voltage source of correct polarity== (or a 2 A current source).\n"
  "• Replace with V_{branch} voltage source or I_{branch} current source")

Q("A 4 Ω resistor in a linear network carries 3 A. If it is changed to 5 Ω, the compensation theorem represents the change by a voltage source of",
  "3 V", "12 V", "15 V", "0.75 V",
  "Compensating source = I × ΔR = 3 × (5 − 4) = ==3 V==, placed in the changed branch and opposing the original current.\n"
  "• Compensation source V_{c} = I ΔZ\n• Used to find the change in currents due to a change of one element")

Q("A Thevenin equivalent of 12 V and 3 Ω is connected to a load of 9 Ω. The load current is",
  "1 A", "4 A", "1.33 A", "0.75 A",
  "I_{L} = V_{Th} / (R_{Th} + R_{L}) = 12 / (3 + 9) = ==1 A==.\n"
  "• Once V_{Th} and R_{Th} are known, any load current is found in one step")

Q("A source is connected to a load equal to twice its Thevenin resistance. The power delivered, as a fraction of the maximum possible power, is",
  "8/9", "1/2", "2/3", "4/9",
  "P = V^{2}·2R / (3R)^{2} = 2V^{2}/9R; P_{max} = V^{2}/4R.\n"
  "Ratio = (2/9) / (1/4) = ==8/9== (about 89 %).\n"
  "• The power curve is flat near the maximum — a small mismatch loses little power")

Q("Two batteries, 12 V with 0.5 Ω and 10 V with 0.5 Ω internal resistance, are connected in parallel (like terminals together). The open-circuit terminal voltage is",
  "11 V", "12 V", "10 V", "22 V",
  "Millman: V = (12/0.5 + 10/0.5) / (1/0.5 + 1/0.5) = (24 + 20) / 4 = ==11 V==.\n"
  "A circulating current of (12 − 10)/1 = 2 A flows between the batteries.\n"
  "• Unequal batteries in parallel → circulating current")

Q("The dual of a voltage source in series with a resistance is",
  "a current source in parallel with a conductance", "a voltage source in parallel with a resistance",
  "a current source in series with an inductance", "a voltage source in series with a capacitance",
  "Duality pairs: V ↔ I, series ↔ parallel, R ↔ G, L ↔ C, KVL ↔ KCL, mesh ↔ node.\n"
  "So the dual is ==a current source in parallel with a conductance==.\n"
  "• Thevenin and Norton theorems are duals\n• Only planar networks have duals")

Q("In a linear network, a 10 V source produces 4 V across the output. If the source is raised to 25 V, the output becomes",
  "10 V", "19 V", "4 V", "16 V",
  "Linearity (homogeneity): output ∝ input. Output = 4 × 25/10 = ==10 V==.\n"
  "• Linear = additivity + homogeneity (superposition)")

Q("When a load is conjugate-matched to an AC source (Z_{L} = Z_{Th}*), the complete circuit of source and load operates at",
  "unity power factor", "zero power factor lagging", "zero power factor leading", "0.5 power factor",
  "The reactances cancel: X_{Th} + X_{L} = 0, so the loop is purely resistive and works at ==unity power factor==.\n"
  "• Conjugate matching = series resonance of the source–load loop")


Q("A network is excited by two sources of different frequencies. Its steady-state response is found by",
  "superposition — solving each frequency separately and adding the results in the time domain",
  "adding the two source phasors and solving once", "using the average of the two frequencies",
  "Thevenin's theorem at the higher frequency only",
  "Phasors at different frequencies cannot be added. Use ==superposition — solve each frequency separately and add the results in the time domain==.\n"
  "The power of the two components may be added only because they are at different frequencies.\n"
  "• Each source → its own phasor circuit (X_{L}, X_{C} at its own frequency)")

Q("A Norton equivalent of 2 A in parallel with 10 Ω feeds a variable load. The maximum power the load can receive is",
  "10 W", "20 W", "40 W", "5 W",
  "P_{max} = I_{N}^{2} R_{N} / 4 = 4 × 10 / 4 = ==10 W== (at R_{L} = 10 Ω).\n"
  "Same as V_{Th}^{2}/4R_{Th} = 20^{2}/40 = 10 W ✓.\n"
  "• P_{max} = I_{N}^{2}R_{N}/4 = V_{Th}^{2}/4R_{Th}")


# ============================================================ Chapter 3
chapter(3, "Transients, AC Circuits & Resonance",
        "RL, RC and RLC transients (natural and forced response, initial conditions, damping), sinusoidal steady state, "
        "phasors, RMS and average values, AC power and power factor, and series and parallel resonance")

Q("The switch in the circuit shown closes at t = 0 with the capacitor initially uncharged. The time constant of the charging is",
  "20 ms", "60 ms", "90 ms", "30 ms",
  "Thevenin circuit seen by C: R_{Th} = 6 kΩ ‖ 3 kΩ = 2 kΩ (12 V shorted).\n"
  "τ = R_{Th} C = 2 × 10^{3} × 10 × 10^{−6} = ==20 ms==.\n"
  "Tip: For any first-order circuit, τ uses the resistance seen by the C or L with sources killed.\n"
  "• RC circuit: τ = R_{Th}C\n• RL circuit: τ = L/R_{Th}", fig="tr_rc")

Q("For the same circuit, the final (steady-state) voltage across the capacitor is",
  "4 V", "12 V", "8 V", "6 V",
  "In steady state the capacitor is open, so 6 kΩ and 3 kΩ form a divider.\n"
  "v_{C}(∞) = 12 × 3 / (6 + 3) = ==4 V==.\n"
  "So v_{C}(t) = 4(1 − e^{−t/0.02}) V.\n"
  "• v(t) = v(∞) + [v(0) − v(∞)] e^{−t/τ}", fig="tr_rc")

Q("The switch in the circuit shown has been closed for a long time and opens at t = 0. The inductor current for t > 0 is",
  "6e^{−6t} A", "6e^{−2t} A", "2e^{−6t} A", "6(1 − e^{−6t}) A",
  "Before t = 0 the inductor is a short, so it carries 24 / 4 = 6 A (12 Ω shorted).\n"
  "After opening, L discharges through 12 Ω: τ = L/R = 2/12 = 1/6 s.\n"
  "i_{L}(t) = ==6e^{−6t} A==.\n"
  "• Inductor current cannot change instantly: i_{L}(0^{+}) = i_{L}(0^{−})", fig="tr_rl")

Q("For the same circuit, the magnitude of the voltage across the 12 Ω resistor just after the switch opens (t = 0^{+}) is",
  "72 V", "24 V", "18 V", "0 V",
  "At t = 0^{+} the inductor keeps its 6 A, now forced through 12 Ω.\n"
  "v = 6 × 12 = ==72 V== — three times the supply voltage!\n"
  "This is why opening inductive circuits causes high voltages and sparks at switches.\n"
  "• Inductive kick: v = L di/dt is large when current is interrupted", fig="tr_rl")

QF("For the series RLC circuit shown (after the switch closes), the nature of the response is",
   ["Underdamped, ζ = 0.5", "Critically damped, ζ = 1", "Overdamped, ζ = 2", "Undamped, ζ = 0"], 0,
   "α = R/2L = 10/2 = 5 s^{−1}; ω_{0} = 1/√(LC) = 1/√(0.01) = 10 rad/s.\n"
   "ζ = α/ω_{0} = 0.5 < 1 → ==underdamped, ζ = 0.5== (decaying oscillations).\n"
   "• ζ < 1 underdamped, ζ = 1 critically damped, ζ > 1 overdamped\n• Series RLC: ζ = (R/2)√(C/L)", fig="tr_rlc")

Q("For the same series RLC circuit, the damped frequency of oscillation ω_{d} is",
  "8.66 rad/s", "10 rad/s", "5 rad/s", "11.18 rad/s",
  "ω_{d} = √(ω_{0}^{2} − α^{2}) = √(100 − 25) = √75 = ==8.66 rad/s==.\n"
  "• ω_{d} = ω_{0}√(1 − ζ^{2})\n• Roots: s = −α ± jω_{d}", fig="tr_rlc")

Q("The graph shows a capacitor discharging through a 10 kΩ resistor. The capacitance is",
  "0.5 μF", "50 μF", "2 μF", "5 μF",
  "The voltage falls to 36.8 % of 10 V (3.68 V) at t = 5 ms, so τ = 5 ms.\n"
  "C = τ / R = 5 × 10^{−3} / 10^{4} = ==0.5 μF==.\n"
  "• At t = τ: charging reaches 63.2 %, discharging falls to 36.8 %\n• After 5τ the transient is practically over (99.3 %)", fig="tr_graph")

Q("In the circuit shown, L and C are initially de-energised. The voltage v_{L} across the inductor just after the switch closes is",
  "10 V", "0 V", "20 V", "12 V",
  "At t = 0^{+}: an uncharged C acts as a short, a de-energised L as an open.\n"
  "Current flows only through 4 Ω + 4 Ω + C(short): i = 20 / 8 = 2.5 A. Node voltage = 20 − 2.5 × 4 = 10 V.\n"
  "No current in the 6 Ω (L open), so v_{L}(0^{+}) = ==10 V==.\n"
  "• t = 0^{+}: L → open (if i = 0), C → short (if v = 0)", fig="tr_init")

Q("For the same circuit, the inductor current after a long time (t → ∞) is",
  "2 A", "2.5 A", "5 A", "0 A",
  "At t → ∞: L acts as a short, C as an open.\n"
  "Current flows through 4 Ω + 6 Ω + L: i_{L}(∞) = 20 / (4 + 6) = ==2 A==.\n"
  "• t → ∞ (DC): L → short, C → open", fig="tr_init")

Q("In the series circuit shown, voltmeters across R, L and C read 40 V, 90 V and 60 V. The supply voltage is",
  "50 V", "190 V", "70 V", "110 V",
  "Element voltages add as phasors, not arithmetically.\n"
  "V = √(V_{R}^{2} + (V_{L} − V_{C})^{2}) = √(1600 + 900) = ==50 V==.\n"
  "• In series RLC, V_{L} and V_{C} are 180° apart\n• Individual voltages can exceed the supply voltage", fig="ac_vm")

Q("For the same circuit, the power factor is",
  "0.8 lagging", "0.8 leading", "0.6 lagging", "0.44 lagging",
  "cos φ = V_{R} / V = 40 / 50 = 0.8. Since V_{L} > V_{C}, the circuit is inductive → ==0.8 lagging==.\n"
  "• pf = R/Z = V_{R}/V\n• V_{L} > V_{C} → lagging; V_{C} > V_{L} → leading", fig="ac_vm")

Q("The magnitude of the supply current I in the parallel circuit shown is",
  "6.32 A", "20 A", "18 A", "2 A",
  "I_{1} = 100 / (6 + j8) = 10∠−53.13° = 6 − j8 A.\n"
  "I_{2} = 100 / (−j10) = j10 A.\n"
  "I = 6 + j2 → |I| = √(36 + 4) = ==6.32 A== (leading, pf = 0.95).\n"
  "• Add branch currents as phasors (real and imaginary parts separately)", fig="ac_par")

Q("For the same parallel circuit, the active power taken from the supply is",
  "600 W", "1000 W", "800 W", "632 W",
  "Only the 6 Ω resistor consumes active power: it carries |I_{1}| = 10 A.\n"
  "P = I_{1}^{2}R = 100 × 6 = ==600 W==. (Check: V I cos φ = 100 × 6.32 × 0.949 = 600 W ✓.)\n"
  "• Active power is consumed only by resistance", fig="ac_par")

Q("For the tank circuit shown (coil of 20 Ω and 1 mH in parallel with 1 μF), the dynamic impedance at resonance is",
  "50 Ω", "20 Ω", "1000 Ω", "31.6 Ω",
  "Dynamic impedance Z_{D} = L / (CR) = 10^{−3} / (10^{−6} × 20) = ==50 Ω== (purely resistive).\n"
  "• Parallel resonance: maximum impedance, minimum line current\n• Z_{D} = L/CR", fig="res_tank")

Q("For the same tank circuit, the resonant frequency is approximately",
  "3.9 kHz", "5.03 kHz", "3.18 kHz", "2.5 kHz",
  "f_{0} = (1/2π) √(1/LC − R^{2}/L^{2}) = (1/2π) √(10^{9} − 4 × 10^{8}) = (1/2π) × 24 495 ≈ ==3.9 kHz==.\n"
  "Ignoring R would give 5.03 kHz — the coil resistance lowers the resonant frequency.\n"
  "• Practical tank: f_{0} = (1/2π)√(1/LC − R^{2}/L^{2})", fig="res_tank")

Q("The quality factor of the series RLC circuit shown is",
  "40", "20", "400", "4",
  "ω_{0} = 1/√(LC) = 1/√(20 × 10^{−3} × 0.5 × 10^{−6}) = 10^{4} rad/s.\n"
  "Q = ω_{0}L / R = 10^{4} × 0.02 / 5 = ==40==. (Also Q = (1/R)√(L/C) = (1/5)√(40 000) = 40 ✓.)\n"
  "• Series: Q = ω_{0}L/R = (1/R)√(L/C)", fig="res_ser")

Q("For the same series RLC circuit, the bandwidth is approximately",
  "39.8 Hz", "250 Hz", "1.59 kHz", "79.6 Hz",
  "BW = R / (2πL) = 5 / (2π × 0.02) = ==39.8 Hz== (= 250 rad/s).\n"
  "Check: f_{0} / Q = 1591.5 / 40 = 39.8 Hz ✓.\n"
  "• BW = f_{0}/Q = R/2πL\n• Higher Q → narrower bandwidth → better selectivity", fig="res_ser")

Q("The RMS value of a half-wave rectified sine wave of peak value 100 V is",
  "50 V", "70.7 V", "31.8 V", "63.7 V",
  "Half-wave: V_{rms} = V_{m}/2 = ==50 V==, V_{avg} = V_{m}/π = 31.8 V.\n"
  "• Full wave: V_{rms} = V_{m}/√2, V_{avg} = 2V_{m}/π\n• Half wave: V_{rms} = V_{m}/2, V_{avg} = V_{m}/π")

Q("The peak factor (crest factor) of a symmetrical triangular wave is",
  "1.732", "1.414", "1.155", "1",
  "For a triangular wave V_{rms} = V_{m}/√3, so peak factor = V_{m}/V_{rms} = √3 = ==1.732==.\n"
  "Its form factor = (V_{m}/√3)/(V_{m}/2) = 1.155.\n"
  "• Sine: PF 1.414, FF 1.11\n• Square: PF 1, FF 1\n• Triangle: PF 1.732, FF 1.155")

Q("A series RL circuit has R = 30 Ω and X_{L} = 40 Ω at 50 Hz. Its impedance at 100 Hz is",
  "85.4 Ω", "50 Ω", "100 Ω", "70 Ω",
  "X_{L} ∝ f, so at 100 Hz X_{L} = 80 Ω (R is unchanged).\n"
  "Z = √(30^{2} + 80^{2}) = √7300 = ==85.4 Ω==.\n"
  "• X_{L} = 2πfL ∝ f\n• X_{C} = 1/2πfC ∝ 1/f")

Q("A coil takes 2 A from a 100 V DC supply and 1.25 A from a 100 V, 50 Hz AC supply. Its inductance is about",
  "0.2 H", "0.25 H", "0.16 H", "0.32 H",
  "DC gives the resistance: R = 100/2 = 50 Ω. AC gives the impedance: Z = 100/1.25 = 80 Ω.\n"
  "X_{L} = √(80^{2} − 50^{2}) = 62.45 Ω → L = 62.45 / (2π × 50) ≈ ==0.2 H==.\n"
  "Tip: The DC test of a coil always gives its resistance — the inductor is a short to DC.")

Q("The voltage and current of a load are V = 200∠30° V and I = 5∠−15° A. The reactive power of the load is",
  "707 VAR (lagging)", "707 VAR (leading)", "1000 VAR (lagging)", "500 VAR (lagging)",
  "S = V I* = 200∠30° × 5∠15° = 1000∠45° VA = 707 + j707.\n"
  "Q = ==707 VAR (lagging)== — positive Q means the current lags (inductive load); P = 707 W.\n"
  "• S = VI* = P + jQ\n• φ = angle of V − angle of I")

Q("A 12 kW load works at 0.6 power factor lagging. The capacitor kVAR needed to improve the power factor to 0.8 lagging is",
  "7 kVAR", "16 kVAR", "9 kVAR", "12 kVAR",
  "tan φ_{1} = 4/3 (pf 0.6); tan φ_{2} = 3/4 (pf 0.8).\n"
  "Q_{C} = P(tan φ_{1} − tan φ_{2}) = 12 × (1.333 − 0.75) = ==7 kVAR==.\n"
  "(Load kVAR falls from 16 to 9 kVAR.)\n"
  "• Q_{C} = P(tan φ_{1} − tan φ_{2})\n• Shunt capacitors supply lagging kVAR locally")

Q("At a frequency above its resonant frequency, an ideal parallel LC tank circuit behaves as",
  "a capacitive circuit", "an inductive circuit", "a pure resistance", "an open circuit",
  "Above f_{0}, X_{C} < X_{L}, so the capacitor branch takes the larger current — the tank is ==capacitive==.\n"
  "Below f_{0} it is inductive. A series RLC circuit is the opposite (inductive above f_{0}).\n"
  "• Series RLC: below f_{0} capacitive, above f_{0} inductive\n• Parallel LC: below f_{0} inductive, above f_{0} capacitive")

Q("The half-power frequencies of a series resonant circuit are 990 Hz and 1010 Hz. Its quality factor is",
  "50", "20", "100", "25",
  "f_{0} ≈ √(990 × 1010) ≈ 1000 Hz; BW = 1010 − 990 = 20 Hz.\n"
  "Q = f_{0} / BW = 1000 / 20 = ==50==.\n"
  "• f_{0} = √(f_{1}f_{2}) (geometric mean)\n• At half-power points, current = I_{max}/√2")

Q("To make a series resonant circuit more selective (narrower bandwidth) without changing its resonant frequency, one should",
  "reduce the resistance", "increase the resistance", "increase the capacitance only", "increase the supply voltage",
  "BW = R / 2πL and f_{0} = 1/2π√(LC) does not depend on R.\n"
  "So ==reducing R== raises Q and narrows the bandwidth while f_{0} stays the same.\n"
  "• Selectivity ∝ Q\n• Changing L or C alone shifts f_{0}")

Q("The roots of the characteristic equation of a source-free RLC circuit are s = −3 ± j4. The natural response is",
  "a decaying oscillation with ω_{d} = 4 rad/s", "a growing oscillation with ω_{d} = 3 rad/s",
  "an overdamped decay with no oscillation", "a sustained oscillation of 5 rad/s",
  "Complex roots with a negative real part → underdamped response: e^{−3t}(A cos 4t + B sin 4t).\n"
  "So it is ==a decaying oscillation with ω_{d} = 4 rad/s== (ω_{0} = √(9 + 16) = 5 rad/s).\n"
  "• Real distinct roots → overdamped\n• Equal real roots → critically damped\n• Purely imaginary roots → undamped (R = 0)")

Q("In the s-domain, a capacitor C with an initial voltage V_{0} is represented as",
  "1/sC in series with a voltage source V_{0}/s", "1/sC in parallel with a voltage source V_{0}",
  "sC in series with a current source V_{0}/s", "1/sC in series with a voltage source V_{0}",
  "Taking the Laplace transform of v = V_{0} + (1/C)∫i dt gives V(s) = I(s)/sC + V_{0}/s.\n"
  "So the capacitor is ==1/sC in series with a voltage source V_{0}/s== (or 1/sC in parallel with a current source CV_{0}).\n"
  "• Inductor with initial current I_{0}: sL in series with source LI_{0}")

Q("The Laplace transform of a circuit current is I(s) = (2s + 3) / [s(s + 4)]. The final (steady-state) value of the current is",
  "0.75 A", "2 A", "3 A", "0.5 A",
  "Final value theorem: i(∞) = lim_{s→0} sI(s) = (2 × 0 + 3)/(0 + 4) = ==0.75 A==.\n"
  "Initial value theorem: i(0^{+}) = lim_{s→∞} sI(s) = 2 A.\n"
  "• Final value: lim s→0 of sF(s) (only if the system is stable)\n• Initial value: lim s→∞ of sF(s)")

Q("A series RL circuit with R = 10 Ω and L = 5 H is switched on to a DC supply. The current practically reaches its final value (99.3 %) after",
  "2.5 s", "0.5 s", "5 s", "50 s",
  "τ = L/R = 5/10 = 0.5 s. The current reaches 99.3 % after 5τ = ==2.5 s==.\n"
  "• 1τ → 63.2 %, 3τ → 95 %, 5τ → 99.3 %")


# ============================================================ Chapter 4
chapter(4, "Three-Phase Circuits, Two-Port Networks & Coupled Circuits",
        "balanced and unbalanced star and delta loads, phase sequence, three-phase power and the two-wattmeter method, "
        "two-port parameters (z, y, h, ABCD) and their conditions, and coupled coils with mutual inductance")

Q("A balanced star-connected load of 12 + j16 Ω per phase is supplied from a 400 V, 3-phase supply. The line current is",
  "11.55 A", "20 A", "34.6 A", "6.67 A",
  "|Z_{ph}| = √(12^{2} + 16^{2}) = 20 Ω. V_{ph} = 400/√3 = 230.9 V.\n"
  "In star, I_{L} = I_{ph} = 230.9 / 20 = ==11.55 A==.\n"
  "• Star: V_{L} = √3V_{ph}, I_{L} = I_{ph}", fig="p3_star")

Q("For the same star-connected load, the total active power drawn is",
  "4.8 kW", "8 kW", "6.4 kW", "14.4 kW",
  "P = 3 I_{ph}^{2} R = 3 × 11.55^{2} × 12 = ==4.8 kW==.\n"
  "Check: √3 × 400 × 11.55 × (12/20) = 4.8 kW ✓ (pf = 0.6 lagging).\n"
  "• P = √3V_{L}I_{L}cos φ = 3I_{ph}^{2}R", fig="p3_star")

Q("A balanced delta-connected load of 9 + j12 Ω per phase is connected to a 415 V, 3-phase supply. The line current is about",
  "47.9 A", "27.7 A", "16 A", "83 A",
  "|Z_{ph}| = 15 Ω. In delta V_{ph} = V_{L} = 415 V → I_{ph} = 415/15 = 27.67 A.\n"
  "I_{L} = √3 × 27.67 = ==47.9 A==.\n"
  "• Delta: V_{L} = V_{ph}, I_{L} = √3I_{ph}\n• Line current lags the corresponding phase current by 30°", fig="p3_delta")

Q("For the same delta-connected load, the total active power is about",
  "20.7 kW", "6.9 kW", "27.6 kW", "34.4 kW",
  "P = 3 I_{ph}^{2} R = 3 × 27.67^{2} × 9 = ==20.7 kW==.\n"
  "(Reactive power = 3 × 27.67^{2} × 12 = 27.6 kVAR.)\n"
  "• Use the phase quantities with the phase impedance", fig="p3_delta")

Q("In the two-wattmeter method shown, W_{1} = 3 kW and W_{2} = 1 kW. The power factor of the balanced load is about",
  "0.756", "0.866", "0.5", "0.655",
  "tan φ = √3 (W_{1} − W_{2}) / (W_{1} + W_{2}) = √3 × 2 / 4 = 0.866 → φ = 40.9°.\n"
  "pf = cos 40.9° ≈ ==0.756==.\n"
  "• Total power P = W_{1} + W_{2}\n• tan φ = √3(W_{1} − W_{2})/(W_{1} + W_{2})", fig="p3_2wm")

Q("For the same two-wattmeter readings, the total reactive power of the load is",
  "3.46 kVAR", "2 kVAR", "6.93 kVAR", "4 kVAR",
  "Q = √3 (W_{1} − W_{2}) = √3 × 2 = ==3.46 kVAR==.\n"
  "• Q = √3(W_{1} − W_{2})\n• Equal readings → unity pf; one reading zero → pf 0.5", fig="p3_2wm")

Q("In the 3-phase 4-wire system shown (230 V per phase, resistive loads of 10 Ω, 20 Ω and 20 Ω), the ammeter in the neutral reads",
  "11.5 A", "0 A", "46 A", "23 A",
  "I_{R} = 230/10 = 23 A, I_{Y} = I_{B} = 230/20 = 11.5 A, all in phase with their own voltages (120° apart).\n"
  "I_{N} = 23∠0° + 11.5∠−120° + 11.5∠120° = 23 − 11.5 = ==11.5 A==.\n"
  "Tip: Two equal currents 120° apart add up to one equal current pointing opposite to the third phase.\n"
  "• Balanced load → I_{N} = 0\n• Unbalanced load → neutral carries the phasor sum", fig="p3_neu")

Q("For the T-network shown, the transmission (ABCD) parameter A is",
  "1.4", "0.71", "1.6", "2.5",
  "A = V_{1}/V_{2} with port 2 open (I_{2} = 0).\n"
  "With port 2 open, V_{1} = (2 + 5)I_{1} = 7I_{1} and V_{2} = 5I_{1} (voltage across the shunt arm).\n"
  "A = 7/5 = ==1.4== (= z_{11}/z_{21}).\n"
  "• A = z_{11}/z_{21}, C = 1/z_{21}, D = z_{22}/z_{21}\n• A and D are dimensionless", fig="tp_t")

Q("For the same T-network, the input impedance at port 1 when port 2 is short-circuited is",
  "3.875 Ω", "7 Ω", "2 Ω", "4.5 Ω",
  "With port 2 shorted, 3 Ω is in parallel with 5 Ω: 15/8 = 1.875 Ω.\n"
  "Z_{in} = 2 + 1.875 = ==3.875 Ω== (= 1/y_{11}).\n"
  "• Port shorted → y-parameter / short-circuit test\n• Port open → z-parameter / open-circuit test", fig="tp_t")

QF("The y-parameters of the π-network shown are",
   ["y_{11} = 0.75 S, y_{12} = y_{21} = −0.25 S, y_{22} = 0.5 S", "y_{11} = 0.5 S, y_{12} = y_{21} = 0.25 S, y_{22} = 0.25 S",
    "y_{11} = 0.75 S, y_{12} = y_{21} = 0.25 S, y_{22} = 0.5 S", "y_{11} = 0.5 S, y_{12} = y_{21} = −0.25 S, y_{22} = 0.75 S"], 0,
   "Admittances: shunt at port 1 = 1/2 = 0.5 S, series arm = 1/4 = 0.25 S, shunt at port 2 = 1/4 = 0.25 S.\n"
   "y_{11} = 0.5 + 0.25 = 0.75 S; y_{22} = 0.25 + 0.25 = 0.5 S; y_{12} = y_{21} = −0.25 S (minus the series admittance).\n"
   "Answer: ==y_{11} = 0.75 S, y_{12} = y_{21} = −0.25 S, y_{22} = 0.5 S==.\n"
   "• π-network: y_{11} = Y_{a} + Y_{b}, y_{22} = Y_{c} + Y_{b}, y_{12} = −Y_{b}", fig="tp_pi")

Q("For the same π-network, the transmission parameter B (= −V_{1}/I_{2} with port 2 short-circuited) is",
  "4 Ω", "2 Ω", "8 Ω", "1.6 Ω",
  "With port 2 shorted, the 4 Ω shunt at port 2 is bypassed and all of −I_{2} flows through the series 4 Ω arm.\n"
  "So V_{1} = 4 × (−I_{2}) → B = ==4 Ω== (= −1/y_{21} = 1/0.25).\n"
  "• B = −1/y_{21}\n• For a π-network, B equals the series-arm impedance", fig="tp_pi")

Q("The two coupled coils shown are connected in parallel with their dotted ends together (aiding). The equivalent inductance between A and B is",
  "3.33 H", "2.4 H", "1.43 H", "5 H",
  "Parallel aiding: L_{eq} = (L_{1}L_{2} − M^{2}) / (L_{1} + L_{2} − 2M) = (24 − 4)/(10 − 4) = 20/6 = ==3.33 H==.\n"
  "Parallel opposing would give 20/(10 + 4) = 1.43 H; with no coupling, 6 ‖ 4 = 2.4 H.\n"
  "• Parallel aiding: denominator L_{1} + L_{2} − 2M\n• Parallel opposing: denominator L_{1} + L_{2} + 2M", fig="cp_par")

Q("For the coupled coils shown, the coefficient of coupling is about",
  "0.41", "0.33", "0.5", "0.17",
  "k = M / √(L_{1}L_{2}) = 2 / √(6 × 4) = 2 / 4.9 = ==0.41==.\n"
  "• 0 ≤ k ≤ 1\n• k close to 1 → tightly coupled (iron core); small k → loosely coupled (air core)", fig="cp_par")

Q("For an RYB phase sequence with V_{R} = V∠0°, the phase voltage V_{B} is",
  "V∠120°", "V∠−120°", "V∠240°", "V∠−240° lagging V_{Y}",
  "In RYB sequence V_{Y} lags V_{R} by 120° (V∠−120°) and V_{B} lags by 240°, i.e. V_{B} = ==V∠120°==.\n"
  "• RYB: V_{R}∠0°, V_{Y}∠−120°, V_{B}∠+120°\n• Reversing the sequence reverses the rotation of 3-phase motors")

Q("In the single-wattmeter method for a balanced 3-phase load, the wattmeter connected in one phase reads 2 kW. The total power is",
  "6 kW", "2 kW", "3.46 kW", "4 kW",
  "For a balanced load all phases take equal power: P = 3 × 2 = ==6 kW==.\n"
  "• Single-wattmeter method: only for balanced loads with access to the neutral (or artificial star)")

Q("In the two-wattmeter method on a balanced load, one wattmeter reads twice the other (both positive). The power factor of the load is",
  "0.866", "0.5", "0.707", "0.6",
  "Let W_{2} = W, W_{1} = 2W: tan φ = √3 × W / 3W = 1/√3 → φ = 30°.\n"
  "pf = cos 30° = ==0.866==.\n"
  "• pf > 0.5 → both readings positive\n• pf < 0.5 → one reading negative")

Q("In a 3-phase, 3-wire system feeding an unbalanced star-connected load, the star point of the load",
  "is displaced from the supply neutral potential", "is always at the supply neutral potential",
  "carries the full line current", "is at the potential of the highest-impedance phase",
  "Without a neutral wire, an unbalanced star load makes its star point ==shift from the supply neutral potential== (neutral shift).\n"
  "So the phase voltages become unequal — some loads get over-voltage, others under-voltage.\n"
  "• A neutral wire holds each phase voltage at V_{L}/√3\n• Broken neutral is dangerous for unbalanced loads")

Q("A balanced delta-connected load draws a line current of 17.32 A. The current in each phase of the delta is",
  "10 A", "17.32 A", "30 A", "5.77 A",
  "In delta, I_{ph} = I_{L}/√3 = 17.32/1.732 = ==10 A==.")

Q("A 3-phase, 11 kV line supplies 100 A at 0.9 power factor. The power transmitted is about",
  "1.71 MW", "0.99 MW", "2.97 MW", "1.10 MW",
  "P = √3 V_{L} I_{L} cos φ = 1.732 × 11 000 × 100 × 0.9 = ==1.71 MW==.\n"
  "• P = √3V_{L}I_{L}cos φ, Q = √3V_{L}I_{L}sin φ, S = √3V_{L}I_{L}")

Q("The total instantaneous power in a balanced 3-phase system is",
  "constant, equal to 3V_{ph}I_{ph} cos φ", "pulsating at twice the supply frequency", "zero on average", "pulsating at the supply frequency",
  "The double-frequency parts of the three phase powers cancel, so the total is ==constant, equal to 3V_{ph}I_{ph} cos φ==.\n"
  "That is why 3-phase motors run smoothly with constant torque, unlike single-phase motors.\n"
  "• Single-phase power pulsates at 2f\n• Balanced 3-phase power is constant")

Q("A two-port network is symmetrical in terms of h-parameters when",
  "h_{11}h_{22} − h_{12}h_{21} = 1", "h_{12} = −h_{21}", "h_{11} = h_{22}", "h_{12} = h_{21}",
  "Symmetry (z_{11} = z_{22}) expressed in h-parameters gives Δh = ==h_{11}h_{22} − h_{12}h_{21} = 1==.\n"
  "Reciprocity in h-parameters is h_{12} = −h_{21}.\n"
  "• Symmetry: z_{11} = z_{22}, y_{11} = y_{22}, A = D, Δh = 1\n• Reciprocity: z_{12} = z_{21}, y_{12} = y_{21}, AD − BC = 1, h_{12} = −h_{21}")

Q("A two-port network has z_{11} = z_{22} = 4 Ω and z_{12} = z_{21} = 2 Ω. Its parameter y_{11} is",
  "1/3 S", "1/4 S", "1/2 S", "1/6 S",
  "Δz = z_{11}z_{22} − z_{12}z_{21} = 16 − 4 = 12.\n"
  "y_{11} = z_{22}/Δz = 4/12 = ==1/3 S==.\n"
  "• [y] = [z]^{−1}: y_{11} = z_{22}/Δz, y_{12} = −z_{12}/Δz")

Q("The ABCD parameter B of a two-port network has the unit of",
  "ohm", "siemens", "no unit (ratio)", "henry",
  "V_{1} = AV_{2} − BI_{2}, so B = −V_{1}/I_{2} with port 2 shorted — a transfer impedance in ==ohm==.\n"
  "A and D are dimensionless, C is in siemens.\n"
  "• ABCD (transmission) parameters are used for cascaded networks and transmission lines")

Q("Two two-port networks are connected with their inputs in series and their outputs in parallel. The overall parameters are obtained by adding their",
  "h-parameters", "z-parameters", "y-parameters", "ABCD parameters",
  "Series–parallel connection → ==h-parameters== add.\n"
  "• Series–series → z add\n• Parallel–parallel → y add\n• Parallel–series → g add\n• Cascade → ABCD multiply")

Q("For a symmetrical network, the open-circuit impedance is 100 Ω and the short-circuit impedance is 36 Ω. Its characteristic impedance is",
  "60 Ω", "68 Ω", "136 Ω", "64 Ω",
  "Z_{0} = √(Z_{oc} Z_{sc}) = √(100 × 36) = ==60 Ω==.\n"
  "• Z_{0} = √(Z_{oc}Z_{sc}) (geometric mean)")

Q("An EMF of 30 V is induced in a coil when the current in a neighbouring coil changes uniformly from 2 A to 8 A in 0.1 s. The mutual inductance is",
  "0.5 H", "1.5 H", "0.05 H", "2 H",
  "di_{1}/dt = (8 − 2)/0.1 = 60 A/s.\n"
  "M = e_{2} / (di_{1}/dt) = 30 / 60 = ==0.5 H==.\n"
  "• Mutually induced EMF: e_{2} = M di_{1}/dt\n• Its polarity is fixed by the dot convention")

Q("Two coils have self-inductances of 50 mH and 8 mH. The largest mutual inductance possible between them is",
  "20 mH", "58 mH", "42 mH", "400 mH",
  "M = k√(L_{1}L_{2}) and k cannot exceed 1.\n"
  "M_{max} = √(50 × 8) = ==20 mH== (perfect coupling, k = 1).\n"
  "• 0 ≤ k ≤ 1")

Q("Two perfectly coupled coils (k = 1) have L_{1} = 1 H and L_{2} = 4 H. The turns ratio N_{2}/N_{1} is",
  "2", "4", "0.5", "16",
  "With perfect coupling, L ∝ N^{2} (same core), so N_{2}/N_{1} = √(L_{2}/L_{1}) = √4 = ==2==.\n"
  "• L = N^{2}/ℜ\n• Turns ratio = √(inductance ratio)")

Q("An 8 Ω load is connected to the secondary of an ideal transformer with turns ratio N_{1} : N_{2} = 1 : 4. The impedance seen at the primary is",
  "0.5 Ω", "2 Ω", "32 Ω", "128 Ω",
  "Z_{in} = Z_{L} (N_{1}/N_{2})^{2} = 8 × (1/4)^{2} = ==0.5 Ω==.\n"
  "Tip: Impedance is reflected by the square of the turns ratio.\n"
  "• Ideal transformer: k = 1, no losses\n• Used for impedance matching")


Q("A two-port network has z_{11} = 10 Ω and z_{21} = 5 Ω. With port 2 open-circuited, the voltage ratio V_{2}/V_{1} is",
  "0.5", "2", "50", "0.25",
  "Port 2 open (I_{2} = 0): V_{1} = z_{11}I_{1} and V_{2} = z_{21}I_{1}.\n"
  "V_{2}/V_{1} = z_{21}/z_{11} = 5/10 = ==0.5== (this is 1/A of the ABCD parameters).\n"
  "• Open-circuit voltage gain = z_{21}/z_{11} = 1/A")


# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-circuits-ch.py"))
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
    tid = "tnpsc-ae-circuits-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Electrical Circuits · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Electrical Circuits, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-circuits-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
