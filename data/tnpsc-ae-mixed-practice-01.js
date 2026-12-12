// TNPSC AE (Electrical) – Paper I style sample. All MCQ, 1.5 marks each, no negative marking.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-mixed-practice-01"] = {
  id: "tnpsc-ae-mixed-practice-01",
  exam: "TNPSC AE",
  title: "Mixed Practice – Test 1",
  duration: 20,
  negativeFraction: 0,
  instructions: [
    "All questions are multiple choice with one correct answer.",
    "Each question carries 1.5 marks. There is no negative marking, so attempt every question.",
    "The test submits automatically when the timer reaches zero."
  ],
  sections: [
    {
      name: "Electrical Engineering",
      questions: [
        {
          type: "mcq", marks: 1.5,
          text: "The unit of reactive power is",
          options: ["Watt", "VA", "VAR", "Joule"],
          answer: 2,
          explanation: "Reactive power Q = VI sin φ is measured in volt-ampere reactive (VAR). VA is for apparent power, W for real power."
        },
        {
          type: "mcq", marks: 1.5,
          text: "Kirchhoff's Current Law is based on the law of conservation of",
          options: ["Energy", "Charge", "Momentum", "Mass"],
          answer: 1,
          explanation: "KCL states the sum of currents entering a node equals the sum leaving. Charge cannot accumulate at a node, so it follows from conservation of charge. (KVL follows from conservation of energy.)"
        },
        {
          type: "mcq", marks: 1.5,
          text: "If the field winding of a DC shunt motor running at no load gets opened, the motor will",
          options: ["Stop immediately", "Run at dangerously high speed", "Run at lower speed", "Continue at the same speed"],
          answer: 1,
          explanation: "Speed N ∝ E<sub>b</sub>/φ. When the field opens, φ falls to the small residual value, so the speed rises dangerously. That is why shunt motors use a no-field release."
        },
        {
          type: "mcq", marks: 1.5,
          text: "The efficiency of a transformer is maximum when",
          options: ["Copper loss = Iron loss", "Copper loss = 2 × Iron loss", "Iron loss is zero", "It runs at no load"],
          answer: 0,
          explanation: "Efficiency is maximum when the variable (copper) loss equals the constant (iron) loss."
        },
        {
          type: "mcq", marks: 1.5,
          text: "The Buchholz relay is used to protect",
          options: ["Alternators", "Transmission lines", "Oil-immersed transformers", "Induction motors"],
          answer: 2,
          explanation: "The Buchholz relay is a gas-actuated relay fitted between the main tank and the conservator of oil-immersed transformers. It detects internal (incipient) faults."
        },
        {
          type: "mcq", marks: 1.5,
          text: "Skin effect in a conductor increases with an increase in",
          options: ["Frequency", "Resistivity", "Temperature only", "Length"],
          answer: 0,
          explanation: "Skin depth δ = √(2ρ / ωμ) decreases as frequency rises, so current crowds near the surface and the skin effect increases."
        },
        {
          type: "mcq", marks: 1.5,
          text: "The Ferranti effect in long transmission lines refers to",
          options: [
            "Receiving-end voltage being higher than sending-end voltage at light or no load",
            "Sending-end voltage being much higher than receiving-end voltage at full load",
            "Corona loss in bad weather",
            "Current flowing on the surface of the conductor"
          ],
          answer: 0,
          explanation: "At light or no load, the line's charging current flowing through the series inductance raises the receiving-end voltage above the sending-end voltage."
        },
        {
          type: "mcq", marks: 1.5,
          text: "The most frequently occurring fault in a power system is",
          options: ["Three-phase symmetrical fault", "Line-to-line fault", "Double line-to-ground fault", "Single line-to-ground fault"],
          answer: 3,
          explanation: "Single line-to-ground faults make up about 70–80 % of all faults. The symmetrical 3-phase fault is the rarest but the most severe."
        },
        {
          type: "mcq", marks: 1.5,
          text: "The instrument used to measure insulation resistance is",
          options: ["Ammeter", "Megger", "Wattmeter", "Potentiometer"],
          answer: 1,
          explanation: "A megger (megohmmeter) applies a high DC test voltage to measure insulation resistance in megohms."
        },
        {
          type: "mcq", marks: 1.5,
          text: "An SCR (thyristor) is normally turned ON by",
          options: ["Applying a gate pulse while forward biased", "Reverse biasing the anode", "Removing the gate signal", "Reducing anode current below holding current"],
          answer: 0,
          explanation: "With the anode positive with respect to the cathode, a positive gate pulse triggers the SCR into conduction. Reducing the current below the holding current turns it OFF."
        },
        {
          type: "mcq", marks: 1.5,
          text: "The form factor of a pure sinusoidal wave is",
          options: ["1.0", "1.11", "1.414", "1.732"],
          answer: 1,
          explanation: "Form factor = RMS / average = (V<sub>m</sub>/√2) / (2V<sub>m</sub>/π) = π / (2√2) ≈ 1.11. (The peak factor is 1.414.)"
        },
        {
          type: "mcq", marks: 1.5,
          text: "The power factor of a purely inductive circuit is",
          options: ["Unity", "Zero lagging", "Zero leading", "0.707 lagging"],
          answer: 1,
          explanation: "In a pure inductor, current lags voltage by 90°, so cos 90° = 0 (lagging)."
        },
        {
          type: "mcq", marks: 1.5,
          text: "A star-delta starter reduces the starting line current of a 3-phase induction motor to ______ of the direct-on-line value.",
          options: ["1/√3", "1/3", "1/2", "1/9"],
          answer: 1,
          explanation: "In star, each phase gets V/√3, so phase current drops by √3. The delta line current is √3 × phase current, so overall the line current becomes 1/3 of DOL. Starting torque also becomes 1/3."
        },
        {
          type: "mcq", marks: 1.5,
          text: "The working of a transformer is based on",
          options: ["Ohm's law", "Faraday's law of electromagnetic induction", "Coulomb's law", "Lenz's law only"],
          answer: 1,
          explanation: "A transformer works on mutual induction: the alternating flux from the primary induces an EMF in the secondary (Faraday's law)."
        },
        {
          type: "mcq", marks: 1.5,
          text: "A synchronous motor runs at",
          options: ["Slightly less than synchronous speed", "Synchronous speed only", "Speed that falls with load", "Speed above synchronous speed"],
          answer: 1,
          explanation: "A synchronous motor runs only at N<sub>s</sub> = 120f/P at all loads. If overloaded it pulls out of step and stops."
        }
      ]
    }
  ]
};
