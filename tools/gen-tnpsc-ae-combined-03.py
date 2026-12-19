# Generates data/tnpsc-ae-combined-03.js: Combined Subject Test 3 – Measurements & Instrumentation + Power Electronics
# & Drives + Digital Processors & DSP + Communication + Renewable Energy (TNPSC / TNEB AE Electrical syllabus units III,
# VIII, IX and X). 200 questions, 300 marks, 3 hours.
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


# ============================================================ 1. Measurements & Instrumentation
section("Measurements & Instrumentation")
Q("With the arm values marked in the bridge shown, the galvanometer G shows no deflection. The value of the arm R is",
  "70 Ω", "1120 Ω", "35 Ω", "140 Ω",
  "At balance P/Q = R/S → R = S × P/Q = 280 × 150/600 = ==70 Ω==.\n• Balance condition: product of opposite arms are equal (P × S = Q × R).\n• Balance does not depend on the battery voltage or the galvanometer resistance.", fig="m_wheat")
Q("In the bridge shown, E = 10 V and the arm R is changed to 72 Ω (other arms unchanged). The open-circuit (Thevenin) voltage across the galvanometer terminals B–D is about",
  "45 mV", "455 mV", "4.5 mV", "0 V",
  "Taking C as reference: V_{B} = E × Q/(P + Q) = 10 × 600/750 = 8.000 V.\nV_{D} = E × S/(R + S) = 10 × 280/352 = 7.955 V.\nV_{BD} = 8.000 − 7.955 ≈ ==45 mV==.\n• Galvanometer current = V_{th}/(R_{th} + R_{g}) — used to find bridge sensitivity.", fig="m_wheat")
Q("The De Sauty bridge shown is balanced. The unknown capacitance C_{1} is",
  "1.25 μF", "0.2 μF", "5 μF", "0.5 μF",
  "Balance: (1/jωC_{1}) R_{2} = (1/jωC_{2}) R_{1} → C_{1} = C_{2} R_{2}/R_{1} = 0.5 × 2.5/1 = ==1.25 μF==.\n• De Sauty bridge compares two capacitors; it gives correct balance only for loss-free (perfect) capacitors.", fig="m_desauty")
Q("Hay's bridge shown is balanced at ω = 1000 rad/s. The Q-factor of the coil under test is",
  "10", "0.1", "100", "1",
  "In Hay's bridge Q = ωL_{x}/R_{x} = 1/(ωC_{1}R_{1}) = 1/(1000 × 0.1 × 10^{−6} × 1000) = 1/0.1 = ==10==.\n• Hay's bridge suits high-Q coils (Q > 10); Maxwell's L-C bridge suits medium Q (1 < Q < 10).", fig="m_hay")
Q("For Hay's bridge shown (balanced at ω = 1000 rad/s), the inductance L_{x} of the coil is",
  "99 mH", "9.9 mH", "1 H", "990 mH",
  "L_{x} = R_{2}R_{3}C_{1}/(1 + ω^{2}C_{1}^{2}R_{1}^{2}) = (10^{3} × 10^{3} × 0.1 × 10^{−6})/(1 + 0.01) = 0.1/1.01 = ==99 mH==.\nTip: For Q > 10 the term ω^{2}C_{1}^{2}R_{1}^{2} is negligible, so L_{x} ≈ R_{2}R_{3}C_{1} = 100 mH.\n• R_{x} = ω^{2}C_{1}^{2}R_{1}R_{2}R_{3}/(1 + ω^{2}C_{1}^{2}R_{1}^{2}) ≈ 9.9 Ω.", fig="m_hay")
Q("The PMMC movement M shown (2 mA full-scale, 50 Ω) is to read a full-scale current of 1 A. The shunt resistance R_{sh} required is about",
  "0.1 Ω", "1 Ω", "0.05 Ω", "25 Ω",
  "Shunt current = 1 − 0.002 = 0.998 A; voltage across meter = 0.002 × 50 = 0.1 V.\nR_{sh} = 0.1/0.998 ≈ ==0.1 Ω==.\n• Multiplying power m = I/I_{m} = 500; R_{sh} = R_{m}/(m − 1).", fig="m_shunt")
Q("The two-range voltmeter shown uses a 100 μA, 500 Ω movement. The value of the series resistor R_{2} needed for the 50 V range is",
  "400 kΩ", "499.5 kΩ", "500 kΩ", "399.5 kΩ",
  "Total resistance for 10 V = 10/100 μA = 100 kΩ → R_{1} = 100 k − 0.5 k = 99.5 kΩ.\nTotal for 50 V = 50/100 μA = 500 kΩ → R_{2} = 500 k − 100 k = ==400 kΩ==.\n• Sensitivity = 1/I_{fsd} = 10 kΩ/V.", fig="m_mult")
Q("In the circuit shown, the voltmeter (10 kΩ/V, used on its 50 V range) is connected across the lower 100 kΩ resistor. Its reading is about",
  "45.5 V", "50 V", "33.3 V", "47.6 V",
  "Voltmeter resistance = 10 kΩ/V × 50 V = 500 kΩ.\n100 kΩ ∥ 500 kΩ = 83.3 kΩ → V = 100 × 83.3/(100 + 83.3) = ==45.5 V== (true value 50 V).\n• Loading error = (45.5 − 50)/50 = −9 %. Use a voltmeter with high sensitivity (Ω/V) to reduce loading.", fig="m_loading")
Q("The CRO display shown is obtained with Time/div = 0.2 ms and Volts/div = 5 V. The frequency and the RMS value of the signal are",
  "1.25 kHz and 8.84 V", "1.25 kHz and 12.5 V", "2.5 kHz and 8.84 V", "625 Hz and 17.7 V",
  "One cycle = 4 div → T = 4 × 0.2 = 0.8 ms → f = ==1.25 kHz==.\nPeak-to-peak = 5 div × 5 V = 25 V → V_{m} = 12.5 V → V_{rms} = 12.5/√2 = ==8.84 V==.", fig="m_cro")
Q("Two sinusoids of the same frequency produce the Lissajous ellipse shown. The phase difference between them is",
  "36.9°", "53.1°", "30°", "90°",
  "sin φ = Y_{1}/Y_{2} = 3.6/6 = 0.6 → φ = ==36.9°== (or 180° − 36.9° when the major axis lies in the 2nd/4th quadrants).\n• A straight line means φ = 0° or 180°; a circle (equal amplitudes) means φ = 90°.", fig="m_liss")
Q("The power in a balanced three-phase load is measured by the two-wattmeter method shown, the readings being 6 kW and 3 kW. The total active power and the total reactive power of the load are",
  "9 kW and 5.2 kVAR", "3 kW and 9 kVAR", "9 kW and 3 kVAR", "9 kW and 15.6 kVAR",
  "P = W_{1} + W_{2} = ==9 kW==.\nQ = √3 (W_{1} − W_{2}) = √3 × 3 = ==5.2 kVAR==.\ntan φ = Q/P = 0.577 → φ = 30°, pf = 0.866.\n• pf = 0.5 → one wattmeter reads zero; pf < 0.5 → one reading is negative.", fig="m_2wm")
Q("The 4-bit binary weighted resistor D/A converter shown has V_{ref} = 5 V. For the input b_{3}b_{2}b_{1}b_{0} = 1010, the output V_{o} is",
  "−6.25 V", "−3.125 V", "−10 V", "−5.625 V",
  "V_{o} = −V_{ref}(R_{f}/R)(b_{3} + b_{2}/2 + b_{1}/4 + b_{0}/8) = −5(1 + 0 + 0.25 + 0) = ==−6.25 V==.\n• The MSB uses the smallest resistor R; a 4-bit weighted DAC needs a resistor spread of 8 : 1 — its main drawback.", fig="m_wr")
Q("The quarter-bridge shown has one active strain gauge (120 Ω, gauge factor 2.1) and three fixed 120 Ω resistors, supplied at 10 V. For a strain of 400 × 10^{−6}, the output voltage V_{o} is about",
  "2.1 mV", "8.4 mV", "4.2 mV", "0.84 mV",
  "ΔR/R = GF × ε = 2.1 × 400 × 10^{−6} = 8.4 × 10^{−4}.\nV_{o} ≈ (E/4)(ΔR/R) = (10/4) × 8.4 × 10^{−4} = ==2.1 mV==.\n• Half bridge (2 active gauges) doubles and full bridge (4 active gauges) gives four times this output.", fig="m_strain")
Q("The integrator output of a dual-slope ADC is shown. The unknown input voltage V_{in} is",
  "1.2 V", "3.33 V", "0.6 V", "2 V",
  "V_{in} T_{1} = V_{ref} T_{2} → V_{in} = 2 × 30/50 = ==1.2 V==.\n• Accuracy does not depend on R and C of the integrator; slow but highly immune to noise (used in DMMs).", fig="m_dualslope")
Q("A 0–500 W wattmeter has a guaranteed accuracy of ±1 % of full scale. When it reads 100 W, the limiting error of the reading is",
  "±5 %", "±1 %", "±0.2 %", "±10 %",
  "Error = ±1 % × 500 = ±5 W. At 100 W: ±5/100 = ==±5 %==.\nTip: Always use an instrument near its full scale; accuracy specified on full scale worsens at low readings.")
Q("A resistance is found from R = V/I. If V is measured with a limiting error of ±2 % and I with ±1.5 %, the limiting error in R is",
  "±3.5 %", "±0.5 %", "±3 %", "±1.75 %",
  "For a product or quotient, percentage limiting errors add: ±(2 + 1.5) = ==±3.5 %==.\n• For P = I^{2}R: error = 2 × (error in I) + (error in R).")
Q("The standard deviation of a set of voltage readings is 2 V. The probable error of a single reading is about",
  "±1.35 V", "±2 V", "±1.5 V", "±0.67 V",
  "Probable error r = 0.6745 σ = 0.6745 × 2 = ==±1.35 V==.\n• Half of the readings lie within ±r of the mean (Gaussian distribution).")
Q("An energy meter has a constant of 3600 revolutions per kWh. Under a steady load its disc makes 60 revolutions in 40 seconds. The load power is",
  "1.5 kW", "2.5 kW", "0.67 kW", "1 kW",
  "Energy = 60/3600 kWh = 1/60 kWh = 16.67 Wh in 40 s.\nP = 16.67 Wh × 3600 s/h ÷ 40 s = ==1500 W==.\n• Revolutions = meter constant × energy (kWh).")
