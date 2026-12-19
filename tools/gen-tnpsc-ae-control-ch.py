# Generates the four Control Systems chapter-wise tests (Level 1):
#   data/tnpsc-ae-control-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit IV — Control Systems.
# New questions in the exam's style (figure-based numericals + short theory), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# QF(question, [options], correct_index, explanation) -> also shuffled in this file
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-control-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))



# ============================================================ Chapter 1
chapter(1, "Modelling, Transfer Functions, Block Diagrams & Signal Flow Graphs",
        "Open- and closed-loop systems, transfer function, poles and zeros, mechanical, electrical and gear-train models, "
        "analogies, servomotors and tachogenerators, block-diagram reduction, signal flow graphs and Mason's gain formula")

Q("The closed-loop transfer function C(s)/R(s) of the block diagram shown is",
  "1 / (s² + 6s + 6)", "1 / (s² + 6s + 5)", "1 / (s² + 4s + 4)", "1 / (s² + 6s + 8)",
  "Inner loop: (1/(s + 3)) / (1 + 2/(s + 3)) = 1/(s + 5).\n"
  "Forward path: 1/(s + 1) × 1/(s + 5) = 1/(s² + 6s + 5).\n"
  "Unity outer loop: G/(1 + G) = ==1 / (s² + 6s + 6)==.\n"
  "Tip: Always close the innermost loop first, then work outwards.\n"
  "• Negative loop: G / (1 + GH)\n• Unity feedback adds 1 to the denominator constant", fig="c_bd1")

Q("For the block diagram shown, the overall transfer function C/R is",
  "G₁G₂ / (1 + G₂H₂ + G₁G₂H₁)", "G₁G₂ / (1 + G₁G₂H₁H₂)", "G₁G₂ / (1 + G₁H₁ + G₂H₂)", "G₁G₂ / (1 − G₂H₂ + G₁G₂H₁)",
  "Inner loop around G₂: G₂/(1 + G₂H₂).\n"
  "In cascade with G₁ and closed by H₁: G₁G₂/(1 + G₂H₂) ÷ [1 + G₁G₂H₁/(1 + G₂H₂)].\n"
  "= ==G₁G₂ / (1 + G₂H₂ + G₁G₂H₁)==.\n"
  "• Each loop gain appears in the denominator with a + sign for negative feedback\n• Check: Mason gives the same result (two touching loops)", fig="c_bd2")

Q("Using Mason's gain formula, the transfer function x₅/x₁ of the signal flow graph shown is",
  "4/3", "6/3.5", "2", "6/5.5",
  "Forward path P₁ = 1 × 2 × 3 × 1 = 6.\n"
  "Loops: L₁ = 2 × (−1) = −2 (x₂–x₃), L₂ = 1 × (−0.5) = −0.5 (x₄–x₅). They do not touch.\n"
  "Δ = 1 − (L₁ + L₂) + L₁L₂ = 1 + 2.5 + 1 = 4.5; Δ₁ = 1 (the path touches both loops).\n"
  "T = 6/4.5 = ==4/3==.\n"
  "• Mason: T = Σ PₖΔₖ / Δ\n• Δ = 1 − Σ loops + Σ (non-touching pairs) − …", fig="c_sfg1")

Q("For the signal flow graph shown, the transfer function C/R is",
  "G₁G₂G₃ / (1 + G₁H₁ + G₃H₂ + G₁G₂G₃H₃ + G₁G₃H₁H₂)",
  "G₁G₂G₃ / (1 + G₁H₁ + G₃H₂ + G₁G₂G₃H₃)",
  "G₁G₂G₃ / (1 + G₁H₁ + G₃H₂ + G₁G₂G₃H₃ − G₁G₃H₁H₂)",
  "G₁G₂G₃ / (1 + G₁G₂G₃H₁H₂H₃)",
  "Loops: −G₁H₁, −G₃H₂ and −G₁G₂G₃H₃.\n"
  "Only −G₁H₁ and −G₃H₂ do not touch, product = +G₁G₃H₁H₂.\n"
  "Δ = 1 + G₁H₁ + G₃H₂ + G₁G₂G₃H₃ + G₁G₃H₁H₂; the single forward path touches every loop, so Δ₁ = 1.\n"
  "T = ==G₁G₂G₃ / (1 + G₁H₁ + G₃H₂ + G₁G₂G₃H₃ + G₁G₃H₁H₂)==.\n"
  "Tip: The product of two non-touching negative loops is positive and is added.\n"
  "• Non-touching = no common node\n• Product of 2 non-touching loops enters Δ with + sign", fig="c_sfg2")

Q("In the force–voltage analogy of the mechanical system shown, the spring constant K is analogous to",
  "reciprocal of capacitance, 1/C", "inductance L", "resistance R", "capacitance C",
  "Force–voltage (F–V): F ↔ v, M ↔ L, B ↔ R, K ↔ ==1/C==, x ↔ q, velocity ↔ i.\n"
  "Tip: In the force–current analogy, K ↔ 1/L instead.\n"
  "• F–V: M→L, B→R, K→1/C\n• F–I: M→C, B→1/R, K→1/L", fig="c_mech")

Q("The transfer function V₀(s)/Vᵢ(s) of the network shown is",
  "1 / (1 + 0.01s)", "1 / (1 + 100s)", "0.01s / (1 + 0.01s)", "50 / (1 + 0.5s)",
  "V₀/Vᵢ = R / (R + sL) = 50 / (50 + 0.5s).\n"
  "Dividing by 50: ==1 / (1 + 0.01s)==, a first-order lag with T = L/R = 0.01 s.\n"
  "• RL low-pass: T = L/R\n• Output across R → lag network", fig="c_rl")

Q("For the gear train shown, the equivalent moment of inertia referred to the motor shaft is",
  "0.6 kg·m²", "6.6 kg·m²", "1.8 kg·m²", "0.264 kg·m²",
  "J_{eq} = J₁ + J₂ (N₁/N₂)^{2} = 0.2 + 6.4 × (25/100)^{2} = 0.2 + 0.4 = ==0.6 kg·m²==.\n"
  "Tip: Load quantities shrink by the square of the gear ratio when referred to the fast (motor) side.\n"
  "• J and B referred by (N₁/N₂)^{2}\n• Torque referred by (N₁/N₂)", fig="c_gear")
Q("The transfer function V_{c}(s)/Vᵢ(s) of the series RLC network shown is",
  "8 / (s² + 4s + 8)", "4 / (s² + 4s + 8)", "8 / (s² + 2s + 8)", "1 / (s² + 4s + 8)",
  "V_{c}/Vᵢ = 1 / (LCs² + RCs + 1) = 1 / (0.125s² + 0.5s + 1).\n"
  "Multiplying by 8: ==8 / (s² + 4s + 8)== → ω_{n} = 2.83 rad/s, ζ = 0.707.\n"
  "• Series RLC across C: 1/(LCs² + RCs + 1)\n• ω_{n} = 1/√(LC), ζ = (R/2)√(C/L)", fig="c_rlc")

Q("A system is described by y'' + 5y' + 6y = 2u' + u. Its transfer function Y(s)/U(s) is",
  "(2s + 1) / (s² + 5s + 6)", "(s + 2) / (s² + 5s + 6)", "1 / (s² + 5s + 6)", "(2s + 1) / (s² + 6s + 5)",
  "With zero initial conditions, d/dt → s: (s² + 5s + 6)Y = (2s + 1)U.\n"
  "Y/U = ==(2s + 1) / (s² + 5s + 6)==; zero at −0.5, poles at −2 and −3.\n"
  "• Transfer function assumes zero initial conditions\n• Order = highest power of s in the denominator")

Q("The impulse response of a system with transfer function 4 / [(s + 2)(s + 4)] is",
  "2(e^{−2t} − e^{−4t})", "4(e^{−2t} − e^{−4t})", "2(e^{−2t} + e^{−4t})", "e^{−2t} − e^{−4t}",
  "Partial fractions: 4/[(s + 2)(s + 4)] = 2/(s + 2) − 2/(s + 4).\n"
  "Inverse Laplace: ==2(e^{−2t} − e^{−4t})==.\n"
  "• Impulse response = inverse Laplace of the transfer function\n• TF = L{impulse response}")

