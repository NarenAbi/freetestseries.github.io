# Generates the three Digital Electronics chapter-wise tests of Analog and Digital Electronics (Chapters 6–8):
#   data/tnpsc-ae-digital-ch6.js … ch8.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit VII — Digital part: logic gate families (DTL, TTL, ECL, MOS, CMOS),
#   logic gates, simplification of logic functions, combinational circuits, latches, flip-flops, counters,
#   registers and memories (ROM, PLA, FPGA).
# New questions in the exam's style (easy, calculator-free numericals + short theory + figure questions), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-digital-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))


# ============================================================ Chapter 6
chapter(6, "Number Systems, Codes, Logic Gates & Logic Families",
        "number systems, binary codes, logic gates, universal gates and the logic families DTL, TTL, ECL, MOS and CMOS")

Q("For the logic circuit shown, the output Y is (′ denotes complement)",
  "always 0", "always 1", "A′B′", "A + B",
  "NOR output = (A + B)′ = A′B′.\n"
  "Y = A · A′B′ = (A · A′) B′ = 0 · B′ = ==0 for every input==.\n"
  "Tip: Whenever a variable is ANDed with its own complement, the term vanishes.\n"
  "• A · A′ = 0\n• A + A′ = 1\n• NOR = OR followed by NOT", fig="g_ckt")

Q("The input waveforms A, B and the output Y of a two-input gate are shown. The gate is",
  "XNOR", "XOR", "NOR", "NAND",
  "Read the truth table from the four time slots:\n"
  "AB = 00 → Y = 1, 01 → 0, 10 → 0, 11 → 1.\n"
  "Y is 1 only when both inputs are equal → ==XNOR (equivalence) gate==.\n"
  "• XOR → 1 when inputs differ\n• XNOR → 1 when inputs are equal\n• NOR → 1 only for 00, NAND → 0 only for 11", fig="g_wave")

Q("The voltage levels of a low-power Schottky (LS) TTL gate are shown. Its HIGH-state noise margin is",
  "0.7 V", "0.4 V", "2.0 V", "1.9 V",
  "HIGH-state noise margin N_{H} = V_{OH(min)} − V_{IH(min)} = 2.7 − 2.0 = ==0.7 V==.\n"
  "(LOW-state margin N_{L} = V_{IL(max)} − V_{OL(max)} = 0.8 − 0.4 = 0.4 V.)\n"
  "• N_{H} = V_{OH(min)} − V_{IH(min)}\n• N_{L} = V_{IL(max)} − V_{OL(max)}\n• The smaller of the two is the noise margin of the gate", fig="g_levels")

Q("The CMOS circuit shown has two p-MOS transistors in parallel (to V_{DD}) and two n-MOS transistors in series (to ground). It works as a",
  "two-input NAND gate", "two-input NOR gate", "two-input AND gate", "two-input OR gate",
  "Y goes LOW only when both series n-MOS are ON, i.e. A = B = 1. For any other input, one p-MOS pulls Y HIGH.\n"
  "Output 0 only for 11 → ==NAND gate==.\n"
  "• Series n-MOS + parallel p-MOS → NAND\n• Parallel n-MOS + series p-MOS → NOR\n• The p-network is always the dual of the n-network", fig="g_cmos")

Q("In the circuit shown, both inputs of each NAND gate are joined together. The output Y is",
  "A", "A′", "0", "1",
  "A NAND gate with its inputs tied gives (A·A)′ = A′, so each stage acts as a NOT gate.\n"
  "Two inverters in cascade: Y = (A′)′ = ==A== (a buffer).\n"
  "• Tied-input NAND or NOR = NOT gate\n• Even number of inversions → original signal", fig="g_tied")

Q("The binary number 101101 is equal to the decimal number",
  "45", "43", "53", "91",
  "101101 = 32 + 0 + 8 + 4 + 0 + 1 = ==45==.\n"
  "• Place values: 32, 16, 8, 4, 2, 1\n• Add the place values where the bit is 1")

Q("The decimal number 25 in binary is",
  "11001", "10101", "11010", "10011",
  "25 = 16 + 8 + 1 → bits for 16, 8 and 1 are 1 → ==11001==.\n"
  "Check by repeated division by 2: remainders 1, 0, 0, 1, 1 (read upwards) = 11001.\n"
  "• Divide by 2 and read remainders from bottom to top")

Q("The hexadecimal number (2B)_{16} is equal to the decimal number",
  "43", "33", "29", "53",
  "(2B)_{16} = 2 × 16 + 11 = 32 + 11 = ==43==.\n"
  "• A = 10, B = 11, C = 12, D = 13, E = 14, F = 15\n• Each hex digit = 4 binary bits")

Q("The octal number (57)_{8} in binary is",
  "101111", "111101", "101011", "110111",
  "Replace each octal digit by 3 bits: 5 = 101, 7 = 111 → ==101111==.\n"
  "• Octal ↔ binary: groups of 3 bits\n• Hex ↔ binary: groups of 4 bits")

