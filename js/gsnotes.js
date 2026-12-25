// General Studies notebooks: glowing 3D atoms joined by a live current cable (GS page and Notes page).
// Ready books come from NOTES_INDEX (group "gs"); the rest of the GS units are shown as "coming soon" in weightage order.
(function () {
  const el = document.getElementById("gs-shelf");
  if (!el) return;
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const PLAN = [
    { slug: "gs-aptitude", subject: "Aptitude", unit: "Part C · 15 Qs", glyph: "%", c1: "#ffd24d", c2: "#ff8a3d" },
    { slug: "gs-reasoning", subject: "Reasoning", unit: "Part C · 10 Qs", glyph: "?", c1: "#c77dff", c2: "#6a4cff" },
    { slug: "gs-economy", subject: "Indian Economy & TN Development", unit: "Unit V · 20 Qs", glyph: "₹", c1: "#3ee6c8", c2: "#1a9fb0" },
    { slug: "gs-tn-history", subject: "Tamil Nadu History & Culture", unit: "Unit VI · 20 Qs", glyph: "த", c1: "#ff9f6b", c2: "#e0443f" },
    { slug: "gs-polity-history", subject: "Indian Polity & Indian History", unit: "Unit IV + III · 25 Qs", glyph: "⚖", c1: "#6aa8ff", c2: "#3b5bdb" },
    { slug: "gs-geo-science", subject: "Geography of India & General Science", unit: "Unit II + I · 10 Qs", glyph: "🌏", c1: "#7ee081", c2: "#2f9e44" }
  ];
  const idx = (window.NOTES_INDEX || []).filter((s) => s.group === "gs");
  const num = (k) => { try { return parseInt(localStorage.getItem(k), 10); } catch (e) { return NaN; } };

  function progress(meta) {
    if (!meta || !meta.book) return 0;
    let max = num("ets:bookmax:" + meta.slug);
    const last = num("ets:book:" + meta.slug);
    if (isNaN(max)) max = isNaN(last) ? 0 : last + 1;
    return Math.max(0, Math.min(100, Math.round((max / meta.book.pages) * 100)));
  }

  const ready = PLAN.filter((p) => idx.some((m) => m.slug === p.slug && m.status === "ready"));
  const next = ready.find((p) => progress(idx.find((m) => m.slug === p.slug)) < 95);
  el.innerHTML = `<div class="gsa-field"><svg class="gsa-cable" preserveAspectRatio="none" viewBox="0 0 1000 120" aria-hidden="true">
      <path class="c0" d="M0,70 C90,10 160,10 250,60 S420,115 500,60 S660,5 750,60 S910,115 1000,60"/>
      <path class="c1" d="M0,70 C90,10 160,10 250,60 S420,115 500,60 S660,5 750,60 S910,115 1000,60"/></svg>
    <div class="gsa-row">` + PLAN.map((p, i) => {
    const meta = idx.find((m) => m.slug === p.slug && m.status === "ready");
    const pct = meta ? progress(meta) : 0;
    const tag = !meta ? "Coming soon" : pct >= 95 ? "✔ Finished" : pct > 2 ? `Reading · ${pct}%` : next && next.slug === p.slug ? "Start here" : "Ready to read";
    const inner = `
        <span class="gsa-atom" aria-hidden="true">
          <span class="gsa-aura"></span>
          <svg class="gsa-prog" viewBox="0 0 100 100"><circle class="t" cx="50" cy="50" r="47"/><circle class="f" cx="50" cy="50" r="47" pathLength="100" stroke-dasharray="${pct >= 95 ? 100 : pct} 100"/></svg>
          <span class="gsa-orbit o1"><b></b></span><span class="gsa-orbit o2"><b></b></span><span class="gsa-orbit o3"><b></b></span>
          <span class="gsa-core"><span class="gsa-glyph">${esc(p.glyph)}</span></span>
        </span>
        <span class="gsa-beam" aria-hidden="true"></span>
        <span class="gsa-label"><b>${esc(p.subject)}</b>
          <small>${esc(p.unit)}</small>
          <small>${meta ? `${meta.topics} chapters · ${meta.book.pages} pages` : "being written"}</small></span>
        <span class="gsa-tag">${tag}</span>`;
    const style = `style="--c1:${p.c1};--c2:${p.c2};--k:${i}"`;
    return meta
      ? `<a class="gsa ${next && next.slug === p.slug ? "next" : ""} ${pct >= 95 ? "done" : ""}" href="notebook.html?s=${encodeURIComponent(p.slug)}" ${style} aria-label="Open the ${esc(p.subject)} notebook">${inner}</a>`
      : `<div class="gsa soon" ${style} aria-label="${esc(p.subject)} notebook, coming soon">${inner}</div>`;
  }).join("") + `</div><div class="gsa-grid" aria-hidden="true"></div></div>
    <p class="gsb-note">${ready.length === PLAN.length ? `All ${PLAN.length} notebooks ready — the full GS syllabus is covered · arranged by exam weightage` : `${ready.length} of ${PLAN.length} notebooks ready · arranged by exam weightage · new notebooks are added unit by unit`}</p>`;
})();
