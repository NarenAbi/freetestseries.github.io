// Quick revision notes, one entry per subject, shown on notes.html.
// status: "ready" (notes file exists in data/notes/<slug>.js) or "soon" (card shows "Coming soon").
// book: the handwritten-style notebook (flipbook page images; read on the site, no download). quick: false = notebook only, no typed quick notes.
// To publish a subject: add data/notes/<slug>.js, then set status "ready", topics, minutes and updated here.
window.NOTES_INDEX = [
  { slug: "circuits", subject: "Electrical Circuits", glyph: "Ω", tone: "r", status: "ready", quick: false,
    summary: "All of Unit I: laws, star–delta, nodal/mesh, theorems, transients, AC, power, resonance, coupled coils, three-phase, two-port and graphs.", topics: 16, updated: "2026-12-12",
    book: { dir: "notes/circuits/", pages: 58, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "em-fields", subject: "Electric and Magnetic Fields", glyph: "∇", tone: "y", status: "ready", quick: false,
    summary: "Vector calculus, Coulomb, Gauss, potential & energy, conductors, dielectrics & boundaries, Laplace, capacitance, Biot–Savart, Ampère, magnetic forces, materials & circuits, Faraday & inductance, Maxwell's equations & EM waves.", topics: 14, updated: "2026-12-14",
    book: { dir: "notes/em-fields/", pages: 68, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "measurements", subject: "Measurements and Instrumentation", glyph: "⏚", tone: "b", status: "ready", quick: false,
    summary: "Errors & statistics, PMMC / MI / dynamometer meters, power & energy, bridges, CT & PT, digital meters, CRO and every transducer — in one handwritten notebook.",
    topics: 17, updated: "2026-12-14",
    book: { dir: "notes/measurements/", pages: 98, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "control-systems", subject: "Control Systems", glyph: "G(s)", tone: "t", status: "ready", quick: false,
    summary: "Modelling & analogies, block diagrams, SFG, time response, steady-state error, Routh, root locus, Bode, polar & Nyquist, margins, PID, compensators, state space, servo components.", topics: 15, updated: "2026-12-13",
    book: { dir: "notes/control-systems/", pages: 65, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "machines", subject: "Electrical Machines", glyph: "⚙", tone: "r", status: "soon",
    summary: "Transformers, DC machines, induction motors and synchronous machines." },
  { slug: "power-systems", subject: "Power Systems", glyph: "kV", tone: "y", status: "ready", quick: false,
    summary: "Per-unit, generation (thermal, hydro, nuclear, solar, wind), load curves & tariffs, sag & corona, line constants & performance, travelling waves, voltage control, insulators & cables, HVDC & FACTS, distribution, load flow, faults, stability, switchgear, protection, economic dispatch.", topics: 17, updated: "2026-12-16",
    book: { dir: "notes/power-systems/", pages: 124, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "digital-electronics", subject: "Digital Electronics", glyph: "01", tone: "b", status: "ready", quick: false,
    summary: "Number systems & codes, gates, Boolean algebra, K-map, adders, MUX, decoders, flip-flops, counters, state machines, ADC/DAC, memories, logic families, 555.", topics: 12, updated: "2026-12-12",
    book: { dir: "notes/digital-electronics/", pages: 68, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "analog-electronics", subject: "Analog Electronics", glyph: "▷|", tone: "t", status: "ready", quick: false,
    summary: "Diodes & special diodes, rectifiers & filters, clippers/clampers, regulators, BJT/JFET/MOSFET biasing & amplifiers, current mirrors, multistage, feedback, power & differential amplifiers, op-amps, active filters, oscillators, 555 timer.", topics: 18, updated: "2026-12-13",
    book: { dir: "notes/analog-electronics/", pages: 83, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "power-electronics", subject: "Power Electronics and Drives", glyph: "SCR", tone: "t", status: "ready", quick: false,
    summary: "Power diode, BJT, MOSFET, IGBT, SCR & family, firing, protection, commutation, 1φ/3φ rectifiers, dual converter, choppers & SMPS, inverters & PWM, AC controllers, cycloconverters, drives, UPS.", topics: 16, updated: "2026-12-13",
    book: { dir: "notes/power-electronics/", pages: 76, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "processors", subject: "Digital Processors and Communication", glyph: "μP", tone: "r", status: "soon",
    summary: "8085/8086, microcontrollers, signals and systems, modulation and data communication." },
  { slug: "renewable-energy", subject: "Renewable Energy Sources and Storage Devices", glyph: "☀", tone: "y", status: "soon",
    summary: "Solar PV, MPPT, wind, biomass, fuel cells, batteries and energy storage." }
];
