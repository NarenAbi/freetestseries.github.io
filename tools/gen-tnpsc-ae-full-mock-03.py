# Generates data/tnpsc-ae-full-mock-03.js: Full Mock Test 3 (TNPSC AE Electrical, Code 400 pattern).
# Modelled question by question on the 2025 paper (same areas, order and styles, including the
# diagram questions), with changed numbers or the reverse ask — never the identical question.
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

# ============================================================ 1. DSP & Communication (5)
section("DSP & Communication")
Q("The magnitude response of a Butterworth filter is",
  "Maximally flat in the pass band and monotonic", "Equiripple in the pass band", "Equiripple in both pass and stop bands", "Flat in the stop band only",
  "Butterworth: |H|^{2} = 1/(1 + (Ω/Ω_{c})^{2N}) → ==maximally flat, monotonic== (no ripple anywhere).\n• Minimum pass-band magnitude = 1/√(1 + ε^{2}).\n• Larger N → sharper roll-off (−20N dB/decade).")
Q("In a type-II (inverse) Chebyshev filter, the magnitude response is",
  "Monotonic in the pass band and equiripple in the stop band", "Equiripple in the pass band and monotonic in the stop band",
  "Equiripple in both bands", "Monotonic in both bands",
  "Type I Chebyshev: ripple in the pass band. ==Type II: flat pass band, ripple in the stop band.==\n• Elliptic filter: ripple in both bands, sharpest transition for a given order.\n• For the same specs, order: Butterworth > Chebyshev > Elliptic.")
Q("The fundamental period of the continuous-time signal x(t) = cos 40πt is",
  "1/20 s", "1/40 s", "20 s", "1/80 s",
  "ω_{0} = 40π = 2πf → f = 20 Hz → T = 1/f = ==1/20 s (50 ms)==.\n• A sum of sinusoids is periodic only if the ratio of their periods is rational.")
Q("Which of the following is a non-linear (angle) modulation?",
  "Frequency modulation", "DSB-SC", "SSB-SC", "Conventional AM",
  "In AM, DSB and SSB the carrier merely translates the message spectrum (linear modulation). ==FM/PM vary the carrier angle== — non-linear, with theoretically infinite sidebands.\n• Carson's rule: BW ≈ 2(Δf + f_{m}).")
Q("DTMF tone detection is efficiently done with the Goertzel algorithm because it",
  "Computes only the few DFT bins needed (the 8 DTMF frequencies)", "Computes the complete FFT faster", "Uses an IIR filter design by bilinear transformation", "Needs no multiplication",
  "DTMF detection needs only ==selected DFT points==; Goertzel computes each bin with a simple 2nd-order recursion, cheaper than a full FFT.\n• DTMF uses 4 low (697–941 Hz) + 4 high (1209–1633 Hz) tones.")

# ============================================================ 2. Microprocessors (5)
section("Microprocessors")
Q("After the 8085 instructions MVI A, 0FH; CMA; INR A are executed, the accumulator contains",
  "F1H", "F0H", "10H", "0FH",
  "MVI A, 0FH → A = 0FH. CMA (complement) → A = F0H. INR A → A = ==F1H==.\n• CMA affects no flags; INR affects all flags except CY.\n• To clear A and CY together: XRA A.")
Q("Using one master and eight slave 8259 interrupt controllers in cascade, the maximum number of interrupt inputs is",
  "64", "8", "16", "72",
  "Each 8259 handles 8 IRQs. With 8 slaves on the 8 master inputs: 8 × 8 = ==64== interrupts.\n• 8253/8254: 3 × 16-bit counters. 8255: 3 ports (24 I/O lines). 8257: 4-channel DMA. 8279: keyboard/display.")
Q("The opcode-fetch machine cycle of the 8085 normally takes",
  "4 T-states", "3 T-states", "6 T-states", "1 T-state",
  "Instruction cycle = fetch → decode → execute. ==Opcode fetch: 4 T-states== (6 for some instructions such as CALL, PUSH). Memory read/write and I/O read/write: 3 T-states each.")
Q("The 8085 instructions JMP, CALL and RET belong to the",
  "Branching group", "Data transfer group", "Logical group", "Machine control group",
  "8085 instruction set has ==5 functional groups==: data transfer, arithmetic, logical, branching, machine control (HLT, NOP, EI, DI, SIM, RIM).")
Q("For a DMA transfer, the 8085 uses the pins",
  "HOLD and HLDA", "INTR and INTA", "READY and RESET IN", "SID and SOD",
  "The DMA controller (8257, 4 channels) raises ==HOLD==; the CPU finishes the current cycle, floats its buses and answers with ==HLDA==.\n• INTR/INTA: interrupts. SID/SOD: serial data.")

# ============================================================ 3. Power Systems (30)
section("Power Systems")
Q("Merz-Price protection works on the principle of",
  "Circulating current (current balance)", "Voltage balance only", "Distance (impedance) measurement", "Time-graded overcurrent",
  "Merz-Price is the ==circulating-current differential== scheme. Translay is a ==voltage-balance== (opposed-voltage) system used for feeders.\n• Differential relays need matched CTs; biasing avoids tripping on CT mismatch.")
Q("In a system the inductance and capacitance up to the breaker location are 0.1 H and 0.025 μF. The resistance across the breaker contacts for critical damping of the restriking voltage is",
  "1000 Ω", "2000 Ω", "500 Ω", "250 Ω",
  "R = ½√(L/C) = ½√(0.1/0.025 × 10^{−6}) = ½√(4 × 10^{6}) = ½ × 2000 = ==1000 Ω==.\n• Natural frequency of restriking voltage f_{n} = 1/(2π√(LC)).\n• Resistance switching reduces RRRV and damps oscillations.")
Q("A solidly grounded generator has X_{1} = 0.2 pu, X_{2} = 0.3 pu and X_{0} = 0.1 pu (E = 1 pu). The fault current for a single line-to-ground fault at its terminals is",
  "5 pu", "1.667 pu", "3.46 pu", "2 pu",
  "LG: I_{a1} = I_{a2} = I_{a0} = E/(X_{1} + X_{2} + X_{0}) = 1/0.6 = 1.667 pu.\nFault current I_{f} = 3I_{a0} = ==5 pu==.\n• LL fault: I_{f} = √3E/(X_{1} + X_{2}) = 3.46 pu here (no zero sequence).\n• 3-phase fault: E/X_{1} = 5 pu.")
Q("A 33 kV breaker interrupts a symmetrical short-circuit current of 10 kA. The three-phase short-circuit MVA is about",
  "571.6 MVA", "330 MVA", "990 MVA", "190.5 MVA",
  "SC MVA = √3 × pre-fault line voltage (kV) × SC current (kA) = 1.732 × 33 × 10 = ==571.6 MVA==.")
Q("Compared with the Gauss–Seidel method, the Newton–Raphson load-flow method",
  "Converges in fewer iterations (quadratic convergence) but needs more computation per iteration", "Needs more iterations for large systems",
  "Cannot handle PV buses", "Does not need a slack bus",
  "NR: ==quadratic convergence, 3–5 iterations== almost independent of system size, but a Jacobian is formed each iteration. GS: simple, many iterations, uses an acceleration factor (~1.6).\n• Fast decoupled load flow simplifies NR using P–δ and Q–V decoupling.")
Q("When an HRC fuse and a circuit breaker are used together, the HRC fuse is meant to clear",
  "Heavy short-circuit currents", "Small overloads", "Earth leakage of a few milliamperes", "Under-voltage conditions",
  "Back-up arrangement: ==the fuse clears short circuits== beyond the breaker's capacity; the breaker handles overloads and normal switching.\n• HRC fuse: very fast, current-limiting (cuts off before the first peak).")
Q("Current chopping in a circuit breaker is mainly observed when interrupting",
  "Low inductive currents such as transformer magnetising current", "Heavy short-circuit currents", "Purely resistive load currents", "DC currents in batteries",
  "Chopping = forced current zero before the natural zero; energy ½LI^{2} in the inductance produces a high overvoltage. Seen in ==vacuum and air-blast breakers== when breaking ==small inductive currents==.\n• Remedy: resistance switching across the contacts.")
Q("A generator with internal emf 1.2 pu is connected to an infinite bus of 1.0 pu through a total reactance of 0.6 pu. The steady-state stability limit is",
  "2 pu", "1.2 pu", "0.72 pu", "1 pu",
  "P_{max} = EV/X = 1.2 × 1.0/0.6 = ==2 pu== (at δ = 90°).\n• Increase P_{max} by raising voltages or reducing X (series capacitors, parallel lines, bundled conductors).")
Q("The most widely used scheme for bus-bar protection is",
  "Differential (circulating-current) protection", "Time-graded overcurrent protection", "Distance protection", "Under-frequency protection",
  "==Differential protection== compares the currents entering and leaving the bus. A fault-bus scheme surrounds the bus with an earthed metal barrier and detects earth faults through it.")
Q("In a system with L = 10 mH and C = 0.01 μF up to the breaker, the natural frequency of the restriking voltage is about",
  "15.9 kHz", "159 kHz", "1.59 kHz", "100 kHz",
  "f_{n} = 1/(2π√(LC)) = 1/(2π√(10^{−2} × 10^{−8})) = 1/(2π × 10^{−5}) ≈ ==15.9 kHz==.\n• Peak restriking voltage ≈ 2 × peak system voltage (undamped).")
Q("In load-flow studies, at the slack (swing) bus the quantities specified are",
  "Voltage magnitude and phase angle", "Real and reactive power", "Real power and voltage magnitude", "Reactive power and phase angle",
  "Slack bus: ==|V| and δ specified== (δ = 0 reference); it supplies the losses. PQ (load) bus: P, Q specified. PV (generator) bus: P, |V| specified.")