Q("A thermocouple with a sensitivity of 40 μV/°C has its reference junction at 25 °C. If the measured EMF is 3 mV, the hot-junction temperature is",
  "100 °C", "75 °C", "125 °C", "50 °C",
  "ΔT = 3 mV / 40 μV/°C = 75 °C → T_{hot} = 25 + 75 = ==100 °C==.\n• The thermocouple EMF depends on the difference of junction temperatures (Seebeck effect), so cold-junction compensation is needed.")
Q("A platinum RTD has R = 100 Ω at 0 °C and α = 0.00392 /°C. When its resistance is 139.2 Ω, the temperature is",
  "100 °C", "139.2 °C", "39.2 °C", "254 °C",
  "R_{t} = R_{0}(1 + αt) → t = (139.2/100 − 1)/0.00392 = 0.392/0.00392 = ==100 °C==.\n• Platinum is preferred for RTDs: stable, linear and usable up to about 850 °C.")
Q("A quartz piezoelectric crystal 2 mm thick has a voltage sensitivity g = 0.055 V·m/N. When a pressure of 1.5 MN/m^{2} is applied, the output voltage is",
  "165 V", "16.5 V", "1650 V", "82.5 V",
  "E_{0} = g t p = 0.055 × 2 × 10^{−3} × 1.5 × 10^{6} = ==165 V==.\n• g = d/(ε_{0}ε_{r}); piezo transducers measure dynamic (not static) quantities.")
Q("A coil resonates at 1 MHz in a Q-meter when the tuning capacitor is set to 200 pF. Neglecting the self-capacitance of the coil, its inductance is about",
  "127 μH", "12.7 μH", "1.27 mH", "796 μH",
  "L = 1/(ω^{2}C) = 1/[(2π × 10^{6})^{2} × 200 × 10^{−12}] = 1/7896 = ==127 μH==.\n• Q-meter works on series resonance: Q = V_{C}/V_{in}.")
Q("In a Q-meter test, a coil resonates with C_{1} = 460 pF at frequency f and with C_{2} = 100 pF at frequency 2f. The self (distributed) capacitance of the coil is",
  "20 pF", "60 pF", "15 pF", "120 pF",
  "For frequencies f and 2f: C_{d} = (C_{1} − 4C_{2})/3 = (460 − 400)/3 = ==20 pF==.\n• The distributed capacitance makes the measured Q lower than the true Q.")
Q("A 4½-digit digital voltmeter is used on its 20 V range. Its resolution on this range is",
  "1 mV", "10 mV", "0.1 mV", "5 mV",
  "A 4½-digit display shows up to 19 999 counts → on the 20 V range it shows 19.999 V, so the last digit = ==1 mV==.\n• Resolution of an n-digit display = 1/10^{n}; the ½ digit can only be 0 or 1.")
Q("A 12-bit ADC has an input range of 0 to 5 V. Its resolution (1 LSB) is about",
  "1.22 mV", "4.88 mV", "19.5 mV", "0.61 mV",
  "1 LSB = 5/2^{12} = 5/4096 = ==1.22 mV==.\n• Each extra bit halves the step size.")
Q("A 10-bit counter-type (digital ramp) ADC uses a 1 MHz clock. Its maximum conversion time (for a full-scale input) is about",
  "1.024 ms", "10 μs", "102.4 μs", "512 μs",
  "The counter may have to count up to 2^{n} = 1024 clock pulses → 1024 × 1 μs = ==1.024 ms==; the conversion time depends on the input value.\n• A successive-approximation ADC needs only n = 10 clock cycles (10 μs) for every input.")
Q("A current transformer has a nominal ratio of 100 : 1. On test, its actual ratio is found to be 101 : 1. The percentage ratio error is",
  "−0.99 %", "+0.99 %", "−1.5 %", "+2 %",
  "Ratio error = (K_{n} − R)/R × 100 = (100 − 101)/101 × 100 = ==−0.99 %==.\n• Negative ratio error → secondary current is less than nominal (meter reads low).")
Q("A moving-iron ammeter has dL/dθ = 2 μH/rad at its final deflection. The deflecting torque when it carries 4 A is",
  "16 μN·m", "8 μN·m", "32 μN·m", "4 μN·m",
  "T_{d} = ½ I^{2} dL/dθ = 0.5 × 16 × 2 × 10^{−6} = ==16 μN·m==.\n• Torque ∝ I^{2} → MI instruments read RMS and have a non-uniform (square-law) scale.")
Q("A digital frequency counter counts 4500 pulses during a gate time of 10 ms. The frequency of the input signal is",
  "450 kHz", "45 kHz", "4.5 MHz", "4.5 kHz",
  "f = count/gate time = 4500/0.01 = ==450 kHz==.\n• The ±1 count error is large at low frequencies, so period measurement is preferred for low-frequency signals.")
Q("A pulse waveform switches between 0 V and 10 V with a duty cycle of 25 %. The readings of (i) a true RMS voltmeter and (ii) an average-responding voltmeter calibrated in RMS of a sine wave are respectively",
  "5 V and 2.78 V", "2.5 V and 2.78 V", "5 V and 5.55 V", "7.07 V and 2.5 V",
  "True RMS = 10 √0.25 = ==5 V==. Average = 10 × 0.25 = 2.5 V; the average meter shows 1.11 × 2.5 = ==2.78 V==.\n• Average-responding meters are correct only for pure sine waves (form factor 1.11).")
Q("The crest factor of a pure sinusoidal voltage is",
  "1.414", "1.11", "1.0", "1.732",
  "Crest factor = peak/RMS = V_{m}/(V_{m}/√2) = ==√2 = 1.414==.\n• Form factor = RMS/average = 1.11. True RMS meters specify the maximum crest factor they can handle (e.g. 3 to 5).")
Q("A thermometer behaves as a first-order instrument with a time constant of 10 s. It is suddenly moved from 25 °C into a bath at 125 °C. Its reading after 10 s is about",
  "88.2 °C", "63.2 °C", "75 °C", "125 °C",
  "θ = 25 + 100(1 − e^{−t/τ}) = 25 + 100(1 − e^{−1}) = 25 + 63.2 = ==88.2 °C==.\n• In one time constant a first-order system reaches 63.2 % of the step.")
Q("Most modern RF spectrum analysers are of the",
  "Swept-tuned superheterodyne type", "Bank-of-filters type only", "Wheatstone bridge type", "Moving-iron type",
  "A ==swept superheterodyne== analyser mixes the input with a sweeping local oscillator; an IF filter (resolution bandwidth) selects each component, displayed as amplitude versus frequency.\n• FFT analysers are used for low (audio) frequencies.")
Q("In direct recording on magnetic tape, a high-frequency AC bias is added to the signal mainly to",
  "Reduce distortion by working on the linear part of the magnetisation curve", "Erase the tape after recording", "Increase the tape speed", "Record DC signals",
  "The non-linear B-H curve near the origin distorts small signals; the HF bias ==shifts the operation to the linear region==.\n• Direct recording cannot record DC; FM recording is used for low frequencies and DC.")
Q("In a twisted-nematic LCD segment, the display works because the liquid crystal",
  "Rotates the plane of polarisation of light, and an applied field removes this rotation", "Emits light when current flows", "Generates electrons by the photoelectric effect", "Changes its colour with temperature",
  "With no field the twisted molecules ==rotate polarised light by 90°== so it passes the second polariser; the applied field aligns the molecules, light is blocked and the segment looks dark.\n• LCDs do not emit light, so they need ambient light or a backlight.")
Q("In a common-anode seven-segment LED display, a segment glows when",
  "Its cathode terminal is driven LOW", "Its cathode terminal is driven HIGH", "The common anode is grounded", "All segment inputs are left open",
  "The common anode is tied to +V_{CC}; a segment conducts only when its ==cathode is pulled LOW== (through a current-limiting resistor).\n• Common-cathode displays need an active-HIGH drive.")
Q("A sound level meter measures an RMS sound pressure of 2 Pa. Taking the reference pressure as 20 μPa, the sound pressure level is",
  "100 dB", "50 dB", "120 dB", "80 dB",
  "SPL = 20 log_{10}(p/p_{ref}) = 20 log_{10}(2/20 × 10^{−6}) = 20 log_{10}(10^{5}) = ==100 dB==.\n• Noise level is measured with a microphone (condenser type) and a weighting network.")
Q("In a venturi (or orifice) flowmeter, if the differential pressure becomes four times, the volume flow rate becomes",
  "Twice", "Four times", "Sixteen times", "Half",
  "Q ∝ √Δp → √4 = ==2 times==.\n• This square-root law makes head-type flowmeters non-linear; a square-root extractor is used.")
Q("A hot-wire anemometer is used to measure",
  "The velocity of gas flow", "Liquid level", "Very high pressure", "Angular displacement",
  "The heated wire is cooled by the flowing gas; the change in its resistance (or the current needed to keep it hot) gives the ==gas velocity==.\n• It has a very fast response — suitable for turbulence studies.")
Q("The Pirani gauge is used for the measurement of",
  "Low pressure (vacuum), using the change in thermal conductivity of the gas", "High pressure above 1000 atm", "Liquid flow rate", "Temperature of molten metals",
  "At low pressure the heat loss from a heated filament depends on gas pressure → ==vacuum measurement==.\n• McLeod (compression), ionisation and Knudsen gauges also measure low pressure; Bridgman gauge measures very high pressure.")
Q("A temperature transmitter sends 4–20 mA for a range of 0–200 °C. A loop current of 12 mA corresponds to",
  "100 °C", "120 °C", "60 °C", "80 °C",
  "Span = 16 mA for 200 °C. (12 − 4)/16 × 200 = ==100 °C==.\n• The live zero (4 mA) helps detect a broken loop (0 mA).")
Q("The primary standard of time (and frequency) is the",
  "Caesium-133 atomic clock", "Quartz crystal oscillator", "Weston cadmium cell", "Platinum–iridium bar",
  "The second is defined by the transition frequency of the ==caesium-133 atom== (9 192 631 770 Hz).\n• Quartz oscillators are secondary/working standards.")
Q("The largest change in the measured quantity to which an instrument does not respond at all is called its",
  "Dead zone", "Resolution", "Drift", "Fidelity",
  "==Dead zone== (dead band) is the range of input for which there is no output, caused by friction, backlash or hysteresis.\n• Threshold = smallest input from zero that gives a detectable output.")
