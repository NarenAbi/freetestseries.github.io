# Generates data/tnpsc-ae-full-mock-02.js: Full Mock Test 2 (TNPSC AE Electrical, Code 400 pattern).
# Modelled question by question on the 2026 paper: same areas, same order, same style,
# but with changed numbers or the reverse question, never the identical one.
# Q(question, correct, wrong1, wrong2, wrong3, explanation) -> options shuffled (seeded).
# K(question, [A, B, C, D], answer_index, explanation)     -> order kept (lists, matching, statements).
# _{x} subscript, ^{x} superscript, \n line break, ==text== highlighted answer, "Tip:" line = exam tip.
import json, random, re, html, sys
from collections import Counter

SECTIONS = []
def section(name): SECTIONS.append((name, []))
def Q(q, c, w1, w2, w3, e, fig=None): SECTIONS[-1][1].append(("shuffle", q, [c, w1, w2, w3], 0, e, fig))
def K(q, opts, a, e, fig=None): SECTIONS[-1][1].append(("keep", q, opts, a, e, fig))

# ============================================================ 1. Renewable Energy (23)
section("Renewable Energy")
Q("As per MNRE, a site is treated as wind-potential if its annual mean wind power density at 50 m hub height exceeds ––––––, and a wind farm needs about –––––– of land.",
  "200 W/m^{2}, 12 hectares/MW", "12 W/m^{2}, 200 hectares/MW", "200 W/m^{2}, 120 hectares/MW", "2000 W/m^{2}, 1.2 hectares/MW",
  "MNRE norms: wind power density > ==200 W/m^{2}== at 50 m hub height; land requirement about ==12 ha per MW== of installed capacity.\nTip: remember the pair “200 – 12” and that the height is 50 m.")
K("Arrange the following in DESCENDING order of specific energy (Wh/kg), as seen on a Ragone plot.\n1. Supercapacitor\n2. Li-ion battery\n3. Electrolytic capacitor\n4. Fuel cell\n5. Lead-acid battery",
  ["4, 2, 5, 1, 3", "3, 1, 5, 2, 4", "2, 4, 5, 3, 1", "4, 5, 2, 1, 3"], 0,
  "Specific energy: fuel cell (highest) > Li-ion > lead-acid > supercapacitor > electrolytic capacitor (lowest).\nSo the order is ==4, 2, 5, 1, 3==.\nTip: specific POWER is the reverse — capacitors are highest, fuel cells lowest.")
Q("Which of the following is a DISADVANTAGE of wind energy?",
  "Wind is irregular and site-specific, so the output fluctuates", "No fuel cost once the plant is built", "No emissions during operation", "It is a renewable, inexhaustible source",
  "Wind power is free of fuel cost and pollution, but the wind is ==variable and site-dependent==, so output fluctuates and storage or backup is needed.")
Q("In a stand-alone micro-hydro plant using a self-excited induction generator, the Induction Generator Controller (IGC) keeps voltage and frequency constant by",
  "Diverting surplus power to a dump (ballast) load", "Adjusting the turbine guide vanes", "Changing the number of poles", "Varying the DC field current of the rotor",
  "The turbine runs at full water flow. The IGC uses thyristors to switch the surplus electrical power into a ==dump (ballast) load==, so the generator always sees constant total load → constant voltage and frequency.\nA cage induction generator has no DC field to adjust.")
Q("In India (MNRE classification), hydro plants of capacity up to –––––– are classified as Small Hydro Plants.",
  "25 MW", "5 MW", "100 MW", "250 MW",
  "Small hydro: ==up to 25 MW== (mini up to 2 MW, micro up to 100 kW). They are usually low-head, small-capacity schemes.")
Q("The Short-Circuit Ratio (SCR) used to judge the strength of the grid at the point where a wind farm is connected is defined as",
  "Short-circuit MVA of the grid at the connection point ÷ rated MW of the wind farm", "Rated MW of the wind farm ÷ short-circuit MVA of the grid",
  "X/R ratio of the grid impedance", "Fault current of the generator ÷ its rated current",
  "SCR = ==S_{sc} (grid, at PCC) / P_{rated} (wind farm)==. A high SCR means a strong grid. The grid impedance angle is described separately by the ratio X/R.")
Q("A wind turbine has a swept area of 150 m^{2}. Wind speed is 10 m/s, air density 1.2 kg/m^{3} and power coefficient C_{p} = 0.4. The power extracted is",
  "36 kW", "90 kW", "3.6 kW", "360 kW",
  "Power in the wind P = ½ρAV^{3} = 0.5 × 1.2 × 150 × 10^{3} = 90 kW.\nPower extracted = C_{p} × P = 0.4 × 90 = ==36 kW==.\nTip: C_{p} can never exceed 0.593 (Betz limit).")
Q("A wind farm delivers 60 MW into a grid whose peak load is 240 MW. The wind penetration is",
  "25 %", "4 %", "40 %", "75 %",
  "Penetration = wind power / peak load = 60/240 = ==25 %==. This is within the 20–30 % that a conventional grid can usually absorb without special measures.")
Q("In a SERIES hybrid electric vehicle,",
  "The IC engine only drives a generator, and the wheels are driven only by the electric motor", "Both the engine and the motor drive the wheels mechanically",
  "There is no battery on board", "The vehicle runs only on an IC engine",
  "Series hybrid: engine → generator → battery/motor → wheels. ==Only the motor drives the wheels.==\nIn a parallel hybrid, two power sources (engine and motor) both propel the vehicle.")
Q("The electrolyte used in a Solid Oxide Fuel Cell (SOFC) is",
  "Yttria-stabilised zirconia (a ceramic)", "Potassium hydroxide solution", "Phosphoric acid", "A proton-exchange polymer membrane",
  "SOFC uses a solid ceramic ==yttria-stabilised zirconia (YSZ)== and runs at 600–1000 °C. KOH → alkaline FC, H_{3}PO_{4} → PAFC, polymer membrane → PEMFC (Proton Exchange Membrane FC).")
Q("In a wide-area monitoring system, time-stamped data from many Phasor Measurement Units (PMUs) are collected and time-aligned by a",
  "Phasor Data Concentrator (PDC)", "Remote Terminal Unit (RTU)", "Intelligent Electronic Device (IED)", "Digital fault recorder",
  "PMUs sample voltages/currents synchronised by GPS. Their streams go to a ==Phasor Data Concentrator==, which aligns them by time stamp for the control centre.")
Q("During night time the surface wind flows",
  "From land to sea", "From sea to land", "Only over the sea", "Only over land",
  "At night land cools faster than the sea, so air above land is cooler and denser → high pressure over land → ==land breeze, land to sea==.\nBy day it is the reverse (sea breeze).")
Q("An advantage of a vertical-axis (Darrieus) wind turbine over a horizontal-axis turbine is that",
  "The gearbox and generator can be placed at ground level and no yaw mechanism is needed", "It has a much higher power coefficient",
  "It is always self-starting", "It needs a taller tower",
  "VAWTs accept wind from any direction (==no yaw drive==) and keep the heavy ==gearbox and generator at ground level==. In a HAWT these sit in the nacelle at the top of the tower.")
Q("In the Fractional Open-Circuit Voltage (FOCV) MPPT method, V_{mpp} is estimated as k × V_{oc}, where k is typically",
  "0.71 < k < 0.78", "0.30 < k < 0.35", "0.45 < k < 0.55", "0.95 < k < 1.0",
  "FOCV: V_{mpp} ≈ ==(0.71–0.78) V_{oc}==.\nFor the Fractional Short-Circuit Current method: I_{mpp} ≈ (0.78–0.92) I_{sc}.")
Q("A crystalline silicon PV module of 1 m^{2} area and 15 % efficiency is tested at STC (1000 W/m^{2}). Its peak output power is",
  "150 W", "15 W", "1.5 kW", "1000 W",
  "P = η × G × A = 0.15 × 1000 × 1 = ==150 W==.\n(A one-square-foot module, 0.093 m^{2}, gives only about 10–12 W.)")
Q("A 2 kW heater is used for 3 hours. The energy consumed in kilojoules is",
  "21 600 kJ", "6000 kJ", "21.6 kJ", "360 kJ",
  "Energy = 2 × 3 = 6 kWh. Since 1 kWh = 3600 kJ, energy = 6 × 3600 = ==21 600 kJ==.")
Q("A fixed, south-facing solar panel in Tamil Nadu receives the maximum radiation when the sun is",
  "At solar noon (around 12 noon)", "Just after sunrise", "Three hours after noon", "Just before sunset",
  "At ==solar noon== the sun is highest and the path through the atmosphere is shortest, so the window 11 am – 2 pm gives the most energy.")
Q("Solar radiation is called ‘short-wave’ radiation because about 99 % of it lies at wavelengths",
  "Below 4 μm", "Above 10 μm", "Between 10 μm and 50 μm", "Below 0.1 μm",
  "About ==99 % of solar radiation is below 4 μm== (UV, visible and near-IR). Radiation from the earth is long-wave (above 4 μm, peak near 10 μm).")
Q("The direct (beam) component of solar radiation is measured with a",
  "Pyrheliometer", "Pyranometer", "Anemometer", "Sunshine recorder",
  "==Pyrheliometer== points at the sun and measures beam radiation. Pyranometer measures global (beam + diffuse) radiation on a surface; with a shading ring it measures diffuse radiation.")
K("Which of the following is/are correctly paired?\n1. Pyranometer – global solar radiation\n2. Sunshine recorder – wind speed\n3. Anemometer – solar radiation\n4. Pyrheliometer – humidity",
  ["1 only", "2 and 3 only", "1 and 4 only", "1, 2, 3 and 4"], 0,
  "Only ==1== is correct. Sunshine recorder → hours of bright sunshine; anemometer → wind speed; pyrheliometer → beam radiation.")
Q("The solar constant (1367 W/m^{2}) expressed in kJ/(m^{2}·h) is about",
  "4921 kJ/(m^{2}·h)", "1367 kJ/(m^{2}·h)", "380 kJ/(m^{2}·h)", "82 kJ/(m^{2}·h)",
  "1367 W/m^{2} = 1367 J/s per m^{2}. In one hour: 1367 × 3600 = 4.921 × 10^{6} J = ==4921 kJ/(m^{2}·h)==.")
Q("Which of the following is NOT a renewable energy source?",
  "Natural gas", "Biomass", "Tidal energy", "Geothermal energy",
  "Renewable sources are regenerative/inexhaustible. ==Natural gas is a fossil fuel== — depletable.")
