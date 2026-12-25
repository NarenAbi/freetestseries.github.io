// General Studies notebook shelf: glowing 3D books on a lit shelf (GS page and Notes page).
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
    { slug: "gs-polity", subject: "Indian Polity", unit: "Unit IV · 15 Qs", glyph: "⚖", c1: "#6aa8ff", c2: "#3b5bdb" },
    { slug: "gs-history", subject: "Indian History & National Movement", unit: "Unit III · 10 Qs", glyph: "🏛", c1: "#ff7aa8", c2: "#c2255c" },
    { slug: "gs-geography", subject: "Geography of India", unit: "Unit II · 5 Qs", glyph: "🌏", c1: "#7ee081", c2: "#2f9e44" },
    { slug: "gs-science", subject: "General Science", unit: "Unit I · 5 Qs", glyph: "🔬", c1: "#a3e635", c2: "#4d9e1a" }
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
  el.innerHTML = `<div class="gsb-shelf">` + PLAN.map((p, i) => {
    const meta = idx.find((m) => m.slug === p.slug && m.status === "ready");
    const pct = meta ? progress(meta) : 0;
    const tag = !meta ? "Coming soon" : pct >= 95 ? "✔ Finished" : pct > 2 ? `Reading · ${pct}%` : next && next.slug === p.slug ? "Start here" : "Ready to read";
    const inner = `
        <span class="gsb-book" aria-hidden="true">
          <span class="gsb-cover">
            <span class="gsb-glyph">${esc(p.glyph)}</span>
            <b class="gsb-title">${esc(p.subject)}</b>
            <span class="gsb-unit">${esc(p.unit)}</span>
            ${meta ? `<span class="gsb-meta">${meta.topics} chapters · ${meta.book.pages} pages</span>` : `<span class="gsb-meta">being written</span>`}
            <span class="gsb-bar"><i style="width:${pct}%"></i></span>
          </span>
          <span class="gsb-spine"><span>${esc(p.subject)}</span></span>
          <span class="gsb-pages"></span>
          <span class="gsb-top"></span>
        </span>
        <span class="gsb-tag">${tag}</span>`;
    const style = `style="--c1:${p.c1};--c2:${p.c2};--k:${i}"`;
    return meta
      ? `<a class="gsb ${next && next.slug === p.slug ? "next" : ""} ${pct >= 95 ? "done" : ""}" href="notebook.html?s=${encodeURIComponent(p.slug)}" ${style} aria-label="Open the ${esc(p.subject)} notebook">${inner}</a>`
      : `<div class="gsb soon" ${style} aria-label="${esc(p.subject)} notebook, coming soon">${inner}</div>`;
  }).join("") + `</div><div class="gsb-board" aria-hidden="true"></div>
    <p class="gsb-note">${ready.length} of ${PLAN.length} notebooks ready · arranged by exam weightage · new notebooks are added unit by unit</p>`;
})();