Q("In a percentage-biased differential relay, the operating coil carries",
  "The difference of the currents entering and leaving the protected zone", "The average of the two CT currents", "Only the current entering the zone", "The CT primary current",
  "Operating coil: ==(I_{1} − I_{2})==. Restraining (bias) coil: the through current (I_{1} + I_{2})/2. Tripping needs the operating current to exceed a set percentage of the through current.")
Q("A distance relay that is least affected by arc resistance and hence suited to short lines is the",
  "Reactance relay", "Mho relay", "Impedance relay", "Overcurrent relay",
  "==Reactance relay== measures only X, so fault arc resistance does not affect it → short lines. ==Mho relay== is inherently directional and least affected by power swings → long lines. Plain impedance relay is non-directional.")
Q("Which of the following does NOT improve the transient stability of a power system?",
  "Increasing the transfer reactance between generator and load", "High-speed circuit breakers", "Auto-reclosing breakers", "Higher inertia of the machines",
  "Higher X lowers P_{max} → ==worse stability==. Faster clearing, auto-reclosing, higher inertia, series capacitors, fast excitation and braking resistors all help.")
Q("Vacuum circuit breakers are mostly preferred for",
  "Medium voltages up to about 33 kV", "Extra-high voltages above 400 kV", "DC traction above 3 kV only", "Low-voltage domestic circuits only",
  "VCB: fast dielectric recovery, little maintenance → ==medium voltage (3.3–33 kV)==. SF_{6} breakers: high and extra-high voltage. MCB/ACB: low voltage.")
Q("Galloping (dancing) of overhead conductors, a low-frequency, large-amplitude oscillation, is mainly caused by",
  "Wind blowing over ice-coated conductors", "Corona discharge", "Lightning surges", "Skin effect",
  "Ice changes the conductor's shape so wind gives lift → ==galloping==. High-frequency aeolian vibration is reduced by ==Stockbridge dampers==.")
Q("In a thermal power station, the air preheater heats the",
  "Combustion air using flue gases", "Feed water", "Steam after the HP turbine", "Fuel oil",
  "==Air preheater → air==; economiser → feed water; superheater → steam; reheater → steam returning from the HP turbine. All recover heat from flue gases.")
Q("A 100 km overhead line has a surge impedance of 400 Ω. For a 200 km length of the same line, the surge impedance will be",
  "400 Ω", "800 Ω", "200 Ω", "1600 Ω",
  "Z_{c} = √(L/C) uses per-unit-length values, so it is ==independent of length==: 400 Ω.\n• Overhead line ≈ 400 Ω; cable ≈ 40–60 Ω.\n• Surge impedance loading SIL = V^{2}/Z_{c}.")
Q("Which of the following FACTS devices is a SERIES compensator?",
  "TCSC (Thyristor-Controlled Series Capacitor)", "STATCOM", "SVC", "Shunt reactor",
  "Series: ==TCSC, SSSC==. Shunt: STATCOM, SVC. Combined series–shunt: UPFC; IPFC controls several lines.")
Q("Nuclear power plants are normally operated as",
  "Base-load plants", "Peak-load plants", "Stand-by plants only", "Emergency plants",
  "High capital cost and low fuel cost, and slow load changes → ==base load== with load factor about 80–90 %.\n• Peak-load plants: gas turbine, diesel, pumped storage, hydro with storage.")
Q("A 2 MW gas-fired plant uses gas of calorific value 5000 kJ/m^{3} with an overall efficiency of 30 %. The gas required per hour at full load is",
  "4800 m^{3}/h", "1440 m^{3}/h", "2400 m^{3}/h", "16 000 m^{3}/h",
  "Input = 2000 kW/0.3 = 6666.7 kJ/s = 24 × 10^{6} kJ/h.\nGas = 24 × 10^{6}/5000 = ==4800 m^{3}/h==.")
Q("A 220 kV line is open at the receiving end. The incident voltage to neutral at the receiving end is about",
  "63.5 kV", "127 kV", "254 kV", "31.75 kV",
  "Phase voltage = 220/√3 = 127 kV. At an open end the reflected wave equals the incident wave, so V_{receiving} = 2 × incident → incident = ==63.5 kV==.")
Q("A cable has L = 0.4 mH/km and C = 0.25 μF/km. Its surge impedance is",
  "40 Ω", "1600 Ω", "25 Ω", "63 Ω",
  "Z_{c} = √(L/C) = √(0.4 × 10^{−3}/0.25 × 10^{−6}) = √1600 = ==40 Ω==.\n• Surge velocity v = 1/√(LC).")
Q("Corona loss on an overhead line increases with",
  "Increase in supply frequency and decrease in conductor diameter", "Increase in conductor spacing", "Decrease in supply voltage", "Increase in conductor diameter",
  "Peek's formula: P ∝ (f + 25)(V − V_{c})^{2}√(r/d). Smaller conductors and higher frequency/voltage → ==more corona==.\n• Reduce corona: larger diameter, bundled conductors, larger spacing.")
Q("During off-peak hours a pumped-storage plant",
  "Pumps water to the upper reservoir using surplus energy", "Generates its maximum output", "Is always shut down", "Discharges water to the tail race without generating",
  "Off-peak: works as a ==pump (motor)== using cheap surplus energy; peak: works as a generator → a peak-load plant with overall efficiency about 70–75 %.")
Q("An overhead conductor of cross-section 1.5 cm^{2} has a breaking stress of 4200 kg/cm^{2}. With a factor of safety of 3, the working tension is",
  "2100 kg", "6300 kg", "1400 kg", "4200 kg",
  "Breaking load = 4200 × 1.5 = 6300 kg. Working tension = 6300/3 = ==2100 kg==.\n• Sag = wl^{2}/(8T) for equal supports.")
Q("The per-unit impedance of a line is X pu. If the base voltage is doubled and the base MVA tripled, the new per-unit impedance is",
  "0.75X", "1.5X", "6X", "X/6",
  "Z_{pu} ∝ MVA_{base}/kV_{base}^{2} → X × 3/2^{2} = ==0.75X==.")
Q("Series compensation of a long EHV line mainly improves",
  "Power transfer capability and stability", "Only the Ferranti effect", "Only the fault level at the receiving end", "Corona performance",
  "Series capacitors cancel part of the line X → higher P_{max} = V_{1}V_{2}/X → ==more power transfer and better stability==. Shunt compensation mainly improves the voltage profile.")
Q("Three-phase conductors arranged in an equilateral triangle of side d are rearranged in a horizontal plane with spacing d between adjacent conductors. Then",
  "Inductance increases and capacitance decreases", "Inductance and capacitance both increase", "Inductance decreases and capacitance increases", "Both remain the same",
  "GMD rises from d to ∛(d·d·2d) = 1.26d. L ∝ ln(GMD/r) ==increases==; C ∝ 1/ln(GMD/r) ==decreases==.")
Q("A sag template is used for",
  "Locating the towers on the profile of the line route", "Measuring the conductor tension", "Designing the insulator string", "Finding the corona loss",
  "==Sag template==: a curve of sag drawn to the profile scale, moved over the route profile to place towers with the required ground clearance. A stringing chart gives sag and tension against temperature.")

# ============================================================ 4. Electric Circuits (25)
section("Electric Circuits")
Q("The voltage and current of a network are v = 200 sin(ωt + 30°) V and i = 10 sin(ωt − 30°) A. The average power delivered is",
  "500 W", "1000 W", "866 W", "1732 W",
  "P = (V_{m}I_{m}/2) cos φ = (200 × 10/2) cos 60° = 1000 × 0.5 = ==500 W==.\n• φ is the angle between v and i (30° − (−30°) = 60°).\n• Reactive power Q = (V_{m}I_{m}/2) sin φ = 866 VAR.")
Q("A purely inductive load takes 50 VAR. Its true power and apparent power are",
  "0 W and 50 VA", "50 W and 50 VA", "0 W and 0 VA", "50 W and 0 VA",
  "Pure L: φ = 90°, cos φ = 0 → P = 0. S = √(P^{2} + Q^{2}) = ==50 VA==.\n• Pure R: S = P, Q = 0.")
Q("In the circuit shown, the 10 μF capacitor is charged to 6 V before the switch closes at t = 0. The current i in the 1.5 kΩ resistor for t > 0 is",
  "4e^{−100t} mA", "2e^{−100t} mA", "6e^{−100t} mA", "4e^{−10t} mA",
  "R_{eq} = 3 k ∥ 1.5 k = 1 kΩ → τ = R_{eq}C = 10^{3} × 10 × 10^{−6} = 10 ms → 1/τ = 100 s^{−1}.\nv(t) = 6e^{−100t} V, so i = v/1.5 k = ==4e^{−100t} mA==.\n• Current in the 3 kΩ = 2e^{−100t} mA; total 6e^{−100t} mA.", fig="rc_discharge")
Q("In a balanced delta-connected system, the relations between line and phase quantities are",
  "V_{L} = V_{ph}, I_{L} = √3 I_{ph}", "V_{L} = √3 V_{ph}, I_{L} = I_{ph}", "V_{L} = V_{ph}/√3, I_{L} = I_{ph}", "V_{L} = V_{ph}, I_{L} = I_{ph}/√3",
  "Delta: ==V_{L} = V_{ph}, I_{L} = √3 I_{ph}==. Star: V_{L} = √3 V_{ph}, I_{L} = I_{ph}.\n• Power in both: P = √3 V_{L}I_{L} cos φ.")
Q("For the series RLC circuit shown, the voltage across the capacitor at resonance is",
  "1000 V", "100 V", "316 V", "10 000 V",
  "Q = (1/R)√(L/C) = (1/10)√(0.1/10^{−5}) = 0.1 × 100 = 10.\nAt resonance I = V/R = 10 A, V_{C} = V_{L} = QV = ==1000 V==.\n• f_{0} = 1/(2π√(LC)) = 159 Hz here.\n• Series resonance = voltage magnification; parallel resonance = current magnification.", fig="rlc_series")