Q("A PV module of 24 V nominal rating (for charging a 24 V battery) typically has",
  "72 cells in series", "24 cells in series", "36 cells in series", "48 cells in series",
  "Each silicon cell gives about 0.5 V at maximum power. A 12 V module uses 36 cells (V_{mp} ≈ 17–18 V). A 24 V module uses ==72 cells==.")

# ============================================================ 2. Signals, DSP & Communication (9)
section("DSP & Communication")
Q("Which of the following is NOT an effect of finite word length in a digital filter?",
  "Aliasing due to a low sampling rate", "Quantisation of the filter coefficients", "Round-off noise in multiplication", "Overflow in addition (limit cycles)",
  "The four finite-word-length effects are: input (ADC) quantisation, coefficient quantisation, product round-off, and overflow.\n==Aliasing== comes from sampling below the Nyquist rate, not from word length.")
Q("The number of complex multiplications needed for a 32-point radix-2 FFT is",
  "80", "1024", "160", "32",
  "Radix-2 FFT: (N/2) log_{2}N = 16 × 5 = ==80== complex multiplications.\nDirect DFT would need N^{2} = 1024.")
Q("In the bilinear transformation, the analog frequency Ω and the digital frequency ω are related by",
  "Ω = (2/T) tan(ω/2)", "Ω = ω/T", "Ω = (2/T) sin(ω/2)", "Ω = (T/2) tan(ω/2)",
  "s = (2/T)(1 − z^{−1})/(1 + z^{−1}) gives ==Ω = (2/T) tan(ω/2)== — a non-linear mapping called frequency warping, corrected by pre-warping.")
Q("The discrete-time system y(n) = x(2n) is",
  "Linear and time-variant", "Linear and time-invariant", "Non-linear and time-invariant", "Non-linear and time-variant",
  "Linear: scaling/adding inputs scales/adds outputs. But delaying the input by k gives x(2n − k), while delaying the output gives x(2n − 2k) — not equal, so ==time-variant== (a down-sampler).")
Q("In Time Division Multiplexing (TDM), the different message signals",
  "Use the full channel bandwidth in different time slots", "Occupy different frequency bands at the same time", "Use different wavelengths of light", "Use different spreading codes at the same time",
  "TDM: each signal gets ==its own time slot==, sampled in turn. FDM: different frequency bands (AM or FM carriers). WDM: different wavelengths. CDMA: codes.")
Q("In delta modulation, slope overload distortion occurs when",
  "The step size is too small to follow a steeply rising signal", "The step size is too large for a slowly varying signal",
  "The sampling rate is very high", "The input signal is constant",
  "Slope overload: Δ × f_{s} < slope of the signal, so the staircase ==cannot keep up==. Too large a step on a flat signal gives granular noise. Adaptive DM varies Δ to reduce both.")
Q("For an 8-point DFT computed directly, the numbers of complex multiplications and complex additions are",
  "64 and 56", "56 and 64", "12 and 24", "24 and 12",
  "Direct DFT: N^{2} = ==64 multiplications== and N(N − 1) = ==56 additions==.\n8-point FFT: (N/2)log_{2}N = 12 multiplications, N log_{2}N = 24 additions.")
Q("In an AM transmitter the carrier power is 800 W and the total radiated power is 900 W. The modulation index is",
  "0.5", "0.25", "0.707", "1",
  "P_{t} = P_{c}(1 + m^{2}/2) → 900/800 = 1.125 → m^{2}/2 = 0.125 → m^{2} = 0.25 → ==m = 0.5==.")
Q("The line code that has a transition in the middle of EVERY bit period, making it self-clocking, is",
  "Manchester (Bi-phase-L)", "NRZ-L", "NRZ-M", "Unipolar NRZ",
  "==Manchester / Bi-phase-L== always has a mid-bit transition (and sometimes one at the bit edge), so the receiver can recover the clock. NRZ codes have no mid-bit transition.")

# ============================================================ 3. Microprocessors & PLC (6)
section("Microprocessors & PLC")
Q("The 8253/8254 programmable interval timer contains",
  "Three independent 16-bit down counters", "Two independent 8-bit up counters", "Four independent 16-bit counters", "One 16-bit counter with three modes",
  "8253: ==three 16-bit down counters==, each with six modes (0–5), counting in binary or BCD, clock up to 2.6 MHz (8254: 10 MHz).")
Q("The 8051 microcontroller has –––––– bytes of internal RAM and –––––– I/O port lines.",
  "128, 32", "256, 32", "128, 40", "64, 24",
  "8051: 4 KB on-chip ROM, ==128 bytes RAM==, four 8-bit ports = ==32 I/O lines==, two 16-bit timers, one serial port, five interrupt sources.")
Q("In the 8255 PPI, the port that can be operated in Mode 2 (bidirectional handshake mode) is",
  "Port A only", "Port B only", "Port C only", "Both Port A and Port B",
  "Mode 2 is available ==only for Port A==; five lines of Port C then act as handshake signals. Mode 1 is available for Ports A and B.")
Q("Mode 3 of the 8253 timer is the",
  "Square-wave generator", "Rate generator", "Hardware-triggered one-shot", "Software-triggered strobe",
  "Modes: 0 – interrupt on terminal count, 1 – hardware one-shot, 2 – rate generator, ==3 – square-wave generator==, 4 – software strobe, 5 – hardware strobe.")
Q("The control flags of the 8086 microprocessor are",
  "TF, IF and DF", "CF, PF and AF", "ZF, SF and OF", "CF, ZF and IF",
  "8086 has 9 active flags: 6 status (CF, PF, AF, ZF, SF, OF) and ==3 control (TF – trap, IF – interrupt, DF – direction)==.")
Q("A Programmable Logic Controller (PLC) executes its program by",
  "Cyclic scanning: read inputs, execute the ladder logic, then update outputs", "Executing the program only once at power-on",
  "Responding only to analog signals", "Running the ladder rungs in random order",
  "PLC scan cycle: ==input scan → program scan → output scan==, repeated continuously. It mainly works on digital (ON/OFF) signals.")

# ============================================================ 4. Power Electronics & Drives (15)
section("Power Electronics & Drives")
K("The figure shows the stator voltage V versus supply frequency f of an induction-motor drive. Which statements are correct?\n1. Between O and A, the ratio V/f is kept constant.\n2. Beyond A, the ratio V/f is kept constant.\n3. Beyond A, V is held at its rated value.\n4. Beyond A, the air-gap flux falls (field-weakening region).",
  ["1, 3 and 4", "1 and 2 only", "2 and 3 only", "2, 3 and 4"], 0,
  "O → A (below base frequency): V/f constant → flux constant → constant-torque region.\nBeyond A: V cannot exceed its rating, so V is held constant while f rises → V/f and flux fall → constant-power (field-weakening) region.\nCorrect: ==1, 3 and 4==.", fig="vf_curve")
Q("A 4-pole synchronous motor runs on 60 Hz. It is rewound for 6 poles and fed at 50 Hz. Its new speed is",
  "1000 rpm", "1800 rpm", "1500 rpm", "1200 rpm",
  "Old speed = 120 × 60/4 = 1800 rpm. New N_{s} = 120f/P = 120 × 50/6 = ==1000 rpm==.")
Q("A 4-pole, 50 Hz induction motor runs at 1450 rpm. With constant V/f and constant load torque, the supply frequency is reduced to 30 Hz. The new speed is about",
  "850 rpm", "870 rpm", "900 rpm", "800 rpm",
  "Slip speed at 50 Hz = 1500 − 1450 = 50 rpm. With V/f constant and the same torque, slip speed stays the same.\nNew N_{s} = 120 × 30/4 = 900 rpm → speed = 900 − 50 = ==850 rpm==.")
Q("In a type-A (step-down) chopper feeding an RL-E load, the peak-to-peak ripple in load current is maximum when the duty cycle is",
  "0.5", "0.25", "0.9", "1.0",
  "ΔI ∝ D(1 − D), which is maximum at ==D = 0.5==. Ripple also falls with higher chopping frequency and larger inductance.")
K("Which of the following speed-control methods can be used for a SQUIRREL-CAGE induction motor?\n1. Stator voltage control\n2. Rotor resistance control\n3. V/f control\n4. Static Scherbius (slip-power recovery) drive\n5. Pole changing",
  ["1, 3 and 5", "2 and 4 only", "1, 2 and 3", "3, 4 and 5"], 0,
  "Rotor resistance control and slip-power recovery (Kramer/Scherbius) need access to the rotor → only for slip-ring (wound-rotor) motors.\nCage motor: ==1, 3 and 5==.")
Q("A separately excited DC motor fed from a single-phase semi-converter runs at 1200 rpm with firing angle 60°. If a single-phase full converter at the same firing angle (60°) is used, the speed becomes (neglect drops)",
  "800 rpm", "1200 rpm", "1800 rpm", "600 rpm",
  "Semi: V = (V_{m}/π)(1 + cos 60°) = 1.5 V_{m}/π.\nFull: V = (2V_{m}/π) cos 60° = 1.0 V_{m}/π.\nSpeed ∝ V → N = 1200 × (1/1.5) = ==800 rpm==.")
Q("For a fan load, if the speed is reduced to half, the power required becomes",
  "One-eighth", "One-half", "One-fourth", "Unchanged",
  "Fan: T ∝ ω^{2}, so P = Tω ∝ ω^{3}. (½)^{3} = ==1/8==.")
Q("In a single-phase square-wave voltage source inverter feeding a purely inductive load, each feedback diode conducts for",
  "90° in every half cycle", "180° in every half cycle", "0° (it never conducts)", "60° in every half cycle",
  "With pure L, current is triangular and lags the voltage by 90°. In each half cycle current first flows back to the source through the ==diodes for 90°==, then through the switches for 90°.")
Q("In single-pulse modulation of a single-phase inverter, the third harmonic is eliminated when the pulse width is",
  "120°", "60°", "90°", "180°",
  "Harmonic n is eliminated when the pulse width 2d = 360°/n. For n = 3: 2d = ==120°==. (For the 5th: 72°.)")
Q("A power MOSFET has a gate-source capacitance of 2 nF. The gate charge needed to raise V_{GS} from 0 to 15 V is",
  "30 nC", "7.5 nC", "133 nC", "3 nC",
  "Q = C × V = 2 × 10^{−9} × 15 = ==30 nC==.")
