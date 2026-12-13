// Renders SVG figure files to PNG (2x) with the pre-installed Chromium. Usage: node render-svgs.js jobs.json
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const [svg, png, w, h] of jobs) {
    await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<html><body style="margin:0">${fs.readFileSync(svg, 'utf8')}</body></html>`);
    await p.screenshot({ path: png, clip: { x: 0, y: 0, width: w, height: h } });
  }
  await b.close();
})();
