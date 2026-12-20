# Generates the five Analog Electronics chapter-wise tests (Level 1) of Analog and Digital Electronics:
#   data/tnpsc-ae-analog-ch1.js … ch5.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit VII — Analog Electronics part.
# New questions in the exam's style (easy, calculator-free numericals + short theory + figure questions), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-analog-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))


# ============================================================ Chapter 1
chapter(1, "Semiconductor Devices: PN Junction, Diodes, BJT & FET",
        "semiconductor basics, PN junction, diodes, Zener, photodiode, LED, varactor, Schottky diode, BJT, JFET and MOSFET")

Q("In the circuit shown, the silicon diode has a cut-in voltage of 0.7 V. The current I is",
  "5 mA", "5.7 mA", "6.4 mA", "4.3 mA",
  "The diode is forward biased, so it drops 0.7 V.\n"
  "I = (5.7 − 0.7)/1 kΩ = 5/1 kΩ = ==5 mA==.\n"
  "Tip: Always subtract the cut-in voltage first, then apply Ohm's law.\n"
  "• Si diode drop ≈ 0.7 V, Ge diode drop ≈ 0.3 V\n• I = (V − V_{γ})/R", fig="s_diode")

Q("In the circuit shown, D₁ is a germanium diode (0.3 V) and D₂ is a silicon diode (0.7 V). The current through D₂ is",
  "zero", "9.3 mA", "4.85 mA", "9.7 mA",
  "Both diodes are in parallel. The germanium diode turns ON first at 0.3 V and holds the voltage across both at 0.3 V.\n"
  "0.3 V is below the 0.7 V cut-in of silicon, so D₂ stays OFF → current in D₂ = ==zero==.\n"
  "All the current flows through D₁: (10 − 0.3)/1 kΩ = 9.7 mA.\n"
  "• Parallel diodes: the one with the lower cut-in voltage conducts\n• It clamps the voltage and keeps the other diode OFF", fig="s_two")

Q("The V–I characteristic of a diode is shown. The diode is operated in the region marked X when it is used as a",
  "voltage regulator (reference)", "rectifier", "light-emitting indicator", "varactor for tuning",
  "Region X is the reverse breakdown region, where the voltage stays almost constant (about 6.2 V) over a wide range of current.\n"
  "A Zener diode works here as a ==voltage regulator / reference==.\n"
  "• Rectifier → forward and reverse regions (below breakdown)\n• Varactor → reverse bias below breakdown\n• Zener → reverse breakdown region", fig="s_vi")

Q("The transfer characteristic of an n-channel JFET is shown (I_{DSS} = 10 mA, V_{P} = −5 V). At V_{GS} = −1 V, the drain current is",
  "6.4 mA", "8 mA", "4 mA", "3.2 mA",
  "Shockley's equation: I_{D} = I_{DSS}(1 − V_{GS}/V_{P})^{2}\n"
  "= 10 (1 − 1/5)^{2} = 10 × (0.8)^{2} = 10 × 0.64 = ==6.4 mA==.\n"
  "• I_{D} = I_{DSS} at V_{GS} = 0\n• I_{D} = 0 at V_{GS} = V_{P} (pinch-off)\n• The curve is a square law (parabola)", fig="s_jfet")

Q("For the transistor shown, I_{B} = 50 μA and I_{E} = 5.05 mA. The DC current gain β of the transistor is",
  "100", "101", "99", "0.99",
  "I_{C} = I_{E} − I_{B} = 5.05 − 0.05 = 5 mA.\n"
  "β = I_{C}/I_{B} = 5 mA/50 μA = ==100==.\n"
  "• I_{E} = I_{B} + I_{C}\n• β = I_{C}/I_{B}, α = I_{C}/I_{E}", fig="s_bjt")

Q("A 9 V Zener diode has a maximum power rating of 0.45 W. The maximum Zener current it can safely carry is",
  "50 mA", "20 mA", "4.05 mA", "500 mA",
  "P_{Z(max)} = V_{Z} × I_{Z(max)}\n"
  "I_{Z(max)} = 0.45/9 = ==0.05 A = 50 mA==.\n"
  "• P_{Z} = V_{Z} I_{Z}\n• Above I_{Z(max)} the diode overheats and fails")

Q("The reverse saturation current of a diode is 10 nA at 25 °C. Its value at 45 °C will be about",
  "40 nA", "20 nA", "80 nA", "30 nA",
  "The reverse saturation current roughly doubles for every 10 °C rise.\n"
  "25 → 35 °C: 20 nA; 35 → 45 °C: ==40 nA==.\n"
  "• I_{0}(T₂) = I_{0}(T₁) × 2^{(T₂ − T₁)/10}\n• This rise of leakage with heat can cause thermal runaway")

Q("In a transistor, the emitter current is 8 mA and the collector current is 7.92 mA. The common-base current gain α is",
  "0.99", "0.98", "99", "0.01",
  "α = I_{C}/I_{E} = 7.92/8 = ==0.99==.\n"
  "(Here I_{B} = 0.08 mA and β = 7.92/0.08 = 99.)\n"
  "• α is always slightly less than 1\n• β = α/(1 − α), α = β/(1 + β)")

Q("A transistor has a common-emitter current gain β = 200. Its common-base current gain α is about",
  "0.995", "0.5", "0.95", "1.005",
  "α = β/(1 + β) = 200/201 ≈ ==0.995==.\n"
  "• Large β → α very close to 1\n• α can never exceed 1")

Q("A transistor has a collector–base leakage current I_{CBO} = 1 μA and β = 49. Its collector–emitter leakage current I_{CEO} is",
  "50 μA", "49 μA", "1 μA", "48 μA",
  "I_{CEO} = (1 + β) I_{CBO} = (1 + 49) × 1 μA = ==50 μA==.\n"
  "• I_{CEO} ≫ I_{CBO}\n• Leakage rises with temperature, which can lead to thermal runaway")

Q("An LED is made of a material whose band gap is 2 eV. The wavelength of the light it emits is about",
  "0.62 μm", "1.24 μm", "2.48 μm", "0.31 μm",
  "λ (μm) = 1.24/E_{g} (eV) = 1.24/2 = ==0.62 μm== (orange–red light).\n"
  "• λ(μm) = 1.24/E_{g}(eV)\n• Larger band gap → shorter wavelength")

Q("An n-type silicon sample has an electron concentration of 10^{16} cm^{−3}. If the intrinsic concentration is 10^{10} cm^{−3}, the hole concentration is",
  "10^{4} cm^{−3}", "10^{6} cm^{−3}", "10^{10} cm^{−3}", "10^{26} cm^{−3}",
  "Mass-action law: n × p = n_{i}^{2}\n"
  "p = (10^{10})^{2}/10^{16} = 10^{20}/10^{16} = ==10^{4} cm^{−3}==.\n"
  "• n p = n_{i}^{2} at equilibrium\n• Doping increases majority carriers and reduces minority carriers")

Q("A varactor diode has a capacitance of 20 pF at a reverse voltage of 4 V. Taking C ∝ 1/√V_{R}, its capacitance at 16 V reverse voltage is",
  "10 pF", "5 pF", "40 pF", "80 pF",
  "C₂ = C₁ √(V₁/V₂) = 20 × √(4/16) = 20 × ½ = ==10 pF==.\n"
  "• Higher reverse voltage → wider depletion layer → smaller capacitance\n• Varactors are used for electronic tuning")

Q("When the base current of a transistor is increased from 20 μA to 40 μA, the collector current rises from 2 mA to 4.2 mA. The AC current gain β_{ac} is",
  "110", "100", "105", "210",
  "β_{ac} = ΔI_{C}/ΔI_{B} = (4.2 − 2)/(40 − 20) μA = 2.2 mA/20 μA = ==110==.\n"
  "• β_{dc} = I_{C}/I_{B}\n• β_{ac} = ΔI_{C}/ΔI_{B} (used for small-signal gain)")

Q("An n-channel enhancement MOSFET has a threshold voltage of 2 V. With V_{GS} = 1.5 V and V_{DS} = 10 V, the drain current is",
  "zero", "maximum", "equal to I_{DSS}", "decided only by V_{DS}",
  "An enhancement MOSFET has no channel until V_{GS} exceeds V_{T}.\n"
  "Here V_{GS} = 1.5 V < V_{T} = 2 V → the device is cut off and I_{D} = ==zero==.\n"
  "• Enhancement MOSFET: normally OFF\n• In saturation: I_{D} = k(V_{GS} − V_{T})^{2}")

Q("When a PN junction is forward biased, the width of its depletion layer",
  "decreases", "increases", "remains the same", "first increases and then decreases",
  "Forward bias pushes the majority carriers towards the junction and lowers the barrier, so the depletion layer ==becomes narrower==.\n"
  "• Forward bias → narrow depletion layer, low resistance\n• Reverse bias → wide depletion layer, high resistance")

