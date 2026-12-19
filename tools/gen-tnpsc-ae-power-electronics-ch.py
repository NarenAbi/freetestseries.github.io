# Generates the four Power Electronics & Drives chapter-wise tests (Level 1):
#   data/tnpsc-ae-power-electronics-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit VIII — Power Electronics and Drives.
# New questions in the exam's style (figure-based numericals + short theory), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-power-electronics-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))



# ============================================================ Chapter 1
chapter(1, "Power Semiconductor Devices",
        "Ideal and practical switch, power diode, DIAC, SCR, TRIAC, GTO, power BJT, MOSFET and IGBT — static characteristics, "
        "turn-on and turn-off, ratings, series and parallel operation, gate circuits, protection and commutation")

Q("In the circuit shown, the thyristor is fired at t = 0. The minimum width of the gate pulse needed to turn it on reliably is about",
  "125 μs", "25 μs", "250 μs", "2.5 ms",
  "i(t) = (V/R)(1 − e^{−Rt/L}) = 10(1 − e^{−40t}).\n"
  "Set i = I_{L} = 0.05 A: e^{−40t} = 0.995 → t = 0.005013/40 = ==125 μs==.\n"
  "Tip: With an RL load, the current must rise to the latching value before the gate pulse is removed.\n"
  "• Gate pulse width ≥ time for anode current to reach I_{L}\n• Time constant τ = L/R", fig="p_latch")

Q("Two thyristors are connected in series with static voltage-sharing resistors as shown. The maximum value of R is",
  "25 kΩ", "20 kΩ", "50 kΩ", "12.5 kΩ",
  "For two devices: R = (2V_{BM} − V_{s}) / ΔI_{b} = (1600 − 1500) / 0.004 = ==25 kΩ==.\n"
  "A larger R would let the device with lower leakage exceed 800 V.\n"
  "• Static sharing: R = (nV_{BM} − V_{s}) / [(n − 1)ΔI_{b}]\n• Dynamic sharing uses an RC across each device", fig="p_series")

Q("A power MOSFET carries the periodic drain current shown. Its average conduction loss is",
  "9 W", "22.5 W", "13.5 W", "4.5 W",
  "Duty ratio D = 20/50 = 0.4. P = I^{2} R_{DS(on)} D = 15^{2} × 0.1 × 0.4 = ==9 W==.\n"
  "• Conduction loss = I_{on}^{2} R_{DS(on)} × D\n• MOSFET has no fixed knee voltage — it behaves as a resistor when ON", fig="p_mosw")

Q("The reverse-recovery current of a power diode is shown. Assuming a triangular shape, the stored (recovered) charge Q_{rr} is",
  "37.5 μC", "75 μC", "12 μC", "18.75 μC",
  "Q_{rr} = ½ I_{RM} t_{rr} = ½ × 30 × 2.5 × 10^{−6} = ==37.5 μC==.\n"
  "• Q_{rr} = area of the reverse current\n• Larger di/dt → larger I_{RM}", fig="p_rr")

Q("In the circuit shown, the thyristor is off and switch S is closed at t = 0 (capacitor initially uncharged). The initial rate of rise of voltage across the thyristor is",
  "110 V/μs", "22 V/μs", "44 V/μs", "1100 V/μs",
  "At t = 0⁺, C_{s} is a short and i rises at V/L = 220/10 μH = 22 A/μs.\n"
  "Voltage across T = R_{s} i → dv/dt = R_{s} V/L = 5 × 22 = ==110 V/μs==.\n"
  "• Snubber dv/dt ≈ R_{s}V/L\n• Series L limits di/dt, snubber RC limits dv/dt", fig="p_snub")

Q("The capacitance of the reverse-biased junction J₂ of a thyristor is 40 pF. If a charging current of 12 mA can turn it on, the critical dv/dt is",
  "300 V/μs", "480 V/μs", "30 V/μs", "3 V/μs",
  "i = C dv/dt → dv/dt = 12 × 10^{−3} / 40 × 10^{−12} = 3 × 10^{8} V/s = ==300 V/μs==.\n"
  "• dv/dt turn-on: i = C_{j2} dv/dt\n• Protection: RC snubber")

Q("A thyristor is switched onto a 240 V DC source through a series inductance of 8 μH. The rate of rise of anode current at turn-on is",
  "30 A/μs", "1.92 A/μs", "300 A/μs", "3 A/μs",
  "di/dt = V/L = 240 / 8 × 10^{−6} = 30 × 10^{6} A/s = ==30 A/μs==.\n"
  "• Series L limits di/dt\n• Too high di/dt → local hot spots near the gate")

Q("A string must block 6 kV using thyristors rated 1200 V each, with a derating factor of 20 %. The number of thyristors needed in series is",
  "7", "5", "6", "8",
  "String efficiency 0.8 → n = 6000 / (1200 × 0.8) = 6.25 → round up to ==7==.\n"
  "• Derating factor = 1 − string efficiency\n• Always round the device count up")

Q("A GTO carrying an anode current of 400 A is turned off by a negative gate current of 80 A. Its turn-off gain is",
  "5", "0.2", "320", "4",
  "Turn-off gain β_{off} = I_{A} / |I_{G(off)}| = 400 / 80 = ==5==.\n"
  "• GTO turn-off gain is low (3 to 5)\n• Needs a large negative gate current")

Q("The maximum average gate power of a thyristor is 0.5 W. If the gate is fired with pulses of duty ratio 0.25, the maximum permissible gate power during the pulse is",
  "2 W", "0.125 W", "0.5 W", "4 W",
  "P_{gm} × duty = P_{gav} → P_{gm} = 0.5 / 0.25 = ==2 W==.\n"
  "• Pulse firing allows a larger peak gate power\n• Pulse firing also reduces gate dissipation")

Q("A power MOSFET switches 10 A at 300 V at 25 kHz. Its turn-on and turn-off times are 100 ns and 200 ns. With linear transitions, the switching loss is about",
  "11.25 W", "22.5 W", "7.5 W", "75 W",
  "P_{sw} = ½ V I (t_{on} + t_{off}) f = ½ × 300 × 10 × 300 × 10^{−9} × 25 × 10^{3} = ==11.25 W==.\n"
  "Tip: Switching loss rises in direct proportion to frequency.\n"
  "• P_{sw} ∝ f\n• Faster devices → higher usable frequency")

Q("A thyristor dissipates 30 W. The thermal resistances are 0.8 °C/W (junction–case), 0.2 °C/W (case–sink) and 1.5 °C/W (sink–ambient). For an ambient of 40 °C the junction temperature is",
  "115 °C", "85 °C", "100 °C", "130 °C",
  "Total θ = 0.8 + 0.2 + 1.5 = 2.5 °C/W.\n"
  "T_{j} = T_{a} + Pθ = 40 + 30 × 2.5 = ==115 °C==.\n"
  "• Thermal 'Ohm's law': ΔT = P × θ\n• Thermal resistances in series add")

Q("In the two-transistor model of an SCR, α₁ = 0.45, α₂ = 0.5, the total leakage current is 0.6 mA and the gate current is 10 mA. The anode current is",
  "112 mA", "56 mA", "11.2 mA", "5.6 mA",
  "I_{A} = (α₂I_{G} + I_{CBO1} + I_{CBO2}) / [1 − (α₁ + α₂)] = (5 + 0.6) mA / 0.05 = ==112 mA==.\n"
  "Tip: As α₁ + α₂ → 1 the denominator → 0 and the SCR latches on.\n"
  "• Regenerative action: α₁ + α₂ ≥ 1")