Q("A unit step voltage u(t) is applied to the series RC circuit shown (capacitor initially uncharged). The capacitor voltage and current are",
  "v_{C} = (1 − e^{−t/RC})u(t),  i = (1/R)e^{−t/RC}u(t)", "v_{C} = e^{−t/RC}u(t),  i = (1/R)(1 − e^{−t/RC})u(t)",
  "v_{C} = (1 + e^{−t/RC})u(t),  i = (1/R)e^{−t/RC}u(t)", "v_{C} = (1 − e^{−t/RC})u(t),  i = (1/R)u(t)",
  "At t = 0^{+} the capacitor acts as a short → i(0^{+}) = 1/R; finally it is open → i = 0, v_{C} = 1.\n==v_{C} = 1 − e^{−t/RC}, i = (1/R)e^{−t/RC}==.\n• Series RL with step: i = (1/R)(1 − e^{−Rt/L}), v_{L} = e^{−Rt/L}.", fig="rc_step")
Q("The y-parameters of a two-port network are y_{11} = 5 S, y_{12} = y_{21} = −2 S and y_{22} = 4 S. The network is",
  "Reciprocal but not symmetrical", "Symmetrical and reciprocal", "Symmetrical but not reciprocal", "Neither symmetrical nor reciprocal",
  "y_{12} = y_{21} → ==reciprocal==; y_{11} ≠ y_{22} → ==not symmetrical==.\n• Z: z_{12} = z_{21} / z_{11} = z_{22}. ABCD: AD − BC = 1 / A = D. h: h_{12} = −h_{21} / Δh = 1.")
Q("A 300 kVA, 11 000 V (delta) / 415 V (star) three-phase transformer has a rated secondary current per phase of about",
  "417.4 A", "240.9 A", "722.9 A", "9.09 A",
  "Star secondary: phase current = line current = S/(√3 V_{L}) = 300 000/(1.732 × 415) = ==417.4 A==.\n• Delta primary phase current = 300 000/(3 × 11 000) = 9.09 A.")
Q("At resonance in a series RLC circuit, the current is",
  "Maximum, because the impedance is minimum (= R)", "Minimum, because the impedance is maximum", "Zero", "Equal to the current at any other frequency",
  "Series resonance: X_{L} = X_{C}, Z = R (minimum) → ==current maximum==, p.f. = 1. Parallel resonance: impedance maximum → line current minimum.")
Q("In a single-phase AC circuit, the instantaneous power",
  "Pulsates at twice the supply frequency", "Is constant", "Pulsates at the supply frequency", "Is always zero",
  "p = VI cos φ − VI cos(2ωt − φ) → ==pulsates at 2f==. In a balanced three-phase system the pulsating terms cancel and the total instantaneous power is constant.")
Q("A series RLC circuit has L = 1 H and C = 1 μF. The value of R for critical damping is",
  "2000 Ω", "1000 Ω", "500 Ω", "4000 Ω",
  "Critical damping: (R/2L)^{2} = 1/LC → R = 2√(L/C) = 2√(10^{6}) = ==2000 Ω==.\n• R > 2√(L/C): overdamped; R < 2√(L/C): underdamped (oscillatory).")
Q("A load consumes 300 W at a power factor of 0.6. Its apparent power is",
  "500 VA", "180 VA", "400 VA", "300 VA",
  "S = P/cos φ = 300/0.6 = ==500 VA==; Q = S sin φ = 400 VAR.")
Q("While finding the Thevenin resistance, independent voltage sources are replaced by",
  "Short circuits", "Open circuits", "Their internal emf", "A current source",
  "Kill independent sources: ==voltage source → short==, current source → open (keep internal resistances). Dependent sources are NOT killed; use a test source.")
Q("The ratio of RMS value to average value of an alternating quantity is called the form factor. For a sine wave its value is",
  "1.11", "1.414", "0.637", "1.57",
  "Form factor = rms/average = 0.707V_{m}/0.637V_{m} = ==1.11==. Peak (crest) factor = peak/rms = 1.414.\n• Square wave: FF = PF = 1. Triangular: FF = 1.155, PF = 1.732.")
Q("A total current of 12 A divides among the parallel resistors shown. The currents in 3 Ω, 6 Ω and 12 Ω are respectively",
  "6.86 A, 3.43 A, 1.71 A", "4 A, 4 A, 4 A", "1.71 A, 3.43 A, 6.86 A", "6 A, 4 A, 2 A",
  "G = 1/3 + 1/6 + 1/12 = 7/12 S → V = 12/(7/12) = 20.57 V.\nI = V/R: ==6.86 A, 3.43 A, 1.71 A== (the smallest resistance takes the largest current).", fig="current_div")
Q("In mesh analysis, a supermesh is formed when",
  "A current source is common to two meshes", "A voltage source lies between two nodes", "A dependent voltage source is present", "Two resistors are in parallel",
  "==Supermesh: current source shared by two meshes==; write KVL around the combined loop plus the source constraint. Supernode: voltage source between two non-reference nodes.")
Q("For the circuit shown, the load resistance across A–B for maximum power transfer is",
  "7 Ω", "5 Ω", "3 Ω", "18 Ω",
  "Kill the 60 V source (short): (2 + 4) ∥ 12 = 4 Ω, then + 3 Ω in series → R_{th} = ==7 Ω==. So R_{L} = 7 Ω.\n• V_{th} = 60 × 12/18 = 40 V → P_{max} = V_{th}^{2}/(4R_{th}) = 57.1 W.\n• Efficiency at maximum power transfer = 50 %.", fig="maxpower")
Q("Resistors of 4 Ω and 12 Ω are in series across 48 V DC. The voltage across the 12 Ω resistor is",
  "36 V", "12 V", "24 V", "16 V",
  "Voltage division: V_{12} = 48 × 12/(4 + 12) = ==36 V==.\n• Current division (two branches): I_{1} = I × R_{2}/(R_{1} + R_{2}).")
Q("Find the voltage between A and B in the voltage-divider network shown.",
  "100 V", "120 V", "80 V", "60 V",
  "I = 120/(2 + 6 + 4) k = 10 mA. V_{AB} = drop across 6 kΩ + 4 kΩ = 10 mA × 10 kΩ = ==100 V==.", fig="divider")
Q("A Norton equivalent has I_{N} = 5 A and R_{N} = 4 Ω. The equivalent Thevenin circuit is",
  "20 V in series with 4 Ω", "1.25 V in series with 4 Ω", "20 V in parallel with 4 Ω", "5 V in series with 4 Ω",
  "V_{th} = I_{N}R_{N} = ==20 V==, R_{th} = R_{N} = 4 Ω (source transformation).")
Q("Mesh analysis can be applied directly only to",
  "Planar networks", "Non-planar networks", "Both planar and non-planar networks", "Networks without voltage sources",
  "Meshes exist only in planar circuits → ==mesh analysis: planar only==. Nodal analysis works for both planar and non-planar networks.")
Q("Find the Thevenin resistance across terminals a and b of the circuit shown.",
  "25 Ω", "23.8 Ω", "50 Ω", "100 Ω",
  "Kill the 10 A source (open). The top and bottom rails are then joined only through the resistors:\npath a–20 Ω–top–30 Ω–b = 50 Ω; path a–10 Ω–bottom–40 Ω–b = 50 Ω.\nR_{ab} = 50 ∥ 50 = ==25 Ω==.\n• Common trap: (20 ∥ 10) + (30 ∥ 40) = 23.8 Ω — wrong, because the rails are not shorted once the current source is opened.", fig="thevenin_ab")
Q("Resistors of 2.2 kΩ, 3.3 kΩ, 1 kΩ and 6.8 kΩ are connected in series across a supply. The maximum power is dissipated in the",
  "6.8 kΩ resistor", "1 kΩ resistor", "2.2 kΩ resistor", "3.3 kΩ resistor",
  "Series: same current, so P = I^{2}R and V = IR are largest in the ==largest resistance (6.8 kΩ)==. In parallel the smallest resistance takes the most power.")
Q("In an electric circuit, elements connected in –––––– have the same voltage across them.",
  "Parallel", "Series", "Open", "Short",
  "==Parallel: same voltage==, currents add. Series: same current, voltages add.")
Q("The current I_{SC} through the short circuit in the circuit shown is",
  "5 A", "2.5 A", "7.5 A", "3 A",
  "The short is in parallel with 6 Ω, 3 Ω and 8 Ω, so they carry no current.\nI_{SC} = 30/(4 + 2) = ==5 A==.", fig="isc")

# ============================================================ 5. Electromagnetic Fields (20)
section("Electromagnetic Fields")
Q("The Maxwell equation ∇ × E = −∂B/∂t is the differential form of",
  "Faraday's law", "Gauss's law", "Ampère's circuital law", "Coulomb's law",
  "==Faraday's law==. The four equations: ∇·D = ρ_{v} (Gauss), ∇·B = 0 (no monopoles), ∇ × E = −∂B/∂t (Faraday), ∇ × H = J + ∂D/∂t (Ampère–Maxwell).")
Q("The unit of magnetic field intensity H is",
  "A/m", "Wb/m^{2}", "H/m", "Wb",
  "H: ==ampere-turn per metre (A/m)==. B: tesla (Wb/m^{2}). μ: H/m. Flux: Wb. B = μH.")
Q("A capacitor opposes any sudden change in",
  "Voltage across it", "Current through it", "Frequency", "Resistance",
  "i = C dv/dt → ==voltage cannot change instantly== across a capacitor. An inductor (v = L di/dt) opposes sudden change in current (Lenz's law).")
Q("Two coils of 6 mH and 3 mH, with no mutual coupling, are connected in parallel. The equivalent inductance is",
  "2 mH", "9 mH", "4.5 mH", "18 mH",
  "Like resistors: L = L_{1}L_{2}/(L_{1} + L_{2}) = 18/9 = ==2 mH==.\n• With coupling in series: L = L_{1} + L_{2} ± 2M.")