Q("The 1's complement of the binary number 10110 is",
  "01001", "01010", "10111", "01101",
  "1's complement: change every 1 to 0 and every 0 to 1 → 10110 → ==01001==.\n"
  "(2's complement = 1's complement + 1 = 01010.)\n"
  "• 1's complement → invert all bits\n• 2's complement → 1's complement + 1")

Q("The Gray code equivalent of the binary number 0110 is",
  "0101", "0110", "0011", "0100",
  "Keep the MSB; then XOR each pair of adjacent binary bits.\n"
  "0 | 0⊕1 = 1 | 1⊕1 = 0 | 1⊕0 = 1 → ==0101==.\n"
  "• Gray code: only one bit changes between successive numbers\n• Binary → Gray: g_{i} = b_{i} ⊕ b_{i+1}")

Q("The Excess-3 code of the decimal digit 7 is",
  "1010", "0111", "1001", "1011",
  "Excess-3 = BCD of (digit + 3) = BCD of 10 → 1010.\n"
  "So the Excess-3 code of 7 is ==1010==.\n"
  "• Excess-3 = 8421 BCD + 0011\n• It is a non-weighted, self-complementing code")

Q("A logic family has a propagation delay of 5 ns and a power dissipation of 12 mW per gate. Its speed–power product is",
  "60 pJ", "2.4 pJ", "17 pJ", "60 nJ",
  "Speed–power product = t_{pd} × P_{D} = 5 ns × 12 mW = ==60 pJ==.\n"
  "(ns × mW = 10^{−9} × 10^{−3} = 10^{−12} J = pJ)\n"
  "• Speed–power product is the figure of merit of a logic family\n• Lower value → better family")

Q("An LS-TTL output can sink 8 mA in the LOW state. Each LS-TTL input supplies 0.4 mA when LOW. The LOW-state fan-out is",
  "20", "10", "32", "8",
  "Fan-out (LOW) = I_{OL(max)}/I_{IL(max)} = 8 mA/0.4 mA = ==20==.\n"
  "• Fan-out is the smaller of the HIGH-state and LOW-state values\n• Exceeding it corrupts the logic levels")

Q("For a gate, t_{PHL} = 10 ns and t_{PLH} = 14 ns. Its average propagation delay is",
  "12 ns", "24 ns", "4 ns", "14 ns",
  "t_{pd} = (t_{PHL} + t_{PLH})/2 = (10 + 14)/2 = ==12 ns==.\n"
  "• t_{PHL}: output HIGH → LOW delay\n• t_{PLH}: output LOW → HIGH delay")

Q("The minimum number of bits needed to represent the decimal number 100 in binary is",
  "7", "6", "8", "3",
  "2^{6} = 64 < 100 ≤ 127 = 2^{7} − 1 → ==7 bits== (100 = 1100100).\n"
  "• n bits represent 0 to 2^{n} − 1")

Q("The minimum number of two-input NOR gates needed to realise a two-input AND gate is",
  "3", "2", "4", "5",
  "AND = (A′ + B′)′. Two NOR gates with tied inputs give A′ and B′; a third NOR gives (A′ + B′)′ = AB.\n"
  "Total = ==3 NOR gates==.\n"
  "• NOR → NOT: 1, OR: 2, AND: 3\n• NAND → NOT: 1, AND: 2, OR: 3")

Q("A positive-logic AND gate, when used with negative logic, works as",
  "an OR gate", "a NAND gate", "an AND gate", "a NOR gate",
  "Changing positive logic to negative logic complements all inputs and outputs. By De Morgan's theorem, AND becomes ==OR==.\n"
  "• Positive-logic AND ≡ negative-logic OR\n• Positive-logic NAND ≡ negative-logic NOR")

Q("A two-input OR gate has one input permanently held HIGH. Its output is",
  "always HIGH", "always LOW", "equal to the other input", "the complement of the other input",
  "A + 1 = 1 for any A → the output is ==always HIGH (1)==.\n"
  "• A + 1 = 1, A + 0 = A\n• A · 0 = 0, A · 1 = A")

Q("A tri-state (three-state) logic output can be in",
  "HIGH, LOW or high-impedance state", "HIGH, LOW or undefined state",
  "HIGH, LOW or short-circuit state", "only HIGH or LOW state",
  "When the enable input is inactive, the output is disconnected (floating) → ==HIGH, LOW or high-impedance (Z)==.\n"
  "Used to share a common data bus among many devices.\n"
  "• Tri-state → bus connection\n• Open-collector → wired-AND connection")

Q("Which of the following codes is self-complementing?",
  "Excess-3 code", "8421 BCD code", "Gray code", "ASCII code",
  "In a self-complementing code, the 9's complement of a digit is got by simply inverting its bits.\n"
  "Example (Excess-3): 2 = 0101, 7 = 1010 → bits inverted. So ==Excess-3== is self-complementing.\n"
  "• 2421 and Excess-3 are self-complementing\n• 8421 BCD is not")

Q("Which of the following is NOT a valid 8421 BCD code?",
  "1100", "1001", "0111", "0000",
  "BCD uses only 0000 to 1001 (0 to 9). The six codes 1010 to 1111 are invalid, so ==1100== is not a valid BCD code.\n"
  "• Valid BCD: 0000–1001\n• 6 invalid combinations: 1010–1111")

