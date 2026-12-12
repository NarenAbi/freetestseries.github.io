// Notes library: one card per subject, with search and revision progress.
(function () {
  const { esc, revised, showUser, fmtDate } = NotesKit;
  const subjects = window.NOTES_INDEX || [];
  const grid = document.getElementById("subject-grid");
  const empty = document.getElementById("notes-empty");
  const q = document.getElementById("notes-q");

  function ring(pct) {
    const c = 2 * Math.PI * 18;
    return `<svg class="ring" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="18"/><circle class="fg" cx="22" cy="22" r="18" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - pct)}"/></svg><span class="ring-text">${Math.round(pct * 100)}%</span>`;
  }

  function card(s, i) {
    const ready = s.status === "ready";
    const done = ready && s.quick !== false ? Math.min(revised(s.slug).size, s.topics || 0) : 0;
    const pct = ready && s.topics ? done / s.topics : 0;
    const tag = ready && s.book ? `<span class="badge book">📖 Notebook</span>` : ready ? (s.sample ? `<span class="badge sample">Sample</span>` : `<span class="badge free">Ready</span>`) : `<span class="badge soon">Coming soon</span>`;
    const body = `
        <div class="sc-top">
          <span class="glyph tone-${esc(s.tone || "t")}">${esc(s.glyph || "⚡")}</span>
          ${tag}
        </div>
        <h3>${esc(s.subject)}</h3>
        <p class="muted">${esc(s.summary || "")}</p>
        ${ready ? `
        <div class="sc-foot">
          <ul class="meta">${s.book ? `<li><b>${s.book.pages}</b> pages</li>` : ""}<li><b>${s.topics}</b> ${s.quick === false ? "chapters" : "topics"}</li>${s.book ? "" : `<li><b>${s.minutes}</b> min read</li>`}</ul>
          ${s.quick === false ? "" : `<div class="ring-wrap" title="${done} of ${s.topics} topics revised">${ring(pct)}</div>`}
        </div>
        <span class="sc-cta">${s.book ? "Open notebook" : done ? (done >= s.topics ? "Revise again" : "Continue revising") : "Start revising"} →</span>
        ${s.updated ? `<span class="sc-date">Updated ${esc(fmtDate(s.updated))}</span>` : ""}` : `
        <div class="sc-foot soon"><span>Notes for this subject are on the way.</span></div>`}`;
    return ready
      ? `<a class="subject-card tilt reveal in tone-${esc(s.tone || "t")}" style="--d:${i * 60}ms" href="${s.book ? "notebook" : "note"}.html?s=${encodeURIComponent(s.slug)}">${body}</a>`
      : `<div class="subject-card is-soon reveal in" style="--d:${i * 60}ms" aria-disabled="true">${body}</div>`;
  }

  function render() {
    const term = q.value.trim().toLowerCase();
    const shown = subjects.filter((s) => !term || (s.subject + " " + (s.summary || "")).toLowerCase().includes(term));
    // Ready subjects first, then the rest in syllabus order.
    shown.sort((a, b) => (a.status === "ready" ? 0 : 1) - (b.status === "ready" ? 0 : 1));
    grid.innerHTML = shown.map(card).join("");
    empty.classList.toggle("hidden", shown.length > 0);
    FX.bindTilt(grid);
  }

  function stats() {
    const ready = subjects.filter((s) => s.status === "ready");
    const quick = ready.filter((s) => s.quick !== false);
    const topics = quick.reduce((t, s) => t + (s.topics || 0), 0);
    const done = quick.reduce((t, s) => t + Math.min(revised(s.slug).size, s.topics || 0), 0);
    document.getElementById("notes-stats").innerHTML = [
      [subjects.length, "Subjects"], [ready.length, "Ready to read"], [topics, "Topics"], [topics ? Math.round(done / topics * 100) + "%" : "0%", "You've revised"]
    ].map(([n, l]) => `<li><b>${n}</b><span>${l}</span></li>`).join("");
  }

  q.addEventListener("input", render);

  Auth.requireLogin().then((u) => {
    showUser(u);
    stats();
    render();
    FX.reveal();
  });
})();