Q("The unit-step response of a system is c(t) = 1 − 2e^{−t} + e^{−2t}. Its transfer function is",
  "2 / [(s + 1)(s + 2)]", "1 / [(s + 1)(s + 2)]", "(s + 2) / [(s + 1)(s + 2)]", "2s / [(s + 1)(s + 2)]",
  "C(s) = 1/s − 2/(s + 1) + 1/(s + 2) = 2 / [s(s + 1)(s + 2)].\n"
  "T(s) = C(s) ÷ (1/s) = ==2 / [(s + 1)(s + 2)]==.\n"
  "Tip: Differentiating the step response gives the impulse response, whose Laplace transform is the TF.\n"
  "• TF = s × L{step response}")

Q("The DC (steady-state) gain of the transfer function (s + 4) / [(s + 2)(s + 8)] is",
  "0.25", "0.5", "1", "4",
  "DC gain = T(0) = 4 / (2 × 8) = ==0.25==.\n"
  "• DC gain: put s = 0\n• Final value of unit-step response = T(0) for a stable system")

Q("A negative-feedback system has G(s) = 10/(s + 1) and H(s) = 0.5. The closed-loop transfer function is",
  "10 / (s + 6)", "10 / (s + 11)", "10 / (s + 1.5)", "5 / (s + 6)",
  "T = G/(1 + GH) = [10/(s + 1)] / [1 + 5/(s + 1)] = ==10 / (s + 6)==.\n"
  "Tip: Feedback moves the pole from −1 to −6, so the system becomes six times faster.\n"
  "• Closed-loop pole: 1 + G(s)H(s) = 0")

Q("A closed-loop system has forward gain G = 100 and feedback H = 0.09. If G changes by 10 %, the closed-loop gain changes by about",
  "1 %", "10 %", "0.1 %", "9 %",
  "Sensitivity S = 1/(1 + GH) = 1/(1 + 9) = 0.1.\n"
  "Change in T = 0.1 × 10 % = ==1 %==.\n"
  "• S_{G}^{T} = 1/(1 + GH)\n• Feedback reduces sensitivity to forward-path changes")

Q("For F(s) = 5 / [s(s² + 9)], the final value of f(t) is",
  "not defined, because f(t) keeps oscillating", "5/9", "0", "5",
  "sF(s) = 5/(s² + 9) has poles at ±j3 on the jω-axis, so f(t) = (5/9)(1 − cos 3t) oscillates for ever.\n"
  "The final value theorem cannot be used: the final value is ==not defined== (5/9 is only the average).\n"
  "Tip: Always check that sF(s) has all poles in the left half-plane before using the final value theorem.\n"
  "• FVT valid only if sF(s) is stable\n• Poles on jω-axis or in RHP → no final value")
Q("An op-amp integrator has R = 100 kΩ in the input and C = 10 μF in the feedback path. Its transfer function V₀/Vᵢ is",
  "−1/s", "−10/s", "−s", "−0.1/s",
  "V₀/Vᵢ = −1/(sRC); RC = 100 × 10^{3} × 10 × 10^{−6} = 1 s.\n"
  "So V₀/Vᵢ = ==−1/s==.\n"
  "• Integrator: −1/(sRC)\n• Differentiator: −sRC")

Q("Positive feedback in a control system",
  "increases the gain but reduces stability", "reduces the gain and improves stability",
  "reduces the bandwidth and noise", "makes the system insensitive to parameter changes",
  "T = G/(1 − GH): the denominator is smaller, so ==gain rises but the system moves towards instability==.\n"
  "Positive feedback is used in oscillators and regenerative circuits.\n"
  "• Negative feedback: lower gain, more stability, more bandwidth\n• Positive feedback: higher gain, less stability")

Q("Which of the following is a closed-loop control system?",
  "Automatic electric iron with thermostat", "Electric toaster with a timer",
  "Traffic signal working on fixed timings", "Washing machine running on a set timer",
  "The thermostat measures the temperature and switches the heater, so the output is fed back: ==closed loop==.\n"
  "Timer-based devices do not measure the output, so they are open loop.\n"
  "• Closed loop = output measured and compared\n• Open loop = no feedback, works on timing/calibration")

Q("In an armature-controlled DC servomotor, the back EMF",
  "acts as a natural negative (velocity) feedback, giving damping", "acts as positive feedback",
  "is absent because the field is constant", "makes the motor transfer function zero order",
  "E_{b} = K_{b}ω opposes the applied voltage in proportion to speed, so it ==works like velocity feedback and adds damping==.\n"
  "• θ/V_{a} = K / [s((R_{a} + sL_{a})(Js + B) + KK_{b})]\n• Armature control: better for large motors, closed-loop nature")

Q("A field-controlled DC motor is operated with",
  "a constant armature current and variable field voltage", "a constant field current and variable armature voltage",
  "both currents varied together", "no armature supply",
  "In field control, ==armature current is held constant== and the field voltage is the control input.\n"
  "It is an open-loop type with time constant L_{f}/R_{f}, suited to small motors.\n"
  "• Field control: constant I_{a}, small motors\n• Armature control: constant field, large motors")

Q("A tachogenerator is used in a control system mainly for",
  "velocity (rate) feedback", "position measurement", "error detection between two shafts", "power amplification",
  "Its output voltage is proportional to shaft speed, e = K_{t}ω, so it gives ==velocity feedback== and improves damping.\n"
  "• Tacho TF = K_{t}s (with position input)\n• Synchro pair = error detector")

Q("In a two-phase AC servomotor, the reference and control windings are",
  "fed with voltages 90° out of phase", "fed with voltages in phase", "connected in series", "fed with DC on one winding",
  "The two windings are placed 90° apart in space and ==fed with voltages 90° apart in time==, producing a rotating field.\n"
  "Its rotor has high resistance (R/X large) to get a drooping, linear torque–speed curve.\n"
  "• High rotor resistance → negative slope, no single phasing\n• Used in low-power instrument servos")

Q("When a summing point is moved from after a block G to before it, the signal entering that summing point must pass through",
  "a block 1/G", "a block G", "a block G²", "no extra block",
  "Before the move: output = G·R ± X. After the move, X must be divided by G so the output stays the same: insert ==1/G==.\n"
  "• Summing point ahead of block → add 1/G\n• Take-off point ahead of block → add G")

Q("In Mason's gain formula, Δₖ is",
  "the value of Δ for the part of the graph not touching the k-th forward path",
  "the gain of the k-th forward path", "the sum of all individual loop gains", "the number of non-touching loops",
  "Δₖ = Δ evaluated after ==removing all loops that touch the k-th forward path==.\n"
  "• If the path touches every loop, Δₖ = 1\n• Pₖ = gain of the k-th forward path")

Q("For a liquid-level system, the flow resistance R of a valve is defined as",
  "change in head / change in flow rate", "change in flow rate / change in head",
  "change in stored volume / change in head", "head × flow rate",
  "R = dh/dq (m per m³/s) — ==change in head per unit change in flow==.\n"
  "Capacitance C = tank area = change in volume / change in head.\n"
  "• Liquid level TF: H/Q = R/(RCs + 1)\n• Time constant T = RC")

Q("In the force–current analogy, the mass M of a mechanical system is analogous to",
  "capacitance C", "inductance L", "conductance 1/R", "reciprocal of inductance 1/L",
  "Force–current (F–I): F ↔ i, M ↔ ==C==, B ↔ 1/R, K ↔ 1/L, velocity ↔ voltage.\n"
  "• F–I analogy is also called the mobility (node) analogy\n• F–V analogy is the mesh analogy")

Q("A rotating load of inertia J with viscous friction B is driven by torque T. The transfer function θ(s)/T(s) is",
  "1 / [s(Js + B)]", "1 / (Js + B)", "1 / (Js² + B)", "s / (Js + B)",
  "J d²θ/dt² + B dθ/dt = T → (Js² + Bs)θ = T.\n"
  "θ/T = ==1 / [s(Js + B)]==; speed ω/T = 1/(Js + B).\n"
  "• Position output adds a pole at the origin\n• Mechanical time constant = J/B")