Q("The ripple factor of a single-phase full-wave rectifier with resistive load is",
  "0.482", "1.21", "0.0408", "1.11",
  "Ripple factor = √(FF^{2} − 1) = √(1.11^{2} − 1) = ==0.482==. Half-wave: 1.21. (1.11 is the form factor of the full-wave output.)")
Q("In a boost converter, the inductor",
  "Stores energy when the switch is ON and releases it to the load when the switch is OFF", "Is used only to block DC",
  "Carries zero current at all times", "Is connected in parallel with the load",
  "L and C are energy-storage/filter elements. In a boost converter the ==inductor charges during ON== and its voltage adds to the supply during OFF, giving V_{o} = V_{s}/(1 − D).")
Q("The lightly doped n^{−} drift region of a power diode increases the reverse breakdown voltage, but it also",
  "Increases the on-state voltage drop", "Reduces the junction area", "Makes the diode a majority-carrier device", "Eliminates reverse recovery",
  "A thick, lightly doped layer withstands high reverse voltage but has ==higher resistance → more forward drop== (reduced by conductivity modulation).")
Q("Operating an induction motor above base frequency at constant rated voltage is analogous, in a DC motor, to",
  "Field weakening (constant-power region)", "Armature voltage control (constant-torque region)", "Armature resistance control", "Dynamic braking",
  "Above base speed V cannot rise, so V/f falls → flux falls, exactly like ==field weakening== of a DC motor. Below base speed V/f control ≈ armature voltage control.")
Q("A step-down chopper operates from 200 V with T_{on} = 30 μs and T_{off} = 20 μs. The average output voltage is",
  "120 V", "80 V", "300 V", "200 V",
  "D = T_{on}/(T_{on} + T_{off}) = 30/50 = 0.6. V_{o} = D × V_{s} = 0.6 × 200 = ==120 V==. (Chopping frequency = 1/50 μs = 20 kHz.)")

# ============================================================ 5. Control Systems (16)
section("Control Systems")
Q("The phase crossover frequency of a system is the frequency at which the phase of G(jω)H(jω) is",
  "−180°", "0°", "−90°", "−270°",
  "Phase crossover: ∠GH = ==−180°== (gain margin is measured here). Gain crossover: |GH| = 1 (0 dB) (phase margin is measured here).")
Q("The stability of an LTI system is decided by the location of the",
  "Poles of the closed-loop transfer function", "Zeros of the closed-loop transfer function", "Zeros of the open-loop transfer function", "Initial conditions",
  "Stable if all ==closed-loop poles lie in the left half of the s-plane==. Zeros only change the shape of the transient response.")
Q("A PD controller in a feedback system mainly",
  "Increases damping and reduces overshoot, but amplifies high-frequency noise", "Eliminates steady-state error completely",
  "Reduces the system type by one", "Acts like a phase-lag network",
  "PD adds a zero → ==phase lead, more damping, faster response==. Derivative action amplifies noise. PI (lag-like) improves steady-state error.")
Q("For ẋ = Ax with A = [−1 1; 0 −1] and x(0) = [0; 1], the state x(t) is",
  "[t e^{−t}; e^{−t}]", "[e^{−t}; t e^{−t}]", "[e^{−t}; e^{−t}]", "[t; 1]",
  "e^{At} = e^{−t}[1 t; 0 1] (repeated eigenvalue −1).\nx(t) = e^{At}x(0) = e^{−t}[t; 1] = ==[t e^{−t}; e^{−t}]==.")
Q("For G(s)H(s) = K/[s(s + 2)(s + 4)(s + 6)], the angles of the root-locus asymptotes and the centroid are",
  "45°, 135°, 225°, 315° and −3", "60°, 180°, 300° and −4", "90°, 270° and −3", "45°, 135°, 225°, 315° and −4",
  "P − Z = 4 → angles = (2k + 1)180°/4 = ==45°, 135°, 225°, 315°==.\nCentroid = (0 − 2 − 4 − 6)/4 = ==−3==.")
Q("G(s) = 10(s + 3)/[(s + 1)(s + 2)] is written in partial fractions (as for the diagonal / modal canonical form). The residues at s = −1 and s = −2 are",
  "20 and −10", "−20 and 10", "10 and 20", "30 and −20",
  "At s = −1: 10(2)/(1) = ==20==. At s = −2: 10(1)/(−1) = ==−10==.\nCheck: 20/(s+1) − 10/(s+2) = (10s + 30)/[(s+1)(s+2)] ✓")
Q("For G(s) = 40/[s(s + 3)], the magnitude of G(jω) at ω = 4 rad/s is about",
  "6 dB", "0 dB", "20 dB", "−6 dB",
  "|G(j4)| = 40/(4 × √(16 + 9)) = 40/(4 × 5) = 2 → 20 log 2 = ==6 dB==.")
Q("The compensator with transfer function (s + 5)/(s + 1) is a",
  "Lag compensator", "Lead compensator", "Lag-lead compensator", "PID controller",
  "Gc = (s + z)/(s + p) with z = 5, p = 1. The pole is nearer the origin than the zero (p < z) → ==phase lag==. Lead has z < p.")
Q("For a unity-feedback system with G(s) = 20/[(s + 1)(s + 4)], the steady-state error for a unit step input is",
  "0.167", "0", "0.2", "0.05",
  "Type 0. K_{p} = lim G(s) as s → 0 = 20/4 = 5. e_{ss} = 1/(1 + K_{p}) = 1/6 = ==0.167==.")
Q("The characteristic equation s^{3} + 2s^{2} + 4s + K = 0 is stable for",
  "0 < K < 8", "K > 8", "0 < K < 4", "K < 0",
  "Routh: s^{3}: 1, 4 | s^{2}: 2, K | s^{1}: (8 − K)/2 | s^{0}: K.\nNeed (8 − K) > 0 and K > 0 → ==0 < K < 8==. At K = 8 the system oscillates.")
Q("A second-order system has ω_{n} = 10 rad/s and ζ = 0.6. Its damped natural frequency is",
  "8 rad/s", "6 rad/s", "10 rad/s", "4 rad/s",
  "ω_{d} = ω_{n}√(1 − ζ^{2}) = 10 × √(1 − 0.36) = 10 × 0.8 = ==8 rad/s==.")
Q("For a type-1 unity-feedback system, the steady-state errors for step, ramp and parabolic inputs are respectively",
  "0, finite, ∞", "finite, ∞, ∞", "0, 0, finite", "0, 0, 0",
  "Type 1: K_{p} = ∞ → e = 0 for step; K_{v} finite → ==finite ramp error 1/K_{v}==; K_{a} = 0 → ∞ for parabola.")
Q("Using Mason's gain formula, the transfer function x_{6}/x_{1} of the signal flow graph shown is",
  "0.833", "1.67", "10", "2",
  "Forward path P_{1} = 1 × 2 × 5 × 1 × 1 = 10.\nLoops: L_{1} = 2 × (−1) = −2 (x_{2}–x_{3}), L_{2} = 1 × (−3) = −3 (x_{4}–x_{5}). They do not touch.\nΔ = 1 − (L_{1} + L_{2}) + L_{1}L_{2} = 1 + 5 + 6 = 12. Δ_{1} = 1 (P_{1} touches both loops).\nT = P_{1}Δ_{1}/Δ = 10/12 = ==0.833==.", fig="sfg_mason")
Q("The number of roots of s^{3} + s^{2} + 2s + 8 = 0 in the right half of the s-plane is",
  "2", "0", "1", "3",
  "Routh first column: 1, 1, (1×2 − 8)/1 = −6, 8 → signs +, +, −, + → two sign changes → ==2 roots in the RHP==.")
Q("The impulse response of a system is e^{−2t}u(t). Its transfer function is",
  "1/(s + 2)", "1/(s − 2)", "s/(s + 2)", "2/(s + 2)",
  "Transfer function = Laplace transform of the impulse response: L{e^{−2t}} = ==1/(s + 2)==.")
Q("The unit-step response of a standard second-order system is shown (peak 1.163 at t = 0.363 s). The damping ratio ζ and natural frequency ω_{n} are",
  "ζ = 0.5, ω_{n} = 10 rad/s", "ζ = 0.5, ω_{n} = 8.66 rad/s", "ζ = 0.707, ω_{n} = 10 rad/s", "ζ = 0.163, ω_{n} = 10 rad/s",
  "M_{p} = 16.3 % = e^{−πζ/√(1−ζ^{2})} → ==ζ = 0.5==.\nt_{p} = π/ω_{d} → ω_{d} = π/0.363 = 8.66 rad/s; ω_{n} = ω_{d}/√(1 − ζ^{2}) = 8.66/0.866 = ==10 rad/s==.\n• Memory values: ζ = 0.5 → 16.3 %; ζ = 0.6 → 9.5 %; ζ = 0.707 → 4.3 %.", fig="step")
# ============================================================ 6. Power Systems (30)
section("Power Systems")
Q("The main protection used for internal phase-to-phase and earth faults in a large power transformer is",
  "Percentage biased differential protection", "IDMT overcurrent protection", "Distance protection", "Under-frequency protection",
  "Internal faults → ==differential (percentage biased) protection==. IDMT overcurrent relays act as back-up for external (through) faults.")
K("Match the fault (on phase a, or b–c) with its sequence-current condition.\nP. Single line-to-ground (a–g)\nQ. Line-to-line (b–c)\nR. Double line-to-ground (b–c–g)\n1. I_{a1} = I_{a2} = I_{a0}\n2. I_{a0} = 0 and I_{a1} = −I_{a2}\n3. V_{a1} = V_{a2} = V_{a0}",
  ["P–1, Q–2, R–3", "P–2, Q–1, R–3", "P–3, Q–2, R–1", "P–1, Q–3, R–2"], 0,
  "LG: the three sequence currents are equal. LL: no zero sequence, I_{a1} = −I_{a2}. LLG: the three sequence voltages are equal.\n==P–1, Q–2, R–3==.")
Q("The Ferranti effect in a long transmission line is caused by",
  "Line charging (capacitive) current flowing through the series inductance", "Corona loss", "Skin effect in the conductors", "High load current at lagging power factor",
  "At light or no load, the ==capacitive charging current through the line inductance== gives a voltage rise, so V_{receiving} > V_{sending}.")
