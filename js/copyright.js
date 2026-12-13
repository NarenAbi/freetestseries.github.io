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
})();