Q("The Hamming code is used for",
  "detecting and correcting single-bit errors", "only data compression",
  "converting binary to decimal", "detecting errors only, never correcting them",
  "Hamming code adds parity bits at positions 1, 2, 4, 8 … so that a single-bit error can be located and ==corrected== (and detected).\n"
  "• Parity bit → detects single error only\n• Hamming code → detects and corrects single error")

Q("The 'totem-pole' output stage is a feature of",
  "TTL", "ECL", "CMOS", "DTL",
  "Standard ==TTL== uses a totem-pole output: one transistor above the other, giving low output impedance in both states and fast switching.\n"
  "• Totem-pole outputs must not be wired together\n• For wired-AND use open-collector TTL")

Q("If an input of a standard TTL gate is left unconnected (floating), it behaves as",
  "logic HIGH", "logic LOW", "high-impedance", "an undefined, oscillating input",
  "A floating TTL input cannot draw emitter current, so the gate treats it as ==logic HIGH==.\n"
  "Good practice: tie unused inputs to V_{CC} through a resistor, or to a used input.\n"
  "• Floating TTL input → HIGH\n• Floating CMOS input → undefined, must never be left open")

Q("Unused inputs of a CMOS gate must not be left open because",
  "they can pick up noise or static charge and cause false switching and high current",
  "CMOS inputs draw a large current when open", "the supply voltage will drop to zero",
  "an open CMOS input is always read as LOW",
  "CMOS inputs have very high impedance, so an open input floats; it can ==pick up noise or static charge==, switch falsely and turn both transistors partly ON (more current).\n"
  "• Tie unused CMOS inputs to V_{DD} or ground\n• Handle CMOS ICs with anti-static care")

Q("The power dissipation of a CMOS gate increases mainly with",
  "the switching frequency", "the fan-in", "the temperature only", "the number of unused inputs",
  "CMOS static power is almost zero; the dynamic power P = C V_{DD}^{2} f rises in proportion to the ==switching frequency==.\n"
  "• P_{dynamic} = C V_{DD}^{2} f\n• CMOS: lowest power at low frequency")

Q("In ECL, the voltage difference between logic 1 (−0.9 V) and logic 0 (−1.75 V) is only about",
  "0.85 V", "5 V", "3.3 V", "2.4 V",
  "Logic swing = −0.9 − (−1.75) = ==0.85 V==.\n"
  "The small swing and non-saturating transistors make ECL the fastest family, but its noise margin is small and power is high.\n"
  "• ECL: negative supply (−5.2 V), small swing\n• ECL has both OR and NOR outputs")

Q("The main drawback of diode–transistor logic (DTL) is its",
  "slow switching speed", "very high noise sensitivity", "need for a negative supply", "inability to make NAND gates",
  "In DTL the output transistor saturates and its stored charge leaves slowly through a resistor, so DTL has ==low speed== (large propagation delay).\n"
  "TTL replaced the input diodes with a multi-emitter transistor to make it faster.\n"
  "• DTL basic gate → NAND\n• Speed order: ECL > TTL > DTL")

Q("An NMOS logic gate (with a MOSFET load) dissipates more power than a CMOS gate because",
  "current flows from V_{DD} to ground through the load whenever the output is LOW",
  "its supply voltage is always higher", "it uses bipolar transistors", "its inputs draw a large gate current",
  "In NMOS logic the load transistor is always ON, so when the pull-down is ON (output LOW) a ==steady current flows from V_{DD} to ground==.\n"
  "In CMOS one transistor of each pair is always OFF, so there is no static current.\n"
  "• NMOS → static power when output LOW\n• CMOS → almost no static power")


# ============================================================ Chapter 7
chapter(7, "Boolean Algebra, K-Map Simplification & Combinational Circuits",
        "Boolean laws, De Morgan's theorems, SOP and POS forms, Karnaugh maps, adders, subtractors, multiplexers, demultiplexers, encoders, decoders, comparators and parity circuits")

Q("The Karnaugh map of F(A, B, C, D) is shown. The minimal sum-of-products expression is (′ denotes complement)",
  "A′B′ + BD", "A′B′ + AB", "B′ + D", "A′ + BD",
  "Quad 1 → the whole top row (AB = 00) = A′B′.\n"
  "Quad 2 → the 2 × 2 block in rows 01, 11 and columns 01, 11 → B = 1, D = 1 = BD.\n"
  "F = ==A′B′ + BD==.\n"
  "• Group of 4 cells removes 2 variables\n• Make each group as large as possible", fig="k_map4")

Q("The K-map of F(A, B, C) is shown, where X marks a don't-care. Using the don't-cares, the minimal expression is",
  "C′", "A′C′", "A′", "B′C′",
  "Treat both X cells as 1. Then columns BC = 00 and BC = 10 (which are adjacent – the map wraps round) form a quad.\n"
  "In those cells C = 0 → F = ==C′==.\n"
  "Tip: Use a don't-care as 1 only when it makes a bigger group.\n"
  "• Don't-care X may be taken as 0 or 1\n• The first and last columns of a K-map are adjacent", fig="k_map3")