Q("The flux linking a single-turn coil is φ = 4t^{2} + 2t + 5 Wb. The magnitude of the induced emf at t = 2 s is",
  "18 V", "25 V", "16 V", "10 V",
  "e = dφ/dt = 8t + 2 → at t = 2: ==18 V== (the constant 5 Wb does not induce emf).")
Q("The relation between B, H and the magnetisation M is",
  "B = μ_{0}(H + M)", "B = μ_{0}H − M", "B = H + μ_{0}M", "B = μ_{0}HM",
  "==B = μ_{0}(H + M)==, with M = χ_{m}H → B = μ_{0}(1 + χ_{m})H = μ_{0}μ_{r}H.\n• Electric analogue: D = ε_{0}E + P.")
Q("A long straight wire carries 10 A. The magnetic field intensity at 5 cm from it is about",
  "31.8 A/m", "63.7 A/m", "2 A/m", "318 A/m",
  "Ampère's law: H = I/(2πr) = 10/(2π × 0.05) = ==31.8 A/m==.\n• ∮H·dl = I_{enc} (+ displacement current in general).")
Q("Two coils of 1000 and 50 turns are wound on an iron core of mean length 0.5 m, cross-section 5 cm^{2} and μ_{r} = 1000. Their mutual inductance is about",
  "62.8 mH", "6.28 mH", "1.26 H", "31.4 mH",
  "M = μ_{0}μ_{r}N_{1}N_{2}A/l = 4π × 10^{−7} × 1000 × 1000 × 50 × 5 × 10^{−4}/0.5 = ==0.0628 H==.")
Q("A long solenoid with 2000 turns/m, cross-section 1 cm^{2} and an iron core of μ_{r} = 500 has a self-inductance per metre of about",
  "251 mH/m", "25.1 mH/m", "2.51 H/m", "126 mH/m",
  "L/l = μ_{0}μ_{r}n^{2}A = 4π × 10^{−7} × 500 × (2000)^{2} × 10^{−4} = ==0.251 H/m==.")
Q("A charge of 2 μC moves at 5 × 10^{5} m/s perpendicular to a magnetic field of 0.4 T. The magnetic force on it is",
  "0.4 N", "4 N", "0.04 N", "40 N",
  "F = qvB sin 90° = 2 × 10^{−6} × 5 × 10^{5} × 0.4 = ==0.4 N==.\n• Lorentz force: F = q(E + v × B).")
Q("The electric potential due to a point charge varies with distance r as",
  "1/r", "1/r^{2}", "r", "r^{2}",
  "V = Q/(4πε_{0}r) → ==1/r==; field E = Q/(4πε_{0}r^{2}) → 1/r^{2}.")
Q("A parallel-plate capacitor has plate area 10 cm^{2}, separation 1 mm and a dielectric of ε_{r} = 5. Its capacitance is about",
  "44.3 pF", "8.85 pF", "4.43 pF", "443 pF",
  "C = ε_{0}ε_{r}A/d = 8.854 × 10^{−12} × 5 × 10^{−3}/10^{−3} = ==44.3 pF==.")
Q("A 20 μF capacitor is charged to 200 V. The energy stored is",
  "0.4 J", "4 J", "0.2 J", "2 mJ",
  "W = ½CV^{2} = 0.5 × 20 × 10^{−6} × 40 000 = ==0.4 J==. Also W = Q^{2}/(2C) = ½QV.")
Q("Electric field lines are always –––––– to equipotential surfaces.",
  "Perpendicular", "Parallel", "Inclined at 45°", "Tangential",
  "E = −∇V points along the steepest fall of V, ==normal to equipotentials==. So the work done moving a charge along an equipotential surface is zero.")
Q("In the potential field V = 3x^{2}y − 5z volts, the potential at P(2, −1, 4) is",
  "−32 V", "32 V", "−8 V", "8 V",
  "V = 3(4)(−1) − 5(4) = −12 − 20 = ==−32 V==.\n• E = −∇V gives the field.")
Q("For a sphere of radius r on which D is normal and of constant magnitude, the integral ∮D·dS equals",
  "D·4πr^{2}", "Zero", "D·2πr", "D·πr^{2}",
  "D ∥ dS everywhere → ∮D·dS = D × area = ==D·4πr^{2}== = Q_{enc}. Where D is tangential to the surface, D·dS = 0.")
Q("If D = 6xy a_{x} + 3x^{2} a_{y} + 2z^{2} a_{z} C/m^{2}, the volume charge density is",
  "6y + 4z C/m^{3}", "6y + 6x C/m^{3}", "6x + 4z C/m^{3}", "Zero",
  "ρ_{v} = ∇·D = ∂(6xy)/∂x + ∂(3x^{2})/∂y + ∂(2z^{2})/∂z = 6y + 0 + 4z = ==6y + 4z==.")
Q("At the surface of a conductor in electrostatic equilibrium, the electric field is",
  "Normal to the surface", "Tangential to the surface", "Zero just outside", "Infinite",
  "Inside a conductor E = 0. At the surface ==E is normal== (tangential E = 0) with E_{n} = ρ_{s}/ε_{0}.")
Q("Because the electrostatic field is conservative,",
  "∮E·dl = 0 around any closed path", "∇·E = 0 everywhere", "E = 0 everywhere", "∮E·dl = Q/ε_{0}",
  "Conservative ⇔ ==∇ × E = 0 ⇔ ∮E·dl = 0== (work is independent of path). ∇·E = ρ_{v}/ε_{0} is Gauss's law.")
Q("Capacitors of 2 μF and 3 μF are connected in series across 100 V DC. The charge on each capacitor is",
  "120 μC", "200 μC and 300 μC", "500 μC", "60 μC",
  "C_{s} = 2 × 3/5 = 1.2 μF. Q = C_{s}V = ==120 μC== — the same on both (series).\n• In parallel each would take Q = CV: 200 μC and 300 μC.")

# ============================================================ 6. Control Systems (15)
section("Control Systems")
Q("The figures show the Bode magnitude plot of System I and the Nyquist plot of System II. The types of the systems are",
  "System I is type 2 and System II is type 0", "Both are type 0", "System I is type 1 and System II is type 2", "System I is type 0 and System II is type 1",
  "Bode: initial slope −20N dB/dec → N = type. −40 dB/dec → ==type 2==.\nNyquist: at ω = 0 the plot starts at a finite point on the real axis → no integrator → ==type 0==. (Type 1 starts at ∞ along −90°.)", fig="bode_nyquist")
Q("The diagonal (canonical) form of state equations can be written directly from partial fractions of the transfer function when",
  "All the poles are distinct", "There are repeated poles", "The system has zeros at the origin", "The system is non-linear",
  "Distinct poles → ==diagonal matrix of eigenvalues==. Repeated poles → Jordan canonical form (1s on the super-diagonal; number of Jordan blocks = number of independent eigenvectors).")
Q("For ẋ = [−1 0; 0 −2]x + [1; 1]u with x(0) = 0 and u a unit step, the state x(t) is",
  "x_{1} = 1 − e^{−t},  x_{2} = ½(1 − e^{−2t})", "x_{1} = e^{−t},  x_{2} = e^{−2t}", "x_{1} = 1 − e^{−2t},  x_{2} = 1 − e^{−t}", "x_{1} = t,  x_{2} = t/2",
  "Decoupled: ẋ_{1} = −x_{1} + 1 → x_{1} = ==1 − e^{−t}==; ẋ_{2} = −2x_{2} + 1 → x_{2} = ==½(1 − e^{−2t})==.\n• Final values: 1/1 and 1/2.")
Q("For A = [0 1; −2 −3], B = [0; 1] and C = [1 1], the system is",
  "Controllable but not observable", "Observable but not controllable", "Both controllable and observable", "Neither controllable nor observable",
  "Q_{c} = [B AB] = [0 1; 1 −3], det = −1 ≠ 0 → ==controllable==.\nQ_{o} = [C; CA] = [1 1; −2 −2], det = 0 → ==not observable==.\n• Check: G(s) = (s + 1)/[(s + 1)(s + 2)] — a pole-zero cancellation.")
Q("If a system is both completely controllable and completely observable, its transfer function",
  "Has no pole-zero cancellation", "Must have a pole-zero cancellation", "Has all poles at the origin", "Is always unstable",
  "Controllable + observable (minimal realisation) ⇔ ==no pole-zero cancellation==. A cancellation means the system is uncontrollable, unobservable, or both.")
Q("For G(s)H(s) = K(s + 2)(s + 3)/[s(s + 1)(s + 4)(s + 5)], the number of root-locus branches that terminate at infinity is",
  "2", "4", "1", "0",
  "Branches start at the 4 open-loop poles; 2 end on the finite zeros, so P − Z = ==2== end at infinity along asymptotes at ±90°.")
Q("Adding an integral controller to a type-0 system",
  "Raises the type to 1 and makes the steady-state error for a step zero", "Lowers the type and increases the error",
  "Does not change the type", "Makes the system type 2",
  "I-action adds a pole at the origin → ==type + 1== → zero step error, but tends to reduce stability (more phase lag). PI = lag-like; PD = lead-like (more damping).")
Q("In the op-amp circuit shown, the capacitor is initially uncharged and v_{i} = +1 V DC is applied at t = 0. The output after 0.5 s is",
  "−5 V", "+5 V", "−0.05 V", "−50 V",
  "Integrator: v_{o} = −(1/RC)∫v_{i}dt. RC = 10 kΩ × 10 μF = 0.1 s.\nv_{o}(0.5) = −(1/0.1) × 1 × 0.5 = ==−5 V== (assuming no saturation).\n• Swap R and C → differentiator: v_{o} = −RC dv_{i}/dt.", fig="integrator")