Q("The barrier potential of a germanium PN junction at room temperature is about",
  "0.3 V", "0.7 V", "1.1 V", "0.1 V",
  "Germanium → ==0.3 V==; silicon → 0.7 V.\n"
  "• Barrier potential falls by about 2.5 mV/°C rise in temperature")

Q("Pentavalent impurities such as phosphorus, arsenic and antimony added to silicon are called",
  "donor impurities", "acceptor impurities", "intrinsic impurities", "trivalent impurities",
  "Each pentavalent atom gives (donates) one free electron, so they are ==donor impurities== and produce n-type material.\n"
  "• Donor (group V) → n-type\n• Acceptor (group III: B, Al, Ga, In) → p-type")

Q("Diffusion current in a semiconductor is caused by",
  "a difference (gradient) in carrier concentration", "the applied electric field", "an external magnetic field", "the temperature of the crystal only",
  "Carriers move from a region of high concentration to low concentration → ==diffusion current==.\n"
  "Drift current is due to the applied electric field.\n"
  "• Drift ∝ electric field\n• Diffusion ∝ concentration gradient")

Q("A Zener diode with a breakdown voltage below about 5 V has a temperature coefficient that is",
  "negative", "positive", "always zero", "very large and positive",
  "Low-voltage (true Zener) breakdown has a ==negative temperature coefficient==; avalanche breakdown (above about 6 V) has a positive one.\n"
  "Diodes near 5–6 V have nearly zero temperature coefficient.\n"
  "• Zener breakdown → heavy doping, negative TC\n• Avalanche breakdown → light doping, positive TC")

Q("The 'dark current' of a photodiode is the",
  "reverse current that flows when no light falls on it", "forward current at full illumination", "current at the breakdown voltage", "current needed to switch it on",
  "With reverse bias and no light, a small leakage current flows — this is the ==dark current==.\n"
  "Light increases the reverse current in proportion to its intensity.\n"
  "• Photodiode works in reverse bias\n• Photocurrent ∝ light intensity")

Q("Silicon is not used for making LEDs mainly because",
  "it is an indirect band-gap material, so recombination energy is given out mostly as heat",
  "its band gap is too large", "it cannot be doped", "it has no free electrons at room temperature",
  "In ==indirect band-gap== materials like Si and Ge, recombination releases energy mainly as heat.\n"
  "LEDs use direct band-gap compounds such as GaAs, GaAsP and GaN.\n"
  "• LED → forward biased, light from electron–hole recombination\n• Direct band gap → efficient light emission")

Q("A Schottky diode is formed by a junction between",
  "a metal and an n-type semiconductor", "a p-type and an n-type semiconductor", "two n-type regions", "a metal and an insulator",
  "A Schottky diode uses a ==metal–semiconductor (n-type) junction==. Only majority carriers conduct, so it switches very fast and has a low forward drop (about 0.3 V).\n"
  "• No stored minority charge → very fast\n• Used in high-frequency and switching circuits")

Q("A bipolar transistor works in the cut-off region when",
  "both the emitter–base and collector–base junctions are reverse biased",
  "the emitter–base junction is forward biased and the collector–base junction is reverse biased",
  "both junctions are forward biased",
  "the emitter–base junction is reverse biased and the collector–base junction is forward biased",
  "Cut-off: ==both junctions reverse biased== → almost no collector current (switch OFF).\n"
  "• Active: EB forward, CB reverse (amplifier)\n• Saturation: both forward (switch ON)\n• As a switch, a BJT works between cut-off and saturation")

Q("In a bipolar transistor, the collector region is made physically larger than the emitter because",
  "it has to dissipate more heat", "it must be heavily doped", "it supplies the majority carriers", "it reduces the base width",
  "Most of the power (V_{CE} × I_{C}) is dissipated at the collector junction, so the collector is made ==larger to dissipate heat==.\n"
  "• Emitter → heavily doped\n• Base → thin, lightly doped\n• Collector → largest, moderately doped")

Q("In an n-channel JFET amplifier, the gate–channel junction is normally",
  "reverse biased", "forward biased", "unbiased", "in breakdown",
  "The gate is kept ==reverse biased== so that almost no gate current flows; this gives the JFET its very high input resistance.\n"
  "• JFET → voltage-controlled, unipolar device\n• Gate current ≈ 0")

Q("A depletion-type MOSFET can be operated",
  "in both the depletion and the enhancement modes", "only in the depletion mode", "only in the enhancement mode", "only with V_{GS} = 0",
  "A D-MOSFET already has a channel. Negative V_{GS} (n-channel) depletes it and positive V_{GS} enhances it, so it works in ==both modes==.\n"
  "• E-MOSFET → enhancement mode only\n• D-MOSFET → depletion and enhancement")

Q("MOSFETs are stored with their leads shorted together (or in conductive foam) because",
  "the thin gate oxide can be punctured by static charge", "the drain current may become too large", "the channel may get pinched off", "the body diode may get forward biased",
  "The gate is insulated by a very thin SiO₂ layer. Static charge on the gate can build up a high voltage and ==break down the oxide==.\n"
  "• Handle MOSFETs with antistatic precautions\n• Insulated gate → very high input resistance")

Q("Match the device with its main use: (a) Varactor diode (b) Zener diode (c) Photodiode (d) LED, with (1) light detection (2) voltage reference (3) electronic tuning (4) indicator and display.",
  "a-3, b-2, c-1, d-4", "a-2, b-3, c-1, d-4", "a-3, b-2, c-4, d-1", "a-1, b-2, c-3, d-4",
  "Varactor → tuning (variable capacitance); Zener → voltage reference; photodiode → light detection; LED → indicator/display. Answer: ==a-3, b-2, c-1, d-4==.\n"
  "• Varactor: reverse bias, C ∝ 1/√V\n• Photodiode: reverse bias; LED: forward bias")

Q("Consider the following statements about an intrinsic semiconductor: 1. The electron and hole concentrations are equal. 2. Its Fermi level lies near the middle of the band gap. 3. Its conductivity decreases as the temperature rises. Which are correct?",
  "1 and 2 only", "1 and 3 only", "2 and 3 only", "1, 2 and 3",
  "In an intrinsic semiconductor n = p = n_{i}, and the Fermi level is near the middle of the band gap. "
  "Its conductivity ==increases== with temperature (more electron–hole pairs), so statement 3 is wrong. Answer: ==1 and 2 only==.\n"
  "• Semiconductors have a negative temperature coefficient of resistance\n• n-type: E_{F} moves towards the conduction band")


# ============================================================ Chapter 2
chapter(2, "Rectifiers, Filters, Regulators, Clippers, Clampers & Multipliers",
        "half-wave and full-wave rectifiers, ripple and filters, Zener and IC voltage regulators, clippers, clampers and voltage multipliers")

Q("The output of a full-wave rectifier is shown (peak 31.4 V). The DC (average) value of the output voltage is about",
  "20 V", "10 V", "22.2 V", "31.4 V",
  "For full-wave rectification: V_{dc} = 2V_{m}/π = 2 × 31.4/3.14 = ==20 V==.\n"
  "Tip: 2/π ≈ 0.636, so V_{dc} ≈ 0.636 V_{m}.\n"
  "• Half-wave: V_{dc} = V_{m}/π\n• Full-wave: V_{dc} = 2V_{m}/π", fig="r_fw")

Q("For the Zener regulator shown, the power dissipated in the Zener diode is",
  "72 mW", "144 mW", "24 mW", "288 mW",
  "Series current I_{S} = (24 − 12)/1 kΩ = 12 mA.\n"
  "Load current I_{L} = 12 V/2 kΩ = 6 mA.\n"
  "Zener current I_{Z} = 12 − 6 = 6 mA → P_{Z} = 12 V × 6 mA = ==72 mW==.\n"
  "• I_{Z} = I_{S} − I_{L}\n• P_{Z} = V_{Z} I_{Z}", fig="r_zen")

Q("In the limiter circuit shown, each Zener has V_{Z} = 5.3 V and a forward drop of 0.7 V. For the 15 V peak input, the output swings between",
  "+6 V and −6 V", "+5.3 V and −5.3 V", "+15 V and −15 V", "+0.7 V and −0.7 V",
  "In each half-cycle one Zener breaks down (5.3 V) and the other is forward biased (0.7 V).\n"
  "Output is limited to ±(5.3 + 0.7) = ==±6 V==.\n"
  "• Back-to-back Zeners → two-level (double-ended) clipper\n• Clipping level = V_{Z} + V_{F}", fig="r_dzc")

Q("The input and output waveforms of a diode circuit are shown. The output keeps the same shape but its positive peak is held at 0 V. The circuit is a",
  "negative clamper", "positive clamper", "negative clipper", "full-wave rectifier",
  "The whole waveform is shifted down by 8 V (peak-to-peak 16 V is unchanged), so the DC level has been changed → ==negative clamper==.\n"
  "• Clamper → shifts DC level, shape and p-p value unchanged\n• Clipper → cuts off part of the waveform", fig="r_clampw")