Q("A thyristor has a one-cycle surge current rating of 1000 A on a 50 Hz supply. Its surge rating for a fault lasting 5 ms is about",
  "1414 A", "707 A", "2000 A", "500 A",
  "I_{sub}^{2} t = I^{2} T: I_{sub} = I √(T/t) = 1000 × √(10/5) = ==1414 A== (T = one half-cycle = 10 ms).\n"
  "• Sub-cycle surge rating from equal I²t\n• Fuse I²t must be less than device I²t")

Q("An ideal power switch has",
  "zero on-state drop, zero off-state leakage, zero switching time and negligible control power",
  "a small on-state resistance and a large turn-off time", "infinite on-state current and finite off-state resistance",
  "high control power but zero switching loss",
  "An ideal switch: ==no voltage drop when ON, no leakage when OFF, instant switching and no drive power==.\n"
  "Practical devices fall short on each point, giving conduction and switching losses.\n"
  "• Losses = conduction + switching + drive\n• Practical choice depends on V, I and frequency")

Q("The tail current seen during the turn-off of an IGBT is caused by",
  "recombination of minority carriers stored in the n⁻ drift region", "the gate–emitter capacitance discharging",
  "the body diode of the MOSFET section", "secondary breakdown",
  "After the MOS channel closes, the ==stored minority carriers in the drift region== must recombine, giving a slowly decaying tail.\n"
  "• Tail current → extra turn-off loss\n• Limits IGBT frequency below that of a MOSFET")

Q("Fast-recovery diodes are preferred over general-purpose diodes mainly in",
  "choppers and inverters operating at high frequency", "50 Hz line-frequency rectifiers", "battery chargers at 50 Hz", "low-voltage signal circuits",
  "Their small t_{rr} (a few hundred ns) reduces recovery loss, so they suit ==high-frequency choppers and inverters== (e.g. as freewheeling diodes).\n"
  "• General purpose: t_{rr} ≈ 25 μs\n• Fast recovery: t_{rr} < 5 μs\n• Schottky: negligible t_{rr}")

Q("The V–I characteristic of a DIAC is",
  "symmetrical in both directions, with a negative-resistance region after breakover",
  "like a diode, conducting only in one direction", "linear in both directions", "like an SCR, with a gate-controlled breakover",
  "A DIAC breaks over at about ±30 V in ==either direction==, after which the voltage falls (negative resistance).\n"
  "• No gate terminal\n• Gives a sharp pulse to trigger a TRIAC")

Q("TRIACs are used mainly at power frequency (50 Hz) and not in high-frequency converters because they have",
  "a low re-applied (commutating) dv/dt rating", "very high gate current needs", "no reverse blocking ability", "a large forward voltage drop",
  "When current reverses, a TRIAC can falsely re-trigger if the voltage rises fast — its ==commutating dv/dt rating is low==.\n"
  "• TRIAC: lamp dimmers, fan regulators, heaters\n• Two anti-parallel SCRs for high power")

Q("A light-activated SCR (LASCR) is turned on by",
  "light falling on the silicon near junction J₂", "a positive gate voltage only", "a reverse anode voltage", "a magnetic field",
  "Photons create electron–hole pairs near J₂, ==triggering it by light==; this gives complete electrical isolation.\n"
  "• Used in HVDC valves and static VAR systems\n• Isolation between gate drive and high voltage")

Q("The turn-off time t_{q} of a thyristor is the sum of",
  "reverse recovery time and gate recovery time", "delay time and rise time", "rise time and spread time", "gate recovery time and spread time",
  "t_{q} = t_{rr} + t_{gr}: charges are swept out (reverse recovery), then trapped charges in J₂ recombine (==gate recovery==).\n"
  "• Turn-on time = delay + rise (+ spread)\n• Circuit turn-off time must exceed t_{q}")

Q("A power MOSFET has an intrinsic body diode, which",
  "conducts reverse current and can act as a freewheeling diode", "blocks reverse voltage completely",
  "increases its on-state resistance", "is used to turn the device off",
  "The parasitic p–n junction between body and drain forms an ==anti-parallel diode== that conducts when drain–source voltage reverses.\n"
  "• Useful in bridges and inverters\n• Its slow recovery may need an external fast diode")

Q("Secondary breakdown in a power BJT is caused by",
  "local hot spots from current crowding at high voltage and current", "excessive base current only",
  "avalanche of the base–emitter junction", "low collector voltage",
  "At high V_{CE} and I_{C}, current concentrates in small areas — ==local thermal runaway== destroys the device even within ratings.\n"
  "• Avoid by staying inside the safe operating area (SOA)\n• MOSFETs do not suffer from it")

Q("Arrange the devices in decreasing order of maximum switching frequency.",
  "MOSFET, IGBT, GTO, SCR", "SCR, GTO, IGBT, MOSFET", "IGBT, MOSFET, SCR, GTO", "GTO, MOSFET, IGBT, SCR",
  "==MOSFET (hundreds of kHz) > IGBT (tens of kHz) > GTO (≈ 1 kHz) > SCR (line frequency)==.\n"
  "Power handling goes the other way: SCR handles the highest power.\n"
  "• High frequency → small filters\n• High power → slow devices")

Q("Among SCR, GTO, IGBT and MOSFET, the device with the highest voltage and current ratings is the",
  "SCR (thyristor)", "MOSFET", "IGBT", "GTO",
  "Phase-control ==thyristors== are available up to about 10 kV and 5 kA, more than any other device.\n"
  "• SCR: HVDC, large drives\n• MOSFET: low voltage, high frequency")

Q("Compared with a conventional SCR of the same rating, a GTO has",
  "a higher on-state voltage drop and lower surge current capability", "lower on-state drop and no gate turn-off",
  "a much smaller gate drive requirement", "better reverse blocking in all designs",
  "Its interdigitated gate structure enables turn-off but gives a ==higher on-state drop and lower surge rating==, and it needs a large turn-off gate current.\n"
  "• Advantage: no commutation circuit\n• Used in high-power traction inverters (older designs)")

Q("In class-D (impulse) commutation of a thyristor,",
  "an auxiliary thyristor connects a pre-charged capacitor across the main thyristor",
  "the load current naturally becomes zero", "the supply voltage reverses every half cycle", "a resonant RLC load reverses the current",
  "Firing the ==auxiliary SCR places the charged capacitor across the main SCR==, reverse-biasing it (voltage commutation).\n"
  "• Class A/B: resonant (self) commutation\n• Class F: line (natural) commutation")

Q("A pulse transformer is used in the gate circuit of a thyristor mainly to",
  "provide electrical isolation between the control circuit and the power circuit",
  "increase the gate voltage to a very high value", "store energy for commutation", "limit dv/dt across the thyristor",
  "It passes the firing pulse while ==isolating the low-voltage control circuit== from the high-voltage power circuit.\n"
  "• Isolation: pulse transformer or opto-coupler\n• Pulse firing also reduces gate losses")

Q("A resistor is placed in series with the capacitor of an RC snubber across a thyristor in order to",
  "limit the capacitor discharge current when the thyristor turns on", "increase the dv/dt across the thyristor",
  "make the circuit resonate", "reduce the forward voltage drop",
  "Without R, the charged capacitor would dump a huge current through the SCR at turn-on — R ==limits this discharge current== (and di/dt).\n"
  "• C limits dv/dt; R limits discharge current\n• R also damps oscillation")

