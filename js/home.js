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

  async function renderHistory() {
    history.innerHTML = `<p class="muted">Loading your attempts…</p>`;
    const attempts = await Store.attempts();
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
    FX.bindTilt(document);
    FX.reveal();
    FX.countUp(document.querySelectorAll("#hero-stats [data-count]"));
    await Store.sync();
    renderHistory();
  });
})();
