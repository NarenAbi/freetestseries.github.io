// Quick revision notes, one entry per subject, shown on notes.html.
// status: "ready" (notes file exists in data/notes/<slug>.js) or "soon" (card shows "Coming soon").
// To publish a subject: add data/notes/<slug>.js, then set status "ready", topics, minutes and updated here.
window.NOTES_INDEX = [
  { slug: "circuits", subject: "Electrical Circuits", glyph: "Ω", tone: "r", status: "ready",
    summary: "All of Unit I: laws, star–delta, nodal/mesh, theorems, transients, AC, power, resonance, coupled coils, three-phase, two-port and graphs.", topics: 16, minutes: 45, updated: "2026-12-12",
    book: { dir: "notes/circuits/", pdf: "circuits-notes.pdf", pages: 58, w: 875, h: 1240, edition: "Dec 2026" } },
  { slug: "em-fields", subject: "Electric and Magnetic Fields", glyph: "∇", tone: "y", status: "soon",
    summary: "Coulomb, Gauss, potential, capacitance, Biot–Savart, Ampère, Faraday and Maxwell's equations." },
  { slug: "measurements", subject: "Measurements and Instrumentation", glyph: "⏚", tone: "b", status: "soon",
    summary: "Errors, indicating instruments, bridges, instrument transformers, CRO and transducers." },
  { slug: "control-systems", subject: "Control Systems", glyph: "G(s)", tone: "t", status: "soon",
    summary: "Transfer functions, time response, stability, root locus, Bode and Nyquist, compensators." },
  { slug: "machines", subject: "Electrical Machines", glyph: "⚙", tone: "r", status: "soon",
    summary: "Transformers, DC machines, induction motors and synchronous machines." },
  { slug: "power-systems", subject: "Power Systems", glyph: "kV", tone: "y", status: "soon",
    summary: "Generation, transmission lines, per-unit, load flow, faults, stability and protection." },
  { slug: "electronics", subject: "Analog and Digital Electronics", glyph: "▷|", tone: "b", status: "soon",
    summary: "Diodes, BJTs, FETs, op-amps, oscillators, logic gates, combinational and sequential circuits." },
  { slug: "power-electronics", subject: "Power Electronics and Drives", glyph: "SCR", tone: "t", status: "soon",
    summary: "Power devices, rectifiers, choppers, inverters, AC controllers and motor drives." },
  { slug: "processors", subject: "Digital Processors and Communication", glyph: "μP", tone: "r", status: "soon",
    summary: "8085/8086, microcontrollers, signals and systems, modulation and data communication." },
  { slug: "renewable-energy", subject: "Renewable Energy Sources and Storage Devices", glyph: "☀", tone: "y", status: "soon",
    summary: "Solar PV, MPPT, wind, biomass, fuel cells, batteries and energy storage." }
];
