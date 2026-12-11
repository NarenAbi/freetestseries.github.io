// GATE EE sample test.
// Question types:
//   "mcq" – one correct option.     answer: index of option (0 = A, 1 = B, ...)
//   "msq" – one or more correct.     answer: array of indices, e.g. [0, 2]
//   "nat" – numerical answer typed.  answer: { min: x, max: y } (inclusive range)
// Negative marking: "negativeFraction" applies to MCQ only (GATE rule: 1/3 of the marks).
(window.TEST_DATA = window.TEST_DATA || {})["gate-ee-mock-01"] = {
  id: "gate-ee-mock-01",
  exam: "GATE EE",
  title: "GATE Electrical – Mini Mock 1",
  duration: 30,
  negativeFraction: 1 / 3,
  instructions: [
    "MCQ: one correct option. Wrong answer: −1/3 mark for 1-mark questions, −2/3 for 2-mark questions.",
    "MSQ: one or more correct options. Full marks only if you select exactly all correct options. No negative marking.",
    "NAT: type a numerical answer. No negative marking.",
    "The test submits automatically when the timer reaches zero."
  ],
  sections: [
    {
      name: "General Aptitude",
      questions: [
        {
          type: "mcq", marks: 1,
          text: "Choose the word most nearly <b>opposite</b> in meaning to <i>EPHEMERAL</i>.",
          options: ["Transient", "Permanent", "Fragile", "Brief"],
          answer: 1,
          explanation: "Ephemeral means lasting a very short time. Its opposite is permanent."
        },
        {
          type: "mcq", marks: 1,
          text: "What is the next number in the series: 2, 6, 12, 20, 30, ?",
          options: ["40", "42", "44", "48"],
          answer: 1,
          explanation: "The differences are 4, 6, 8, 10, so the next difference is 12: 30 + 12 = 42. (Each term is n(n+1).)"
        },
        {
          type: "nat", marks: 2,
          text: "A train 150 m long passes a pole in 10 s. How long (in seconds) will it take to cross a platform 300 m long?",
          answer: { min: 30, max: 30 },
          explanation: "Speed = 150 / 10 = 15 m/s. Distance to cross the platform = 150 + 300 = 450 m. Time = 450 / 15 = <b>30 s</b>."
        }
      ]
    },
    {
      name: "Electrical Engineering",
      questions: [
        {
          type: "mcq", marks: 1,
          text: "Resistors of 6 Ω and 3 Ω are connected in parallel. The equivalent resistance is",
          options: ["9 Ω", "4.5 Ω", "2 Ω", "1.5 Ω"],
          answer: 2,
          explanation: "R<sub>eq</sub> = (6 × 3) / (6 + 3) = 18 / 9 = 2 Ω."
        },
        {
          type: "nat", marks: 2,
          text: "A series RL circuit has R = 10 Ω and L = 0.1 H. Its time constant, in milliseconds, is ______.",
          answer: { min: 10, max: 10 },
          explanation: "τ = L / R = 0.1 / 10 = 0.01 s = <b>10 ms</b>."
        },
        {
          type: "msq", marks: 2,
          text: "Which of the following are true for an <b>ideal</b> transformer?",
          options: [
            "Winding resistances are zero (no copper loss)",
            "There is no core loss",
            "The core has infinite permeability",
            "V<sub>1</sub>/V<sub>2</sub> = N<sub>2</sub>/N<sub>1</sub>"
          ],
          answer: [0, 1, 2],
          explanation: "An ideal transformer has no losses and a core of infinite permeability (zero magnetising current). The voltage ratio equals the turns ratio, V<sub>1</sub>/V<sub>2</sub> = N<sub>1</sub>/N<sub>2</sub>, so option D is false."
        },
        {
          type: "mcq", marks: 1,
          text: "The synchronous speed of a 4-pole, 50 Hz induction motor is",
          options: ["3000 rpm", "1500 rpm", "1000 rpm", "750 rpm"],
          answer: 1,
          explanation: "N<sub>s</sub> = 120f / P = 120 × 50 / 4 = 1500 rpm."
        },
        {
          type: "nat", marks: 1,
          text: "A 4-pole, 50 Hz induction motor runs at 1440 rpm. Its slip, in percent, is ______.",
          answer: { min: 4, max: 4 },
          explanation: "N<sub>s</sub> = 1500 rpm. Slip s = (1500 − 1440) / 1500 = 0.04 = <b>4 %</b>."
        },
        {
          type: "mcq", marks: 2,
          text: "The characteristic equation of a second-order system is s<sup>2</sup> + 4s + 16 = 0. The damping ratio ζ is",
          options: ["0.25", "0.5", "0.707", "1"],
          answer: 1,
          explanation: "Compare with s<sup>2</sup> + 2ζω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>: ω<sub>n</sub><sup>2</sup> = 16 → ω<sub>n</sub> = 4. 2ζω<sub>n</sub> = 4 → ζ = 4 / 8 = 0.5."
        },
        {
          type: "mcq", marks: 1,
          text: "The average output voltage of a single-phase full-wave diode rectifier with peak input voltage V<sub>m</sub> (resistive load) is",
          options: ["V<sub>m</sub>/π", "2V<sub>m</sub>/π", "V<sub>m</sub>/2", "V<sub>m</sub>/√2"],
          answer: 1,
          explanation: "V<sub>avg</sub> = (1/π) ∫<sub>0</sub><sup>π</sup> V<sub>m</sub> sin ωt d(ωt) = 2V<sub>m</sub>/π."
        },
        {
          type: "nat", marks: 2,
          text: "A balanced 3-phase load draws 10 A line current from a 400 V (line) supply at 0.8 power factor. The real power consumed, in kW, is ______ (round off to two decimal places).",
          answer: { min: 5.50, max: 5.58 },
          explanation: "P = √3 V<sub>L</sub> I<sub>L</sub> cos φ = 1.732 × 400 × 10 × 0.8 ≈ 5542.6 W ≈ <b>5.54 kW</b>."
        },
        {
          type: "msq", marks: 1,
          text: "Which of the following systems are <b>linear and time-invariant</b>? (x = input, y = output)",
          options: ["y(t) = 2x(t)", "y(t) = x<sup>2</sup>(t)", "y(t) = t·x(t)", "y(t) = x(t − 3)"],
          answer: [0, 3],
          explanation: "y = x<sup>2</sup> is non-linear. y = t·x(t) is linear but time-varying (its gain changes with t). Scaling (A) and pure delay (D) are both LTI."
        },
        {
          type: "mcq", marks: 1,
          text: "The SI unit of magnetic flux density is",
          options: ["Weber", "Tesla", "Henry", "Ampere-turn"],
          answer: 1,
          explanation: "Magnetic flux density B is measured in tesla (T) = Wb/m<sup>2</sup>. Weber is the unit of flux."
        },
        {
          type: "mcq", marks: 2,
          text: "A PMMC meter has a full-scale current of 1 mA and internal resistance of 100 Ω. The series resistance needed to use it as a 0–10 V voltmeter is",
          options: ["9900 Ω", "10000 Ω", "9000 Ω", "10100 Ω"],
          answer: 0,
          explanation: "Total resistance = 10 V / 1 mA = 10 000 Ω. Series resistance = 10 000 − 100 = <b>9900 Ω</b>."
        },
        {
          type: "nat", marks: 1,
          text: "The decimal equivalent of the binary number 1011<sub>2</sub> is ______.",
          answer: { min: 11, max: 11 },
          explanation: "1×8 + 0×4 + 1×2 + 1×1 = 11."
        },
        {
          type: "mcq", marks: 2,
          text: "An ideal op-amp is used as an inverting amplifier with R<sub>f</sub> = 100 kΩ and R<sub>in</sub> = 10 kΩ. The voltage gain is",
          options: ["−10", "+10", "−11", "+11"],
          answer: 0,
          explanation: "Inverting amplifier gain = −R<sub>f</sub>/R<sub>in</sub> = −100k / 10k = −10. (+11 would be the non-inverting gain.)"
        }
      ]
    }
  ]
};
