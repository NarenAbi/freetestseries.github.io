// Build a handwritten-style notebook: content file → paginated book → PDF (+ page images via build.sh).
// Usage: node build.js <outdir> [slug]      slug: circuits (default) | digital-electronics | control-systems | power-electronics
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const SUBJECTS = {
  "circuits": { title: "Electrical Circuits", content: "content.html", figs: [] },
  "digital-electronics": { title: "Digital Electronics", content: "content-digital.html", figs: ["figs-digital.js"] },
  "control-systems": { title: "Control Systems", content: "content-control.html", figs: ["figs-control.js"] },
  "power-electronics": { title: "Power Electronics", content: "content-power.html", figs: ["figs-power.js"] },
  "analog-electronics": { title: "Analog Electronics", content: "content-analog.html", figs: ["figs-analog.js"] },
  "em-fields": { title: "Electromagnetic Fields", content: "content-em.html", figs: ["figs-em.js"] },
  "measurements": { title: "Measurements & Instrumentation", content: "content-meas.html", figs: ["figs-meas.js"] },
  "power-systems": { title: "Power Systems", content: "content-ps.html", figs: ["figs-ps.js"] },
  "communication": { title: "Communication Systems", content: "content-comm.html", figs: ["figs-comm.js"] },
  "processors": { title: "Digital Processors", content: "content-dp.html", figs: ["figs-dp.js"] },
  "machines": { title: "Electrical Machines", content: "content-mach.html", figs: ["figs-mach.js"] },
  "renewable-energy": { title: "Renewable Energy & Storage", content: "content-re.html", figs: ["figs-re.js"] },
  "gs-aptitude": { title: "GS · Aptitude", content: "content-apt.html", figs: ["figs-apt.js"] },
  "gs-reasoning": { title: "GS · Reasoning", content: "content-rsn.html", figs: ["figs-rsn.js"] },
  "gs-economy": { title: "GS · Indian Economy & TN Development", content: "content-eco.html", figs: ["figs-eco.js"] },
  "gs-geo-science": { title: "GS · Geography of India & General Science", content: "content-geo.html", figs: ["figs-geo.js"] },
  "gs-polity-history": { title: "GS · Indian Polity & Indian History", content: "content-pol.html", figs: ["figs-pol.js"] },
  "gs-tn-history": { title: "GS · Tamil Nadu History & Culture", content: "content-tnh.html", figs: ["figs-tnh.js"] }
};
(async () => {
  const out = path.resolve(process.argv[2] || "out"); fs.mkdirSync(out, { recursive: true });
  const slug = process.argv[3] || "circuits", cfg = SUBJECTS[slug];
  if (!cfg) throw new Error("Unknown subject " + slug);
  const html = fs.readFileSync(path.join(__dirname, "book.html"), "utf8")
    .split("__SUBJECT__").join(cfg.title)
    .replace("<!--EXTRA-->", cfg.figs.map(f => `<script src="${f}"></script>`).join("\n"))
    .replace("<!--CONTENT-->", fs.readFileSync(path.join(__dirname, cfg.content), "utf8")
      .replace(/\{\{([^}]+)\}\}/g, '<span class="ov">$1</span>')); // {{A}} = A with a bar (complement)
  const tmp = path.join(__dirname, "_build.html"); fs.writeFileSync(tmp, html);
  const b = await chromium.launch(); const p = await b.newPage();
  const logs = []; p.on("console", m => logs.push(m.type() + ": " + m.text())); p.on("pageerror", e => logs.push("ERROR " + e.message));
  await p.goto("file://" + tmp); await p.waitForSelector("body[data-ready='1']", { timeout: 90000 });
  console.log("pages:", await p.evaluate(() => window.PAGES));
  fs.writeFileSync(path.join(out, "toc.json"), JSON.stringify(await p.evaluate(() => window.TOC))); logs.forEach(l => console.log(l));
  await p.pdf({ path: path.join(out, slug + "-notes.pdf"), preferCSSPageSize: true, printBackground: true });
  await b.close(); fs.unlinkSync(tmp);
})();
