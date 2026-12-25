// Notes page: a 3D "study roadmap" of the subject notebooks, plus the simple list (search + cards).
// Reading progress comes from the notebook reader (localStorage): ets:bookmax:<slug> (highest page reached),
// ets:book:<slug> (page open last time), ets:booklast (notebook opened last) and ets:readdays (days studied).
(function () {
  const { esc, revised, showUser, fmtDate } = NotesKit;
  const subjects = (window.NOTES_INDEX || []).filter((s) => s.group !== "gs");
  const grid = document.getElementById("subject-grid");
  const empty = document.getElementById("notes-empty");
  const q = document.getElementById("notes-q");

  // Suggested reading order (same as the test roadmap). Subjects not listed follow in index order.
  const ORDER = ["circuits", "em-fields", "measurements", "machines", "power-systems", "control-systems",
    "analog-electronics", "digital-electronics", "power-electronics", "processors", "communication", "renewable-energy"];
  const TIPS = [
    "Read 10 pages a day and you will finish a notebook in about a week.",
    "After each chapter, close the notebook and recall the key formulas in your own words.",
    "Revise the boxed formulas and exam tips again the next day — that is how they stay in memory.",
    "Finish a notebook, then take the subject-wise test while the topics are fresh.",
    "Small daily reading beats long reading once a week. Keep your study streak going!",
    "Mark the topics you find hard and read them once more before the full mock test."
  ];

  const num = (k) => { try { return parseInt(localStorage.getItem(k), 10); } catch (e) { return NaN; } };
  const json = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };

  function progressOf(s) {
    if (s.status !== "ready" || !s.book) return { read: 0, total: 0, pct: 0, state: "soon", at: 0 };
    const total = s.book.pages;
    let max = num("ets:bookmax:" + s.slug);
    const last = num("ets:book:" + s.slug);                    // older readers: page index they stopped at
    if (isNaN(max)) max = isNaN(last) ? 0 : last + 1;
    const read = Math.max(0, Math.min(total, max));
    const pct = total ? Math.round((read / total) * 100) : 0;
    const state = read >= total - 1 ? "done" : read > 1 ? "live" : "fresh";
    return { read, total, pct, state, resume: isNaN(last) ? 0 : last + 1 };
  }

  function streak() {
    const days = new Set(json("ets:readdays", []));
    const key = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    const d = new Date(); let n = 0;
    if (!days.has(key(d))) d.setDate(d.getDate() - 1);         // yesterday still keeps the streak alive today
    while (days.has(key(d))) { n++; d.setDate(d.getDate() - 1); }
    return { n, today: days.has(key(new Date())), total: days.size };
  }

  // ---------- Roadmap ----------
  let books = [];
  function buildBooks() {
    const list = subjects.slice().sort((a, b) => {
      const x = ORDER.indexOf(a.slug), y = ORDER.indexOf(b.slug);
      return (x < 0 ? 99 + subjects.indexOf(a) : x) - (y < 0 ? 99 + subjects.indexOf(b) : y);
    });
    books = list.map((s, i) => ({ s, n: i + 1, p: progressOf(s) }));
  }

  function suggestion() {
    const ready = books.filter((b) => b.p.state !== "soon");
    const last = json("ets:booklast", null);
    const lastB = last && ready.find((b) => b.s.slug === last.slug);
    if (lastB && lastB.p.state === "live") return { b: lastB, kind: "resume" };
    const reading = ready.find((b) => b.p.state === "live");
    if (reading) return { b: reading, kind: "resume" };
    const fresh = ready.find((b) => b.p.state === "fresh");
    if (fresh) return { b: fresh, kind: ready.some((b) => b.p.state === "done") ? "next" : "start" };
    return ready.length ? { b: ready[0], kind: "all" } : null;
  }

  const href = (b) => `notebook.html?s=${encodeURIComponent(b.s.slug)}`;

  function renderHud() {
    const ready = books.filter((b) => b.p.state !== "soon");
    const pages = ready.reduce((t, b) => t + b.p.total, 0), read = ready.reduce((t, b) => t + b.p.read, 0);
    const done = ready.filter((b) => b.p.state === "done").length, st = streak();
    const pct = pages ? Math.round((read / pages) * 100) : 0;
    const nb = ready.length ? Math.round(done / ready.length * 100) : 0, sp = Math.round(Math.min(st.n, 7) / 7 * 100);
    const gauge = (cls, ico, pc, val, label, sub) => `
      <div class="gauge ${cls}" style="--g:${pc}">
        <span class="gauge-dial"><svg viewBox="0 0 120 120" aria-hidden="true">
          <circle class="gt" cx="60" cy="60" r="50"/><circle class="gf" cx="60" cy="60" r="50" pathLength="100" stroke-dasharray="${pc} 100"/>
          ${Array.from({ length: 24 }, (_, k) => `<line x1="60" y1="3" x2="60" y2="${k % 6 ? 7 : 10}" transform="rotate(${k * 15} 60 60)"/>`).join("")}</svg>
          <span class="gauge-in"><i>${ico}</i><b>${val}</b></span></span>
        <span class="gauge-copy"><small>${label}</small><em>${sub}</em></span>
      </div>`;
    document.getElementById("lib-hud").innerHTML =
      gauge("teal", "📖", pct, `${pct}%`, `Pages read · ${read} / ${pages}`, read ? "Keep going!" : "Start with any subject") +
      gauge("gold", "🏁", nb, `${done}/${ready.length}`, "Notebooks finished", "Read to the last page") +
      gauge("fire", "🔥", sp, `${st.n}`, `Day${st.n === 1 ? "" : "s"} study streak`, st.today ? "You studied today — well done!" : st.n ? "Read a few pages today" : "Read a few pages every day");
  }

  function renderNext() {
    const g = suggestion(), el = document.getElementById("lib-next");
    if (!g) { el.innerHTML = ""; return; }
    const b = g.b, tip = TIPS[new Date().getDate() % TIPS.length];
    const t = Quest.testsForNote(b.s.slug)[0];
    const map = {
      resume: ["Continue where you left off", `Continue reading: ${b.s.subject}`, `You are on page ${Math.min(b.p.resume || 1, b.p.total)} of ${b.p.total} (${b.p.pct}% read). Keep going — you are doing great!`, `Continue from page ${Math.min(b.p.resume || 1, b.p.total)}`],
      start: ["Start here", `Begin with ${b.s.subject}`, "This is a good first subject. Or choose any notebook you like from the roadmap below — read at your own pace.", "Open the notebook"],
      next: ["Your next step", `Next notebook: ${b.s.subject}`, "Great work finishing a notebook! Pick up the next subject and keep your revision moving.", "Open the notebook"],
      all: ["Excellent!", "You have finished every notebook", "Revise your weaker subjects once more and take the full mock tests for the real exam experience.", "Read again"]
    }[g.kind];
    el.innerHTML = `
      <div class="mission-card ${g.kind === "all" ? "arena" : "next"}">
        <div class="mission-orb" aria-hidden="true"><span>${g.kind === "resume" ? "▶" : g.kind === "all" ? "🏆" : "📖"}</span></div>
        <div class="mission-copy"><p class="mission-label">${map[0]}</p><h3>${esc(map[1])}</h3><p>${esc(map[2])}</p>
          <p class="mission-tip">💡 ${esc(tip)}</p></div>
        <div class="mission-actions"><a class="btn primary" href="${g.kind === "all" ? "index.html#tests" : href(b)}">${g.kind === "all" ? "Go to the tests" : map[3]} →</a>
          ${t && g.kind !== "all" ? `<a class="btn glass" href="test.html?id=${encodeURIComponent(t.id)}">Test yourself</a>` : ""}</div>
      </div>`;
  }

  // ---------- The knowledge reactor: notebooks orbit a glowing core in 3D ----------
  const RX = { base: 0, target: null, focus: 0, hover: false, drag: null, idle: 0, raf: 0, vis: true, last: 0, built: false };
  function renderMap() {
    const g = suggestion(), sug = g && g.kind !== "all" ? g.b.s.slug : null;
    const map = document.getElementById("lib-map");
    const ready = books.filter((b) => b.p.state !== "soon");
    map.innerHTML = `<canvas class="rx-arcs" aria-hidden="true"></canvas>
      <div class="rx-floor" aria-hidden="true"><i></i><i></i><i></i></div>
      <div class="rx-core" aria-hidden="true"><span class="rx-plasma"></span><span class="rx-cring a"></span><span class="rx-cring b"></span><span class="rx-cring c"></span>
        <span class="rx-core-txt"><b>${ready.length}</b><small>notebooks</small></span></div>` +
      books.map((b, i) => {
        const st = b.p.state, tone = esc(b.s.tone || "t"), pct = st === "done" ? 100 : b.p.pct;
        return `<button class="rx-orb ${st} ${sug === b.s.slug ? "next" : ""} tone-${tone}" type="button" data-i="${i}" style="--i:${i}"
          aria-label="Notebook ${b.n}: ${esc(b.s.subject)}${st === "soon" ? " (coming soon)" : `, ${pct}% read`}">
          <span class="rx-ball"><span class="rx-glow"></span>
            <svg class="rx-ring" viewBox="0 0 100 100" aria-hidden="true"><circle class="t" cx="50" cy="50" r="46"/><circle class="f" cx="50" cy="50" r="46" pathLength="100" stroke-dasharray="${pct} 100"/></svg>
            <span class="rx-sphere"><span class="rx-glyph">${esc(b.s.glyph || "⚡")}</span></span>
            ${st === "done" ? `<span class="rx-badge">✓</span>` : ""}</span>
          <span class="rx-name">${esc(b.s.subject)}</span>
        </button>`;
      }).join("") +
      `<button class="rx-nav prev" type="button" aria-label="Previous notebook">‹</button><button class="rx-nav nextb" type="button" aria-label="Next notebook">›</button>`;
    if (!RX.built) {
      const start = sug ? books.findIndex((b) => b.s.slug === sug) : 0;
      RX.base = -(Math.max(0, start) * 2 * Math.PI / books.length); RX.focus = Math.max(0, start);
      RX.built = true; bindReactor(map);
    }
    place(); readout(true); loop();
  }

  const N = () => books.length || 1;
  const step = () => 2 * Math.PI / N();
  function geom(map) {
    const W = map.clientWidth, H = map.clientHeight, narrow = W < 640;
    return { W, H, cx: W / 2, cy: H * (narrow ? 0.44 : 0.48), rx: Math.min(W * (narrow ? 0.4 : 0.42), 470), ry: Math.min(W * (narrow ? 0.4 : 0.42), 470) * (narrow ? 0.62 : 0.3), narrow };
  }
  function place() {
    const map = document.getElementById("lib-map"); if (!map) return;
    const G = geom(map), orbs = map.querySelectorAll(".rx-orb");
    let best = -2, bi = 0;
    orbs.forEach((o, i) => {
      const th = RX.base + i * step(), c = Math.cos(th), d = (c + 1) / 2;
      const x = G.cx + G.rx * Math.sin(th), y = G.cy + G.ry * c;
      const sc = (G.narrow ? 0.4 : 0.48) + (G.narrow ? 0.6 : 0.52) * d;
      o.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px) translate(-50%, -50%) scale(${sc.toFixed(3)})`;
      o.style.zIndex = String(Math.round(d * 100) + (c > 0 ? 60 : 0));
      o.style.setProperty("--d", d.toFixed(3));
      if (c > best) { best = c; bi = i; }
    });
    orbs.forEach((o, i) => o.classList.toggle("focus", i === bi));
    if (bi !== RX.focus) { RX.focus = bi; readout(); }
    RX.G = G;
  }
  function goTo(i) {
    // rotate the shortest way so that notebook i comes to the front
    const want = -i * step();
    let diff = (want - RX.base) % (2 * Math.PI);
    if (diff > Math.PI) diff -= 2 * Math.PI; if (diff < -Math.PI) diff += 2 * Math.PI;
    RX.target = RX.base + diff; RX.idle = performance.now(); loop();
  }
  function loop() {
    if (RX.raf) return;
    const tick = (t) => {
      RX.raf = 0;
      const dt = Math.min(50, t - (RX.last || t)); RX.last = t;
      if (RX.target != null) {
        const k = RX.target - RX.base; RX.base += k * Math.min(1, dt / 140);
        if (Math.abs(k) < 0.002) { RX.base = RX.target; RX.target = null; }
      } else if (!RX.drag && !RX.hover && !FX.reduce && t - RX.idle > 6000) {
        RX.base -= dt * 0.00009;                                      // slow, calm spin
      }
      place(); arcs(t);
      if (RX.vis && !(FX.reduce && RX.target == null)) RX.raf = requestAnimationFrame(tick);
    };
    RX.raf = requestAnimationFrame(tick);
  }
  // electric arcs from the core to the notebook in front, and a flowing orbit track
  function arcs(t) {
    const map = document.getElementById("lib-map"), cv = map && map.querySelector(".rx-arcs"); if (!cv || !RX.G) return;
    const G = RX.G, dpr = Math.min(2, window.devicePixelRatio || 1);
    if (cv.width !== Math.round(G.W * dpr) || cv.height !== Math.round(G.H * dpr)) { cv.width = Math.round(G.W * dpr); cv.height = Math.round(G.H * dpr); }
    const x = cv.getContext("2d"); x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, G.W, G.H);
    // orbit track with running sparks
    x.save(); x.strokeStyle = "rgba(124,245,227,.18)"; x.lineWidth = 1.5; x.setLineDash([3, 9]); x.lineDashOffset = -t / 40;
    x.beginPath(); x.ellipse(G.cx, G.cy, G.rx, G.ry, 0, 0, Math.PI * 2); x.stroke(); x.restore();
    for (let k = 0; k < 5; k++) {
      const a = t / 2600 + k * 1.2566, px = G.cx + G.rx * Math.sin(a), py = G.cy + G.ry * Math.cos(a), dd = (Math.cos(a) + 1) / 2;
      const gr = x.createRadialGradient(px, py, 0, px, py, 10); gr.addColorStop(0, `rgba(180,255,240,${.35 + .6 * dd})`); gr.addColorStop(1, "rgba(180,255,240,0)");
      x.fillStyle = gr; x.beginPath(); x.arc(px, py, 10, 0, Math.PI * 2); x.fill();
    }
    // lightning to the front notebook (and a soft flicker to its neighbours)
    const th = RX.base + RX.focus * step(), fx = G.cx + G.rx * Math.sin(th), fy = G.cy + G.ry * Math.cos(th);
    const bolt = (x1, y1, x2, y2, w, col, seed) => {
      const n = 9; x.beginPath(); x.moveTo(x1, y1);
      for (let i = 1; i < n; i++) {
        const f = i / n, j = Math.sin(seed * 13.7 + i * 7.3 + Math.floor(t / 90) * 3.1) * 14 * Math.sin(f * Math.PI);
        x.lineTo(x1 + (x2 - x1) * f + j, y1 + (y2 - y1) * f + j * .4);
      }
      x.lineTo(x2, y2); x.strokeStyle = col; x.lineWidth = w; x.shadowColor = col; x.shadowBlur = 14; x.stroke(); x.shadowBlur = 0;
    };
    const coreY = G.cy - (G.narrow ? 6 : 10);
    if (!FX.reduce) {
      bolt(G.cx, coreY, fx, fy - 8, 2.2, "rgba(150,240,255,.85)", 1);
      bolt(G.cx, coreY, fx, fy - 8, 1, "rgba(255,255,255,.9)", 2);
      if (Math.floor(t / 700) % 3 === 0) {
        [-1, 1].forEach((s, q) => { const a = th + s * step(), ax = G.cx + G.rx * Math.sin(a), ay = G.cy + G.ry * Math.cos(a); bolt(G.cx, coreY, ax, ay, 1, "rgba(180,160,255,.45)", 3 + q); });
      }
    }
  }
  function bindReactor(map) {
    map.addEventListener("click", (e) => {
      if (RX.moved) { RX.moved = false; return; }
      if (e.target.closest(".rx-nav.prev")) { goTo((RX.focus - 1 + N()) % N()); return; }
      if (e.target.closest(".rx-nav.nextb")) { goTo((RX.focus + 1) % N()); return; }
      const o = e.target.closest(".rx-orb"); if (!o) return;
      const i = +o.dataset.i;
      if (i === RX.focus && RX.target == null) openDetails(i); else goTo(i);
    });
    map.addEventListener("focusin", (e) => { const o = e.target.closest(".rx-orb"); if (o) goTo(+o.dataset.i); });
    map.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") { e.preventDefault(); goTo((RX.focus + 1) % N()); }
      if (e.key === "ArrowLeft") { e.preventDefault(); goTo((RX.focus - 1 + N()) % N()); }
    });
    map.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") RX.hover = true; });
    map.addEventListener("pointerleave", () => { RX.hover = false; RX.idle = performance.now() - 3000; });
    map.addEventListener("pointerdown", (e) => { RX.drag = { x: e.clientX, b: RX.base, id: e.pointerId }; RX.moved = false; RX.target = null; });
    window.addEventListener("pointermove", (e) => {
      if (!RX.drag || e.pointerId !== RX.drag.id) return;
      const dx = e.clientX - RX.drag.x; if (Math.abs(dx) > 6) RX.moved = true;
      if (RX.moved) { RX.base = RX.drag.b + dx / Math.max(160, (RX.G ? RX.G.rx : 300)) * 1.1; loop(); }
    });
    const up = () => { if (!RX.drag) return; RX.drag = null; RX.idle = performance.now(); if (RX.moved) goTo(nearest()); };
    window.addEventListener("pointerup", up); window.addEventListener("pointercancel", up);
    if ("IntersectionObserver" in window) new IntersectionObserver((en) => { RX.vis = en[0].isIntersecting; if (RX.vis) loop(); }).observe(map);
    document.addEventListener("visibilitychange", () => { RX.vis = !document.hidden; if (RX.vis) loop(); });
  }
  function nearest() { let best = -2, bi = 0; for (let i = 0; i < N(); i++) { const c = Math.cos(RX.base + i * step()); if (c > best) { best = c; bi = i; } } return bi; }

  // the glowing read-out under the reactor: details of the notebook in front
  function readout(force) {
    const el = document.getElementById("rx-read"); if (!el || !books.length) return;
    const b = books[RX.focus], s = b.s, p = b.p, st = p.state;
    const t = Quest.testsForNote(s.slug)[0];
    el.className = `rx-read tone-${esc(s.tone || "t")} ${st}`;
    el.innerHTML = `
      <div class="rx-holo">
        <span class="rx-holo-orb"><span>${esc(s.glyph || "⚡")}</span></span>
        <div class="rx-holo-copy">
          <p class="rx-kick">Notebook ${b.n} of ${books.length}${st === "done" ? " · finished ✓" : st === "live" ? " · reading" : ""}</p>
          <h4>${esc(s.subject)}</h4>
          ${st === "soon" ? `<p class="rx-sub">This notebook is being written and will be added soon.</p>` : `
          <p class="rx-sub">${p.total} pages · ${s.topics || "—"} chapters · ${p.pct}% read</p>
          <span class="nb-bar"><i style="width:${p.pct}%"></i></span>`}
        </div>
        ${st === "soon" ? "" : `<div class="rx-holo-act"><a class="btn primary" href="${href(b)}">${st === "done" ? "Read again" : st === "live" ? `Continue · page ${Math.min(p.resume || 1, p.total)}` : "Open notebook"} →</a>
          <button class="btn glass" type="button" data-more="${RX.focus}">Details${t ? " & tests" : ""}</button></div>`}
      </div>
      <div class="rx-dots" role="tablist" aria-label="Choose a notebook">${books.map((x, i) => `<button type="button" class="${i === RX.focus ? "on" : ""} ${x.p.state}" data-go="${i}" aria-label="${esc(x.s.subject)}"></button>`).join("")}</div>`;
    if (!force) { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); }
  }
  document.addEventListener("click", (e) => {
    const go = e.target.closest("#rx-read [data-go]"); if (go) { goTo(+go.dataset.go); return; }
    const more = e.target.closest("#rx-read [data-more]"); if (more) openDetails(+more.dataset.more);
  });

  function renderGate() {
    const ready = books.filter((b) => b.p.state !== "soon"), done = ready.filter((b) => b.p.state === "done").length;
    const need = Math.min(6, ready.length);
    document.getElementById("lib-gate").innerHTML = `
      <div class="gate-arch ${done >= need ? "open" : ""}">
        <span class="gate-ico">📝</span>
        <div><b>${done >= need ? "Great reading! Put it to the test with the full mock tests." : "Read the notes, then test yourself"}</b>
          <div class="hud-bar gold"><i style="width:${need ? Math.round(Math.min(done, need) / need * 100) : 0}%"></i></div>
          <small>${done >= need ? "" : `${Math.min(done, need)} of ${need} notebooks finished · `}Every subject has a subject-wise test, and the full mock tests cover the whole syllabus.</small></div>
        <a class="btn primary small" href="index.html#tests">Go to tests →</a>
      </div>`;
  }

  let lt; window.addEventListener("resize", () => { clearTimeout(lt); lt = setTimeout(place, 120); });

  // Notebook details pop-up
  let attempts = [];
  function openDetails(i) {
    const b = books[i], s = b.s, p = b.p;
    if (p.state === "soon") {
      Quest.popup(`<div class="qpop-orb tone-${esc(s.tone || "t")}"><span>${esc(s.glyph || "⚡")}</span></div>
        <p class="qpop-kicker">Notebook ${b.n} of ${books.length}</p><h2>${esc(s.subject)}</h2>
        <p class="qpop-sub">This notebook is being written and will be added soon. Meanwhile, keep revising the other subjects!</p>`, { cls: "lib-pop" });
      return;
    }
    const tests = Quest.testsForNote(s.slug);
    const G = Quest.build(attempts);
    const best = (t) => { const l = G.stations.flatMap((x) => x.levels).find((l) => l.t.id === t.id); return l && l.best ? l.best : null; };
    const left = p.total - p.read, days = Math.max(1, Math.ceil(left / 10));
    Quest.popup(`
      <div class="qpop-orb tone-${esc(s.tone || "t")}"><span>${esc(s.glyph || "⚡")}</span></div>
      <p class="qpop-kicker">Notebook ${b.n} of ${books.length}</p>
      <h2>${esc(s.subject)}</h2>
      <p class="qpop-sub">${esc(s.summary || "")}</p>
      <div class="lib-stats">
        <div><b>${p.total}</b><small>pages</small></div><div><b>${s.topics || "—"}</b><small>chapters</small></div><div><b>${p.pct}%</b><small>read</small></div>
      </div>
      <div class="nb-bar big"><i style="width:${p.pct}%"></i></div>
      <p class="qpop-sub">${p.state === "done" ? "✓ You have finished this notebook. Read it once more before the exam to keep it fresh." : p.state === "live" ? `${left} pages to go — about ${days} day${days > 1 ? "s" : ""} at 10 pages a day. You can do it!` : `About ${days} day${days > 1 ? "s" : ""} at 10 pages a day. Start today!`}</p>
      <div class="qpop-actions"><a class="btn primary" href="${href(b)}">${p.state === "done" ? "Read again" : p.state === "live" ? `Continue from page ${Math.min(p.resume || 1, p.total)}` : "Start reading"} →</a></div>
      ${tests.length ? `<p class="qpop-label">📝 After reading, test yourself</p><div class="qpop-actions">${tests.map((t) => { const bs = best(t); return `<a class="btn glass" href="test.html?id=${encodeURIComponent(t.id)}">${esc(t.title)}${bs ? ` · best ${bs.pct}%` : ""}</a>`; }).join("")}</div>` : ""}
      <p class="qpop-tip">💡 Read one chapter at a time. At the end of each chapter, recall the key formulas without looking.</p>`, { cls: "lib-pop" });
  }

  // Floating formula sky
  function formulaSky() {
    const sky = document.getElementById("formula-sky"); if (!sky || FX.reduce) return;
    const f = ["V = IR", "P = VI cos φ", "Ω", "∮ B·dl = μ₀I", "ω = 2πf", "Z = R + jX", "∇·D = ρ", "E = −dΦ/dt", "τ = RC", "N = 120f/P",
      "Q = 1/R √(L/C)", "λ", "√3", "∫", "π", "η", "kVA", "s = (Ns−N)/Ns", "G(s)", "dB", "1/jωC", "e = Blv"];
    sky.innerHTML = f.map((t, i) => `<span style="--x:${(i * 37) % 100}%;--d:${14 + (i * 7) % 12}s;--s:${0.75 + ((i * 13) % 6) / 10};--delay:${-(i * 2.3) % 20}s">${esc(t)}</span>`).join("");
  }

  function renderLibrary() {
    buildBooks(); renderHud(); renderNext(); renderMap(); renderGate();
    FX.bindTilt(document.getElementById("library"));
  }

  // ---------- Simple list (search + cards) ----------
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
    shown.sort((a, b) => (a.status === "ready" ? 0 : 1) - (b.status === "ready" ? 0 : 1));
    grid.innerHTML = shown.map(card).join("");
    empty.classList.toggle("hidden", shown.length > 0);
    FX.bindTilt(grid);
  }

  q.addEventListener("input", render);

  Auth.requireLogin().then(async (u) => {
    showUser(u);
    formulaSky();
    renderLibrary();
    render();
    FX.reveal();
    try { attempts = await Store.attempts(); } catch (e) { attempts = []; }
  });
})();