Q("The sequence currents at a fault are I_{1} = −j2 pu, I_{2} = +j2 pu and I_{0} = 0. The fault is",
  "Line-to-line (LL)", "Single line-to-ground (LG)", "Double line-to-ground (LLG)", "Three-phase symmetrical",
  "I_{0} = 0 (no earth path) and I_{1} = −I_{2} → ==line-to-line fault==.\nLG: I_{1} = I_{2} = I_{0}; LLG: I_{1} + I_{2} + I_{0} = 0 with I_{0} ≠ 0; 3-phase: only I_{1}.")
Q("In load-flow studies, at a PV (generator) bus the quantities specified are",
  "Real power P and voltage magnitude |V|", "Real power P and reactive power Q", "Voltage magnitude |V| and angle δ", "Reactive power Q and angle δ",
  "PV bus: ==P and |V| specified==; Q and δ found. PQ (load) bus: P, Q specified (the majority of buses). Slack bus: |V| and δ specified.")
Q("A 100 MVA generator has an inertia constant H = 4 MJ/MVA. The kinetic energy stored in the rotor at synchronous speed is",
  "400 MJ", "25 MJ", "104 MJ", "40 MJ",
  "KE = H × S = 4 × 100 = ==400 MJ==.")
Q("The Buchholz relay is used to protect",
  "Oil-immersed transformers against incipient internal faults", "Alternators against loss of excitation", "Transmission lines against lightning", "Induction motors against single phasing",
  "Gas produced by slow internal faults collects in the Buchholz relay (between tank and conservator) → alarm; a severe fault causes an oil surge → trip. Used for ==oil-filled transformers== above about 500 kVA.")
Q("An overcurrent relay has a current setting of 125 % on a 5 A relay and is fed by a CT of ratio 400/5. For a fault current of 4000 A, the plug setting multiplier (PSM) is",
  "8", "10", "6.25", "12.5",
  "Relay current = 4000 × 5/400 = 50 A. Setting = 1.25 × 5 = 6.25 A.\nPSM = 50/6.25 = ==8==.")
Q("The critical clearing angle of a synchronous machine after a fault is found using the",
  "Equal area criterion", "Swing equation solved only at steady state", "Routh-Hurwitz criterion", "Gauss–Seidel method",
  "The ==equal area criterion== gives the critical clearing angle; the critical clearing time follows from it. Faster clearing improves transient stability.")
Q("Disturbances such as harmonics, voltage sag, swell and flicker in a distribution feeder are recorded with a",
  "Power quality analyser", "Megger", "Earth tester", "Tong tester (clamp ammeter)",
  "A ==power quality analyser== records harmonics (THD), sags, swells, flicker, unbalance and transients.")
Q("If the spacing between the conductors of an overhead line is increased, the line capacitance",
  "Decreases", "Increases", "Remains the same", "Becomes zero",
  "C = 2πε/ln(D/r). Larger D → larger ln(D/r) → ==smaller C==. (Inductance L = 2 × 10^{−7} ln(D/r') increases.)")
Q("Restructuring (deregulation) of the electricity industry mainly means",
  "Unbundling generation, transmission and distribution into separate entities and allowing competition", "Merging all utilities into one state monopoly",
  "Removing all transmission lines", "Fixing a single tariff for all consumers",
  "Deregulation ==separates G, T and D== (unbundling), introduces competition in generation and supply, with an independent system operator running the grid.")
Q("In an extremely inverse overcurrent relay, the operating time is approximately proportional to",
  "1/I^{2}", "1/I", "I", "Independent of I",
  "IEC curves: standard inverse t = 0.14/(PSM^{0.02} − 1); very inverse ≈ 1/I; ==extremely inverse t = 80/(PSM^{2} − 1) ≈ 1/I^{2}==.")
Q("Transient stability of a power system refers to its ability to remain in synchronism after",
  "A large, sudden disturbance such as a fault", "A small, gradual change in load", "A slow change in fuel cost", "Normal daily load variation",
  "Steady-state stability → small, gradual disturbances. ==Transient stability → large sudden disturbances== (faults, line tripping, loss of a generator).")
Q("A circuit breaker has a symmetrical breaking current of 20 kA (rms). Its rated making current is",
  "51 kA (peak)", "20 kA (peak)", "28.3 kA (peak)", "40 kA (peak)",
  "Making current = 2.55 × symmetrical breaking current = 2.55 × 20 = ==51 kA peak== (√2 × 1.8 for doubling of the asymmetric peak).")
Q("A generator reactance is 0.2 pu on its own rating of 25 MVA, 33 kV. On a base of 100 MVA, 30 kV it becomes",
  "0.968 pu", "0.661 pu", "0.8 pu", "0.727 pu",
  "Z_{new} = Z_{old} × (MVA_{new}/MVA_{old}) × (kV_{old}/kV_{new})^{2} = 0.2 × 4 × (33/30)^{2} = 0.8 × 1.21 = ==0.968 pu==.")
Q("Because transmission lines have a high X/R ratio, the flow of ACTIVE power between two buses is mainly controlled by",
  "The phase angle difference δ between the bus voltages", "The difference in voltage magnitudes", "The line resistance", "The frequency of the supply",
  "P ≈ (V_{1}V_{2}/X) sin δ → ==active power depends on δ==. Reactive power depends mainly on the voltage magnitude difference.")
Q("The dielectric loss in a cable of capacitance C, at voltage V and angular frequency ω, with dielectric loss angle δ is",
  "ωCV^{2} tan δ", "ωCV^{2} sin δ cos δ", "V^{2}/(ωC)", "ωCV tan δ",
  "Charging current I_{c} = ωCV; loss component = I_{c} tan δ. P = V × ωCV tan δ = ==ωCV^{2} tan δ==. (Cable p.f. = cos φ = sin δ ≈ tan δ.)")
Q("The energy released by the fission of one U-235 nucleus is about",
  "200 MeV", "2 MeV", "20 eV", "2000 MeV",
  "Each fission gives about ==200 MeV==. That is why 1 kg of U-235 equals roughly 4500 tonnes of coal.")
Q("The hydraulic turbine with the LOWEST specific speed is the",
  "Pelton wheel", "Francis turbine", "Kaplan turbine", "Propeller turbine",
  "Pelton (impulse, high head): N_{s} ≈ 10–35 per jet. Francis: 50–300 (medium head). Kaplan/propeller: 300–1000 (low head). ==Lowest → Pelton.==")
Q("A 6-pulse bridge converter has a commutation reactance X_{c} = 2 Ω per phase and carries a DC current of 300 A. The drop in average DC voltage due to overlap is about",
  "573 V", "1800 V", "191 V", "382 V",
  "ΔV_{d} = 3X_{c}I_{d}/π = 3 × 2 × 300/π = 1800/π ≈ ==573 V==.")
Q("In the Gauss–Seidel load-flow method, the acceleration factor commonly used is about",
  "1.6", "0.5", "3.0", "0.1",
  "An ==acceleration factor of about 1.6== (between 1.4 and 1.7) cuts the number of iterations. Too large a value can make the solution diverge.")
Q("An overhead line has a span of 200 m, conductor weight 6 N/m and horizontal tension 15 000 N. The sag (supports at equal level) is",
  "2 m", "4 m", "1 m", "8 m",
  "Sag = wL^{2}/(8T) = 6 × 200^{2}/(8 × 15000) = 240000/120000 = ==2 m==.")
K("Match the device with its purpose.\nP. Shunt reactor\nQ. Series capacitor\nR. Static VAR compensator (SVC)\nS. Synchronous condenser\n1. Absorbs reactive power at light load (controls Ferranti rise)\n2. Increases power transfer by reducing the line reactance\n3. Fast thyristor-controlled reactive power support\n4. Rotating machine giving continuously variable leading or lagging VAR",
  ["P–1, Q–2, R–3, S–4", "P–2, Q–1, R–4, S–3", "P–1, Q–3, R–2, S–4", "P–4, Q–2, R–3, S–1"], 0,
  "==P–1, Q–2, R–3, S–4==. Series capacitors are also used for compensation; a synchronous condenser is an over/under-excited synchronous motor on no load.")
Q("A 50 MW station has a load factor of 0.5 and uses 0.9 kg of coal per kWh generated. The coal needed per year is about",
  "197 100 tonnes", "394 200 tonnes", "98 550 tonnes", "21 900 tonnes",
  "Energy = 50 MW × 0.5 × 8760 h = 219 000 MWh = 219 × 10^{6} kWh.\nCoal = 219 × 10^{6} × 0.9 = 197.1 × 10^{6} kg = ==197 100 tonnes==.")
Q("To transmit the same power over the same line at the same power factor, if the transmission voltage is doubled, the line losses become",
  "One-fourth", "One-half", "Double", "Four times",
  "I = P/(V cos φ), so I halves. Loss = I^{2}R → ==(½)^{2} = ¼==. This is why power is transmitted at high voltage.")
Q("Neglecting losses, two generating units have incremental costs IC_{1} = 0.2P_{1} + 20 and IC_{2} = 0.3P_{2} + 15 (₹/MWh). For a total load of 200 MW, the economic loading is",
  "P_{1} = 110 MW, P_{2} = 90 MW", "P_{1} = 90 MW, P_{2} = 110 MW", "P_{1} = 100 MW, P_{2} = 100 MW", "P_{1} = 120 MW, P_{2} = 80 MW",
  "Equal incremental cost λ: P_{1} = (λ − 20)/0.2, P_{2} = (λ − 15)/0.3.\nP_{1} + P_{2} = 200 → λ = 42 ₹/MWh → ==P_{1} = 110 MW, P_{2} = 90 MW==.\nCheck: 0.2 × 110 + 20 = 42 = 0.3 × 90 + 15 ✓")
Q("For underground transmission above 66 kV, the type of cable generally used is",
  "Oil-filled or gas-pressure cable", "Belted cable", "PVC-insulated unscreened cable", "Paper-insulated belted cable without sheath",
  "Belted cables: up to 11 kV. H-type and S.L. type (screened): up to 66 kV. ==Above 66 kV: oil-filled or gas-pressure cables== (to avoid voids).")
K("Match the item with its use.\nP. Arcing horn\nQ. Grading ring\nR. Sag template\nS. Graetz bridge\n1. Protects the insulator string from flashover damage\n2. Equalises voltage across the discs of a string\n3. Locating towers on the line profile\n4. Six-pulse converter in HVDC",
  ["P–1, Q–2, R–3, S–4", "P–2, Q–1, R–3, S–4", "P–1, Q–2, R–4, S–3", "P–3, Q–2, R–1, S–4"], 0,
  "==P–1, Q–2, R–3, S–4==. The grading (guard) ring reduces the capacitance to the tower, improving string efficiency.")