Q("The vibrating-reed frequency meter works on the principle of",
  "Mechanical resonance", "Electrostatic attraction", "Seebeck effect", "Hall effect",
  "Steel reeds of slightly different natural frequencies are excited by an electromagnet; the reed whose natural frequency matches (twice) the supply frequency ==resonates== with the largest amplitude.")
Q("A trivector meter is used to record",
  "kWh, kVArh and kVAh (and maximum demand)", "Only voltage and frequency", "Only power factor", "Insulation resistance",
  "A ==trivector meter== records active energy, reactive energy and apparent energy together — used for HT consumers billed on kVA maximum demand.")
Q("A delay line is used in the vertical section of an oscilloscope in order to",
  "Allow the leading edge of the signal to be seen after the sweep is triggered", "Increase the bandwidth", "Reduce the deflection sensitivity", "Generate the sawtooth time base",
  "Triggering and starting the sweep take some time; the ==delay line holds back the vertical signal== so the leading edge appears on the screen.")

# ============================================================ 2. Power Electronics & Drives
section("Power Electronics & Drives")
Q("The single-phase half-wave controlled rectifier shown is fired at α = 90°. The average load current is about",
  "5.18 A", "10.35 A", "2.59 A", "7.32 A",
  "V_{m} = 230√2 = 325.3 V. V_{avg} = (V_{m}/2π)(1 + cos α) = (325.3/6.283)(1 + 0) = 51.8 V.\nI_{avg} = 51.8/10 = ==5.18 A==.", fig="pe_hw")
Q("For the half-wave controlled rectifier shown, fired at α = 90°, the power delivered to the 10 Ω load is about",
  "1322 W", "2645 W", "268 W", "661 W",
  "V_{rms} = (V_{m}/2)√[(1/π)(π − α + ½ sin 2α)] = 162.6 × √0.5 = 115 V.\nP = V_{rms}^{2}/R = 115^{2}/10 = ==1322 W== (half of the 2645 W obtained at α = 0°).", fig="pe_hw")
Q("The output voltage waveform of a single-phase fully controlled bridge converter with a ripple-free load current is shown (α = 45°). The average output voltage is about",
  "146 V", "177 V", "104 V", "207 V",
  "V_{dc} = (2V_{m}/π) cos α = 0.9 × 230 × cos 45° = 207 × 0.707 = ==146 V==.\n• The negative portions appear because the inductive load keeps the thyristors conducting beyond π.\n• A semi-converter at the same α gives 0.45 × 230 × (1 + cos α) = 177 V.", fig="pe_fcwave")
Q("For the converter whose output waveform is shown (50 Hz supply), the fundamental frequency of the ripple in the output voltage is",
  "100 Hz", "50 Hz", "150 Hz", "300 Hz",
  "The bridge gives two pulses per supply cycle (pulse number p = 2) → ripple frequency = 2 × 50 = ==100 Hz==.\n• Three-phase bridge: p = 6 → 300 Hz.", fig="pe_fcwave")
Q("For the buck converter shown operating in continuous conduction, the peak-to-peak ripple in the inductor current is",
  "1.8 A", "0.45 A", "3.6 A", "7.2 A",
  "V_{o} = D V_{s} = 0.25 × 48 = 12 V.\nΔI = (V_{s} − V_{o}) D/(f_{s} L) = (36 × 0.25)/(50 × 10^{3} × 100 × 10^{−6}) = 9/5 = ==1.8 A==.\n• Same result from V_{o}(1 − D)/(f_{s}L). Higher f_{s} or L → smaller ripple.", fig="pe_buck")
Q("The boost converter shown operates in continuous conduction. Its average output voltage is",
  "30 V", "7.2 V", "20 V", "18 V",
  "V_{o} = V_{s}/(1 − D) = 12/(1 − 0.6) = ==30 V==.\n• Boost: V_{o} > V_{s}; when the switch is ON the inductor stores energy, when OFF it adds to V_{s}.", fig="pe_boost")
Q("If the ideal boost converter shown supplies a load current of 2 A, the average current drawn from the 12 V source is",
  "5 A", "0.8 A", "3.33 A", "2 A",
  "Lossless: V_{s}I_{s} = V_{o}I_{o} → I_{s} = I_{o}/(1 − D) = 2/0.4 = ==5 A== (12 × 5 = 30 × 2 = 60 W).", fig="pe_boost")
Q("For the buck-boost converter shown (continuous conduction), the average output voltage is",
  "−24 V", "−14.4 V", "−60 V", "+24 V",
  "V_{o} = −V_{s} D/(1 − D) = −36 × 0.4/0.6 = ==−24 V==.\n• Output polarity is reversed; |V_{o}| < V_{s} for D < 0.5 and > V_{s} for D > 0.5.", fig="pe_bb")
Q("The load voltage of a DC chopper is shown. Its average and RMS values are respectively",
  "90 V and 103.9 V", "90 V and 90 V", "103.9 V and 90 V", "60 V and 84.9 V",
  "D = T_{on}/T = 1.5/2 = 0.75.\nV_{avg} = D V = 0.75 × 120 = ==90 V==; V_{rms} = √D V = √0.75 × 120 = ==103.9 V==.\n• Chopping frequency = 1/2 ms = 500 Hz.", fig="pe_chop")
Q("The single-phase AC voltage controller shown feeds a resistive load. With α = 60°, the RMS load voltage is about",
  "206 V", "163 V", "115 V", "230 V",
  "V_{o} = V √[(1/π)(π − α + ½ sin 2α)] = 230 √[(1/π)(2.094 + 0.433)] = 230 √0.804 = ==206 V==.\n• Phase control of AC voltage controllers is used for lamp dimmers, heaters and fan speed control.", fig="pe_acvc")
Q("The single-phase half-bridge inverter shown (total DC input 240 V) feeds a resistive load in square-wave mode. The RMS value of the fundamental component of the output voltage is",
  "108 V", "216 V", "120 V", "152.8 V",
  "Output is a square wave of ±120 V. Fundamental peak = 4 × 120/π = 152.8 V → RMS = 152.8/√2 = ==108 V== (= 0.45 V_{dc}).\n• Full bridge with the same DC gives twice this (0.9 V_{dc}).", fig="pe_hb")
Q("The carrier and reference waveforms of a sinusoidal PWM inverter are shown. The amplitude modulation index m_{a} and the frequency modulation ratio m_{f} are",
  "0.8 and 30", "1.25 and 30", "0.8 and 15", "8 and 1.5",
  "m_{a} = V_{r,peak}/V_{c,peak} = 8/10 = ==0.8==; m_{f} = f_{c}/f_{r} = 1500/50 = ==30==.\n• Harmonics appear as side bands around m_{f}, 2m_{f}, … — easy to filter.", fig="pe_spwm")
Q("A single-phase full-bridge inverter is fed from 400 V DC and modulated with the waveforms shown (linear sinusoidal PWM). The RMS value of the fundamental output voltage is about",
  "226 V", "320 V", "360 V", "283 V",
  "For SPWM in the linear range (m_{a} ≤ 1): V_{1,peak} = m_{a} V_{dc} = 0.8 × 400 = 320 V → V_{1,rms} = 320/√2 = ==226 V==.", fig="pe_spwm")
Q("The UJT relaxation oscillator shown triggers a thyristor. Neglecting the diode drop and the discharge time, its frequency of oscillation is about",
  "1.09 kHz", "1 kHz", "1.67 kHz", "0.6 kHz",
  "T = RC ln[1/(1 − η)] = 10^{4} × 0.1 × 10^{−6} × ln(2.5) = 1 ms × 0.916 = 0.916 ms → f = ==1.09 kHz==.", fig="pe_ujt")
Q("For the UJT oscillator shown, taking the emitter diode drop as 0.7 V, the peak-point voltage at which the UJT fires is",
  "12.7 V", "12 V", "8.7 V", "20.7 V",
  "V_{P} = ηV_{BB} + V_{D} = 0.6 × 20 + 0.7 = ==12.7 V==.\n• The capacitor charges through R to V_{P}, then discharges through R_{1}, giving a sharp trigger pulse.", fig="pe_ujt")
Q("Three identical SCRs, each rated 500 A, are connected in parallel to share a total current of 1200 A. The derating factor of the string is",
  "20 %", "80 %", "25 %", "33 %",
  "String efficiency = 1200/(3 × 500) = 0.8 → derating factor = 1 − 0.8 = ==20 %==.\n• Unequal sharing is reduced by series resistors/inductors (current sharing reactors).")
Q("An SCR needs a gate current of 50 mA with a gate–cathode drop of 1.5 V. If the gate is driven from a 12 V source through a series resistor, the resistor value should be",
  "210 Ω", "240 Ω", "30 Ω", "270 Ω",
  "R = (12 − 1.5)/0.05 = 10.5/0.05 = ==210 Ω==.")
Q("A thyristor supplied from 300 V DC has a maximum permissible di/dt of 50 A/μs. The minimum series inductance needed to protect it is",
  "6 μH", "15 μH", "0.17 μH", "60 μH",
  "At turn-on the full voltage appears across L: di/dt = V/L → L = 300/(50 × 10^{6}) = ==6 μH==.\n• A series inductor limits di/dt; an RC snubber limits dv/dt.")
Q("An IGBT with V_{CE(sat)} = 2 V carries 50 A during the ON period. If its duty ratio is 0.6, the average conduction loss is",
  "60 W", "100 W", "40 W", "120 W",
  "P = V_{CE(sat)} × I × D = 2 × 50 × 0.6 = ==60 W==.\n• Total loss = conduction loss + switching loss (which rises with switching frequency).")
Q("A three-phase half-wave diode rectifier is fed from a supply of 230 V per phase (RMS). The average output voltage is about",
  "269 V", "310 V", "207 V", "538 V",
  "V_{dc} = (3√3/2π)V_{m,ph} = 1.17 V_{ph} = 1.17 × 230 = ==269 V==.\n• This converter needs the supply neutral; ripple frequency = 3f = 150 Hz.")
Q("The lowest-order harmonic present in the AC supply current of a three-phase, six-pulse bridge converter is the",
  "5th", "3rd", "6th", "2nd",
  "AC-side harmonics of a p-pulse converter are of order kp ± 1 → for p = 6: ==5th==, 7th, 11th, 13th…\n• DC-side harmonics are of order kp: 6th, 12th…")
