// List of tests shown on the home page.
// category: "full" = full-length mock tests (Paper I pattern); "subject" = subject-wise tests.
// Subject-wise tests are named "<subject> – Test <number>". The next paper on the same
// subject should use the same subject name with number 2 (id e.g. tnpsc-ae-machines-02).
window.TEST_INDEX = [
  {
    id: "tnpsc-ae-full-mock-01",
    exam: "TNPSC AE",
    category: "full",
    subject: "Full Mock",
    number: 1,
    title: "Full Mock Test 1",
    description: "Full-length model paper: 200 questions across all 11 subjects, including 18 diagram-based questions, 3 hours, with section-wise analysis and worked solutions. No negative marking.",
    questions: 200,
    marks: 300,
    duration: 180
  },
  {
    id: "tnpsc-ae-full-mock-02",
    exam: "TNPSC AE",
    category: "full",
    subject: "Full Mock",
    number: 2,
    title: "Full Mock Test 2",
    description: "Latest-pattern model paper: 200 questions in the same subjects, order and style as the recent Code 400 paper, with new numbers and twists, including 19 diagram-based questions. 3 hours, worked solutions with highlighted answers and exam tips. No negative marking.",
    questions: 200,
    marks: 300,
    duration: 180
  },
  {
    id: "tnpsc-ae-full-mock-03",
    exam: "TNPSC AE",
    category: "full",
    subject: "Full Mock",
    number: 3,
    title: "Full Mock Test 3",
    description: "Modelled on the 2025 Code 400 paper: 200 questions in the same subjects, order and style, including circuit diagrams, graphs, a signal flow graph and a flowchart. 3 hours, worked solutions with a Quick recap of related exam points. No negative marking.",
    questions: 200,
    marks: 300,
    duration: 180
  },
  {
    id: "tnpsc-ae-full-mock-04",
    exam: "TNPSC AE",
    category: "full",
    subject: "Full Mock",
    number: 4,
    title: "Full Mock Test 4",
    description: "Modelled on the 2025 Code 400 paper (Electronics first, EM Fields last): 200 questions in the same subjects, counts and style, with 31 diagram and graph questions — circuits, K-map, block diagrams, waveforms and machine curves. 3 hours, worked solutions with a Quick recap of related exam points. No negative marking.",
    questions: 200,
    marks: 300,
    duration: 180
  },
  {
    id: "tnpsc-ae-full-mock-05",
    exam: "TNPSC AE",
    category: "full",
    subject: "Full Mock",
    number: 5,
    title: "Full Mock Test 5",
    description: "Modelled question by question on the TNMAWS 2024 Electrical Engineering (Degree) paper: the same 200 questions in the same order with the same 16 diagrams. Theory questions keep their concepts; numerical questions use new values, each answer worked step by step with a Quick recap. 3 hours, no negative marking.",
    questions: 200,
    marks: 300,
    duration: 180
  },
  {
    id: "tnpsc-ae-circuits-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Electrical Circuits",
    number: 1,
    title: "Electrical Circuits – Test 1",
    description: "100 questions in the TNPSC / TNEB style — 51 diagram questions: find the resistance, voltage, current, Thevenin equivalent, power or response from the circuit or graph. Worked solutions with Quick recaps. No negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-em-fields-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Electric and Magnetic Fields",
    number: 1,
    title: "Electric and Magnetic Fields – Test 1",
    description: "Full-length subject test with step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-measurements-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Measurements and Instrumentation",
    number: 1,
    title: "Measurements and Instrumentation – Test 1",
    description: "Full-length subject test: instruments, bridges, CT/PT, CRO, transducers and digital instruments, with circuit diagrams and step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-control-systems-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Control Systems",
    number: 1,
    title: "Control Systems – Test 1",
    description: "Full-length subject test with block diagrams, Routh arrays and step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-machines-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Electrical Machines",
    number: 1,
    title: "Electrical Machines – Test 1",
    description: "Full-length subject test: DC machines, transformers, induction, synchronous and special machines, with circuit diagrams and step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-power-systems-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Power Systems",
    number: 1,
    title: "Power Systems – Test 1",
    description: "Full-length subject test with figures and detailed solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-electronics-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Analog and Digital Electronics",
    number: 1,
    title: "Analog and Digital Electronics – Test 1",
    description: "Full-length subject test: diodes, transistors, amplifiers, op-amps, 555 timer, logic gates, K-maps, MUX and memories, with circuit diagrams and step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-power-electronics-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Power Electronics and Drives",
    number: 1,
    title: "Power Electronics and Drives – Test 1",
    description: "Full-length subject test: power devices, rectifiers, choppers, inverters, AC controllers, UPS and electric drives, with circuit diagrams and step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-processors-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Digital Processors and Communication",
    number: 1,
    title: "Digital Processors and Communication – Test 1",
    description: "Full-length subject test on 8085/8086 microprocessors, 8051, peripherals, DSP and communication systems, with program-based questions, figures and step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  },
  {
    id: "tnpsc-ae-renewable-energy-01",
    exam: "TNPSC AE",
    category: "subject",
    subject: "Renewable Energy Sources and Storage Devices",
    number: 1,
    title: "Renewable Energy Sources and Storage Devices – Test 1",
    description: "Full-length subject test on solar PV, MPPT, wind, biomass, fuel cells, batteries, energy storage and smart grids, with figures and step-by-step solutions. Five options including (E) Answer not known, no negative marking.",
    questions: 100,
    marks: 150,
    duration: 90
  }
];