Q("For G(s)H(s) = K(s + 1)(s + 3)(s + 6)/[s(s + 4)], the total number of root-locus branches is",
  "3", "2", "5", "1",
  "Number of branches = max(P, Z) = max(2, 3) = ==3==. Here Z > P, so one branch starts at infinity and ends on a finite zero.")
Q("A second-order system has damping ratio ζ = 0.707. Its peak overshoot is about",
  "4.3 %", "16.3 %", "0 %", "25 %",
  "M_{p} = e^{−πζ/√(1−ζ^{2})} = e^{−π} = ==4.3 %==.\n• Desirable ζ range: 0.4–0.7 (good speed with reasonable overshoot).")
Q("The characteristic equation s^{3} + 10s^{2} + 16s + K = 0 is stable for",
  "0 < K < 160", "0 < K < 16", "K > 160", "0 < K < 1.6",
  "Routh: s^{1} row = (10 × 16 − K)/10 > 0 → K < 160; s^{0}: K > 0 → ==0 < K < 160==.\n• Shortcut for s^{3} + a s^{2} + b s + c: stable if ab > c.")
Q("A unity-feedback system has G(s) = 4/(s + 1). The steady-state error for a unit step input is",
  "0.2", "0.25", "0", "∞",
  "K_{p} = G(0) = 4 → e_{ss} = 1/(1 + K_{p}) = ==0.2==.")
Q("In the signal flow graph shown, the number of combinations of two non-touching loops is",
  "4", "3", "2", "6",
  "Loops: L_{1} (x_{2}–x_{3}), L_{2} (x_{4}–x_{5}), L_{3} (self-loop at x_{6}), L_{4} (x_{2} → x_{5} → back to x_{2}).\nNon-touching pairs: L_{1}L_{2}, L_{1}L_{3}, L_{2}L_{3}, L_{4}L_{3} → ==4==. (L_{4} touches L_{1} and L_{2}.)\n• There is also one set of three non-touching loops: L_{1}L_{2}L_{3}.", fig="sfg")
Q("If the unit impulse response of a system is a unit step u(t), its transfer function is",
  "1/s", "s", "1", "1/s^{2}",
  "T(s) = L{impulse response} = L{u(t)} = ==1/s== (an integrator).")
Q("The controller that responds to the rate of change of error, and is therefore called anticipatory, is the",
  "Derivative controller", "Integral controller", "Proportional controller", "On-off controller",
  "==D-action ∝ de/dt== → acts before the error grows; but it has no effect on a constant error and amplifies noise. I-action removes steady-state error.")

# ============================================================ 7. Renewable Energy (25)
section("Renewable Energy")
Q("The energy-storage device with the fastest response (milliseconds) among the following is",
  "Superconducting magnetic energy storage (SMES)", "Pumped hydro storage", "Compressed air energy storage", "Hydrogen storage",
  "==SMES== (and supercapacitors) respond in milliseconds. ==Pumped hydro stores the largest quantity== of energy (bulk storage).")
Q("For a wind speed of 8 m/s and air density 1.225 kg/m^{3}, the power density in the wind is about",
  "313.6 W/m^{2}", "39.2 W/m^{2}", "627.2 W/m^{2}", "156.8 W/m^{2}",
  "P/A = ½ρV^{3} = 0.5 × 1.225 × 512 = ==313.6 W/m^{2}==.\n• Maximum extractable = 59.3 % of this (Betz).")
Q("Hydrogen produced by electrolysis of water using renewable electricity is called",
  "Green hydrogen", "Grey hydrogen", "Blue hydrogen", "Brown hydrogen",
  "==Green: renewable-powered electrolysis==. Grey: from natural gas (CO_{2} released). Blue: from gas with carbon capture. A fuel cell does the reverse of electrolysis.")
ARQ("Horizontal-axis wind turbines are provided with a yaw mechanism.", "The rotor must face the wind to capture the maximum energy.", 0,
  "Both true, and R explains A → ==(A)==.\n• Lift-type rotors give more energy per swept area than drag-type rotors.\n• Vertical-axis turbines need no yaw drive.")
Q("The by-products of a hydrogen–oxygen fuel cell are",
  "Water and heat", "Carbon dioxide and water", "Nitrogen and heat", "Methane and water",
  "2H_{2} + O_{2} → 2H_{2}O + electricity + ==heat==; no combustion, so it is not limited by the Carnot efficiency.")
Q("The theoretical maximum power coefficient of a wind turbine (Betz limit) is",
  "0.593", "0.35", "0.80", "1.0",
  "C_{p,max} = 16/27 = ==0.593==. Practical turbines reach about 0.35–0.45.")
ARQ("Smart meters are essential for demand-response programmes.", "They provide two-way communication between the utility and the consumer.", 0,
  "Both true; two-way communication is what lets the utility signal prices/requests and read the response → ==(A)==.\n• Smart grids integrate distributed renewable sources, EVs and storage.")
Q("Electric vehicles feeding stored battery energy back to the grid during peak demand is called",
  "Vehicle-to-grid (V2G)", "Grid-to-vehicle (G2V)", "Vehicle-to-home (V2H)", "Grid-to-home (G2H)",
  "==V2G== supports peak shaving and frequency regulation in demand-side management. G2V is ordinary (smart) charging.")
Q("A molten carbonate fuel cell operates at about",
  "650 °C", "80 °C", "200 °C", "1000 °C",
  "PEMFC ≈ 80 °C, PAFC ≈ 200 °C (phosphoric acid electrolyte), ==MCFC ≈ 650 °C==, SOFC ≈ 800–1000 °C.")
Q("Which of the following is a primary (non-rechargeable) cell?",
  "Zinc–carbon dry cell", "Lithium-ion cell", "Lead-acid cell", "Nickel–metal hydride cell",
  "==Zinc–carbon (Leclanché) is primary==. EVs and hybrids use secondary (rechargeable) batteries such as Li-ion and NiMH.")
Q("The Betz theory of wind turbines treats the rotor as an actuator disc and applies",
  "Conservation of linear momentum", "Conservation of charge", "The law of gravitation", "Newton's law of cooling",
  "Linear ==momentum theory== gives the Betz limit; the optimum is when the downstream speed is one-third of the upstream speed.")
Q("The wind generator that allows variable-speed operation and reactive-power control using a converter rated only about 30 % of the machine rating is the",
  "Doubly-fed induction generator (DFIG)", "Squirrel-cage induction generator", "DC shunt generator", "Permanent-magnet DC generator",
  "==DFIG==: the rotor converter handles only slip power (~30 %). Grid issues of wind units: reactive-power supply, voltage regulation, frequency control and fault ride-through.")
Q("Arrange the steps by which a thermopile pyranometer measures solar radiation.\n1. Thermopile develops an emf proportional to the temperature difference\n2. Radiation passes through the glass dome\n3. The emf is recorded as irradiance\n4. Black absorbing surface heats up",
  "2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "1, 2, 4, 3",
  "Sunlight → glass dome → black surface heats → thermopile emf → recorded: ==2, 4, 1, 3==.\n• Pyrheliometer (beam) uses the same thermopile principle through a collimating tube.")
Q("As the temperature of a solar cell increases,",
  "Open-circuit voltage decreases and short-circuit current increases slightly", "Both voltage and current increase", "Both decrease", "Voltage increases and current decreases",
  "V_{oc} falls about 2.3 mV/°C per cell while I_{sc} rises slightly → ==net power falls== (≈ 0.4–0.5 %/°C). Cooler cells give more power.")
Q("The figure shows a Perturb & Observe MPPT flowchart. The missing Blocks 1 to 4 are respectively",
  "Increase V_{ref}, Decrease V_{ref}, Decrease V_{ref}, Increase V_{ref}", "Decrease V_{ref}, Increase V_{ref}, Increase V_{ref}, Decrease V_{ref}",
  "Increase V_{ref}, Increase V_{ref}, Decrease V_{ref}, Decrease V_{ref}", "Decrease V_{ref}, Decrease V_{ref}, Increase V_{ref}, Increase V_{ref}",
  "If power rose (ΔP > 0), keep moving the same way: ΔV > 0 → increase, ΔV < 0 → decrease.\nIf power fell, reverse: ΔV > 0 → decrease, ΔV < 0 → increase.\n==Increase, Decrease, Decrease, Increase==.\n• Incremental conductance: at MPP dI/dV = −I/V.", fig="po_flow")
ARQ("A blocking diode is connected in series with a PV string feeding a battery.", "It prevents the battery from discharging back through the PV module at night.", 0,
  "Both true and R explains A → ==(A)==.\n• Bypass diodes (across cells/modules) protect against hot spots under partial shading.")
Q("The state nodal agency for promotion of renewable energy in Tamil Nadu is",
  "TEDA (Tamil Nadu Energy Development Agency)", "TANTRANSCO", "IREDA", "NTPC",
  "==TEDA== promotes renewable energy in the state. Nationally: MNRE (ministry), IREDA (financing), NIWE Chennai (wind), NISE (solar).")
Q("India receives clear sunshine on about",
  "250–300 days a year", "50–100 days a year", "100–150 days a year", "350–365 days a year",
  "About ==250–300 sunny days== with 4–7 kWh/m^{2} per day of solar energy.")
Q("Among the following, the solar cell technology with the LOWEST efficiency is",
  "Amorphous silicon (thin film)", "Monocrystalline silicon", "Polycrystalline silicon", "Gallium arsenide",
  "Efficiency: GaAs (~28 %+) > mono-Si (~20–24 %) > poly-Si (~16–20 %) > ==amorphous Si (~6–10 %)==.")
Q("Of the total solar radiation reaching the earth, the earth–atmosphere system absorbs about",
  "70 %", "30 %", "10 %", "95 %",
  "About 30 % is reflected and scattered back to space (albedo), so ==about 70 % is absorbed==.")