Q("For the 4 : 1 multiplexer shown (S_{1} = A is the MSB), the output Y is",
  "A′B′ + AB", "A′B + AB′", "A + B", "AB",
  "Y = I_{0}A′B′ + I_{1}A′B + I_{2}AB′ + I_{3}AB with I_{0} = 1, I_{1} = 0, I_{2} = 0, I_{3} = 1.\n"
  "Y = ==A′B′ + AB== (the XNOR function).\n"
  "• Each data input is selected by one minterm of the select lines\n• A 2ⁿ : 1 MUX can realise any n-variable function", fig="m_mux")

Q("In the circuit shown, outputs 3, 5, 6 and 7 of a 3-to-8 decoder (A = MSB) are ORed. The output F is",
  "AB + BC + CA", "A ⊕ B ⊕ C", "ABC", "A + B + C",
  "F = Σm(3, 5, 6, 7) = A′BC + AB′C + ABC′ + ABC.\n"
  "This is 1 whenever two or more inputs are 1 → F = ==AB + BC + CA== (majority function, the carry of a full adder).\n"
  "• Decoder + OR gate → any SOP function\n• Full-adder carry = AB + BC + CA", fig="d_dec")

Q("In the circuit shown, the output of an XOR gate is passed through a NOT gate. The output Y is 1 when",
  "A = B", "A ≠ B", "A = 1 and B = 0", "both A and B are 0 only",
  "Y = (A ⊕ B)′ = A ⊙ B, which is 1 when ==A = B==.\n"
  "So this circuit is a 1-bit equality comparator.\n"
  "• XNOR = equality detector\n• For n bits, AND the XNOR outputs of each bit pair", fig="a_cmp")

Q("The Boolean expression AB + A′B + AB′ simplifies to",
  "A + B", "AB", "A ⊕ B", "1",
  "AB + A′B = B(A + A′) = B. So the expression = B + AB′ = (B + A)(B + B′) = ==A + B==.\n"
  "(It is 1 for every input except A = B = 0 → OR gate.)\n"
  "• A + A′ = 1\n• B + AB′ = A + B")

Q("The Boolean expression A + AB + ABC simplifies to",
  "A", "AB", "A + BC", "ABC",
  "By absorption, A + AB = A, and A + ABC = A. So the expression = ==A==.\n"
  "• Absorption: A + AB = A\n• A(A + B) = A")

Q("The Boolean expression (A + B)(A′ + C) simplifies to",
  "AC + A′B", "AB + C", "A + C", "AC + B",
  "Multiply out: AA′ + AC + A′B + BC = AC + A′B + BC.\n"
  "BC is the consensus term of AC and A′B, so it is redundant → ==AC + A′B==.\n"
  "• Consensus theorem: AB + A′C + BC = AB + A′C\n• AA′ = 0")

Q("The value of A ⊕ A′ is",
  "1", "0", "A", "A′",
  "The two inputs are always different, so XOR gives ==1==.\n"
  "• A ⊕ 0 = A, A ⊕ 1 = A′\n• A ⊕ A = 0, A ⊕ A′ = 1")

Q("The complement of the expression AB + C is",
  "(A′ + B′)C′", "A′B′ + C′", "A′B′C′", "(A′ + B′) + C′",
  "By De Morgan: (AB + C)′ = (AB)′ · C′ = ==(A′ + B′)C′==.\n"
  "• (X + Y)′ = X′Y′\n• (XY)′ = X′ + Y′")

Q("By De Morgan's theorem, (ABC)′ is equal to",
  "A′ + B′ + C′", "A′B′C′", "A + B + C", "(A + B)′C′",
  "The complement of a product is the sum of the complements → ==A′ + B′ + C′==.\n"
  "• Break the bar, change the sign\n• (A + B + C)′ = A′B′C′")

Q("The two-variable function F(A, B) = Σm(0, 1, 2) is equal to",
  "A′ + B′", "A + B", "A′B′", "AB",
  "F is 0 only for minterm 3 (A = B = 1), so F = (AB)′ = ==A′ + B′== (the NAND function).\n"
  "• List the missing minterm to see the gate quickly")

Q("In a 4-variable K-map, a group of 8 adjacent 1s (an octet) eliminates",
  "3 variables", "2 variables", "4 variables", "1 variable",
  "A group of 2^{k} cells eliminates k variables. Octet = 2^{3} → ==3 variables== removed, leaving a single literal.\n"
  "• Pair → 1 variable, quad → 2, octet → 3")

Q("An essential prime implicant is a prime implicant that",
  "covers at least one minterm not covered by any other prime implicant",
  "covers only don't-care cells", "contains all the variables of the function", "can always be left out of the final expression",
  "An essential prime implicant ==covers at least one minterm that no other prime implicant covers==, so it must appear in the minimal expression.\n"
  "• Prime implicant → the largest possible group\n• Essential PIs are always included")

