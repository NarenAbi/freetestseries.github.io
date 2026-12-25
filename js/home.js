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
  const notesList = (window.NOTES_INDEX || []).filter((n) => n.status === "ready" && n.book && n.group !== "gs");
  const chapTests = tests.filter((t) => t.category === "chapter");
  const subjTests = tests.filter((t) => t.category !== "full" && t.category !== "combined" && t.category !== "chapter"), fullTests = tests.filter((t) => t.category === "full"),
    comboTests = tests.filter((t) => t.category === "combined");
  document.getElementById("hero-stats").innerHTML = [
    [tests.length, "Practice tests"], [qCount, "Questions"], [notesList.length, "Notebooks"], ["₹0", "Forever"]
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
    ["types", "Real exam pattern", "Five options including (E) Answer not known, 1½ marks each, no negative marking."],
    ["chart", "Instant analysis", "Score, accuracy and a subject-wise breakdown of every attempt."],
    ["book", "Worked solutions", "A clear explanation for every question, filterable by wrong or skipped."],
    ["phone", "Your history, anywhere", "Sign in on any phone or computer to see every past attempt and its solutions."]
  ];
  const fTones = ["r", "t", "y", "b", "t", "r"];
  document.getElementById("feature-list").innerHTML = features.map(([ic, t, d], i) => `
    <div class="feature sim-feat tilt reveal tone-${fTones[i]}" style="--d:${i * 70}ms">
      <span class="f-icon"><svg viewBox="0 0 24 24" aria-hidden="true">${ICON[ic]}</svg></span>
      <div><h3>${t}</h3><p>${d}</p></div>
    </div>`).join("");
  // Live exam-screen demo: ticking timer, palette filling in, an option being chosen
  const simPal = document.getElementById("sim-pal");
  if (simPal) {
    const st = ["ans", "ans", "not", "ans", "rev", "ans", "ans", "not", "ans", "ans", "rev", "cur"];
    simPal.innerHTML = Array.from({ length: 30 }, (_, k) => `<i class="${st[k] || ""}">${k + 1}</i>`).join("");
    let left = 3 * 3600 - 1, step = 0; const tEl = document.getElementById("sim-timer"), opts = document.querySelectorAll("#sim-opts li"), cells = simPal.querySelectorAll("i");
    const pad = (n) => String(n).padStart(2, "0");
    if (!FX.reduce) setInterval(() => {
      left = left > 0 ? left - 1 : 3 * 3600 - 1;
      tEl.textContent = `${pad(Math.floor(left / 3600))}:${pad(Math.floor(left / 60) % 60)}:${pad(left % 60)}`;
      step++;
      if (step % 3 === 0) { opts.forEach((o) => o.classList.remove("pick")); opts[2].classList.toggle("pick", step % 6 === 0); }
      if (step % 2 === 0) { const c = cells[12 + (step / 2) % 18]; c.className = ["ans", "ans", "rev", "not"][(step / 2) % 4]; }
    }, 1000);
  }


  // Exam names flip in the hero headline
  const flip = document.getElementById("flipper");
  if (flip && !FX.reduce) {
    const words = flip.querySelectorAll("span"); let k = 0;
    setInterval(() => { words[k].classList.remove("on"); words[k].classList.add("out"); const old = words[k];
      setTimeout(() => old.classList.remove("out"), 700); k = (k + 1) % words.length; words[k].classList.add("on"); }, 2600);
  }
  // Test-series ladder: chapter → subject → combined → full mock
  const ladder = document.getElementById("ladder");
  if (ladder) ladder.innerHTML = [
    ["📖", "Chapter-wise tests", "Master one chapter at a time, topic by topic.", chapTests.length, "#chapter-tests"],
    ["🧩", "Subject-wise tests", "Complete one full subject and strengthen weak areas.", subjTests.length, "#subject-tests"],
    ["🔗", "Combined subject tests", "Two or more related subjects together in one test.", comboTests.length, "#combined-tests"],
    ["🏆", "Full mock tests", "The complete paper with the real time limit.", fullTests.length, "#full-mocks"]
  ].map(([ico, h, p, n, href], i) => `
    <li class="lstep tilt" style="--s:${i}">
      ${href ? `<a href="${href}">` : "<div>"}
        <span class="lstep-no">Step ${i + 1}</span><span class="lstep-ico">${ico}</span>
        <b>${h}</b><small>${p}</small>
        <span class="ex-st ${n ? "live" : "soon"}">${n ? `${n} live now` : "Coming soon"}</span>
      ${href ? "</a>" : "</div>"}
    </li>`).join("");

  // "Everything you need" tiles and the exam pattern strip
  const kit = [
    ["📖", "g", "Chapter-wise tests", `${chapTests.length} tests`, "30 questions · 30 minutes. Master one chapter at a time, topic by topic, as per the syllabus.", "#chapter-tests", "Start a chapter test"],
    ["📝", "t", "Subject-wise tests", `${subjTests.length} tests`, "Complete one full subject in a single test and strengthen your weak areas before the big exam.", "#subject-tests", "Start a subject test"],
    ["🔗", "p", "Combined subject tests", `${comboTests.length} tests`, "Related subjects together in one paper. Learn to switch quickly between topics, just like the real exam.", "#combined-tests", "Try a combined test"],
    ["🏆", "y", "Full mock tests", `${fullTests.length} full papers`, "200 questions · 300 marks · 3 hours. Feel the real exam, beat the clock and check your overall preparation.", "#full-mocks", "Take a full mock"],
    ["📚", "b", "Revision notebooks", `${notesList.length} notebooks`, "Handwritten-style short notes with every formula, graph and exam tip, for every subject. Read on any device.", "notes.html", "Open the notes"],
    ["💡", "r", "Solutions & analysis", "Every question", "Instant score, accuracy and subject-wise analysis, with a clear step-by-step solution for every question.", "#how", "See how it works"],
    ["🌅", "t", "General Studies daily tests", "40 days", "30 questions a day in the TNPSC exam pattern — aptitude, reasoning and one GS topic — then 4 full mock tests of 100 questions, all with friendly solutions that teach.", "gs.html", "Start today's GS test"]
  ];
  document.getElementById("kit-grid").innerHTML = kit.map(([ic, tone, t, n, d, href, cta], i) => `
    <a class="kit-card tilt reveal tone-${tone}${href === "gs.html" ? " kit-wide" : ""}" href="${href}" style="--d:${i * 90}ms">
      <span class="kit-ico"><span>${ic}</span></span>
      <b class="kit-n">${n}</b>
      <h3>${t}</h3><p>${d}</p>
      <span class="kit-go">${cta} →</span>
    </a>`).join("");
  document.getElementById("pattern").innerHTML = `
    <span class="pt-label">TNPSC / TNEB AE exam pattern</span>
    ${[["200", "questions"], ["300", "marks"], ["1½", "marks each"], ["3 h", "duration"], ["0", "negative marks"]].map(([b, l]) => `<span class="pt-item"><b>${b}</b><small>${l}</small></span>`).join("")}`;
  const ntFacts = document.getElementById("nt-facts");
  if (ntFacts) ntFacts.innerHTML = [[notesList.length, "notebooks"], ["Every", "formula & graph"], ["Free", "to read"]].map(([b, l]) => `<li><b>${b}</b><span>${l}</span></li>`).join("");

  // 3D syllabus wheel: every subject, with its notebook and its test
  (function syllabus() {
    const ring = document.getElementById("syl-ring"), stage = document.getElementById("syl-stage");
    if (!ring || !window.Quest) return;
    const subs = Quest.build([]).stations;
    const n = subs.length; if (!n) return;
    ring.innerHTML = subs.map((st, i) => {
      const nb = Quest.notesFor(st.subject), t = st.levels[0];
      return `<div class="syl-card tone-${st.tone}" style="--k:${i}">
        <span class="syl-sphere"><span>${esc(st.glyph)}</span></span>
        <small>Subject ${st.n}</small><b>${esc(st.subject)}</b>
        <span class="syl-meta">${(() => { const c = chapTests.filter((x) => x.subject === st.subject).length; return (c ? `${c} chapter tests<br>` : "") + `${st.levels.length} subject test${st.levels.length > 1 ? "s" : ""}`; })()}${nb.length ? `<br>${nb.length} notebook${nb.length > 1 ? "s" : ""}` : ""}</span>
        <span class="syl-acts">${nb.length ? `<a class="syl-a" href="${nb[0].href}">Notes</a>` : ""}${t ? `<a class="syl-a test" href="test.html?id=${encodeURIComponent(t.t.id)}">Test</a>` : ""}</span>
      </div>`;
    }).join("");
    const step = 360 / n;
    let rot = 0, target = null, paused = false, drag = null;
    const radius = () => { const w = ring.firstElementChild.offsetWidth; return Math.round((w / 2) / Math.tan(Math.PI / n) + 26); };
    let R = radius();
    const cards = [...ring.children];
    const front = () => ((Math.round(-rot / step) % n) + n) % n;
    const draw = () => {
      ring.style.transform = `translateZ(${-R}px) rotateY(${rot}deg)`;
      cards.forEach((c, i) => {
        c.style.transform = `rotateY(${i * step}deg) translateZ(${R}px)`;
        const d = Math.abs((((i * step + rot) % 360) + 540) % 360 - 180);   // 0 = facing the student
        c.classList.toggle("front", d < step / 2);
        c.style.opacity = d > 100 ? 0.25 : 1;
      });
      const f = subs[front()]; document.getElementById("syl-name").textContent = f ? f.subject : "";
    };
    const tick = () => {
      if (target != null) { rot += (target - rot) * 0.12; if (Math.abs(target - rot) < 0.05) { rot = target; target = null; } }
      else if (!paused && !drag && !FX.reduce) rot -= 0.06;
      draw(); requestAnimationFrame(tick);
    };
    const go = (dir) => { target = Math.round((target != null ? target : rot) / step) * step + dir * step; };
    document.getElementById("syl-prev").onclick = () => go(1);
    document.getElementById("syl-next").onclick = () => go(-1);
    stage.addEventListener("pointerenter", () => { paused = true; });
    stage.addEventListener("pointerleave", () => { paused = false; });
    stage.addEventListener("pointerdown", (e) => { if (e.target.closest("a")) return; drag = { x: e.clientX, r: rot }; target = null; stage.setPointerCapture(e.pointerId); });
    stage.addEventListener("pointermove", (e) => { if (drag) rot = drag.r + (e.clientX - drag.x) * 0.35; });
    const end = () => { if (drag) { drag = null; target = Math.round(rot / step) * step; } };
    stage.addEventListener("pointerup", end); stage.addEventListener("pointercancel", end);
    window.addEventListener("resize", () => { R = radius(); });
    draw(); requestAnimationFrame(tick);
  })();

  let attemptsByTest = {};

  function renderTests() {
    const shown = tests.filter((t) => filter === "all" || t.exam === filter);
    fullList.innerHTML = cards(shown.filter((t) => t.category === "full")) || `<p class="muted">No full mock tests yet.</p>`;
    const comboList = document.getElementById("combo-list");
    if (comboList) { comboList.innerHTML = cards(shown.filter((t) => t.category === "combined")) || `<p class="muted">No combined tests yet.</p>`; FX.bindTilt(comboList); }
    const chapList = document.getElementById("chapter-list");
    if (chapList) { chapList.innerHTML = cards(shown.filter((t) => t.category === "chapter")) || `<p class="muted">No chapter tests yet.</p>`; FX.bindTilt(chapList); }
    list.innerHTML = cards(shown.filter((t) => t.category !== "full" && t.category !== "combined" && t.category !== "chapter")) || `<p class="muted">No subject tests yet.</p>`;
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
            <span class="exam-tag ${gate ? "gate" : "tnpsc"}">${esc(t.category === "full" ? "Full mock" : t.category === "combined" ? "Combined test" : t.category === "chapter" ? `Chapter test · ${t.subject}` : (t.subject || t.exam))}</span>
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
    document.getElementById("quest-arena").innerHTML = G.mocks.map((l, i) => {
      const no = String(l.t.number || i + 1).padStart(2, "0");
      const stamp = l.inProgress ? ["live", "In progress"] : l.best ? [l.best.pct >= Quest.PASS ? "pass" : "try", `Best ${l.best.pct}%`] : ["ready", "Ready"];
      const pct = l.best ? l.best.pct : 0, C = 2 * Math.PI * 54;
      return `
      <a class="fm tilt ${l.best ? "played" : ""} ${l.inProgress ? "live" : ""}" href="test.html?id=${encodeURIComponent(l.t.id)}" style="--i:${i}">
        <span class="fm-top"><small>Full Mock Test</small><span class="tk-stamp ${stamp[0]}">${stamp[1]}</span></span>
        <span class="fm-medal" aria-hidden="true">
          <span class="fm-orbit"><i></i></span>
          <svg class="fm-ring" viewBox="0 0 120 120"><circle cx="60" cy="60" r="54" class="bg"/>${pct ? `<circle cx="60" cy="60" r="54" class="fg" stroke-dasharray="${(C * pct / 100).toFixed(1)} ${C.toFixed(1)}"/>` : ""}</svg>
          <span class="fm-core"><small>Test</small><b>${no}</b></span>
        </span>
        <span class="fm-sub">${l.best ? `Your best: <b>${l.best.pct}%</b>` : "All subjects · real exam pattern"}</span>
        <span class="fm-stats"><span><b>${l.t.questions}</b>questions</span><span><b>${l.t.marks}</b>marks</span><span><b>${l.t.duration / 60} h</b>time</span></span>
        ${Quest.starRow(l.stars)}
        <span class="fm-go">${l.inProgress ? "Continue the test" : l.best ? "Take it again" : "Start the full test"} →</span>
      </a>`;
    }).join("");
    // Step 1: chapter-wise tests — one track of 3D chapter milestones per subject
    const chapEl = document.getElementById("quest-chapters");
    if (chapEl) {
      const nb = (s) => Quest.notesFor(s)[0];
      chapEl.innerHTML = (G.chapters || []).map((tr, k) => {
        const n = nb(tr.subject), pct = tr.levels.length ? Math.round(tr.done / tr.levels.length * 100) : 0;
        return `
        <div class="ch-track tone-${tr.tone}" style="--i:${k}">
          <div class="ch-head">
            <span class="cb-orb tone-${tr.tone} ${tr.done === tr.levels.length ? "done" : ""}"><span>${esc(tr.glyph)}</span></span>
            <div class="ch-title"><small>${tr.levels.length} chapters · 30 questions each</small><b>${esc(tr.subject)}</b>
              <span class="ch-prog"><i style="width:${pct}%"></i></span>
              <small>${tr.done} of ${tr.levels.length} chapters completed · ★ ${tr.stars} / ${tr.maxStars}</small></div>
            ${n ? `<a class="ch-notes" href="${n.href}">📘 Read the notes</a>` : ""}
          </div>
          <ol class="ch-path">
            ${tr.levels.map((l, j) => {
              const state = l.inProgress ? "live" : l.best ? (l.best.pct >= Quest.PASS ? "done" : "retry") : "fresh";
              const no = l.t.chapter || j + 1;
              return `
            <li class="ch-step ${state} ${tr.next === l ? "next" : ""}" style="--j:${j}">
              <a class="tilt" href="test.html?id=${encodeURIComponent(l.t.id)}">
                <span class="ch-coin"><span class="ch-face"><small>Chapter</small><b>${no}</b></span>
                  ${state === "done" ? `<span class="st-badge ok">✓</span>` : state === "retry" ? `<span class="st-badge re">↻</span>` : state === "live" ? `<span class="st-badge live">▶</span>` : ""}</span>
                <span class="ch-name">${esc(l.t.chapterTitle || l.t.title)}</span>
                <span class="ch-meta">${l.t.questions} Qs · ${l.t.marks} marks · ${l.t.duration} min</span>
                ${Quest.starRow(l.stars)}
                <span class="ch-best">${l.inProgress ? "In progress" : l.best ? `Best ${l.best.pct}%` : "New"}</span>
                <span class="ch-go">${l.inProgress ? "Continue" : l.best ? (l.best.pct >= Quest.PASS ? "Take again" : "Try again") : "Start"} →</span>
              </a>
            </li>`;
            }).join("")}
          </ol>
        </div>`;
      }).join("") + `<p class="ch-soon">✨ Every subject now has its chapter-wise tests. More chapter tests will keep getting added — finish a subject\'s chapters, then take its subject-wise test in Step 2.</p>`;
    }
    const comboEl = document.getElementById("quest-combos");
    if (comboEl) comboEl.innerHTML = (G.combos || []).map((l, i) => {
      const subs = (l.t.subjects || []).map((s) => ({ s, k: Quest.look(s), st: G.stations.find((x) => x.subject === s) }));
      const stamp = l.inProgress ? ["live", "In progress"] : l.best ? [l.best.pct >= Quest.PASS ? "pass" : "try", `Best ${l.best.pct}%`] : ["ready", "New"];
      return `
      <a class="combo tilt ${l.best ? "played" : ""} ${l.inProgress ? "live" : ""}" href="test.html?id=${encodeURIComponent(l.t.id)}" style="--i:${i}">
        <span class="cb-top"><small>Combined test</small><b>${String(l.t.number || i + 1).padStart(2, "0")}</b><span class="tk-stamp ${stamp[0]}">${stamp[1]}</span></span>
        <span class="cb-chain" aria-hidden="true">
          ${subs.map((x, j) => `${j ? '<i class="cb-link"><em></em></i>' : ""}<span class="cb-orb tone-${x.k.tone} ${x.st && x.st.cleared ? "done" : ""}"><span>${esc(x.k.glyph)}</span></span>`).join("")}
        </span>
        <span class="cb-names" style="--n:${subs.length}">${subs.map((x) => `<span>${esc(x.k.short)}${x.st && x.st.cleared ? " ✓" : ""}</span>`).join("")}</span>
        <span class="tk-rows"><span><b>${l.t.questions}</b>questions</span><span><b>${l.t.marks}</b>marks</span><span><b>${l.t.duration / 60} h</b>time</span></span>
        ${Quest.starRow(l.stars)}
        <span class="tk-bar"><i style="width:${l.best ? l.best.pct : 0}%"></i></span>
        <span class="cb-go">${l.inProgress ? "Continue" : l.best ? "Take again" : "Start the combined test"} →</span>
      </a>`;
    }).join("") || `<p class="muted">Combined tests are coming soon.</p>`;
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
      history.innerHTML = `<div class="cheer empty-cheer"><span aria-hidden="true">🚀</span><p>Your journey starts with one test. Pick any subject you feel ready for — your scores and progress will appear right here.</p><a class="cta-3d" href="#subject-tests"><span class="cta-face">Take your first test</span><span class="cta-arrow" aria-hidden="true">→</span></a></div>`;
      return;
    }
    const avgAcc = Math.round(attempts.reduce((t, a) => t + (a.accuracy || 0), 0) / attempts.length);
    const totalTime = attempts.reduce((t, a) => t + (a.timeTaken || 0), 0);
    const pctOf = (a) => (a.maxScore ? Math.max(0, Math.round((a.score / a.maxScore) * 100)) : 0);
    const sorted = attempts.slice().sort((x, y) => y.at - x.at);
    const last = sorted[0], prev = sorted.find((a, k) => k > 0 && resolve(a.testId) === resolve(last.testId)) || sorted[1];
    const lp = pctOf(last), pp = prev ? pctOf(prev) : null;
    const cheer = pp == null ? "Great start! Every test you take shows you exactly what to revise next."
      : lp > pp ? `You improved from ${pp}% to ${lp}% — your hard work is paying off. Keep going!`
      : lp === pp ? `Steady at ${lp}%. Revise the questions you missed and push for the next level!`
      : `Your last score was ${lp}%. Every expert has off days — read the solutions, revise the notes and try again.`;
    const bestP = Math.max(...attempts.map(pctOf));
    history.innerHTML = `
      <div class="hud my-hud">
        <div class="hud-tile tilt"><span class="hud-ico">📝</span><div><small>Tests taken</small><b>${attempts.length}</b><small>${Object.keys(attemptsByTest).length} different tests</small></div></div>
        <div class="hud-tile tilt"><span class="hud-ico star">🎯</span><div><small>Average accuracy</small><b>${avgAcc}%</b><div class="hud-bar gold"><i style="width:${avgAcc}%"></i></div></div></div>
        <div class="hud-tile tilt"><span class="hud-ico">🏅</span><div><small>Best score</small><b>${bestP}%</b><div class="hud-bar teal"><i style="width:${bestP}%"></i></div></div></div>
        <div class="hud-tile tilt"><span class="hud-ico fire">⏱</span><div><small>Practice time</small><b>${fmtTime(totalTime / 1000)}</b><small>time well spent</small></div></div>
      </div>
      <div class="cheer"><span aria-hidden="true">🌟</span><p>${esc(cheer)}</p></div>
      <ul class="att-list">
        ${sorted.map((a, k) => {
          const t = byId[resolve(a.testId)], p = pctOf(a), cls = p >= 60 ? "good" : p >= 40 ? "mid" : "low";
          return `
          <li class="att ${cls}" style="--i:${Math.min(k, 12)}">
            <span class="att-meter mini-meter" style="--mt:${p >= 60 ? "#19d3b7" : p >= 40 ? "#ffb020" : "#ff5a6e"}">${meterSvg(p)}<b>${p}%</b></span>
            <div class="att-main"><b>${esc((t || a).title)}</b>
              <small>${t && t.category === "full" ? "Full mock test" : t && t.category === "combined" ? "Combined subject test" : t && t.category === "chapter" ? "Chapter-wise test" : /^tnpsc-gs-day/.test(a.testId) ? "General Studies daily test" : /^tnpsc-gs-mock/.test(a.testId) ? "General Studies full mock test" : "Subject-wise test"} · ${new Date(a.at).toLocaleDateString(undefined, { day: "numeric", month: "short", year: "numeric" })}</small>
              <span class="att-chips"><span>Score <b>${esc(a.score)}</b> / ${esc(a.maxScore)}</span><span>Accuracy <b>${esc(a.accuracy)}%</b></span>${a.timeTaken ? `<span>Time <b>${fmtTime(a.timeTaken / 1000)}</b></span>` : ""}</span></div>
            <a class="btn glass small" href="test.html?id=${encodeURIComponent(resolve(a.testId))}&attempt=${encodeURIComponent(a.at)}">Result &amp; solutions →</a>
          </li>`;
        }).join("")}
      </ul>`;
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

// ---------- General Studies 3D ring (40 day-tiles on a turning cylinder) ----------
(function gsRing() {
  const el = document.getElementById("gsp-ring");
  if (!el) return;
  const SEQ = "ETPHETGPSETHPETEPTGEHSTPETEPHTEPGSTEHPTE";
  const TONE = { E: "t", T: "y", P: "b", H: "r", G: "g", S: "p" };
  const ICON = { E: "📈", T: "🛕", P: "⚖️", H: "🏛️", G: "🌏", S: "🔬" };
  el.innerHTML = SEQ.split("").map((u, i) =>
    `<span class="gsp-tile tone-${TONE[u]}" style="--i:${i}"><b>${i + 1}</b><em>${ICON[u]}</em></span>`).join("");
})();