Q("For proper fuse protection of a thyristor, the I²t rating of the fuse must be",
  "less than the I²t rating of the thyristor", "greater than that of the thyristor", "equal to the load I²t", "independent of the thyristor",
  "The fuse must clear the fault before the device is damaged, so its ==I²t (let-through energy) must be smaller== than the thyristor's.\n"
  "• Fast (semiconductor) fuses are used\n• I²t indicates sub-cycle surge capability")


# ============================================================ Chapter 2
chapter(2, "AC–DC and AC–AC Converters",
        "Single- and three-phase diode and controlled rectifiers, semi and full converters, inversion mode, dual converters, "
        "performance factors, input power factor and harmonics, AC voltage controllers, integral-cycle control and cycloconverters")

Q("The output voltage of a single-phase half-wave controlled rectifier is shown. The average load current is about",
  "5.04 A", "4.05 A", "2.70 A", "10.1 A",
  "V_{dc} = (V_{m}/2π)(1 + cos α) = (339.4/2π)(1 + 0.866) = 54.0 × 1.866 = 100.8 V.\n"
  "I_{dc} = 100.8/20 = ==5.04 A==.\n"
  "• Half-wave, R load: V_{dc} = (V_{m}/2π)(1 + cos α)\n• V_{m} = √2 × V_{rms}", fig="r_hw")

Q("The output voltage of a single-phase full converter with continuous load current is shown. The average output voltage is about",
  "−146 V", "+146 V", "−60.6 V", "−207 V",
  "V_{dc} = (2V_{m}/π) cos α = 207.1 × cos 135° = ==−146.4 V==.\n"
  "The negative average means power flows from the DC side to the AC supply — inversion mode.\n"
  "• 90° < α < 180° → line-commutated inverter (needs a DC source in the load)\n• V_{dc} = 0.9V cos α", fig="r_inv")

Q("The output of a three-phase fully controlled bridge with continuous current is shown. The average output voltage is about",
  "485 V", "560 V", "280 V", "420 V",
  "V_{dc} = (3V_{ml}/π) cos α = 1.35 × 415 × cos 30° = 560.5 × 0.866 = ==485 V==.\n"
  "• 3-phase full converter: V_{dc} = 1.35V_{L} cos α\n• Ripple frequency = 6f = 300 Hz", fig="r_3full")

Q("The output voltage of a single-phase AC voltage controller feeding a resistive load is shown. The RMS load voltage is about",
  "106 V", "120 V", "170 V", "60 V",
  "V_{o} = V √[(1/π)(π − α + sin 2α / 2)] = 240 √[(1/π)(1.0472 − 0.4330)] = 240 × 0.442 = ==106 V==.\n"
  "• Full-wave AC controller, R load\n• α = 0 → full voltage; α = π → zero", fig="r_acvc")

Q("An AC controller with integral-cycle control produces the load voltage shown. The power delivered to the 20 Ω load is",
  "1200 W", "2000 W", "800 W", "1549 W",
  "Duty k = 3/(3 + 2) = 0.6. Full power = 200²/20 = 2000 W.\n"
  "P = k × 2000 = ==1200 W== (RMS voltage = 200√0.6 = 155 V).\n"
  "• Integral-cycle: P = kP_{full}, V_{rms} = V√k\n• Switching at zero crossings → low EMI", fig="r_icc")

Q("The output of a single-phase semi-converter with a highly inductive load is shown. The average output voltage is about",
  "99 V", "198 V", "49.5 V", "140 V",
  "V_{dc} = (V_{m}/π)(1 + cos α) = (311.1/π)(1 + 0) = ==99 V==.\n"
  "The freewheeling path keeps v_{o} at zero instead of letting it go negative.\n"
  "• Semi-converter: V_{dc} = (V_{m}/π)(1 + cos α)\n• One-quadrant operation only", fig="r_semi")

Q("A single-phase full converter with ripple-free load current is fired at α = 30°. Its input power factor is about",
  "0.78", "0.87", "0.90", "0.45",
  "pf = distortion factor × displacement factor = (2√2/π) cos α = 0.9 × 0.866 = ==0.78==.\n"
  "• 1-φ full converter: pf = 0.9 cos α\n• Displacement factor = cos α")

Q("A three-phase half-wave controlled rectifier is supplied from 230 V per phase (RMS). With continuous current at α = 30°, the average output voltage is about",
  "233 V", "269 V", "135 V", "466 V",
  "V_{dc} = (3√6/2π) V_{ph} cos α = 1.17 × 230 × 0.866 = ==233 V==.\n"
  "• 3-pulse: V_{dc} = 1.17V_{ph} cos α\n• Needs a neutral connection; ripple 150 Hz")

Q("The transformer utilisation factor (TUF) of a single-phase centre-tapped full-wave diode rectifier (resistive load) is about",
  "0.672", "0.812", "0.286", "0.955",
  "TUF = P_{dc} / VA rating of transformer = ==0.672== for the centre-tapped circuit (secondary used only half the time).\n"
  "• Half-wave 0.286, centre-tapped 0.672, bridge 0.812\n• 3-phase bridge ≈ 0.954")

Q("The ripple factor of a three-phase bridge (six-pulse) diode rectifier with resistive load is about",
  "0.042", "0.482", "0.17", "1.21",
  "With six pulses per cycle the output is very smooth: ==ripple factor ≈ 0.042 (4.2 %)==, efficiency ≈ 99.8 %.\n"
  "• More pulses → lower ripple\n• 1-φ full-wave 0.482, half-wave 1.21")

Q("A three-phase diode bridge rectifier is fed from 415 V (line, RMS). The peak inverse voltage across each diode is about",
  "587 V", "339 V", "415 V", "1174 V",
  "Each diode blocks the peak line voltage: PIV = √2 × 415 = ==587 V==.\n"
  "• 3-φ bridge PIV = V_{ml}\n• 1-φ centre-tapped PIV = 2V_{m}; bridge PIV = V_{m}")

Q("A single-phase full converter on 230 V operates in inversion mode, returning power from a DC machine with E = 150 V (polarity reversed), R = 2 Ω and a constant current of 10 A. The firing angle is about",
  "129°", "136°", "51°", "120°",
  "V_{dc} = −E + IR = −150 + 20 = −130 V.\n"
  "cos α = −130 / 207.1 = −0.628 → α = ==129°==.\n"
  "• Inversion needs α > 90° and a DC source\n• Power returned = |V_{dc}| × I")

Q("A single-phase semi-converter feeding a highly inductive load is fired at α = 60°. Its displacement factor is",
  "0.866", "0.5", "0.75", "0.707",
  "The fundamental input current lags by α/2, so displacement factor = cos(α/2) = cos 30° = ==0.866==.\n"
  "A full converter would give cos α = 0.5 — the semi-converter has a better power factor.\n"
  "• Semi: DF = cos(α/2)\n• Full: DF = cos α")

Q("A single-phase AC voltage controller feeds an R–L load with R = 4 Ω and ωL = 3 Ω. Output voltage control is possible only for firing angles",
  "from about 36.9° to 180°", "from 0° to 36.9°", "from 0° to 180°", "from 90° to 180°",
  "Load angle φ = tan^{−1}(3/4) = 36.9°. For α < φ the current is continuous and the output is the full sine wave, so control exists only for ==φ ≤ α ≤ π==.\n"
  "• R–L load: control range φ ≤ α ≤ π\n• Use a train of pulses if α < φ")