Q("In a 3-core cable, the capacitance measured between two cores (the third core connected to the sheath) is 1.5 μF. The capacitance per phase (to neutral) is",
  "3 μF", "0.75 μF", "1.5 μF", "4.5 μF",
  "With C_{s} = core–sheath and C_{c} = core–core: measured C = (C_{s} + 3C_{c})/2 = C_{N}/2.\nSo C_{N} = 2 × 1.5 = ==3 μF==.")

# ============================================================ 7. Electromagnetic Fields (20)
section("Electromagnetic Fields")
Q("In a linear, isotropic dielectric with polarisation P = ε_{0}χ_{e}E, the relative permittivity is",
  "ε_{r} = 1 + χ_{e}", "ε_{r} = χ_{e}", "ε_{r} = 1 − χ_{e}", "ε_{r} = 1/χ_{e}",
  "D = ε_{0}E + P = ε_{0}(1 + χ_{e})E = ε_{0}ε_{r}E → ==ε_{r} = 1 + χ_{e}==.")
Q("A charged particle moving PARALLEL to a uniform magnetic field experiences a magnetic force that is",
  "Zero", "Maximum", "Along the direction of motion", "Equal to qvB",
  "F = q(v × B) = qvB sin θ. With θ = 0°, ==F = 0==. Maximum when v ⟂ B.")
Q("A rectangular current loop placed in a uniform magnetic field experiences",
  "A torque but zero net force", "A net force but no torque", "Neither force nor torque", "A force only along the field",
  "Forces on opposite sides are equal and opposite → ==net force zero==, but they act along different lines → a torque (motor principle), T = BIAN sin θ.")
Q("The unit of magnetic flux density, tesla, is equivalent to",
  "Wb/m^{2}", "Wb·m^{2}", "A/m", "H/m",
  "1 T = ==1 Wb/m^{2}== = 1 N/(A·m) = 1 V·s/m^{2}. (A/m is the unit of H; H/m of permeability.)")
Q("A circular coil of 100 turns and radius 10 cm carries 2 A. The flux density at its centre in air is about",
  "1.26 mT", "2.51 mT", "0.63 mT", "12.6 mT",
  "B = μ_{0}NI/(2r) = 4π × 10^{−7} × 100 × 2/(2 × 0.1) = 4π × 10^{−4} ≈ ==1.26 × 10^{−3} T==.")
Q("An air-cored solenoid is 20 cm long, has 500 turns and a cross-section of 4 cm^{2}. Its inductance is about",
  "0.628 mH", "6.28 mH", "1.26 mH", "0.314 mH",
  "L = μ_{0}N^{2}A/l = 4π × 10^{−7} × 250000 × 4 × 10^{−4}/0.2 = 4π × 10^{−7} × 500 = ==6.28 × 10^{−4} H==.")
Q("An iron toroid of mean radius 10 cm, cross-section 5 cm^{2} and μ_{r} = 1000 has a reluctance of about",
  "10^{6} AT/Wb", "10^{9} AT/Wb", "10^{3} AT/Wb", "2 × 10^{6} AT/Wb",
  "l = 2π × 0.1 = 0.628 m. S = l/(μ_{0}μ_{r}A) = 0.628/(4π × 10^{−7} × 1000 × 5 × 10^{−4}) = 0.628/(6.28 × 10^{−7}) = ==10^{6} AT/Wb==.")
Q("The magnetic field intensity due to an infinitely long straight conductor carrying current I varies with distance r as",
  "1/r", "1/r^{2}", "r", "Independent of r",
  "H = I/(2πr) → ==∝ 1/r==. (Biot–Savart for a current ELEMENT gives dH ∝ 1/R^{2}.)")
Q("Two coils have L_{1} = 4 mH, L_{2} = 9 mH and mutual inductance M = 3 mH. The coefficient of coupling is",
  "0.5", "0.33", "0.75", "1",
  "k = M/√(L_{1}L_{2}) = 3/√36 = 3/6 = ==0.5==. Air-cored coils are loosely coupled (k small); iron-cored ones are tightly coupled (k ≈ 1).")
Q("The electric field due to an infinite sheet of uniform surface charge density ρ_{s} in free space is",
  "ρ_{s}/(2ε_{0}), independent of distance", "ρ_{s}/ε_{0}, independent of distance", "ρ_{s}/(2πε_{0}r)", "ρ_{s}/(4πε_{0}r^{2})",
  "E = ==ρ_{s}/(2ε_{0}) a_{n}==, the same at every distance. (Magnetic analogue: H = ½ K × a_{n} for a current sheet.)")
Q("A charge of 5 μC placed at a point experiences a force of 2 mN. The electric field intensity at that point is",
  "400 N/C", "2.5 × 10^{−3} N/C", "10 N/C", "4000 N/C",
  "E = F/q = 2 × 10^{−3}/(5 × 10^{−6}) = ==400 N/C (V/m)==.")
Q("The absolute permittivity of a medium with relative permittivity 4 is about",
  "3.54 × 10^{−11} F/m", "8.85 × 10^{−12} F/m", "2.21 × 10^{−12} F/m", "3.54 × 10^{−12} F/m",
  "ε = ε_{r}ε_{0} = 4 × 8.854 × 10^{−12} = ==3.54 × 10^{−11} F/m==.")
Q("A parallel-plate capacitor has plate area 0.4 m^{2}, separation 0.1 m and a dielectric of ε_{r} = 2. Its capacitance is",
  "8ε_{0}", "0.08ε_{0}", "2ε_{0}", "0.5ε_{0}",
  "C = ε_{0}ε_{r}A/d = ε_{0} × 2 × 0.4/0.1 = ==8ε_{0}==.")
Q("Four equal point charges q are placed at the corners of a square. At the centre of the square,",
  "The electric field is zero but the potential is not zero", "Both field and potential are zero",
  "The field is maximum and the potential is zero", "Both field and potential are maximum",
  "Field vectors from opposite corners cancel → ==E = 0==. Potential is a scalar and adds: V = 4 × q/(4πε_{0}r) ≠ 0.")
Q("A material behaves as a good CONDUCTOR at a given frequency when",
  "σ/(ωε) >> 1", "σ/(ωε) << 1", "σ/(ωε) = 1", "σ = 0",
  "Loss tangent σ/(ωε): ==>> 1 → good conductor==, << 1 → good (low-loss) dielectric.")
Q("A point charge of 1 nC is at the origin in free space. The potential difference between points at r = 1 m and r = 3 m is",
  "6 V", "9 V", "3 V", "12 V",
  "V = Q/(4πε_{0}r) = 9 × 10^{9} × 10^{−9}/r = 9/r volt.\nV(1) − V(3) = 9 − 3 = ==6 V==.")
Q("The capacitance of an isolated conducting sphere of radius 9 cm in air is",
  "10 pF", "1 pF", "100 pF", "9 pF",
  "C = 4πε_{0}a = a/(9 × 10^{9}) = 0.09/(9 × 10^{9}) = 10^{−11} F = ==10 pF==.")
Q("The point (differential) form of Gauss's law is",
  "∇ · D = ρ_{v}", "∇ × E = 0", "∇ · B = 0", "∇ × H = J",
  "Applying the divergence theorem to ∮D · dS = Q gives ==∇ · D = ρ_{v}==. ∇ · B = 0 is Gauss's law for magnetism.")
Q("At the boundary between two perfect dielectrics with no free surface charge, the field component that is continuous is",
  "The tangential component of E", "The normal component of E", "The tangential component of D", "Both components of D",
  "Boundary conditions: ==E_{t1} = E_{t2}== and D_{n1} = D_{n2} (when ρ_{s} = 0).")
Q("A charged parallel-plate capacitor is disconnected from the battery and its plates are pulled farther apart. The voltage between the plates",
  "Increases", "Decreases", "Remains the same", "Becomes zero",
  "Isolated → Q constant. d increases → C = εA/d decreases → V = Q/C ==increases== (and so does the stored energy).")

# ============================================================ 8. Electronics (15)
section("Electronics")
Q("A logic gate has a propagation delay of 3 ns and a power dissipation of 10 mW. Its speed-power product is",
  "30 pJ", "3.3 pJ", "13 pJ", "300 pJ",
  "Speed-power product = t_{pd} × P_{D} = 3 × 10^{−9} × 10 × 10^{−3} = 3 × 10^{−11} J = ==30 pJ==.")
Q("A 10 V peak sine wave is applied to the clipper shown (silicon diode, 0.7 V). The maximum output voltage v_{o} is about",
  "3.7 V", "3 V", "10 V", "2.3 V",
  "The diode conducts when v_{i} exceeds 3 + 0.7 V, so the positive half is clipped at ==3.7 V==. The negative half passes unchanged (−10 V).\n• Shunt diode with a battery → biased clipper; clipping level = V_{battery} + V_{γ}.", fig="clipper")
K("Which of the following statements about ECL (emitter-coupled logic) are correct?\n1. It is the fastest of the common logic families.\n2. Its transistors operate in the non-saturated (active) region.\n3. It has the lowest power dissipation.\n4. It has a high noise margin.",
  ["1 and 2 only", "1, 2 and 3", "3 and 4 only", "2 and 4 only"], 0,
  "ECL is fastest because the transistors ==never saturate==. But it has high power dissipation and a low noise margin.\nCorrect: ==1 and 2==.")
Q("The minimum number of flip-flops needed for a MOD-50 counter is",
  "6", "5", "50", "7",
  "Need 2^{n} ≥ 50: 2^{5} = 32 < 50, 2^{6} = 64 ≥ 50 → ==6 flip-flops==.")
Q("Which of the following is a SEQUENTIAL circuit?",
  "Shift register", "Multiplexer", "Decoder", "Full subtractor",
  "Sequential circuits have memory (flip-flops): ==registers, counters==. MUX, decoder, adders and subtractors are combinational.")
Q("For the op-amp circuit shown, an input v_{i} = 0.3 V gives an output v_{o} of",
  "1.5 V", "1.2 V", "−1.2 V", "0.3 V",
  "Non-inverting amplifier: gain = 1 + R_{f}/R_{1} = 1 + 40/10 = 5.\nv_{o} = 5 × 0.3 = ==1.5 V== (in phase with v_{i}).\n• Inverting gain = −R_{f}/R_{1}; a voltage follower has gain 1.", fig="noninv")