Q("A major advantage of negative feedback is that it",
  "reduces the effect of disturbances and parameter changes", "increases the overall gain",
  "always makes the system unstable", "reduces the bandwidth",
  "Feedback ==reduces the effect of disturbances, noise and parameter changes== by the factor 1/(1 + GH), and widens bandwidth.\n"
  "The price is lower gain and a possible stability problem.\n"
  "• Benefits: accuracy, less sensitivity, more bandwidth\n• Costs: lower gain, more components, stability risk")

Q("A system is said to be linear if it obeys",
  "the principle of superposition (additivity and homogeneity)", "Ohm's law", "the final value theorem", "Kirchhoff's laws only",
  "A linear system satisfies ==superposition==: response to a·x₁ + b·x₂ is a·y₁ + b·y₂.\n"
  "Transfer functions apply only to linear time-invariant (LTI) systems.\n"
  "• LTI → transfer function exists\n• Saturation, dead zone, backlash are non-linearities")

Q("The open-loop transfer function G(s) = 10(s + 3) / [s²(s + 2)(s + 5)] has",
  "type 2 and order 4", "type 2 and order 2", "type 4 and order 2", "type 1 and order 4",
  "Type = number of poles at the origin = 2 (from s²).\n"
  "Order = highest power of s in the denominator = 2 + 1 + 1 = 4. So ==type 2, order 4==.\n"
  "• Type decides steady-state error\n• Order decides the number of poles / energy-storing elements")


# ============================================================ Chapter 2
chapter(2, "Time Response & Steady-State Errors",
        "Standard test signals, first- and second-order responses, damping ratio, natural frequency, rise, peak and settling time, "
        "peak overshoot, s-plane pole location, error constants, steady-state errors for step, ramp and parabolic inputs, "
        "dynamic error coefficients and velocity feedback")

Q("The unit-step response of a second-order system is shown. The closed-loop transfer function is closest to",
  "100 / (s² + 6s + 100)", "100 / (s² + 20s + 100)", "10 / (s² + 3s + 10)", "100 / (s² + 2s + 100)",
  "Peak 1.37 → M_{p} = 37 % → ζ = −ln 0.37 / √(π² + ln²0.37) ≈ 0.3.\n"
  "t_{p} = π/ω_{d} = 0.33 s → ω_{d} ≈ 9.5 → ω_{n} = ω_{d}/√(1 − ζ²) ≈ 10 rad/s.\n"
  "T(s) = ω_{n}²/(s² + 2ζω_{n}s + ω_{n}²) = ==100 / (s² + 6s + 100)==.\n"
  "Tip: Overshoot gives ζ; peak time then gives ω_{n}.\n"
  "• M_{p} = e^{−πζ/√(1−ζ²)}\n• t_{p} = π/ω_{d}", fig="d_step")

Q("The closed-loop poles of a second-order system are located as shown in the s-plane. The peak overshoot of its unit-step response is about",
  "35 %", "16 %", "53 %", "25 %",
  "σ = 1, ω_{d} = 3 → M_{p} = e^{−πσ/ω_{d}} = e^{−π/3} = 0.351 ≈ ==35 %==.\n"
  "(ζ = 1/√10 = 0.316, ω_{n} = √10 = 3.16 rad/s.)\n"
  "Tip: M_{p} = e^{−π σ/ω_{d}} directly from pole position — no need to find ζ first.\n"
  "• Pole: −σ ± jω_{d}\n• Overshoot depends only on the angle of the pole (ζ = cos θ)", fig="d_splane")

Q("The unit-step response of a first-order system is shown. Its transfer function is",
  "25 / (s + 5)", "5 / (s + 5)", "5 / (s + 0.2)", "25 / (s + 0.2)",
  "Final value K = 5; it reaches 63.2 % (3.16) at t = 0.2 s, so T = 0.2 s.\n"
  "T(s) = K/(1 + sT) = 5/(1 + 0.2s) = ==25 / (s + 5)==.\n"
  "• Time constant = time to reach 63.2 %\n• Settling time (2 %) ≈ 4T", fig="d_first")

Q("A unity-feedback type-1 system follows a unit-ramp input as shown. Its velocity error constant K_{v} is",
  "4", "0.25", "2.5", "1",
  "Steady-state error for a unit ramp = 1/K_{v} = 0.25 → K_{v} = ==4==.\n"
  "• Type 1: zero step error, finite ramp error 1/K_{v}\n• K_{v} = lim_{s→0} sG(s)", fig="d_ramp")

Q("Four unit-step responses P, Q, R and S of second-order systems are shown. The critically damped response is",
  "R", "P", "Q", "S",
  "P: undamped (ζ = 0, sustained oscillation). Q: underdamped (overshoots).\n"
  "==R: critically damped (ζ = 1)== — fastest rise with no overshoot. S: overdamped (slow, no overshoot).\n"
  "• ζ = 0 undamped, 0 < ζ < 1 underdamped\n• ζ = 1 critical, ζ > 1 overdamped", fig="d_curves")

Q("In the velocity-feedback system shown, the value of K_{t} that gives a damping ratio of 0.5 is about",
  "0.216", "0.316", "0.116", "0.5",
  "Inner loop: 10/[s(s + 1 + 10K_{t})]. Closed loop: 10/[s² + (1 + 10K_{t})s + 10].\n"
  "ω_{n} = √10 = 3.162; 2ζω_{n} = 3.162 = 1 + 10K_{t} → K_{t} = ==0.216==.\n"
  "Tip: Tacho feedback raises damping without changing ω_{n}.\n"
  "• Velocity feedback adds K_{t}s to the inner loop\n• ζ rises, ω_{n} unchanged", fig="d_tacho")

Q("A unity-feedback system has G(s) = K / [s(s + 8)]. The value of K for a damping ratio of 0.4 is",
  "100", "64", "25", "400",
  "Characteristic equation: s² + 8s + K = 0 → 2ζω_{n} = 8 → ω_{n} = 8/0.8 = 10.\n"
  "K = ω_{n}² = ==100==.\n"
  "• For K/[s(s + a)]: ω_{n} = √K, ζ = a/(2√K)\n• Raising K lowers ζ")

Q("For a second-order system with ζ = 0.6 and ω_{n} = 5 rad/s, the rise time (0–100 %) is about",
  "0.55 s", "0.79 s", "0.32 s", "0.63 s",
  "ω_{d} = 5√(1 − 0.36) = 4 rad/s; θ = cos^{−1}0.6 = 0.927 rad.\n"
  "t_{r} = (π − θ)/ω_{d} = (3.1416 − 0.927)/4 = ==0.55 s==.\n"
  "• t_{r} = (π − θ)/ω_{d}, θ = cos^{−1}ζ\n• t_{p} = π/ω_{d}")

Q("The 2 % settling time of a second-order system with ζ = 0.8 and ω_{n} = 10 rad/s is",
  "0.5 s", "0.375 s", "0.8 s", "0.4 s",
  "t_{s} (2 %) = 4/(ζω_{n}) = 4/8 = ==0.5 s==.\n"
  "• t_{s} = 4/(ζω_{n}) for 2 %, 3/(ζω_{n}) for 5 %\n• ζω_{n} = real part of the poles")

Q("A first-order system C(s)/R(s) = 1/(1 + 0.5s) is given a unit-ramp input. The steady-state error (lag) is",
  "0.5", "0", "2", "infinite",
  "For a ramp, c(t) = t − T + Te^{−t/T}; it follows the ramp with a constant lag of ==T = 0.5==.\n"
  "• First order: step error 0, ramp error = T\n• Parabolic input → error grows without limit")

Q("A unity-feedback system has G(s) = 56 / [(s + 2)(s + 4)]. The steady-state error for a unit-step input is",
  "0.125", "0.143", "0", "0.25",
  "Type 0: K_{p} = G(0) = 56/8 = 7.\n"
  "e_{ss} = 1/(1 + K_{p}) = 1/8 = ==0.125==.\n"
  "• Type 0: step error 1/(1 + K_{p})\n• Ramp and parabolic errors are infinite for type 0")