Q("A two-level sum-of-products expression can be realised directly using only",
  "NAND gates (NAND–NAND)", "NOR gates (NOR–NOR)", "XOR gates", "NOT gates",
  "AND–OR = ==NAND–NAND== (apply De Morgan to the OR stage).\n"
  "Likewise a product-of-sums (OR–AND) = NOR–NOR.\n"
  "• SOP → NAND–NAND\n• POS → NOR–NOR")

Q("A static-1 hazard in a two-level AND–OR circuit can be removed by",
  "adding the redundant (consensus) term to the expression", "removing all NOT gates",
  "using only XOR gates", "reducing the supply voltage",
  "A static hazard appears when moving between two adjacent 1-groups that do not overlap. ==Adding the consensus (redundant) term== covers the move and removes the glitch.\n"
  "• Hazard → unwanted momentary glitch\n• Cure → overlap the K-map groups")

Q("The borrow output of a full subtractor (A − B − B_{in}) is",
  "A′B + A′B_{in} + BB_{in}", "AB + AB_{in} + BB_{in}", "A ⊕ B ⊕ B_{in}", "A′B′B_{in}",
  "Borrow occurs when (B + B_{in}) is greater than A: ==Bout = A′B + A′B_{in} + BB_{in}==.\n"
  "Difference = A ⊕ B ⊕ B_{in} (same as the sum of a full adder).\n"
  "• Half-subtractor borrow = A′B\n• Full-subtractor borrow uses A′ where the full-adder carry uses A")

Q("A 4-bit ripple-carry adder uses full adders, each with a carry delay of 10 ns. The worst-case time for the carry to pass through is",
  "40 ns", "10 ns", "20 ns", "80 ns",
  "The carry ripples through all 4 stages one after another → 4 × 10 = ==40 ns==.\n"
  "• Ripple-carry delay ∝ number of bits\n• Carry look-ahead adder removes this delay")

Q("The main advantage of a carry look-ahead adder over a ripple-carry adder is",
  "higher speed, since all carries are generated at the same time", "fewer gates",
  "lower power consumption", "it needs no full adders at all",
  "It produces every carry directly from the generate (G = AB) and propagate (P = A ⊕ B) terms, so it is ==much faster==, at the cost of more gates.\n"
  "• C_{i+1} = G_{i} + P_{i}C_{i}\n• Speed ↑, hardware ↑")

Q("The minimum number of two-input NAND gates required to build a half adder is",
  "5", "4", "6", "3",
  "XOR (sum) needs 4 NAND gates; the first of these already gives (AB)′, and one more NAND used as an inverter gives the carry AB.\n"
  "Total = ==5 NAND gates==.\n"
  "• XOR from NAND → 4 gates\n• Half adder from NAND → 5 gates")

Q("The minimum number of 2 : 1 multiplexers needed to build an 8 : 1 multiplexer is",
  "7", "4", "8", "3",
  "Tree: 4 MUXes in the first level, 2 in the second and 1 in the last → 4 + 2 + 1 = ==7==.\n"
  "• For N : 1 using 2 : 1 MUXes → N − 1 units")

Q("The number of 3-to-8 decoders (each with an enable input) needed to build a 4-to-16 decoder is",
  "2", "4", "3", "1",
  "16 outputs ÷ 8 per decoder = ==2 decoders==. The MSB drives the enable of one decoder directly and of the other through an inverter.\n"
  "• Enable input helps expand decoders\n• n-to-2ⁿ decoder → 2ⁿ outputs")

Q("An octal-to-binary (8-line to 3-line) encoder has",
  "8 inputs and 3 outputs", "3 inputs and 8 outputs", "8 inputs and 8 outputs", "4 inputs and 3 outputs",
  "An encoder is the opposite of a decoder: 2ⁿ inputs → n outputs. Octal: ==8 inputs and 3 outputs==.\n"
  "• Encoder → 2ⁿ to n\n• Decoder → n to 2ⁿ")

Q("A 1-to-16 demultiplexer needs",
  "4 select lines", "16 select lines", "8 select lines", "2 select lines",
  "2^{4} = 16 → ==4 select lines==.\n"
  "• A DEMUX is a data distributor (one input → many outputs)\n• A DEMUX with its data input used as enable works as a decoder")

Q("The output of a combinational circuit depends on",
  "the present inputs only", "the present inputs and the previous outputs",
  "the clock only", "the past inputs only",
  "A combinational circuit has no memory, so its output depends on ==the present inputs only==.\n"
  "Sequential circuits depend on present inputs and stored (past) state.\n"
  "• Examples: adder, MUX, decoder, comparator\n• No feedback, no clock")

Q("The odd-parity bit to be added to the data word 1011001 is",
  "1", "0", "10", "not needed",
  "Number of 1s in 1011001 = 4 (even). For odd parity the total must be odd, so the parity bit is ==1==.\n"
  "• Odd parity → total number of 1s odd\n• Parity generators and checkers use XOR gates")

Q("A BCD-to-7-segment decoder lights segments a, b and c of a common-cathode display. The digit shown is",
  "7", "1", "4", "3",
  "a = top bar, b and c = right-hand vertical bars → the digit ==7==.\n"
  "(1 = b, c only; 4 = b, c, f, g; 3 = a, b, c, d, g.)\n"
  "• Common cathode → segments lit by logic 1\n• Common anode → segments lit by logic 0")

