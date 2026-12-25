// Hand-drawn figures for the GS Indian Polity & Indian History notebook (shared helpers from figs.js).
(function () {
  const { mk } = NB;
  const FILL = { blue: "#dbe6fb", red: "#fdecec", green: "#d9f3ea", orange: "#ffe7c2", purple: "#efe1fa", yellow: "#fff4c2", grey: "#eeeeee" };
  const CC = ["blue", "green", "orange", "purple", "red"];
  function box(g, x, y, w, h, label, c = "blue", size = 13, fill) { g.rect(x, y, w, h, c, { fill: fill || FILL[c] || "#fff", fillStyle: "solid", roughness: .6 }); String(label).split("\n").forEach((t, i, a) => g.text(x + w / 2, y + h / 2 + 5 + (i - (a.length - 1) / 2) * (size + 3), t, c, size, "middle", "700")); return g; }
  function chain(g, items, y, w, h, gap, x0, size = 12) { items.forEach(([t, c], i) => { const x = x0 + i * (w + gap); box(g, x, y, w, h, t, c, size); if (i < items.length - 1) g.arrow(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2, "grey"); }); }
  // timeline: items [year, label]; alternating labels above/below
  function tl(g, items, y, x0, x1, title, foot) {
    g.line(x0 - 6, y, x1 + 6, y, "black", { strokeWidth: 2 });
    const n = items.length, step = n > 1 ? (x1 - x0) / (n - 1) : 0;
    items.forEach(([yr, t], i) => { const x = x0 + i * step, c = CC[i % 5]; g.dot(x, y, c); g.text(x, y - 16, yr, c, 13, "middle", "700"); String(t).split("\n").forEach((s, k) => g.text(x, y + (i % 2 ? 46 : 26) + k * 13, s, c, 11, "middle", "700")); });
    if (title) g.text(225, 18, title, "black", 13, "middle", "700");
    if (foot) g.text(225, y + 86, foot, "red", 12, "middle", "700");
  }

  NB.add({
    pocover() { const g = mk(440, 130);
      // book of Constitution
      g.rect(20, 20, 100, 92, "blue", { fill: "#dbe6fb", fillStyle: "solid" }); g.line(34, 20, 34, 112, "blue", { strokeWidth: 2 });
      g.text(77, 56, "We, the", "blue", 12, "middle", "700"); g.text(77, 72, "people", "blue", 12, "middle", "700"); g.text(77, 98, "1950", "red", 12, "middle", "700");
      // pillar / Ashoka wheel
      g.circle(220, 52, 60, "blue"); for (let k = 0; k < 24; k++) { const a = k * Math.PI / 12; g.line(220, 52, 220 + 28 * Math.cos(a), 52 + 28 * Math.sin(a), "blue", { strokeWidth: .8 }); }
      g.rect(196, 86, 48, 24, "orange", { fill: "#ffe7c2", fillStyle: "solid" }); g.text(220, 126, "Republic", "orange", 12, "middle", "700");
      // timeline scroll
      g.rect(300, 30, 124, 70, "green", { fill: "#fff4c2", fillStyle: "solid", roughness: .8 });
      g.text(362, 50, "Indus → Guptas", "green", 11, "middle", "700"); g.text(362, 68, "Mughals → 1857", "purple", 11, "middle", "700"); g.text(362, 86, "→ 1947", "red", 12, "middle", "700");
      return g.svg; },

    poca() { const g = mk(450, 160);
      g.text(225, 18, "Constituent Assembly", "black", 13, "middle", "700");
      chain(g, [["First met\n9 Dec 1946", "blue"], ["Objectives\nResolution", "green"], ["Drafting\n29 Aug 1947", "orange"], ["Adopted\n26 Nov 1949", "purple"], ["In force\n26 Jan 1950", "red"]], 32, 78, 48, 9, 8, 11);
      g.text(80, 108, "Pres: Rajendra Prasad", "blue", 11, "middle", "700"); g.text(225, 108, "Nehru · 13 Dec 1946", "green", 11, "middle", "700"); g.text(372, 108, "Ambedkar — Drafting", "orange", 11, "middle", "700");
      g.text(225, 136, "2 years 11 months 18 days", "red", 12, "middle", "700");
      g.text(225, 154, "UK · USA · Ireland · USSR · Canada · GoI Act 1935", "grey", 11, "middle");
      return g.svg; },

    popre() { const g = mk(450, 170);
      g.rect(20, 10, 410, 150, "orange", { fill: "#fff4c2", fillStyle: "solid", roughness: .9 });
      g.text(225, 32, "WE, THE PEOPLE OF INDIA", "blue", 14, "middle", "700");
      ["Sovereign", "Socialist", "Secular", "Democratic", "Republic"].forEach((t, i) => g.text(70 + i * 77, 60, t, i === 1 || i === 2 ? "red" : "purple", 12, "middle", "700"));
      ["Justice", "Liberty", "Equality", "Fraternity"].forEach((t, i) => box(g, 36 + i * 97, 76, 88, 30, t, CC[i], 12));
      g.text(225, 128, "red words + 'integrity' — 42nd Amendment 1976", "red", 12, "middle", "700");
      g.text(225, 148, "key-note (Barker) · horoscope (Munshi)", "grey", 11, "middle");
      return g.svg; },

    pofr() { const g = mk(450, 170);
      const R = [["Equality", "14–18", "blue"], ["Freedom", "19–22", "green"], ["Exploitation", "23–24", "orange"], ["Religion", "25–28", "purple"], ["Culture &\nEducation", "29–30", "red"], ["Remedies", "32", "blue"]];
      R.forEach(([t, a, c], i) => { const x = 10 + i * 73; box(g, x, 30, 66, 48, t, c, 11); g.text(x + 33, 98, "Art " + a, c, 12, "middle", "700"); });
      g.text(225, 18, "Part III · Articles 12–35 · six rights", "black", 13, "middle", "700");
      g.text(225, 130, "Art 32 = heart and soul (Ambedkar)", "red", 12, "middle", "700");
      g.text(225, 152, "property: removed 1978 (44th) → Art 300A", "purple", 12, "middle", "700");
      return g.svg; },

    podp() { const g = mk(450, 150);
      box(g, 14, 20, 190, 70, "Directive Principles\nPart IV · Art 36–51\nIreland · not enforceable", "green", 12);
      box(g, 246, 20, 190, 70, "Fundamental Duties\nPart IV-A · Art 51A\nUSSR · 42nd (1976)", "orange", 12);
      g.text(110, 112, "goal: welfare state", "green", 12, "middle", "700"); g.text(340, 112, "10 + 1 (86th) = 11", "orange", 12, "middle", "700");
      g.text(225, 140, "FR = rights of citizens · DPSP = duties of the State", "purple", 12, "middle", "700");
      return g.svg; },

    poexec() { const g = mk(450, 170);
      box(g, 165, 10, 120, 38, "President\n(nominal)", "blue", 12);
      g.arrow(225, 50, 225, 66, "grey"); box(g, 150, 68, 150, 38, "Prime Minister\n(real head)", "red", 12);
      g.arrow(225, 108, 225, 122, "grey"); box(g, 130, 124, 190, 34, "Council of Ministers", "green", 12);
      g.text(70, 30, "VP = RS Chairman", "purple", 11, "middle", "700"); g.text(70, 90, "AG · Art 76", "orange", 11, "middle", "700");
      g.text(380, 30, "Art 52–62", "blue", 11, "middle", "700"); g.text(380, 90, "Art 74 · 75", "red", 11, "middle", "700"); g.text(380, 145, "answer to Lok Sabha", "green", 11, "middle", "700");
      return g.svg; },

    popar() { const g = mk(450, 170);
      box(g, 165, 8, 120, 32, "President", "purple", 12);
      g.arrow(205, 42, 110, 62, "grey"); g.arrow(245, 42, 340, 62, "grey");
      box(g, 20, 64, 180, 54, "Lok Sabha\n543 · 25 yrs · 5 yr term", "green", 12); box(g, 250, 64, 180, 54, "Rajya Sabha\n238 + 12 · 30 yrs · permanent", "red", 12);
      g.text(110, 138, "Money Bill starts here", "green", 11, "middle", "700"); g.text(340, 138, "holds Money Bill 14 days", "red", 11, "middle", "700");
      g.text(225, 162, "deadlock (ordinary Bill) → joint sitting · Art 108", "blue", 12, "middle", "700");
      return g.svg; },

    postate() { const g = mk(450, 150);
      box(g, 20, 20, 120, 44, "Governor\nArt 155", "purple", 12); g.arrow(142, 42, 168, 42, "grey");
      box(g, 170, 20, 120, 44, "CM + Council\nArt 163/164", "red", 12); g.arrow(292, 42, 318, 42, "grey");
      box(g, 320, 20, 120, 44, "Assembly\n(TN 234)", "green", 12);
      g.text(80, 90, "appointed by President", "purple", 11, "middle", "700"); g.text(230, 90, "responsible to Assembly", "red", 11, "middle", "700"); g.text(380, 90, "real power", "green", 11, "middle", "700");
      g.text(225, 128, "Councils in 6 States · TN Council abolished 1986", "blue", 12, "middle", "700");
      return g.svg; },

    pojud() { const g = mk(450, 160);
      box(g, 150, 10, 150, 40, "Supreme Court\n34 judges · 65", "blue", 12);
      g.arrow(225, 52, 225, 70, "grey"); box(g, 150, 72, 150, 38, "High Courts · 62", "green", 12);
      g.arrow(225, 112, 225, 126, "grey"); box(g, 150, 128, 150, 28, "Subordinate courts", "orange", 12);
      g.text(70, 30, "Art 131 original", "red", 11, "middle", "700"); g.text(70, 48, "Art 32 writs", "red", 11, "middle", "700"); g.text(70, 66, "Art 143 advisory", "red", 11, "middle", "700");
      g.text(380, 30, "guardian of the", "purple", 11, "middle", "700"); g.text(380, 46, "Constitution", "purple", 11, "middle", "700"); g.text(380, 92, "Art 226 writs", "green", 11, "middle", "700");
      return g.svg; },

    popri() { const g = mk(450, 170);
      const L = [["Zilla Parishad (district)", "red", 200], ["Panchayat Samiti (block)", "orange", 250], ["Village Panchayat", "green", 300], ["Gram Sabha (all voters)", "blue", 350]];
      L.forEach(([t, c, w], i) => box(g, 225 - w / 2, 12 + i * 36, w, 30, t, c, 12));
      g.text(225, 164, "73rd Amendment · in force 24 April 1993 · 29 subjects", "purple", 12, "middle", "700");
      g.text(40, 30, "top", "grey", 11, "middle"); g.text(40, 130, "base", "grey", 11, "middle"); g.arrow(40, 120, 40, 40, "grey");
      return g.svg; },

    polists() { const g = mk(450, 160);
      box(g, 10, 20, 130, 70, "Union List\n100", "blue", 13); box(g, 160, 20, 130, 70, "Concurrent\n52", "purple", 13); box(g, 310, 20, 130, 70, "State List\n61", "green", 13);
      g.text(75, 108, "defence, banking", "blue", 11, "middle", "700"); g.text(225, 108, "education, forests", "purple", 11, "middle", "700"); g.text(375, 108, "police, health", "green", 11, "middle", "700");
      g.text(225, 134, "conflict → Union law prevails (Art 254)", "red", 12, "middle", "700");
      g.text(225, 152, "Seventh Schedule · residuary powers with Union", "grey", 11, "middle");
      return g.svg; },

    poelec() { const g = mk(450, 150);
      box(g, 160, 12, 130, 40, "ECI · Art 324", "blue", 12);
      g.arrow(225, 54, 225, 66, "grey"); box(g, 120, 68, 210, 28, "CEC + 2 Election Commissioners", "green", 12);
      g.text(225, 118, "CEO (State) → DEO (district) → ERO / RO", "purple", 12, "middle", "700");
      g.text(225, 140, "voting age 18 (61st, 1988) · EVM 1998 · VVPAT 2013", "red", 11, "middle", "700");
      return g.svg; },

    porti() { const g = mk(450, 160);
      const B = [["Lokpal\n2013", "blue"], ["RTI\n2005", "green"], ["CVC\n1964", "orange"], ["NHRC\n1993", "purple"], ["Consumer\n1986 / 2019", "red"]];
      B.forEach(([t, c], i) => { const x = 46 + i * 89; g.circle(x, 62, 76, c, { fill: FILL[c], fillStyle: "solid" }); String(t).split("\n").forEach((s, k) => g.text(x, 58 + k * 16, s, c, 12, "middle", "700")); });
      g.text(225, 124, "transparency · accountability · rights", "red", 12, "middle", "700");
      g.text(225, 146, "RTI reply 30 days (48 hours if life or liberty)", "grey", 11, "middle");
      return g.svg; },

    hiindus() { const g = mk(450, 170);
      // citadel + lower town grid
      g.rect(30, 30, 110, 70, "orange", { fill: "#ffe7c2", fillStyle: "solid" }); g.text(85, 70, "Citadel", "orange", 13, "middle", "700");
      g.rect(170, 40, 160, 90, "blue", { fill: "#eef4ff", fillStyle: "solid" });
      for (let i = 1; i < 4; i++) g.line(170 + i * 40, 40, 170 + i * 40, 130, "blue", { strokeWidth: 1 }); for (let j = 1; j < 3; j++) g.line(170, 40 + j * 30, 330, 40 + j * 30, "blue", { strokeWidth: 1 });
      g.text(250, 148, "Lower town · grid streets", "blue", 12, "middle", "700");
      g.rect(360, 60, 70, 40, "green", { fill: "#d9f3ea", fillStyle: "solid" }); g.text(395, 85, "Bath", "green", 12, "middle", "700");
      g.text(85, 120, "west · raised", "orange", 11, "middle"); g.text(395, 120, "Mohenjodaro", "green", 11, "middle", "700");
      g.text(225, 18, "planned cities · burnt bricks · covered drains", "red", 12, "middle", "700");
      return g.svg; },

    higupta() { const g = mk(450, 150); tl(g, [["320", "Chandragupta I"], ["335", "Samudragupta\n'Napoleon'"], ["375", "Chandragupta II\nsilver coins"], ["415", "Kumaragupta\nNalanda"], ["455", "Skandagupta\nHuns"]], 60, 40, 410, "Gupta age · CE", "Golden age: Aryabhata · Kalidasa"); return g.svg; },

    hisultan() { const g = mk(450, 150); tl(g, [["1206", "Slave"], ["1290", "Khalji"], ["1320", "Tughlaq"], ["1414", "Sayyid"], ["1451", "Lodi"], ["1526", "Panipat I"]], 60, 34, 416, "Delhi Sultanate", "Some Kings Take Sweet Lassi"); return g.svg; },

    hivija() { const g = mk(450, 160);
      box(g, 14, 20, 190, 50, "Vijayanagar 1336\nHarihara & Bukka", "orange", 12); box(g, 246, 20, 190, 50, "Bahmani 1347\nHasan Gangu", "green", 12);
      g.text(110, 90, "Sangama → Saluva → Tuluva → Aravidu", "orange", 10, "middle", "700"); g.arrow(340, 74, 340, 96, "grey"); g.text(340, 110, "5 Deccan Sultanates", "green", 11, "middle", "700");
      g.arrow(110, 98, 210, 132, "red"); g.arrow(340, 116, 240, 132, "red");
      g.text(225, 150, "Talikota 1565", "red", 14, "middle", "700");
      return g.svg; },

    himughal() { const g = mk(450, 150); tl(g, [["1526", "Babur"], ["1556", "Akbar"], ["1605", "Jahangir"], ["1628", "Shah Jahan"], ["1658", "Aurangzeb"], ["1674", "Shivaji\nChhatrapati"]], 60, 34, 416, "Mughals & Marathas", "Panipat 1526 · 1556 · 1761"); return g.svg; },

    hi1857() { const g = mk(450, 150); tl(g, [["29 Mar", "Mangal Pandey"], ["8 Apr", "hanged"], ["10 May", "Meerut"], ["1858", "Crown rule"]], 60, 50, 400, "Revolt of 1857", "Delhi · Kanpur · Lucknow · Jhansi"); return g.svg; },

    hirenai() { const g = mk(450, 150); tl(g, [["1828", "Brahmo\nSamaj"], ["1875", "Arya Samaj ·\nTheosophy"], ["1882", "Adyar"], ["1897", "Ramakrishna\nMission"], ["1905", "Servants of\nIndia"]], 60, 40, 410, "National renaissance", "reason · reform · pride"); return g.svg; },

    hiinc() { const g = mk(450, 150); tl(g, [["1885", "INC Bombay\n72"], ["1905", "Bengal\npartition"], ["1906", "Muslim\nLeague"], ["1911", "Durbar"], ["1916", "Lucknow Pact\nHome Rule"]], 60, 40, 410, "Moderates → Extremists", "prayer, petition → Swadeshi, boycott"); return g.svg; },

    higandhi() { const g = mk(450, 150); tl(g, [["1915", "return"], ["1917", "Champaran"], ["1919", "Jallianwala"], ["1920", "Non-Coop."], ["1930", "Dandi"], ["1942", "Quit India"]], 60, 34, 416, "Gandhian era", "truth + non-violence = satyagraha"); return g.svg; },

    hipart() { const g = mk(450, 150); tl(g, [["1942", "Cripps"], ["1945", "Wavell ·\nSimla"], ["1946", "Cabinet\nMission"], ["3 Jun 1947", "Mountbatten"], ["15 Aug 1947", "Freedom"]], 60, 40, 410, "Road to 1947", "then Patel integrates 560+ States"); return g.svg; },

    hileaders() { const g = mk(450, 160);
      const L = [["Gandhi", "Harijan"], ["Ambedkar", "Mooknayak"], ["Nehru", "Discovery"], ["Azad", "Al-Hilal"], ["Bose", "INA"], ["Tagore", "Gitanjali"]];
      L.forEach(([n, f], i) => { const x = 40 + i * 74, c = CC[i % 5]; g.circle(x, 52, 60, c, { fill: FILL[c], fillStyle: "solid" }); g.circle(x, 42, 18, c); g.line(x - 14, 68, x + 14, 68, c, { strokeWidth: 2 }); g.text(x, 104, n, c, 12, "middle", "700"); g.text(x, 122, f, "black", 11, "middle"); });
      g.text(225, 152, "title · paper · book · organisation · slogan", "red", 12, "middle", "700");
      return g.svg; },

    hiculture() { const g = mk(450, 160);
      g.circle(225, 72, 100, "red", { fill: "#fdecec", fillStyle: "solid" }); g.text(225, 68, "India", "red", 16, "middle", "700"); g.text(225, 86, "unity", "red", 12, "middle", "700");
      const P = [["race", 80, 30, "blue"], ["language", 370, 30, "green"], ["religion", 70, 118, "orange"], ["custom", 380, 118, "purple"]];
      P.forEach(([t, x, y, c]) => { box(g, x - 50, y - 16, 100, 30, t, c, 12); g.arrow(x + (x < 225 ? 52 : -52), y, x < 225 ? 178 : 272, y < 72 ? 52 : 96, "grey"); });
      g.text(225, 152, "unity in diversity · secular State · social harmony", "purple", 12, "middle", "700");
      return g.svg; },

    pofs() { const g = mk(440, 70);
      ["1950", "Art 32", "42nd", "73rd", "1526", "1857", "1885", "1947"].forEach((s, i) => { const c = ["blue", "red", "purple", "green", "orange", "red", "blue", "green"][i]; g.circle(30 + i * 54, 35, 48, c, { fill: "#fff", fillStyle: "solid" }); g.text(30 + i * 54, 40, s, c, 11, "middle", "700"); });
      return g.svg; }
  });
})();