Q("A unity-feedback system has G(s) = 20(s + 1) / [s(s + 2)(s + 4)]. The steady-state error for a unit-ramp input is",
  "0.4", "2.5", "0.2", "0",
  "K_{v} = lim_{s→0} sG(s) = 20 × 1/(2 × 4) = 2.5.\n"
  "e_{ss} = 1/K_{v} = ==0.4==.\n"
  "• K_{v} = lim sG(s)\n• Ramp error = 1/K_{v}")

Q("A unity-feedback system has G(s) = 12(s + 2) / [s²(s + 6)]. For the input r(t) = 3t², the steady-state error is",
  "1.5", "0.75", "0.25", "6",
  "K_{a} = lim s²G(s) = 12 × 2/6 = 4.\n"
  "3t² = 6 × (t²/2) → R(s) = 6/s³; e_{ss} = 6/K_{a} = ==1.5==.\n"
  "Tip: Write the input as A·t²/2 before using A/K_{a}.\n"
  "• Parabolic At²/2 → e_{ss} = A/K_{a}\n• K_{a} = lim s²G(s)")

Q("A unity-feedback system with G(s) = 60 / [s(s + 12)] is given r(t) = 2 + 4t. The steady-state error is",
  "0.8", "0.4", "1.25", "infinite",
  "Type 1: the step part (2) gives zero error.\n"
  "K_{v} = 60/12 = 5; the ramp part 4t gives 4/5 = 0.8. Total ==0.8==.\n"
  "• Use superposition for combined inputs\n• Type-1: e_{step} = 0, e_{ramp} = A/K_{v}")
Q("A rotational system has J = 2 kg·m², B = 4 N·m·s/rad and K = 8 N·m/rad. Its undamped natural frequency and damping ratio are",
  "2 rad/s and 0.5", "4 rad/s and 0.5", "2 rad/s and 1", "√8 rad/s and 0.25",
  "Js² + Bs + K = 2s² + 4s + 8 → s² + 2s + 4.\n"
  "ω_{n} = √4 = 2 rad/s; ζ = 2/(2 × 2) = 0.5. So ==2 rad/s and 0.5==.\n"
  "• ω_{n} = √(K/J)\n• ζ = B/(2√(KJ))")

Q("A unity-feedback system has G(s) = 6/(s + 2). The closed-loop time constant and the final value of the unit-step response are",
  "0.125 s and 0.75", "0.5 s and 3", "0.167 s and 1", "0.125 s and 1",
  "T(s) = 6/(s + 8) = 0.75/(1 + 0.125s).\n"
  "Time constant ==0.125 s==, final value ==0.75==.\n"
  "• Feedback makes a first-order system faster\n• Final value = T(0)")

Q("A system has the characteristic equation s² + 7s + 10 = 0. Its natural (transient) response contains the terms",
  "e^{−2t} and e^{−5t}", "e^{−3.5t} sin t", "e^{2t} and e^{5t}", "e^{−7t} and e^{−10t}",
  "Roots: (s + 2)(s + 5) = 0 → s = −2, −5. Response terms ==e^{−2t} and e^{−5t}== (overdamped, ζ = 1.1).\n"
  "• Real distinct roots → overdamped\n• Complex roots → damped sine")

Q("The closed-loop poles of a system are at s = −2 ± j5. The peak time of its unit-step response is",
  "0.628 s", "1.57 s", "0.314 s", "2 s",
  "t_{p} = π/ω_{d} = π/5 = ==0.628 s==.\n"
  "• Imaginary part of pole = ω_{d}\n• Real part decides settling time")

Q("For a unity-feedback system with G(s) = 10/[s(s + 1)], the dynamic error coefficients C₀ and C₁ are",
  "0 and 0.1", "0.1 and 0", "1 and 0.1", "0 and 10",
  "E/R = 1/(1 + G) = (s + s²)/(10 + s + s²) = 0 + 0.1s + … .\n"
  "So C₀ = ==0== and C₁ = ==0.1==.\n"
  "Tip: C₀ = 1/(1 + K_{p}), C₁ = 1/K_{v}, C₂ = 1/K_{a} for unity feedback.\n"
  "• e_{ss}(t) = C₀r + C₁r' + (C₂/2!)r'' + …\n• Dynamic coefficients give error as a function of time")

Q("For an underdamped second-order system, the settling time is inversely proportional to",
  "ζω_{n}", "ω_{n} only", "ζ only", "ω_{d}",
  "t_{s} = 4/(ζω_{n}): it depends on the ==real part of the poles, ζω_{n}==.\n"
  "• Poles further left → faster settling\n• Same σ → same settling time")

Q("In the s-plane, lines of constant damping ratio are",
  "radial lines through the origin", "vertical lines", "horizontal lines", "circles centred at the origin",
  "ζ = cos θ, where θ is the angle from the negative real axis, so ==radial lines== have constant ζ (and constant overshoot).\n"
  "• Circles about the origin: constant ω_{n}\n• Vertical lines: constant σ (settling time)\n• Horizontal lines: constant ω_{d} (peak time)")

Q("Adding a zero in the left half of the s-plane to a second-order closed-loop transfer function generally",
  "increases overshoot and reduces rise time", "reduces overshoot and increases rise time",
  "has no effect on the response", "makes the system unstable",
  "A LHP zero adds a derivative-like term, so the response ==rises faster with more overshoot==.\n"
  "A closed-loop pole added does the opposite: slower, less overshoot.\n"
  "• Extra zero → faster, more overshoot\n• Extra pole → slower, more sluggish")

Q("Dominant poles of a closed-loop system are those",
  "closest to the jω-axis", "farthest from the jω-axis", "on the positive real axis", "at the origin only",
  "Poles ==nearest the imaginary axis== decay slowest, so they dominate the transient.\n"
  "Poles 5 or more times further left can usually be neglected.\n"
  "• Dominant pair → second-order approximation\n• Far poles decay quickly")

Q("The unit-step response of a critically damped second-order system is",
  "1 − (1 + ω_{n}t) e^{−ω_{n}t}", "1 − e^{−ω_{n}t} cos ω_{n}t", "1 − cos ω_{n}t", "1 − e^{−2ω_{n}t}",
  "With ζ = 1 the poles are repeated at −ω_{n}, giving ==c(t) = 1 − (1 + ω_{n}t) e^{−ω_{n}t}==.\n"
  "• Repeated real poles → t·e^{−at} term\n• ζ = 0 → 1 − cos ω_{n}t")

Q("The peak overshoot of a second-order system depends on",
  "the damping ratio only", "the natural frequency only", "both ζ and ω_{n}", "the input amplitude",
  "M_{p} = e^{−πζ/√(1−ζ²)} contains ==only ζ==.\n"
  "• ζ = 0.6 → about 9.5 %, ζ = 0.7 → about 4.6 %\n• Overshoot independent of ω_{n}")

Q("As the damping ratio of an underdamped system is increased (keeping ω_{n} constant),",
  "overshoot decreases and rise time increases", "overshoot increases and rise time decreases",
  "both overshoot and rise time decrease", "the damped frequency increases",
  "Higher ζ ==reduces overshoot but makes the rise slower==; ω_{d} = ω_{n}√(1 − ζ²) also falls.\n"
  "• Practical choice ζ ≈ 0.4–0.8\n• ζ = 0.707 → good compromise")

Q("A unit parabolic input represents",
  "a constant acceleration input", "a sudden step change", "a constant velocity input", "an impulse",
  "r(t) = t²/2 has a constant second derivative, so it is a ==constant-acceleration input==. Its Laplace transform is 1/s³.\n"
  "• Step 1/s, ramp 1/s², parabola 1/s³\n• Impulse = derivative of step")

Q("If the damping ratio of a second-order system becomes negative, its step response",
  "oscillates with growing amplitude", "settles faster", "becomes critically damped", "has zero overshoot",
  "ζ < 0 puts the poles in the right half-plane, so the e^{+σt} term ==grows without limit== — the system is unstable.\n"
  "• ζ < 0 → RHP poles → unstable\n• ζ = 0 → sustained oscillation (marginal)")