Q("In a PAL (Programmable Array Logic) device,",
  "The AND array is programmable and the OR array is fixed", "The OR array is programmable and the AND array is fixed",
  "Both AND and OR arrays are programmable", "Neither array is programmable",
  "==PAL: programmable AND, fixed OR==. PLA: both programmable. PROM: fixed AND (decoder), programmable OR.")
Q("The Boolean expression A + A′B simplifies to",
  "A + B", "A", "B", "AB",
  "A + A′B = (A + A′)(A + B) = ==A + B== (distributive law). Compare the absorption law x(x + y) = x.")
Q("Crossover distortion of a class-B push-pull amplifier is eliminated by operating it in",
  "Class AB", "Class A", "Class C", "Class D",
  "A small forward bias keeps both transistors just ON at zero signal → ==class AB==, which removes the dead zone near zero crossing.")
Q("A class-B complementary push-pull amplifier works from V_{CC} = 20 V into an 8 Ω load. The maximum AC output power is",
  "25 W", "50 W", "12.5 W", "6.25 W",
  "P_{max} = V_{CC}^{2}/(2R_{L}) = 400/16 = ==25 W== (maximum efficiency 78.5 %).")
Q("The transformer utilisation factor (TUF) of a half-wave rectifier is",
  "0.287", "0.812", "0.693", "0.482",
  "Half-wave TUF = ==0.287==. Bridge rectifier: 0.812; centre-tap: 0.693.")
Q("In the circuit shown, both diodes are silicon (cut-in 0.7 V). The current I is",
  "3.6 mA", "4.3 mA", "5 mA", "1.4 mA",
  "Both diodes are forward-biased: I = (5 − 0.7 − 0.7)/1 kΩ = ==3.6 mA==.\n• Use 0.7 V for Si and 0.3 V for Ge; a reverse-biased diode in series makes I = 0.", fig="diodes2")
Q("In the photodiode circuit shown, light with a photon flux of 2 × 10^{18} photons/(m^{2}·s) falls on the reverse-biased diode of area 1 cm^{2}. With quantum efficiency 1, the photocurrent I_{ph} is",
  "32 μA", "3.2 mA", "0.32 μA", "320 μA",
  "I = q × Φ × A = 1.6 × 10^{−19} × 2 × 10^{18} × 10^{−4} = 3.2 × 10^{−5} A = ==32 μA==.\nThe photodiode is reverse-biased; the reverse (photo) current is proportional to light intensity.", fig="photodiode")
Q("For the half-wave rectifier shown (ideal diode, 20 V peak input), the DC voltage across R_{L} is about",
  "6.37 V", "12.73 V", "10 V", "14.14 V",
  "Half-wave: V_{dc} = V_{m}/π = 20/π = ==6.37 V==.\n• Full-wave: V_{dc} = 2V_{m}/π; ripple factor 1.21 (half-wave) vs 0.48 (full-wave); PIV = V_{m} (half-wave).", fig="halfwave")
Q("For the voltage-divider bias circuit shown (β large, V_{BE} = 0.7 V), the collector current I_{C} is about",
  "1.7 mA", "2.4 mA", "1.2 mA", "3.4 mA",
  "V_{B} = 12 × 10/(40 + 10) = 2.4 V → V_{E} = 2.4 − 0.7 = 1.7 V.\nI_{C} ≈ I_{E} = V_{E}/R_{E} = 1.7/1 kΩ = ==1.7 mA== (V_{CE} = 12 − 1.7 × 3 = 6.9 V).\n• Voltage-divider bias is the most stable bias: I_{C} hardly depends on β.", fig="vdb")
# ============================================================ 9. Electric Circuits (25)
section("Electric Circuits")
Q("For elements connected in PARALLEL in an AC circuit,",
  "Their admittances add directly", "Their impedances add directly", "The same current flows in each element", "The voltages across them add",
  "Parallel: same voltage, currents add, ==Y_{total} = Y_{1} + Y_{2} + …==. Impedances add only in series.")
Q("In an unbalanced 4-wire star-connected load, the neutral current is",
  "The phasor sum of the three line currents", "Always zero", "The arithmetic sum of the three line currents", "Equal to the largest line current",
  "KCL at the star point: I_{N} = I_{a} + I_{b} + I_{c} as ==phasors==. It is zero only for a balanced load.")
Q("For the π network shown, the open-circuit input impedance z_{11} is",
  "3.6 Ω", "6 Ω", "9 Ω", "2.4 Ω",
  "z_{11} = V_{1}/I_{1} with port 2 open. Looking in at port 1: 6 Ω in parallel with (3 Ω + 6 Ω).\nz_{11} = 6 ∥ 9 = 54/15 = ==3.6 Ω==. (By symmetry z_{22} = 3.6 Ω too, so the network is symmetrical.)", fig="pi_net")
Q("A load takes 6 kW and 8 kVAR (lagging). Its apparent power and power factor are",
  "10 kVA, 0.6 lagging", "14 kVA, 0.43 lagging", "10 kVA, 0.8 lagging", "2 kVA, 0.75 lagging",
  "S = √(P^{2} + Q^{2}) = √(36 + 64) = ==10 kVA==. p.f. = P/S = 0.6 lagging.")
Q("The condition for reciprocity in terms of h-parameters is",
  "h_{12} = −h_{21}", "h_{12} = h_{21}", "h_{11} = h_{22}", "h_{11}h_{22} − h_{12}h_{21} = 1",
  "Reciprocity: z_{12} = z_{21}, y_{12} = y_{21}, AD − BC = 1, ==h_{12} = −h_{21}==. Δh = 1 is the symmetry condition in h-parameters.")
Q("An inductor of 0.1 H has a reactance of 50 Ω at a frequency of about",
  "79.6 Hz", "50 Hz", "159 Hz", "31.8 Hz",
  "X_{L} = 2πfL → f = 50/(2π × 0.1) = 50/0.628 = ==79.6 Hz==.")
Q("In a balanced delta-connected load, each line current",
  "Is √3 times the phase current and lags it by 30°", "Equals the phase current and is in phase with it",
  "Is √3 times the phase current and leads it by 30°", "Is 1/√3 of the phase current",
  "Delta: I_{L} = √3 I_{ph}, ==lagging the phase current by 30°== (positive sequence). Star: V_{L} = √3 V_{ph}, leading by 30°.")
Q("A three-phase star–delta transformer has its star side at 11 kV (line) and a turns ratio of 25 : 1 per phase. The secondary (delta) line voltage is about",
  "254 V", "440 V", "147 V", "762 V",
  "Primary phase voltage = 11000/√3 = 6351 V. Secondary phase = 6351/25 = 254 V. In delta, line = phase → ==254 V==.")
Q("A two-port network is symmetrical in terms of Y-parameters if",
  "y_{11} = y_{22}", "y_{12} = y_{21}", "y_{12} = −y_{21}", "y_{11}y_{22} = 1",
  "Symmetry: ==y_{11} = y_{22}== (z_{11} = z_{22}, A = D). y_{12} = y_{21} is reciprocity.")
Q("A circuit has an impedance Z = 6 − j8 Ω. Its power factor is",
  "0.6 leading", "0.6 lagging", "0.8 leading", "0.8 lagging",
  "|Z| = √(36 + 64) = 10 Ω. cos φ = R/|Z| = 0.6. The negative reactance is capacitive → ==0.6 leading==.")
Q("For any 3-phase, 3-wire star-connected load (balanced or unbalanced),",
  "I_{a} + I_{b} + I_{c} = 0", "V_{an} = V_{bn} = V_{cn} always", "The neutral current is maximum", "The line voltages are always unequal",
  "With no neutral wire, KCL at the star point forces the phasor sum of line currents to be ==zero==.")
Q("The switch in the circuit shown closes at t = 0 (no initial current). The time constant and the current at t = τ are",
  "0.5 s and 1.26 A", "2 s and 1.26 A", "0.5 s and 2 A", "0.5 s and 0.74 A",
  "τ = L/R = 3/6 = 0.5 s; final current = 12/6 = 2 A.\ni(τ) = 2(1 − e^{−1}) = 2 × 0.632 = ==1.26 A==.\n• In one time constant a rising response reaches 63.2 % of its final value; a decaying one falls to 36.8 %.", fig="rl6")
Q("Which of the following signals is NOT periodic?",
  "sin 2t + sin πt", "sin 2t + cos 3t", "cos 4t + sin 6t", "e^{j5t}",
  "A sum is periodic only if the ratio of the frequencies is rational. 2 : π is ==irrational → not periodic==. The others have rational ratios.")
Q("In the circuit shown, the current I_{12} through the 12 Ω resistor is",
  "1.33 A", "2.67 A", "4 A", "2.33 A",
  "6 ∥ 12 = 4 Ω → R_{eq} = 3 + 4 = 7 Ω; I = 28/7 = 4 A.\nCurrent divider: I_{12} = 4 × 6/(6 + 12) = ==1.33 A== (the 6 Ω takes 2.67 A).\n• Current divider: the current in one branch = I × (other resistance)/(sum of both).", fig="sp28")
Q("The Thevenin equivalent of a network consists of",
  "A voltage source in series with a resistance", "A current source in parallel with a resistance", "A voltage source in parallel with a resistance", "A current source in series with a resistance",
  "Thevenin: ==V_{th} in series with R_{th}==. Norton: I_{N} in parallel with R_{N} (= R_{th}).")
Q("For the network shown, the open-circuit voltage V_{oc} and the short-circuit current I_{sc} at terminals a–b are",
  "12 V and 3 A", "12 V and 6 A", "24 V and 3 A", "12 V and 2 A",
  "Open circuit: no current in 2 Ω, so V_{oc} = 24 × 4/(4 + 4) = ==12 V==.\nR_{th} = (4 ∥ 4) + 2 = 4 Ω → I_{sc} = V_{oc}/R_{th} = 12/4 = ==3 A==.\n• Norton: I_{N} = I_{sc}, R_{N} = R_{th} = V_{oc}/I_{sc}.", fig="voc_isc")
Q("In the circuit shown (initially uncharged capacitors), the steady voltage across the 6 μF capacitor is",
  "40 V", "80 V", "60 V", "30 V",
  "6 μF ∥ 2 μF = 8 μF, in series with 4 μF.\nIn series the charge is the same, so voltage divides inversely as C: V_{8μF} = 120 × 4/(4 + 8) = ==40 V== (the 4 μF has 80 V).\nThe 6 μF is part of the 8 μF combination, so it also has 40 V.\n• Series capacitors: the smaller capacitor takes the larger voltage.", fig="caps3")
