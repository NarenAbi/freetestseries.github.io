// Build the Electrical Circuits notebook: content.html → paginated book → PDF (+ page images via build.sh).
// Usage: node build.js <outdir>
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
(async () => {
  const out = path.resolve(process.argv[2] || "out"); fs.mkdirSync(out, { recursive: true });
  const html = fs.readFileSync(path.join(__dirname, "book.html"), "utf8").replace("<!--CONTENT-->", fs.readFileSync(path.join(__dirname, "content.html"), "utf8"));
  const tmp = path.join(__dirname, "_build.html"); fs.writeFileSync(tmp, html);
  const b = await chromium.launch(); const p = await b.newPage();
  const logs = []; p.on("console", m => logs.push(m.type() + ": " + m.text())); p.on("pageerror", e => logs.push("ERROR " + e.message));
  await p.goto("file://" + tmp); await p.waitForSelector("body[data-ready='1']", { timeout: 60000 });
  console.log("pages:", await p.evaluate(() => window.PAGES)); logs.forEach(l => console.log(l));
  await p.pdf({ path: path.join(out, "circuits-notes.pdf"), preferCSSPageSize: true, printBackground: true });
  await b.close(); fs.unlinkSync(tmp);
})();