Q("For a type-1 unity-feedback system G(s) = K/[s(s + a)], increasing K",
  "reduces ζ and increases ω_{n}", "increases both ζ and ω_{n}", "reduces both ζ and ω_{n}", "has no effect on ζ",
  "ω_{n} = √K rises and ζ = a/(2√K) falls: ==ζ decreases, ω_{n} increases==.\n"
  "So more gain gives less steady-state error but more overshoot.\n"
  "• Gain vs. accuracy trade-off\n• Fix with derivative or tacho feedback")

Q("The unit-impulse response of a first-order system 1/(1 + sT) is",
  "(1/T) e^{−t/T}", "1 − e^{−t/T}", "e^{−t/T}", "t − T + Te^{−t/T}",
  "Inverse Laplace of 1/(1 + sT) = ==(1/T) e^{−t/T}==; it is the derivative of the step response 1 − e^{−t/T}.\n"
  "• Impulse = d/dt (step response)\n• Step = d/dt (ramp response)")


# ============================================================ Chapter 3
chapter(3, "Stability: Routh, Root Locus & Frequency Response",
        "Routh–Hurwitz criterion and special cases, root locus rules, breakaway points and gain on the locus, "
        "Bode and polar plots, gain and phase margins, Nyquist criterion, resonant peak and bandwidth, minimum-phase systems")

Q("The open-loop poles (×) and zero (○) of G(s)H(s) are shown. The root locus exists on the real axis",
  "between 0 and −2, and between −4 and −6", "between −2 and −4, and to the left of −6",
  "between 0 and −2 only", "between −2 and −6 only",
  "A real-axis point lies on the locus if the number of poles + zeros to its right is odd.\n"
  "0 to −2: 1 (odd) ✓; −2 to −4: 2 ✗; −4 to −6: 3 ✓; left of −6: 4 ✗.\n"
  "Locus: ==0 to −2 and −4 to −6==.\n"
  "• Odd count to the right → on locus\n• Complex poles/zeros do not count for the real axis", fig="r_pz")

Q("The asymptotic Bode magnitude plot of a minimum-phase open-loop system is shown. Its transfer function is",
  "10(1 + 0.5s) / [s(1 + 0.05s)]", "10(1 + 2s) / [s(1 + 20s)]", "20(1 + 0.5s) / [s(1 + 0.05s)]", "10(1 + 0.05s) / [s(1 + 0.5s)]",
  "Initial −20 dB/dec → one pole at the origin; 20 dB at ω = 1 → K = 10.\n"
  "Slope becomes 0 at ω = 2 → zero (1 + s/2) = (1 + 0.5s).\n"
  "Slope returns to −20 at ω = 20 → pole (1 + s/20) = (1 + 0.05s).\n"
  "G(s) = ==10(1 + 0.5s) / [s(1 + 0.05s)]==.\n"
  "• Zero: slope +20 dB/dec; pole: −20 dB/dec\n• Type-1: K = ω where the initial line crosses 0 dB", fig="r_bode")

Q("The polar plot of G(jω)H(jω) cuts the unit circle as shown. The phase margin of the system is",
  "40°", "140°", "−40°", "50°",
  "At the gain crossover |GH| = 1 and the phase is −140°.\n"
  "PM = 180° + ∠GH = 180° − 140° = ==40°== (stable).\n"
  "• PM = 180° + phase at gain crossover\n• Positive PM → stable (minimum-phase)", fig="r_polar")

Q("From the Bode plot shown, the gain margin of the system is about",
  "9.5 dB", "−9.5 dB", "2.24 dB", "0 dB",
  "At the phase crossover (phase = −180°, ω ≈ 2.24 rad/s) the magnitude is −9.5 dB.\n"
  "GM = 0 − (−9.5) = ==9.5 dB== (stable).\n"
  "• GM (dB) = −|GH| in dB at phase crossover\n• Magnitude below 0 dB at −180° → stable", fig="r_gm")

Q("For the characteristic equation s³ + 4s² + 5s + K = 0, the system is stable for",
  "0 < K < 20", "0 < K < 5", "K > 20", "0 < K < 4",
  "Routh: s³ [1, 5]; s² [4, K]; s¹ [(20 − K)/4]; s⁰ [K].\n"
  "Need 20 − K > 0 and K > 0 → ==0 < K < 20==.\n"
  "Tip: For s³ + as² + bs + c, stability needs ab > c (all coefficients positive).\n"
  "• Third-order shortcut: a₂a₁ > a₀a₃")

Q("The number of roots of s⁵ + 2s⁴ + 2s³ + 4s² + 11s + 10 = 0 lying in the right half of the s-plane is",
  "2", "0", "1", "3",
  "Routh: s⁵ [1, 2, 11]; s⁴ [2, 4, 10]; s³ [0 → ε, 6].\n"
  "s² [(4ε − 12)/ε ≈ −12/ε (large negative), 10]; s¹ [≈ 6]; s⁰ [10].\n"
  "First column: +, +, +ε, −, +, + → two sign changes → ==2 RHP roots==.\n"
  "• Zero in first column → replace with ε\n• Sign changes = number of RHP roots")

Q("A unity-feedback system has G(s) = K / [s(s + 2)(s + 5)]. The value of K for sustained oscillation and the frequency of oscillation are",
  "70 and 3.16 rad/s", "70 and 10 rad/s", "10 and 3.16 rad/s", "35 and 2.24 rad/s",
  "s³ + 7s² + 10s + K = 0. s¹ row: (70 − K)/7 = 0 → K = 70.\n"
  "Auxiliary: 7s² + 70 = 0 → s = ±j√10 → ω = ==3.16 rad/s==, K_{max} = ==70==.\n"
  "• K_{max} from s¹ row = 0\n• ω from auxiliary equation of s² row")

Q("For the characteristic equation s³ + 3s² + 3s + 9 = 0, the system",
  "is marginally stable and oscillates at 1.73 rad/s", "is stable", "has two roots in the right half-plane", "oscillates at 3 rad/s",
  "s¹ row = (9 − 9)/3 = 0 → row of zeros. Auxiliary A(s) = 3s² + 9 = 0 → s = ±j√3.\n"
  "No sign change → ==marginally stable, oscillating at 1.73 rad/s==.\n"
  "• Row of zeros → use dA/ds\n• Roots of A(s) are symmetric about the origin")
Q("For the characteristic equation s³ + 9s² + 26s + 24 = 0, the number of roots lying to the right of s = −1 is",
  "0", "1", "2", "3",
  "Put s = z − 1: z³ + 6z² + 11z + 6 = 0 (all coefficients positive; 6 × 11 > 6).\n"
  "No sign change → ==0 roots== right of −1. (Actual roots: −2, −3, −4.)\n"
  "Tip: To test relative stability, shift the axis with s = z − σ and apply Routh.\n"
  "• Relative stability: s = z − σ")

Q("For G(s)H(s) = K(s + 2) / [s(s + 4)(s + 6)(s + 8)], the centroid of the root-locus asymptotes is",
  "−5.33", "−4.5", "−6", "−4",
  "σ = (Σ poles − Σ zeros)/(P − Z) = [(0 − 4 − 6 − 8) − (−2)]/(4 − 1) = −16/3 = ==−5.33==.\n"
  "Asymptote angles: (2q + 1)180°/3 = 60°, 180°, 300°.\n"
  "• Number of asymptotes = P − Z\n• Angles = (2q + 1)180°/(P − Z)")

Q("For G(s)H(s) = K(s + 4) / [s(s + 2)], the breakaway and break-in points of the root locus are at",
  "−1.17 and −6.83", "−1 and −4", "−0.59 and −3.41", "−2 and −4",
  "K = −s(s + 2)/(s + 4). dK/ds = 0 → s² + 8s + 8 = 0 → s = −4 ± 2.83.\n"
  "Breakaway ==−1.17== (between 0 and −2) and break-in ==−6.83== (left of the zero). The locus forms a circle about the zero.\n"
  "• Breakaway/break-in: dK/ds = 0\n• Two poles + one zero → circular locus centred at the zero")