Q("In the half-wave voltage doubler shown (15 V peak input, ideal diodes), the peak inverse voltage across each diode is",
  "30 V", "15 V", "45 V", "60 V",
  "C₁ charges to V_{m} = 15 V and C₂ to 2V_{m} = 30 V.\n"
  "Each diode must withstand ==2V_{m} = 30 V== in reverse.\n"
  "• Doubler output = 2V_{m}\n• PIV of each diode = 2V_{m}", fig="r_dbl")

Q("A half-wave rectifier has a peak input of 314 V. Neglecting diode drop, its DC output voltage is",
  "100 V", "200 V", "157 V", "222 V",
  "V_{dc} = V_{m}/π = 314/3.14 = ==100 V==.\n"
  "• Half-wave: V_{dc} = 0.318 V_{m}\n• Full-wave: V_{dc} = 0.636 V_{m}")

Q("A half-wave rectifier is supplied from the 50 Hz mains. The fundamental frequency of the ripple in its output is",
  "50 Hz", "100 Hz", "25 Hz", "150 Hz",
  "A half-wave rectifier gives one output pulse per cycle, so the ripple frequency equals the supply frequency = ==50 Hz==.\n"
  "• Half-wave: f_{r} = f\n• Full-wave: f_{r} = 2f")

Q("The output of a filtered power supply has a DC value of 20 V and an RMS ripple of 1 V. Its ripple factor is",
  "5 %", "20 %", "2 %", "0.5 %",
  "Ripple factor γ = V_{r(rms)}/V_{dc} = 1/20 = 0.05 = ==5 %==.\n"
  "• Smaller ripple factor → better filtering")

Q("A half-wave rectifier with a 500 μF capacitor filter supplies 50 mA DC from a 50 Hz supply. The peak-to-peak ripple voltage is about",
  "2 V", "1 V", "4 V", "0.5 V",
  "For half-wave: V_{r(p-p)} = I_{dc}/(f C) = 0.05/(50 × 500 × 10^{−6}) = 0.05/0.025 = ==2 V==.\n"
  "• Full-wave: V_{r(p-p)} = I_{dc}/(2fC) — half the half-wave value\n• Larger C → smaller ripple")

Q("A regulated power supply has a load regulation of 2 % and gives 15 V at full load. Its no-load output voltage is",
  "15.3 V", "15.02 V", "14.7 V", "17 V",
  "Load regulation = (V_{NL} − V_{FL})/V_{FL} → V_{NL} = V_{FL}(1 + 0.02) = 15 × 1.02 = ==15.3 V==.\n"
  "• % regulation = (V_{NL} − V_{FL})/V_{FL} × 100\n• Ideal supply → 0 %")

Q("When the input of a regulator changes by 10 V, its output changes by 50 mV. Its line regulation is",
  "5 mV/V", "0.5 mV/V", "50 mV/V", "500 mV/V",
  "Line regulation = ΔV_{out}/ΔV_{in} = 50 mV/10 V = ==5 mV/V==.\n"
  "• Line regulation → effect of input changes\n• Load regulation → effect of load changes")

Q("An IC 7809 regulator needs a dropout voltage of about 2 V. The minimum input voltage for proper regulation is about",
  "11 V", "9 V", "9.7 V", "18 V",
  "78xx gives a fixed positive output (7809 → +9 V). The input must exceed the output by the dropout voltage: 9 + 2 = ==11 V==.\n"
  "• 78xx → positive, 79xx → negative fixed regulators\n• Last two digits → output voltage")

Q("An LM317 adjustable regulator uses R₁ = 250 Ω (output to adjust) and R₂ = 1.75 kΩ (adjust to ground). Its output voltage is",
  "10 V", "8.75 V", "1.25 V", "12.5 V",
  "V_{o} = 1.25 (1 + R₂/R₁) = 1.25 × (1 + 1750/250) = 1.25 × 8 = ==10 V==.\n"
  "• LM317 reference = 1.25 V between output and adjust\n• Range about 1.25 V to 37 V")

Q("A voltage quadrupler is fed from a 12 V peak AC source. With ideal diodes and no load, its DC output is about",
  "48 V", "24 V", "36 V", "33.9 V",
  "An n-times multiplier gives n V_{m} at no load: 4 × 12 = ==48 V==.\n"
  "• Doubler 2V_{m}, tripler 3V_{m}, quadrupler 4V_{m}")

Q("A bridge rectifier (ideal diodes) has a peak secondary voltage of 50 V and feeds a 1 kΩ resistive load. The average (DC) load current is about",
  "31.8 mA", "15.9 mA", "50 mA", "35.4 mA",
  "V_{dc} = 2V_{m}/π = 2 × 50/3.14 = 31.8 V → I_{dc} = 31.8 V/1 kΩ = ==31.8 mA==.\n"
  "• Full-wave: I_{dc} = 2I_{m}/π, I_{rms} = I_{m}/√2\n• Half-wave: I_{dc} = I_{m}/π")

Q("The transformer utilisation factor (TUF) of a single-phase bridge rectifier is about",
  "0.812", "0.287", "0.672", "1.0",
  "TUF of a bridge rectifier ≈ ==0.812== — the best of the single-phase rectifiers.\n"
  "• Half-wave 0.287, centre-tap 0.672 (secondary), bridge 0.812")

Q("In a half-wave rectifier with a capacitor-input filter, the peak inverse voltage across the diode is",
  "2V_{m}", "V_{m}", "V_{m}/2", "3V_{m}",
  "The capacitor stays charged to +V_{m}; at the negative peak of the input the diode sees V_{m} + V_{m} = ==2V_{m}==.\n"
  "• Half-wave without filter: PIV = V_{m}\n• With capacitor filter: PIV = 2V_{m}")

Q("Compared with a centre-tapped full-wave rectifier, the main advantage of a bridge rectifier is that",
  "it needs no centre-tapped transformer and each diode has a PIV of only V_{m}",
  "it uses fewer diodes", "it has a lower ripple frequency", "it has no diode voltage drop",
  "A bridge works directly from an ordinary secondary, and each diode blocks only ==V_{m}== (instead of 2V_{m}).\n"
  "Its drawback is two diode drops in the conducting path.\n"
  "• Bridge → 4 diodes, PIV = V_{m}\n• Centre-tap → 2 diodes, PIV = 2V_{m}")

Q("A choke-input (inductor) filter is preferred when the load current is",
  "large", "very small", "zero", "a pulse of very short duration",
  "The ripple from an inductor filter ==decreases as the load current increases==, so it suits heavy loads.\n"
  "A capacitor filter is better for light loads.\n"
  "• Inductor → opposes change of current\n• Capacitor → opposes change of voltage")

Q("With a capacitor-input filter on a rectifier and no load connected, the DC output voltage approaches",
  "V_{m}", "0.636 V_{m}", "0.318 V_{m}", "2V_{m}",
  "With no load, the capacitor does not discharge, so it stays at the ==peak value V_{m}== and the ripple is zero.\n"
  "• As load current rises, V_{dc} falls and ripple rises")

Q("In a Zener shunt regulator with a constant input voltage, if the load current increases, the Zener current",
  "decreases", "increases", "remains the same", "becomes zero at once",
  "The series current I_{S} = (V_{in} − V_{Z})/R is fixed. Since I_{Z} = I_{S} − I_{L}, a larger load current means the Zener ==current decreases==.\n"
  "• Regulation holds as long as I_{Z} > I_{ZK} (knee current)")

Q("Compared with a shunt regulator, a series transistor regulator",
  "is more efficient, since little current is wasted in a shunt path",
  "wastes more power at light load", "cannot regulate against load changes", "needs no reference voltage",
  "In a series regulator, the control transistor carries the load current, so ==less power is wasted== than in a shunt element that always draws current.\n"
  "A shunt regulator gives inherent short-circuit protection.\n"
  "• Series → better efficiency\n• Shunt → simple, protected against short circuit")

Q("The form factor of a half-wave rectified sine wave is",
  "1.57", "1.11", "1.21", "1.41",
  "Form factor = V_{rms}/V_{avg} = (V_{m}/2)/(V_{m}/π) = π/2 = ==1.57==.\n"
  "• Full-wave: 1.11\n• Ripple factor = √(FF^{2} − 1)")

Q("A clipper circuit is also known as a",
  "limiter", "DC restorer", "voltage multiplier", "level shifter",
  "A clipper cuts off (limits) the part of the signal above or below a level, so it is called a ==limiter==.\n"
  "• Clamper → DC restorer / level shifter")

Q("For proper working of a diode clamper, the RC time constant must be",
  "much larger than the period of the input signal", "much smaller than the period", "equal to the period", "zero",
  "The capacitor must hold its charge over a full cycle, so ==RC ≫ T== (usually RC > 5T).\n"
  "• Small RC → the capacitor discharges and the output gets distorted")

