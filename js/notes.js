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
    document.getElementById("lib-hud").innerHTML = `
      <div class="hud-tile tilt"><span class="hud-ico">📖</span><div><small>Pages read</small><b>${read} / ${pages}</b>
        <div class="hud-bar teal"><i style="width:${pct}%"></i></div><small>${pct}% of all notes${read ? " — keep going!" : " · start with any subject"}</small></div></div>
      <div class="hud-tile tilt"><span class="hud-ico star">🏁</span><div><small>Notebooks finished</small><b>${done} / ${ready.length}</b>
        <div class="hud-bar gold"><i style="width:${ready.length ? Math.round(done / ready.length * 100) : 0}%"></i></div><small>Read to the last page to finish a notebook</small></div></div>
      <div class="hud-tile tilt"><span class="hud-ico fire">🔥</span><div><small>Study streak</small><b>${st.n} day${st.n === 1 ? "" : "s"} in a row</b>
        <div class="streak-dots">${Array.from({ length: 7 }, (_, i) => `<i class="${i < Math.min(st.n, 7) ? "on" : ""}"></i>`).join("")}</div>
        <small>${st.today ? "You studied today — well done!" : st.n ? "Read a few pages today to keep your streak" : "Read a few pages every day"}</small></div></div>`;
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

  function renderMap() {
    const g = suggestion(), sug = g && g.kind !== "all" ? g.b.s.slug : null;
    const map = document.getElementById("lib-map");
    map.innerHTML = `<svg class="map-wire" aria-hidden="true"></svg>` + books.map((b, i) => {
      const st = b.p.state, tone = esc(b.s.tone || "t");
      return `
      <button class="nb ${st} ${sug === b.s.slug ? "next" : ""} tone-${tone}" type="button" data-i="${i}" style="--i:${i};--p:${b.p.pct}" ${st === "soon" ? "aria-disabled=\"true\"" : ""}>
        <span class="st-lv">Notebook ${b.n}</span>
        <span class="nb-planet">
          <span class="nb-halo"></span>
          <svg class="nb-ring" viewBox="0 0 120 120" aria-hidden="true"><circle class="nb-track" cx="60" cy="60" r="54"/>
            <circle class="nb-fill" cx="60" cy="60" r="54" pathLength="100" stroke-dasharray="${Math.max(b.p.pct, st === "done" ? 100 : 0)} 100"/>
            ${Array.from({ length: 12 }, (_, k) => `<line class="nb-tick" x1="60" y1="2" x2="60" y2="7" transform="rotate(${k * 30} 60 60)"/>`).join("")}</svg>
          <span class="nb-orbit"><span class="nb-electron"></span></span>
          <span class="nb-sphere"><span class="nb-glyph">${esc(b.s.glyph || "⚡")}</span></span>
          ${st === "done" ? `<span class="st-badge ok">✓</span>` : st === "live" ? `<span class="nb-pct">${b.p.pct}%</span>` : ""}
        </span>
        <span class="st-shadow"></span>
        <span class="st-card"><b>${esc(b.s.subject)}</b>
          ${st === "soon" ? `<small>Coming soon</small>` : `<span class="nb-bar"><i style="width:${b.p.pct}%"></i></span>
          <small>${st === "done" ? "Finished ✓" : st === "live" ? `${b.p.read} of ${b.p.total} pages · ${b.p.pct}%` : `${b.p.total} pages · not started`}</small>`}</span>
      </button>`;
    }).join("");
    layout();
  }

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

  // Winding path layout (same idea as the test roadmap).
  function layout() {
    const map = document.getElementById("lib-map"); if (!map) return;
    const nodes = [...map.querySelectorAll(".nb")];
    const W = map.clientWidth, narrow = W < 640;
    const cols = narrow ? [0.27, 0.73] : [0.14, 0.38, 0.62, 0.86];
    const pts = nodes.map((n, i) => {
      let x;
      if (narrow) x = cols[i % 2];
      else { const row = Math.floor(i / 4), k = i % 4; x = cols[row % 2 ? 3 - k : k]; }
      const y = narrow ? 90 + i * 205 : 100 + Math.floor(i / 4) * 310 + (i % 2) * 36;
      n.style.left = (x * 100) + "%"; n.style.top = y + "px";
      return [x * W, y];
    });
    const H = (pts.length ? Math.max(...pts.map((p) => p[1])) : 0) + (narrow ? 230 : 200);
    map.style.height = H + "px";
    const svg = map.querySelector(".map-wire");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    const seg = (a, b) => {
      const dy = (b[1] - a[1]) / 2, dx = (b[0] - a[0]) / 2;
      return Math.abs(b[1] - a[1]) > 60 ? `M${a[0]},${a[1]} C${a[0]},${a[1] + dy} ${b[0]},${b[1] - dy} ${b[0]},${b[1]}`
        : `M${a[0]},${a[1]} C${a[0] + dx},${a[1] - 50} ${b[0] - dx},${b[1] - 50} ${b[0]},${b[1]}`;
    };
    let base = "", live = "";
    for (let i = 0; i + 1 < pts.length; i++) {
      const d = seg(pts[i], pts[i + 1]);
      base += `<path d="${d}"/>`;
      if (books[i].p.state === "done") live += `<path d="${d}"/>`;
    }
    svg.innerHTML = `<g class="wire-base">${base}</g><g class="wire-glow">${live}</g><g class="wire-live">${live}</g>`;
  }
  let lt; window.addEventListener("resize", () => { clearTimeout(lt); lt = setTimeout(layout, 120); });

  // Notebook details pop-up
  let attempts = [];
  document.getElementById("lib-map").addEventListener("click", (e) => {
    const el = e.target.closest(".nb"); if (!el) return;
    const b = books[+el.dataset.i], s = b.s, p = b.p;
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
  });

  // Gentle 3D tilt of the board, and the floating formula sky
  const stage = document.getElementById("lib-stage");
  if (stage && !FX.reduce && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    stage.addEventListener("pointermove", (e) => {
      const r = stage.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      stage.style.setProperty("--rx", (8 - y * 4).toFixed(2) + "deg"); stage.style.setProperty("--ry", (x * 5).toFixed(2) + "deg");
    });
    stage.addEventListener("pointerleave", () => { stage.style.removeProperty("--rx"); stage.style.removeProperty("--ry"); });
  }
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