Q("For G(s)H(s) = K / [s(s + 2)(s + 6)], the value of K at the point s = −1 on the root locus is",
  "5", "3", "12", "1",
  "s = −1 is on the locus (one pole to its right). Magnitude condition:\n"
  "K = |s||s + 2||s + 6| = 1 × 1 × 5 = ==5==.\n"
  "• Magnitude condition: K = Π|pole distances| / Π|zero distances|\n• Angle condition decides whether the point is on the locus")

Q("For G(s) = 50 / [s(s + 5)], the magnitude of G(jω) at ω = 5 rad/s is about",
  "3 dB", "0 dB", "6 dB", "−3 dB",
  "|G(j5)| = 50/(5 × √(25 + 25)) = 50/35.36 = 1.414.\n"
  "20 log 1.414 = ==3 dB==.\n"
  "• |G| in dB = 20 log|G|\n• At the corner frequency the factor contributes −3 dB")

Q("A unity-feedback system has G(s) = 4 / [s(s + 1)(s + 4)]. Its gain margin is",
  "5 (≈ 14 dB)", "2 (≈ 6 dB)", "20 (≈ 26 dB)", "1.25 (≈ 2 dB)",
  "Phase crossover: tan^{−1}ω + tan^{−1}(ω/4) = 90° → ω² = 4 → ω = 2 rad/s.\n"
  "|G(j2)| = 4/(2 × √5 × √20) = 0.2 → GM = 1/0.2 = ==5 ≈ 14 dB==.\n"
  "Tip: For K/[s(s + a)(s + b)], ω_{pc} = √(ab) and K_{max} = ab(a + b).\n"
  "• GM = K_{max}/K = [1 × 4 × (1 + 4)]/4 = 5\n• GM (dB) = 20 log GM")

Q("A unity-feedback system has G(s) = 2 / [s(s + 2)]. Its phase margin is about",
  "65.5°", "45°", "24.5°", "90°",
  "Gain crossover: ω²(ω² + 4) = 4 → ω² = 0.828 → ω = 0.91 rad/s.\n"
  "∠G = −90° − tan^{−1}(0.91/2) = −114.5° → PM = ==65.5°==.\n"
  "• Find ω where |G| = 1, then PM = 180° + ∠G\n• Second-order type-1 systems have PM > 0 for all K")

Q("The open-loop transfer function has no poles in the right half-plane (P = 0). Its Nyquist plot encircles the −1 point twice in the clockwise direction. The number of closed-loop poles in the right half-plane is",
  "2", "0", "1", "4",
  "With counter-clockwise encirclements counted positive, N = −2.\n"
  "N = P − Z → Z = P − N = 0 − (−2) = ==2== → unstable.\n"
  "• N = P − Z (counter-clockwise positive)\n• Stable if Z = 0")

Q("The bandwidth of the system 1/(1 + 0.2s) is",
  "5 rad/s", "0.2 rad/s", "10 rad/s", "2.5 rad/s",
  "For 1/(1 + sT), the magnitude is −3 dB at ω = 1/T = ==5 rad/s==.\n"
  "• Bandwidth ∝ 1/rise time\n• First order: BW = 1/T")

Q("A second-order closed-loop system has a resonant peak M_{r} = 1.155. Its damping ratio is",
  "0.5", "0.707", "0.3", "0.6",
  "M_{r} = 1/(2ζ√(1 − ζ²)). With ζ = 0.5: 1/(2 × 0.5 × 0.866) = 1.155 → ==ζ = 0.5==.\n"
  "• M_{r} exists only for ζ < 0.707\n• ω_{r} = ω_{n}√(1 − 2ζ²)")

Q("The phase angle of G(s) = 10 / [s(s + 1)(s + 10)] at ω = 1 rad/s is about",
  "−140.7°", "−135°", "−180°", "−95.7°",
  "∠G = −90° − tan^{−1}(1) − tan^{−1}(0.1) = −90° − 45° − 5.7° = ==−140.7°==.\n"
  "• Each pole at the origin: −90°\n• Each real pole: −tan^{−1}(ω/a)")

Q("The open-loop transfer function G(s) = 20/s has its gain crossover frequency at",
  "20 rad/s", "1 rad/s", "√20 rad/s", "0.05 rad/s",
  "|G(jω)| = 20/ω = 1 → ω = ==20 rad/s==; the phase is −90° everywhere, so PM = 90°.\n"
  "• K/s crosses 0 dB at ω = K\n• Slope −20 dB/dec")

Q("Adding an open-loop zero (in the left half-plane) to a system generally",
  "pulls the root locus to the left and improves stability", "pushes the root locus to the right",
  "has no effect on the root locus", "always makes the system unstable",
  "A LHP zero reduces the number of asymptotes and ==bends the locus to the left==, improving relative stability.\n"
  "An added open-loop pole does the opposite.\n"
  "• Zero → stabilising (derivative action)\n• Pole → destabilising (integral action)")

Q("A non-minimum-phase transfer function has",
  "at least one zero (or pole) in the right half of the s-plane", "all poles and zeros in the left half-plane",
  "only poles at the origin", "no zeros at all",
  "If a pole or zero lies in the ==right half-plane==, the phase lag is larger than for the minimum-phase system with the same magnitude.\n"
  "• Minimum phase → magnitude decides phase uniquely\n• Transport delay e^{−sT} is also non-minimum phase")

Q("The Nichols chart is a plot of",
  "open-loop magnitude in dB versus open-loop phase", "magnitude versus frequency on log scales",
  "imaginary part versus real part of G(jω)", "pole locations versus gain",
  "The Nichols chart plots ==gain (dB) against phase (degrees)==, with constant-M and constant-N contours to read closed-loop response.\n"
  "• Bode: magnitude and phase vs log ω\n• Polar/Nyquist: Im vs Re")

Q("A conditionally stable system is one that",
  "is stable only for a certain range of gain", "is stable for all gains", "is unstable for all gains", "is marginally stable at all frequencies",
  "Its Nyquist plot crosses −180° more than once, so it is ==stable only for a band of gain== — too low or too high a gain makes it unstable.\n"
  "• Multiple phase crossovers → conditional stability")

Q("A transport (dead-time) delay e^{−sT} in the loop",
  "adds phase lag ωT without changing the magnitude, reducing the phase margin",
  "adds gain without changing the phase", "increases the phase margin", "has no effect on stability",
  "|e^{−jωT}| = 1 and ∠ = −ωT, so it ==reduces phase margin== and can make the system unstable.\n"
  "• Delay: magnitude 1, phase −ωT rad\n• Larger delay → smaller stable gain")

Q("The angle condition for a point s to lie on the root locus is that ∠G(s)H(s) equals",
  "an odd multiple of 180°", "an even multiple of 180°", "90°", "0°",
  "From 1 + GH = 0: ∠GH = ==±(2q + 1)180°== and |GH| = 1.\n"
  "• Angle condition → locus shape\n• Magnitude condition → value of K")

Q("The Nyquist stability criterion is based on",
  "the principle of argument", "the final value theorem", "the Routh array", "the superposition theorem",
  "Mapping a closed contour through F(s) = 1 + GH encircles the origin (P − Z) times — the ==principle of argument== (Cauchy).\n"
  "• Nyquist uses the open-loop frequency response\n• Gives absolute and relative stability")

Q("The polar plot of G(jω) = 1/[jω(1 + jωT)] starts and ends at",
  "∞ at −90° and 0 at −180°", "1 at 0° and 0 at −90°", "∞ at −180° and 0 at −270°", "0 at −90° and ∞ at −180°",
  "At ω → 0: |G| → ∞ at −90° (type 1). At ω → ∞: |G| → 0 at −180° (order 2).\n"
  "So ==∞∠−90° → 0∠−180°==.\n"
  "• Start angle = −90° × type\n• End angle = −90° × (poles − zeros)")

Q("For a quadratic factor 1/(1 + 2ζs/ω_{n} + s²/ω_{n}²), the phase angle at ω = ω_{n} is",
  "−90° for any ζ", "−180°", "−45°", "depends on ζ",
  "At ω = ω_{n}: denominator = j2ζ → phase = ==−90°==, regardless of ζ.\n"
  "• Quadratic phase goes 0° → −180°\n• Magnitude at ω_{n} = 1/(2ζ)")