Q("A clamper circuit changes the",
  "DC level of the signal, without changing its peak-to-peak value", "peak-to-peak value of the signal", "frequency of the signal", "shape of the signal",
  "A clamper only ==adds a DC shift==; the shape and peak-to-peak value stay the same.\n"
  "• Positive clamper → waveform above 0 V\n• Negative clamper → waveform below 0 V")

Q("Voltage multiplier circuits are suitable for",
  "high output voltage at low load current", "high load current at low voltage", "very good voltage regulation", "rectifying high-frequency signals only",
  "The capacitors discharge quickly when loaded, so multipliers are used where ==high voltage at very small current== is needed (e.g. CRT anode, photocopiers, ionisers).\n"
  "• Output falls and ripple rises with load")

Q("Match the circuit with its application: (a) Clamper (b) Clipper (c) Voltage multiplier (d) Zener diode, with (1) noise limiting (2) high-voltage supply for a CRT (3) DC restorer in TV receivers (4) voltage reference.",
  "a-3, b-1, c-2, d-4", "a-1, b-3, c-2, d-4", "a-3, b-1, c-4, d-2", "a-2, b-1, c-3, d-4",
  "Clamper → DC restorer; clipper → noise limiter; multiplier → high-voltage CRT supply; Zener → reference. Answer: ==a-3, b-1, c-2, d-4==.\n"
  "• Clipper limits amplitude; clamper shifts level")

Q("Consider the following statements: 1. The ripple frequency of a full-wave rectifier is twice the supply frequency. 2. The maximum efficiency of a bridge rectifier is 81.2 %. 3. A half-wave rectifier needs a centre-tapped transformer. Which are correct?",
  "1 and 2 only", "1 and 3 only", "2 and 3 only", "1, 2 and 3",
  "Statements 1 and 2 are true. A half-wave rectifier needs only one diode and an ordinary transformer; the centre-tap is needed for the two-diode full-wave rectifier. Answer: ==1 and 2 only==.\n"
  "• Half-wave efficiency 40.6 %, full-wave 81.2 %")

Q("A bleeder resistor is connected across the filter capacitor of a power supply mainly to",
  "discharge the capacitor when the supply is switched off and improve regulation",
  "increase the ripple frequency", "protect the diodes from reverse voltage", "increase the output voltage",
  "The bleeder ==discharges the capacitor safely== after switch-off and keeps a minimum load, which improves regulation.\n"
  "• Bleeder → safety + minimum load")


# ============================================================ Chapter 3
chapter(3, "Transistor Biasing, Small-Signal Amplifiers & Frequency Response",
        "BJT and FET biasing, load lines, stability, h-parameters, CE/CB/CC amplifiers, frequency response, multistage amplifiers and coupling methods")

Q("For the fixed-bias circuit shown, the collector–emitter voltage V_{CE} is",
  "8 V", "4 V", "10 V", "6 V",
  "I_{B} = (12 − 0.7)/565 kΩ = 11.3/565 kΩ = 20 μA.\n"
  "I_{C} = β I_{B} = 100 × 20 μA = 2 mA.\n"
  "V_{CE} = 12 − 2 mA × 2 kΩ = 12 − 4 = ==8 V==.\n"
  "• Fixed bias: I_{B} = (V_{CC} − V_{BE})/R_{B}\n• V_{CE} = V_{CC} − I_{C} R_{C}", fig="b_fixed")

Q("For the voltage-divider bias circuit shown, the collector–emitter voltage V_{CE} is about",
  "7.7 V", "10 V", "12.7 V", "5.4 V",
  "V_{B} = 15 × 10/(40 + 10) = 3 V → V_{E} = 3 − 0.7 = 2.3 V.\n"
  "I_{E} = 2.3 V/2.3 kΩ = 1 mA ≈ I_{C}.\n"
  "V_{CE} = 15 − 1 mA × (5 + 2.3) kΩ = 15 − 7.3 = ==7.7 V==.\n"
  "• V_{B} = V_{CC} R₂/(R₁ + R₂)\n• Voltage-divider bias is almost independent of β", fig="b_div")

Q("The frequency response of an amplifier is shown. Its bandwidth is about",
  "20 kHz", "50 Hz", "400 kHz", "37 kHz",
  "The bandwidth is measured between the −3 dB points (40 → 37 dB).\n"
  "BW = f_{H} − f_{L} = 20 000 − 50 = 19 950 Hz ≈ ==20 kHz==.\n"
  "• At f_{L} and f_{H} the gain is 3 dB below mid-band (0.707 times)\n• BW = f_{H} − f_{L}", fig="b_freq")

Q("For the common-emitter amplifier shown, the emitter resistor is not bypassed. Its voltage gain is about",
  "−10", "−100", "−0.1", "−1",
  "With an unbypassed emitter resistor (and r_{e} ≪ R_{E}): A_{v} ≈ −R_{C}/R_{E} = −5000/500 = ==−10==.\n"
  "The gain is lower but much more stable (local negative feedback).\n"
  "• A_{v} ≈ −R_{C}/R_{E} (unbypassed)\n• Bypassing R_{E} raises the gain", fig="b_re")

Q("Three amplifier stages with the gains shown are connected in cascade. The overall voltage gain (as a ratio) is",
  "1000", "600", "60", "6000",
  "Gains in dB add: 20 + 30 + 10 = 60 dB.\n"
  "60 dB = 20 log A → A = 10^{3} = ==1000==.\n"
  "• Overall gain (ratio) = A₁ × A₂ × A₃\n• Overall gain (dB) = sum of the dB gains", fig="b_stages")

Q("A common-source JFET amplifier has g_{m} = 4 mS and an effective drain resistance of 5 kΩ. Its voltage gain is",
  "−20", "−1.25", "−0.8", "−200",
  "A_{v} = −g_{m} R_{D} = −4 × 10^{−3} × 5000 = ==−20==.\n"
  "• CS amplifier → 180° phase shift\n• Source follower → gain slightly less than 1")

Q("A transistor is biased at an emitter current of 2.5 mA at room temperature. Its AC emitter resistance r_{e} is about",
  "10 Ω", "25 Ω", "62.5 Ω", "100 Ω",
  "r_{e} = 25 mV/I_{E} = 25 mV/2.5 mA = ==10 Ω==.\n"
  "• r_{e} = V_{T}/I_{E} ≈ 25 mV/I_{E}\n• CE gain (bypassed R_{E}) ≈ −R_{C}/r_{e}")

Q("An amplifier has a power gain of 1000. Its power gain in decibels is",
  "30 dB", "60 dB", "3 dB", "1000 dB",
  "Power gain (dB) = 10 log₁₀ 1000 = 10 × 3 = ==30 dB==.\n"
  "• Power: 10 log (P₂/P₁)\n• Voltage: 20 log (V₂/V₁)")

Q("An amplifier has a mid-band gain of 50 and a bandwidth of 200 kHz. Its gain–bandwidth product is",
  "10 MHz", "4 kHz", "250 kHz", "150 kHz",
  "GBW = A × BW = 50 × 200 kHz = ==10 MHz==.\n"
  "• For a given device the GBW is nearly constant\n• Higher gain → lower bandwidth")

Q("A transistor has a collector–base capacitance of 2 pF and is used in an amplifier with a voltage gain of −99. The Miller input capacitance due to it is",
  "200 pF", "198 pF", "2 pF", "101 pF",
  "C_{in(Miller)} = C_{bc}(1 − A_{v}) = 2 × (1 + 99) = ==200 pF==.\n"
  "• Miller effect lowers the upper cut-off frequency of CE amplifiers\n• The cascode amplifier reduces the Miller effect")

Q("A transistor amplifier has V_{CC} = 10 V and R_{C} = 2 kΩ (no emitter resistor). The end points of its DC load line are",
  "V_{CE} = 10 V (cut-off) and I_{C} = 5 mA (saturation)", "V_{CE} = 5 V and I_{C} = 10 mA",
  "V_{CE} = 10 V and I_{C} = 20 mA", "V_{CE} = 20 V and I_{C} = 5 mA",
  "Cut-off: I_{C} = 0 → V_{CE} = V_{CC} = 10 V.\n"
  "Saturation: V_{CE} = 0 → I_{C} = V_{CC}/R_{C} = 10/2 kΩ = 5 mA. Answer: ==10 V and 5 mA==.\n"
  "• Slope of DC load line = −1/R_{C}")

Q("For the same amplifier (V_{CC} = 10 V, R_{C} = 2 kΩ), the Q-point that gives the maximum symmetrical output swing is",
  "V_{CE} = 5 V, I_{C} = 2.5 mA", "V_{CE} = 10 V, I_{C} = 0", "V_{CE} = 0, I_{C} = 5 mA", "V_{CE} = 2.5 V, I_{C} = 5 mA",
  "For the largest undistorted swing, the Q-point is placed at the ==middle of the load line==: V_{CE} = 10/2 = 5 V and I_{C} = 5/2 = 2.5 mA.\n"
  "• Q near saturation → clipping of one half\n• Q near cut-off → clipping of the other half")