Q("A single-phase half-wave AC voltage controller (one thyristor and one diode in anti-parallel) feeds a resistive load from 200 V. For α = 90°, the RMS output voltage is about",
  "173 V", "141 V", "100 V", "200 V",
  "V_{o} = V √[(1/2π)(2π − α + sin 2α / 2)] = 200 √[(1/2π)(1.5π)] = 200 × 0.866 = ==173 V==.\n"
  "Tip: The negative half is always full, so the output also has a DC component.\n"
  "• Unidirectional controller → DC component in load\n• Bidirectional (full-wave) is preferred")

Q("A three-phase fully controlled bridge with ripple-free DC current is fired at α = 45°. Its input power factor is about",
  "0.675", "0.707", "0.955", "0.637",
  "pf = (3/π) cos α = 0.955 × 0.707 = ==0.675==.\n"
  "• 3-φ full converter: pf = 0.955 cos α\n• Distortion factor 0.955 (6-pulse)")

Q("A three-phase semi-converter is supplied from 415 V (line). At α = 90° the average output voltage is about",
  "280 V", "560 V", "0 V", "140 V",
  "V_{dc} = (3V_{ml}/2π)(1 + cos α) = (3 × 586.9 / 2π)(1 + 0) = ==280 V==.\n"
  "• 3-φ semi: V_{dc} = (3V_{ml}/2π)(1 + cos α)\n• At α = 0 it equals the full-converter value 1.35V_{L}")

Q("A three-phase full converter fed from 400 V supplies a constant 100 A at α = 30°. The reactive power drawn from the supply (fundamental) is about",
  "27 kVAR", "46.8 kVAR", "54 kVAR", "13.5 kVAR",
  "V_{dc0} = 1.35 × 400 = 540 V. P = V_{dc0}I cos α = 46.8 kW; Q = V_{dc0}I sin α = 540 × 100 × 0.5 = ==27 kVAR==.\n"
  "• Phase control draws reactive power ∝ sin α\n• Poor pf at low output voltage")

Q("An AC voltage controller uses integral-cycle control with 9 cycles ON and 16 cycles OFF on a resistive load. The input power factor is",
  "0.6", "0.36", "0.8", "0.64",
  "k = 9/25 = 0.36; pf = √k = ==0.6==.\n"
  "• Integral-cycle pf = √k\n• Suits loads with a large thermal time constant")

Q("A three-phase diode bridge supplies a ripple-free DC current of 60 A. The average and RMS currents in each diode are",
  "20 A and 34.6 A", "30 A and 42.4 A", "20 A and 60 A", "10 A and 24.5 A",
  "Each diode conducts for 120° (one-third of the cycle): I_{avg} = 60/3 = ==20 A==, I_{rms} = 60/√3 = ==34.6 A==.\n"
  "• 3-φ bridge: each device conducts 120°\n• Rate devices on both average and RMS current")

Q("In a dual converter operating in the circulating-current mode, a reactor is connected between the two converters to",
  "limit the circulating current caused by the instantaneous voltage difference",
  "improve the power factor", "remove the need for firing circuits", "make both converters rectify",
  "The average voltages are equal but instantaneous voltages differ, so an ==inter-group reactor limits the circulating current==.\n"
  "• Circulating mode: fast, smooth reversal\n• Non-circulating mode: no reactor, small dead time")

Q("The lowest-order harmonic in the AC supply current of a 12-pulse converter is the",
  "11th", "5th", "7th", "3rd",
  "Characteristic harmonics are 12k ± 1, so the lowest is the ==11th== (5th and 7th cancel between the two 6-pulse bridges).\n"
  "• p-pulse converter: AC harmonics kp ± 1, DC harmonics kp\n• Used in HVDC terminals")

Q("Sequence (two-stage) control of AC voltage controllers using tapped transformers is used to",
  "improve the input power factor and reduce harmonics", "increase the maximum output voltage",
  "reduce the number of thyristors", "obtain a DC output",
  "Only one stage is phase-controlled at a time, so the delay angle stays small — ==better power factor and lower harmonics==.\n"
  "• Used in transformer tap changers\n• Each stage covers part of the voltage range")

Q("A three-phase full converter in inverting mode cannot be operated at α = 180° because",
  "a margin is needed for overlap and for the outgoing thyristor to turn off (to avoid commutation failure)",
  "the output voltage would become zero", "the supply would be short-circuited", "the thyristors would not receive gate pulses",
  "α_{max} ≈ 180° − μ − γ, where μ is overlap and γ the extinction (margin) angle for ==safe commutation==.\n"
  "Otherwise the outgoing device sees forward voltage too early and commutation fails.\n"
  "• Typical α limit ≈ 150°–160°\n• γ ≥ ωt_{q}")

Q("In a single-phase fully controlled bridge with a highly inductive load, each thyristor conducts for",
  "180°", "120°", "90°", "360°",
  "Each pair (T₁T₂ or T₃T₄) conducts from α to π + α — that is ==180°==, regardless of α.\n"
  "• 3-φ full converter: each device conducts 120°\n• Gate pulses every 180° (1-φ) or 60° (3-φ)")

Q("In a three-phase fully controlled bridge, gate pulses are applied to the thyristors in sequence at intervals of",
  "60°", "120°", "180°", "30°",
  "Six thyristors share 360°, so they are fired ==every 60°== in the order T₁, T₂, … T₆; each conducts for 120°.\n"
  "• Double or wide pulses are used at start-up\n• Pulse number = 6")

Q("In a single-phase half-wave controlled rectifier with an R–L load (no freewheeling diode), the load current continues beyond ωt = π because",
  "the energy stored in the inductance keeps the thyristor forward-biased", "the gate signal is still present",
  "the supply voltage is still positive", "the thyristor has a long turn-off time",
  "The inductor's ==stored energy forces current to flow== until the extinction angle β > π, so the output voltage goes negative for a while.\n"
  "• Adding a freewheeling diode prevents the negative part\n• Average voltage falls as β increases")

Q("The rectification efficiency of a three-phase bridge diode rectifier with resistive load is about",
  "99.8 %", "81.2 %", "40.5 %", "96.8 %",
  "Its output is nearly pure DC, so P_{dc}/P_{ac} ≈ ==99.8 %==.\n"
  "• 1-φ half-wave 40.5 %, full-wave 81.2 %\n• 3-φ half-wave ≈ 96.8 %")

Q("With a ripple-free DC current, the supply current of a single-phase full converter is a square wave containing",
  "only odd harmonics, with the nth harmonic amplitude ∝ 1/n", "only even harmonics", "no harmonics", "only the third harmonic",
  "A square wave has ==odd harmonics (3, 5, 7, …) with amplitude falling as 1/n==; this gives THD ≈ 48 % and distortion factor 0.9.\n"
  "• 1-φ: harmonics 3, 5, 7…\n• 3-φ 6-pulse: 5, 7, 11, 13…")

Q("For acceptable output waveform quality, the output frequency of a cycloconverter built from six-pulse bridges on a 50 Hz supply is normally limited to about",
  "one-third of the supply frequency (≈ 16–20 Hz)", "twice the supply frequency", "the supply frequency", "one-tenth of the supply frequency",
  "As f_{o} rises, fewer supply segments form each output cycle and distortion grows, so ==f_{o} ≲ f_{s}/3== for 6-pulse groups.\n"
  "• Step-down cycloconverter: natural commutation\n• Used in low-speed, high-power drives (cement mills, ship propulsion)")


