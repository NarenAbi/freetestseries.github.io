(function () {
  const list = document.getElementById("test-list");
  const fullList = document.getElementById("full-list");
  const resolve = window.resolveTestId || ((id) => id);
  const byId = {};
  const history = document.getElementById("history");
  let filter = "all";

  // Hero stats from the test index
  const tests = window.TEST_INDEX;
  tests.forEach((t) => { byId[t.id] = t; });
  const qCount = tests.reduce((t, x) => t + x.questions, 0);
  document.getElementById("hero-stats").innerHTML = [
    [tests.length, "Mock tests"], [qCount, "Questions"], [11, "Subjects"], ["₹0", "Forever"]
  ].map(([n, l]) => `<li><b data-count="${typeof n === "number" ? n : ""}">${n}</b><span>${l}</span></li>`).join("");

  const ICON = {
    timer: '<path d="M12 7v5l3 2"/><circle cx="12" cy="13" r="8"/><path d="M9 2h6"/>',
    grid: '<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
    types: '<path d="M4 6h16M4 12h10M4 18h7"/><circle cx="19" cy="17" r="3"/>',
    chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    book: '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5"/><path d="M9 8h6"/>',
    phone: '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>'
  };
  const features = [
    ["timer", "Real countdown timer", "Auto-submits at zero and turns red in the last 5 minutes."],
    ["grid", "Exam-style palette", "Answered, not answered, not visited and marked for review, colour-coded."],
    ["types", "Real TNPSC pattern", "Five options including (E) Answer not known, 1½ marks each, no negative marking."],
    ["chart", "Instant analysis", "Score, accuracy and a subject-wise breakdown of every attempt."],
    ["book", "Worked solutions", "A clear explanation for every question, filterable by wrong or skipped."],
    ["phone", "Your history, anywhere", "Sign in on any phone or computer to see every past attempt and its solutions."]
  ];
  document.getElementById("feature-list").innerHTML = features.map(([ic, t, d], i) => `
    <div class="feature tilt reveal" style="--d:${i * 70}ms">
      <span class="f-icon"><svg viewBox="0 0 24 24" aria-hidden="true">${ICON[ic]}</svg></span>
      <h3>${t}</h3><p>${d}</p>
    </div>`).join("");

  let attemptsByTest = {};

  function renderTests() {
    const shown = tests.filter((t) => filter === "all" || t.exam === filter);
    fullList.innerHTML = cards(shown.filter((t) => t.category === "full")) || `<p class="muted">No full mock tests yet.</p>`;
    list.innerHTML = cards(shown.filter((t) => t.category !== "full")) || `<p class="muted">No subject tests yet.</p>`;
    FX.bindTilt(fullList);
    FX.bindTilt(list);
  }

  function cards(shown) {
    return shown.map((t, i) => {
      const inProgress = Store.progress(t.id);
      const done = attemptsByTest[t.id];
      const gate = t.exam.startsWith("GATE");
      const badge = inProgress ? `<span class="badge live">In progress</span>`
        : done ? `<span class="badge free">Best ${done.best}/${t.marks}</span>`
        : `<span class="badge free">Free</span>`;
      return `
        <article class="card test-card tilt reveal in" style="--d:${i * 80}ms">
          <div class="tc-top">
            <span class="exam-tag ${gate ? "gate" : "tnpsc"}">${esc(t.category === "full" ? "Full mock" : (t.subject || t.exam))}</span>
            ${badge}
          </div>
          <h3>${esc(t.title)}</h3>
          <p class="muted">${esc(t.description)}</p>
          <ul class="meta">
            <li><b>${t.questions}</b> Qs</li>
            <li><b>${t.marks}</b> Marks</li>
            <li><b>${t.duration}</b> Min</li>
          </ul>
          <a class="btn primary block" href="test.html?id=${encodeURIComponent(t.id)}">${inProgress ? "Resume test" : done ? "Take again" : "Start test"} →</a>
        </article>`;
    }).join("");
  }


  // ---------- Power Grid Quest (game roadmap) ----------
  let questState = null;
  // Analog score meter: 270° dial with score bands, a filled arc and a needle at the best score.
  function meterSvg(best) {
    const pct = best == null ? 0 : Math.max(0, Math.min(100, best));
    const arc = (from, to, cls) => `<circle class="${cls}" cx="60" cy="60" r="44" pathLength="100" stroke-dasharray="${(to - from) * 0.75} 100" stroke-dashoffset="${-from * 0.75}"/>`;
    const ticks = Array.from({ length: 11 }, (_, k) => `<line class="mt-tick${k % 5 ? "" : " major"}" x1="104" y1="60" x2="${k % 5 ? 98 : 95}" y2="60" transform="rotate(${135 + k * 27} 60 60)"/>`).join("");
    return `<svg class="mt-svg" viewBox="0 0 120 120" aria-hidden="true">
      <g transform="rotate(135 60 60)">${arc(0, 40, "z z1")}${arc(40, 60, "z z2")}${arc(60, 80, "z z3")}${arc(80, 100, "z z4")}
        ${best != null ? `<circle class="mt-fill" cx="60" cy="60" r="44" pathLength="100" stroke-dasharray="${pct * 0.75} 100"/>` : ""}</g>
      ${ticks}
      <g class="mt-needle" style="--a:${135 + pct * 2.7}deg"><path d="M52 55 L102 60 L52 65 Z"/><circle cx="60" cy="60" r="4"/></g>
    </svg>`;
  }

  function renderQuest(attempts) {
    const G = Quest.build(attempts || []);
    const rec = attempts ? Quest.recommend(G) : null;
    questState = G;
    const r = G.rank, span = r.next ? r.next - r.from : 1, into = r.next ? Math.min(100, Math.round(((r.done - r.from) / span) * 100)) : 100;
    const left = r.next ? r.next - r.done : 0;
    document.getElementById("quest-hud").innerHTML = `
      <div class="hud-tile rank tilt"><span class="hud-ico">${r.icon}</span><div><small>Your preparation stage</small><b>${esc(r.name)}</b>
        <div class="hud-bar"><i style="width:${into}%"></i></div><small>${r.next ? `Complete ${left} more subject${left > 1 ? "s" : ""} to reach “${esc(r.nextName)}”` : "Keep revising with full mock tests"}</small></div></div>
      <div class="hud-tile tilt"><span class="hud-ico">⚡</span><div><small>Subjects completed</small><b>${G.cleared} / ${G.stations.length}</b>
        <div class="hud-bar teal"><i style="width:${G.stations.length ? Math.round(G.cleared / G.stations.length * 100) : 0}%"></i></div><small>${G.taken ? `${G.taken} test${G.taken > 1 ? "s" : ""} taken · average score ${G.avg}%` : "Score 60 % or more to complete a subject"}</small></div></div>
      <div class="hud-tile tilt"><span class="hud-ico star">★</span><div><small>Stars collected</small><b>${G.stars} / ${G.maxStars}</b>
        <div class="hud-bar gold"><i style="width:${G.maxStars ? Math.round(G.stars / G.maxStars * 100) : 0}%"></i></div><small>3 stars = 80 % or more</small></div></div>`;

    // Next mission
    const next = document.getElementById("quest-next");
    next.innerHTML = rec ? `
      <div class="mission-card ${rec.kind}">
        <div class="mission-orb" aria-hidden="true"><span>${rec.kind === "retry" ? "↻" : rec.kind === "arena" ? "⚔" : rec.kind === "resume" ? "▶" : "➜"}</span></div>
        <div class="mission-copy"><p class="mission-label">${rec.kind === "retry" ? "Recommended for you" : rec.kind === "resume" ? "Continue where you left off" : "Your next step"}</p>
          <h3>${esc(rec.title)}</h3><p>${esc(rec.text)}</p></div>
        <div class="mission-actions">${Quest.btns(rec.actions)}</div>
      </div>` : `<div class="mission-card loading"><p class="muted">Loading your progress…</p></div>`;

    // Recommended station (glowing ring)
    const recSt = rec && rec.n ? rec.n : null;

    // World 1 map
    const map = document.getElementById("quest-map");
    map.innerHTML = `<svg class="map-wire" aria-hidden="true"></svg>` + G.stations.map((st, i) => {
      const state = st.inProgress ? "live" : st.cleared ? "done" : st.tried ? "retry" : "fresh";
      return `
      <button class="station ${state} ${recSt === st.n ? "next" : ""} tone-${st.tone}" type="button" data-st="${i}" style="--i:${i}">
        <span class="st-lv">Subject ${st.n}</span>
        <span class="st-coin meter">${meterSvg(st.bestPct)}
          <span class="mt-cap"><span class="st-glyph">${esc(st.glyph)}</span></span>
          <span class="mt-read">${st.bestPct != null ? `${st.bestPct}%` : "NEW"}</span>
          <span class="mt-glass"></span>
          ${state === "done" ? `<span class="st-badge ok">✓</span>` : state === "retry" ? `<span class="st-badge re">↻</span>` : state === "live" ? `<span class="st-badge live">▶</span>` : ""}</span>
        <span class="st-shadow"></span>
        <span class="st-card"><b>${esc(st.short)}</b>
          ${Quest.starRow(Math.min(3, Math.max(...st.levels.map((l) => l.stars))))}
          <small>${st.levels.length} test${st.levels.length > 1 ? "s" : ""}${st.bestPct != null ? ` · best ${st.bestPct}%` : ""}</small></span>
      </button>`;
    }).join("");
    layoutMap();

    // Gate + World 2
    const need = G.arenaNeed, have = Math.min(G.cleared, need);
    document.getElementById("arena-gate").innerHTML = `
      <div class="gate-arch ${G.arenaReady ? "open" : ""}">
        <span class="gate-ico">${G.arenaReady ? "🔓" : "🔐"}</span>
        <div><b>${G.arenaReady ? "Great progress — you are ready for the full mock tests!" : `Full mock tests are recommended after completing ${need} subjects`}</b>
          <div class="hud-bar gold"><i style="width:${Math.round(have / need * 100)}%"></i></div>
          <small>${have} of ${need} subjects completed${G.arenaReady ? "" : " · full mock tests are open to everyone, but they help most after the subject-wise tests"}</small></div>
      </div>`;
    document.getElementById("quest-arena").innerHTML = G.mocks.map((l, i) => `
      <a class="boss tilt ${l.best ? "played" : ""} ${l.inProgress ? "live" : ""}" href="test.html?id=${encodeURIComponent(l.t.id)}" style="--i:${i}">
        <span class="boss-shield"><span>${l.t.number || i + 1}</span></span>
        <b>${esc(l.t.title)}</b>
        ${Quest.starRow(l.stars)}
        <small>${l.inProgress ? "▶ In progress" : l.best ? `Best ${l.best.score}/${l.t.marks} (${l.best.pct}%)` : `${l.t.questions} Qs · ${l.t.duration / 60} h`}</small>
        <span class="boss-go">${l.inProgress ? "Continue" : l.best ? "Take again" : "Start"} →</span>
      </a>`).join("");
    FX.bindTilt(document.getElementById("tests"));
  }

  // Place stations on a winding path and draw the power line between them.
  function layoutMap() {
    const map = document.getElementById("quest-map");
    if (!map || !questState) return;
    const nodes = [...map.querySelectorAll(".station")];
    const W = map.clientWidth, narrow = W < 640;
    const cols = narrow ? [0.27, 0.73] : [0.14, 0.38, 0.62, 0.86];
    const rowH = narrow ? 190 : 150;
    const pts = nodes.map((n, i) => {
      // snake: left→right on even rows, right→left on odd rows (desktop); zig-zag on phones
      let x;
      if (narrow) x = cols[i % 2];
      else { const row = Math.floor(i / 4), k = i % 4; x = cols[row % 2 ? 3 - k : k]; }
      const y = narrow ? 80 + i * rowH : 90 + Math.floor(i / 4) * 300 + (i % 2) * 36;
      n.style.left = (x * 100) + "%"; n.style.top = y + "px";
      return [x * W, y];
    });
    const H = (pts.length ? Math.max(...pts.map((p) => p[1])) : 0) + (narrow ? 150 : 170);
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
      if (questState.stations[i].cleared) live += `<path d="${d}"/>`;
    }
    svg.innerHTML = `<g class="wire-base">${base}</g><g class="wire-glow">${live}</g><g class="wire-live">${live}</g>`;
  }
  let lmT; window.addEventListener("resize", () => { clearTimeout(lmT); lmT = setTimeout(layoutMap, 120); });

  // Station details pop-up
  document.getElementById("quest-map").addEventListener("click", (e) => {
    const b = e.target.closest(".station"); if (!b || !questState) return;
    const st = questState.stations[+b.dataset.st];
    const notes = Quest.notesFor(st.subject);
    Quest.popup(`
      <div class="qpop-orb tone-${st.tone}"><span>${esc(st.glyph)}</span></div>
      <p class="qpop-kicker">Subject ${st.n} of ${questState.stations.length}</p>
      <h2>${esc(st.subject)}</h2>
      <p class="qpop-sub">${st.cleared ? "✓ Completed — well done! Keep practising to earn 3 stars (80 % or more) in every test." : st.tried ? `Your best score so far is ${st.bestPct}%. Revise the notes and aim for ${Quest.PASS}% or more to complete this subject.` : `Read the notes first, then take the test. Score ${Quest.PASS}% or more to complete this subject.`}</p>
      <ul class="qlevels">${st.levels.map((l) => `
        <li><span class="ql-n">${l.t.number || ""}</span>
          <div><b>${esc(l.t.title)}</b><small>${l.t.questions} questions · ${l.t.marks} marks · ${l.t.duration} min</small></div>
          <div class="ql-r">${Quest.starRow(l.stars)}<small>${l.best ? `Best ${l.best.score}/${l.t.marks}` : "Not attempted yet"}</small></div>
          <a class="btn ${l.best ? "glass" : "primary"} small" href="test.html?id=${encodeURIComponent(l.t.id)}">${l.inProgress ? "Continue" : l.best ? "Take again" : "Start"} →</a></li>`).join("")}
      </ul>
      ${notes.length ? `<p class="qpop-label">📘 Revise before the test</p><div class="qpop-actions">${notes.map((n) => `<a class="btn glass" href="${n.href}">Notes: ${esc(n.title)}</a>`).join("")}</div>` : ""}
      <p class="qpop-tip">💡 Answer the familiar questions first, then come back to the rest. Don't spend too long on one question.</p>`, { cls: "station-pop" });
  });

  // Gentle 3D parallax of the map board
  const stage = document.getElementById("map-stage");
  if (stage && !FX.reduce && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    stage.addEventListener("pointermove", (e) => {
      const r = stage.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      stage.style.setProperty("--rx", (8 - y * 4).toFixed(2) + "deg"); stage.style.setProperty("--ry", (x * 5).toFixed(2) + "deg");
    });
    stage.addEventListener("pointerleave", () => { stage.style.removeProperty("--rx"); stage.style.removeProperty("--ry"); });
  }

  async function renderHistory() {
    history.innerHTML = `<p class="muted">Loading your attempts…</p>`;
    const attempts = await Store.attempts();
    renderQuest(attempts);
    attemptsByTest = {};
    attempts.forEach((a) => {
      const id = resolve(a.testId);
      const s = attemptsByTest[id] || (attemptsByTest[id] = { best: a.score, count: 0 });
      s.best = Math.max(s.best, a.score); s.count++;
    });
    renderTests();
    if (!attempts.length) {
      history.innerHTML = `<div class="empty"><p>You haven't taken a test yet.</p><a class="btn primary" href="#tests">Take your first mock</a></div>`;
      return;
    }
    const avgAcc = Math.round(attempts.reduce((t, a) => t + (a.accuracy || 0), 0) / attempts.length);
    const totalTime = attempts.reduce((t, a) => t + (a.timeTaken || 0), 0);
    history.innerHTML = `
      <ul class="my-stats">
        <li><b>${attempts.length}</b><span>Tests taken</span></li>
        <li><b>${Object.keys(attemptsByTest).length}</b><span>Different tests</span></li>
        <li><b>${avgAcc}%</b><span>Average accuracy</span></li>
        <li><b>${fmtTime(totalTime / 1000)}</b><span>Practice time</span></li>
      </ul>
      <div class="table-wrap"><table class="table">
        <thead><tr><th>Test</th><th class="num">Score</th><th class="num">Accuracy</th><th>Date</th><th></th></tr></thead>
        <tbody>
          ${attempts.map((a) => `
            <tr>
              <td>${esc((byId[resolve(a.testId)] || a).title)}</td>
              <td class="num"><b>${esc(a.score)}</b> / ${esc(a.maxScore)}</td>
              <td class="num">${esc(a.accuracy)}%</td>
              <td class="nowrap">${new Date(a.at).toLocaleDateString()}</td>
              <td class="nowrap"><a href="test.html?id=${encodeURIComponent(resolve(a.testId))}&attempt=${encodeURIComponent(a.at)}">Result &amp; solutions →</a></td>
            </tr>`).join("")}
        </tbody>
      </table></div>`;
  }

  function setFilter(exam) {
    filter = exam;
    document.querySelectorAll("#filters .chip").forEach((c) => c.classList.toggle("active", c.dataset.exam === exam));
    renderTests();
  }

  function showUser(u) {
    if (!u) return;
    const name = Auth.displayName(u);
    document.getElementById("user-name").textContent = name;
    document.getElementById("user-avatar").textContent = name.trim().charAt(0).toUpperCase() || "S";
    document.getElementById("user-chip").classList.remove("hidden");
    document.getElementById("nav-cta").classList.add("hidden");
    document.getElementById("history-note").textContent = "Saved to your account. Sign in on any device to see them.";
    document.getElementById("btn-logout").addEventListener("click", () => Auth.signOut());
  }

  document.getElementById("filters").addEventListener("click", (e) => {
    const b = e.target.closest("[data-exam]");
    if (b) setFilter(b.dataset.exam);
  });
  document.querySelectorAll("[data-go]").forEach((b) => b.addEventListener("click", () => {
    setFilter(b.dataset.go);
    document.getElementById("tests").scrollIntoView({ behavior: "smooth" });
  }));

  const nav = document.getElementById("nav");
  const onScroll = () => nav.classList.toggle("scrolled", window.scrollY > 20);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Students must sign in first (when login is set up); then show their tests and history.
  Auth.requireLogin().then(async (u) => {
    showUser(u);
    renderTests();
    renderQuest(null);
    FX.bindTilt(document);
    FX.reveal();
    FX.countUp(document.querySelectorAll("#hero-stats [data-count]"));
    await Store.sync();
    renderHistory();
  });
})();