Q("When the base–emitter voltage of a transistor changes by 10 mV, the base current changes by 10 μA (V_{CE} constant). Its input resistance h_{ie} is",
  "1 kΩ", "100 Ω", "10 kΩ", "100 kΩ",
  "h_{ie} = ΔV_{BE}/ΔI_{B} = 10 mV/10 μA = ==1 kΩ==.\n"
  "• h_{ie} → input resistance (output shorted)\n• h_{fe} → current gain, h_{re} → reverse voltage ratio, h_{oe} → output admittance")

Q("A voltage gain of 0.5 expressed in decibels is about",
  "−6 dB", "+6 dB", "−3 dB", "+3 dB",
  "20 log₁₀ 0.5 = 20 × (−0.3) = ==−6 dB==.\n"
  "• Gain less than 1 → negative dB (loss)\n• Doubling the voltage → +6 dB")

Q("The ideal value of the stability factor S (= ΔI_{C}/ΔI_{CBO}) of a biasing circuit is",
  "1", "0", "infinity", "β",
  "The smaller S, the more stable the Q-point. Its least possible (ideal) value is ==1==.\n"
  "• Fixed bias: S = 1 + β (poor)\n• Voltage-divider bias: S close to 1 (best)")

Q("In a voltage-divider bias circuit, the emitter resistor R_{E} improves the stability of the Q-point because it",
  "provides negative feedback: a rise in I_{C} raises V_{E} and reduces I_{B}",
  "increases the voltage gain", "provides positive feedback", "reduces the input resistance",
  "If I_{C} rises, the drop across R_{E} rises, which reduces V_{BE} and the base current — this ==negative feedback== pulls I_{C} back.\n"
  "• R_{E} → DC stability\n• Bypass capacitor C_{E} → removes AC feedback to keep the gain high")

Q("In a CE amplifier with an output coupling capacitor and a load R_{L}, the AC load line is",
  "steeper than the DC load line", "the same as the DC load line", "less steep than the DC load line", "horizontal",
  "The AC load is R_{C} ∥ R_{L}, which is smaller than the DC load R_{C} (+R_{E}). A smaller resistance gives a ==steeper line== (slope −1/r_{ac}).\n"
  "• Both load lines pass through the Q-point")

Q("The h-parameter h_{oe} of a transistor is measured in",
  "siemens (mho)", "ohm", "volt per ampere", "it has no unit",
  "h_{oe} = ΔI_{C}/ΔV_{CE} with the input open → an admittance, unit ==siemens==.\n"
  "• h_{ie} → ohm\n• h_{fe}, h_{re} → no unit")

Q("The gain of an RC-coupled amplifier falls at high frequencies mainly because of",
  "the internal junction capacitances and stray wiring capacitances", "the coupling capacitors", "the emitter bypass capacitor", "the biasing resistors",
  "At high frequencies the small ==junction and stray capacitances== shunt the signal (and the Miller effect adds to them), so the gain falls.\n"
  "• Low-frequency fall → coupling and bypass capacitors\n• High-frequency fall → junction and stray capacitances")

Q("The coupling method most widely used in multistage audio voltage amplifiers is",
  "RC coupling", "transformer coupling", "direct coupling", "inductive coupling",
  "==RC coupling== is cheap, small and gives a flat response over the audio range, so it is the most common for voltage amplification.\n"
  "• Transformer coupling → impedance matching (power stages)\n• Direct coupling → DC and very low frequencies")

Q("A cascode amplifier consists of",
  "a CE stage followed by a CB stage", "two CC stages", "a CB stage followed by a CC stage", "two CE stages in parallel",
  "Cascode = ==CE followed by CB==. The CB stage keeps the CE collector voltage almost fixed, so the Miller effect is small and the bandwidth is wide.\n"
  "• Cascode → wide bandwidth, high output resistance")

Q("The transistor configuration that has the lowest input impedance is the",
  "common-base configuration", "common-emitter configuration", "common-collector configuration", "Darlington configuration",
  "The input is applied to the emitter, which carries the full emitter current, so the ==common-base== stage has a very low input impedance (a few tens of ohms).\n"
  "• CB → low Z_{in}, high Z_{out}, current gain < 1\n• CC → high Z_{in}, low Z_{out}")

Q("In an emitter follower, the output voltage is",
  "in phase with the input and slightly smaller than it", "180° out of phase with the input", "90° out of phase with the input", "much larger than the input",
  "The emitter 'follows' the base: the output is ==in phase== with a gain just under 1.\n"
  "• CE → 180° phase shift\n• CB and CC → no phase shift")

Q("Collector-to-base (collector feedback) bias gives better Q-point stability than fixed bias because",
  "the base resistor returns to the collector, giving negative feedback", "it uses an emitter bypass capacitor", "it has a higher supply voltage", "it removes the base current",
  "If I_{C} rises, V_{C} falls and so the base current through R_{B} falls — ==negative feedback== that reduces the change in I_{C}.\n"
  "• Stability: voltage-divider > collector feedback > fixed bias")

Q("Match the transistor configuration with its typical use: (a) Common emitter (b) Common base (c) Common collector, with (1) buffer / impedance matching (2) general voltage amplification (3) high-frequency amplification with low input impedance.",
  "a-2, b-3, c-1", "a-1, b-3, c-2", "a-2, b-1, c-3", "a-3, b-2, c-1",
  "CE → general voltage (and power) amplification; CB → high-frequency stages; CC → buffer. Answer: ==a-2, b-3, c-1==.\n"
  "• CE gives the highest power gain")

Q("Consider the following statements about an RC-coupled amplifier: 1. Its gain falls at low frequencies due to the coupling and bypass capacitors. 2. Its gain falls at high frequencies due to junction and stray capacitances. 3. It gives good impedance matching between stages. Which are correct?",
  "1 and 2 only", "1 and 3 only", "2 and 3 only", "1, 2 and 3",
  "Statements 1 and 2 are correct. RC coupling gives ==poor impedance matching==; transformer coupling is used for that. Answer: ==1 and 2 only==.\n"
  "• RC coupling → flat mid-band, falls at both ends")

Q("If the value of the coupling capacitor in an RC-coupled amplifier is increased, the lower cut-off frequency",
  "decreases", "increases", "remains the same", "becomes equal to the upper cut-off frequency",
  "f_{L} = 1/(2πRC). A larger C gives a ==lower f_{L}==, so low frequencies are amplified better.\n"
  "• Bigger coupling/bypass capacitors → better low-frequency response")

Q("When more identical stages are cascaded in an amplifier, the overall bandwidth",
  "decreases", "increases", "remains the same as one stage", "becomes zero",
  "The overall gain rises, but each stage adds its roll-off, so f_{L} rises and f_{H} falls → ==bandwidth decreases==.\n"
  "• Gain–bandwidth trade-off")

Q("Self-bias in a JFET amplifier is obtained by connecting a resistor in the",
  "source lead", "gate lead to the supply", "drain lead only", "gate lead in series with a battery",
  "The drain current through R_{S} makes the source positive, so V_{GS} = −I_{D} R_{S} (reverse bias) — ==source resistor== self-bias.\n"
  "• JFET gate must be reverse biased\n• Voltage-divider bias is also used for FETs")

Q("When a square wave is passed through an amplifier, the flat top of the output shows a 'tilt' (sag). This is due to the amplifier's",
  "poor low-frequency response (coupling and bypass capacitors)", "poor high-frequency response", "very high input impedance", "excess gain",
  "The coupling capacitors cannot pass the steady (low-frequency) part of the square wave, so the top droops → ==tilt due to poor low-frequency response==.\n"
  "• Tilt → low-frequency limit\n• Rise time → high-frequency limit (t_{r} = 0.35/f_{H})")


# ============================================================ Chapter 4
chapter(4, "Power Amplifiers, Feedback Amplifiers & Oscillators",
        "large-signal (class A, B, AB, C) and push-pull amplifiers, distortion, heat sinks, feedback amplifiers, RC, LC and crystal oscillators")

Q("The collector-current waveforms of three amplifiers P, Q and R for a sine-wave input are shown. Amplifier Q, whose current flows for a little more than half a cycle, works in",
  "class AB", "class A", "class B", "class C",
  "P conducts for the full cycle (class A), R for less than half a cycle (class C).\n"
  "Q conducts for slightly more than 180° → ==class AB==.\n"
  "• Class A: 360°, class AB: 180°–360°\n• Class B: 180°, class C: < 180°", fig="p_cls")