Q("The main greenhouse gas released by burning fossil fuels is",
  "Carbon dioxide", "Nitrogen", "Oxygen", "Argon",
  "==CO_{2}==; others are methane, N_{2}O and CFCs. Global warming changes climate patterns and increases their severity.")
Q("One langley, a unit of solar radiation, equals",
  "1 cal/cm^{2}", "1 J/m^{2}", "1 W/m^{2}", "1 kWh/m^{2}",
  "==1 langley = 1 cal/cm^{2}== = 41.84 kJ/m^{2}, named after Samuel Langley, who first measured the solar spectral distribution.")
Q("Taking the sun as a black body at 5800 K, the wavelength of maximum emission (Wien's law, b = 2898 μm·K) is about",
  "0.5 μm", "5 μm", "2 μm", "0.1 μm",
  "λ_{max} = b/T = 2898/5800 ≈ ==0.5 μm== (visible).\n• Stefan–Boltzmann: E = σT^{4} (total emission ∝ fourth power of T).")
Q("Concentrating solar collectors can use only the",
  "Beam (direct) radiation", "Diffuse radiation", "Reflected ground radiation", "Long-wave radiation",
  "Only ==beam radiation== has a unique direction and can be focused. Diffuse radiation has no unique direction, so flat-plate collectors use both.")
Q("A direct band-gap semiconductor used in high-efficiency (space) solar cells is",
  "Gallium arsenide", "Silicon", "Germanium", "Carbon",
  "==GaAs (E_{g} ≈ 1.43 eV, direct)==: high efficiency, radiation-hard, costly. Silicon (1.12 eV, indirect) dominates terrestrial PV.")

# ============================================================ 8. Electronics (15)
section("Electronics")
Q("In a PLA (Programmable Logic Array),",
  "Both the AND array and the OR array are programmable", "The AND array is fixed and the OR array is programmable", "The AND array is programmable and the OR array is fixed", "Neither array is programmable",
  "==PLA: both programmable==. PROM: fixed AND (decoder), programmable OR. PAL: programmable AND, fixed OR.")
Q("The static power dissipation of a CMOS gate is nearly zero because",
  "One of the two series transistors is always OFF in either output state", "It uses bipolar transistors", "It works only at high frequency", "Its supply voltage is zero",
  "pMOS and nMOS are in series: ==one is always OFF== → no DC path. Power is mainly dynamic, P = CV^{2}f → CMOS suits high-density chips.")
Q("For a JK flip-flop, J = 1 and K = 0 on the clock edge gives",
  "Set (Q = 1)", "Reset (Q = 0)", "Toggle", "No change",
  "JK: 00 → no change, 01 → reset, ==10 → set==, 11 → toggle. The JK has no invalid state (unlike SR with S = R = 1).")
Q("A MOD-12 counter is driven by a 60 kHz clock. The frequency of its last flip-flop output (MSB) is",
  "5 kHz", "7.5 kHz", "3.75 kHz", "12 kHz",
  "A MOD-N counter divides the clock by N: 60/12 = ==5 kHz==.")
Q("A 4-bit ADC has a resolution of 0.4 V. For an analog input of 3.3 V, the digital output is",
  "1000", "1001", "0111", "1010",
  "3.3/0.4 = 8.25 → 8 steps (truncation) → ==1000==.\n• Resolution = V_{FS}/(2^{n} − 1) or V_{FS}/2^{n} depending on convention.")
Q("A free-running multivibrator is the",
  "Astable multivibrator", "Monostable multivibrator", "Bistable multivibrator", "Schmitt trigger",
  "==Astable: no stable state (square-wave oscillator)==. Monostable: one stable state (one-shot, timer). Bistable: two stable states (flip-flop).")
Q("The Gray code for the binary number 1011 is",
  "1110", "1101", "1001", "0110",
  "MSB same, then XOR adjacent bits: 1, 1⊕0 = 1, 0⊕1 = 1, 1⊕1 = 0 → ==1110==.\n• Gray code: only one bit changes between successive numbers. Excess-3 is a non-weighted, self-complementing code.")
Q("In an SR flip-flop, the input combination that is not allowed is",
  "S = 1, R = 1", "S = 0, R = 0", "S = 1, R = 0", "S = 0, R = 1",
  "==S = R = 1== gives an indeterminate output (NOR latch). The JK and T flip-flops are defined for all input combinations.")
Q("The transistor configuration with the LOWEST output resistance is",
  "Common collector (emitter follower)", "Common base", "Common emitter", "All are equal",
  "CC: high input, ==low output resistance==, voltage gain ≈ 1 → buffer. CB: lowest input, highest output resistance.")
Q("In the circuit shown, the voltage across the 2 kΩ collector resistor is 4 V. The collector current is",
  "2 mA", "0.5 mA", "8 mA", "2 A",
  "I_{C} = V_{RC}/R_{C} = 4/2000 = ==2 mA==.\n• V_{CE} = 12 − 4 = 8 V (active region). With β = 100, I_{B} = 20 μA.", fig="bjt")
Q("A crystal oscillator has very high frequency stability mainly because the crystal has",
  "An extremely high Q", "A very low Q", "Negative resistance", "A large capacitance",
  "Quartz Q is 10^{4}–10^{6} → ==very stable frequency==. Tunnel-diode oscillators use negative resistance.")
Q("An electron with mobility 0.14 m^{2}/(V·s) is in an electric field of 100 V/m. Its drift velocity is",
  "14 m/s", "1.4 m/s", "714 m/s", "140 m/s",
  "v_{d} = μE = 0.14 × 100 = ==14 m/s==. Mobility unit: m^{2}/(V·s). Conductivity σ = nqμ.")
Q("A transistor has β = 150. For a base current of 40 μA, the collector current is",
  "6 mA", "0.27 mA", "60 mA", "3.75 mA",
  "I_{C} = βI_{B} = 150 × 40 μA = ==6 mA==; I_{E} = I_{B} + I_{C} = 6.04 mA; α = β/(1 + β) = 0.993.")
Q("The gain of an RC-coupled amplifier falls at low frequencies mainly because of the",
  "Coupling and bypass capacitors", "Junction capacitances", "Stray wiring capacitance", "Transistor β",
  "At low f, ==coupling and emitter-bypass capacitors== have high reactance. At high f, junction and stray capacitances reduce gain. Direct-coupled amplifiers have no coupling capacitors → they amplify DC.")
Q("In a bipolar transistor, the base region is",
  "Very thin and lightly doped", "Thick and heavily doped", "Thick and lightly doped", "Thin and heavily doped",
  "==Base: thin, lightly doped== (so few carriers recombine). Emitter: heavily doped. Collector: moderately doped and largest (dissipates heat).")

# ============================================================ 9. Measurements & Instrumentation (20)
section("Measurements & Instrumentation")
Q("A device that converts analog speech into a digital signal and back again is called a",
  "Codec (coder–decoder)", "Modem", "Multiplexer", "Transducer",
  "==Codec: coder-decoder== (A/D and D/A of voice). Modem: modulator–demodulator for sending digital data over analog channels.")
Q("Compared with LCDs, LED displays",
  "Consume more power (milliwatts per segment) but are brighter and faster", "Consume less power", "Need AC excitation", "Have slower response",
  "LED: ≈ 10–40 mW per segment, fast (ns), bright. ==LCD: ≈ μW per segment==, slow (tens of ms), needs ambient light or a backlight.")
Q("A wave analyser is used to measure",
  "The amplitude of individual frequency components of a signal", "Only the RMS value of the whole signal", "Only the phase of a signal", "The time period only",
  "A wave analyser (narrow-band tunable filter + meter) measures ==each harmonic separately==. A spectrum analyser displays all components at once.")
Q("A PMMC meter of 1 mA full-scale deflection is used with a half-wave rectifier as a 20 V AC voltmeter. Its AC sensitivity is",
  "450 Ω/V", "1000 Ω/V", "900 Ω/V", "225 Ω/V",
  "DC sensitivity = 1/I_{fs} = 1000 Ω/V. Half-wave: S_{ac} = 0.45 S_{dc} = ==450 Ω/V== (full-wave: 0.9 S_{dc}).\n• Total multiplier circuit resistance = 450 × 20 = 9 kΩ.")
Q("A signal has a 10 V fundamental with harmonics of 0.3 V and 0.4 V. Its total harmonic distortion is",
  "5 %", "7 %", "0.5 %", "3.5 %",
  "THD = √(0.3^{2} + 0.4^{2})/10 = 0.5/10 = ==5 %==. Distortion = change in the shape of the waveform.")
Q("Thermocouple-type instruments, used for RF currents, indicate the",
  "True RMS value, independent of waveform", "Peak value", "Average value", "Peak-to-peak value",
  "Heating ∝ I^{2} → ==true RMS==, and they work up to RF because they have no inductive coils.")
Q("The resolution (LSB) of an 8-bit converter with a full-scale range of 10.24 V is",
  "40 mV", "10 mV", "80 mV", "1.28 V",
  "LSB = 10.24/2^{8} = 10.24/256 = ==40 mV==. The MSB has a weight of half the full scale (5.12 V).")
Q("Absolute shaft encoders use Gray code because",
  "Only one bit changes between adjacent positions, avoiding large reading errors", "It is a weighted code", "It needs fewer tracks than binary", "It is easy to add",
  "With ==one bit change per step==, a misaligned sensor errs by at most one count.")
Q("LCDs are driven with an AC voltage because",
  "DC causes electrochemical degradation of the liquid crystal", "AC gives more brightness", "DC cannot produce any field", "AC reduces cost only",
  "A DC component ==electrolyses the liquid crystal==, shortening its life. LCD power is only about 20 μW per segment.")
Q("The ohmmeter section of a multimeter uses",
  "An internal battery", "The circuit's own supply", "A hand-driven generator", "An external AC source",
  "A multimeter combines ammeter, voltmeter and ohmmeter. The ==ohm range uses an internal battery==, so measure resistance only with the circuit de-energised.")