Q("A multiplexer is also known as a",
  "data selector", "data distributor", "code converter", "parallel adder",
  "A multiplexer selects one of many inputs and sends it to one output → ==data selector==.\n"
  "A demultiplexer is called a data distributor.\n"
  "• MUX: many → one\n• DEMUX: one → many")

Q("A 2-bit magnitude comparator compares A = A_{1}A_{0} with B = B_{1}B_{0}. The number of outputs it has is",
  "3", "2", "4", "1",
  "It gives ==3 outputs==: A > B, A = B and A < B.\n"
  "• Equality uses XNOR gates\n• A > B for 1 bit = AB′, A < B = A′B")

Q("A full adder can be built using",
  "two half adders and one OR gate", "two half adders only",
  "one half adder and one AND gate", "three half adders",
  "First half adder adds A and B; the second adds C_{in} to that sum. The two carries are combined by an OR gate → ==2 half adders + 1 OR gate==.\n"
  "• Sum = A ⊕ B ⊕ C_{in}\n• Carry = AB + C_{in}(A ⊕ B)")


# ============================================================ Chapter 8
chapter(8, "Latches, Flip-Flops, Counters, Registers & Memories",
        "latches, SR, JK, D and T flip-flops, triggering, conversions, asynchronous and synchronous counters, ring and Johnson counters, shift registers and memories (RAM, ROM, PLA, PAL and FPGA)")

Q("The latch shown is built with two NAND gates and has active-low inputs S̄ and R̄. The input condition that is not allowed is",
  "S̄ = 0, R̄ = 0", "S̄ = 1, R̄ = 1", "S̄ = 0, R̄ = 1", "S̄ = 1, R̄ = 0",
  "With S̄ = R̄ = 0, both NAND outputs become 1, so Q = Q̄ = 1 — this breaks the rule that Q and Q̄ are complements. So ==S̄ = R̄ = 0== is forbidden.\n"
  "S̄ = R̄ = 1 is the 'no change' (hold) condition.\n"
  "• NAND latch: forbidden 00, hold 11\n• NOR latch: forbidden 11, hold 00", fig="f_srnand")

Q("The clock and D inputs of a positive-edge-triggered D flip-flop are shown. The values of Q just after edges 1, 2, 3 and 4 are",
  "1, 1, 0, 1", "1, 0, 0, 1", "0, 1, 1, 0", "1, 1, 1, 1",
  "A D flip-flop copies D at each rising clock edge.\n"
  "D at edge 1 = 1, edge 2 = 1, edge 3 = 0, edge 4 = 1 → Q = ==1, 1, 0, 1==.\n"
  "Tip: Look only at the instant of the edge; changes of D between edges do not matter.\n"
  "• Q_{n+1} = D\n• Edge-triggered → samples input only at the clock edge", fig="f_dwave")

Q("In the 3-flip-flop counter shown, the complement output of the last flip-flop is fed back to the D input of the first. The number of distinct states is",
  "6", "3", "8", "4",
  "This is a Johnson (twisted-ring) counter. With n flip-flops it has 2n states → 2 × 3 = ==6 states== (MOD-6).\n"
  "Sequence: 000 → 100 → 110 → 111 → 011 → 001 → 000.\n"
  "• Ring counter: n states\n• Johnson counter: 2n states", fig="f_john")

Q("The state diagram of a counter is shown (state 11 is unused). If the clock frequency is 30 kHz, the frequency at Q_{1} is",
  "10 kHz", "15 kHz", "7.5 kHz", "30 kHz",
  "The counter goes 00 → 01 → 10 → 00, so it has 3 states → it is a MOD-3 counter.\n"
  "A MOD-N counter divides the clock by N: 30/3 = ==10 kHz==.\n"
  "• Number of states in the loop = modulus\n• f_{out} = f_{clk}/N", fig="f_state")

Q("The memory chip shown has 12 address lines and 8 data lines. Its capacity is",
  "4K × 8 (32 768 bits)", "12 × 8 (96 bits)", "8K × 12", "1K × 8 (8192 bits)",
  "Number of locations = 2^{12} = 4096 = 4K; each location stores 8 bits.\n"
  "Capacity = ==4K × 8 = 32 768 bits (4 KB)==.\n"
  "• Locations = 2^{address lines}\n• Word size = number of data lines", fig="f_mem")

Q("A MOD-16 counter is driven by a 32 kHz clock. The frequency at the output of its last flip-flop is",
  "2 kHz", "16 kHz", "4 kHz", "512 kHz",
  "f_{out} = f_{clk}/16 = 32/16 = ==2 kHz==.\n"
  "• Each flip-flop divides by 2\n• 4 flip-flops → ÷16")

Q("The minimum number of flip-flops needed to build a MOD-20 counter is",
  "5", "4", "20", "10",
  "Choose the smallest n with 2^{n} ≥ 20: 2^{4} = 16 (too small), 2^{5} = 32 → ==5 flip-flops==.\n"
  "• n flip-flops → up to 2^{n} states")

