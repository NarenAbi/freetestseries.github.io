// Preparation roadmap logic shared by the home page and the test result page.
// Reads the test list (window.TEST_INDEX) and the student's attempts (from Store); it never changes
// saved history. Step 1 = chapter-wise tests, Step 2 = subject-wise tests, Step 3 = combined subject tests, Step 4 = full mock tests.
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
    "Electrical Circuits": { glyph: "Ω", tone: "r", short: "Electrical Circuits", notes: ["circuits"] },
    "Electric and Magnetic Fields": { glyph: "∇", tone: "y", short: "Electromagnetic Fields", notes: ["em-fields"] },
    "Measurements and Instrumentation": { glyph: "⏚", tone: "b", short: "Measurements & Instrumentation", notes: ["measurements"] },
    "Electrical Machines": { glyph: "⚙", tone: "t", short: "Electrical Machines", notes: ["machines"] },
    "Power Systems": { glyph: "kV", tone: "r", short: "Power Systems", notes: ["power-systems"] },
    "Control Systems": { glyph: "G(s)", tone: "y", short: "Control Systems", notes: ["control-systems"] },
    "Analog and Digital Electronics": { glyph: "▷|", tone: "b", short: "Analog & Digital Electronics", notes: ["analog-electronics", "digital-electronics"] },
    "Power Electronics and Drives": { glyph: "SCR", tone: "t", short: "Power Electronics & Drives", notes: ["power-electronics"] },
    "Digital Processors and Communication": { glyph: "μP", tone: "r", short: "Processors & Communication", notes: ["processors", "communication"] },
    "Renewable Energy Sources and Storage Devices": { glyph: "☀", tone: "y", short: "Renewable Energy", notes: ["renewable-energy"] }
  };
  // Preparation stage, decided by the number of subjects completed (60 %+).
  const STAGES = [
    [0, "Getting Started", "🌱"], [1, "Building Strong Basics", "📘"], [3, "Gaining Confidence", "💪"],
    [6, "Almost Exam Ready", "🎯"], [10, "Exam Ready", "🏆"]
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

  // Subject-wise tests that go with a notebook (e.g. "digital-electronics" → Analog and Digital Electronics tests).
  const isSubj = (t) => t.category !== "full" && t.category !== "combined" && t.category !== "chapter";
  const isChap = (t) => t.category === "chapter";
  const testsForNote = (slug) => {
    const subj = Object.keys(LOOK).find((k) => LOOK[k].notes.includes(slug));
    return subj ? tests().filter((t) => isSubj(t) && t.subject === subj).sort((a, b) => (a.number || 0) - (b.number || 0)) : [];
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

    const subjects = [...new Set(all.filter(isSubj).map((t) => t.subject))];
    subjects.sort((a, b) => (ORDER.indexOf(a) + 1 || 99) - (ORDER.indexOf(b) + 1 || 99));
    const stations = subjects.map((s, i) => {
      const levels = all.filter((t) => isSubj(t) && t.subject === s)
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
    // Chapter-wise tests (Level 1), grouped by subject in syllabus order
    const chapSubjects = [...new Set(all.filter(isChap).map((t) => t.subject))]
      .sort((a, b) => (ORDER.indexOf(a) + 1 || 99) - (ORDER.indexOf(b) + 1 || 99));
    const chapters = chapSubjects.map((s) => {
      const levels = all.filter((t) => isChap(t) && t.subject === s)
        .sort((a, b) => (a.chapter || a.number || 0) - (b.chapter || b.number || 0)).map(level);
      return { subject: s, ...look(s), levels,
        done: levels.filter((l) => l.best && l.best.pct >= PASS).length, tried: levels.some((l) => l.best),
        stars: levels.reduce((x, l) => x + l.stars, 0), maxStars: levels.length * 3,
        next: levels.find((l) => !l.best || l.best.pct < PASS) || null };
    });
    const combos = all.filter((t) => t.category === "combined").sort((a, b) => (a.number || 0) - (b.number || 0)).map(level);
    const cleared = stations.filter((s) => s.cleared).length;
    const stg = STAGES.map((k) => [Math.min(k[0], subjects.length), k[1], k[2]]);
    let r = 0; stg.forEach((k, i) => { if (cleared >= k[0] && (i === 0 || k[0] > stg[i - 1][0])) r = i; });
    const nx = stg.slice(r + 1).find((k) => k[0] > cleared);
    const rank = { name: stg[r][1], icon: stg[r][2], done: cleared, from: stg[r][0],
      next: nx ? nx[0] : null, nextName: nx ? nx[1] : null };
    const taken = Object.keys(best).length;
    const avg = taken ? Math.round(Object.keys(best).reduce((x, id) => x + best[id].pct, 0) / taken) : null;
    const allLevels = chapters.flatMap((c) => c.levels).concat(stations.flatMap((s) => s.levels), combos, mocks);
    return {
      stations, chapters, mocks, combos, cleared, rank, byId, last, taken, avg,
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
    const resume = (G.chapters || []).flatMap((c) => c.levels).concat(G.stations.flatMap((s) => s.levels), G.combos || [], G.mocks).find((l) => l.inProgress);
    if (resume) return { kind: "resume", title: `Continue: ${resume.t.title}`,
      text: "You started this test earlier. Your answers and remaining time are saved, so you can continue from where you stopped.",
      actions: [{ label: "Continue the test", href: href(resume.t), primary: true }] };

    const arena = () => {
      const m = G.mocks.find((l) => !l.best) || G.mocks.slice().sort((a, b) => a.best.pct - b.best.pct)[0];
      return m ? { kind: "arena", title: `You are ready for ${m.t.title}`,
        text: `You have completed ${G.cleared} of ${G.stations.length} subjects. Now take a full mock test to experience the real 3-hour exam and check your overall preparation.`,
        actions: [{ label: `Start ${m.t.title}`, href: href(m.t), primary: true }] } : null;
    };
    const go = (st, why) => {
      const l = untaken(st) || st.levels[0];
      return { kind: "next", n: st.n, title: `Next subject: ${st.subject}`, text: why,
        actions: [{ label: `Start ${l.t.title}`, href: href(l.t), primary: true },
          ...notesFor(st.subject).slice(0, 1).map((n) => ({ label: "Read the notes first", href: n.href }))] };
    };

    const chap = (l, title, why, extra = []) => ({ kind: "next", title, text: why,
      actions: [{ label: `Start Chapter ${l.t.chapter || l.t.number}`, href: href(l.t), primary: true }, ...extra] });

    const a = G.latest;
    if (!a) {
      const tr = (G.chapters || [])[0];
      if (tr && tr.levels[0]) return chap(tr.levels[0], `Start with ${tr.subject} · Chapter ${tr.levels[0].t.chapter || 1}`,
        `Begin with the chapter-wise tests and master one chapter at a time. Read the notes for the chapter first, then take its 30-question test. You can also choose any subject you feel ready for.`,
        notesFor(tr.subject).slice(0, 1).map((n) => ({ label: "Read the notes first", href: n.href })));
      const st = G.stations[0];
      return st ? go(st, "Begin with Electrical Circuits, or choose any subject you feel ready for. Read the notes first, then take the test — one subject at a time.") : arena();
    }
    const t = G.byId[resolve(a.testId)], p = pctOf(a.score, t);
    if (t.category === "combined") {
      const weak = G.stations.filter((s) => s.tried).sort((x, y) => x.bestPct - y.bestPct)[0];
      const open = firstOpen();
      if (p < PASS && (open || weak)) return go(open || weak, `Your combined test score was ${p}%. Strengthen each subject with its subject-wise test and notes, then try the combined test again.`);
      if (open && !G.arenaReady) return go(open, `Well done! You scored ${p}% in the combined test. Keep building your base: complete the subject-wise test in ${open.subject} next.`);
      return arena() || go(G.stations[0], `Well done! You scored ${p}% in the combined test. Keep practising — every test makes you stronger.`);
    }
    if (t.category === "chapter") {
      const tr = (G.chapters || []).find((c) => c.subject === t.subject), st = stationOf(t), no = t.chapter || t.number;
      if (p < PASS) return { kind: "retry", title: `Strengthen Chapter ${no}: ${t.chapterTitle || t.subject}`,
        text: `Your score was ${p}%. Good effort! Read this chapter again in the notes, go through the solutions of the questions you missed, and then take the chapter test again. Aim for ${PASS}% or more to complete this chapter.`,
        actions: [{ label: `Retake Chapter ${no}`, href: href(t), primary: true },
          ...notesFor(t.subject).slice(0, 1).map((n) => ({ label: `Revise: ${n.title}`, href: n.href }))] };
      const nx = tr && tr.levels.find((l) => l.t.id !== t.id && (!l.best || l.best.pct < PASS));
      if (nx) return chap(nx, `Next: Chapter ${nx.t.chapter || nx.t.number} · ${nx.t.chapterTitle || nx.t.title}`,
        `Well done! You scored ${p}% in Chapter ${no}. Keep the momentum going with the next chapter of ${t.subject}.`);
      if (st) return go(st, `Excellent! You have completed all the chapters of ${t.subject}. Now take the subject-wise test to check the whole subject together.`);
    }
    if (t.category !== "full") {
      const st = stationOf(t);
      if (p < PASS) {
        const other = untaken(st);
        return { kind: "retry", n: st.n, title: `Strengthen ${st.subject}`,
          text: `Your last score was ${p}%. Good effort! Revise the notes, go through the solutions of the questions you missed, then ${other ? "take the next test in the same subject" : "take the test again"}. Aim for ${PASS}% or more to complete this subject.`,
          actions: [{ label: other ? `Start ${other.t.title}` : `Retake ${t.title}`, href: href(other ? other.t : t), primary: true },
            ...notesFor(st.subject).map((n) => ({ label: `Revise: ${n.title}`, href: n.href }))] };
      }
      const nx = firstOpen(st);
      if (nx) return go(nx, `Well done! You scored ${p}% in ${st.subject}. Keep the momentum going with the next subject.`);
      return arena() || go(st, "All subjects are completed — excellent work!");
    }
    // Last attempt was a full mock
    const weak = G.stations.filter((s) => s.tried).sort((x, y) => x.bestPct - y.bestPct)[0];
    const open = firstOpen();
    if (p < PASS && (open || weak)) return go(open || weak, `Your full mock score was ${p}%. Strengthen your weaker subjects with subject-wise tests before your next full mock.`);
    return arena() || go(G.stations[0], "Keep practising — every test makes you stronger.");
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
  // General Studies daily tests (not in TEST_INDEX): cheer the student and point to the next day.
  function afterGS(testId, pct) {
    const day = parseInt(testId.replace(/^tnpsc-gs-day/, ""), 10) || 1;
    const next = "tnpsc-gs-day" + String(day + 1).padStart(2, "0");
    const good = pct >= PASS, last = day >= 40;
    const tips = good
      ? "Read the solutions once more and write two new facts in your notebook. Then come back tomorrow for the next day."
      : "Good effort! Read every solution slowly — the extra facts in each one are your lesson for today. You can retake this day after revising.";
    popup(`
      <div class="qpop-orb tone-t"><span>🌅</span></div>
      <p class="qpop-kicker">General Studies · Day ${day} of 40</p>
      <h2>${good ? `Day ${day} done — well done!` : `Day ${day} done — keep going!`}</h2>
      ${starRow(stars(pct))}
      <p class="qpop-score"><b>${pct}%</b> today</p>
      <div class="qpop-next">
        <p class="qpop-label">${good ? "➜ Your next step" : "📘 Recommended for you"}</p>
        <h3>${good ? (last ? "All 40 days done — now the 4 Full Mock Tests!" : `Tomorrow: Day ${day + 1}`) : `Revise Day ${day}`}</h3><p>${esc(tips)}</p>
        <div class="qpop-actions">${good && !last ? `<a class="btn primary" href="test.html?id=${next}">Start Day ${day + 1} now</a>` : good && last ? `<a class="btn primary" href="test.html?id=tnpsc-gs-mock01">Start Full Mock Test 1</a>` : `<a class="btn primary" href="test.html?id=${encodeURIComponent(testId)}">Retake Day ${day}</a>`}<a class="btn glass" href="gs.html#gs-journey">View my 40-day plan</a></div>
      </div>
      <button class="link qpop-later" type="button">Review my solutions first</button>`, { cls: good ? "win" : "retry" });
    document.querySelector(".qpop-later").onclick = close;
  }

  // General Studies full mock tests (100 questions): point to the next mock, or to revision.
  function afterGSMock(testId, pct) {
    const no = parseInt(testId.replace(/^tnpsc-gs-mock/, ""), 10) || 1;
    const next = "tnpsc-gs-mock" + String(no + 1).padStart(2, "0");
    const good = pct >= PASS, last = no >= 4;
    const tips = good
      ? (last ? "You have climbed all four mocks. Keep revising the 'Also know' points and retake the mock with your lowest score." : "Read the solutions of the questions you missed, note the new facts, then take the next mock on another day.")
      : "Good effort! Check the section-wise table to find your weak units, read their solutions and the matching days of the 40-day plan, then retake this mock.";
    popup(`
      <div class="qpop-orb tone-y"><span>🏁</span></div>
      <p class="qpop-kicker">General Studies · Full Mock Test ${no} of 4</p>
      <h2>${good ? "Excellent full mock performance!" : "Good effort — let's strengthen the weak units"}</h2>
      ${starRow(stars(pct))}
      <p class="qpop-score"><b>${pct}%</b> in Full Mock Test ${no}</p>
      <div class="qpop-next">
        <p class="qpop-label">${good ? "➜ Your next step" : "📘 Recommended for you"}</p>
        <h3>${good ? (last ? "All 4 mock tests done — you are exam ready!" : `Next: Full Mock Test ${no + 1}`) : `Revise and retake Mock ${no}`}</h3><p>${esc(tips)}</p>
        <div class="qpop-actions">${good && !last ? `<a class="btn primary" href="test.html?id=${next}">Start Mock ${no + 1}</a>` : `<a class="btn primary" href="test.html?id=${encodeURIComponent(testId)}">Retake Mock ${no}</a>`}<a class="btn glass" href="gs.html#gs-mocks">View all mock tests</a></div>
      </div>
      <button class="link qpop-later" type="button">Review my solutions first</button>`, { cls: good ? "win" : "retry" });
    document.querySelector(".qpop-later").onclick = close;
  }

  async function afterTest(testId, pct) {
    if (/^tnpsc-gs-day/.test(testId)) return afterGS(testId, pct);
    if (/^tnpsc-gs-mock/.test(testId)) return afterGSMock(testId, pct);
    if (!window.TEST_INDEX || !window.Store) return;
    let attempts = [];
    try { attempts = await Store.attempts(); } catch (e) {}
    const G = build(attempts);
    const t = G.byId[resolve(testId)];
    if (!t) return;
    const s = stars(pct), rec = recommend(G);
    const ch = t.category === "chapter";
    const st = t.category === "full" || t.category === "combined" || ch ? null : G.stations.find((x) => x.subject === t.subject);
    const head = pct >= PASS ? (t.category === "full" ? "Excellent full mock performance!" : t.category === "combined" ? "Excellent combined test performance!" : ch ? "Chapter completed — well done!" : "Subject completed — well done!") : (t.category === "combined" ? "Good effort — let's strengthen these subjects" : ch ? "Good effort — let's strengthen this chapter" : "Good effort — let's strengthen this subject");
    const lk = st ? st : ch ? look(t.subject) : { glyph: "★", tone: "y" };
    popup(`
      <div class="qpop-orb tone-${lk.tone}"><span>${esc(lk.glyph)}</span></div>
      <p class="qpop-kicker">${st ? `Subject-wise test · ${esc(st.subject)}` : ch ? `Chapter-wise test · ${esc(t.subject)}` : t.category === "combined" ? "Combined subject test" : "Full mock test"}</p>
      <h2>${head}</h2>
      ${starRow(s)}
      <p class="qpop-score"><b>${pct}%</b> in ${esc(t.title)}</p><p class="qpop-sub">Your stage: ${G.rank.icon} <b>${esc(G.rank.name)}</b> · ${G.cleared} of ${G.stations.length} subjects completed</p>
      <div class="qpop-next">
        <p class="qpop-label">${rec.kind === "retry" ? "📘 Recommended for you" : "➜ Your next step"}</p>
        <h3>${esc(rec.title)}</h3><p>${esc(rec.text)}</p>
        <div class="qpop-actions">${btns(rec.actions)}<a class="btn glass" href="index.html#tests">View my roadmap</a></div>
      </div>
      <button class="link qpop-later" type="button">Review my result first</button>`, { cls: pct >= PASS ? "win" : "retry" });
    document.querySelector(".qpop-later").onclick = close;
  }

  return { isSubj, isChap, look, build, recommend, popup, close, starRow, btns, notesFor, testsForNote, afterTest, pctOf, stars, PASS, STAR };
})();
