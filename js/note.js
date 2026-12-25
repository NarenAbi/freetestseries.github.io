// Notes reader: topic list, reading progress, "mark as revised" ticks and text size.
(function () {
  const { esc, revised, setRevised, showUser, fmtDate } = NotesKit;
  const slug = new URLSearchParams(location.search).get("s") || "";
  const subjects = window.NOTES_INDEX || [];
  const meta = subjects.find((s) => s.slug === slug);
  // Subjects without typed quick notes: send old links to the notebook instead.
  if (meta && meta.quick === false && meta.book) { location.replace("notebook.html?s=" + encodeURIComponent(slug)); return; }
  const body = document.getElementById("note-body");
  const head = document.getElementById("note-head");
  const toc = document.getElementById("toc");
  const tocList = document.getElementById("toc-list");
  const scrim = document.getElementById("scrim");

  function fail(msg) {
    head.innerHTML = "";
    body.innerHTML = `<div class="empty"><p>${esc(msg)}</p><a class="btn primary" href="notes.html">See all subjects</a></div>`;
  }

  function load() {
    return new Promise((resolve, reject) => {
      if (!/^[a-z0-9-]+$/.test(slug) || !meta || meta.status !== "ready") return reject(new Error("These notes aren't available yet."));
      const s = document.createElement("script");
      s.src = `data/notes/${slug}.js?t=${Date.now().toString(36)}`;
      s.onload = () => (window.NOTE_DATA && NOTE_DATA[slug] ? resolve(NOTE_DATA[slug]) : reject(new Error("Couldn't read these notes.")));
      s.onerror = () => reject(new Error("Couldn't load these notes. Check your connection and refresh."));
      document.head.appendChild(s);
    });
  }

  // ---- Text size (remembered on this device) ----
  const SIZES = [15, 16.5, 18, 19.5];
  let size = Math.min(SIZES.length - 1, Math.max(0, +(localStorage.getItem("ets:notes-size") || 1)));
  function applySize() {
    document.documentElement.style.setProperty("--note-size", SIZES[size] + "px");
    try { localStorage.setItem("ets:notes-size", size); } catch (e) {}
  }
  document.getElementById("btn-font-up").onclick = () => { size = Math.min(SIZES.length - 1, size + 1); applySize(); };
  document.getElementById("btn-font-down").onclick = () => { size = Math.max(0, size - 1); applySize(); };
  applySize();

  // ---- Topics drawer (phones) ----
  const openToc = (on) => { toc.classList.toggle("open", on); scrim.classList.toggle("on", on); };
  document.getElementById("btn-toc").onclick = () => openToc(!toc.classList.contains("open"));
  scrim.onclick = () => openToc(false);
  tocList.addEventListener("click", (e) => { if (e.target.closest("a")) openToc(false); });
  document.getElementById("btn-top").onclick = () => window.scrollTo({ top: 0, behavior: FX.reduce ? "auto" : "smooth" });

  // ---- Reading progress ----
  const bar = document.getElementById("read-bar");
  function onScroll() {
    const h = document.documentElement.scrollHeight - innerHeight;
    bar.style.width = (h > 0 ? Math.min(100, (scrollY / h) * 100) : 0) + "%";
  }
  addEventListener("scroll", onScroll, { passive: true });

  function render(note) {
    document.title = `${note.subject} – Quick Revision Notes`;
    const done = revised(slug);
    const ids = note.sections.map((s) => s.id);

    head.innerHTML = `
      <span class="glyph big tone-${esc(meta.tone || "t")}">${esc(meta.glyph || "⚡")}</span>
      <div>
        <p class="note-kicker">Quick revision notes</p>
        <h1>${esc(note.subject)}</h1>
        <p class="note-intro">${esc(note.intro || "")}</p>
        <ul class="meta">${note.examQs ? `<li><b>${esc(note.examQs)}</b> exam Qs</li>` : ""}<li><b>${note.sections.length}</b> topics</li>${meta.minutes ? `<li><b>${meta.minutes}</b> min read</li>` : ""}${meta.updated ? `<li>Updated ${esc(fmtDate(meta.updated))}</li>` : ""}</ul>
      </div>
      ${note.legend ? `<ul class="legend">
        <li><span class="lg formula-lg"></span>Formula</li><li><span class="lg star-lg">★</span>Most asked</li>
        <li><span class="lg tip-lg">✓</span>Exam tip</li><li><span class="lg trap-lg">!</span>Common trap</li>
        <li><span class="lg steps-lg">1</span>How to solve</li><li><span class="lg quiz-lg">?</span>Quick check</li></ul>` : ""}
      ${meta.sample ? `<p class="sample-note"><b>Sample notes.</b> The full ${esc(note.subject)} notes will replace this page soon.</p>` : ""}`;

    body.innerHTML = note.sections.map((s, i) => `
      <section class="note-sec reveal" id="t-${esc(s.id)}" data-id="${esc(s.id)}">
        <header class="sec-head">
          <span class="sec-n">${String(i + 1).padStart(2, "0")}</span>
          <div class="sec-titles">
            <h2>${esc(s.title)}</h2>
            ${s.lead ? `<p class="sec-lead">${esc(s.lead)}</p>` : ""}
          </div>
          ${s.weight ? `<span class="sec-weight" title="Questions usually asked from this topic">★ ${esc(s.weight)}</span>` : ""}
        </header>
        <div class="sec-body">${s.html.replace(/<table class="note-table">/g, '<div class="table-scroll"><table class="note-table">').replace(/<\/table>/g, "</table></div>")}</div>
        <button class="mark ${done.has(s.id) ? "on" : ""}" type="button" data-mark="${esc(s.id)}" aria-pressed="${done.has(s.id)}">
          <span class="tick" aria-hidden="true">✓</span><span class="mark-text">${done.has(s.id) ? "Revised" : "Mark as revised"}</span>
        </button>
      </section>`).join("");

    tocList.innerHTML = note.sections.map((s, i) => `
      <li data-id="${esc(s.id)}" class="${done.has(s.id) ? "done" : ""}"><a href="#t-${esc(s.id)}"><span class="toc-n">${i + 1}</span>${esc(s.title)}<span class="toc-tick" aria-hidden="true">✓</span></a></li>`).join("");

    function meter() {
      const n = ids.filter((id) => done.has(id)).length;
      document.getElementById("toc-meter-bar").style.width = (n / ids.length) * 100 + "%";
      document.getElementById("toc-meter-text").textContent = n === ids.length ? "All topics revised. Great work!" : `${n} of ${ids.length} topics revised`;
    }
    meter();

    body.addEventListener("click", (e) => {
      const b = e.target.closest("[data-mark]");
      if (!b) return;
      const id = b.dataset.mark, on = !done.has(id);
      on ? done.add(id) : done.delete(id);
      setRevised(slug, done);
      b.classList.toggle("on", on);
      b.setAttribute("aria-pressed", on);
      b.querySelector(".mark-text").textContent = on ? "Revised" : "Mark as revised";
      tocList.querySelector(`li[data-id="${CSS.escape(id)}"]`).classList.toggle("done", on);
      meter();
      if (on && ids.every((x) => done.has(x))) FX.confetti();
    });

    // Highlight the topic being read.
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((en) => {
          if (!en.isIntersecting) return;
          tocList.querySelectorAll("li").forEach((li) => li.classList.toggle("active", li.dataset.id === en.target.dataset.id));
        });
      }, { rootMargin: "-30% 0px -60% 0px" });
      body.querySelectorAll(".note-sec").forEach((s) => io.observe(s));
    }

    // Previous / next subject that has notes.
    const ready = subjects.filter((s) => s.status === "ready" && s.group !== "gs");
    const at = ready.findIndex((s) => s.slug === slug);
    const prev = ready[at - 1], next = ready[at + 1];
    document.getElementById("note-pager").innerHTML = `
      ${prev ? `<a class="pager prev" href="note.html?s=${encodeURIComponent(prev.slug)}"><span>← Previous subject</span><b>${esc(prev.subject)}</b></a>` : `<span></span>`}
      ${next ? `<a class="pager next" href="note.html?s=${encodeURIComponent(next.slug)}"><span>Next subject →</span><b>${esc(next.subject)}</b></a>`
             : `<a class="pager next" href="index.html#tests"><span>Ready to test yourself? →</span><b>Take a mock test</b></a>`}`;

    FX.reveal();
    onScroll();
    if (location.hash) { const t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
  }

  Auth.requireLogin().then((u) => {
    showUser(u);
    load().then((d) => {
      render(d);
      if (meta.book) head.insertAdjacentHTML("beforebegin", `<a class="book-banner" href="notebook.html?s=${encodeURIComponent(slug)}"><span class="bk-ico" aria-hidden="true">📖</span><div><b>Handwritten notebook</b><span>${meta.book.pages} colourful pages with sketched graphs — flip through like a real notebook.</span></div><span class="go">Open →</span></a>`);
    }).catch((e) => fail(e.message));
  });
})();
