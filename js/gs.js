// General Studies page: a 40-day journey of daily tests (10 Aptitude + 5 Reasoning + 15 from one GS topic).
// Day list and topic plan come from data/gs-index.js (window.GS_INDEX), written by tools/gen-gs-daily.py.
// Progress = the student's own attempts (Store.attempts), so it follows them on every signed-in device.
(function () {
  const G = window.GS_INDEX || { units: [], days: [] };
  const { esc, showUser } = NotesKit;
  const STAR = [40, 60, 80];
  const unitOf = (k) => G.units.find((u) => u.key === k) || { name: k, short: k, icon: "★", tone: "b" };
  const href = (d) => `test.html?id=${encodeURIComponent(d.id)}`;
  const dayKey = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const starRow = (n) => `<span class="gs-stars" aria-label="${n} of 3 stars">${[0, 1, 2].map((i) => `<i class="${i < n ? "on" : ""}">★</i>`).join("")}</span>`;
  const CHEERS = [
    "Small steps every day make a big score on exam day.",
    "Read every solution — that is where today's learning hides.",
    "You don't have to be perfect, just regular. Keep going!",
    "Every question you learn today is one less surprise in the exam.",
    "Thirty minutes a day, forty days — and General Studies will feel like a friend.",
    "Mistakes are good teachers. Read the solution, smile and move on."
  ];

  // ---------- hero ----------
  const ready = G.days.filter((d) => d.ready);
  document.getElementById("gs-chips").innerHTML = [
    ["🗓️", `${G.days.length} daily tests`], ["❓", `${(ready.length * 30).toLocaleString()} exam-pattern questions`],
    ["🏁", `${(window.GS_MOCKS && GS_MOCKS.mocks.length) || 4} full mock tests`], ["📚", "Revision notebooks"], ["💡", "Solutions that teach"]
  ].map(([i, t]) => `<li><span>${i}</span>${t}</li>`).join("");

  const orbits = document.getElementById("gs-orbits");
  const icons = G.units.map((u) => u.icon);
  orbits.innerHTML = icons.map((ic, i) => `<span class="gs-moon tone-${G.units[i].tone}" style="--k:${i};--n:${icons.length}"><b>${ic}</b></span>`).join("");

  // ---------- plan bars ----------
  const maxQ = Math.max(1, ...G.units.map((u) => u.total || 0));
  document.getElementById("gs-bars").innerHTML = G.units.map((u, i) => `
    <div class="gs-bar tone-${u.tone}" style="--w:${Math.round(((u.total || 0) / maxQ) * 100)}%;--d:${i * 70}ms">
      <span class="gs-bar-ico">${u.icon}</span>
      <div class="gs-bar-main"><b>${esc(u.name)}</b><small>${esc(u.plan)}</small><span class="gs-bar-track"><i></i></span></div>
      <span class="gs-bar-n"><b>${u.total || 0}</b><small>questions</small></span>
    </div>`).join("");

  // ---------- full mock tests (exam pattern) ----------
  const M = window.GS_MOCKS || { pattern: [], mocks: [] };
  const MCOL = [["#3ee6c8", "#0b7d6c"], ["#ffd24d", "#b8860b"], ["#6aa8ff", "#2f54eb"], ["#ff8fa3", "#b8233a"]];
  const PCOL = ["#a3e635", "#34d399", "#f87171", "#60a5fa", "#2dd4bf", "#fb923c", "#facc15", "#c084fc"];
  const mp = document.getElementById("gs-mpattern");
  if (mp && M.pattern.length) {
    const tot = M.pattern.reduce((a, x) => a + x[1], 0);
    mp.innerHTML = `<div class="gs-mbar">${M.pattern.map((x, i) => `<i style="flex:${x[1]};--c:${PCOL[i % PCOL.length]}" title="${esc(x[0])}: ${x[1]}"></i>`).join("")}</div>
      <ul class="gs-mkey">${M.pattern.map((x, i) => `<li style="--c:${PCOL[i % PCOL.length]}"><i></i>${esc(x[0])} <b>${x[1]}</b></li>`).join("")}</ul>
      <p class="gs-mtot">${tot} questions in every mock</p>`;
  }
  function renderMocks(best, daysDone) {
    const st = document.getElementById("gs-mstage");
    if (!st || !M.mocks.length) return;
    const nextMock = M.mocks.find((m) => best[m.id] == null);
    const doneN = M.mocks.filter((m) => best[m.id] != null).length;
    const chips = M.mocks.map((m, i) => {
      const b = best[m.id], [c1, c2] = MCOL[i % MCOL.length], isNext = nextMock && nextMock.id === m.id;
      const tag = b != null ? (b >= 60 ? "Well done · beat your best" : "Revise, then retake")
        : isNext ? (daysDone >= 40 ? "Your next step" : "Best after Day 40") : "Exam-pattern revision";
      return `
      <a class="gs-holo ${b != null ? "done" : ""} ${isNext ? "next" : ""}" href="${href(m)}" style="--c1:${c1};--c2:${c2};--k:${i}" aria-label="${esc(m.title)}">
        <span class="gs-holo-panel">
          <span class="gs-hc tl"></span><span class="gs-hc tr"></span><span class="gs-hc bl"></span><span class="gs-hc br"></span>
          <span class="gs-holo-id">MOCK · 0${m.no}</span>
          <b class="gs-holo-no">${b == null ? m.no : b + "<small>%</small>"}</b>
          <span class="gs-holo-sub">${b == null ? "Full Mock Test" : "Your best score"}</span>
          <span class="gs-holo-meta"><i>${m.questions} Qs</i><i>${m.marks} marks</i><i>${m.duration} min</i></span>
          <span class="gs-holo-tag">${isNext ? "▶ " : b != null ? "✔ " : ""}${tag}</span>
          <span class="gs-holo-go">${b == null ? "Start" : "Retake"} Mock ${m.no} →</span>
        </span>
        <span class="gs-holo-beam" aria-hidden="true"></span>
        <span class="gs-chip" aria-hidden="true"><span class="gs-chip-core"><i></i></span></span>
      </a>`;
    }).join("");
    st.innerHTML = `<div class="gs-board">
      <div class="gs-pcb" aria-hidden="true"><i class="gs-trace"></i><i class="gs-trace t2"></i></div>
      ${chips}
      <div class="gs-holo gs-final ${doneN === M.mocks.length ? "won" : ""}" aria-hidden="true" style="--c1:#ffd24d;--c2:#ff9f1c;--k:4">
        <span class="gs-holo-panel"><span class="gs-hc tl"></span><span class="gs-hc tr"></span><span class="gs-hc bl"></span><span class="gs-hc br"></span>
          <span class="gs-holo-id">YOUR GOAL</span><b class="gs-holo-no">🏆</b><span class="gs-holo-sub">Exam ready</span>
          <span class="gs-core-bar"><i style="width:${doneN * 25}%"></i></span><span class="gs-holo-tag">${doneN} of 4 mocks completed</span></span>
        <span class="gs-holo-beam"></span>
        <span class="gs-chip"><span class="gs-chip-core"><i></i></span></span>
      </div></div>`;
  }



  function render(attempts) {
    const best = {}, days = new Set();
    (attempts || []).forEach((a) => {
      if (!a || !/^tnpsc-gs-(day|mock)/.test(a.testId || "")) return;
      const p = a.maxScore ? Math.max(0, Math.round((a.score / a.maxScore) * 100)) : 0;
      if (best[a.testId] == null || p > best[a.testId]) best[a.testId] = p;
      days.add(dayKey(new Date(a.at)));
    });
    // streak of consecutive days with at least one GS test
    let streak = 0; const d = new Date();
    if (!days.has(dayKey(d))) d.setDate(d.getDate() - 1);
    while (days.has(dayKey(d))) { streak++; d.setDate(d.getDate() - 1); }
    const doneToday = days.has(dayKey(new Date()));

    const done = G.days.filter((x) => best[x.id] != null);
    const stars = G.days.reduce((s, x) => s + (best[x.id] == null ? 0 : STAR.filter((v) => best[x.id] >= v).length), 0);
    const avg = done.length ? Math.round(done.reduce((s, x) => s + best[x.id], 0) / done.length) : 0;
    const next = G.days.find((x) => x.ready && best[x.id] == null) || G.days.find((x) => x.ready && best[x.id] < 60);

    document.getElementById("gs-core-n").textContent = done.length ? `${done.length}/${G.days.length}` : G.days.length;
    const start = document.getElementById("gs-start");
    if (next) { start.href = href(next); start.querySelector(".cta-face").textContent = done.length ? `Continue: Day ${next.day}` : "Start Day 1"; }

    // HUD
    document.getElementById("gs-hud").innerHTML = `
      <div class="hud-tile glass"><span class="hud-ico">🔥</span><div><small>Daily streak</small><b>${streak} day${streak === 1 ? "" : "s"}</b>
        <span class="hud-note">${doneToday ? "Today's practice is done. See you tomorrow!" : streak ? "Take a test today to keep it going" : "Take one test today to begin"}</span></div></div>
      <div class="hud-tile glass"><span class="hud-ico">🗓️</span><div><small>Days completed</small><b>${done.length} / ${G.days.length}</b>
        <span class="hud-bar teal"><i style="width:${Math.round((done.length / Math.max(1, G.days.length)) * 100)}%"></i></span></div></div>
      <div class="hud-tile glass"><span class="hud-ico star">★</span><div><small>Stars · average score</small><b>${stars} / ${G.days.length * 3} · ${avg}%</b>
        <span class="hud-bar gold"><i style="width:${Math.round((stars / Math.max(1, G.days.length * 3)) * 100)}%"></i></span></div></div>`;

    // Today's mission
    const nx = document.getElementById("gs-next");
    if (next) {
      const u = unitOf(next.unit), retry = best[next.id] != null;
      nx.innerHTML = `
        <a class="mission-card gs-mission tone-${u.tone}" href="${href(next)}">
          <span class="gs-mission-day"><small>Day</small><b>${next.day}</b></span>
          <div class="mission-body">
            <p class="mission-kicker">${retry ? "📘 Try this day once more" : doneToday ? "➜ Ready when you are · tomorrow's test" : "➜ Today's test"}</p>
            <h3>${u.icon} ${esc(next.topic)}</h3>
            <p>${esc(next.focus)}</p>
            <span class="gs-mix"><i>🧮 ${(next.mix || [10, 5])[0]} Aptitude</i><i>🧩 ${(next.mix || [10, 5])[1]} Reasoning</i><i>${u.icon} 15 ${esc(u.short)}</i></span>
            <p class="gs-cheer">${esc(CHEERS[(next.day + streak) % CHEERS.length])}</p>
          </div>
          <span class="btn primary">Start Day ${next.day} →</span>
        </a>`;
    } else if (G.days.length) {
      nx.innerHTML = `<div class="mission-card arena"><div class="mission-body"><p class="mission-kicker">🏆 Wonderful!</p><h3>You have completed all ${G.days.length} days</h3><p>Now take the 4 Full Mock Tests in the real exam pattern. Then go back to the days with fewer stars, read their solutions once more and retake them. Revision turns knowledge into marks.</p></div><a class="btn primary" href="#gs-mocks">Go to the Full Mock Tests →</a></div>`;
    }

    // Weeks of day stones
    const weeks = [];
    G.days.forEach((x, i) => { const w = Math.floor(i / 7); (weeks[w] = weeks[w] || []).push(x); });
    document.getElementById("gs-weeks").innerHTML = weeks.map((list, w) => {
      const got = list.filter((x) => best[x.id] != null).length;
      return `
      <div class="gs-week ${got === list.length ? "full" : ""}" style="--w:${w}">
        <div class="gs-week-head"><b>Week ${w + 1}</b><small>${got} of ${list.length} days done</small>${got === list.length ? `<span class="gs-badge">🏅 Week complete</span>` : ""}</div>
        <div class="gs-path">
          ${list.map((x, k) => {
            const u = unitOf(x.unit), b = best[x.id], st = b == null ? 0 : STAR.filter((v) => b >= v).length;
            const cls = !x.ready ? "soon" : b == null ? (next && next.id === x.id ? "next" : "new") : b >= 60 ? "done" : "live";
            const inner = `
              <span class="gs-stone tone-${u.tone}"><small>Day</small><b>${x.day}</b><em>${u.icon}</em></span>
              <span class="gs-dlabel"><b>${esc(u.short)}</b><small>${b == null ? (x.ready ? "30 questions" : "Coming soon") : b + "% best"}</small>${b != null ? starRow(st) : ""}</span>`;
            return x.ready ? `<a class="gs-day ${cls}" style="--k:${k}" href="${href(x)}" title="Day ${x.day}: ${esc(x.topic)}">${inner}</a>`
              : `<div class="gs-day ${cls}" style="--k:${k}">${inner}</div>`;
          }).join("")}
        </div>
      </div>`;
    }).join("");
    renderMocks(best, done.length);
    if (window.FX && FX.bindTilt) FX.bindTilt(document.getElementById("gs-next"));
  }

  render([]);
  const go = () => Store.attempts().then(render).catch(() => {});
  if (window.Auth && Auth.requireLogin) Auth.requireLogin().then((u) => { showUser(u); return Store.sync ? Store.sync() : null; }).then(go, go);
  else go();
})();