# ============================================================ Chapter 3
chapter(3, "DC–DC Converters, Inverters, PWM, UPS & SMPS",
        "Step-down and step-up choppers, buck, boost, buck–boost and flyback converters, chopper classes and control, "
        "single- and three-phase inverters, square-wave and PWM control, sinusoidal PWM with uniform sampling, "
        "harmonic elimination, VSI and CSI, UPS and switched-mode power supplies")

Q("For the buck converter shown, the peak-to-peak ripple in the output voltage is about",
  "75 mV", "1.2 V", "150 mV", "7.5 mV",
  "V_{o} = DV_{s} = 12 V. ΔI_{L} = (V_{s} − V_{o})D/(fL) = 18 × 0.4 / (40 × 10^{3} × 150 × 10^{−6}) = 1.2 A.\n"
  "ΔV_{c} = ΔI_{L}/(8fC) = 1.2 / (8 × 40 × 10^{3} × 50 × 10^{−6}) = ==75 mV==.\n"
  "• ΔI_{L} = V_{o}(1 − D)/(fL)\n• ΔV_{c} = ΔI_{L}/(8fC)", fig="d_buck")

Q("The inductor current of a boost converter in steady state is shown. The inductance L is",
  "360 μH", "720 μH", "240 μH", "600 μH",
  "During ON time V_{s} = L ΔI/t_{on} → L = 24 × 30 × 10^{−6} / 2 = ==360 μH==.\n"
  "(D = 0.6, so V_{o} = 24/0.4 = 60 V.)\n"
  "• ON: L di/dt = V_{s}\n• OFF: L di/dt = V_{s} − V_{o}", fig="d_iL")

Q("For the flyback converter shown in continuous conduction, the output voltage is",
  "16 V", "64 V", "32 V", "36 V",
  "V_{o} = V_{s} (N₂/N₁) × D/(1 − D) = 48 × 0.5 × (0.4/0.6) = ==16 V==.\n"
  "• Flyback = isolated buck–boost\n• Energy stored in the transformer when S is ON", fig="d_fly")

Q("A single-phase full-bridge inverter produces the quasi-square output shown. The RMS value of the fundamental output voltage is about",
  "156 V", "180 V", "163 V", "127 V",
  "V_{1} = (4V_{s}/π√2) sin d, with half pulse width d = 60°: 0.9 × 200 × 0.866 = ==156 V==.\n"
  "Tip: A pulse width of 120° also removes the third harmonic completely.\n"
  "• V_{n} ∝ (1/n) sin(nd)\n• Pulse width 2d = 360°/n removes the nth harmonic", fig="i_qsq")

Q("The phase voltage of a star-connected resistive load fed by a three-phase bridge inverter in 180° mode is shown. Its RMS value is about",
  "212 V", "300 V", "367 V", "150 V",
  "V_{ph,rms} = (√2/3) V_{dc} = 0.4714 × 450 = ==212 V== (line RMS = 0.816 × 450 = 367 V).\n"
  "• 180° mode phase voltage: six-step, levels V_{dc}/3 and 2V_{dc}/3\n• Three switches ON at a time", fig="i_3ph")

Q("In the on-line UPS shown, the blocks A, B and C are respectively",
  "rectifier/charger, inverter and static transfer switch", "inverter, rectifier and transformer",
  "static switch, rectifier and inverter", "filter, chopper and rectifier",
  "Mains → ==A (rectifier/charger) → B (inverter) → C (static switch)== → load. The battery floats on the DC link, so there is no break on mains failure.\n"
  "• On-line: load always via inverter, zero transfer time\n• Static switch moves load to bypass on inverter fault", fig="u_online")

Q("A step-down chopper fed from 300 V supplies a 10 Ω resistive load with T_{on} = 0.4 ms at 1 kHz. The RMS load current is about",
  "19 A", "12 A", "30 A", "24 A",
  "D = 0.4 × 10^{−3} × 1000 = 0.4. V_{rms} = V_{s}√D = 300 × 0.632 = 189.7 V.\n"
  "I_{rms} = 189.7/10 = ==19 A== (average = 12 A).\n"
  "• V_{avg} = DV_{s}, V_{rms} = √D V_{s}")

Q("A type-A chopper feeding an R–L–E load has V_{s} = 200 V, chopping frequency 1 kHz and load inductance 10 mH (R negligible). The maximum possible peak-to-peak ripple in load current is",
  "5 A", "10 A", "2.5 A", "20 A",
  "ΔI_{max} = V_{s}/(4fL) at D = 0.5 = 200 / (4 × 1000 × 0.01) = ==5 A==.\n"
  "• Ripple is maximum at D = 0.5\n• Higher f or larger L → less ripple")

Q("A single-phase full-bridge square-wave inverter fed from 100 V DC supplies a 10 Ω resistor. The power delivered by the fundamental component is about",
  "810 W", "1000 W", "405 W", "900 W",
  "V_{1} = 0.9 × 100 = 90 V (RMS). P_{1} = 90²/10 = ==810 W== (total power 1000 W; the rest is in harmonics).\n"
  "• V_{1} = 2√2V_{dc}/π = 0.9V_{dc}\n• 81 % of the power is in the fundamental")

Q("In the square-wave output of a single-phase inverter, the 5th harmonic voltage as a percentage of the fundamental is",
  "20 %", "33.3 %", "14.3 %", "0 %",
  "V_{n} = V_{1}/n for a square wave, so V_{5} = ==20 %== of V_{1} (V₃ = 33.3 %, V₇ = 14.3 %).\n"
  "• Square wave: odd harmonics, amplitude 1/n\n• Even harmonics are absent (half-wave symmetry)")

Q("A single-phase inverter uses multiple-pulse modulation with 5 pulses per half cycle, each 18° wide, from a 200 V DC source. The RMS output voltage is about",
  "141 V", "100 V", "63 V", "200 V",
  "V_{rms} = V_{s} √(Nδ/π) = 200 √(5 × 18°/180°) = 200 √0.5 = ==141 V==.\n"
  "• Total ON width Nδ decides the RMS value\n• More pulses → lower low-order harmonics")

Q("A sinusoidal PWM inverter uses a 2 kHz triangular carrier and a 50 Hz reference. The number of pulses per half cycle is",
  "20", "40", "10", "80",
  "N = f_{c}/(2f_{r}) = 2000/100 = ==20==.\n"
  "• m_{f} = f_{c}/f_{r} = 40\n• Pulses per half cycle = m_{f}/2")

Q("A single-phase half-bridge inverter with a total DC input of 400 V uses sinusoidal PWM with m_{a} = 0.9. The RMS value of the fundamental output voltage is about",
  "127 V", "255 V", "180 V", "141 V",
  "Half bridge: V_{1,peak} = m_{a} V_{dc}/2 = 0.9 × 200 = 180 V → V_{1,rms} = 180/√2 = ==127 V==.\n"
  "• Half bridge: V₁ = m_{a}V_{dc}/2 (peak)\n• Full bridge: V₁ = m_{a}V_{dc} (peak)")

Q("A sinusoidal PWM inverter has a fundamental frequency of 50 Hz and a frequency modulation ratio m_{f} = 21. The dominant harmonics appear around",
  "1050 Hz", "150 Hz", "250 Hz", "2100 Hz",
  "SPWM pushes harmonics to sidebands of the carrier, i.e. around m_{f} × 50 = ==1050 Hz== (and multiples).\n"
  "• Odd m_{f} (multiple of 3 in 3-φ) avoids sub-harmonics\n• High-frequency harmonics are easy to filter")

