// Quick revision notes: Electrical Circuits (sample, to be replaced by the uploaded PDF notes).
// Building blocks: <div class="formula-grid"> of <div class="formula"><span>label</span><b>equation</b></div>,
// <div class="callout tip|trap|key"><b>Title</b> text</div>, <ul class="points">, <table class="note-table">.
(window.NOTE_DATA = window.NOTE_DATA || {})["circuits"] = {
  slug: "circuits",
  subject: "Electrical Circuits",
  intro: "The formulas and facts asked most often in TNPSC AE Paper I, on one page. Read a section, then tick it as revised.",
  sections: [
    {
      id: "laws",
      title: "Basic laws and network reduction",
      html: `
<div class="formula-grid">
  <div class="formula"><span>Ohm's law</span><b>V = I R</b></div>
  <div class="formula"><span>Power</span><b>P = V I = I<sup>2</sup>R = V<sup>2</sup>/R</b></div>
  <div class="formula"><span>Series</span><b>R<sub>eq</sub> = R<sub>1</sub> + R<sub>2</sub> + …</b></div>
  <div class="formula"><span>Parallel</span><b>1/R<sub>eq</sub> = 1/R<sub>1</sub> + 1/R<sub>2</sub> + …</b></div>
  <div class="formula"><span>Voltage divider</span><b>V<sub>1</sub> = V · R<sub>1</sub>/(R<sub>1</sub> + R<sub>2</sub>)</b></div>
  <div class="formula"><span>Current divider</span><b>I<sub>1</sub> = I · R<sub>2</sub>/(R<sub>1</sub> + R<sub>2</sub>)</b></div>
</div>
<ul class="points">
  <li><b>KCL</b>: the sum of currents entering a node is zero (conservation of charge).</li>
  <li><b>KVL</b>: the sum of voltages around any closed loop is zero (conservation of energy).</li>
</ul>
<h4>Star ↔ delta conversion</h4>
<div class="formula-grid">
  <div class="formula"><span>Δ → Y</span><b>R<sub>A</sub> = R<sub>AB</sub>R<sub>CA</sub> / (R<sub>AB</sub> + R<sub>BC</sub> + R<sub>CA</sub>)</b></div>
  <div class="formula"><span>Y → Δ</span><b>R<sub>AB</sub> = (R<sub>A</sub>R<sub>B</sub> + R<sub>B</sub>R<sub>C</sub> + R<sub>C</sub>R<sub>A</sub>) / R<sub>C</sub></b></div>
</div>
<div class="callout key"><b>Remember</b> For three equal resistors, R<sub>Y</sub> = R<sub>Δ</sub> / 3.</div>`
    },
    {
      id: "theorems",
      title: "Network theorems",
      html: `
<table class="note-table">
  <thead><tr><th>Theorem</th><th>Key result</th><th>Valid for</th></tr></thead>
  <tbody>
    <tr><td>Thevenin</td><td>V<sub>Th</sub> = open-circuit voltage; R<sub>Th</sub> seen with sources killed</td><td>Linear networks</td></tr>
    <tr><td>Norton</td><td>I<sub>N</sub> = short-circuit current; R<sub>N</sub> = R<sub>Th</sub>; I<sub>N</sub> = V<sub>Th</sub>/R<sub>Th</sub></td><td>Linear networks</td></tr>
    <tr><td>Superposition</td><td>Response = sum of responses to each source acting alone</td><td>Linear networks (not for power)</td></tr>
    <tr><td>Max power transfer</td><td>DC: R<sub>L</sub> = R<sub>Th</sub>; AC: Z<sub>L</sub> = Z<sub>Th</sub>*</td><td>Linear, bilateral</td></tr>
    <tr><td>Reciprocity</td><td>Ratio of response to excitation is unchanged when they swap places</td><td>Linear, bilateral, single source</td></tr>
    <tr><td>Tellegen</td><td>Σ v<sub>k</sub> i<sub>k</sub> = 0 over all branches</td><td>Any lumped network</td></tr>
  </tbody>
</table>
<div class="formula-grid">
  <div class="formula"><span>Maximum power</span><b>P<sub>max</sub> = V<sub>Th</sub><sup>2</sup> / (4 R<sub>Th</sub>)</b></div>
  <div class="formula"><span>Millman</span><b>V = (Σ V<sub>k</sub>/Z<sub>k</sub>) / (Σ 1/Z<sub>k</sub>)</b></div>
</div>
<div class="callout trap"><b>Common mistake</b> When killing sources: voltage sources become a <u>short</u>, current sources become an <u>open</u>. Dependent sources are never killed.</div>
<div class="callout tip"><b>Exam tip</b> Efficiency at maximum power transfer is only 50 %.</div>`
    },
    {
      id: "ac",
      title: "AC fundamentals and power",
      html: `
<table class="note-table">
  <thead><tr><th>Waveform</th><th>RMS</th><th>Average</th><th>Form factor</th><th>Peak factor</th></tr></thead>
  <tbody>
    <tr><td>Sine</td><td>V<sub>m</sub>/√2</td><td>2V<sub>m</sub>/π</td><td>1.11</td><td>1.414</td></tr>
    <tr><td>Square</td><td>V<sub>m</sub></td><td>V<sub>m</sub></td><td>1</td><td>1</td></tr>
    <tr><td>Triangular</td><td>V<sub>m</sub>/√3</td><td>V<sub>m</sub>/2</td><td>1.155</td><td>1.732</td></tr>
  </tbody>
</table>
<p class="note-small">Average is taken over a half cycle for symmetrical waves.</p>
<div class="formula-grid">
  <div class="formula"><span>Inductive reactance</span><b>X<sub>L</sub> = ωL = 2πfL</b></div>
  <div class="formula"><span>Capacitive reactance</span><b>X<sub>C</sub> = 1/(ωC)</b></div>
  <div class="formula"><span>Impedance (series RLC)</span><b>Z = √(R<sup>2</sup> + (X<sub>L</sub> − X<sub>C</sub>)<sup>2</sup>)</b></div>
  <div class="formula"><span>Power factor</span><b>cos φ = R / Z = P / S</b></div>
  <div class="formula"><span>Active · Reactive · Apparent</span><b>P = VI cos φ · Q = VI sin φ · S = VI</b></div>
  <div class="formula"><span>Power triangle</span><b>S<sup>2</sup> = P<sup>2</sup> + Q<sup>2</sup></b></div>
</div>
<div class="callout key"><b>Remember</b> Current lags voltage in an inductor and leads in a capacitor (CIVIL: in C, I leads V; V leads I in L).</div>`
    },
    {
      id: "resonance",
      title: "Resonance",
      html: `
<div class="formula-grid">
  <div class="formula"><span>Resonant frequency</span><b>f<sub>0</sub> = 1 / (2π√(LC))</b></div>
  <div class="formula"><span>Quality factor (series)</span><b>Q = ω<sub>0</sub>L/R = (1/R)√(L/C)</b></div>
  <div class="formula"><span>Bandwidth</span><b>BW = f<sub>0</sub>/Q = R/(2πL) Hz</b></div>
  <div class="formula"><span>Dynamic impedance (tank)</span><b>Z<sub>D</sub> = L / (CR)</b></div>
</div>
<table class="note-table">
  <thead><tr><th></th><th>Series RLC</th><th>Parallel (tank)</th></tr></thead>
  <tbody>
    <tr><td>Impedance at f<sub>0</sub></td><td>Minimum (= R)</td><td>Maximum (= L/CR)</td></tr>
    <tr><td>Current at f<sub>0</sub></td><td>Maximum</td><td>Minimum</td></tr>
    <tr><td>Magnification</td><td>Voltage: V<sub>L</sub> = V<sub>C</sub> = QV</td><td>Current: I<sub>L</sub> ≈ I<sub>C</sub> = QI</td></tr>
    <tr><td>Called</td><td>Acceptor circuit</td><td>Rejector circuit</td></tr>
  </tbody>
</table>
<div class="callout tip"><b>Exam tip</b> Higher Q means a sharper peak and a narrower bandwidth.</div>`
    },
    {
      id: "three-phase",
      title: "Three-phase circuits",
      html: `
<table class="note-table">
  <thead><tr><th></th><th>Star (Y)</th><th>Delta (Δ)</th></tr></thead>
  <tbody>
    <tr><td>Line voltage</td><td>V<sub>L</sub> = √3 V<sub>ph</sub></td><td>V<sub>L</sub> = V<sub>ph</sub></td></tr>
    <tr><td>Line current</td><td>I<sub>L</sub> = I<sub>ph</sub></td><td>I<sub>L</sub> = √3 I<sub>ph</sub></td></tr>
    <tr><td>Line leads phase</td><td>V<sub>L</sub> leads by 30°</td><td>I<sub>L</sub> lags by 30°</td></tr>
  </tbody>
</table>
<div class="formula-grid">
  <div class="formula"><span>Total power</span><b>P = √3 V<sub>L</sub> I<sub>L</sub> cos φ</b></div>
  <div class="formula"><span>Two-wattmeter method</span><b>P = W<sub>1</sub> + W<sub>2</sub></b></div>
  <div class="formula"><span>Power factor angle</span><b>tan φ = √3 (W<sub>1</sub> − W<sub>2</sub>) / (W<sub>1</sub> + W<sub>2</sub>)</b></div>
</div>
<ul class="points">
  <li>pf = 1: both wattmeters read equal.</li>
  <li>pf = 0.5: one wattmeter reads zero.</li>
  <li>pf &lt; 0.5: one wattmeter reads negative (reverse its current coil).</li>
</ul>`
    },
    {
      id: "transients",
      title: "Transients",
      html: `
<div class="formula-grid">
  <div class="formula"><span>RL time constant</span><b>τ = L / R</b></div>
  <div class="formula"><span>RC time constant</span><b>τ = R C</b></div>
  <div class="formula"><span>RL rise</span><b>i(t) = (V/R)(1 − e<sup>−t/τ</sup>)</b></div>
  <div class="formula"><span>RC charging</span><b>v<sub>C</sub>(t) = V(1 − e<sup>−t/τ</sup>)</b></div>
  <div class="formula"><span>Damping ratio (series RLC)</span><b>ζ = (R/2)√(C/L)</b></div>
</div>
<table class="note-table">
  <thead><tr><th>Element</th><th>At t = 0<sup>+</sup> (initially relaxed)</th><th>At steady DC</th></tr></thead>
  <tbody>
    <tr><td>Inductor</td><td>Open circuit (current cannot change instantly)</td><td>Short circuit</td></tr>
    <tr><td>Capacitor</td><td>Short circuit (voltage cannot change instantly)</td><td>Open circuit</td></tr>
  </tbody>
</table>
<div class="callout key"><b>Remember</b> After 1τ the response reaches 63.2 % of its final value; after 5τ it is practically steady (99.3 %).</div>
<ul class="points"><li>ζ &lt; 1 underdamped · ζ = 1 critically damped · ζ &gt; 1 overdamped.</li></ul>`
    }
  ]
};
