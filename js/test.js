(function () {
  const $ = (id) => document.getElementById(id);
  const LETTERS = "ABCDEFGH";
  const TYPE_LABEL = { mcq: "MCQ", msq: "MSQ", nat: "NAT" };

  const params = new URLSearchParams(location.search);
  const testId = params.get("id") || "";
  const attemptAt = params.get("attempt");

  let test, flat = [], state, timerHandle, examRunning = false;

  // ---------- Load test data (works on file:// and any static host) ----------
  if (!/^[a-z0-9-]+$/.test(testId)) return fail("Test not found.");
  // Tests were renamed to "<subject> – Test <n>": send old addresses to the new one,
  // carrying over an unfinished attempt saved in this browser.
  const currentId = window.resolveTestId ? window.resolveTestId(testId) : testId;
  if (currentId !== testId) {
    try {
      Object.keys(localStorage).filter((k) => k.startsWith("ets:progress:") && k.endsWith(":" + testId)).forEach((k) => {
        const nk = k.slice(0, -testId.length) + currentId;
        if (localStorage.getItem(nk) === null) localStorage.setItem(nk, localStorage.getItem(k));
        localStorage.removeItem(k);
      });
    } catch (e) { /* storage blocked */ }
    location.replace("test.html?id=" + encodeURIComponent(currentId) + (attemptAt ? "&attempt=" + encodeURIComponent(attemptAt) : ""));
    return;
  }
  // Students must be signed in before they can see a test (when login is set up).
  Auth.requireLogin().then(() => { Store.sync(); loadTest(); });

  function loadTest() {
  const s = document.createElement("script");
  // Version parameter so browsers fetch an updated test instead of an old saved copy.
  s.src = `data/${testId}.js?v=${Date.now().toString(36)}`;
  s.onload = () => {
    test = window.TEST_DATA && window.TEST_DATA[testId];
    if (!test) return fail("Test not found.");
    init();
  };
  s.onerror = () => fail("Test not found.");
  document.body.appendChild(s);
  }

  function loadScript(id) {
    return new Promise((resolve) => {
      const s = document.createElement("script");
      s.src = `data/${id}.js?v=${Date.now().toString(36)}`;
      s.onload = () => resolve(window.TEST_DATA && window.TEST_DATA[id]);
      s.onerror = () => resolve(null);
      document.body.appendChild(s);
    });
  }

  function fail(msg) {
    const v = $("view-instructions");
    v.innerHTML = `<div class="card empty"><h2>${esc(msg)}</h2><a class="btn primary" href="index.html">Back to tests</a></div>`;
    show("view-instructions");
  }

  // Options shown for a question: TNPSC-style tests add "(E) Answer not known" to MCQs.
  function optsOf(q) {
    return q.type === "mcq" && test.answerNotKnown ? q.options.concat(["Answer not known"]) : q.options;
  }
  // Tamil (General Studies): q.ta = { text, options, explanation }. English stays first, Tamil follows — as in the TNPSC papers.
  function taOpts(q) {
    if (!q.ta) return [];
    const o = (q.ta.options || []).slice();
    return q.type === "mcq" && test.answerNotKnown ? o.concat(["விடை தெரியவில்லை"]) : o;
  }
  function bi(en, ta) { return ta ? `<span class="en">${en}</span><span class="ta" lang="ta">${ta}</span>` : en; }
  const hasTa = () => (test.sections || []).some((s) => s.questions.some((q) => q.ta));
  function langMode() { try { return localStorage.getItem("ets:lang") || "both"; } catch (e) { return "both"; } }
  function applyLang(m) {
    document.body.classList.remove("lang-both", "lang-en", "lang-ta");
    if (hasTa()) document.body.classList.add("lang-" + m);
    document.querySelectorAll(".lang-switch button").forEach((b) => b.classList.toggle("on", b.dataset.lang === m));
  }
  function langSwitch() {
    if (!hasTa()) return "";
    const m = langMode();
    return `<div class="lang-switch" role="group" aria-label="Question language">${[["both", "English + தமிழ்"], ["en", "English"], ["ta", "தமிழ்"]]
      .map(([k, l]) => `<button type="button" data-lang="${k}" class="${m === k ? "on" : ""}">${l}</button>`).join("")}</div>`;
  }
  document.addEventListener("click", (e) => {
    const b = e.target.closest(".lang-switch button"); if (!b) return;
    try { localStorage.setItem("ets:lang", b.dataset.lang); } catch (x) {}
    applyLang(b.dataset.lang);
  });
  function isNotKnown(q, r) {
    return q.type === "mcq" && !!test.answerNotKnown && r === q.options.length;
  }
  // Figures: only embedded data:image URIs are allowed.
  function figHtml(q) {
    return (q.figures || [])
      .filter((u) => /^data:image\/(png|jpeg|gif|webp);base64,[A-Za-z0-9+/=]+$/.test(u))
      .map((u) => `<div class="q-fig"><img src="${u}" alt="Figure for this question" loading="lazy"></div>`).join("");
  }

  function show(id) {
    ["view-instructions", "view-exam", "view-result", "view-solutions"].forEach((v) => $(v).classList.toggle("hidden", v !== id));
    $("timer").classList.toggle("hidden", id !== "view-exam");
    document.body.classList.toggle("in-exam", id === "view-exam");
    if (id !== "view-exam") { const k = id === "view-instructions" ? "test" : "none"; if (window.FTS && FTS.ready) FTS.ready(k); else document.body.dataset.readyKind = k; }
    window.scrollTo(0, 0);
  }

  async function init() {
    document.title = `${test.title} · Free Test Series`;
    $("test-title").textContent = test.title;
    test.sections.forEach((sec, si) => sec.questions.forEach((q) => flat.push({ q, si })));

    if (attemptAt) {
      const a = await Store.getAttempt(attemptAt);
      if (!a || window.resolveTestId(a.testId) !== testId) return fail("Attempt not found.");
      // Attempt taken before the questions were rebuilt: show it with the old question set.
      const arch = window.archiveFor && window.archiveFor(testId, a.at || Number(attemptAt));
      if (arch) {
        const old = await loadScript(arch.archive);
        if (old) { test = old; flat = []; test.sections.forEach((sec, si) => sec.questions.forEach((q) => flat.push({ q, si }))); }
      }
      return renderResult(evaluate(a.responses), a.timeTaken, false);
    }
    renderInstructions();
  }

  // ---------- Instructions ----------
  function renderInstructions() {
    let saved = Store.progress(testId);
    // An unfinished attempt begun on an older question set cannot be resumed.
    if (saved && window.archiveFor && window.archiveFor(testId, saved.startedAt || 0)) { Store.clearProgress(testId); saved = null; }
    const total = flat.reduce((t, f) => t + f.q.marks, 0);
    const v = $("view-instructions");
    v.innerHTML = `
      <div class="card intro-card">
        <div class="intro-head">
          <span class="exam-tag ${test.exam.startsWith("GATE") ? "gate" : "tnpsc"}">${esc(test.exam)}</span>
          <h1>${esc(test.title)}</h1>
        </div>
        <ul class="meta">
          <li><b>${flat.length}</b> Questions</li>
          <li><b>${total}</b> Marks</li>
          <li><b>${test.duration}</b> Minutes</li>
        </ul>
        <h3>Sections</h3>
        <table class="table">
          <thead><tr><th>Section</th><th>Questions</th><th>Marks</th></tr></thead>
          <tbody>${test.sections.map((s) => `<tr><td>${esc(s.name)}</td><td>${s.questions.length}</td><td>${s.questions.reduce((t, q) => t + q.marks, 0)}</td></tr>`).join("")}</tbody>
        </table>
        <h3>Instructions</h3>
        <ul class="instructions">
          ${test.instructions.map((i) => `<li>${esc(i)}</li>`).join("")}
          ${hasTa() ? `<li><b>English + தமிழ்:</b> every question, option and solution is given in English and in Tamil, as in the TNPSC paper. Use the language switch above each question to see English only, Tamil only, or both. <span lang="ta" class="ta-inline">ஒவ்வொரு வினாவும், விடைத் தெரிவுகளும், விளக்கமும் ஆங்கிலம் மற்றும் தமிழில் தரப்பட்டுள்ளன.</span></li>` : ""}
          <li>Use the question palette to jump to any question. Colours show your status:</li>
        </ul>
        <div class="legend static">${legendHtml()}</div>
        <div class="row gap">
          ${saved && saved.endTime > Date.now()
            ? `<button class="btn primary" id="btn-resume">Resume Test (${fmtTime((saved.endTime - Date.now()) / 1000)} left)</button>
               <button class="btn ghost" id="btn-restart">Start Over</button>`
            : `<button class="btn primary" id="btn-start">I am ready – Start Test</button>`}
          <a class="btn ghost" href="${/^tnpsc-gs-day/.test(testId) ? "gs.html" : /^tnpsc-gs-mock/.test(testId) ? "gs.html#gs-mocks" : "index.html"}">Back</a>
        </div>
      </div>`;
    show("view-instructions");

    if (saved && saved.endTime <= Date.now()) {
      // Time ran out while the page was closed: submit what was saved.
      state = saved;
      return submit(true);
    }
    const start = $("btn-start"), resume = $("btn-resume"), restart = $("btn-restart");
    if (start) start.onclick = () => startExam(null);
    if (resume) resume.onclick = () => startExam(saved);
    if (restart) restart.onclick = () => { Store.clearProgress(testId); startExam(null); };
  }

  function legendHtml(counts) {
    const items = [
      ["answered", "Answered"], ["not-answered", "Not Answered"], ["not-visited", "Not Visited"],
      ["marked", "Marked for Review"], ["answered-marked", "Answered & Marked (will be evaluated)"]
    ];
    return items.map(([cls, label]) =>
      `<span class="legend-item"><span class="pbtn ${cls}">${counts ? counts[cls] : ""}</span>${label}</span>`).join("");
  }

  // ---------- Exam ----------
  function startExam(saved) {
    state = saved || {
      current: 0,
      responses: {},
      visited: {},
      marked: {},
      startedAt: Date.now(),
      endTime: Date.now() + test.duration * 60 * 1000
    };
    state.visited[state.current] = true;
    examRunning = true;
    show("view-exam");
    renderSectionTabs();
    renderQuestion();
    tick();
    timerHandle = setInterval(tick, 1000);
    window.addEventListener("beforeunload", warnLeave);
  }

  function warnLeave(e) {
    if (!examRunning) return;
    e.preventDefault();
    e.returnValue = "";
  }

  function persist() { Store.saveProgress(testId, state); }

  function tick() {
    const left = (state.endTime - Date.now()) / 1000;
    const t = $("timer");
    t.textContent = "⏱ " + fmtTime(left);
    t.classList.toggle("low", left <= 300);
    if (left <= 0) submit(true);
  }

  function hasResponse(i) {
    const r = state.responses[i];
    if (r === undefined || r === null) return false;
    if (Array.isArray(r)) return r.length > 0;
    return String(r).trim() !== "";
  }

  function statusOf(i) {
    const ans = hasResponse(i), mk = !!state.marked[i];
    if (ans && mk) return "answered-marked";
    if (mk) return "marked";
    if (ans) return "answered";
    if (state.visited[i]) return "not-answered";
    return "not-visited";
  }

  function renderSectionTabs() {
    $("section-tabs").innerHTML = test.sections.length > 1
      ? test.sections.map((s, si) => `<button class="tab" data-si="${si}">${esc(s.name)}</button>`).join("")
      : "";
    $("section-tabs").onclick = (e) => {
      const b = e.target.closest("[data-si]");
      if (b) goTo(flat.findIndex((f) => f.si === Number(b.dataset.si)));
    };
  }

  function renderQuestion() {
    const i = state.current, { q, si } = flat[i];
    document.querySelectorAll("#section-tabs .tab").forEach((t) => t.classList.toggle("active", Number(t.dataset.si) === si));
    $("q-num").textContent = `Question ${i + 1} of ${flat.length}`;

    const neg = q.type === "mcq" && test.negativeFraction ? +(q.marks * test.negativeFraction).toFixed(2) : 0;
    $("q-badges").innerHTML = `
      <span class="badge">${TYPE_LABEL[q.type]}</span>
      <span class="badge good">+${q.marks}</span>
      <span class="badge ${neg ? "bad" : ""}">${neg ? "−" + neg : "No negative"}</span>`;

    const r = state.responses[i];
    let body = `${langSwitch()}<div class="q-text">${bi(q.text, q.ta && q.ta.text)}</div>${figHtml(q)}`;
    if (q.type === "nat") {
      body += `<label class="nat"><span>Your answer:</span>
        <input id="nat-input" type="text" inputmode="decimal" autocomplete="off" placeholder="Enter a number" value="${r != null ? esc(r) : ""}"></label>
        <p class="muted small">Numbers only (e.g. 5.54 or -2).</p>`;
    } else {
      const multi = q.type === "msq";
      const tao = taOpts(q);
      body += `<div class="options">${optsOf(q).map((opt, oi) => {
        const checked = multi ? Array.isArray(r) && r.includes(oi) : r === oi;
        return `<label class="option ${checked ? "selected" : ""}">
          <input type="${multi ? "checkbox" : "radio"}" name="opt" value="${oi}" ${checked ? "checked" : ""}>
          <span class="opt-letter">${LETTERS[oi]}</span><span class="opt-text">${bi(opt, tao[oi])}</span></label>`;
      }).join("")}</div>`;
      if (multi) body += `<p class="muted small">Select ALL correct options.</p>`;
    }
    $("q-body").innerHTML = body;
    applyLang(langMode());
    const card = $("q-card");
    card.classList.remove("enter");
    void card.offsetWidth;
    card.classList.add("enter");

    if (q.type === "nat") {
      const inp = $("nat-input");
      inp.oninput = () => {
        inp.value = inp.value.replace(/[^0-9.\-]/g, "");
        state.responses[i] = inp.value;
        persist(); renderPalette();
      };
    } else {
      $("q-body").querySelectorAll("input[name=opt]").forEach((inp) => {
        inp.onchange = () => {
          if (q.type === "msq") {
            state.responses[i] = [...$("q-body").querySelectorAll("input[name=opt]:checked")].map((x) => Number(x.value));
          } else {
            state.responses[i] = Number(inp.value);
          }
          $("q-body").querySelectorAll(".option").forEach((l) => l.classList.toggle("selected", l.querySelector("input").checked));
          persist(); renderPalette();
        };
      });
    }
    $("btn-prev").disabled = i === 0;
    // On the last question, "Save & Next" becomes "Save & Submit" so students can finish
    // without opening the question panel (it is hidden in a drawer on phones).
    const last = i === flat.length - 1;
    $("btn-next").textContent = last ? "Save & Submit ✓" : "Save & Next →";
    $("btn-next").classList.toggle("primary", !last);
    $("btn-next").classList.toggle("submit-now", last);
    $("btn-mark").textContent = last ? "Mark for Review" : "Mark for Review & Next";
    renderPalette();
  }

  function renderPalette() {
    const counts = { "answered": 0, "not-answered": 0, "not-visited": 0, "marked": 0, "answered-marked": 0 };
    flat.forEach((_, i) => counts[statusOf(i)]++);
    $("legend").innerHTML = legendHtml(counts);
    const done = counts["answered"] + counts["answered-marked"];
    $("progress-bar").style.width = (done / flat.length) * 100 + "%";
    $("palette-grid").innerHTML = test.sections.map((sec, si) => `
      <div class="pal-section">
        <div class="pal-title">${esc(sec.name)}</div>
        <div class="pal-grid">
          ${flat.map((f, i) => f.si === si
            ? `<button class="pbtn ${statusOf(i)} ${i === state.current ? "current" : ""}" data-i="${i}">${i + 1}</button>` : "").join("")}
        </div>
      </div>`).join("");
  }

  function goTo(i) {
    if (i < 0 || i >= flat.length) return;
    state.current = i;
    state.visited[i] = true;
    persist();
    renderQuestion();
    closeDrawer();
  }

  $("palette-grid").onclick = (e) => {
    const b = e.target.closest("[data-i]");
    if (b) goTo(Number(b.dataset.i));
  };
  $("btn-prev").onclick = () => goTo(state.current - 1);
  $("btn-next").onclick = () => {
    state.marked[state.current] = false;
    if (state.current < flat.length - 1) return goTo(state.current + 1);
    persist(); renderPalette();
    confirmSubmit();
  };
  $("btn-mark").onclick = () => {
    state.marked[state.current] = true;
    state.current < flat.length - 1 ? goTo(state.current + 1) : (persist(), renderPalette());
  };
  $("btn-clear").onclick = () => {
    delete state.responses[state.current];
    persist();
    renderQuestion();
  };
  function closeDrawer() { $("palette").classList.remove("open"); $("scrim").classList.remove("on"); }
  $("palette-toggle").onclick = () => { $("palette").classList.add("open"); $("scrim").classList.add("on"); };
  $("scrim").onclick = closeDrawer;
  $("btn-submit").onclick = confirmSubmit;

  function confirmSubmit() {
    const c = { answered: 0, notAnswered: 0, marked: 0 };
    flat.forEach((_, i) => {
      if (hasResponse(i)) c.answered++; else c.notAnswered++;
      if (state.marked[i]) c.marked++;
    });
    openModal(`
      <h3>Submit test?</h3>
      <table class="table">
        <tr><td>Answered</td><td><b>${c.answered}</b></td></tr>
        <tr><td>Not answered</td><td><b>${c.notAnswered}</b></td></tr>
        <tr><td>Marked for review</td><td><b>${c.marked}</b></td></tr>
        <tr><td>Time left</td><td><b>${fmtTime((state.endTime - Date.now()) / 1000)}</b></td></tr>
      </table>
      <div class="row gap end">
        <button class="btn ghost" id="m-cancel">Go back</button>
        <button class="btn danger" id="m-ok">Yes, submit</button>
      </div>`);
    $("m-cancel").onclick = closeModal;
    $("m-ok").onclick = () => { closeModal(); submit(false); };
  }

  function openModal(html) { $("modal-box").innerHTML = html; $("modal").classList.remove("hidden"); }
  function closeModal() { $("modal").classList.add("hidden"); }

  function submit(auto) {
    if (state.submitted) return;
    state.submitted = true;
    examRunning = false;
    clearInterval(timerHandle);
    window.removeEventListener("beforeunload", warnLeave);

    const timeTaken = Math.min(Date.now(), state.endTime) - state.startedAt;
    const responses = {};
    flat.forEach((_, i) => { if (hasResponse(i)) responses[i] = state.responses[i]; });
    const res = evaluate(responses);
    const at = Date.now();
    Store.addAttempt({
      at, testId, title: test.title, exam: test.exam,
      score: res.score, maxScore: res.max, accuracy: res.accuracy,
      timeTaken, responses
    });
    Store.clearProgress(testId);
    history.replaceState(null, "", `test.html?id=${encodeURIComponent(testId)}&attempt=${at}`);
    renderResult(res, timeTaken, auto, true);
  }

  // ---------- Scoring ----------
  function judge(q, r) {
    if (r === undefined || r === null || (Array.isArray(r) && !r.length) || String(r).trim() === "") return "skipped";
    if (isNotKnown(q, r)) return "skipped";
    if (q.type === "mcq") return r === q.answer ? "correct" : "wrong";
    if (q.type === "msq") {
      const a = [...q.answer].sort().join(","), b = [...r].sort().join(",");
      return a === b ? "correct" : "wrong";
    }
    const n = parseFloat(r);
    if (isNaN(n)) return "wrong";
    return n >= q.answer.min - 1e-9 && n <= q.answer.max + 1e-9 ? "correct" : "wrong";
  }

  function evaluate(responses) {
    const round = (x) => Math.round(x * 100) / 100;
    const sections = test.sections.map((s) => ({ name: s.name, score: 0, max: 0, correct: 0, wrong: 0, skipped: 0 }));
    const items = flat.map(({ q, si }, i) => {
      const r = responses[i];
      const verdict = judge(q, r);
      let marks = 0;
      if (verdict === "correct") marks = q.marks;
      else if (verdict === "wrong" && q.type === "mcq") marks = -q.marks * (test.negativeFraction || 0);
      const sec = sections[si];
      sec.score += marks; sec.max += q.marks; sec[verdict]++;
      return { q, si, r, verdict, marks };
    });
    sections.forEach((s) => { s.score = round(s.score); });
    const sum = (k) => sections.reduce((t, s) => t + s[k], 0);
    const correct = sum("correct"), wrong = sum("wrong");
    return {
      items, sections,
      score: round(sum("score")), max: round(sum("max")),
      correct, wrong, skipped: sum("skipped"),
      negative: round(items.reduce((t, it) => t + (it.marks < 0 ? -it.marks : 0), 0)),
      accuracy: correct + wrong ? Math.round((correct / (correct + wrong)) * 100) : 0
    };
  }

  // ---------- Result ----------
  function renderResult(res, timeTaken, auto, fresh) {
    const pct = res.max ? Math.max(0, Math.round((res.score / res.max) * 100)) : 0;
    $("view-result").innerHTML = `
      ${auto ? `<div class="notice">Time is up. Your test was submitted automatically.</div>` : ""}
      <div class="card">
        <p class="eyebrow-muted">${esc(test.title)}</p>
        <h1>${pct >= 75 ? "Outstanding work!" : pct >= 50 ? "Good attempt!" : pct >= 25 ? "Keep going, you're improving" : "Every mock makes you stronger"}</h1>
        <div class="score-row">
          <div class="score-ring" id="score-ring" style="--p:0"><span><b data-count="${res.score}">${res.score}</b><small>out of ${res.max}</small></span></div>
          <div class="stats">
            <div class="stat"><b class="good-text">${res.correct}</b><span>Correct</span></div>
            <div class="stat"><b class="bad-text">${res.wrong}</b><span>Wrong</span></div>
            <div class="stat"><b>${res.skipped}</b><span>Skipped</span></div>
            <div class="stat"><b>${res.accuracy}%</b><span>Accuracy</span></div>
            <div class="stat"><b>${fmtTime(timeTaken / 1000)}</b><span>Time taken</span></div>
            <div class="stat"><b class="${res.negative ? "bad-text" : ""}">${res.negative ? "−" + res.negative : "0"}</b><span>Negative marks</span></div>
          </div>
        </div>
        <h3>Section-wise analysis</h3>
        <table class="table">
          <thead><tr><th>Section</th><th>Score</th><th>Correct</th><th>Wrong</th><th>Skipped</th></tr></thead>
          <tbody>${res.sections.map((s) => `<tr><td>${esc(s.name)}</td><td><b>${s.score}</b> / ${s.max}</td><td>${s.correct}</td><td>${s.wrong}</td><td>${s.skipped}</td></tr>`).join("")}</tbody>
        </table>
        <div class="row gap">
          <button class="btn primary" id="btn-solutions">View Solutions</button>
          <a class="btn ghost" href="test.html?id=${encodeURIComponent(testId)}">Retake Test</a>
          ${/^tnpsc-gs-day/.test(testId) ? `<a class="btn ghost" href="gs.html#gs-journey">My 40-day plan</a>` : /^tnpsc-gs-mock/.test(testId) ? `<a class="btn ghost" href="gs.html#gs-mocks">All GS mock tests</a>` : `<a class="btn ghost" href="index.html#tests">My Roadmap</a>`}
        </div>
      </div>`;
    show("view-result");
    const ring = $("score-ring");
    if (FX.reduce) ring.style.setProperty("--p", pct);
    else requestAnimationFrame(() => requestAnimationFrame(() => ring.style.setProperty("--p", pct)));
    FX.countUp(ring.querySelectorAll("[data-count]"));
    if (fresh && pct >= 50) setTimeout(FX.confetti, 500);
    if (fresh && window.Quest) setTimeout(() => Quest.afterTest(testId, pct), 1800);
    $("btn-solutions").onclick = () => renderSolutions(res, "all");
  }

  // ---------- Solutions ----------
  function renderSolutions(res, filter) {
    const fmtAns = (q, v) => {
      if (q.type === "nat") return `${v.min === v.max ? v.min : v.min + " to " + v.max}`;
      return (Array.isArray(v) ? v : [v]).map((x) => LETTERS[x]).join(", ");
    };
    const list = res.items.map((it, i) => ({ ...it, i })).filter((it) => filter === "all" || it.verdict === filter);
    const counts = { all: res.items.length, correct: res.correct, wrong: res.wrong, skipped: res.skipped };

    $("view-solutions").innerHTML = `
      <div class="row between wrap">
        <h1>Solutions</h1>
        <button class="btn ghost" id="btn-back-result">← Back to result</button>
      </div>
      ${langSwitch()}
      <div class="filters">${["all", "correct", "wrong", "skipped"].map((f) =>
        `<button class="chip ${f === filter ? "active" : ""}" data-f="${f}">${f[0].toUpperCase() + f.slice(1)} (${counts[f]})</button>`).join("")}</div>
      ${list.map((it) => {
        const q = it.q;
        let opts = "";
        if (q.type !== "nat") {
          const correctSet = Array.isArray(q.answer) ? q.answer : [q.answer];
          const mine = it.r === undefined ? [] : Array.isArray(it.r) ? it.r : [it.r];
          const tao = taOpts(q);
          opts = `<div class="options">${optsOf(q).map((o, oi) => {
            const isC = correctSet.includes(oi), isMine = mine.includes(oi);
            return `<div class="option static ${isC ? "is-correct" : isMine ? "is-wrong" : ""}">
              <span class="opt-letter">${LETTERS[oi]}</span><span class="opt-text">${bi(o, tao[oi])}</span>
              ${isMine ? `<span class="your">Your answer</span>` : ""}</div>`;
          }).join("")}</div>`;
        } else {
          opts = `<p>Your answer: <b>${it.r !== undefined ? esc(it.r) : "—"}</b></p>`;
        }
        return `
          <article class="card sol ${it.verdict}">
            <div class="row between wrap">
              <b>Q${it.i + 1} · ${esc(test.sections[it.si].name)}</b>
              <span class="badges">
                <span class="badge">${TYPE_LABEL[q.type]}</span>
                <span class="badge ${it.verdict === "correct" ? "good" : it.verdict === "wrong" ? "bad" : ""}">
                  ${it.verdict === "correct" ? "Correct" : it.verdict === "wrong" ? "Wrong" : isNotKnown(q, it.r) ? "Not known" : "Skipped"} · ${it.marks > 0 ? "+" : ""}${+it.marks.toFixed(2)}</span>
              </span>
            </div>
            <div class="q-text">${bi(q.text, q.ta && q.ta.text)}</div>
            ${figHtml(q)}
            ${opts}
            <p><b>Correct answer:</b> ${fmtAns(q, q.answer)}</p>
            ${q.explanation ? `<div class="explanation en"><b>Explanation:</b> ${q.explanation}</div>` : ""}
            ${q.ta && q.ta.explanation ? `<div class="explanation ta" lang="ta"><b>விளக்கம்:</b> ${q.ta.explanation}</div>` : ""}
          </article>`;
      }).join("") || `<p class="muted">No questions here.</p>`}`;
    show("view-solutions");
    applyLang(langMode());
    $("btn-back-result").onclick = () => show("view-result");
    $("view-solutions").querySelectorAll("[data-f]").forEach((b) => { b.onclick = () => renderSolutions(res, b.dataset.f); });
  }
})();