Q("In the circuit shown, the current through the 4.7 kΩ resistor and the current drawn from the 12 V battery are respectively",
  "0 and 4 mA", "1.2 mA and 4 mA", "0 and 2 mA", "2.55 mA and 6.55 mA",
  "All four arms are 3 kΩ, so the bridge is balanced (3/3 = 3/3): both ends of the 4.7 kΩ are at the same potential → ==no current in it==.\nRemove it: (3 + 3) ∥ (3 + 3) = 3 kΩ → I = 12/3k = ==4 mA==.", fig="bridge")
Q("For the circuit shown (capacitor initially uncharged), the time constant and the final capacitor voltage are",
  "0.06 s and 18 V", "0.32 s and 24 V", "0.08 s and 18 V", "0.24 s and 6 V",
  "Thevenin across C: V_{th} = 24 × 60/(20 + 60) = 18 V; R_{th} = 20 ∥ 60 = 15 Ω.\nτ = R_{th}C = 15 × 0.004 = ==0.06 s==; final v_{C} = V_{th} = ==18 V== (reached after about 5τ = 0.3 s).", fig="rc_net")
Q("The superposition theorem CANNOT be used directly to calculate",
  "Power", "Current", "Voltage", "Currents due to AC sources of the same frequency",
  "Power ∝ I^{2} is non-linear, so ==powers do not superpose==. Find the total current by superposition first, then compute power.")
Q("A 400 Ω resistor is rated 1 W. The maximum voltage that can be applied across it is",
  "20 V", "400 V", "0.05 V", "2.5 V",
  "V_{max} = √(PR) = √(1 × 400) = ==20 V== (maximum current 50 mA).")
Q("An element whose V–I characteristic is the same for both directions of current is called",
  "Bilateral", "Unilateral", "Non-linear", "Active",
  "==Bilateral==: R, L, C. Unilateral: diode, transistor (behaviour depends on direction).")
Q("A 3-wire star load that is UNBALANCED is supplied from balanced line voltages. Then",
  "The load star point shifts from the supply neutral (neutral shift)", "All phase voltages of the load remain equal",
  "The line currents add to a non-zero value", "The line voltages become unbalanced",
  "The unequal impedances make the load star point float away from the supply neutral → ==neutral shift==, giving unequal load phase voltages. KCL still gives I_{a} + I_{b} + I_{c} = 0.")
Q("In the circuit shown, the voltage V_{ab} is",
  "+5 V", "−5 V", "+11 V", "−11 V",
  "All 2 A of the source flows down through the 4 Ω, so V_{a} = 2 × 4 = 8 V. V_{b} = +3 V (positive terminal at b).\nV_{ab} = V_{a} − V_{b} = 8 − 3 = ==+5 V==.\n(The 2 A source can flow only through the 4 Ω; terminals a and b are open.)", fig="vab")
Q("In a purely capacitive circuit, the voltage –––––– the current by 90°.",
  "Lags", "Leads", "Is in phase with", "Is opposite to",
  "Capacitor: current leads voltage → ==voltage lags current== by 90°. Memory aid: CIVIL — in C, I before V; V before I in L.")

# ============================================================ 10. Measurements & Instrumentation (16)
section("Measurements & Instrumentation")
Q("A pitot tube in water (density 1000 kg/m^{3}) shows a differential pressure of 20 kN/m^{2}. The velocity of flow is about",
  "6.32 m/s", "4.47 m/s", "40 m/s", "20 m/s",
  "v = √(2Δp/ρ) = √(2 × 20000/1000) = √40 = ==6.32 m/s==.")
Q("In a series-type ohmmeter, half-scale deflection occurs when the unknown resistance equals",
  "The internal (half-scale) resistance of the ohmmeter circuit", "Zero", "Infinity", "Twice the internal resistance",
  "At R_{x} = R_{h} the current is half of full scale. So the ==half-scale mark gives the internal resistance==. Full-scale = 0 Ω, zero deflection = ∞.")
Q("A pulse train has a pulse width of 2 μs and a period of 10 μs. Its duty cycle is",
  "20 %", "50 %", "80 %", "5 %",
  "Duty cycle = t_{on}/T = 2/10 = ==20 %==. A square wave has a duty cycle of 50 %.")
Q("LCD displays consume very little power because they",
  "Do not generate light; they only control ambient light or a backlight", "Use high-current LEDs", "Work only on DC", "Use a filament",
  "Liquid crystal (nematic) cells only ==modulate light== by twisting polarisation, needing microwatts of power.")
Q("Compared with LED displays, LCDs have",
  "Slower response (turn-off time of tens of milliseconds)", "Faster response (nanoseconds)", "Higher power consumption", "Better visibility in the dark without backlight",
  "LCD turn-on/off times are about ==10–100 ms==; LEDs switch in nanoseconds but take more power.")
Q("The instrument that directly measures the RMS value of a high AC voltage is the",
  "Electrostatic voltmeter", "Sphere gap", "Peak voltmeter", "Spark gap",
  "Electrostatic force ∝ V^{2} → ==electrostatic voltmeter reads rms==. Sphere gaps and peak voltmeters measure the peak value.")
Q("A sine wave is displayed on a CRO as shown, with Time/div = 0.5 ms and Volts/div = 2 V. Its frequency and peak-to-peak voltage are",
  "500 Hz and 12 V", "500 Hz and 6 V", "250 Hz and 12 V", "2 kHz and 12 V",
  "One cycle = 4 divisions → T = 4 × 0.5 ms = 2 ms → f = ==500 Hz==.\nPeak-to-peak = 6 divisions → 6 × 2 = ==12 V== (peak 6 V, rms 4.24 V).\n• CRO shows amplitude vs time; a spectrum analyser shows amplitude vs frequency.", fig="cro")
Q("Damping in a PMMC (D'Arsonval) instrument is provided by",
  "Eddy currents in the aluminium former", "Air friction vanes", "Fluid friction", "Gravity",
  "The moving coil is wound on an ==aluminium former==; eddy currents induced in it give electromagnetic damping.")
Q("In an electrodynamometer power-factor meter,",
  "There is no controlling spring; the pointer settles where the two deflecting torques balance, at θ = φ", "A spring gives the controlling torque",
  "The deflection is proportional to current", "The deflection is 30° + φ",
  "Two crossed moving coils give opposing torques; the pointer rests at ==θ = φ==, so no controlling torque (spring) is needed.")
Q("A voltmeter reads 48 V when the true value is 50 V. The relative (percentage) error is",
  "−4 %", "+4 %", "−4.17 %", "−2 %",
  "Relative error = (A_{m} − A_{t})/A_{t} = (48 − 50)/50 = ==−4 %==. Absolute (static) error = −2 V.")
Q("A signal-to-noise power ratio of 1000 expressed in decibels is",
  "30 dB", "60 dB", "3 dB", "1000 dB",
  "SNR(dB) = 10 log_{10}(1000) = ==30 dB==. (For a voltage ratio of 1000 it would be 60 dB.)")
Q("The secondary of a current transformer must never be open-circuited while the primary carries current because",
  "A very high voltage is induced and the core saturates", "The primary current becomes zero", "The CT ratio becomes exactly 1", "The burden becomes infinite and the meter reads zero safely",
  "With no secondary ampere-turns to oppose it, the full primary MMF magnetises the core → ==dangerously high secondary voltage==, overheating and residual magnetism.")
Q("The Schering bridge is used to measure",
  "Capacitance and the dielectric loss angle (tan δ)", "Frequency", "Low resistance", "Self-inductance with a standard inductor",
  "==Schering → capacitance and tan δ== of insulation (HV). Wien → frequency. Maxwell/Anderson → inductance. Kelvin double → low resistance.")
Q("The Wheatstone bridge shown is balanced (galvanometer reads zero). The unknown resistance R is",
  "60 Ω", "240 Ω", "250 Ω", "30 Ω",
  "At balance the ratio of arms on each side is equal: P/R = Q/S → R = P × S/Q = 500 × 120/1000 = ==60 Ω==.\n• Wheatstone bridge suits medium resistances (1 Ω to 100 kΩ); Kelvin double bridge for low (< 1 Ω); megger/loss-of-charge for high.", fig="wheat")
Q("A voltmeter reads 101 V when the true value is 100 V. The static correction is",
  "−1 V", "+1 V", "+1 %", "−1 %",
  "Static error δA = A_{m} − A_{t} = +1 V. Static correction δC = A_{t} − A_{m} = ==−1 V== (the correction is the negative of the error).")
Q("The closeness of repeated readings of the same quantity to each other is called",
  "Precision", "Accuracy", "Sensitivity", "Resolution",
  "==Precision → repeatability==. Accuracy → closeness to the true value. A meter can be precise but not accurate.")

# ============================================================ 11. Electrical Machines (25)
section("Electrical Machines")
Q("A 4-pole, 50 Hz induction motor has rotor resistance 0.04 Ω and standstill rotor reactance 0.2 Ω per phase. The speed at maximum torque is",
  "1200 rpm", "1440 rpm", "1500 rpm", "300 rpm",
  "s_{max T} = R_{2}/X_{2} = 0.04/0.2 = 0.2. N_{s} = 1500 rpm → N = 1500(1 − 0.2) = ==1200 rpm==.\n(Maximum torque at starting needs R_{2} = X_{2}.)")
Q("The no-load test of an induction motor gives",
  "Core loss plus friction and windage loss, and the magnetising branch parameters", "Full-load copper loss", "Rotor resistance only", "Starting torque",
  "No-load test → ==fixed losses (core + mechanical)== and R_{0}, X_{0}. Blocked-rotor test → copper loss and equivalent R, X; its I–V graph is a straight line.")
Q("The inverted V-curves of a synchronous motor show the relation between",
  "Power factor and field current", "Armature current and field current", "Armature current and supply voltage", "Back emf and speed",
  "V-curves: armature current vs field current (minimum at unity p.f.). ==Inverted V-curves: p.f. vs field current== (maximum unity p.f.).")
Q("A 6-pole induction motor on 50 Hz runs at 960 rpm. The frequency of the rotor emf is",
  "2 Hz", "48 Hz", "4 Hz", "50 Hz",
  "N_{s} = 120 × 50/6 = 1000 rpm. s = 40/1000 = 0.04. f_{r} = sf = 0.04 × 50 = ==2 Hz==.")