Q("A three-phase fully controlled bridge carries a constant DC current of 100 A. The source reactance per phase is ωL_{s} = 0.5 Ω. The reduction in average output voltage due to commutation overlap is about",
  "47.7 V", "15.9 V", "150 V", "95.5 V",
  "ΔV = 3ωL_{s}I_{d}/π = 3 × 0.5 × 100/π = ==47.7 V==.\n• Source inductance causes overlap (μ), a voltage drop and notches in the supply voltage.")
Q("A three-phase bridge inverter operates in the 120° conduction mode from a 400 V DC supply. The RMS value of the output phase voltage (star-connected resistive load) is about",
  "163 V", "189 V", "283 V", "200 V",
  "In 120° mode each phase voltage is ±V_{dc}/2 for 120° of each half-cycle → V_{ph,rms} = (V_{dc}/2)√(2/3) = 0.408 × 400 = ==163 V==.\n• Line voltage (rms) = 0.707 V_{dc} = 283 V in this mode.")
Q("A single-phase full-bridge square-wave inverter is fed from 220 V DC. The RMS value of the third-harmonic component of its output voltage is",
  "66 V", "198 V", "99 V", "22 V",
  "V_{n,rms} = 0.9 V_{dc}/n → V_{3} = 0.9 × 220/3 = ==66 V==.\n• Square wave contains only odd harmonics with amplitude ∝ 1/n.")
Q("In a sinusoidal PWM inverter, increasing the modulation index m_{a} beyond 1 (over-modulation)",
  "Makes the fundamental increase non-linearly and introduces low-order harmonics", "Removes all harmonics", "Reduces the fundamental to zero", "Doubles the switching frequency",
  "In over-modulation some pulses are dropped; the output moves towards a square wave, so ==low-order harmonics (3rd, 5th…) appear== and V_{1} is no longer proportional to m_{a}.")
Q("In uniform (regular) sampling sinusoidal PWM, the reference sine wave is",
  "Sampled at regular intervals (carrier peaks) and held constant, giving a stepped reference that is easy to generate digitally", "Compared directly with a DC level", "Replaced by a square wave", "Sampled at random instants",
  "The reference is ==sampled-and-held once per carrier period==; pulse widths can then be calculated in real time by a microcontroller.\n• Natural sampling uses the continuous sine intersecting the carrier (analog method).")
Q("A step-up cycloconverter (output frequency higher than the input frequency) requires",
  "Forced commutation of its thyristors", "Only natural (line) commutation", "No gate pulses", "A DC link capacitor",
  "In a step-up cycloconverter the thyristors must turn off before a natural current zero, so ==forced commutation== is needed. Step-down cycloconverters use natural commutation.")
Q("A class-C (two-quadrant) chopper can operate in the",
  "First and second quadrants (positive voltage, current in both directions)", "First and fourth quadrants", "Third quadrant only", "All four quadrants",
  "Class C = class A + class B: ==V_{o} positive, I_{o} reversible== → motoring and regenerative braking in one direction.\n• Class D: first and fourth quadrants; class E: all four.")
Q("A boost converter operates at 25 kHz with D = 0.5 and a load resistance of 20 Ω. The minimum inductance for continuous conduction is",
  "50 μH", "100 μH", "25 μH", "200 μH",
  "L_{min} = D(1 − D)^{2}R/(2f) = 0.5 × 0.25 × 20/(2 × 25 000) = 2.5/50 000 = ==50 μH==.")
Q("The forward converter used in SMPS needs a third (reset or demagnetising) winding on its transformer in order to",
  "Reset the core flux every cycle and avoid saturation", "Increase the output voltage", "Provide the gate drive", "Reduce the switching frequency",
  "In a forward converter the core is magnetised in one direction only; the ==reset winding returns the magnetising energy== to the supply during the OFF period.")
Q("The high-frequency transformer of an SMPS uses a ferrite core because ferrite has",
  "High resistivity and hence very low eddy-current loss at high frequency", "Very high saturation flux density", "Low cost compared with air", "Zero hysteresis",
  "Ferrites are ceramic ==high-resistivity== magnetic materials, so eddy-current losses at tens of kHz are small. This allows a small, light transformer.")
Q("A UPS supplies a constant 2 kW load from a 48 V, 200 Ah battery bank through an inverter of 80 % efficiency. Using the full battery capacity, the back-up time is about",
  "3.84 h", "4.8 h", "6 h", "2.4 h",
  "Battery energy = 48 × 200 = 9.6 kWh; delivered = 0.8 × 9.6 = 7.68 kWh.\nTime = 7.68/2 = ==3.84 h==.\n• In practice the depth of discharge is limited, so the usable time is less.")
Q("A separately excited DC motor (K = 1 V·s/rad, R_{a} = 0.5 Ω) is fed from a single-phase full converter on 230 V, 50 Hz at α = 30°. With a continuous armature current of 20 A, the motor speed is about",
  "1616 rpm", "1712 rpm", "1881 rpm", "1520 rpm",
  "V_{a} = 0.9 × 230 × cos 30° = 179.3 V; E_{b} = 179.3 − 20 × 0.5 = 169.3 V.\nω = E_{b}/K = 169.3 rad/s → N = 169.3 × 60/2π = ==1616 rpm==.")
Q("The static Scherbius drive of a slip-ring induction motor differs from the static Kramer drive in that it",
  "Allows power flow in both directions, giving speed control below and above synchronous speed", "Works only on DC motors", "Uses rotor resistance control", "Cannot return slip power to the supply",
  "Scherbius drive uses a ==bidirectional converter== (cycloconverter or back-to-back converters) in the rotor circuit → sub- and super-synchronous operation. Kramer drive (diode bridge) works only below synchronous speed.")
Q("A centrifugal pump driven by a variable-speed drive is slowed to 80 % of rated speed. The power required becomes about",
  "51.2 % of rated", "64 % of rated", "80 % of rated", "41 % of rated",
  "For pumps and fans P ∝ N^{3} → 0.8^{3} = 0.512 = ==51.2 %==.\n• This large energy saving is the main reason for using VFDs on pumps and fans.")
Q("At the instant of plugging (reversing two supply leads) of an induction motor running near synchronous speed, the slip is about",
  "2", "1", "0", "−1",
  "After reversal the field rotates at −N_{s} while the rotor runs at ≈ +N_{s} → s = (−N_{s} − N_{s})/(−N_{s}) = ==2==.\n• Plugging gives fast braking but very high rotor currents and losses.")
Q("For a three-phase bridge rectifier with a constant (ripple-free) DC current, the distortion factor of the supply current is",
  "0.955", "0.9", "0.827", "1",
  "Supply current is a 120° quasi-square wave: I_{1}/I_{rms} = (√6/π)I_{d}/(√(2/3)I_{d}) = 3/π = ==0.955==.\n• Input pf = 0.955 cos α.")
Q("An IGBT can suffer latch-up because",
  "It contains a parasitic four-layer (thyristor) structure that can turn on and lose gate control", "Its gate oxide is too thick", "It is a majority-carrier device", "It has no body region",
  "The p-n-p-n layers of an IGBT form a ==parasitic thyristor==; at excessive current it may latch and the gate can no longer turn it off. Modern IGBTs are designed to be latch-up free in normal operation.")
Q("Which one of the following is NOT an attribute of an ideal power switch?",
  "A finite voltage drop in the ON state", "Zero leakage current in the OFF state", "Zero turn-on and turn-off times", "Very small control (gate) power",
  "An ideal switch has ==zero ON-state drop==, zero OFF-state current, instantaneous switching, unlimited voltage/current ratings and negligible drive power. Practical devices only approach these.")
Q("A TRIAC is most sensitive (needs the least gate current) when it is triggered with",
  "MT2 positive and gate positive (mode I+)", "MT2 positive and gate negative", "MT2 negative and gate positive", "MT2 negative and gate negative",
  "Mode ==I+== (MT2 and gate both positive with respect to MT1) is the most sensitive; mode III+ is the least sensitive and is normally avoided.")
Q("Light-activated SCRs (LASCRs) are preferred in HVDC converter valves mainly because",
  "Light triggering gives complete electrical isolation between the control circuit and the high-voltage thyristors", "They have no voltage rating limit", "They need no cooling", "They can be turned off by light",
  "Many thyristors in series sit at very high potential; optical fibres carry the trigger and ==isolate the control circuit== from high voltage and interference.")
Q("Compared with a p-n power diode, a Schottky power diode has",
  "A lower forward drop and negligible reverse recovery, but a lower reverse blocking voltage", "A higher reverse blocking voltage", "A longer reverse recovery time", "A higher forward drop",
  "The metal–semiconductor junction is a majority-carrier device → ==low V_{F} (≈ 0.3–0.5 V) and fast switching==, but blocking voltage is limited (≈ 100–200 V) and leakage is higher.")
Q("A soft starter for a three-phase induction motor is basically a",
  "Three-phase AC voltage controller using anti-parallel thyristors", "DC chopper", "Cycloconverter", "Diode bridge rectifier",
  "The soft starter ==raises the stator voltage gradually== by phase control, limiting the starting current and torque jerks; it is bypassed by a contactor after starting.")
Q("Compared with a single-phase full converter, a single-phase semi-converter feeding a highly inductive load has",
  "A better input power factor because of the freewheeling action", "The ability to invert (return power)", "A negative average output voltage", "A larger harmonic content",
  "During freewheeling the load is short-circuited and no reactive current is drawn from the supply → ==better input pf==. But it cannot work in the inverting mode (one quadrant only).")

# ============================================================ 3. Digital Processors & DSP
section("Digital Processors & DSP")
Q("After the 8085 instructions MVI A, 9CH and ANI 0FH are executed, the accumulator contains",
  "0CH", "9FH", "93H", "C0H",
  "9CH = 1001 1100; AND with 0000 1111 → 0000 1100 = ==0CH== (upper nibble masked).\n• ANI resets CY and sets AC = 1 in the 8085.")
Q("The 8085 instructions MVI A, 47H and ADI 39H are executed. The accumulator and the sign (S) and carry (CY) flags are",
  "80H, S = 1, CY = 0", "80H, S = 0, CY = 1", "7EH, S = 0, CY = 0", "86H, S = 1, CY = 1",
  "47H + 39H = 71 + 57 = 128 = ==80H==. Bit 7 = 1 → S = 1; no carry out of bit 7 → CY = 0. (AC = 1 since 7 + 9 > 15.)")
