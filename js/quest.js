// "Power Grid Quest": game-style roadmap logic shared by the home page and the test result page.
// Reads the test list (window.TEST_INDEX) and the student's attempts (from Store); it never changes
// saved history. Subjects become "stations" (World 1), full mocks the "Arena" (World 2).
window.Quest = (function () {
  const PASS = 60;              // % needed to energise (clear) a station
  const STAR = [40, 60, 80];    // % for 1, 2, 3 stars
  const ARENA_AFTER = 6;        // stations recommended before the full mocks

  // Recommended order of the subject stations. Subjects not listed are added at the end automatically.
  const ORDER = [
    "Electrical Circuits", "Electric and Magnetic Fields", "Measurements and Instrumentation",
    "Electrical Machines", "Power Systems", "Control Systems", "Analog and Digital Electronics",
    "Power Electronics and Drives", "Digital Processors and Communication",
    "Renewable Energy Sources and Storage Devices"
  ];
  const LOOK = {
    "Electrical Circuits": { glyph: "Ω", tone: "r", short: "Circuits", notes: ["circuits"] },
    "Electric and Magnetic Fields": { glyph: "∇", tone: "y", short: "EM Fields", notes: ["em-fields"] },
    "Measurements and Instrumentation": { glyph: "⏚", tone: "b", short: "Measurements", notes: ["measurements"] },
    "Electrical Machines": { glyph: "⚙", tone: "t", short: "Machines", notes: ["machines"] },
    "Power Systems": { glyph: "kV", tone: "r", short: "Power Systems", notes: ["power-systems"] },
    "Control Systems": { glyph: "G(s)", tone: "y", short: "Control", notes: ["control-systems"] },
    "Analog and Digital Electronics": { glyph: "▷|", tone: "b", short: "Electronics", notes: ["analog-electronics", "digital-electronics"] },
    "Power Electronics and Drives": { glyph: "SCR", tone: "t", short: "Power Electronics", notes: ["power-electronics"] },
    "Digital Processors and Communication": { glyph: "μP", tone: "r", short: "Processors & Comm", notes: ["processors", "communication"] },
    "Renewable Energy Sources and Storage Devices": { glyph: "☀", tone: "y", short: "Renewables", notes: ["renewable-energy"] }
  };
  const RANKS = [
    [0, "Trainee", "🔌"], [150, "Apprentice Lineman", "🪛"], [500, "Junior Engineer", "⚡"],
    [1200, "Assistant Engineer", "🏅"], [2500, "Executive Engineer", "🏆"], [4000, "Chief Engineer", "👑"]
  ];

  const resolve = (id) => (window.resolveTestId ? window.resolveTestId(id) : id);
  const tests = () => window.TEST_INDEX || [];
  const pctOf = (score, t) => (t && t.marks ? Math.max(0, Math.round((score / t.marks) * 100)) : 0);
  const stars = (pct) => (pct == null ? 0 : STAR.filter((s) => pct >= s).length);
  const look = (subject) => LOOK[subject] || { glyph: "⚡", tone: "t", short: subject, notes: [] };
  const notesFor = (subject) => {
    const idx = window.NOTES_INDEX || [];
    return look(subject).notes.map((slug) => {
      const n = idx.find((x) => x.slug === slug);
      return { slug, title: n ? n.subject : slug, href: `notebook.html?s=${encodeURIComponent(slug)}` };
    });
  };

  // Build the whole game state from the test list + attempts (+ unfinished tests).
  function build(attempts) {
    const all = tests();
    const byId = {}; all.forEach((t) => { byId[t.id] = t; });
    const best = {}, last = {};
    (attempts || []).forEach((a) => {
      const id = resolve(a.testId), t = byId[id];
      if (!t) return;
      const p = pctOf(a.score, t);
      const b = best[id] || (best[id] = { score: a.score, pct: p, count: 0 });
      if (a.score > b.score) { b.score = a.score; b.pct = p; }
      b.count++;
      if (!last[id] || a.at > last[id].at) last[id] = { at: a.at, pct: p };
    });
    const prog = (id) => (window.Store && Store.progress ? Store.progress(id) : null);
    const level = (t) => ({
      t, best: best[t.id] || null, stars: stars(best[t.id] ? best[t.id].pct : null),
      inProgress: !!prog(t.id)
    });

    const subjects = [...new Set(all.filter((t) => t.category !== "full").map((t) => t.subject))];
    subjects.sort((a, b) => (ORDER.indexOf(a) + 1 || 99) - (ORDER.indexOf(b) + 1 || 99));
    const stations = subjects.map((s, i) => {
      const levels = all.filter((t) => t.category !== "full" && t.subject === s)
        .sort((a, b) => (a.number || 0) - (b.number || 0)).map(level);
      const top = Math.max(-1, ...levels.map((l) => (l.best ? l.best.pct : -1)));
      const tried = levels.some((l) => l.best);
      return {
        subject: s, n: i + 1, ...look(s), levels,
        bestPct: tried ? top : null, cleared: top >= PASS, tried,
        inProgress: levels.some((l) => l.inProgress),
        stars: levels.reduce((x, l) => x + l.stars, 0), maxStars: levels.length * 3
      };
    });
    const mocks = all.filter((t) => t.category === "full").sort((a, b) => (a.number || 0) - (b.number || 0)).map(level);
    const cleared = stations.filter((s) => s.cleared).length;
    const xp = Object.keys(best).reduce((x, id) => x + Math.round(best[id].score), 0) + cleared * 50;
    let r = 0; RANKS.forEach((k, i) => { if (xp >= k[0]) r = i; });
    const rank = { name: RANKS[r][1], icon: RANKS[r][2], level: r + 1, xp,
      next: RANKS[r + 1] ? RANKS[r + 1][0] : null, from: RANKS[r][0], nextName: RANKS[r + 1] ? RANKS[r + 1][1] : null };
    const allLevels = stations.flatMap((s) => s.levels).concat(mocks);
    return {
      stations, mocks, cleared, rank, byId, last,
      arenaReady: cleared >= Math.min(ARENA_AFTER, stations.length),
      arenaNeed: Math.min(ARENA_AFTER, stations.length),
      stars: allLevels.reduce((x, l) => x + l.stars, 0), maxStars: allLevels.length * 3,
      latest: (attempts || []).slice().sort((x, y) => y.at - x.at).find((a) => byId[resolve(a.testId)])
    };
  }

  // What should the student do next? Returns { kind, title, text, actions:[{label, href, primary}] }.
  function recommend(G) {
    const href = (t) => `test.html?id=${encodeURIComponent(t.id)}`;
    const stationOf = (t) => G.stations.find((s) => s.subject === t.subject);
    const firstOpen = (skip) => G.stations.find((s) => !s.cleared && s !== skip);
    const untaken = (st) => st.levels.find((l) => !l.best);
    const resume = G.stations.flatMap((s) => s.levels).concat(G.mocks).find((l) => l.inProgress);
    if (resume) return { kind: "resume", title: `Resume: ${resume.t.title}`,
      text: "You left this mission half-way. Your answers and time are saved — jump back in.",
      actions: [{ label: "Resume mission", href: href(resume.t), primary: true }] };

    const arena = () => {
      const m = G.mocks.find((l) => !l.best) || G.mocks.slice().sort((a, b) => a.best.pct - b.best.pct)[0];
      return m ? { kind: "arena", title: `Boss level: ${m.t.title}`,
        text: `You have energised ${G.cleared} of ${G.stations.length} stations. Time for the full 3-hour exam experience in the Full Mock Arena!`,
        actions: [{ label: `Enter ${m.t.title}`, href: href(m.t), primary: true }] } : null;
    };
    const go = (st, why) => {
      const l = untaken(st) || st.levels[0];
      return { kind: "next", title: `Next station: Level ${st.n} · ${st.short}`, text: why,
        actions: [{ label: `Start ${l.t.title}`, href: href(l.t), primary: true },
          ...notesFor(st.subject).slice(0, 1).map((n) => ({ label: "Read the notes first", href: n.href }))] };
    };

    const a = G.latest;
    if (!a) {
      const st = G.stations[0];
      return st ? go(st, "Every journey starts with one station. Begin with Level 1, or pick any subject you are ready for — the map is yours.") : arena();
    }
    const t = G.byId[resolve(a.testId)], p = pctOf(a.score, t);
    if (t.category !== "full") {
      const st = stationOf(t);
      if (p < PASS) {
        const other = untaken(st);
        return { kind: "retry", title: `Recharge ${st.short} (Level ${st.n})`,
          text: `Your last score was ${p}%. Revise the ${st.short} notes, fix the questions you missed, then ${other ? "try the next test of the same subject" : "take the test again"} — ${PASS}% energises this station.`,
          actions: [{ label: other ? `Start ${other.t.title}` : `Retake ${t.title}`, href: href(other ? other.t : t), primary: true },
            ...notesFor(st.subject).map((n) => ({ label: `Revise: ${n.title}`, href: n.href }))] };
      }
      const nx = firstOpen(st);
      if (nx) return go(nx, `${st.short} is energised with ${p}%! ⚡ Carry the power forward to the next station.`);
      return arena() || go(st, "All stations are energised!");
    }
    // Last attempt was a full mock
    const weak = G.stations.filter((s) => s.tried).sort((x, y) => x.bestPct - y.bestPct)[0];
    const open = firstOpen();
    if (p < PASS && (open || weak)) return go(open || weak, `Full mock score: ${p}%. Strengthen a weak station before your next full mock.`);
    return arena() || go(G.stations[0], "Keep practising!");
  }

  // ---------- 3D pop-up ----------
  function popup(html, opts = {}) {
    close();
    const w = document.createElement("div");
    w.className = "qpop-wrap";
    w.innerHTML = `<div class="qpop ${opts.cls || ""}" role="dialog" aria-modal="true">
      <button class="qpop-x" type="button" aria-label="Close">✕</button>${html}</div>`;
    document.body.appendChild(w);
    requestAnimationFrame(() => w.classList.add("open"));
    w.addEventListener("click", (e) => { if (e.target === w || e.target.closest(".qpop-x")) close(); });
    document.addEventListener("keydown", onKey);
    const first = w.querySelector(".qpop a, .qpop button:not(.qpop-x)"); if (first) first.focus({ preventScroll: true });
    return w;
  }
  function onKey(e) { if (e.key === "Escape") close(); }
  function close() {
    document.removeEventListener("keydown", onKey);
    document.querySelectorAll(".qpop-wrap").forEach((w) => { w.classList.remove("open"); setTimeout(() => w.remove(), 250); });
  }
  const starRow = (n, max = 3) => `<span class="qstars" aria-label="${n} of ${max} stars">${Array.from({ length: max }, (_, i) => `<i class="${i < n ? "on" : ""}" style="--i:${i}">★</i>`).join("")}</span>`;
  const btns = (actions) => actions.map((x) => `<a class="btn ${x.primary ? "primary" : "glass"}" href="${x.href}">${esc(x.label)}</a>`).join("");

  // Shown on the result page right after a test is submitted.
  async function afterTest(testId, pct) {
    if (!window.TEST_INDEX || !window.Store) return;
    let attempts = [];
    try { attempts = await Store.attempts(); } catch (e) {}
    const G = build(attempts);
    const t = G.byId[resolve(testId)];
    if (!t) return;
    const s = stars(pct), rec = recommend(G);
    const st = t.category === "full" ? null : G.stations.find((x) => x.subject === t.subject);
    const head = pct >= PASS ? (t.category === "full" ? "Arena battle won!" : "Station energised!") : "Mission complete — recharge needed";
    const lk = st ? st : { glyph: "★", tone: "y" };
    popup(`
      <div class="qpop-orb tone-${lk.tone}"><span>${esc(lk.glyph)}</span></div>
      <p class="qpop-kicker">${st ? `World 1 · Level ${st.n} · ${esc(st.short)}` : "World 2 · Full Mock Arena"}</p>
      <h2>${head}</h2>
      ${starRow(s)}
      <p class="qpop-score"><b>${pct}%</b> in ${esc(t.title)} · <span>${G.rank.icon} ${esc(G.rank.name)} · ${G.rank.xp} XP</span></p>
      <div class="qpop-next">
        <p class="qpop-label">${rec.kind === "retry" ? "🔁 Recommended" : rec.kind === "arena" ? "🏟️ Next" : "🗺️ Next mission"}</p>
        <h3>${esc(rec.title)}</h3><p>${esc(rec.text)}</p>
        <div class="qpop-actions">${btns(rec.actions)}<a class="btn glass" href="index.html#tests">Open the map</a></div>
      </div>
      <button class="link qpop-later" type="button">Review my result first</button>`, { cls: pct >= PASS ? "win" : "retry" });
    document.querySelector(".qpop-later").onclick = close;
  }

  return { build, recommend, popup, close, starRow, btns, notesFor, afterTest, pctOf, stars, PASS, STAR };
})();