Q("For a typical type-1 third-order system, increasing the open-loop gain K",
  "reduces both gain margin and phase margin", "increases phase margin", "increases gain margin", "leaves the margins unchanged",
  "The magnitude curve moves up, so the gain crossover moves to a higher frequency with more lag: ==both margins fall==, and beyond K_{max} the system is unstable.\n"
  "• Higher K → better accuracy, poorer stability\n• Compensators resolve the trade-off")


# ============================================================ Chapter 4
chapter(4, "Compensators, PID, State Variables & Sampled-Data Systems",
        "Lead, lag and lead–lag compensators, P, PI, PD and PID controllers, state-space models, canonical forms, "
        "state transition matrix, controllability and observability, state feedback, sampling, z-transform, "
        "pulse transfer function and stability of sampled-data systems")

Q("For the compensating network shown, the maximum phase lead and the frequency at which it occurs are",
  "19.5° at 14.1 rad/s", "30° at 10 rad/s", "19.5° at 10 rad/s", "36.9° at 14.1 rad/s",
  "T = R₁C = 0.1 s; α = R₂/(R₁ + R₂) = 0.5. TF = α(1 + sT)/(1 + αsT).\n"
  "sin φ_{m} = (1 − α)/(1 + α) = 1/3 → φ_{m} = 19.5°; ω_{m} = 1/(T√α) = 14.1 rad/s.\n"
  "Answer: ==19.5° at 14.1 rad/s==.\n"
  "• Lead: φ_{m} = sin^{−1}[(1 − α)/(1 + α)]\n• ω_{m} = geometric mean of the two corners", fig="k_lead")

Q("The op-amp circuit shown acts as a PD controller. Its proportional gain K_{p} and derivative gain K_{d} are",
  "10 and 0.1 s", "10 and 0.01 s", "0.1 and 10 s", "100 and 0.1 s",
  "V₀/Vᵢ = −(R₂/R₁)(1 + sR₁C₁) = −10(1 + 0.01s).\n"
  "K_{p} = ==10==, K_{d} = 10 × 0.01 = ==0.1 s== (sign shows inversion only).\n"
  "• Input R ∥ C → derivative action\n• Feedback R in series with C → integral action", fig="k_pd")

Q("The closed-loop poles of a sampled-data system in the z-plane are shown. The system is",
  "stable, because both poles lie inside the unit circle", "unstable, because the poles are complex",
  "marginally stable", "unstable, because the poles lie in the right half",
  "|z| = √(0.5² + 0.5²) = 0.707 < 1 → ==stable==.\n"
  "In the z-plane only the distance from the origin matters, not the side.\n"
  "• Inside unit circle → stable\n• On the circle → marginal; outside → unstable", fig="k_z")

Q("A lead compensator has transfer function (1 + 0.4s)/(1 + 0.1s). Its maximum phase lead is about",
  "36.9° at 5 rad/s", "30° at 5 rad/s", "36.9° at 2.5 rad/s", "53.1° at 5 rad/s",
  "α = 0.1/0.4 = 0.25 → sin φ_{m} = 0.75/1.25 = 0.6 → φ_{m} = 36.9°.\n"
  "ω_{m} = 1/√(0.4 × 0.1) = 5 rad/s. Answer ==36.9° at 5 rad/s==.\n"
  "• Smaller α → more lead\n• Max lead from one stage is about 60–65° in practice")

Q("A lag compensator (1 + 10s)/(1 + 50s) attenuates high-frequency signals by",
  "a factor of 0.2 (about −14 dB)", "a factor of 5 (about +14 dB)", "a factor of 0.5 (−6 dB)", "a factor of 0.02 (−34 dB)",
  "At high frequency the TF → 10s/50s = 0.2 → 20 log 0.2 = ==−14 dB==.\n"
  "This attenuation lowers the gain crossover to where the phase margin is larger.\n"
  "• Lag: improves steady-state accuracy, reduces bandwidth\n• Lead: improves transient, increases bandwidth")

Q("A PI controller has K_{p} = 2 and K_{i} = 8. Its transfer function adds",
  "a pole at the origin and a zero at s = −4", "a zero at the origin and a pole at s = −4",
  "a pole at s = −4 only", "a zero at s = −0.25",
  "G_{c} = 2 + 8/s = 2(s + 4)/s → ==pole at 0, zero at −4==.\n"
  "• PI raises the type by one → removes step error\n• PI acts like a lag compensator")

Q("A PID controller has K_{p} = 6, K_{i} = 10 and K_{d} = 0.5. The zeros it introduces are at",
  "s = −2 and s = −10", "s = −1 and s = −20", "s = −6 and s = −10", "s = −0.5 and s = −6",
  "G_{c} = (0.5s² + 6s + 10)/s = 0.5(s² + 12s + 20)/s = 0.5(s + 2)(s + 10)/s.\n"
  "Zeros at ==−2 and −10==, plus a pole at the origin.\n"
  "• PID = one pole at origin + two zeros\n• Ziegler–Nichols methods give starting values")

Q("The transfer function 10/(s³ + 8s² + 17s + 10) is written in controllable canonical (phase-variable) form. The last row of matrix A is",
  "[−10  −17  −8]", "[−8  −17  −10]", "[10  17  8]", "[0  0  1]",
  "In phase-variable form the last row is the negated denominator coefficients, lowest power first: ==[−10  −17  −8]==.\n"
  "B = [0 0 1]ᵀ and C = [10 0 0].\n"
  "• Companion matrix: 1s on the super-diagonal\n• Eigenvalues = roots of the denominator")

Q("The eigenvalues of A = [0  1; −8  −6] are",
  "−2 and −4", "2 and 4", "−1 and −8", "−3 ± j1",
  "|sI − A| = s(s + 6) + 8 = s² + 6s + 8 = (s + 2)(s + 4) → ==−2 and −4==.\n"
  "• Eigenvalues = closed-loop poles\n• Trace = sum of eigenvalues (−6), det = product (8)")

Q("For A = [−2  0; 1  −3], the state transition matrix φ(t) is",
  "[e^{−2t}  0; e^{−2t} − e^{−3t}  e^{−3t}]", "[e^{−2t}  0; e^{−3t} − e^{−2t}  e^{−3t}]",
  "[e^{−2t}  e^{−2t} − e^{−3t}; 0  e^{−3t}]", "[e^{−2t}  0; 0  e^{−3t}]",
  "(sI − A)^{−1} = 1/[(s + 2)(s + 3)] × [s + 3  0; 1  s + 2].\n"
  "φ₂₁ = L^{−1}{1/[(s + 2)(s + 3)]} = e^{−2t} − e^{−3t}.\n"
  "φ(t) = ==[e^{−2t}  0; e^{−2t} − e^{−3t}  e^{−3t}]==.\n"
  "• φ(t) = L^{−1}[(sI − A)^{−1}] = e^{At}\n• φ(0) = I")

Q("A system has A = [−1  0; 0  −2] and B = [1; 0]. The system is",
  "not controllable", "completely controllable", "controllable only if C ≠ 0", "unstable",
  "Controllability matrix [B  AB] = [1  −1; 0  0], determinant 0 → ==not controllable==.\n"
  "The second state is decoupled and receives no input.\n"
  "• Kalman: rank [B AB … Aⁿ⁻¹B] = n\n• Diagonal A: a zero row in B → uncontrollable mode")

Q("A system has A = [0  1; −2  −3] and C = [1  1]. The system is",
  "not observable", "completely observable", "not controllable", "unstable",
  "Observability matrix [C; CA] = [1  1; −2  −2], determinant 0 → ==not observable==.\n"
  "The output zero at s = −1 cancels the pole at −1.\n"
  "• Kalman: rank [C; CA; …] = n\n• Pole–zero cancellation → loss of controllability or observability")

Q("A system has A = [−1  1; 0  −4], B = [0; 1], C = [1  0] and D = 0. Its transfer function Y(s)/U(s) is",
  "1 / [(s + 1)(s + 4)]", "(s + 4) / [(s + 1)(s + 4)]", "1 / (s + 4)", "(s + 1) / (s + 4)",
  "ẋ₂ = −4x₂ + u → X₂ = U/(s + 4); ẋ₁ = −x₁ + x₂ → X₁ = X₂/(s + 1).\n"
  "Y = X₁ → ==1 / [(s + 1)(s + 4)]==.\n"
  "• T(s) = C(sI − A)^{−1}B + D\n• Poles of T(s) ⊆ eigenvalues of A")