Q("After MVI A, 75H and SUI 82H are executed in the 8085, the accumulator and the carry (borrow) flag are",
  "F3H, CY = 1", "0DH, CY = 0", "F3H, CY = 0", "0DH, CY = 1",
  "75H − 82H = 117 − 130 = −13 → 2's complement = ==F3H==; a borrow is needed → ==CY = 1==.")
Q("An 8085 runs with a 2 MHz clock (T = 0.5 μs) and executes:\nMVI C, 64H (7 T)\nLOOP: DCR C (4 T)\nJNZ LOOP (10 T if jump, 7 T if not)\nThe total time taken is about",
  "702 μs", "1404 μs", "550 μs", "351 μs",
  "64H = 100 loops. T-states = 7 + 100 × 4 + 99 × 10 + 1 × 7 = 1404.\nTime = 1404 × 0.5 μs = ==702 μs==.\n• General: T = 7 + 14N − 3 = 14N + 4 for this loop.")
Q("The accumulator of an 8085 contains 81H. After the instruction RRC is executed, the accumulator and the carry flag are",
  "C0H, CY = 1", "40H, CY = 1", "02H, CY = 1", "C0H, CY = 0",
  "RRC rotates right; bit 0 (= 1) goes to bit 7 and to CY: 1000 0001 → 1100 0000 = ==C0H, CY = 1==.\n• RAR rotates through carry (old CY goes to bit 7).")
Q("Memory locations 2050H and 2051H contain 34H and 12H respectively. After the 8085 instruction LHLD 2050H, the registers H and L contain",
  "H = 12H, L = 34H", "H = 34H, L = 12H", "H = 20H, L = 50H", "H = 50H, L = 20H",
  "LHLD loads L from the given address and H from the next address → ==L = 34H, H = 12H== (lower byte at the lower address).")
Q("The stack pointer of an 8085 is 3000H. After PUSH PSW is executed, the memory location 2FFEH holds the",
  "Flag register", "Accumulator", "Program counter (low byte)", "Register B",
  "PUSH PSW stores A at SP − 1 = 2FFFH and the ==flag register at SP − 2 = 2FFEH==; SP becomes 2FFEH.")
Q("The vector (restart) address of the 8085 hardware interrupt RST 5.5 is",
  "002CH", "0028H", "0034H", "003CH",
  "Vector = 8 × 5.5 = 44 = ==002CH==. RST 6.5 → 0034H, RST 7.5 → 003CH, TRAP → 0024H.")
Q("In the 8085, the interrupts RST 7.5, RST 6.5 and RST 5.5 are masked or unmasked by the instruction",
  "SIM", "RIM", "EI", "DI",
  "==SIM== (Set Interrupt Mask) loads the mask bits from the accumulator; it also sends serial output (SOD). RIM reads the mask and pending interrupts.")
Q("In the memory interface shown, address lines A_{15}, A_{14}, A_{13} drive the decoder and output Y2 selects the 8 K × 8 memory. The address range of this memory is",
  "4000H – 5FFFH", "2000H – 3FFFH", "4000H – 4FFFH", "8000H – 9FFFH",
  "Y2 → A_{15}A_{14}A_{13} = 010; A_{12}–A_{0} vary from all 0s to all 1s.\nStart = 0100 0000 0000 0000 = 4000H; end = 0101 1111 1111 1111 = ==5FFFH==.\n• Each decoder output selects an 8 KB block.", fig="mp_dec")
Q("The number of 2 K × 4 memory chips needed to build an 8 K × 8 memory is",
  "8", "4", "16", "2",
  "Chips = (8 K × 8)/(2 K × 4) = 64/8 = ==8== (2 chips side by side for 8-bit width, 4 such rows for 8 K).")
Q("The 8085 instruction STA 2050H requires",
  "4 machine cycles and 13 T-states", "3 machine cycles and 10 T-states", "4 machine cycles and 16 T-states", "3 machine cycles and 13 T-states",
  "Opcode fetch (4 T) + memory read (3 T) + memory read (3 T) + memory write (3 T) = ==4 machine cycles, 13 T-states==.")
Q("In an 8086 system, SS = 3000H and SP = FFFEH. The physical address of the top of the stack is",
  "3FFFEH", "2FFFEH", "3FFEH", "FFFE3H",
  "Physical address = segment × 16 + offset = 30000H + FFFEH = ==3FFFEH==.")
Q("The instruction queue of the 8086 microprocessor is",
  "6 bytes long", "4 bytes long", "8 bytes long", "2 bytes long",
  "The 8086 BIU pre-fetches up to ==6 bytes== (the 8088 has a 4-byte queue) — this pipelining speeds up execution.")
Q("The 8086 instructions MOV AL, 0AH; MOV BL, 12H; MUL BL are executed. The register AX then contains",
  "00B4H", "001CH", "0120H", "B400H",
  "MUL BL: AX = AL × BL = 10 × 18 = 180 = ==00B4H==.\n• 8-bit MUL puts the 16-bit product in AX; 16-bit MUL puts the 32-bit product in DX:AX.")
Q("The addressing mode of the 8086 instruction MOV AX, [BX + SI + 05H] is",
  "Based indexed with displacement (relative based indexed)", "Register indirect", "Direct", "Immediate",
  "EA = base (BX) + index (SI) + 8-bit displacement → ==based-indexed with displacement==.")
Q("In the 8086, the interrupt vector (IP and CS) for the software interrupt INT 21H is stored starting at the physical address",
  "00084H", "00021H", "00042H", "00210H",
  "Each vector takes 4 bytes: address = 4 × type = 4 × 21H = ==84H== → 00084H (in the 1 KB interrupt vector table 00000H–003FFH).")
Q("For the 8086 string instruction REP MOVSB, the count of bytes to be moved is kept in register",
  "CX", "BX", "DX", "AX",
  "REP repeats the string instruction and decrements ==CX== until CX = 0; SI (with DS) points to the source, DI (with ES) to the destination.")
Q("An 8051 with a 12 MHz crystal uses Timer 0 in mode 1 to generate a delay of 1 ms. The value to be loaded into TH0:TL0 is",
  "FC18H", "03E8H", "F830H", "FE0CH",
  "Machine cycle = 12/12 MHz = 1 μs → 1000 counts are needed.\nLoad = 65 536 − 1000 = 64 536 = ==FC18H== (TH0 = FCH, TL0 = 18H).")
Q("An 8051 with an 11.0592 MHz crystal uses Timer 1 in mode 2 (SMOD = 0) for serial communication. With TH1 = FDH, the baud rate is",
  "9600", "4800", "19 200", "2400",
  "Baud = 11.0592 MHz/(12 × 32 × (256 − 253)) = 28 800/3 = ==9600==.\n• TH1 = FAH → 4800; F4H → 2400.")
Q("The 8051 instruction MOVX A, @DPTR",
  "Reads a byte from external data memory addressed by the 16-bit DPTR", "Reads code memory", "Moves data between registers", "Writes to internal RAM",
  "MOVX accesses ==external data memory== (up to 64 KB) with DPTR (or R0/R1 for 256 bytes). MOVC reads code memory.")
Q("In the 8051, the signal PSEN is used to",
  "Read (enable) external program memory", "Write to external data memory", "Reset the controller", "Select the register bank",
  "==PSEN== (Program Store Enable) is the read strobe for external ROM; RD and WR are used for external data memory.")
Q("The control word format of the 8255 in I/O mode is shown. To set Port A as output, Port B as input, Port C upper as input and Port C lower as output (all in mode 0), the control word is",
  "8AH", "91H", "89H", "0AH",
  "D7 = 1, D6D5 = 00, D4 (PA) = 0, D3 (PC upper) = 1, D2 = 0, D1 (PB) = 1, D0 (PC lower) = 0 → 1000 1010 = ==8AH==.", fig="mp_8255cw")
Q("To set bit PC5 of the 8255 using the bit set/reset (BSR) mode, the control word is",
  "0BH", "0AH", "85H", "0DH",
  "BSR: D7 = 0, D3D2D1 = bit number (101 for PC5), D0 = 1 to set → 0000 1011 = ==0BH==. (0AH resets PC5.)")
Q("A counter of the 8253 is used in mode 2 (rate generator) with a 1.5 MHz clock to give one output pulse every 2 ms. The count to be loaded is",
  "3000", "1500", "750", "6000",
  "Count = clock frequency × period = 1.5 × 10^{6} × 2 × 10^{−3} = ==3000== (0BB8H).")
Q("Mode 1 of the 8253 programmable interval timer is the",
  "Hardware-retriggerable one-shot (monostable) mode", "Square-wave generator", "Rate generator", "Software-triggered strobe",
  "Mode 0: interrupt on terminal count; ==mode 1: hardware retriggerable one-shot==; mode 2: rate generator; mode 3: square wave; mode 4: software strobe; mode 5: hardware strobe.")
Q("The display RAM of the 8279 keyboard/display controller is organised as",
  "16 × 8", "8 × 8", "32 × 8", "16 × 4",
  "The 8279 has a ==16 × 8 display RAM== (up to 16 digits) and an 8 × 8 FIFO/sensor RAM for the keyboard.")
Q("Each channel of the 8257 DMA controller has a 14-bit terminal-count register. The maximum block of data that one channel can transfer in a DMA operation is",
  "16 KB", "64 KB", "4 KB", "256 bytes",
  "2^{14} = 16 384 bytes = ==16 KB==. The 16-bit address register can point anywhere in the 64 KB memory.")
Q("The Thumb instruction set of ARM processors uses",
  "16-bit compressed instructions to improve code density", "64-bit instructions", "Variable-length instructions of up to 15 bytes", "Only floating-point instructions",
  "Thumb instructions are ==16-bit== versions of common 32-bit ARM instructions, giving smaller code for memory-limited embedded systems.")
Q("ARM processors are said to have a load–store architecture. This means that",
  "Data-processing instructions work only on registers; memory is accessed only by load and store instructions", "All instructions can operate directly on memory", "There are no registers", "Only stack operations are allowed",
  "In a ==load–store (RISC) architecture== operands are first loaded into registers, processed, then stored back.")
Q("A PIC microcontroller runs with a 20 MHz clock and executes most instructions in one instruction cycle of four clock periods. The time for one such instruction is",
  "200 ns", "50 ns", "400 ns", "100 ns",
  "Instruction cycle = 4/20 MHz = ==200 ns== (5 MIPS). Branch instructions take two cycles.")
Q("For the sequence x(n) shown, the value X(2) of its 4-point DFT is",
  "−2", "4", "0", "2",
  "For N = 4, X(2) = Σ x(n)(−1)^{n} = 1 − 2 + 0 − 1 = ==−2==.\n• X(0) = Σ x(n) = 4.", fig="dsp_seq")