Q("A 4-bit ripple counter uses flip-flops with a propagation delay of 12.5 ns each. Its maximum clock frequency is",
  "20 MHz", "80 MHz", "40 MHz", "10 MHz",
  "Total delay = 4 × 12.5 = 50 ns.\n"
  "f_{max} = 1/50 ns = ==20 MHz==.\n"
  "• Ripple counter: f_{max} = 1/(n t_{pd})\n• More bits → lower f_{max}")

Q("A 4-bit synchronous counter uses flip-flops with a delay of 15 ns and AND gates with a delay of 5 ns. Its maximum clock frequency is",
  "50 MHz", "66.7 MHz", "12.5 MHz", "200 MHz",
  "In a synchronous counter the delays do not add for every stage: T_{min} = t_{FF} + t_{gate} = 15 + 5 = 20 ns.\n"
  "f_{max} = 1/20 ns = ==50 MHz==.\n"
  "• Synchronous: f_{max} = 1/(t_{FF} + t_{gate})\n• Does not depend on the number of bits")

Q("The number of 1K × 4 memory chips needed to build a 2K × 8 memory is",
  "4", "2", "8", "16",
  "Chips for more locations: 2K/1K = 2. Chips for a wider word: 8/4 = 2.\n"
  "Total = 2 × 2 = ==4 chips==.\n"
  "• Number of chips = (required capacity)/(chip capacity)\n• Word expansion → chips in parallel; location expansion → decoder selects chips")

Q("A 2K × 8 memory needs",
  "11 address lines and 8 data lines", "8 address lines and 11 data lines",
  "16 address lines and 8 data lines", "2 address lines and 8 data lines",
  "2K = 2 × 1024 = 2^{11} locations → 11 address lines; 8 bits per location → 8 data lines.\n"
  "Answer: ==11 address lines and 8 data lines==.\n"
  "• 1K → 10 lines, 2K → 11, 4K → 12, 8K → 13")

Q("A 256 × 4 memory stores a total of",
  "1024 bits", "256 bits", "260 bits", "64 bits",
  "Total bits = locations × word size = 256 × 4 = ==1024 bits== (1 Kbit).\n"
  "It needs 8 address lines (2^{8} = 256) and 4 data lines.\n"
  "• Capacity = locations × bits per location\n• 1 Kbit = 1024 bits")

Q("A 5-flip-flop ring counter is driven by a 100 kHz clock. The frequency of the waveform at each flip-flop output is",
  "20 kHz", "50 kHz", "3.125 kHz", "10 kHz",
  "A ring counter with 5 flip-flops has 5 states, so it divides by 5: 100/5 = ==20 kHz==.\n"
  "• Ring counter: N flip-flops → MOD-N\n• Only one flip-flop is 1 at any time")

Q("A 4-bit shift register holds 1100. After one shift to the right (0 entering at the MSB), it holds",
  "0110", "1000", "1001", "0011",
  "Every bit moves one place right: 1100 → ==0110==.\n"
  "1100 = 12 and 0110 = 6, so one right shift divides by 2.\n"
  "• Shift right → ÷2\n• Shift left → ×2")

Q("A 3-bit binary up counter starts at 000. After 10 clock pulses its output is",
  "010", "001", "101", "000",
  "A 3-bit counter has 8 states and repeats after 8 pulses. 10 mod 8 = 2 → ==010==.\n"
  "• After N pulses, count = N mod (number of states)")

Q("A decade (BCD) counter starts at 0000. After 13 clock pulses its output is",
  "0011", "1101", "0001", "0100",
  "The decade counter has 10 states (0 to 9). 13 mod 10 = 3 → ==0011==.\n"
  "• Decade counter: 0000 → 1001 → back to 0000\n• It is a MOD-10 counter with 4 flip-flops")

Q("The characteristic equation of a D flip-flop is",
  "Q_{n+1} = D", "Q_{n+1} = D′", "Q_{n+1} = D ⊕ Q_{n}", "Q_{n+1} = DQ_{n}",
  "The next state is simply the D input at the clock edge → ==Q_{n+1} = D==.\n"
  "• SR: Q_{n+1} = S + R′Q_{n} (SR = 0)\n• T: Q_{n+1} = T ⊕ Q_{n}")

Q("A D flip-flop is converted into a T flip-flop by connecting its D input to",
  "T ⊕ Q", "T · Q", "T + Q", "T′",
  "A T flip-flop needs Q_{n+1} = T ⊕ Q_{n}. Since Q_{n+1} = D, connect ==D = T ⊕ Q==.\n"
  "• D → T: D = T ⊕ Q\n• JK → T: J = K = T")

Q("A JK flip-flop is converted into a D flip-flop by making",
  "J = D and K = D′", "J = K = D", "J = D′ and K = D", "J = 1 and K = D",
  "With ==J = D and K = D′==: D = 1 → J = 1, K = 0 → set; D = 0 → J = 0, K = 1 → reset. So Q_{n+1} = D.\n"
  "• An inverter between J and K makes a D flip-flop")