Q("A Wheatstone bridge has P = 100 Ω, Q = 1000 Ω and is balanced with the standard arm S = 345 Ω. The unknown resistance is",
  "34.5 Ω", "3450 Ω", "345 Ω", "0.345 Ω",
  "Balance: P/Q = R/S → R = (P/Q)S = 0.1 × 345 = ==34.5 Ω==.\n• Wheatstone: medium resistances (1 Ω–100 kΩ). Kelvin double bridge: below 1 Ω. Megger: insulation resistance.")
Q("Power in a three-phase, three-wire circuit (balanced or unbalanced) can be measured with",
  "Two wattmeters", "One wattmeter", "Three wattmeters only", "Four wattmeters",
  "Blondel: n − 1 wattmeters for n wires → ==2 for 3-wire==, 3 for 4-wire.\n• Balanced load: tan φ = √3(W_{1} − W_{2})/(W_{1} + W_{2}).")
Q("The secondary of a potential transformer must never be short-circuited because",
  "A very large current would flow and damage the PT", "The ratio becomes infinite", "The voltage rises dangerously", "It demagnetises the core",
  "A PT works like a power transformer near no load; a secondary ==short draws heavy current== → fuse it. A CT secondary must never be opened (dangerously high voltage).")
Q("Nichrome wire is mainly used for",
  "Heating elements", "Standard resistors", "Shunts of ammeters", "Moving-coil springs",
  "==Nichrome: high resistivity, resists oxidation → heaters==. Manganin: almost zero temperature coefficient → standard resistors and shunts. Phosphor bronze: control springs.")
Q("A PMMC instrument without a rectifier can measure",
  "Only DC", "Only AC", "Both AC and DC", "Only RF signals",
  "Torque ∝ I; with AC the average torque is zero → ==DC only==. Moving-iron and electrodynamometer instruments read both AC and DC.")
Q("Reading a scale wrongly or using an improper range on a multimeter is an example of a",
  "Gross error", "Random error", "Systematic instrumental error", "Environmental error",
  "==Gross (human) errors==: misreading, wrong range, wrong connection. Systematic: instrumental and environmental. Random: unknown causes, reduced by averaging.")
Q("Hay's bridge is preferred for measuring the inductance of",
  "High-Q coils (Q > 10)", "Low-Q coils (Q < 1)", "Medium-Q coils (1 < Q < 10)", "Capacitors only",
  "==Hay's: high Q (> 10)==. Maxwell inductance–capacitance bridge: medium Q (1–10). Anderson: wide range using a standard capacitor. Owen: incremental inductance.")
Q("The permanent magnets of PMMC instruments are usually made of",
  "Alnico", "Mumetal", "Silicon steel", "Copper",
  "==Alnico== (high coercivity). Mumetal / Hipernik: high permeability, low loss → CT cores and shields. Silicon steel: transformer cores.")
Q("The Kelvin double bridge is used to measure",
  "Low resistances (below 1 Ω)", "High resistances (above 1 MΩ)", "Frequency", "Capacitance",
  "Its second set of ratio arms ==cancels lead and contact resistance== → low resistance. Frequency: Wien bridge. Capacitance: Schering.")
Q("The swamping resistor in a PMMC instrument is made of",
  "Manganin, connected in series with the copper coil", "Copper, in parallel with the coil", "Nichrome, in parallel", "Carbon, in series",
  "Copper resistance rises with temperature; a ==manganin swamping resistor== (≈ zero temperature coefficient) in series makes the total almost temperature-independent.")

# ============================================================ 10. Electrical Machines (25)
section("Electrical Machines")
Q("At standstill, the frequency of the emf induced in the rotor of an induction motor is",
  "Equal to the supply frequency", "Zero", "Half the supply frequency", "Twice the supply frequency",
  "f_{r} = sf and s = 1 at standstill → ==f_{r} = f==. At standstill the motor is like a transformer with a short-circuited secondary.")
Q("A 4-phase variable-reluctance stepper motor has 6 rotor teeth. Its step angle is",
  "15°", "30°", "60°", "7.5°",
  "Step angle = 360°/(m × N_{r}) = 360/(4 × 6) = ==15°==. Also (N_{s} − N_{r})/(N_{s}N_{r}) × 360 with N_{s} = 8: 2/48 × 360 = 15°.")
Q("The share of active (kW) load taken by an alternator running in parallel with others is changed by adjusting its",
  "Prime-mover input (governor setting)", "Field excitation", "Number of poles", "Armature resistance",
  "kW sharing depends on ==driving torque (steam/water input)==. Changing excitation changes only the kVAR sharing and power factor.")
Q("A slip-ring induction motor runs at 1440 rpm on full load from a 50 Hz supply. The number of poles and the slip are",
  "4 poles and 4 % slip", "6 poles and 4 % slip", "4 poles and 3 % slip", "2 poles and 52 % slip",
  "Nearest synchronous speed above 1440 is 1500 rpm → P = 120 × 50/1500 = ==4==. s = (1500 − 1440)/1500 = ==4 %==.")
Q("Which of the following statements about a synchronous motor is NOT true?",
  "It is self-starting", "It needs DC excitation of the rotor", "It runs at constant speed from no load to full load", "It can operate at lagging, unity or leading power factor",
  "A synchronous motor is ==not self-starting== (average torque zero at standstill); damper windings or a pony motor are used to start it.")
Q("A star–delta starter gives a starting torque of –––––– of the direct-on-line starting torque.",
  "One-third", "One-half", "√3 times", "Three times",
  "Phase voltage in star = V/√3 → current and torque fall to ==1/3==. Autotransformer starter (tapping k): torque = k^{2} × DOL torque.")
Q("At starting, in a double-cage induction motor, most of the rotor current flows in the",
  "Outer cage (high resistance, low reactance)", "Inner cage (low resistance, high reactance)", "Both cages equally", "End rings only",
  "At s = 1 the inner cage's high leakage reactance forces current into the ==outer, high-resistance cage== → high starting torque. At running speed the inner, low-resistance cage carries most current.")
Q("If the supply voltage to an induction motor is reduced to 80 %, its starting torque becomes",
  "64 % of the original", "80 % of the original", "40 % of the original", "Unchanged",
  "T ∝ V^{2} → 0.8^{2} = ==0.64==. Halving the voltage gives ¼ of the torque.")
Q("In a BLDC motor, commutation is achieved by",
  "Electronic switching using rotor-position (Hall) sensors", "A mechanical commutator and brushes", "Slip rings", "Changing the supply frequency manually",
  "BLDC: permanent-magnet rotor (ferrite or rare-earth), ==electronic commutation== from Hall sensors or back-emf sensing.")
Q("In the three-dark-lamp method of synchronising an alternator, the switch should be closed when",
  "All three lamps are dark", "All three lamps are brightest", "The lamps flicker rapidly", "Two lamps are dark and one bright",
  "All lamps ==dark together== → voltages equal and in phase. If they go dark one after another, the phase sequence is wrong.")
Q("The no-load test on a three-phase induction motor is NOT used to find",
  "The equivalent rotor resistance", "The core loss", "The friction and windage loss", "The magnetising reactance",
  "No-load test → fixed losses and magnetising branch. ==Equivalent resistance/reactance and copper loss== come from the blocked-rotor test.")
Q("The voltage regulation of an alternator can be negative when the load power factor is",
  "Leading", "Lagging", "Unity", "Zero lagging",
  "At ==leading p.f.== armature reaction is magnetising, so the terminal voltage rises above E_{0} on load → negative regulation.")
Q("In the low-slip (normal running) region, the torque of an induction motor is approximately proportional to",
  "Slip s", "1/s", "s^{2}", "1/s^{2}",
  "T ∝ sE_{2}^{2}R_{2}/(R_{2}^{2} + (sX_{2})^{2}). For small s, sX_{2} ≪ R_{2} → ==T ∝ s==. In the high-slip region T ∝ 1/s.")
Q("The short-circuit test of a transformer is usually done on the HV side because",
  "The rated current of the HV winding is smaller and the voltage needed is low", "The HV side has fewer turns", "The core loss is measured on the HV side", "The LV side cannot carry current",
  "SC test needs only 5–10 % of rated voltage at ==rated current, which is lower on the HV side== → convenient meters. The OC test is done on the LV side at rated voltage.")
Q("A compound generator whose full-load terminal voltage is less than its no-load voltage is",
  "Under-compounded", "Over-compounded", "Flat (level) compounded", "Differentially compounded only",
  "==Under-compounded: V_{FL} < V_{NL}==. Flat: V_{FL} = V_{NL}. Over: V_{FL} > V_{NL} (compensates feeder drop).")
Q("If the secondary turns of a transformer are tripled and the primary voltage is halved (frequency unchanged), the secondary voltage becomes",
  "1.5 times", "6 times", "2/3 times", "Unchanged",
  "V_{2} = V_{1}(N_{2}/N_{1}) → ½ × 3 = ==1.5 times==.")
Q("At constant supply voltage and frequency, the iron loss of a transformer",
  "Remains constant from no load to full load", "Increases with the square of load", "Decreases with load", "Is zero on load",
  "Core flux φ ≈ V/(4.44fN) is constant → ==iron loss constant== (fixed loss). Copper loss ∝ (load)^{2}.")
Q("A DC generator gives 220 V at 1000 rpm. With the same field current, at 750 rpm it gives",
  "165 V", "293 V", "220 V", "124 V",
  "E ∝ φN → 220 × 750/1000 = ==165 V==.")
Q("A 230 V DC motor with armature resistance 0.25 Ω develops a back emf of 220 V. The armature current is",
  "40 A", "920 A", "10 A", "4 A",
  "I_{a} = (V − E_{b})/R_{a} = (230 − 220)/0.25 = ==40 A==.")
Q("Lap winding is suitable for DC machines of",
  "High current and low voltage", "Low current and high voltage", "Low current and low voltage", "High voltage only",
  "Lap: A = P parallel paths → ==high current, low voltage==. Wave: A = 2 → high voltage, low current.")