Q("For the sequence x(n) shown, the sum Σ |X(k)|^{2} of its 4-point DFT, k = 0 to 3, is",
  "24", "6", "1.5", "36",
  "Parseval: Σ|x(n)|^{2} = (1/N) Σ|X(k)|^{2}. Σ|x(n)|^{2} = 1 + 4 + 0 + 1 = 6 → Σ|X(k)|^{2} = 4 × 6 = ==24==.", fig="dsp_seq")
Q("The 4-point circular convolution of x_{1}(n) = {1, 2, 3, 4} and x_{2}(n) = {1, 0, 0, 1} is",
  "{3, 5, 7, 5}", "{5, 3, 5, 7}", "{1, 2, 3, 4, 1}", "{5, 7, 5, 3}",
  "x_{2} has 1 at n = 0 and n = 3 → y(n) = x_{1}(n) + x_{1}((n − 3) mod 4) = x_{1}(n) + x_{1}((n + 1) mod 4).\ny = {1+2, 2+3, 3+4, 4+1} = =={3, 5, 7, 5}==.")
Q("For the radix-2 DIT butterfly shown, the outputs A = a + Wb and B = a − Wb are",
  "A = 4 − j, B = 2 + j", "A = 4 + j, B = 2 − j", "A = 3 − j, B = 3 + j", "A = 2 + j, B = 4 − j",
  "Wb = (−j)(1 + j) = −j − j^{2} = 1 − j.\nA = 3 + (1 − j) = ==4 − j==; B = 3 − (1 − j) = ==2 + j==.", fig="dsp_bfly")
Q("The number of complex additions needed to compute a 128-point DFT using the radix-2 FFT algorithm is",
  "896", "448", "16 256", "1792",
  "Complex additions = N log_{2}N = 128 × 7 = ==896== (each of the 7 stages has 64 butterflies with 2 additions each).\n• Direct DFT needs N(N − 1) = 16 256 additions; complex multiplications by FFT = (N/2) log_{2}N = 448.")
Q("Two finite sequences of lengths 6 and 4 are linearly convolved. The length of the result, and hence the minimum DFT size needed to obtain it by circular convolution, is",
  "9", "10", "24", "6",
  "Length = N_{1} + N_{2} − 1 = 6 + 4 − 1 = ==9==. Both sequences are zero-padded to N ≥ 9 to avoid time aliasing.")
Q("A causal digital filter has the pole-zero plot shown (two poles at 0.5 ± j0.5, a double zero at z = −1). The filter is",
  "Stable and low-pass", "Unstable and low-pass", "Stable and high-pass", "Marginally stable and band-pass",
  "|p| = √(0.5^{2} + 0.5^{2}) = 0.707 < 1 → ==stable==.\nZeros at z = −1 (ω = π) kill high frequencies → ==low-pass==.", fig="dsp_pz")
Q("The FIR filter shown has the impulse response h(n) = {0.25, 0.5, 0.25}. Its group delay is",
  "1 sample", "2 samples", "0.5 sample", "3 samples",
  "h(n) is symmetric → linear phase with delay (N − 1)/2 = (3 − 1)/2 = ==1 sample==.\n• H(e^{jω}) = e^{−jω}(0.5 + 0.5 cos ω): DC gain 1, zero at ω = π (low-pass).", fig="dsp_fir")
Q("A third-order Butterworth low-pass filter has a cut-off frequency Ω_{c}. Its attenuation at Ω = 2Ω_{c} is about",
  "18 dB", "9 dB", "12 dB", "6 dB",
  "|H|^{2} = 1/[1 + (Ω/Ω_{c})^{2N}] → attenuation = 10 log(1 + 2^{6}) = 10 log 65 = ==18.1 dB==.\n• Roll-off = 20N dB/decade (6N dB/octave).")
Q("The impulse invariance method of IIR filter design is NOT suitable for high-pass filters because",
  "The analog response is not band-limited, so aliasing distorts the digital response", "It always gives unstable filters", "It needs a very long impulse response", "It cannot map poles to the z-plane",
  "Impulse invariance samples h_{a}(t); the digital response is a sum of shifted analog responses → ==aliasing== unless the analog filter is band-limited (good only for low-pass and band-pass). Bilinear transformation avoids aliasing.")
Q("The energy of the signal x(n) = (0.5)^{n} u(n) is",
  "4/3", "2", "Infinite", "1",
  "E = Σ (0.25)^{n} for n = 0 to ∞ = 1/(1 − 0.25) = ==4/3==. It is an energy signal (power = 0).")
Q("The fundamental period of the discrete-time signal x(n) = cos(0.3πn) is",
  "20", "6.67", "10", "3",
  "N = 2πk/ω_{0} = 2πk/0.3π = 20k/3 → smallest integer for k = 3 → ==N = 20==.\n• A discrete sinusoid is periodic only if ω_{0}/2π is rational.")
Q("Among the rectangular, Hanning, Hamming and Blackman windows used in FIR filter design, the one with the widest main lobe (and lowest side lobes) is the",
  "Blackman window", "Rectangular window", "Hanning window", "Hamming window",
  "Main-lobe width: rectangular 4π/N, Hanning and Hamming 8π/N, ==Blackman 12π/N==; Blackman also has the lowest side lobes (about −58 dB), so the widest transition band.")

# ============================================================ 4. Communication
section("Communication Systems")
Q("A music signal band-limited to 15 kHz is sampled at a rate 20 % higher than the Nyquist rate, and each sample is coded into 16 bits. The bit rate is",
  "576 kbps", "480 kbps", "240 kbps", "288 kbps",
  "Nyquist rate = 30 kHz → f_{s} = 1.2 × 30 = 36 kHz.\nBit rate = 36 000 × 16 = ==576 kbps==.")
Q("For a full-scale sinusoidal input, the minimum number of bits per sample needed in a PCM system to obtain a signal-to-quantisation-noise ratio of at least 50 dB is",
  "9", "8", "10", "7",
  "SQNR = 1.76 + 6.02n dB. n = 8 → 49.9 dB (just short); n = ==9== → 55.9 dB.\n• Each extra bit adds about 6 dB.")
Q("A binary PCM signal has a bit rate of 64 kbps. The minimum (Nyquist) transmission bandwidth needed is",
  "32 kHz", "64 kHz", "128 kHz", "8 kHz",
  "Minimum bandwidth B = R_{b}/2 = 64/2 = ==32 kHz== (ideal Nyquist pulse shaping).")
Q("An 8-bit uniform quantiser covers the range −5 V to +5 V. The maximum quantisation error is about",
  "19.5 mV", "39 mV", "78 mV", "9.8 mV",
  "Step Δ = 10/2^{8} = 39 mV → maximum error = Δ/2 = ==19.5 mV==.\n• Quantisation noise power = Δ^{2}/12.")
Q("In the A-law companding used in PCM systems of India and Europe, the value of A is",
  "87.6", "255", "100", "1",
  "A-law: ==A = 87.6== (E1 systems). μ-law with μ = 255 is used in North America and Japan.\n• Companding improves SQNR for weak signals.")
Q("A delta modulator produces the staircase shown. The maximum amplitude of a 1 kHz sinusoid that it can follow without slope overload is about",
  "3.18 V", "20 V", "1.59 V", "6.37 V",
  "Maximum slope that can be tracked = Δ/T_{s} = 0.25/12.5 μs = 20 000 V/s.\nFor A sin 2πft: maximum slope = 2πfA ≤ 20 000 → A ≤ 20 000/(2π × 1000) = ==3.18 V==.\n• Larger amplitude → slope overload; too large a step → granular noise.", fig="c_dm")
Q("Compared with linear delta modulation, adaptive delta modulation",
  "Reduces both slope-overload distortion and granular noise, giving a wider dynamic range", "Uses many bits per sample", "Needs no integrator in the receiver", "Has a fixed step size",
  "The step size grows during steep slopes and shrinks during flat portions → ==both distortions are reduced== at the same bit rate.")
Q("Delta modulation can be regarded as a special case of",
  "DPCM using only 1 bit per sample", "PAM", "FDM", "Amplitude modulation",
  "DM quantises the difference between the sample and its prediction into ==one bit== (±Δ) — a 1-bit DPCM system with a high sampling rate.")
Q("Ten voice channels, each sampled at 8 kHz and coded into 8 bits, are time-division multiplexed. One framing bit is added per frame. The line bit rate is",
  "648 kbps", "640 kbps", "720 kbps", "80 kbps",
  "Bits per frame = 10 × 8 + 1 = 81; frames per second = 8000.\nRate = 81 × 8000 = ==648 kbps==.")
Q("The E1 (PCM-30) digital multiplex standard used in India carries",
  "32 time slots at 2.048 Mbps", "24 channels at 1.544 Mbps", "12 channels at 64 kbps", "64 channels at 4.096 Mbps",
  "E1 = 32 × 64 kbps = ==2.048 Mbps== (30 voice + 2 for framing and signalling). T1 (North America) = 24 channels, 1.544 Mbps.")
Q("Eight SSB voice channels, each 4 kHz wide, are frequency-division multiplexed with a 1 kHz guard band between adjacent channels. The total bandwidth is",
  "39 kHz", "32 kHz", "40 kHz", "72 kHz",
  "8 channels → 7 guard bands: 8 × 4 + 7 × 1 = ==39 kHz==.\n• DSB channels would need 8 kHz each.")
Q("In the TDM scheme shown, the four message signals are each sampled at 8 kHz by the rotating commutator. The time slot available for each sample is",
  "31.25 μs", "125 μs", "62.5 μs", "7.8 μs",
  "Frame time = 1/8 kHz = 125 μs, shared by 4 channels → slot = 125/4 = ==31.25 μs==.", fig="c_tdm")
Q("The network shown, in which all stations share a single cable with terminators at both ends, uses the",
  "Bus topology", "Ring topology", "Star topology", "Mesh topology",
  "A single backbone with drop lines → ==bus topology==. It is cheap and easy to install, but a break in the main cable stops the whole network.", fig="c_bus")
Q("A fully connected mesh network has 8 nodes. The number of links and the number of I/O ports needed at each node are",
  "28 links, 7 ports", "56 links, 8 ports", "28 links, 8 ports", "16 links, 2 ports",
  "Links = n(n − 1)/2 = 8 × 7/2 = ==28==; each node connects to the other ==7==.")