Q("The synchronous speed of a linear induction motor depends on",
  "Pole pitch and supply frequency only, not on the number of poles", "Number of poles only", "Rotor resistance only", "Supply voltage only",
  "v_{s} = ==2τf== (τ = pole pitch). The number of poles does not appear.")
Q("A train driven by a linear induction motor runs at 144 km/h with a stator frequency of 50 Hz (negligible slip). The pole pitch is",
  "400 mm", "800 mm", "200 mm", "1440 mm",
  "v = 144/3.6 = 40 m/s. v = 2τf → τ = 40/(2 × 50) = 0.4 m = ==400 mm==.")
Q("A synchronous motor is NOT self-starting because",
  "The average torque on the stationary rotor is zero", "It has no field winding", "Its stator field is stationary", "Its efficiency is low",
  "The rotating field sweeps past the rotor poles so fast that the torque reverses every half cycle → ==average torque zero==. Damper windings give induction-motor starting and suppress hunting.")
Q("A Y–Δ connected three-phase transformer is commonly used",
  "As a step-down transformer at the receiving-end substation", "As a step-up transformer at generating stations", "For 3-phase 4-wire distribution to consumers", "Only for instrument purposes",
  "Y–Δ: ==step-down at the receiving end==. Δ–Y: step-up at generating stations and for 3-phase 4-wire distribution (star secondary gives the neutral).")
Q("In the stroboscopic method on a 4-pole, 50 Hz induction motor, the marks on the shaft appear to rotate backwards at 30 rpm. The slip is",
  "2 %", "30 %", "3 %", "0.6 %",
  "Apparent backward speed = slip speed = 30 rpm. N_{s} = 1500 rpm → s = 30/1500 = ==2 %==.")
Q("Two alternators in parallel supply: 400 kW lighting load, 800 kW at 0.8 p.f. lag, 600 kW at 0.9 p.f. lag and 200 kW at 0.8 p.f. lead. One machine supplies 1200 kW at 0.8 lag. The kW output of the other machine is",
  "800 kW", "1200 kW", "2000 kW", "1000 kW",
  "Total kW = 400 + 800 + 600 + 200 = 2000 kW.\nOther machine = 2000 − 1200 = ==800 kW==. (kW add arithmetically; p.f. affects only kVAR.)")
Q("An 8-pole alternator running at 750 rpm supplies a 6-pole induction motor. If the full-load slip is 4 %, the motor speed is",
  "960 rpm", "1000 rpm", "720 rpm", "1500 rpm",
  "f = PN/120 = 8 × 750/120 = 50 Hz. Motor N_{s} = 120 × 50/6 = 1000 rpm.\nN = 1000(1 − 0.04) = ==960 rpm==.")
Q("Which of the following is NOT a condition for paralleling an alternator with live bus-bars?",
  "Equal kVA ratings", "Equal terminal voltage", "Equal frequency", "Same phase sequence",
  "Conditions: equal voltage, equal frequency, same phase sequence, in phase at the instant of closing. ==kVA ratings need not be equal.==\n(A stationary alternator connected to live bus-bars is effectively short-circuited.)")
Q("An induction motor is called a singly excited machine because",
  "Only the stator is connected to a supply; the rotor current is induced", "It has only one stator winding", "It runs at a single speed", "It has a single air gap",
  "Only the stator is supplied; the ==rotor current is induced== by transformer action. A synchronous machine is doubly excited (AC stator + DC rotor).")
Q("A 4-pole, lap-wound DC generator has 600 armature conductors, a flux of 0.02 Wb per pole and runs at 1000 rpm. The generated emf is",
  "200 V", "400 V", "100 V", "800 V",
  "E = PφZN/(60A). Lap → A = P = 4.\nE = 4 × 0.02 × 600 × 1000/(60 × 4) = ==200 V==. (Wave-wound, A = 2, would give 400 V.)")
Q("A 220 V DC motor has an armature resistance of 0.5 Ω and takes an armature current of 20 A. The back emf is",
  "210 V", "230 V", "220 V", "200 V",
  "E_{b} = V − I_{a}R_{a} = 220 − 20 × 0.5 = ==210 V==. Back emf opposes the applied voltage.")
Q("The open-circuit test of a transformer is used to find its",
  "Iron (core) loss", "Full-load copper loss", "Equivalent resistance", "Copper loss at any load",
  "OC test (rated voltage, LV side) → ==core loss== and R_{0}, X_{0}. SC test (rated current, HV side) → full-load copper loss and equivalent impedance.")
Q("A transformer has full-load copper loss of 1200 W and iron loss of 500 W. At three-fourth load, the copper loss and iron loss are respectively",
  "675 W and 500 W", "900 W and 375 W", "675 W and 281 W", "900 W and 500 W",
  "Copper loss ∝ (load)^{2}: 1200 × (3/4)^{2} = ==675 W==. Iron loss is constant: ==500 W==.")
Q("For satisfactory parallel operation of DC compound generators, an equaliser bar is used to",
  "Connect the series fields in parallel so the load is shared properly", "Equalise the speeds of the prime movers", "Connect the shunt fields in series", "Reduce armature reaction",
  "The ==equaliser bar connects the armature ends of the series fields==, so a generator that picks up more load does not take over the whole load (prevents instability).")
Q("A 200 V DC motor has an armature resistance of 0.5 Ω. The maximum mechanical power it can develop is",
  "20 kW", "40 kW", "80 kW", "10 kW",
  "Maximum power when E_{b} = V/2 → I_{a} = (V/2)/R_{a}.\nP_{max} = V^{2}/(4R_{a}) = 40000/2 = ==20 kW== (efficiency only 50 %, so not used in practice).")
Q("Sumpner's (back-to-back) test on transformers requires",
  "Two identical transformers", "One transformer and a DC generator", "Only one transformer on open circuit", "Three transformers in delta",
  "==Two identical transformers== are connected back-to-back so they run at full load while the supply provides only the losses → heat-run (temperature-rise) test.")
Q("Distribution transformers are designed to have maximum efficiency at",
  "Less than full load", "Exactly full load", "125 % load", "No load only",
  "They are energised 24 h (iron loss always present) but usually run lightly loaded, so iron loss is kept low and ==maximum efficiency occurs below full load== — this gives a high all-day efficiency.")
Q("In an over-compounded DC generator, the full-load terminal voltage is",
  "Greater than the no-load voltage", "Equal to the no-load voltage", "Less than the no-load voltage", "Zero",
  "Over-compound: series field more than makes up the drops → ==V_{FL} > V_{NL}== (used to compensate feeder drop). Level (flat) compound: V_{FL} = V_{NL}.")
Q("A single-phase transformer has 200 primary turns and 800 secondary turns. With 230 V on the primary, the secondary emf on no load is",
  "920 V", "57.5 V", "1150 V", "460 V",
  "E_{2} = E_{1} × N_{2}/N_{1} = 230 × 800/200 = ==920 V==.")
Q("An autotransformer has a ratio 400/320 V. Compared with a two-winding transformer of the same output, the saving in copper is",
  "80 %", "20 %", "50 %", "64 %",
  "K = 320/400 = 0.8. Copper in auto/copper in two-winding = 1 − K = 0.2. Saving = K = ==80 %==.\nAutotransformers also give higher efficiency and higher kVA rating for the same size.")
Q("In a DC machine, if the thickness of the core laminations is reduced to one-third, the eddy current loss becomes",
  "One-ninth", "One-third", "Nine times", "Unchanged",
  "Eddy current loss ∝ t^{2} (P_{e} = K_{e}B_{m}^{2}f^{2}t^{2}). (1/3)^{2} = ==1/9==.")

# ============================================================ build
def rich(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'([_^])\{([^}]*)\}', lambda m: ('<sub>%s</sub>' if m.group(1) == '_' else '<sup>%s</sup>') % m.group(2), s)
    s = re.sub(r'==(.+?)==', r'<mark class="key">\1</mark>', s)
    s = re.sub(r'(^|\n)Tip: ([^\n]*)', r'\1<span class="tip">💡 Tip: \2</span>', s)
    return s.replace("\n", "<br>")

def expl(e):
    body = [l for l in e.split("\n") if not l.startswith("• ")]
    pts = [l[2:] for l in e.split("\n") if l.startswith("• ")]
    out = rich("\n".join(body))
    if pts:
        out += '<div class="pts"><b>📌 Quick recap</b><ul>' + "".join("<li>%s</li>" % rich(p) for p in pts) + "</ul></div>"
    return out

import os, importlib.util
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figs02", os.path.join(_here, "figs-full-mock-02.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
from mockfig import render
FIG = render(_m.figs(), _here, os.path.join(_here, ".figcache"))
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 55
rng = random.Random(seed)
sections, answers, total = [], Counter(), 0
for name, items in SECTIONS:
    qs = []
    for kind, q, opts, a, e, fig in items:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        assert "==" in e, ("no highlight", q)
        if True:  # every option list here is self-contained, so all are shuffled
            order = [0, 1, 2, 3]; rng.shuffle(order)
            opts = [opts[i] for i in order]; a = order.index(0)
        answers["ABCD"[a]] += 1
        qs.append({"type": "mcq", "marks": 1.5, "text": rich(q), "options": [rich(o) for o in opts],
                   "answer": a, "explanation": expl(e)})
        if fig: qs[-1]["figures"] = [FIG[fig]]
    total += len(qs)
    sections.append({"name": name, "questions": qs})
    print(f"{name:34s} {len(qs)}")
print("total", total, "answers", dict(sorted(answers.items())))
assert total == 200

test = {
  "id": "tnpsc-ae-full-mock-02", "exam": "TNPSC AE",
  "title": "Full Mock Test 2",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "A complete 200-question practice paper covering all 11 subjects of the TNPSC AE (Electrical) syllabus — 300 marks, 3 hours.",
    "Don't worry about your score on the first attempt — every mistake you understand here is one you will never make in the exam hall.",
    "All questions carry equal marks (1½ each). There is no negative marking, so attempt every question you can.",
    "Each question has options (A) to (D) and (E) Answer not known. Choose (E) only if you really cannot work it out.",
    "Use the section tabs or the question palette to move between subjects. The timer keeps running even if you close the page.",
    "After you submit, every solution is explained step by step with a Quick recap of related points — reading them is like revising the whole syllabus once more."
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Full Mock Test 2 – modelled on the 2026 Code 400 paper pattern (modified, not copied).\n"
       "// Generated by tools/gen-tnpsc-ae-full-mock-02.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-full-mock-02\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