Q("In the complementary push-pull amplifier shown, the output has a peak of 12 V across R_{L} = 9 Ω. The AC output power is",
  "8 W", "16 W", "4 W", "12 W",
  "P_{o} = V_{p}^{2}/(2R_{L}) = 144/(2 × 9) = 144/18 = ==8 W==.\n"
  "• P_{o} = V_{p}^{2}/2R_{L} = V_{rms}^{2}/R_{L}\n• Class B maximum efficiency = 78.5 %", fig="p_pp")

Q("For the negative-feedback amplifier shown, the closed-loop gain is",
  "100", "111", "1000", "9",
  "A_{f} = A/(1 + Aβ) = 1000/(1 + 1000 × 0.009) = 1000/10 = ==100==.\n"
  "• Negative feedback reduces gain by the factor (1 + Aβ)", fig="p_fb")

Q("In the Wien-bridge oscillator shown, R₁ = 10 kΩ. For oscillations to start and be sustained, the minimum value of R_{f} is",
  "20 kΩ", "10 kΩ", "30 kΩ", "290 kΩ",
  "At f₀ the RC network passes 1/3 of the output with 0° phase, so the amplifier gain must be at least 3.\n"
  "1 + R_{f}/R₁ ≥ 3 → R_{f} ≥ 2R₁ = ==20 kΩ==.\n"
  "• Wien bridge: f₀ = 1/(2πRC), gain ≥ 3\n• RC phase shift (op-amp): gain ≥ 29", fig="p_wien")

Q("The tank circuit of a Colpitts oscillator is shown with C₁ = 300 pF and C₂ = 600 pF. The capacitance that decides the oscillation frequency is",
  "200 pF", "900 pF", "450 pF", "300 pF",
  "C₁ and C₂ act in series across L: C_{eq} = C₁C₂/(C₁ + C₂) = (300 × 600)/900 = ==200 pF==.\n"
  "f₀ = 1/(2π√(L C_{eq})).\n"
  "• Colpitts → tapped capacitor\n• Hartley → tapped inductor, L_{eq} = L₁ + L₂ + 2M", fig="p_colp")

Q("A series-fed class A amplifier takes 10 W from the DC supply and works at its maximum efficiency of 25 %. The AC output power is",
  "2.5 W", "25 W", "7.5 W", "0.4 W",
  "P_{ac} = η × P_{dc} = 0.25 × 10 = ==2.5 W==.\n"
  "The remaining 7.5 W is dissipated as heat.\n"
  "• Series-fed class A: 25 %; transformer-coupled class A: 50 %")

Q("A transformer-coupled class A amplifier drives an 8 Ω loudspeaker through an output transformer with a turns ratio of 5 : 1. The effective AC load seen by the transistor is",
  "200 Ω", "40 Ω", "1.6 Ω", "0.32 Ω",
  "Reflected load R'_{L} = (N₁/N₂)^{2} R_{L} = 5^{2} × 8 = 25 × 8 = ==200 Ω==.\n"
  "The transformer matches the low-resistance speaker to the transistor for maximum power transfer.\n"
  "• R'_{L} = n^{2} R_{L}\n• Transformer-coupled class A efficiency: 50 % maximum")

Q("A class B push-pull amplifier can deliver a maximum AC output of 10 W. The maximum power dissipated in each transistor is about",
  "2 W", "4 W", "10 W", "5 W",
  "In class B, the maximum dissipation per transistor ≈ 0.2 × P_{o(max)} = 0.2 × 10 = ==2 W== (total ≈ 0.4 P_{o(max)}).\n"
  "• Transistors are chosen with power rating ≥ 0.2 P_{o(max)} each")

Q("An amplifier output has a fundamental amplitude of 10 V and a second-harmonic amplitude of 0.5 V. The second-harmonic distortion is",
  "5 %", "0.5 %", "20 %", "50 %",
  "D₂ = B₂/B₁ × 100 = 0.5/10 × 100 = ==5 %==.\n"
  "• D_{n} = B_{n}/B₁\n• Push-pull cancels even harmonics")

Q("An amplifier has 3 % second-harmonic and 4 % third-harmonic distortion. Its total harmonic distortion is",
  "5 %", "7 %", "1 %", "12 %",
  "THD = √(D₂^{2} + D₃^{2}) = √(9 + 16) % = √25 % = ==5 %==.\n"
  "• THD = √(D₂² + D₃² + D₄² + …)")

Q("A power transistor dissipates 20 W. Its maximum junction temperature is 125 °C and the ambient is 25 °C. The largest junction-to-ambient thermal resistance allowed is",
  "5 °C/W", "6.25 °C/W", "1.25 °C/W", "0.2 °C/W",
  "θ_{JA} = (T_{J} − T_{A})/P_{D} = (125 − 25)/20 = ==5 °C/W==.\n"
  "• A heat sink lowers θ_{JA} so more power can be handled safely")

Q("The voltage gain of an amplifier is 50 without feedback and 10 with negative feedback. The feedback factor β is",
  "8 %", "2 %", "10 %", "20 %",
  "A_{f} = A/(1 + Aβ) → 1 + 50β = 50/10 = 5 → β = 4/50 = 0.08 = ==8 %==.\n"
  "• 1 + Aβ = A/A_{f}")

Q("An amplifier has an upper cut-off frequency of 20 kHz. Negative feedback with (1 + Aβ) = 10 is applied. The new upper cut-off frequency is",
  "200 kHz", "2 kHz", "20 kHz", "220 kHz",
  "With negative feedback: f_{H(f)} = f_{H}(1 + Aβ) = 20 × 10 = ==200 kHz== (and f_{L} falls by the same factor).\n"
  "• Gain falls and bandwidth rises by (1 + Aβ); gain × bandwidth stays constant")

Q("An amplifier produces 10 % distortion without feedback. If negative feedback with a loop gain Aβ = 9 is applied (output kept the same), the distortion becomes",
  "1 %", "0.9 %", "10 %", "90 %",
  "Distortion is reduced by (1 + Aβ): D_{f} = 10/(1 + 9) = ==1 %==.\n"
  "• Negative feedback also reduces noise generated inside the amplifier")

Q("A quartz crystal 1 mm thick oscillates at 2 MHz. A crystal of the same cut that is 0.5 mm thick will oscillate at about",
  "4 MHz", "1 MHz", "8 MHz", "2 MHz",
  "The resonant frequency of a crystal is inversely proportional to its thickness: f ∝ 1/t.\n"
  "Half the thickness → ==twice the frequency = 4 MHz==.\n"
  "• Thinner crystal → higher frequency")

Q("Class C amplifiers are mainly used as",
  "tuned radio-frequency power amplifiers", "audio power amplifiers", "DC amplifiers", "low-noise pre-amplifiers",
  "Class C has the highest efficiency but heavy distortion. A tuned LC load restores the sine wave, so it is used in ==RF tuned amplifiers== (transmitters).\n"
  "• Class C efficiency can exceed 90 %")

Q("The main advantage of a complementary-symmetry (NPN–PNP) push-pull amplifier is that it",
  "needs no centre-tapped input or output transformer", "has no crossover distortion at all", "works in class A", "needs only one transistor",
  "One NPN and one matched PNP transistor each handle one half-cycle, so ==no centre-tapped transformers== are needed — the circuit is lighter, cheaper and has a better frequency response.\n"
  "• Matched complementary transistors are required")

Q("Current-series (series–series) negative feedback in an amplifier",
  "increases both the input and the output impedance", "decreases both the input and the output impedance",
  "increases the input impedance and decreases the output impedance", "decreases the input impedance and increases the output impedance",
  "Series mixing at the input raises Z_{in}; current sampling at the output raises Z_{out} → ==both increase==.\n"
  "• Series at input → Z_{in} rises; shunt at input → Z_{in} falls\n• Voltage sampling → Z_{out} falls; current sampling → Z_{out} rises")

Q("In an RC phase-shift oscillator with three identical RC sections, the phase shift given by each section at the frequency of oscillation is",
  "60°", "90°", "180°", "30°",
  "The amplifier gives 180°, so the RC network must give another 180°: 180°/3 = ==60° per section==.\n"
  "• Total loop phase shift = 360° (0°)")

Q("At the frequency of oscillation, the lead–lag (RC) network of a Wien-bridge oscillator gives",
  "zero phase shift and an attenuation of 1/3", "180° phase shift and an attenuation of 1/29", "90° phase shift and no attenuation", "zero phase shift and no attenuation",
  "At f₀ = 1/(2πRC), the lead and lag effects cancel: ==0° phase and output = 1/3 of input==.\n"
  "• So a non-inverting amplifier of gain 3 is used")

Q("In a Wien-bridge oscillator, a small lamp or a thermistor is often placed in the negative-feedback arm to",
  "stabilise the amplitude of oscillation", "increase the frequency", "provide the 180° phase shift", "reduce the supply voltage",
  "Its resistance changes with the output level and automatically holds the gain at 3, so the ==amplitude stays steady== without clipping.\n"
  "• Automatic gain control for low distortion")