Q("In the OSI reference model, encryption, compression and translation of data formats are functions of the",
  "Presentation layer", "Session layer", "Transport layer", "Data link layer",
  "Layer 6, the ==presentation layer==, takes care of syntax and semantics: encoding, encryption and compression.")
Q("In the OSI reference model, end-to-end (process-to-process) delivery, segmentation and port addressing are handled by the",
  "Transport layer", "Network layer", "Physical layer", "Application layer",
  "Layer 4, the ==transport layer== (TCP/UDP), provides reliable end-to-end delivery, flow and error control between processes.")
Q("Dialog control and synchronisation (inserting check-points in a long data transfer) are functions of the OSI",
  "Session layer", "Presentation layer", "Network layer", "Physical layer",
  "Layer 5, the ==session layer==, establishes, maintains and synchronises the dialog between applications.")
Q("The correct match of networking device to the OSI layer at which it works is",
  "Hub – physical, switch – data link, router – network", "Hub – network, switch – physical, router – data link", "Hub – data link, switch – network, router – physical", "Hub – transport, switch – session, router – application",
  "==Hub (repeater) → layer 1; switch (bridge) → layer 2 (MAC address); router → layer 3 (IP address)==; gateway can work up to layer 7.")
Q("A major advantage of PCM over analog transmission on long routes is that",
  "Regenerative repeaters remove noise at each stage, so noise does not accumulate", "It needs less bandwidth", "It has no quantisation noise", "No synchronisation is needed",
  "Each repeater only decides 1 or 0 and sends a ==fresh, noise-free pulse==; analog repeaters amplify the noise along with the signal.")
Q("A 5 kHz sinusoid is sampled at 8 kHz and the samples are passed through an ideal low-pass filter of cut-off 4 kHz. The output frequency is",
  "3 kHz", "5 kHz", "13 kHz", "1 kHz",
  "f_{s} < 2f → aliasing. The image at f_{s} − f = 8 − 5 = ==3 kHz== falls in the pass band.")
Q("In statistical (asynchronous) TDM, time slots are",
  "Allotted dynamically only to inputs that have data to send", "Fixed for every input even when it is idle", "Divided into frequency bands", "Used only for analog signals",
  "Statistical TDM ==assigns slots on demand==, so the link capacity can be less than the sum of input rates; each slot carries an address.")
Q("In a token-ring network,",
  "A station may transmit only when it holds the token, which circulates from node to node", "All stations transmit at the same time", "Every station is linked to every other station", "A central hub switches every frame",
  "The ==token passes around the ring==; only the holder transmits, so there are no collisions.")

# ============================================================ 5. Renewable Energy
section("Renewable Energy & Storage")
Q("The I–V characteristic of a PV module is shown, P being the maximum power point. The maximum power and the fill factor of the module are about",
  "84 W and 0.75", "112 W and 1.0", "84 W and 0.81", "91 W and 0.75",
  "P_{max} = 17.5 × 4.8 = ==84 W==.\nFF = P_{max}/(V_{oc} I_{sc}) = 84/(21.6 × 5.2) = 84/112.3 = ==0.75==.\n• A good crystalline silicon module has FF ≈ 0.7–0.8.", fig="r_iv")
Q("The PV module whose I–V curve is shown has an area of 0.6 m^{2}. Under 1000 W/m^{2} its conversion efficiency at the maximum power point is about",
  "14 %", "18.7 %", "8.4 %", "12 %",
  "Input power = 1000 × 0.6 = 600 W. η = 84/600 = ==14 %==.", fig="r_iv")
Q("The PV array shown has 3 parallel strings of 4 series modules. The array voltage, current and power at the maximum power point are",
  "120 V, 24 A, 2.88 kW", "90 V, 32 A, 2.88 kW", "120 V, 8 A, 0.96 kW", "360 V, 8 A, 2.88 kW",
  "Series adds voltage: 4 × 30 = ==120 V==. Parallel adds current: 3 × 8 = ==24 A==. P = 120 × 24 = ==2.88 kW== (12 modules × 240 W).", fig="r_array")
Q("The annual wind-speed data of a site is shown as a histogram. The mean wind speed is about",
  "6.7 m/s", "7.0 m/s", "6.0 m/s", "7.5 m/s",
  "Total hours = 2000 + 3000 + 2500 + 1260 = 8760.\nMean = (4 × 2000 + 6 × 3000 + 8 × 2500 + 10 × 1260)/8760 = 58 600/8760 = ==6.69 m/s==.", fig="r_windhist")
Q("For the wind data shown (air density 1.2 kg/m^{3}), the average wind power density at the site is about",
  "227 W/m^{2}", "180 W/m^{2}", "300 W/m^{2}", "113 W/m^{2}",
  "Average of v^{3} = (64 × 2000 + 216 × 3000 + 512 × 2500 + 1000 × 1260)/8760 = 3 316 000/8760 = 378.5.\nP/A = ½ρ × 378.5 = 0.6 × 378.5 = ==227 W/m^{2}==.\nTip: Using the mean speed gives only 0.6 × 6.69^{3} ≈ 180 W/m^{2} — power must be averaged from v^{3}, not from the mean speed.", fig="r_windhist")
Q("The polarisation (V–I) curve of a fuel cell is shown. The steep fall of voltage in region Z at high current density is caused mainly by",
  "Concentration (mass-transport) losses", "Activation losses", "Ohmic losses", "Fuel crossover",
  "Region X: activation loss (slow electrode reactions). Region Y: ohmic loss (linear). Region Z: ==concentration loss== — reactants cannot reach the electrodes fast enough.", fig="r_fc")
Q("The extraterrestrial solar spectrum is shown with three bands X (below 0.38 μm), Y (0.38–0.78 μm) and Z (above 0.78 μm). The share of the total solar energy in band Y is about",
  "45 %", "7 %", "90 %", "20 %",
  "Approximate shares: ultraviolet (X) ≈ 7 %, ==visible (Y) ≈ 45 %==, infrared (Z) ≈ 48 %.\n• The spectrum peaks near 0.48–0.5 μm (sun ≈ 5800 K black body).", fig="r_spec")
Q("In the layout of the micro-hydel scheme shown, the pipe marked X that carries water from the forebay to the turbine is the",
  "Penstock", "Spillway", "Draft tube", "Tail race",
  "The ==penstock== is the pressure pipe from the forebay to the turbine. The tail race carries water away; the spillway passes flood water.", fig="r_hydro")
Q("Four 12 V, 150 Ah batteries are connected as shown (two in series, two such strings in parallel). The bank voltage, capacity and stored energy are",
  "24 V, 300 Ah, 7.2 kWh", "48 V, 150 Ah, 7.2 kWh", "12 V, 600 Ah, 7.2 kWh", "24 V, 150 Ah, 3.6 kWh",
  "Series → 24 V; two strings in parallel → 300 Ah. Energy = 24 × 300 = ==7.2 kWh== (= 4 × 12 × 150 Wh).", fig="r_batt")
Q("Silicon has a band gap of 1.12 eV. The longest wavelength of light that can create electron–hole pairs in a silicon solar cell is about",
  "1.11 μm", "0.87 μm", "0.55 μm", "1.55 μm",
  "λ_{max} (μm) = 1.24/E_{g} (eV) = 1.24/1.12 = ==1.11 μm==. Longer wavelengths pass through without generating carriers.")
Q("The solar declination on 21 June (summer solstice) is about",
  "+23.45°", "0°", "−23.45°", "+45°",
  "Declination varies from +23.45° (21 June) to −23.45° (22 December); it is 0° at the equinoxes (21 March, 23 September). Value on 21 June: ==+23.45°==.")
Q("When the sun is at a zenith angle of 60°, the air mass is",
  "2", "1.5", "1.15", "0.5",
  "AM = 1/cos θ_{z} = 1/cos 60° = ==2==.\n• AM 1.5 (θ_{z} ≈ 48°) is used for the standard test conditions of PV modules.")
Q("A pyranometer has a sensitivity of 10 μV per W/m^{2}. If its output is 8 mV, the global solar irradiance is",
  "800 W/m^{2}", "80 W/m^{2}", "8000 W/m^{2}", "1250 W/m^{2}",
  "G = 8000 μV/(10 μV per W/m^{2}) = ==800 W/m^{2}==.")
Q("Because the earth's orbit is elliptical, the extraterrestrial solar radiation received during the year varies by about",
  "±3.3 %", "±25 %", "±0.1 %", "±50 %",
  "The earth–sun distance changes by about ±1.7 %; radiation ∝ 1/d^{2} → about ==±3.3 %== (maximum in early January).")
Q("A 36-cell silicon PV module operates at 45 °C instead of 25 °C. If V_{oc} of each cell falls by 2.2 mV/°C, the fall in the module open-circuit voltage is about",
  "1.58 V", "0.044 V", "0.79 V", "3.17 V",
  "ΔV = 36 × 2.2 mV × 20 = ==1.58 V==.\n• V_{oc} falls with temperature while I_{sc} rises slightly; net power falls ≈ 0.4–0.5 %/°C.")
Q("A stand-alone PV system must supply 1.2 kWh per day with 2 days of autonomy from a 12 V battery bank allowed to discharge to 50 % depth of discharge. The required battery capacity is",
  "400 Ah", "200 Ah", "100 Ah", "800 Ah",
  "Energy to store = 1.2 × 2 = 2.4 kWh; with 50 % DoD → 4.8 kWh.\nCapacity = 4800/12 = ==400 Ah==.")
Q("A micro-hydel plant must give 50 kW from a net head of 40 m with an overall efficiency of 80 %. The water flow needed is about",
  "0.16 m^{3}/s", "0.13 m^{3}/s", "1.56 m^{3}/s", "0.20 m^{3}/s",
  "P = ρgQHη → Q = 50 000/(1000 × 9.81 × 40 × 0.8) = ==0.159 m^{3}/s==.")
Q("For a micro-hydel site with a very low head (a few metres) and a large discharge, the most suitable turbine is the",
  "Kaplan (propeller) turbine", "Pelton wheel", "Turgo impulse turbine", "Francis turbine",
  "Low head, large flow → ==Kaplan/propeller== (axial-flow reaction turbine). High head, small flow → Pelton; medium head → Francis or cross-flow.")
Q("A run-of-river micro-hydel scheme",
  "Has little or no storage, so its output follows the river flow", "Stores water for many months", "Pumps water back during the night", "Uses sea tides",
  "Run-of-river plants ==divert part of the flow without a large reservoir==; output varies with season.")