Q("A UPS must supply a 3 kW load for 2 hours from a 96 V battery bank through an inverter of 90 % efficiency. The battery capacity needed is about",
  "69.4 Ah", "62.5 Ah", "31.3 Ah", "57.6 Ah",
  "Energy from battery = 3000 × 2 / 0.9 = 6667 Wh.\n"
  "Capacity = 6667/96 = ==69.4 Ah== (ignoring depth-of-discharge limits).\n"
  "• Ah = load Wh / (η × battery V)\n• Battery capacity is rated in Ah")

Q("An ideal buck converter delivers 5 A to its load with a duty ratio of 0.3. The average current drawn from the source is",
  "1.5 A", "5 A", "16.7 A", "3.5 A",
  "Power balance: V_{s}I_{s} = V_{o}I_{o} = DV_{s}I_{o} → I_{s} = DI_{o} = ==1.5 A==.\n"
  "• Buck: I_{s} = DI_{o}\n• Boost: I_{s} = I_{o}/(1 − D)")

Q("A class-B chopper can operate in the",
  "second quadrant only (positive voltage, negative current)", "first quadrant only", "first and second quadrants", "all four quadrants",
  "Class B (step-up) passes energy from the load (motor EMF) back to the source: ==quadrant II== — used for regenerative braking.\n"
  "• A: Q I, B: Q II, C: Q I & II, D: Q I & IV, E: all four")

Q("In constant-frequency time-ratio control of a chopper, the output voltage is varied by",
  "changing the ON time T_{on} (pulse-width modulation)", "changing the chopping period", "changing the supply voltage", "reversing the load",
  "T is fixed and ==T_{on} is varied (PWM)==. Variable-frequency control changes T and gives harmonics over a wide band.\n"
  "• Constant f → easy filter design\n• Current-limit control switches between I_{max} and I_{min}")

Q("The output voltage of a buck–boost converter equals the input voltage in magnitude when the duty ratio is",
  "0.5", "0.25", "1", "0.75",
  "|V_{o}| = V_{s} D/(1 − D) = V_{s} when D = ==0.5==. Below 0.5 it bucks, above 0.5 it boosts (polarity reversed).\n"
  "• Buck–boost: V_{o} = −DV_{s}/(1 − D)")

Q("Uniform (regular) sampling in sinusoidal PWM is preferred for digital (microcontroller) implementation because",
  "the pulse widths can be calculated in advance from sampled values held constant over each carrier period",
  "it gives no harmonics at all", "it needs no carrier", "it increases the DC input voltage",
  "The reference is sampled and held at the carrier peaks, so each pulse width is a ==simple function of the sampled value==, easy to compute or store.\n"
  "• Natural sampling: crossing points need solving transcendental equations\n• Symmetric and asymmetric regular sampling")

Q("The DC link of a voltage source inverter (VSI) contains",
  "a large capacitor that keeps the DC voltage stiff", "a large series inductor", "no energy storage element", "a battery only",
  "A VSI needs a ==stiff voltage source — a large DC-link capacitor==; a CSI uses a large series inductor for a stiff current.\n"
  "• VSI: needs feedback diodes\n• CSI: devices must block reverse voltage")

Q("A major drawback of a switched-mode power supply compared with a linear regulator is",
  "electromagnetic interference (switching noise) and more complex circuitry", "much lower efficiency",
  "larger size and weight", "inability to step down voltage",
  "SMPS are efficient (70–95 %) and compact but generate ==EMI/RFI and switching noise==, needing input and output filters.\n"
  "• Linear: simple, quiet, but inefficient (30–60 %)\n• SMPS: efficient, light, noisy")

Q("In a push–pull DC–DC converter fed from a DC supply V_{s}, each switch must block a voltage of",
  "2V_{s}", "V_{s}", "V_{s}/2", "√2 V_{s}",
  "When one switch conducts, its half of the centre-tapped primary has V_{s} across it.\n"
  "By transformer action the other half also has V_{s}, so the OFF switch sees V_{s} + V_{s} = ==2V_{s}==.\n"
  "Tip: Push–pull suits low-voltage inputs because of this doubled switch stress.\n"
  "• Push–pull: switch stress 2V_{s}\n• Half-bridge: V_{s}; full-bridge: V_{s}")
Q("Transformers in high-frequency SMPS use ferrite cores because ferrites",
  "have very high resistivity, so eddy-current loss is small at high frequency", "have very high saturation flux density",
  "are cheaper than air", "have zero hysteresis",
  "Ferrites are ceramic with ==very high resistivity==, giving low eddy losses at tens to hundreds of kHz.\n"
  "• Higher f → smaller transformer and filters\n• Silicon steel only suits low frequency")

Q("A practical boost converter cannot give very high voltage gain at duty ratios near 1 because",
  "inductor and switch resistances make the output fall sharply at high duty ratio", "the diode never conducts",
  "the switch never turns on", "the output becomes negative",
  "With parasitic resistance the gain peaks and then ==falls as D → 1==; losses and stresses also rise sharply.\n"
  "• Ideal gain 1/(1 − D)\n• Practical limit D ≈ 0.8–0.9")

Q("In a three-phase bridge inverter in 180° conduction mode, the phase (line-to-neutral) voltage of a star load has",
  "six steps per cycle", "two steps per cycle", "three steps per cycle", "twelve steps per cycle",
  "The switching pattern changes every 60°, giving a ==six-step== phase voltage with levels ±V_{dc}/3 and ±2V_{dc}/3.\n"
  "• Line voltage: 120° quasi-square\n• Triplen harmonics absent in line voltage")

Q("A dead time (blanking time) is provided between switching the two devices of an inverter leg in order to",
  "prevent shoot-through (both devices conducting and short-circuiting the DC supply)", "increase the output voltage",
  "reduce the switching frequency", "reverse the output phase sequence",
  "Devices take time to turn off, so a short delay ensures ==both are never ON together==.\n"
  "• Dead time causes small voltage distortion\n• Typical: 1–3 μs for IGBTs")

Q("In a single-phase full bridge, unipolar sinusoidal PWM compared with bipolar PWM",
  "effectively doubles the switching-frequency harmonics, so the first harmonic cluster appears near 2m_{f}",
  "doubles the fundamental output voltage", "removes the need for a carrier", "produces even harmonics",
  "The two legs switch with phase-shifted patterns, so the output has three levels and ==harmonics cluster around 2m_{f}==, easing filtering.\n"
  "• Bipolar: ±V_{dc} levels, harmonics at m_{f}\n• Unipolar: +V_{dc}, 0, −V_{dc}")

Q("Selective harmonic elimination with two notches per quarter cycle in a square-wave inverter can remove",
  "two chosen harmonics (for example the 3rd and 5th)", "all harmonics", "only even harmonics", "only the fundamental",
  "Each notch adds one free switching angle; with two angles ==two harmonics can be set to zero== while the fundamental is kept.\n"
  "• k notches per quarter cycle → k harmonics eliminated\n• Programmed (optimal) PWM")

Q("The static transfer switch of a UPS is usually built from",
  "two thyristors in anti-parallel for each phase", "a mechanical relay", "a single diode", "a MOSFET chopper",
  "==Anti-parallel thyristors== transfer the load between inverter and bypass within a fraction of a cycle.\n"
  "• Fast transfer (< 4 ms)\n• Used in on-line and line-interactive UPS")


# ============================================================ Chapter 4
chapter(4, "Electric Drives",
        "Drive dynamics and load characteristics, four-quadrant operation, converter- and chopper-fed DC drives, braking, "
        "induction-motor drives (stator voltage, V/f, slip-power recovery), synchronous-motor drives, motor rating and applications")