Q("The set-up time of a flip-flop is the minimum time for which",
  "the data input must be stable before the active clock edge", "the data input must be stable after the clock edge",
  "the clock must stay HIGH", "the output takes to change after the clock edge",
  "Set-up time t_{s}: data must be steady ==before the clock edge==.\n"
  "Hold time t_{h}: data must stay steady after the edge.\n"
  "• Violating t_{s} or t_{h} can make the output unpredictable (metastable)")

Q("The race-around condition occurs in a level-triggered JK flip-flop when",
  "J = K = 1 and the clock pulse width is longer than the propagation delay",
  "J = K = 0", "J = 1, K = 0 with a very short clock pulse", "the clock frequency is very low and J = K = 0",
  "With ==J = K = 1==, the output toggles; if the clock stays HIGH longer than the propagation delay, it toggles again and again during one pulse — this is race-around.\n"
  "Cures: master-slave or edge-triggered flip-flop, or a pulse narrower than t_{pd}.\n"
  "• Condition: t_{p} > t_{pd} with J = K = 1")

Q("In an asynchronous (ripple) counter made of negative-edge-triggered flip-flops, the counter counts DOWN when the clock of each stage is taken from",
  "the Q′ output of the previous stage", "the Q output of the previous stage",
  "the common clock line", "the output of the last stage",
  "Negative-edge flip-flops: taking the next clock from Q gives an UP counter; taking it from ==Q′== gives a DOWN counter.\n"
  "(For positive-edge flip-flops it is the other way round.)\n"
  "• −ve edge: Q → up, Q′ → down\n• +ve edge: Q → down, Q′ → up")

Q("A universal shift register can",
  "shift left, shift right and load data in parallel", "only shift right",
  "only load data in parallel", "only shift data serially to the left",
  "A universal shift register (e.g. 74194) can ==shift left, shift right, load in parallel and hold==, chosen by mode-select inputs.\n"
  "• SISO, SIPO, PISO, PIPO are the basic register types")

Q("A counter that enters an unused state and keeps cycling among unused states, never returning to the main sequence, is said to suffer from",
  "lock-out", "race-around", "glitching", "metastability",
  "This is called ==lock-out==. It is avoided by designing the counter so that every unused state leads back to a valid state (self-starting counter).\n"
  "• Self-starting counter → no lock-out")

Q("A static RAM (SRAM) cell stores each bit in",
  "a flip-flop (latch), so it needs no refreshing", "a capacitor that must be refreshed often",
  "a fuse that is blown once", "a floating gate erased by ultraviolet light",
  "An SRAM cell is a ==flip-flop (latch) of 4–6 transistors==; it keeps its data as long as power is on, without refresh.\n"
  "It is faster but less dense than DRAM, so it is used for cache memory.\n"
  "• SRAM and DRAM are both volatile\n• DRAM: 1 transistor + 1 capacitor per bit")

Q("An EPROM is erased by",
  "exposing it to ultraviolet light", "applying an electrical signal to each byte",
  "removing the supply voltage", "it can never be erased",
  "EPROM chips have a quartz window; ==ultraviolet light== erases the whole chip.\n"
  "EEPROM (E²PROM) and flash memory are erased electrically.\n"
  "• Mask ROM → programmed by the manufacturer\n• PROM → programmed once by the user (fuses)")

Q("A 16 × 4 ROM can be used to realise any combinational circuit having",
  "4 inputs and 4 outputs", "16 inputs and 4 outputs", "4 inputs and 16 outputs", "2 inputs and 8 outputs",
  "16 locations → 4 address lines → ==4 inputs==; 4 bits per word → 4 outputs. The ROM simply stores the truth table.\n"
  "• ROM = fixed AND array (decoder) + programmable OR array\n• 2ⁿ × m ROM → n inputs, m outputs")

Q("Most FPGAs store their configuration in SRAM cells. Therefore an FPGA",
  "loses its configuration at power-off and is reloaded from a memory at power-on",
  "can be programmed only once", "keeps its program even without power",
  "cannot be reprogrammed after manufacture",
  "SRAM is volatile, so an SRAM-based FPGA ==loses its configuration when power is removed== and loads it again from an external (flash/PROM) memory at power-on.\n"
  "• FPGA = CLBs + programmable interconnects + I/O blocks\n• It can be reprogrammed many times")

Q("A Mask ROM is programmed",
  "by the manufacturer during fabrication", "by the user with a PROM programmer",
  "by exposing it to ultraviolet light", "electrically by the user, byte by byte",
  "In a Mask ROM, the data pattern is built into the chip with a photomask ==during manufacture==; it cannot be changed later.\n"
  "• Economical only for very large production quantities")

Q("On the clock input of a flip-flop symbol, a small triangle with a bubble (circle) in front of it means the flip-flop is",
  "negative-edge triggered", "positive-edge triggered", "level triggered (HIGH)", "not clocked",
  "Triangle = edge-triggered; bubble = active on the falling edge → ==negative-edge triggered== (1 → 0 transition).\n"
  "• Triangle only → positive edge (0 → 1)\n• No triangle → level-triggered latch")
# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-digital-ch.py"))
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
    tid = "tnpsc-ae-digital-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Analog & Digital Electronics · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Digital Electronics, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-digital-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
