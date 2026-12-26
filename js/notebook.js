// Notebook reader: a 3D page-turning flipbook of the handwritten-style notes (page images; read on the site only — no download, save or print).
(function () {
  const { esc, showUser } = NotesKit;
  const slug = new URLSearchParams(location.search).get("s") || "";
  const meta = (window.NOTES_INDEX || []).find((s) => s.slug === slug);
  const $ = (id) => document.getElementById(id);
  const wrap = $("wrap"), stage = $("stage"), input = $("bb-input");
  const KEY = "ets:book:" + slug;
  let flip = null, total = 0, book = null, ratio = 0.7, portrait = false;
  let toc = [], lastChap = -1, opened = false, warm = false;
  const MARKS = "ets:bookmarks:" + slug;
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

  // Keep only the pages near the open page in memory. Each page is a large
  // picture; on iPhones Safari closes the tab when too many stay loaded.
  const BLANK = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7";
  function loadAround(i) {
    wrap.querySelectorAll(".bk-page img[data-n]").forEach((img) => {
      const n = +img.dataset.n;
      const near = n >= i - 3 && n <= i + 6;
      if (near && img.dataset.src) { img.src = img.dataset.src; img.removeAttribute("data-src"); }
      else if (!near && !img.dataset.src) { img.dataset.src = src(n); img.src = BLANK; }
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
    see(pair);
    loadAround(i);
    chapterUpdate(pair);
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
      d.innerHTML = `<img data-n="${i}" data-src="${src(i)}" src="${BLANK}" decoding="async" alt="Page ${i + 1}" draggable="false"><span class="bk-num">${i + 1}</span>`;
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
      else openZoom(current());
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
    if (e.target.closest && e.target.closest("#toc")) { if (e.key === "Escape") closeToc(); return; }
    if (e.key === "ArrowRight") flip.flipNext();
    if (e.key === "ArrowLeft") flip.flipPrev();
    if (e.key === "c" || e.key === "C") openToc();
    if (e.key === "b" || e.key === "B") toggleMark();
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
  function openZoom(i) { zPage = i; zLevel = 1; zoomShow(); $("zoom").classList.remove("hidden"); document.body.classList.add("zoom-open"); $("z-scroll").scrollTop = 0; }
  $("bb-zoom").onclick = () => openZoom(current());
  if (!touch) wrap.addEventListener("dblclick", (e) => {
    const r = wrap.getBoundingClientRect(), right = !portrait && e.clientX > r.left + r.width / 2;
    const i = current(); openZoom(portrait || i === 0 ? i : Math.min(total - 1, i % 2 ? (right ? i + 1 : i) : (right ? i : i - 1)));
  });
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


  // ================= Chapter map, bookmarks, warm light and encouragement =================
  const TONE_TXT = (c) => c.fs ? "Formula sheet" : "Chapter " + c.n;
  const chapAt = (page) => { let k = -1; toc.forEach((c, j) => { if (c.page <= page) k = j; }); return k; };
  // Pages actually seen (a jump does not count the pages it skipped), so a chapter is ticked only when it was read.
  const SEEN = "ets:bookseen:" + slug;
  let seenSet = null;
  const seen = () => { if (!seenSet) { try { seenSet = new Set(JSON.parse(localStorage.getItem(SEEN) || "[]")); } catch (e) { seenSet = new Set(); } } return seenSet; };
  function see(pair) { const st = seen(), n = st.size; pair.forEach((x) => st.add(x)); if (st.size !== n) try { localStorage.setItem(SEEN, JSON.stringify([...st])); } catch (e) {} }
  const share = (c) => { let k = 0; for (let x = c.page; x <= c.end; x++) if (seen().has(x)) k++; return k / (c.end - c.page + 1); };
  const isRead = (c) => share(c) >= 0.8;
  const marks = () => { try { return JSON.parse(localStorage.getItem(MARKS) || "[]"); } catch (e) { return []; } };
  const saveMarks = (m) => { try { localStorage.setItem(MARKS, JSON.stringify(m)); } catch (e) {} };

  let toastT = 0;
  function toast(html, ms) {
    const t = $("bk-toast"); t.innerHTML = html; t.classList.add("show");
    clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove("show"), ms || 4200);
  }
  $("bk-toast").addEventListener("click", (e) => { const b = e.target.closest("[data-go]"); if (b) go(+b.dataset.go - 1); $("bk-toast").classList.remove("show"); });

  const CHEERS = ["Well done!", "Great going!", "Super work!", "You're on fire!", "Brilliant progress!", "Keep it up!"];
  let curPair = [1];
  function chapterUpdate(pair) {
    curPair = pair;
    if (!toc.length) return;
    const page = pair[0], k = chapAt(Math.max(...pair));
    const now = $("bk-now");
    if (k < 0) {
      $("bkn-orb").textContent = "📖"; $("bkn-orb").style.background = "linear-gradient(135deg,#19d3b7,#2f8cff)";
      $("bkn-kicker").textContent = page <= 3 ? "Start here" : "Notebook";
      $("bkn-title").textContent = page <= 3 ? "Cover, reading guide & contents" : book.title;
      $("bkn-fill").style.width = "0%"; $("bkn-left").textContent = `${toc.filter((c) => !c.fs).length} chapters + formula sheet · tap for the chapter map`;
    } else {
      const c = toc[k], len = c.end - c.page + 1, at = Math.min(len, Math.max(...pair) - c.page + 1), left = c.end - Math.max(...pair);
      $("bkn-orb").textContent = c.n; $("bkn-orb").style.background = c.color;
      $("bkn-kicker").textContent = TONE_TXT(c) + ` of ${toc.filter((x) => !x.fs).length}`;
      $("bkn-title").textContent = c.title;
      $("bkn-fill").style.width = (at / len) * 100 + "%"; $("bkn-fill").style.background = c.color;
      $("bkn-left").textContent = left > 0 ? `page ${at} of ${len} · about ${left * 2} min to finish this chapter` : "last page of this chapter 🎯";
    }
    now.classList.remove("hidden");
    // chapter segments under the book
    const segs = $("bk-segs"), cur = Math.max(...pair);
    segs.querySelectorAll(".sg").forEach((el, j) => {
      const c = toc[j], f = share(c);
      el.firstElementChild.style.width = f * 100 + "%"; el.classList.toggle("here", j === k);
    });
    $("bb-mark").setAttribute("aria-pressed", marks().includes(page) ? "true" : "false");
    $("bb-mark").querySelector(".bm-ico").textContent = marks().includes(page) ? "★" : "☆";
    // encouragement when a new chapter begins (moving forward) and at the end of the book
    if (opened && k > lastChap && lastChap >= 0 && k >= 0) {
      const prev = toc[lastChap], c = toc[k];
      if (k !== lastChap + 1 || !isRead(prev)) toast(`<b>${esc(TONE_TXT(c))}</b><span>${esc(c.title)} — let's go! 🚀</span>`, 2600);
      else toast(c.fs
        ? `<b>🎉 All chapters done!</b><span>${CHEERS[k % CHEERS.length]} Now the formula sheet — read it once more on the morning of the exam.</span>`
        : `<b>🎉 ${esc(TONE_TXT(prev))} complete — ${CHEERS[k % CHEERS.length]}</b><span>Next up: <i>${esc(c.title)}</i>. One chapter at a time — you're doing great.</span>`);
    }
    if (opened && cur >= total && lastChap !== -2) {
      toast(`<b>🏆 You've finished the whole notebook!</b><span>Fantastic effort. Lock it in now — take the subject test on the website.</span><a class="tb" href="index.html#tests">Take a test →</a>`, 7000);
      lastChap = -2; return;
    }
    if (lastChap !== -2 || cur < total) lastChap = k;
  }

  function drawSegs() {
    const segs = $("bk-segs");
    segs.innerHTML = toc.map((c, j) => `<button type="button" class="sg" style="--c:${c.color};flex:${c.end - c.page + 1}" data-j="${j}" title="${esc(TONE_TXT(c) + " · " + c.title + " · page " + c.page)}" aria-label="${esc(TONE_TXT(c) + ": " + c.title)}"><i></i></button>`).join("");
    segs.onclick = (e) => { const b = e.target.closest(".sg"); if (b) { const c = toc[+b.dataset.j]; go(c.page - 1); toast(`<b>${esc(TONE_TXT(c))}</b><span>${esc(c.title)}</span>`, 2200); } };
    segs.classList.remove("hidden");
    document.querySelector(".book-progress").classList.add("hidden");
  }

  // ---- the drawer ----
  let tab = "ch";
  function openToc() {
    if (!toc.length) return;
    $("toc").classList.add("open"); $("toc").setAttribute("aria-hidden", "false"); $("toc-scrim").classList.remove("hidden");
    document.body.classList.add("toc-open"); renderToc();
    const here = $("td-list").querySelector(".tdc.here"); if (here) here.scrollIntoView({ block: "center" });
  }
  function closeToc() { $("toc").classList.remove("open"); $("toc").setAttribute("aria-hidden", "true"); $("toc-scrim").classList.add("hidden"); document.body.classList.remove("toc-open"); }
  $("bkn-open").onclick = $("bkn-map").onclick = $("bb-toc").onclick = openToc;
  $("td-close").onclick = closeToc; $("toc-scrim").onclick = closeToc;
  $("td-q").addEventListener("input", () => { tab = "ch"; setTab(); renderToc(); });
  function setTab() { $("td-t1").classList.toggle("on", tab === "ch"); $("td-t2").classList.toggle("on", tab === "bm"); $("td-t1").setAttribute("aria-selected", tab === "ch"); $("td-t2").setAttribute("aria-selected", tab === "bm"); }
  $("td-t1").onclick = () => { tab = "ch"; setTab(); renderToc(); };
  $("td-t2").onclick = () => { tab = "bm"; setTab(); renderToc(); };
  $("td-list").addEventListener("click", (e) => {
    const x = e.target.closest("[data-del]"); if (x) { saveMarks(marks().filter((m) => m !== +x.dataset.del)); renderToc(); update(); return; }
    const t = e.target.closest("[data-tog]"); if (t) { t.closest(".tdc").classList.toggle("exp"); return; }
    const g = e.target.closest("[data-go]"); if (g) { go(+g.dataset.go - 1); closeToc(); }
  });

  function renderToc() {
    const kHere = chapAt(Math.max(...curPair));
    const chaps = toc.filter((c) => !c.fs), done = chaps.filter(isRead).length;
    $("td-score").innerHTML = `<div class="ts-ring" style="--p:${Math.round((done / chaps.length) * 100)}"><b>${done}</b><small>of ${chaps.length}</small></div>
      <div><b>${done === 0 ? "Let's begin — pick any chapter!" : done === chaps.length ? "Every chapter read — amazing! 🏆" : done >= chaps.length / 2 ? "More than halfway — keep going! 💪" : "Nice start — one chapter at a time 🌱"}</b>
      <small>Chapters you have read to the end get a ✓. Tap a chapter to jump there, or ▾ to see its topics.</small></div>`;
    const bm = marks(); $("td-bmn").textContent = bm.length ? bm.length : "";
    const list = $("td-list");
    if (tab === "bm") {
      list.innerHTML = bm.length ? bm.sort((a, b) => a - b).map((p) => { const k = chapAt(p), c = toc[k];
        return `<div class="tdb"><button type="button" data-go="${p}"><span class="pg">p. ${p}</span><span>${c ? `<small>${esc(TONE_TXT(c))}</small>${esc(c.title)}` : "Opening pages"}</span></button><button type="button" class="x" data-del="${p}" aria-label="Remove bookmark">✕</button></div>`; }).join("")
        : `<p class="td-empty">No bookmarks yet. Press <b>☆ Bookmark</b> on any page you want to come back to — tricky formulas, favourite graphs, last-minute revision pages.</p>`;
      return;
    }
    const q = $("td-q").value.trim().toLowerCase();
    const rows = toc.map((c, j) => {
      const hitT = q ? c.topics.filter((t) => t.t.toLowerCase().includes(q)) : c.topics;
      const hitC = !q || c.title.toLowerCase().includes(q);
      if (q && !hitC && !hitT.length) return "";
      const sh = share(c), st = sh >= 0.8 ? "done" : sh > 0 ? "going" : "";
      return `<div class="tdc ${st} ${j === kHere ? "here" : ""} ${q ? "exp" : ""}" style="--c:${c.color}">
        <div class="tdc-row"><button type="button" class="tdc-go" data-go="${c.page}"><span class="o">${esc(c.n)}</span>
          <span class="tt"><small>${esc(TONE_TXT(c))}${j === kHere ? " · you are here" : st === "done" ? " · read ✓" : st === "going" ? " · in progress" : ""}</small>${esc(c.title)}</span>
          <span class="pg">p. ${c.page}</span></button>
          ${c.topics.length ? `<button type="button" class="tdc-tog" data-tog="1" aria-label="Show topics">▾</button>` : ""}</div>
        ${(q ? hitT : c.topics).length ? `<ol class="tdt">${(q ? hitT : c.topics).map((t) => `<li><button type="button" data-go="${t.page}"><span>${hi(t.t, q)}</span><em>p. ${t.page}</em></button></li>`).join("")}</ol>` : ""}
      </div>`;
    }).join("");
    list.innerHTML = rows || `<p class="td-empty">No topic matches “${esc(q)}”. Try a shorter word, like <b>${esc(q.slice(0, 4) || "power")}</b>.</p>`;
  }
  function hi(t, q) { if (!q) return esc(t); const i = t.toLowerCase().indexOf(q); return i < 0 ? esc(t) : esc(t.slice(0, i)) + "<mark>" + esc(t.slice(i, i + q.length)) + "</mark>" + esc(t.slice(i + q.length)); }

  // ---- bookmarks ----
  function toggleMark() {
    if (!flip) return;
    const p = current() + 1, m = marks(), on = m.includes(p);
    saveMarks(on ? m.filter((x) => x !== p) : m.concat(p));
    toast(on ? `<b>Bookmark removed</b><span>Page ${p}</span>` : `<b>★ Page ${p} bookmarked</b><span>Find it any time under 📑 Chapters → ★ Bookmarks.</span>`, 2600);
    update();
  }
  $("bb-mark").onclick = toggleMark;

  // ---- warm reading light (softer on the eyes at night) ----
  function setWarm(on) { warm = on; document.body.classList.toggle("warm", on); $("bb-warm").setAttribute("aria-pressed", on); try { localStorage.setItem("ets:warm", on ? "1" : ""); } catch (e) {} }
  $("bb-warm").onclick = () => { setWarm(!warm); toast(warm ? "<b>🌙 Warm light on</b><span>Softer colours for late-night study. Tap again to switch off.</span>" : "<b>☀️ Normal light</b>", 2200); };
  try { if (localStorage.getItem("ets:warm")) setWarm(true); } catch (e) {}

  function loadToc() {
    return fetch(`${book.dir}toc.json?v=${total}`).then((r) => r.ok ? r.json() : []).catch(() => []).then((t) => {
      toc = Array.isArray(t) ? t : [];
      if (!toc.length) { ["bk-now", "bb-toc"].forEach((id) => $(id).classList.add("hidden")); return; }
      $("td-subject").textContent = meta.subject; drawSegs();
    });
  }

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
    book.title = meta.subject;
    loadToc().then(() => {
      build(start);
      if (window.FTS && FTS.ready) FTS.ready("notes"); else document.body.dataset.readyKind = "notes";
      // A warm welcome as soon as the copyright notice has been closed.
      opened = true;
      const t0 = Date.now(), wait = setInterval(() => {
        if (document.body.classList.contains("notice-open") && Date.now() - t0 < 120000) return;
        if (!document.body.classList.contains("page-ready") && Date.now() - t0 < 4000) return;
        clearInterval(wait);
        const k2 = chapAt(current() + 1);
        if (start > 2 && k2 >= 0) toast(`<b>Welcome back! 👋</b><span>You stopped in <i>${esc(TONE_TXT(toc[k2]) + " · " + toc[k2].title)}</i>. Pick up right where you left off.</span>`, 5200);
        else if (toc.length) toast(`<b>Happy reading! 📖</b><span>${toc.filter((c) => !c.fs).length} chapters and a formula sheet inside. Tap <b>📑 Chapters</b> any time to jump straight to a topic.</span>`, 5200);
      }, 400);
    });
  });
})();
