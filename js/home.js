(function () {
  const list = document.getElementById("test-list");
  const history = document.getElementById("history");
  let filter = "all";

  function renderTests() {
    const tests = window.TEST_INDEX.filter((t) => filter === "all" || t.exam === filter);
    list.innerHTML = tests.map((t) => {
      const inProgress = Store.progress(t.id);
      return `
        <article class="card test-card">
          <span class="exam-tag ${t.exam.startsWith("GATE") ? "gate" : "tnpsc"}">${esc(t.exam)}</span>
          <h3>${esc(t.title)}</h3>
          <p class="muted">${esc(t.description)}</p>
          <ul class="meta">
            <li><b>${t.questions}</b> Questions</li>
            <li><b>${t.marks}</b> Marks</li>
            <li><b>${t.duration}</b> Min</li>
          </ul>
          <a class="btn primary block" href="test.html?id=${encodeURIComponent(t.id)}">${inProgress ? "Resume Test" : "Start Test"}</a>
        </article>`;
    }).join("") || `<p class="muted">No tests yet.</p>`;
  }

  function renderHistory() {
    const attempts = Store.attempts();
    if (!attempts.length) {
      history.innerHTML = `<p class="muted">You haven't taken any test yet.</p>`;
      return;
    }
    history.innerHTML = `
      <table class="table">
        <thead><tr><th>Test</th><th>Score</th><th>Accuracy</th><th>Date</th><th></th></tr></thead>
        <tbody>
          ${attempts.slice(0, 10).map((a) => `
            <tr>
              <td>${esc(a.title)}</td>
              <td><b>${a.score}</b> / ${a.maxScore}</td>
              <td>${a.accuracy}%</td>
              <td>${new Date(a.at).toLocaleDateString()}</td>
              <td><a href="test.html?id=${encodeURIComponent(a.testId)}&attempt=${a.at}">View</a></td>
            </tr>`).join("")}
        </tbody>
      </table>`;
  }

  document.getElementById("filters").addEventListener("click", (e) => {
    const b = e.target.closest("[data-exam]");
    if (!b) return;
    filter = b.dataset.exam;
    document.querySelectorAll("#filters .chip").forEach((c) => c.classList.toggle("active", c === b));
    renderTests();
  });

  renderTests();
  renderHistory();
})();
