(function () {
  const list = document.getElementById("test-list");
  const history = document.getElementById("history");
  let filter = "all";

  // Hero stats from the test index
  const tests = window.TEST_INDEX;
  const qCount = tests.reduce((t, x) => t + x.questions, 0);
  document.getElementById("hero-stats").innerHTML = [
    [tests.length, "Mock tests"], [qCount, "Questions"], [2, "Exams"], ["₹0", "Forever"]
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
    ["types", "MCQ · MSQ · NAT", "Every GATE question type, including typed numerical answers."],
    ["chart", "Instant analysis", "Score, accuracy, negative marks and section-wise breakdown."],
    ["book", "Worked solutions", "A clear explanation for every question, filterable by wrong or skipped."],
    ["phone", "Works on any phone", "Resume after refresh. Nothing to install, nothing to pay."]
  ];
  document.getElementById("feature-list").innerHTML = features.map(([ic, t, d], i) => `
    <div class="feature tilt reveal" style="--d:${i * 70}ms">
      <span class="f-icon"><svg viewBox="0 0 24 24" aria-hidden="true">${ICON[ic]}</svg></span>
      <h3>${t}</h3><p>${d}</p>
    </div>`).join("");

  function renderTests() {
    const shown = tests.filter((t) => filter === "all" || t.exam === filter);
    list.innerHTML = shown.map((t, i) => {
      const inProgress = Store.progress(t.id);
      const gate = t.exam.startsWith("GATE");
      return `
        <article class="card test-card tilt reveal in" style="--d:${i * 80}ms">
          <div class="tc-top">
            <span class="exam-tag ${gate ? "gate" : "tnpsc"}">${esc(t.exam)}</span>
            ${inProgress ? `<span class="badge live">In progress</span>` : `<span class="badge free">Free</span>`}
          </div>
          <h3>${esc(t.title)}</h3>
          <p class="muted">${esc(t.description)}</p>
          <ul class="meta">
            <li><b>${t.questions}</b> Qs</li>
            <li><b>${t.marks}</b> Marks</li>
            <li><b>${t.duration}</b> Min</li>
          </ul>
          <a class="btn primary block" href="test.html?id=${encodeURIComponent(t.id)}">${inProgress ? "Resume test" : "Start test"} →</a>
        </article>`;
    }).join("") || `<p class="muted">No tests yet.</p>`;
    FX.bindTilt(list);
  }

  function renderHistory() {
    const attempts = Store.attempts();
    if (!attempts.length) {
      history.innerHTML = `<div class="empty"><p>You haven't taken a test yet.</p><a class="btn primary" href="#tests">Take your first mock</a></div>`;
      return;
    }
    history.innerHTML = `
      <div class="table-wrap"><table class="table">
        <thead><tr><th>Test</th><th class="num">Score</th><th class="num">Accuracy</th><th>Date</th><th></th></tr></thead>
        <tbody>
          ${attempts.slice(0, 10).map((a) => `
            <tr>
              <td>${esc(a.title)}</td>
              <td class="num"><b>${a.score}</b> / ${a.maxScore}</td>
              <td class="num">${a.accuracy}%</td>
              <td class="nowrap">${new Date(a.at).toLocaleDateString()}</td>
              <td><a href="test.html?id=${encodeURIComponent(a.testId)}&attempt=${a.at}">View →</a></td>
            </tr>`).join("")}
        </tbody>
      </table></div>`;
  }

  function setFilter(exam) {
    filter = exam;
    document.querySelectorAll("#filters .chip").forEach((c) => c.classList.toggle("active", c.dataset.exam === exam));
    renderTests();
  }

  document.getElementById("filters").addEventListener("click", (e) => {
    const b = e.target.closest("[data-exam]");
    if (b) setFilter(b.dataset.exam);
  });
  document.querySelectorAll("[data-go]").forEach((b) => b.addEventListener("click", () => {
    setFilter(b.dataset.go);
    document.getElementById("tests").scrollIntoView({ behavior: "smooth" });
  }));

  renderTests();
  renderHistory();
  FX.bindTilt(document);
  FX.reveal();
  FX.countUp(document.querySelectorAll("#hero-stats [data-count]"));

  const nav = document.getElementById("nav");
  const onScroll = () => nav.classList.toggle("scrolled", window.scrollY > 20);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
})();
