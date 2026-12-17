// Notebook reader: a 3D page-turning flipbook of the handwritten-style notes (page images; read on the site only — no download, save or print).
(function () {
  const { esc, showUser } = NotesKit;
  const slug = new URLSearchParams(location.search).get("s") || "";
  const meta = (window.NOTES_INDEX || []).find((s) => s.slug === slug);
  const $ = (id) => document.getElementById(id);
  const wrap = $("wrap"), stage = $("stage"), input = $("bb-input");
  const KEY = "ets:book:" + slug;
  let flip = null, total = 0, book = null, ratio = 0.7, portrait = false;
  // On touch screens we read the swipe ourselves and ask the book to turn: page-flip's own finger-drag
  // can turn the wrong way on a single page, and a flick or tap is what people expect on a phone.
  const touch = "ontouchstart" in window || navigator.maxTouchPoints > 0;

  function fail(msg) {
    $("book-title").textContent = "Notes not available";
    $("book-sub").textContent = "";
    $("bar").classList.add("hidden");
    $("book-hint").classList.add("hidden");
    const m = $("book-msg");
    m.innerHTML = `${esc(msg)} <a href="notes.html">See all subjects</a>`;
    m.classList.remove("hidden");
  }

  const src = (i) => `${book.dir}pages/${String(i + 1).padStart(3, "0")}.webp`;

  function loadAround(i) {
    const pages = wrap.querySelectorAll(".bk-page img[data-src]");
    pages.forEach((img) => {
      const n = +img.dataset.n;
      if (n >= i - 2 && n <= i + 5) { img.src = img.dataset.src; img.removeAttribute("data-src"); }
    });
  }

  function current() { return flip ? flip.getCurrentPageIndex() : 0; }

  function update() {
    const i = current();
    // In a two-page spread show the pair, e.g. "4–5".
    const pair = !portrait && i > 0 && i < total - 1 ? (i % 2 ? [i + 1, i + 2] : [i, i + 1]) : [i + 1];
    input.value = pair[0];
    $("bb-total").textContent = (pair[1] ? "–" + pair[1] : "") + " / " + total;
    $("bp-bar").style.width = ((Math.max(...pair)) / total) * 100 + "%";
    $("bb-prev").disabled = $("bb-first").disabled = i === 0;
    $("bb-next").disabled = Math.max(...pair) >= total;
    try { localStorage.setItem(KEY, i); } catch (e) {}
    track(Math.max(...pair));
    loadAround(i);
  }

  // Reading progress for the Notes roadmap (new keys only; nothing older is changed):
  // highest page reached, the notebook opened last, and the days on which the student studied.
  function track(page) {
    try {
      const mk = "ets:bookmax:" + slug, prev = parseInt(localStorage.getItem(mk), 10) || 0;
      if (page > prev) localStorage.setItem(mk, page);
      localStorage.setItem("ets:booklast", JSON.stringify({ slug, at: Date.now() }));
      const d = new Date(), day = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
      const days = JSON.parse(localStorage.getItem("ets:readdays") || "[]");
      if (days[days.length - 1] !== day) { days.push(day); localStorage.setItem("ets:readdays", JSON.stringify(days.slice(-90))); }
    } catch (e) {}
  }

  function size() {
    const top = stage.getBoundingClientRect().top;
    const barH = $("bar").offsetHeight + 56;
    const availH = Math.max(320, window.innerHeight - top - barH);
    const availW = stage.clientWidth;
    portrait = availW < 720 || availW / availH < 1.05;
    const perPageW = portrait ? availW : availW / 2;
    const w = Math.floor(Math.min(perPageW, availH * ratio, portrait ? 640 : 620));
    return { w, h: Math.round(w / ratio) };
  }

  function build(start) {
    if (flip) { try { flip.destroy(); } catch (e) {} flip = null; }
    wrap.innerHTML = '<div id="book"></div>';
    const el = $("book");
    for (let i = 0; i < total; i++) {
      const d = document.createElement("div");
      d.className = "bk-page";
      if (i === 0 || i === total - 1) d.dataset.density = "hard";
      d.innerHTML = `<img data-n="${i}" data-src="${src(i)}" alt="Page ${i + 1}" draggable="false"><span class="bk-num">${i + 1}</span>`;
      el.appendChild(d);
    }
    const { w, h } = size();
    wrap.style.width = (portrait ? w : w * 2) + "px";
    wrap.style.height = h + "px";
    flip = new St.PageFlip(el, {
      width: w, height: h, size: "fixed", showCover: true, usePortrait: portrait, autoSize: false,
      maxShadowOpacity: 0.45, flippingTime: 750, mobileScrollSupport: true, swipeDistance: 25, startPage: start || 0,
      useMouseEvents: !touch
    });
    flip.loadFromHTML(el.querySelectorAll(".bk-page"));
    flip.on("flip", update);
    flip.on("changeOrientation", update);
    loadAround(start || 0);
    update();
  }

  function go(i) {
    if (!flip) return;
    i = Math.max(0, Math.min(total - 1, i));
    if (Math.abs(i - current()) <= 2) flip.flip(i); else { flip.turnToPage(i); update(); }
  }

  // ---- swipe and tap on touch screens ----
  if (touch) {
    let sx = 0, sy = 0, st = 0, moved = false;
    wrap.addEventListener("touchstart", (e) => { const t = e.touches[0]; sx = t.clientX; sy = t.clientY; st = Date.now(); moved = false; }, { passive: true });
    wrap.addEventListener("touchmove", (e) => { const t = e.touches[0]; if (Math.abs(t.clientX - sx) > 10 || Math.abs(t.clientY - sy) > 10) moved = true; }, { passive: true });
    wrap.addEventListener("touchend", (e) => {
      if (!flip) return;
      const t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (moved) {
        if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.2) (dx < 0 ? flip.flipNext("bottom") : flip.flipPrev("bottom"));
        return;
      }
      if (Date.now() - st > 500) return;
      const r = wrap.getBoundingClientRect(), f = (t.clientX - r.left) / r.width;
      if (f > 0.62) flip.flipNext("bottom"); else if (f < 0.38) flip.flipPrev("bottom");
    });
  }

  // ---- toolbar ----
  $("bb-prev").onclick = () => flip && flip.flipPrev();
  $("bb-next").onclick = () => flip && flip.flipNext();
  $("bb-first").onclick = () => go(0);
  input.addEventListener("change", () => { const n = parseInt(input.value, 10); if (n) go(n - 1); });
  document.addEventListener("keydown", (e) => {
    if (e.target === input || !flip) return;
    if (!$("zoom").classList.contains("hidden")) {
      if (e.key === "Escape") closeZoom();
      if (e.key === "ArrowRight") zoomStep(1);
      if (e.key === "ArrowLeft") zoomStep(-1);
      return;
    }
    if (e.key === "ArrowRight") flip.flipNext();
    if (e.key === "ArrowLeft") flip.flipPrev();
  });

  // ---- zoom ----
  let zPage = 0, zLevel = 1;
  function zoomShow() {
    const img = $("z-img");
    img.src = src(zPage); img.alt = "Page " + (zPage + 1);
    img.style.width = Math.round(Math.min(window.innerWidth - 24, 820) * zLevel) + "px";
    $("z-label").textContent = `Page ${zPage + 1} of ${total}`;
  }
  function zoomStep(d) { zPage = Math.max(0, Math.min(total - 1, zPage + d)); zoomShow(); $("z-scroll").scrollTop = 0; }
  function closeZoom() { $("zoom").classList.add("hidden"); document.body.classList.remove("zoom-open"); if (Math.abs(zPage - current()) > 0) go(zPage); }
  $("bb-zoom").onclick = () => { zPage = current(); zLevel = 1; zoomShow(); $("zoom").classList.remove("hidden"); document.body.classList.add("zoom-open"); $("z-scroll").scrollTop = 0; };
  $("z-close").onclick = closeZoom;
  $("z-prev").onclick = () => zoomStep(-1);
  $("z-next").onclick = () => zoomStep(1);
  $("z-in").onclick = () => { zLevel = Math.min(3, zLevel + 0.5); zoomShow(); };
  $("z-out").onclick = () => { zLevel = Math.max(1, zLevel - 0.5); zoomShow(); };

  // ---- full screen (falls back to an immersive layout where the browser has no full-screen API) ----
  $("bb-full").onclick = () => {
    const on = document.body.classList.toggle("immersive");
    const root = document.documentElement;
    if (on && root.requestFullscreen) root.requestFullscreen().catch(() => {});
    else if (!on && document.fullscreenElement) document.exitFullscreen().catch(() => {});
    setTimeout(() => build(current()), 120);
  };
  document.addEventListener("fullscreenchange", () => {
    if (!document.fullscreenElement && document.body.classList.contains("immersive")) { document.body.classList.remove("immersive"); setTimeout(() => build(current()), 120); }
  });

  let rt = 0, lastW = window.innerWidth, lastH = window.innerHeight;
  window.addEventListener("resize", () => {
    clearTimeout(rt);
    rt = setTimeout(() => {
      // Ignore the small height changes that mobile browsers make while scrolling (address bar).
      if (window.innerWidth === lastW && Math.abs(window.innerHeight - lastH) < 120) return;
      lastW = window.innerWidth; lastH = window.innerHeight;
      if (flip) build(current());
    }, 200);
  });

  // Notes are for reading on the site: no right-click / long-press "save image" menu on the pages.
  document.addEventListener("contextmenu", (e) => { if (e.target.closest(".bk-page, #zoom")) e.preventDefault(); });

  Auth.requireLogin().then((u) => {
    showUser(u);
    if (!/^[a-z0-9-]+$/.test(slug) || !meta || !meta.book) return fail("These notes aren't available yet.");
    book = meta.book; total = book.pages; ratio = book.w / book.h;
    document.title = `${meta.subject} – Handwritten Notes`;
    $("book-title").textContent = meta.subject;
    $("book-sub").textContent = `Handwritten-style short notes · ${total} pages${book.edition ? " · " + book.edition : ""}`;
    if (meta.status === "ready" && meta.quick !== false) $("quick-link").href = "note.html?s=" + encodeURIComponent(slug);
    else $("quick-link").classList.add("hidden");
    let start = 0;
    try { start = Math.max(0, Math.min(total - 1, parseInt(localStorage.getItem(KEY), 10) || 0)); } catch (e) {}
    build(start);
    if (window.FTS && FTS.ready) FTS.ready("notes"); else document.body.dataset.readyKind = "notes";
  });
})();