Q("A 2 MW wind turbine operates at an annual capacity factor of 30 %. The energy it generates in a year is about",
  "5256 MWh", "17 520 MWh", "1752 MWh", "6000 MWh",
  "E = 2 MW × 8760 h × 0.3 = ==5256 MWh==.")
Q("The wind at heights of about 1 km and above, which flows parallel to the isobars and is not affected by surface friction, is called the",
  "Geostrophic wind", "Sea breeze", "Katabatic wind", "Land breeze",
  "Above the boundary layer the pressure-gradient and Coriolis forces balance → ==geostrophic wind==. Near the ground, friction reduces wind speed (wind shear).")
Q("The wind speed at 10 m height is 5 m/s. Using the power law with exponent 1/7, the wind speed at a hub height of 80 m is about",
  "6.7 m/s", "40 m/s", "5.0 m/s", "7.9 m/s",
  "v_{2} = v_{1}(h_{2}/h_{1})^{α} = 5 × 8^{1/7} = 5 × 1.346 = ==6.73 m/s== → power rises by 1.346^{3} ≈ 2.4 times.")
Q("For wind-farm site selection, the surface with the lowest roughness (least reduction of wind speed near the ground) is",
  "Open sea", "City centre", "Forest", "Village with scattered trees",
  "==Open sea== has a very small roughness length (≈ 0.0002 m), giving high and steady winds at low heights — one reason for offshore wind farms.")
Q("In a variable-speed wind turbine with a permanent-magnet synchronous generator connected to the grid through a back-to-back (full-scale) converter, the converter must be rated for about",
  "100 % of the generator rating", "25–30 % of the generator rating", "5 % of the generator rating", "50 % of the generator rating",
  "All the generated power flows through the converter, so it is rated for ==100 %==. In return the generator is fully decoupled from the grid: wide speed range, full reactive-power control and good fault ride-through.\n• DFIG: only the slip power passes through a converter of about 30 % rating.")
Q("In passive stall control of a fixed-pitch wind turbine,",
  "The blade profile is designed so that above rated wind speed the flow separates from the blade and limits the power", "The blades are rotated by a hydraulic system", "The nacelle is turned away from the wind", "An electronic converter limits the current",
  "Above rated speed the angle of attack rises and the ==blade stalls automatically==; there are no moving parts, but power control is less precise than pitch control.")
Q("The Rayleigh distribution, often used to model wind-speed data, is a Weibull distribution with shape factor k equal to",
  "2", "1", "3", "0.5",
  "Rayleigh = Weibull with ==k = 2==; it needs only the mean wind speed. Higher k means less variation in wind speed.")
Q("The fuel cell that uses an aqueous potassium hydroxide (KOH) electrolyte and was used in space missions is the",
  "Alkaline fuel cell (AFC)", "Solid oxide fuel cell", "Molten carbonate fuel cell", "Phosphoric acid fuel cell",
  "==AFC== (KOH electrolyte, 60–90 °C) powered the Apollo and space-shuttle missions; it needs pure H_{2} and O_{2} because CO_{2} poisons the electrolyte.")
Q("The phosphoric acid fuel cell (PAFC) operates at about",
  "200 °C", "80 °C", "650 °C", "1000 °C",
  "PAFC ≈ ==150–220 °C== (first commercial fuel cell, used for stationary power). PEMFC ≈ 80 °C, MCFC ≈ 650 °C, SOFC ≈ 800–1000 °C.")
Q("The efficiency of a fuel cell can be higher than that of a heat engine because",
  "It converts chemical energy directly into electricity and is not limited by the Carnot efficiency", "It burns the fuel at a very high temperature", "It uses no electrolyte", "It stores energy like a battery",
  "There is no heat-to-work conversion step, so the ==Carnot limit does not apply==; ideal efficiency = ΔG/ΔH (≈ 83 % for H_{2}–O_{2}).")
Q("A fuel cell stack of 100 cells in series operates at 0.65 V per cell and delivers 5 kW. The stack current is about",
  "76.9 A", "7.7 A", "65 A", "50 A",
  "Stack voltage = 100 × 0.65 = 65 V → I = 5000/65 = ==76.9 A==.")
Q("A battery takes 120 Ah during charging and gives 100 Ah during the following discharge. Its ampere-hour efficiency is about",
  "83.3 %", "120 %", "20 %", "16.7 %",
  "Ah efficiency = output Ah/input Ah = 100/120 = ==83.3 %==. Watt-hour efficiency is lower because the charging voltage is higher than the discharge voltage.")
Q("The specific gravity of the electrolyte of a fully charged lead-acid cell is about",
  "1.28", "1.00", "1.85", "1.12",
  "Fully charged ≈ ==1.28==; fully discharged ≈ 1.12 (sulphuric acid is used up forming PbSO_{4} and water). A hydrometer measures the state of charge.")
Q("A 48 V, 100 Ah battery is used with a maximum depth of discharge of 80 %. The usable energy is",
  "3.84 kWh", "4.8 kWh", "0.96 kWh", "38.4 kWh",
  "Usable energy = 48 × 100 × 0.8 = ==3840 Wh==.")
Q("Six supercapacitor cells, each rated 2.7 V and 600 F, are connected in series. The module rating is",
  "16.2 V, 100 F", "2.7 V, 3600 F", "16.2 V, 3600 F", "2.7 V, 100 F",
  "Series: V = 6 × 2.7 = ==16.2 V==; C = 600/6 = ==100 F==. Energy = ½ × 100 × 16.2^{2} ≈ 13.1 kJ (same as 6 × ½ × 600 × 2.7^{2}).\n• Balancing circuits keep cell voltages equal in a series string.")
Q("A supercapacitor is discharged from its rated voltage V to V/2. The fraction of its stored energy that is used is",
  "75 %", "50 %", "25 %", "100 %",
  "E ∝ V^{2}: energy left = (1/2)^{2} = 25 % → ==75 %== delivered. A DC-DC converter is used because the voltage falls during discharge.")
Q("At a given instant the beam (direct) normal irradiance is 800 W/m^{2}, the zenith angle is 30° and the diffuse irradiance is 150 W/m^{2}. The global irradiance on a horizontal surface is about",
  "843 W/m^{2}", "950 W/m^{2}", "550 W/m^{2}", "693 W/m^{2}",
  "G = I_{b} cos θ_{z} + I_{d} = 800 × 0.866 + 150 = 692.8 + 150 = ==843 W/m^{2}==.")
Q("In an illuminated p-n junction solar cell, the photo-generated electrons and holes are separated mainly by",
  "The built-in electric field of the depletion region", "An external battery", "The magnetic field of the earth", "Thermal diffusion only",
  "The ==built-in field== sweeps electrons to the n side and holes to the p side, producing the photocurrent and the open-circuit voltage.")
Q("The fill factor of a solar cell improves when",
  "Its series resistance decreases and its shunt resistance increases", "Its series resistance increases", "Its shunt resistance decreases", "Its temperature increases",
  "Low R_{s} and high R_{sh} make the I–V curve more 'square' → ==higher fill factor==.")
Q("Hot-spot heating in a PV module occurs when",
  "A shaded cell in a series string is forced into reverse bias and dissipates the power of the other cells", "All cells are equally illuminated", "The module operates at open circuit", "The module is cooled by wind",
  "The shaded cell ==acts as a load==; the bypass diode limits the reverse voltage and prevents damage.")
Q("A three-bladed horizontal-axis wind turbine gives its maximum power coefficient at a tip-speed ratio of about",
  "6 to 8", "1", "15 to 20", "0.5",
  "Modern three-bladed rotors work best at ==λ ≈ 6–8==; multi-blade water-pumping rotors work at λ ≈ 1 with high starting torque.")
Q("The battery management system (BMS) of a lithium-ion battery pack mainly performs",
  "Cell voltage monitoring, cell balancing, state-of-charge estimation and protection", "Only charging at constant voltage", "Topping up of the electrolyte", "Conversion of AC to DC for the load",
  "Li-ion cells can be damaged (even catch fire) by over-charge, over-discharge or over-temperature, so the ==BMS monitors, balances and protects== each cell.")
Q("Compared with a nickel–cadmium battery, a nickel–metal hydride battery",
  "Has higher energy density and contains no toxic cadmium", "Has a much lower energy density", "Uses a lead electrode", "Cannot be recharged",
  "NiMH replaces the cadmium electrode by a ==hydrogen-absorbing alloy== → about 30–40 % more capacity and environment friendly, with a smaller memory effect.")
Q("A typical supercapacitor can be charged and discharged about",
  "Hundreds of thousands to a million times", "Only a few hundred times", "Only once", "About 2000 times like a lead-acid battery",
  "No chemical reaction occurs in an electric double-layer capacitor, so its cycle life is ==10^{5}–10^{6} cycles==.")
Q("Which one of the following is NOT derived from solar energy?",
  "Tidal energy", "Wind energy", "Biomass energy", "Hydro energy",
  "Wind (uneven heating), biomass (photosynthesis) and hydro (evaporation and rain) come from the sun; ==tidal energy== comes from the gravitational pull of the moon and the sun.")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsc3", os.path.join(_here, "figs-combined-03.py"))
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
  "id": "tnpsc-ae-combined-03", "exam": "TNPSC AE",
  "title": "Combined Subject Test 3 – Measurements, Power Electronics, Processors, Communication & Renewable Energy",
  "duration": 180, "negativeFraction": 0, "answerNotKnown": True,
  "instructions": [
    "This combined test covers Measurements & Instrumentation, Power Electronics & Drives, Digital Processors & DSP, Communication and Renewable Energy, designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus, to give you the actual exam experience.",
    "200 questions · 300 marks · 3 hours. Each question carries 1½ marks. There is no negative marking.",
    "Each question has options (A) to (D) and (E) Answer not known.",
    "Keep calm and be patient. Read each question carefully, understand it, and then give your answer. All the best!"
  ],
  "sections": sections
}
out = ("// TNPSC AE (Electrical) Combined Subject Test 3 – Measurements + Power Electronics + Processors & DSP + Communication + Renewable Energy.\n"
       "// Generated by tools/gen-tnpsc-ae-combined-03.py; edit the generator, not this file.\n"
       "(window.TEST_DATA = window.TEST_DATA || {})[\"tnpsc-ae-combined-03\"] = "
       + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
open(sys.argv[1], "w", encoding="utf-8").write(out)