Q("For a quartz crystal, the series resonant frequency f_{s} and the parallel resonant frequency f_{p} are related as",
  "f_{s} is slightly less than f_{p}", "f_{s} is much greater than f_{p}", "f_{s} = 2f_{p}", "f_{s} is exactly equal to f_{p}",
  "The crystal has two resonances very close together: ==f_{s} slightly below f_{p}==. Between them it behaves as an inductor.\n"
  "• Crystal Q is very high (10^{4} to 10^{6})")

Q("RC oscillators are not used at radio frequencies mainly because",
  "the required R and C values become impractically small", "they need very large inductors", "they cannot produce a sine wave", "they need a crystal",
  "f ∝ 1/RC. For MHz frequencies, R and C become so small that ==stray capacitances dominate==, so LC or crystal oscillators are used instead.\n"
  "• RC oscillators → audio range\n• LC oscillators → radio frequencies")

Q("An oscillator basically converts",
  "DC power from the supply into AC power at a desired frequency", "AC power into DC power", "a low-frequency signal into a high-frequency signal", "mechanical energy into electrical energy",
  "An oscillator needs no input signal; it ==converts DC supply power into an AC output== using positive feedback.\n"
  "• Amplifier + positive feedback with loop gain = 1 and 360° phase")

Q("In a class A amplifier, the power dissipated in the transistor is maximum when",
  "there is no input signal", "the output is at its maximum", "the load is short-circuited", "the transistor is cut off",
  "In class A the supply power is constant. With ==no signal==, none of it goes to the load, so all of it heats the transistor.\n"
  "• Class B: dissipation is zero at no signal")

Q("In a class B push-pull amplifier, each transistor conducts for",
  "half a cycle (180°)", "the full cycle (360°)", "less than a quarter cycle", "about 270°",
  "Each transistor amplifies ==one half-cycle (180°)== and the two halves are combined at the load.\n"
  "• Crossover distortion appears near zero crossing → reduced by class AB biasing")

Q("When the loop gain Aβ of a negative-feedback amplifier is very large, the closed-loop gain becomes approximately",
  "1/β", "A", "Aβ", "A/β",
  "A_{f} = A/(1 + Aβ) ≈ A/(Aβ) = ==1/β==, which depends only on the (stable) feedback network.\n"
  "• Gain becomes insensitive to transistor changes — gain stability")

Q("A Hartley oscillator uses two coils of 2 mH and 3 mH with a mutual inductance of 0.5 mH (aiding). The total inductance used to find its frequency is",
  "6 mH", "5 mH", "4 mH", "5.5 mH",
  "L_{eq} = L₁ + L₂ + 2M = 2 + 3 + 2 × 0.5 = ==6 mH==.\n"
  "f₀ = 1/(2π√(L_{eq} C)).\n"
  "• Hartley → tapped inductor")

Q("Match the oscillator with its feature: (a) Hartley (b) Colpitts (c) Clapp (d) Crystal, with (1) tapped capacitor (2) tapped inductor (3) extra capacitor in series with the inductor (4) piezoelectric resonator.",
  "a-2, b-1, c-3, d-4", "a-1, b-2, c-3, d-4", "a-2, b-1, c-4, d-3", "a-3, b-1, c-2, d-4",
  "Hartley → tapped inductor; Colpitts → tapped capacitor; Clapp → Colpitts with an extra series capacitor; crystal → piezoelectric. Answer: ==a-2, b-1, c-3, d-4==.\n"
  "• Clapp gives better frequency stability than Colpitts")

Q("Consider the following statements about a crystal oscillator: 1. The crystal has a very high Q. 2. Its frequency drifts a lot with temperature. 3. The crystal works on the piezoelectric effect. Which are correct?",
  "1 and 3 only", "1 and 2 only", "2 and 3 only", "1, 2 and 3",
  "A quartz crystal has very high Q and works on the piezoelectric effect. Its frequency is ==very stable==, so statement 2 is wrong. Answer: ==1 and 3 only==.\n"
  "• Crystal oscillators → clocks, watches, transmitters")


# ============================================================ Chapter 5
chapter(5, "Op-Amps, Precision Rectifiers, Multivibrators, VCO & 555 Timer",
        "op-amp characteristics, inverting, non-inverting and summing amplifiers, integrator, differentiator, comparators, precision rectifiers, multivibrators, VCO and the 555 timer")

Q("For the ideal op-amp circuit shown, the output voltage v_{o} is",
  "−3 V", "+3 V", "−0.12 V", "−3.6 V",
  "Inverting amplifier: v_{o} = −(R_{f}/R₁) v_{i} = −(20/4) × 0.6 = ==−3 V==.\n"
  "• Inverting gain = −R_{f}/R₁\n• Input current = v_{i}/R₁ = 0.15 mA", fig="o_inv")

Q("For the ideal op-amp circuit shown, the output voltage v_{o} is",
  "6 V", "9 V", "4 V", "−6 V",
  "The divider gives v₊ = 3 × 2/(1 + 2) = 2 V.\n"
  "Non-inverting gain = 1 + R_{f}/R₁ = 1 + 20/10 = 3 → v_{o} = 3 × 2 = ==6 V==.\n"
  "• Non-inverting gain = 1 + R_{f}/R₁ (no phase shift)", fig="o_noni")

Q("For the summing amplifier shown (ideal op-amp), the output voltage v_{o} is",
  "0.5 V", "−0.5 V", "−7.5 V", "3.5 V",
  "v_{o} = −R_{f}(V₁/R₁ + V₂/R₂ + V₃/R₃) = −10k (1/10k + (−2)/5k + 0.5/2k)\n"
  "= −(1 − 4 + 2.5) = −(−0.5) = ==+0.5 V==.\n"
  "• Each input is scaled by −R_{f}/R_{n}\n• Equal resistors → v_{o} = −(V₁ + V₂ + V₃)", fig="o_sum")

Q("The 555 timer shown works as an astable multivibrator. The duty cycle of its output is",
  "75 %", "60 %", "66.7 %", "33.3 %",
  "Duty cycle = (R_{A} + R_{B})/(R_{A} + 2R_{B}) = (20 + 10)/(20 + 20) = 30/40 = ==75 %==.\n"
  "• t_{high} = 0.693(R_{A} + R_{B})C, t_{low} = 0.693 R_{B} C\n• f = 1.44/((R_{A} + 2R_{B})C)", fig="o_555")

Q("The op-amp circuit shown is fed with v_{i} = 0.2 sin ωt. Its output v_{o} is",
  "positive half-cycles of 0.2 V peak", "zero, since 0.2 V is below the diode cut-in voltage", "negative half-cycles of 0.2 V peak", "a 0.9 V peak sine wave",
  "This is a ==precision half-wave rectifier== (super diode). The op-amp's large open-loop gain overcomes the 0.7 V diode drop, "
  "so even a 0.2 V signal is rectified exactly: output = positive half-cycles of 0.2 V peak.\n"
  "• Effective cut-in = 0.7 V/A_{OL} ≈ microvolts\n• Used to rectify very small signals", fig="o_prec")

Q("A 10 kHz sine wave of 5 V peak must appear at an op-amp output without slew-rate distortion. The minimum slew rate needed is about",
  "0.314 V/μs", "0.05 V/μs", "3.14 V/μs", "0.5 V/μs",
  "SR = 2πf V_{m} = 2 × 3.14 × 10^{4} × 5 = 3.14 × 10^{5} V/s = ==0.314 V/μs==.\n"
  "• SR = (dv_{o}/dt)_{max}\n• Typical 741 slew rate = 0.5 V/μs")

Q("An op-amp has a differential gain of 1000 and a common-mode gain of 1. Its CMRR is",
  "60 dB", "80 dB", "30 dB", "40 dB",
  "CMRR = A_{d}/A_{cm} = 1000 → 20 log 1000 = ==60 dB==.\n"
  "• Higher CMRR → better rejection of noise common to both inputs")

Q("An op-amp has a unity-gain bandwidth of 1 MHz. When it is used as a non-inverting amplifier with a gain of 20, its bandwidth is",
  "50 kHz", "20 MHz", "1 MHz", "5 kHz",
  "Gain × bandwidth = constant → BW = 1 MHz/20 = ==50 kHz==.\n"
  "• Higher closed-loop gain → lower bandwidth")

Q("A 555 timer in the monostable mode uses R = 10 kΩ and C = 1 μF. The width of the output pulse is",
  "11 ms", "10 ms", "6.9 ms", "110 ms",
  "T = 1.1 RC = 1.1 × 10^{4} × 10^{−6} = 0.011 s = ==11 ms==.\n"
  "• Monostable: T = 1.1RC\n• One trigger pulse → one output pulse")