Q("Four load torque–speed characteristics A, B, C and D are shown. The characteristic of a centrifugal fan or pump is",
  "C", "A", "B", "D",
  "Fan and pump torque ∝ ω² (curve ==C==), so power ∝ ω³.\n"
  "A: constant torque (hoist, conveyor); B: T ∝ ω (calender, viscous friction); D: T ∝ 1/ω (lathe, coiler — constant power).\n"
  "• Fan/pump: T ∝ ω², P ∝ ω³\n• Constant power load: T ∝ 1/ω", fig="m_load")

Q("A drive operates at point P in the speed–torque plane shown. The drive is in",
  "reverse braking (quadrant IV)", "forward motoring (quadrant I)", "forward braking (quadrant II)", "reverse motoring (quadrant III)",
  "Speed negative and torque positive → torque opposes motion → ==reverse braking, quadrant IV== (e.g. a hoist lowering a load).\n"
  "• Q I forward motoring, Q II forward braking\n• Q III reverse motoring, Q IV reverse braking", fig="m_quad")

Q("For the converter-fed separately excited DC motor shown, the motor speed is about",
  "1394 rpm", "1553 rpm", "1300 rpm", "1494 rpm",
  "V_{dc} = 0.9 × 230 × cos 45° = 146.4 V. E = 146.4 − 15 × 1 = 131.4 V.\n"
  "ω = E/K = 131.4/0.9 = 146.0 rad/s → N = 146.0 × 60/2π = ==1394 rpm==.\n"
  "• V = E + I_{a}R_{a}\n• ω = E/K", fig="m_1ph")

Q("A chopper is used for regenerative braking of a DC motor as shown. The power returned to the supply is",
  "9 kW", "6 kW", "15 kW", "9.5 kW",
  "In regeneration the source receives current only while S is OFF: I_{s} = (1 − D)I_{a} = 0.6 × 50 = 30 A.\n"
  "P = V_{s}I_{s} = 300 × 30 = ==9 kW== (motor EMF E = 0.6 × 300 + 50 × 0.2 = 190 V).\n"
  "• Regenerative chopper: V = (1 − D)V_{s}\n• P_{returned} = (1 − D)V_{s}I_{a}", fig="m_regen")

Q("The torque–speed curves of an induction motor under constant V/f control at three frequencies (f₁ > f₂ > f₃) are shown. They show that",
  "the maximum torque stays the same and the curves shift parallel with frequency", "the maximum torque falls as frequency falls",
  "the slip at maximum torque stays constant", "the starting torque is zero at all frequencies",
  "Constant V/f keeps the air-gap flux constant, so the ==breakdown torque is unchanged and the curves move parallel==; the slip speed at T_{max} stays the same.\n"
  "• Below base speed: constant torque region\n• Above base speed: field weakening, constant power", fig="m_vf")

Q("A drive with total inertia 5 kg·m² has a constant accelerating torque (T − T_{L}) of 50 N·m. The time to accelerate from rest to 1500 rpm is about",
  "15.7 s", "150 s", "1.57 s", "30 s",
  "ω = 1500 × 2π/60 = 157.1 rad/s. t = Jω/(T − T_{L}) = 5 × 157.1/50 = ==15.7 s==.\n"
  "• J dω/dt = T − T_{L}\n• Large inertia → slow acceleration")

Q("A load torque of 100 N·m is driven through a gear that makes the motor run 5 times faster than the load, with gear efficiency 90 %. The load torque referred to the motor shaft is about",
  "22.2 N·m", "20 N·m", "18 N·m", "555 N·m",
  "T_{L}' = T_{L}/(a × η) = 100/(5 × 0.9) = ==22.2 N·m==.\n"
  "• Torque referred by speed ratio, divided by gear efficiency (motoring)\n• Inertia referred by (speed ratio)^{2}")

Q("A separately excited DC motor (K = 1.2 V·s/rad, R_{a} = 0.5 Ω) is fed from a 400 V chopper at a duty ratio of 0.6 and draws 30 A. Its speed is about",
  "1790 rpm", "1910 rpm", "1625 rpm", "3183 rpm",
  "V = 0.6 × 400 = 240 V. E = 240 − 30 × 0.5 = 225 V.\n"
  "ω = 225/1.2 = 187.5 rad/s → ==1790 rpm==.\n"
  "• Chopper drive: V_{a} = DV_{s}\n• Speed ≈ linear in duty ratio")

Q("A separately excited DC motor (K = 2 V·s/rad, R_{a} = 0.3 Ω) is fed from a three-phase full converter on 415 V at α = 60°. With a continuous armature current of 100 A, the speed is about",
  "1195 rpm", "1338 rpm", "2676 rpm", "1050 rpm",
  "V_{a} = 1.35 × 415 × cos 60° = 280.2 V. E = 280.2 − 30 = 250.2 V.\n"
  "ω = 250.2/2 = 125.1 rad/s → ==1195 rpm==.\n"
  "• 3-φ full converter: V = 1.35V_{L} cos α\n• Converter drives: low pf at low speed")

Q("A DC motor drive operates above base speed by field weakening at constant armature current. At 1.5 times base speed, the available torque is about",
  "0.67 of rated torque", "1.5 times rated torque", "rated torque", "0.44 of rated torque",
  "Above base speed the power is constant (V and I_{a} rated), so T ∝ 1/ω → T = 1/1.5 = ==0.67 rated==.\n"
  "• Below base: armature voltage control, constant torque\n• Above base: field control, constant power")

Q("A slip-ring induction motor uses chopper-controlled rotor resistance: an external resistor of 2 Ω is shunted by a chopper working at a duty ratio of 0.6. The effective external resistance is",
  "0.8 Ω", "1.2 Ω", "2 Ω", "3.33 Ω",
  "The resistor is in circuit only while the chopper is OFF, so R_{eff} = R(1 − δ).\n"
  "R_{eff} = 2 × (1 − 0.6) = ==0.8 Ω==.\n"
  "Tip: Higher duty ratio → lower effective resistance → higher speed.\n"
  "• R_{eff} = R(1 − δ)\n• Smooth, stepless rotor resistance control")
Q("In a static Kramer drive, the motor runs at a slip of 0.3 with an air-gap power of 50 kW. Neglecting losses, the slip power fed back to the supply is",
  "15 kW", "35 kW", "50 kW", "1.5 kW",
  "Slip power = sP_{g} = 0.3 × 50 = ==15 kW==, which is returned instead of being wasted in rotor resistance.\n"
  "• Rotor copper/slip power = sP_{g}\n• Kramer: sub-synchronous only; Scherbius: both directions")

Q("A motor has a final temperature rise of 60 °C and a heating time constant of 60 min. Starting cold, its temperature rise after 60 minutes of full-load running is about",
  "37.9 °C", "60 °C", "30 °C", "22.1 °C",
  "θ = θ_{f}(1 − e^{−t/τ}) = 60(1 − e^{−1}) = ==37.9 °C==.\n"
  "• Reaches 63.2 % in one time constant\n• Rating decided by temperature, not just current")

Q("During dynamic braking of a separately excited DC motor with a fixed braking resistor, the braking torque",
  "decreases as the speed falls, because the generated EMF and current fall", "stays constant until standstill",
  "increases as the speed falls", "is zero until the speed falls below half",
  "Braking current I = E/R = Kω/R, so torque T = KI = K²ω/R.\n"
  "As ω falls, ==the braking torque decreases==, so the motor cannot be held at standstill by this method.\n"
  "Tip: Cut out sections of the resistor in steps to keep braking strong.\n"
  "• T_{brake} ∝ ω\n• Energy is lost as heat in R")