Q("The no-load current of a practical transformer is about",
  "2–5 % of full-load current, lagging the voltage by nearly 80°", "50 % of full-load current at unity p.f.", "Equal to full-load current", "Zero",
  "No-load current is small (==2–5 %==) and mostly magnetising, so the no-load p.f. is low (0.1–0.2). An ideal transformer has no losses and no leakage.")
Q("A 200 kVA transformer has an iron loss of 1600 W and its maximum efficiency occurs at 80 % of full load. Its full-load copper loss is",
  "2500 W", "2000 W", "1280 W", "1600 W",
  "At maximum efficiency, copper loss = iron loss: x^{2}P_{cu,FL} = 1600 → P_{cu,FL} = 1600/0.64 = ==2500 W==.")
Q("A star–star transformer bank without neutral or tertiary winding suffers mainly from",
  "Third-harmonic voltages (oscillating neutral)", "Low efficiency", "No phase shift", "Excessive copper loss",
  "Third-harmonic magnetising currents have no path → flux and phase voltages distort (==oscillating neutral==). A ==delta tertiary winding== provides the path.")
Q("A DC series motor (total resistance 1 Ω) takes 20 A from 230 V. If a 4 Ω resistor is added in series and the current stays at 20 A, the back emf becomes",
  "130 V", "210 V", "150 V", "110 V",
  "Before: E_{b} = 230 − 20 × 1 = 210 V. After: E_{b} = 230 − 20 × 5 = ==130 V== (speed falls in the same ratio, since flux is unchanged).")
Q("The silica gel in a transformer breather is used to",
  "Absorb moisture from the air entering the conservator", "Cool the oil", "Absorb the humming noise", "Detect gas from internal faults",
  "==Silica gel dries the incoming air== (blue → pink when saturated). Hum is due to magnetostriction; incipient faults are detected by the Buchholz relay.")

# ============================================================ 11. Power Electronics & Drives (15)
section("Power Electronics & Drives")
Q("The figure shows the gate pulse and the inductor current i_{L} of a boost converter. Energy is stored in the inductor and then transferred to the load during the intervals",
  "Stored: 0 ≤ t ≤ t_{on};  transferred: t_{on} ≤ t ≤ T", "Stored: t_{on} ≤ t ≤ T;  transferred: 0 ≤ t ≤ t_{on}",
  "Stored: 0 ≤ t ≤ T;  transferred: never", "Stored and transferred together throughout 0 ≤ t ≤ T",
  "Switch ON (0–t_{on}): i_{L} rises → ==energy stored== in L. Switch OFF (t_{on}–T): the diode conducts and L (plus the source) ==delivers energy== to the load → V_{o} = V_{s}/(1 − D).\n• Regenerative braking of a DC motor by a chopper works the same way, with the motor emf as the source.", fig="boost_wave")
Q("Which statements about UPS systems are correct?\n1. In an online UPS the load is always fed through the inverter.\n2. An offline UPS has a transfer time of a few milliseconds.\n3. An online UPS has lower efficiency than an offline UPS.\n4. An offline UPS gives better isolation from mains disturbances.",
  "1, 2 and 3", "1 and 4 only", "2 and 4 only", "1, 2, 3 and 4",
  "Online (double conversion): no interruption, full isolation, but more loss. Offline: switches to inverter on failure (few ms break). Statement 4 is false → ==1, 2 and 3==.\n• Battery rating is in ampere-hour (Ah).")
Q("Increasing the rotor resistance of a slip-ring induction motor",
  "Increases the slip at maximum torque but leaves the maximum torque unchanged", "Increases the maximum torque", "Reduces the starting torque always", "Increases the speed at constant torque",
  "T_{max} ∝ E^{2}/(2X_{2}) — ==independent of R_{2}==; s_{maxT} = R_{2}/X_{2} rises. For a constant-torque load the speed falls.")
Q("A thyristor with turn-off time t_{q} = 100 μs is used in a load-commutated inverter at 50 Hz. The minimum margin angle needed is about",
  "1.8°", "18°", "0.18°", "3.6°",
  "γ > ωt_{q} = 2π × 50 × 100 × 10^{−6} = 0.0314 rad = ==1.8°==.")
Q("Refer to the chopper output waveform shown (supply 200 V). The average and RMS values of the load voltage are respectively",
  "50 V and 100 V", "100 V and 50 V", "50 V and 70.7 V", "25 V and 100 V",
  "D = t_{on}/T = 1/4 = 0.25. V_{avg} = DV_{s} = ==50 V==; V_{rms} = √D V_{s} = 0.5 × 200 = ==100 V==.", fig="chopper_wave")
Q("The converter that provides four-quadrant operation of a DC motor is the",
  "Dual converter", "Semi-converter", "Half-wave converter", "Diode bridge rectifier",
  "Semi-converter and half-wave: one quadrant. Full converter: two quadrants (rectifying and inverting). ==Dual converter: four quadrants==.")
Q("A separately excited DC motor on 220 V has R_{a} = 1 Ω and K_{m} = 2 V·s/rad. For a load torque of 40 N·m, its speed is about",
  "955 rpm", "1000 rpm", "1050 rpm", "100 rpm",
  "I_{a} = T/K_{m} = 40/2 = 20 A. E_{b} = 220 − 20 × 1 = 200 V. ω = E_{b}/K_{m} = 100 rad/s → N = 100 × 60/2π ≈ ==955 rpm==.")
Q("Which statements about the IGBT are correct?\n1. It is voltage-controlled.\n2. It is a three-terminal device.\n3. Conductivity modulation (minority carriers) lowers its on-state drop.\n4. It is current-controlled like a BJT.",
  "1, 2 and 3", "2 and 4 only", "1 and 4 only", "3 and 4 only",
  "IGBT = MOS gate + bipolar conduction: ==1, 2 and 3==. IGCT/GTO are current-controlled, hard turn-off devices.")
Q("For a single-phase square-wave (180° pulse) inverter with DC input V_{s}, the RMS value of the fundamental output voltage is",
  "2√2 V_{s}/π (≈ 0.9 V_{s})", "4V_{s}/π", "√6 V_{s}/π", "V_{s}/√2",
  "Fundamental peak = 4V_{s}/π → RMS = 4V_{s}/(π√2) = ==2√2V_{s}/π ≈ 0.9V_{s}==.\n• Single-pulse PWM: pulse width 120° eliminates the 3rd harmonic.")
Q("Natural (line) commutation of thyristors occurs in",
  "AC phase-controlled rectifiers", "DC choppers", "Voltage source inverters feeding R loads", "DC–DC boost converters",
  "In AC circuits the current passes through zero naturally → ==line commutation==. DC circuits need forced commutation, or self-commutating devices turned off by their gate (GTO, IGBT).")
Q("Which features distinguish a power diode from a signal diode?\n1. Larger junction area\n2. A lightly doped n^{−} drift layer\n3. Larger reverse-recovery charge\n4. Lower forward drop at all currents",
  "1, 2 and 3", "1 and 4 only", "2 and 4 only", "1, 2, 3 and 4",
  "The drift layer gives high blocking voltage but more stored charge and a higher on-state drop → ==1, 2 and 3==.")
Q("Thyristors used in a DC chopper need forced commutation because",
  "A DC supply has no natural current zero", "Their holding current is zero", "They cannot be triggered by the gate", "DC voltage is too low",
  "With DC the current never falls to zero by itself, so ==forced commutation== (auxiliary L–C circuits) is needed. PWM inverters using thyristors also need forced commutation.")
Q("A single-phase half-wave diode rectifier is fed from 230 V RMS. The average output voltage is about",
  "103.5 V", "207 V", "230 V", "325 V",
  "V_{dc} = V_{m}/π = 0.45 V_{rms} = 0.45 × 230 ≈ ==103.5 V==. Full-wave: 2V_{m}/π = 0.9V_{rms} = 207 V.")
Q("Spurious turn-on of a thyristor by a high dv/dt is prevented by",
  "An RC snubber across the device", "A series inductor only", "Increasing the gate current", "A freewheeling diode",
  "==RC snubber limits dv/dt==; a series inductor limits di/dt. Delay time is reduced by a high gate current and a higher anode voltage.")
Q("A series-resonant (load-commutated) inverter has L = 1 mH and C = 10 μF. For load commutation the load resistance must be",
  "Less than 20 Ω", "Greater than 20 Ω", "Exactly 20 Ω", "Greater than 40 Ω",
  "The RLC load must be ==under-damped==: R < 2√(L/C) = 2√(10^{−3}/10^{−5}) = 2 × 10 = ==20 Ω==, so the current reverses naturally and turns the thyristor off.")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figs03", os.path.join(_here, "figs-full-mock-03.py"))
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

seed = int(sys.argv[2]) if len(sys.argv) > 2 else 55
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
  "id": "tnpsc-ae-full-mock-03", "exam": "TNPSC AE",
  "title": "Full Mock Test 3",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "A complete 200-question practice paper covering all 11 subjects of the TNPSC AE (Electrical) syllabus — 300 marks, 3 hours.",
    "Circuit diagrams, graphs and flowcharts are where many candidates lose marks. Practise them calmly here and they will become your strength.",
    "All questions carry equal marks (1½ each). There is no negative marking, so attempt every question you can.",
    "Each question has options (A) to (D) and (E) Answer not known. Choose (E) only if you really cannot work it out.",
    "Use the section tabs or the question palette to move between subjects. The timer keeps running even if you close the page.",
    "After you submit, every solution is explained step by step with a Quick recap of related points — reading them is like revising the whole syllabus once more."
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Full Mock Test 3 – modelled on the 2025 Code 400 paper pattern (modified, not copied).\n"
       "// Generated by tools/gen-tnpsc-ae-full-mock-03.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-full-mock-03\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