Q("A 555 astable multivibrator has R_{A} = 4 kΩ, R_{B} = 8 kΩ and C = 0.1 μF. Its output frequency is",
  "720 Hz", "1200 Hz", "480 Hz", "360 Hz",
  "f = 1.44/((R_{A} + 2R_{B})C) = 1.44/(20 kΩ × 0.1 μF) = 1.44/0.002 = ==720 Hz==.\n"
  "• (R_{A} + 2R_{B})C = 20 × 10^{3} × 0.1 × 10^{−6} = 2 ms")

Q("In a 555 timer working from a 9 V supply (control pin unused), the upper and lower comparator reference levels are",
  "6 V and 3 V", "9 V and 0 V", "4.5 V and 4.5 V", "3 V and 1.5 V",
  "The internal divider of three equal resistors sets the levels at (2/3)V_{CC} and (1/3)V_{CC} = ==6 V and 3 V==.\n"
  "• Threshold → 2/3 V_{CC}; trigger → 1/3 V_{CC}\n• Capacitor swings between 1/3 and 2/3 V_{CC} in astable mode")

Q("An op-amp integrator has R = 10 kΩ and C = 1 μF (initially uncharged). A constant +2 V is applied at the input. The output after 10 ms is",
  "−2 V", "+2 V", "−0.2 V", "−20 V",
  "v_{o} = −(1/RC) ∫ v_{i} dt = −(V_{i} t)/RC = −(2 × 0.01)/(10^{4} × 10^{−6}) = −0.02/0.01 = ==−2 V==.\n"
  "• Output falls as a ramp of slope −V_{i}/RC = −200 V/s")

Q("An inverting amplifier uses R₁ = 1 kΩ and R_{f} = 100 kΩ. The magnitude of its voltage gain in decibels is",
  "40 dB", "100 dB", "20 dB", "60 dB",
  "|A_{v}| = R_{f}/R₁ = 100 → 20 log 100 = ==40 dB==.\n"
  "• 10 → 20 dB, 100 → 40 dB, 1000 → 60 dB")

Q("The input offset voltage of an op-amp is the",
  "differential DC voltage to be applied between the inputs to make the output zero",
  "output voltage when both inputs are grounded", "maximum input voltage allowed", "difference between the two input bias currents",
  "Because of mismatch in the input stage, the output is not zero for zero input. The small ==DC voltage applied between the inputs to bring the output to zero== is the input offset voltage.\n"
  "• Input offset current = |I_{B1} − I_{B2}|\n• Offset null pins are provided to cancel it")

Q("The typical slew rate of the general-purpose op-amp IC 741 is",
  "0.5 V/μs", "50 V/μs", "0.5 V/s", "5 V/ms",
  "The 741 has a slew rate of about ==0.5 V/μs==, set mainly by its internal 30 pF compensation capacitor.\n"
  "• High-speed op-amps have slew rates of tens of V/μs")

Q("An op-amp used without any feedback (open loop) is mainly used as a",
  "comparator", "linear amplifier", "voltage follower", "integrator",
  "The open-loop gain is so high that the output saturates for a tiny input difference, so it simply ==compares two voltages==.\n"
  "• Output = +V_{sat} if v₊ > v₋, −V_{sat} if v₊ < v₋")

Q("In a practical op-amp differentiator, a resistor is connected in series with the input capacitor mainly to",
  "limit the high-frequency gain and reduce noise and instability", "increase the gain at high frequencies", "convert it into an integrator", "remove the DC offset of the output",
  "An ideal differentiator's gain rises with frequency, so high-frequency noise is amplified and the circuit may oscillate. The series resistor ==limits the gain at high frequencies==.\n"
  "• Differentiator: v_{o} = −RC dv_{i}/dt")

Q("In an op-amp antilog (exponential) amplifier, the PN junction (diode or transistor) is placed",
  "in the input path, with a resistor in the feedback path", "in the feedback path, with a resistor at the input", "at the non-inverting input only", "in series with the output",
  "Antilog amplifier: ==diode at the input, resistor in the feedback==. (A log amplifier has them the other way round.)\n"
  "• Log amp → diode in feedback\n• Antilog amp → diode at input")

Q("A monostable multivibrator is commonly used for",
  "producing a time delay or a pulse of fixed width", "generating a continuous square wave", "storing one bit of data", "amplifying a sine wave",
  "A monostable gives one output pulse of fixed width for each trigger → ==time delay / pulse stretching==.\n"
  "• Astable → square-wave generator\n• Bistable → memory (flip-flop)")

Q("The IC 566 is a",
  "voltage-controlled oscillator (VCO)", "phase-locked loop", "timer", "voltage regulator",
  "IC 566 is a ==VCO== that gives square and triangular outputs whose frequency is set by an external R, C and the control voltage.\n"
  "• IC 565 → PLL (which contains a VCO)\n• IC 555 → timer")

Q("A zero-crossing detector converts a sine-wave input into a",
  "square wave", "triangular wave", "sawtooth wave", "DC voltage",
  "The output switches between +V_{sat} and −V_{sat} each time the input crosses zero → ==square wave==.\n"
  "• Comparator with zero reference")

Q("A precision full-wave rectifier made with op-amps is also called a/an",
  "absolute value circuit", "peak detector", "clamper", "sample-and-hold circuit",
  "Its output is |v_{i}| for any input polarity, so it is called an ==absolute value circuit==.\n"
  "• Precision rectifiers work even for millivolt signals")

Q("The input stage of an operational amplifier is a",
  "differential amplifier", "class B push-pull stage", "common-collector stage", "Darlington power stage",
  "The op-amp input stage is a ==differential amplifier==, which gives high input impedance and high CMRR. The output stage is usually a class AB push-pull stage.\n"
  "• Stages: differential amplifier → intermediate gain → level shifter → output stage")

Q("Pin 5 of the 555 timer IC is the",
  "control voltage pin", "reset pin", "discharge pin", "trigger pin",
  "Pin 5 gives access to the 2/3 V_{CC} point (==control voltage==); it is usually bypassed to ground through 0.01 μF.\n"
  "• Pin 1 ground, 2 trigger, 3 output, 4 reset, 5 control voltage, 6 threshold, 7 discharge, 8 V_{CC}")

Q("In the standard 555 astable circuit (R_{A} and R_{B} without a diode), the duty cycle of the output",
  "is always greater than 50 %", "is always less than 50 %", "is exactly 50 %", "can be set to any value from 0 to 100 %",
  "The capacitor charges through R_{A} + R_{B} but discharges only through R_{B}, so t_{high} > t_{low} → ==duty cycle > 50 %==.\n"
  "• A diode across R_{B} allows a duty cycle of 50 % or less")

Q("In a VCO, the free-running (centre) frequency is mainly decided by the",
  "external timing resistor and capacitor", "supply current only", "load resistance", "amplitude of the output",
  "With no change in the control voltage, the VCO runs at a centre frequency set by its ==external R and C==; the control voltage then shifts the frequency up or down.\n"
  "• VCO → voltage-to-frequency converter")

Q("The 30 pF capacitor inside the IC 741 is provided for",
  "frequency compensation, to prevent oscillations", "increasing the slew rate", "blocking DC from the output", "filtering the supply voltage",
  "The internal capacitor makes the gain roll off at 20 dB/decade from a low frequency, so the op-amp stays ==stable (no oscillation)== with negative feedback.\n"
  "• It also limits the slew rate to about 0.5 V/μs")

Q("Match the op-amp circuit with its function: (a) Integrator (b) Differentiator (c) Comparator (d) Voltage follower, with (1) square wave to triangular wave (2) triangular wave to square wave (3) sine wave to square wave (4) buffer.",
  "a-1, b-2, c-3, d-4", "a-2, b-1, c-3, d-4", "a-1, b-2, c-4, d-3", "a-3, b-2, c-1, d-4",
  "Integrator → square to triangle; differentiator → triangle to square; comparator → sine to square; follower → buffer. Answer: ==a-1, b-2, c-3, d-4==.\n"
  "• Integrator ∝ ∫v dt, differentiator ∝ dv/dt")

Q("Consider the following characteristics: 1. Infinite input impedance 2. Zero output impedance 3. Infinite bandwidth 4. Infinite CMRR. Which of these belong to an ideal op-amp?",
  "1, 2, 3 and 4", "1 and 2 only", "1, 2 and 3 only", "2 and 4 only",
  "An ideal op-amp has infinite input impedance, zero output impedance, infinite bandwidth, infinite open-loop gain and infinite CMRR. Answer: ==all four==.\n"
  "• Also: zero offset, infinite slew rate")

Q("An op-amp comparator works from a ±15 V supply. Its output in saturation is about",
  "±13 V", "±15 V", "±30 V", "±0.7 V",
  "The output stage cannot reach the supply rails; it saturates about 1–2 V below them → ==about ±13 V==.\n"
  "• V_{sat} ≈ V_{supply} − 1.5 V (for a 741)")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-analog-ch.py"))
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
    tid = "tnpsc-ae-analog-ch%d" % ch["n"]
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
    out = ("// TNPSC AE (Electrical) – Analog Electronics, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-analog-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