Q("A self-controlled synchronous motor drive (inverter frequency set by a rotor position sensor) behaves like",
  "a DC motor with an electronic commutator, free from hunting and pull-out problems",
  "an induction motor with large slip", "a stepper motor", "an open-loop V/f drive that can lose synchronism",
  "Since the stator field always follows the rotor, it acts as a ==commutatorless DC motor== — it cannot fall out of step.\n"
  "• Used in large compressor and pump drives\n• LCI-fed for high power")

Q("Regenerative braking is easy in a current source inverter (CSI) fed induction motor drive because",
  "the DC-link current keeps its direction while the DC-link voltage reverses",
  "the DC-link capacitor absorbs the energy", "the motor speed reverses automatically", "no converter is used on the supply side",
  "Power reverses when the link ==voltage reverses with the same current direction==; a controlled rectifier then works as an inverter.\n"
  "• VSI needs an extra converter or braking chopper for regeneration\n• CSI: inherent four-quadrant ability")

Q("Vector (field-oriented) control of an induction motor",
  "decouples flux and torque control, giving dynamic performance like a separately excited DC motor",
  "keeps only V/f constant", "controls rotor resistance", "works only at standstill",
  "Stator current is split into flux-producing and torque-producing components and ==controlled independently==, like field and armature currents of a DC motor.\n"
  "• Fast torque response\n• Needs speed/position or flux estimation")

Q("Variable-speed drives save a lot of energy on centrifugal pumps compared with throttle control because",
  "pump power varies roughly as the cube of speed", "pump torque is constant", "the motor efficiency becomes 100 %", "the pump head increases at low speed",
  "Flow ∝ speed but ==power ∝ speed³==, so reducing speed rather than throttling cuts input power sharply.\n"
  "• Affinity laws: Q ∝ N, H ∝ N², P ∝ N³")

Q("A crane hoist drive operates mainly in",
  "quadrant I (lifting) and quadrant IV (lowering with braking)", "quadrants I and II", "quadrant III only", "quadrant II only",
  "Gravity load torque does not reverse; lifting is forward motoring (I) and lowering is ==reverse braking (IV)==.\n"
  "• Active load: torque direction fixed by gravity\n• Passive load (friction) opposes motion")

Q("A motor with torque T_{m} = 120 − 0.4ω N·m drives a load with torque T_{L} = 0.2ω N·m (ω in rad/s). The steady-state speed is",
  "200 rad/s", "300 rad/s", "600 rad/s", "100 rad/s",
  "At steady state T_{m} = T_{L}: 120 − 0.4ω = 0.2ω → 0.6ω = 120 → ω = ==200 rad/s== (torque 40 N·m).\n"
  "Here dT_{L}/dω = 0.2 > dT_{m}/dω = −0.4, so this point is also stable.\n"
  "• Steady state: T_{m} = T_{L}\n• Stable if dT_{L}/dω > dT_{m}/dω")
Q("For short-time duty, a motor can be rated",
  "higher than its continuous rating, since it cools down before reaching the final temperature",
  "lower than its continuous rating", "equal to its continuous rating", "only by its starting current",
  "In short-time duty the temperature does not reach its final value, so the motor can deliver ==more than its continuous rating==.\n"
  "• Duty classes S1 (continuous) to S8\n• Heating governs the rating")

Q("A single-phase full converter fed separately excited DC motor (without field reversal) can operate in",
  "quadrants I and IV", "quadrants I and II", "all four quadrants", "quadrant I only",
  "Current cannot reverse but voltage can (α > 90°), so it gives ==forward motoring (I) and regeneration with reverse speed (IV)==.\n"
  "• Semi-converter: Q I only\n• Dual converter: all four quadrants")

Q("A TRIAC-based ceiling-fan regulator controls the speed of the single-phase induction motor by",
  "stator voltage control (phase control)", "frequency control", "rotor resistance control", "pole changing",
  "The TRIAC chops the supply to ==reduce the RMS stator voltage==; fan torque ∝ ω² so speed falls smoothly.\n"
  "• Simple and cheap\n• Adds harmonics and some extra losses")

Q("An inverter-fed induction motor regenerates when",
  "the inverter frequency is reduced so that the synchronous speed falls below the rotor speed (negative slip)",
  "the supply frequency is increased", "the rotor resistance is increased", "the stator voltage is increased",
  "With ω_{s} < ω_{r} the slip is negative and the machine ==works as a generator==, returning energy to the DC link.\n"
  "• Smooth regenerative braking by lowering f\n• DC link must absorb the energy")

Q("Regenerative braking of a three-phase induction motor takes place when",
  "the rotor runs above synchronous speed, so the slip is negative", "two supply leads are interchanged",
  "DC is injected into the stator", "the rotor is locked",
  "Above synchronous speed the slip is ==negative==; the machine works as an induction generator and returns energy to the supply.\n"
  "Interchanging leads is plugging; DC injection is dynamic braking.\n"
  "• s < 0 → regeneration\n• Used when lowering loads (hoists) or going downhill (traction)")
Q("In a chopper-fed DC motor drive, the chopping frequency is increased mainly to",
  "reduce the armature current ripple", "increase the motor speed", "increase the average voltage", "reduce the field current",
  "Ripple ΔI ∝ 1/(fL), so a higher frequency gives ==smoother armature current==, less heating and less torque pulsation.\n"
  "• Max ripple at D = 0.5\n• Ripple independent of back EMF")

Q("Phase-controlled converter-fed DC drives have a poor supply power factor at low speeds because",
  "the firing angle is large, so the displacement factor cos α is small", "the field current is too small",
  "the motor EMF is too high", "the thyristors have high on-state drop",
  "Low speed needs low armature voltage, i.e. ==large α==, so the input pf ≈ 0.9 cos α becomes small.\n"
  "• Remedy: semi-converter, sequence control or PWM front end\n• Also produces line harmonics")

Q("An induction motor fed from a six-step (square-wave) voltage source inverter experiences torque pulsations at",
  "six times the fundamental frequency", "the fundamental frequency", "twice the fundamental frequency", "three times the fundamental frequency",
  "The 5th and 7th harmonic currents interact with the fundamental flux to give ==6f torque ripple==, noticeable at low speed.\n"
  "• PWM inverters reduce these pulsations\n• Harmonics also cause extra heating")

Q("An 8-pole, 415 V, 50 Hz synchronous motor is run at 450 rpm under constant V/f control. The supply voltage required is about",
  "249 V", "415 V", "207 V", "311 V",
  "f = PN/120 = 8 × 450/120 = 30 Hz. V = 415 × 30/50 = ==249 V==.\n"
  "• Synchronous motor speed = 120f/P exactly\n• Constant V/f → constant flux")

Q("A separately excited DC motor with E = 200 V and R_{a} = 0.5 Ω is switched to dynamic braking through a 3.5 Ω resistor. The initial braking current is",
  "50 A", "57 A", "400 A", "44 A",
  "I = E/(R_{a} + R_{b}) = 200/4 = ==50 A==; it falls as the speed (and E) falls.\n"
  "• Braking torque ∝ current ∝ speed\n• Braking becomes weak at low speed")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-power-electronics-ch.py"))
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
    tid = "tnpsc-ae-power-electronics-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Power Electronics & Drives · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Power Electronics & Drives, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-power-electronics-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