Q("For the double-integrator plant A = [0  1; 0  0], B = [0; 1], the state-feedback gains K = [k₁  k₂] that place the closed-loop poles at −2 and −3 are",
  "k₁ = 6, k₂ = 5", "k₁ = 5, k₂ = 6", "k₁ = 2, k₂ = 3", "k₁ = −6, k₂ = −5",
  "A − BK = [0  1; −k₁  −k₂] → s² + k₂s + k₁ = 0.\n"
  "Desired (s + 2)(s + 3) = s² + 5s + 6 → ==k₁ = 6, k₂ = 5==.\n"
  "• u = −Kx moves eigenvalues to A − BK\n• Arbitrary pole placement needs full controllability")

Q("The z-transform of the sampled sequence x(k) = e^{−akT} is",
  "z / (z − e^{−aT})", "1 / (z − e^{−aT})", "z / (z − e^{aT})", "1 / (s + a)",
  "Σ e^{−akT}z^{−k} is a geometric series with ratio e^{−aT}z^{−1}, giving ==z / (z − e^{−aT})==.\n"
  "• Unit step → z/(z − 1)\n• aᵏ → z/(z − a)")

Q("A discrete system is described by y(k) − 0.6y(k − 1) + 0.08y(k − 2) = x(k). Its poles and stability are",
  "z = 0.4 and 0.2; stable", "z = 0.6 and 0.08; stable", "z = 2.5 and 5; unstable", "z = −0.4 and −0.2; unstable",
  "Y(z)(1 − 0.6z^{−1} + 0.08z^{−2}) = X(z) → poles from z² − 0.6z + 0.08 = 0.\n"
  "z = ==0.4 and 0.2==, both inside the unit circle → stable.\n"
  "• Delay y(k − n) → z^{−n}Y(z)\n• Characteristic roots must satisfy |z| < 1")

Q("With a sampling period T = 0.5 s, an s-plane pole at s = −2 maps to the z-plane point",
  "z = 0.368", "z = −1", "z = 2.718", "z = 0.5",
  "z = e^{sT} = e^{−2 × 0.5} = e^{−1} = ==0.368==.\n"
  "• z = e^{sT}\n• LHP of s ↔ inside the unit circle of z; jω-axis ↔ unit circle")

Q("The final value of x(k) whose z-transform is X(z) = z / [(z − 1)(z − 0.5)] is",
  "2", "1", "0.5", "infinite",
  "x(∞) = lim_{z→1} (z − 1)X(z) = 1/(1 − 0.5) = ==2==.\n"
  "• Final value: lim_{z→1} (z − 1)X(z) (or (1 − z^{−1})X(z))\n• Valid only if the poles of (z − 1)X(z) are inside the unit circle")

Q("For X(z) = z/(z − 0.5), the sample value x(3) is",
  "0.125", "0.5", "0.25", "1.5",
  "x(k) = (0.5)ᵏ → x(3) = 0.5³ = ==0.125==.\n"
  "• z/(z − a) ↔ aᵏ\n• Long division of X(z) also gives the samples")

Q("Using the initial value theorem, x(0) for X(z) = (2z² + z)/(z² − 0.3z + 0.1) is",
  "2", "1", "0", "10",
  "x(0) = lim_{z→∞} X(z) = 2z²/z² = ==2==.\n"
  "• Initial value: lim_{z→∞} X(z)\n• Final value: lim_{z→1} (z − 1)X(z)")

Q("A sampled-data system has open-loop pulse transfer function G(z) = K/(z − 0.5) with unity feedback. It is stable for",
  "−0.5 < K < 1.5", "0 < K < 0.5", "K < 1", "all K > 0",
  "Characteristic equation: z − 0.5 + K = 0 → z = 0.5 − K.\n"
  "|0.5 − K| < 1 → ==−0.5 < K < 1.5==.\n"
  "Tip: Unlike continuous first-order systems, a sampled loop becomes unstable at high gain.\n"
  "• Sampling reduces the stable gain range\n• Jury test for higher orders")

Q("A lead–lag compensator is used when",
  "both transient response and steady-state accuracy must be improved", "only steady-state error must be reduced",
  "only bandwidth must be reduced", "the system is already stable with large margins",
  "The lead part improves ==speed and phase margin==, while the lag part improves ==low-frequency gain (accuracy)==.\n"
  "• Lead → transient; Lag → steady state\n• Lead–lag → both")

Q("A major drawback of derivative (D) control action is that it",
  "amplifies high-frequency noise", "increases steady-state error to a ramp", "reduces damping", "adds a pole at the origin",
  "Its gain rises with frequency (K_{d}ω), so it ==amplifies noise==. It also gives no output for a constant error.\n"
  "• D: improves damping, anticipates error\n• D alone never used; always with P")

Q("Arbitrary placement of all closed-loop poles by state feedback is possible only if the system is",
  "completely controllable", "completely observable", "asymptotically stable", "of first order",
  "Pole placement (u = −Kx) needs ==complete state controllability==; observability is needed for designing an observer.\n"
  "• Controllability → pole placement\n• Observability → state estimation")

Q("The stability of a discrete-time (sampled-data) system can be checked directly in the z-domain using",
  "the Jury stability test", "the Routh array on the z-polynomial directly", "the Nichols chart", "the Hurwitz determinant in s",
  "The ==Jury test== checks whether all roots of the characteristic polynomial in z lie inside the unit circle.\n"
  "Routh can be used only after the bilinear transformation z = (1 + w)/(1 − w).\n"
  "• Jury → z-domain directly\n• Bilinear + Routh → w-domain")

Q("A zero-order hold (ZOH) in a sampled-data system introduces an approximate phase lag of",
  "ωT/2", "ωT", "90°", "zero",
  "G_{h}(s) = (1 − e^{−sT})/s behaves like a delay of T/2, adding a phase lag of about ==ωT/2==.\n"
  "• ZOH holds each sample for one period\n• Larger T → more lag → less stable")

Q("In an ON–OFF (two-position) controller, the differential gap is provided to",
  "prevent rapid switching (chattering) of the final control element", "increase the steady-state error",
  "make the output proportional to error", "remove all oscillation",
  "A small band of error with no switching ==avoids frequent ON–OFF chattering==; the output then cycles about the set point.\n"
  "• Wider gap → less wear, larger cycling\n• Used in thermostats, level controls")

Q("In terms of frequency behaviour, a phase-lead network acts like a",
  "high-pass filter", "low-pass filter", "band-stop filter", "all-pass filter",
  "It passes high frequencies with less attenuation than low frequencies, so it is a ==high-pass filter==; the lag network is low-pass.\n"
  "• Lead: increases bandwidth, speeds response\n• Lag: reduces bandwidth, filters noise")

Q("Integral wind-up in a PI or PID controller occurs when",
  "the actuator saturates while the integral term keeps accumulating the error", "the derivative gain is too small",
  "the proportional band is too wide", "the sampling time is too short",
  "During ==actuator saturation== the integrator keeps adding error, so the output overshoots badly when the error reverses.\n"
  "Anti-wind-up schemes clamp or reset the integrator during saturation.\n"
  "• Wind-up → large overshoot, slow recovery\n• Cure: clamping, back-calculation")
Q("Two blocks G₁ and G₂ are in cascade with a sampler between them. The overall pulse transfer function is",
  "G₁(z)·G₂(z)", "G₁G₂(z)", "G₁(z) + G₂(z)", "G₁(z)/G₂(z)",
  "With a sampler between the blocks, each is z-transformed separately: ==G₁(z)G₂(z)==.\n"
  "Without the sampler, the product is transformed first: G₁G₂(z), which is generally different.\n"
  "• Sampler between → G₁(z)G₂(z)\n• No sampler → Z{G₁(s)G₂(s)}")

# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-control-ch.py"))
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
    tid = "tnpsc-ae-control-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Control Systems · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Control Systems, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-control-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
