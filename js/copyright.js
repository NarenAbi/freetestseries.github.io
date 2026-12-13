// Copyright notice shown on every page (one source of truth). Fills every element with class "copyright-slot".
(function () {
  var Y = 2026;
  var names = '<strong>RK Sir</strong> · Electrical Nest <span>(RK Electrical Grid)</span> with <strong>Kumudhini Ma’am</strong> <span>(Asst. Prof.)</span>';
  var full =
    '<div class="cr-card">' +
      '<div class="cr-badge" aria-hidden="true">©</div>' +
      '<div class="cr-body">' +
        '<div class="cr-top"><b>© ' + Y + ' · All rights reserved</b><span class="cr-chip">Original content</span></div>' +
        '<p class="cr-names">' + names + '</p>' +
        '<p class="cr-text">All question papers, question banks, answers, solutions, revision notes, notebooks and figures on this website are our original work and belong to us. ' +
        'Copying, reproducing, republishing, selling or sharing them in any form — print, PDF, screenshots, apps or other websites — without our written permission is strictly prohibited.</p>' +
      '</div>' +
    '</div>';
  var compact = '<div class="cr-strip"><span class="cr-mini" aria-hidden="true">©</span><span>' + Y + ' ' + names +
    ' · All rights reserved. Questions, solutions &amp; notes are our original content — do not copy or share without permission.</span></div>';
  function fill() {
    var els = document.querySelectorAll(".copyright-slot");
    for (var i = 0; i < els.length; i++) els[i].innerHTML = els[i].classList.contains("compact") ? compact : full;
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fill); else fill();

  // ---- Timed copyright notice when a test or a notebook is opened ----
  // Reading time is worked out from the word count, so it stays right if the text changes:
  // 180 words per minute (comfortable silent reading of English for students reading in a second language;
  // the adult native average is about 238 wpm) + 2 s to notice the box and start reading.
  var WPM = 180, START_S = 2;
  var noticeText = '<b>© ' + Y + ' · All rights reserved.</b> ' + names + '. ' +
    'All question papers, question banks, answers, solutions, revision notes, notebooks and figures on this website are our original work and belong to us. ' +
    'Copying, reproducing, republishing, selling or sharing them in any form — print, PDF, screenshots, apps or other websites — without our written permission is strictly prohibited.';
  function words(html) { var t = html.replace(/<[^>]+>/g, " ").replace(/&[a-z]+;/g, " "); return (t.match(/[A-Za-z0-9©’']+/g) || []).length; }
  function readMs(html) { return Math.round((words(html) / WPM * 60 + START_S) * 1000); }

  function showNotice(kind) {
    var key = "fts:notice:" + kind;
    try { if (sessionStorage.getItem(key)) return; sessionStorage.setItem(key, "1"); } catch (e) {}
    var ms = readMs(noticeText), secs = Math.ceil(ms / 1000);
    var box = document.createElement("div");
    box.className = "cr-notice"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "Copyright notice");
    box.innerHTML = '<div class="crn-card"><div class="cr-badge" aria-hidden="true">©</div>' +
      '<h3>Before you ' + (kind === "test" ? "start the test" : "read the notes") + '</h3><p>' + noticeText + '</p>' +
      '<div class="crn-bar"><i style="animation-duration:' + ms + 'ms"></i></div>' +
      '<div class="crn-foot"><span class="crn-left">Closes in <b>' + secs + '</b> s</span><button type="button" class="crn-ok">I understand</button></div></div>';
    document.body.appendChild(box); document.body.classList.add("notice-open");
    var left = box.querySelector(".crn-left b"), t0 = Date.now(), done = false;
    var tick = setInterval(function () { var r = Math.max(0, Math.ceil((ms - (Date.now() - t0)) / 1000)); left.textContent = r; }, 250);
    function close() { if (done) return; done = true; clearInterval(tick); clearTimeout(auto); box.classList.add("out"); document.body.classList.remove("notice-open"); setTimeout(function () { box.remove(); }, 300); }
    var auto = setTimeout(close, ms);
    box.querySelector(".crn-ok").addEventListener("click", close);
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { close(); document.removeEventListener("keydown", k); } });
  }

  // Pages marked data-wait keep the notices hidden until their content has loaded (no flash),
  // then call FTS.ready(kind) to reveal them and open the timed notice once per session.
  window.FTS = window.FTS || {};
  window.FTS.readingTimeMs = function () { return readMs(noticeText); };
  window.FTS.ready = function (kind) {
    if (document.body.classList.contains("page-ready")) return;
    document.body.classList.add("page-ready");
    if (kind && kind !== "none") showNotice(kind);
  };
  // The page may have finished loading before this script ran.
  function late() { var k = document.body.dataset.readyKind; if (k) window.FTS.ready(k); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", late); else late();
  // Safety net: if the page never reports ready (load error), still show the footer after a few seconds.
  window.addEventListener("load", function () { setTimeout(function () { document.body.classList.add("page-ready"); }, 6000); });
})();
