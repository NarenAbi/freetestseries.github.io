# Builds the 40-day General Studies daily test series:
#   data/tnpsc-gs-day01.js … day40.js  (30 questions · 45 marks · 30 minutes each)
#   data/gs-index.js                    (window.GS_INDEX: units, weightage and the 40-day plan)
# Each day = 10 Aptitude + 5 Reasoning + 15 questions from that day's General Studies topic.
# Questions are TNPSC previous-year questions (written cleanly in English), kept in topic pools tools/gs/<unit>_NN.py:
#   Q(question, [A, B, C, D], "B", explanation, y=2024)      unit files: A (aptitude), R (reasoning), E, T, P, H, G, S
# Pools are filled into the days in order, most recent years first. `y` is for our own record only (never shown).
# y=0 marks NEW practice questions in the same style (tools/gen-gs-practice.py and hand-written *_5N.py files); they come after all PYQs.
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• fact" lines -> "Also know" box.
# Usage: python3 tools/gen-gs-daily.py data
import json, re, html, sys, os, glob
from collections import Counter

# ---------- units, weightage and the 40-day rotation ----------
UNITS = [
  dict(key="A", name="Aptitude", short="Aptitude", icon="🧮", tone="y",
       plan="10 questions every day · simplification, percentage, HCF & LCM, ratio, interest, area, volume, time & work"),
  dict(key="R", name="Reasoning", short="Reasoning", icon="🧩", tone="p",
       plan="5 questions every day · number series, alpha-numeric, puzzles, dice, visual and logical reasoning"),
  dict(key="E", name="Indian Economy & Development Administration in Tamil Nadu", short="Economy & TN Admin", icon="📈", tone="t", days=11,
       plan="11 days · planning, RBI, budget & GST, agriculture, industry, TN development, welfare schemes and e-governance"),
  dict(key="T", name="History, Culture, Heritage & Socio-Political Movements in Tamil Nadu", short="Tamil Nadu History", icon="🛕", tone="o", days=10,
       plan="10 days · Sangam age, Thirukkural, Tamil literature, freedom struggle, Justice Party, Self-Respect and Dravidian movements"),
  dict(key="P", name="Indian Polity", short="Indian Polity", icon="⚖️", tone="b", days=8,
       plan="8 days · Constitution, rights and duties, Union and State governments, judiciary, local bodies, Lokpal, RTI"),
  dict(key="H", name="History, Culture of India & Indian National Movement", short="Indian History", icon="🏛️", tone="r", days=5,
       plan="5 days · ancient and medieval India, renaissance, national movement and its leaders, Indian culture"),
  dict(key="G", name="Geography of India", short="Geography", icon="🌏", tone="g", days=3,
       plan="3 days · physical features, monsoon, rivers, soils, minerals, population, disasters, environment"),
  dict(key="S", name="General Science", short="General Science", icon="🔬", tone="k", days=3,
       plan="3 days · physics, chemistry and biology in daily life, health, environment"),
]
SEQ = "ETPHETGPSETHPETEPTGEHSTPETEPHTEPGSTEHPTE"   # smooth weighted rotation (E11 T10 P8 H5 G3 S3)
FOCUS = {
  "E": ["Nature of the Indian economy, Five-Year Plans, Planning Commission and NITI Aayog",
        "Reserve Bank of India, banking and monetary policy",
        "Fiscal policy, budget, sources of revenue, Finance Commission and GST",
        "Agriculture, land reforms and science and technology in farming",
        "Industrial growth, employment and rural welfare programmes",
        "Population, poverty, education, health and other social issues",
        "Human development in Tamil Nadu and how it compares with India",
        "Welfare schemes, reservation policy and social justice in Tamil Nadu",
        "Economy and geography of Tamil Nadu and its achievements",
        "e-Governance, public delivery and general administration in Tamil Nadu",
        "Economy and Tamil Nadu development — mixed revision"],
  "T": ["Sangam age — society, polity and archaeological discoveries",
        "Thirukkural — its message, values and relevance",
        "Pallavas, Cholas, Pandyas and the heritage of Tamil Nadu",
        "Tamil literature from the Sangam age to modern times",
        "Early revolts against British rule in Tamil Nadu",
        "Tamil Nadu in the freedom struggle and the role of women",
        "Justice Party and the non-Brahmin movement",
        "Self-Respect Movement and Thanthai Periyar",
        "Dravidian movement, Perarignar Anna and social reformers",
        "Tamil Nadu history and culture — mixed revision"],
  "P": ["Making of the Constitution, Preamble and salient features",
        "Citizenship and Fundamental Rights",
        "Directive Principles, Fundamental Duties and amendments",
        "Union Executive — President, Vice-President, Prime Minister",
        "Union Legislature — Parliament",
        "State government, Union Territories and Centre–State relations",
        "Judiciary, elections and local government (Panchayat Raj)",
        "Lokpal, RTI, human rights, consumer protection and constitutional bodies"],
  "H": ["Indus Valley civilisation to the Guptas",
        "Delhi Sultans, Mughals, Marathas, Vijayanagar and Bahmani kingdoms",
        "National renaissance and early uprisings against British rule",
        "Indian National Congress and the Gandhian era",
        "Leaders of the freedom struggle, revolutionary movements and Indian culture"],
  "G": ["Location, physical features, rivers, monsoon and climate of India",
        "Soils, minerals, forests, wildlife, agriculture and transport",
        "Population, tribes, disasters, pollution and climate change"],
  "S": ["Physics in everyday life — motion, light, sound, heat and electricity",
        "Chemistry in everyday life — elements, acids, salts and materials",
        "Biology — the human body, health, diseases, genetics and ecology"],
}
assert len(SEQ) == 40 and all(SEQ.count(k) == u["days"] for u in UNITS if "days" in u for k in [u["key"]])

def plan():
    seen, days = Counter(), []
    for i, k in enumerate(SEQ):
        u = next(x for x in UNITS if x["key"] == k)
        days.append(dict(day=i + 1, id="tnpsc-gs-day%02d" % (i + 1), unit=k, topic=u["name"], focus=FOCUS[k][seen[k]]))
        seen[k] += 1
    return days

# ---------- question pools ----------
def load_pools(here):
    pools = {}
    for path in sorted(glob.glob(os.path.join(here, "gs", "[A-Z]_*.py"))):
        unit = os.path.basename(path)[0]
        def Q(q, opts, ans, e, y=0, _u=unit, _f=os.path.basename(path)):
            pools.setdefault(_u, []).append(dict(q=q, opts=opts, ans=ans, e=e, y=y, f=_f))
        exec(open(path, encoding="utf-8").read(), {"Q": Q})
    for k in pools: pools[k].sort(key=lambda q: -q["y"])      # stable: recent papers first
    return pools

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'([_^])\{([^}]*)\}', lambda m: ('<sub>%s</sub>' if m.group(1) == '_' else '<sup>%s</sup>') % m.group(2), s)
    return re.sub(r'==(.+?)==', r'<mark class="key">\1</mark>', s)
def rich(s): return inline(s).replace("\n", "<br>")
def expl(s):
    body, pts = [], []
    for line in s.split("\n"):
        if line.startswith("• "): pts.append(line[2:])
        elif line.startswith("Tip: "): body.append('<span class="tip">💡 Tip: %s</span>' % inline(line[5:]))
        else: body.append(inline(line))
    out = "<br>".join(body).replace("</span><br>", "</span>")
    if pts:
        out += '<div class="pts"><b>📚 Also know</b><ul>' + "".join("<li>%s</li>" % inline(p) for p in pts) + "</ul></div>"
    return out

FROZEN = 17   # days already published with previous-year questions only
norm = lambda t: re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

def main(outdir):
    days = plan()
    here = os.path.dirname(os.path.abspath(__file__))
    pools = load_pools(here)
    take = {k: 0 for k in "ARESTPHG"}
    def pull(k, n):
        got = pools.get(k, [])[take[k]: take[k] + n]
        take[k] += len(got); return got
    seen = {}
    totals = Counter()
    for d in days:
        apt, rea, top = pools.get("A", [])[take["A"]:], pools.get("R", [])[take["R"]:], pools.get(d["unit"], [])[take[d["unit"]]:]
        # Days 1–17 went live with real past-paper questions only; keep them exactly as students saw them.
        nr = min(5, len([q for q in rea if q["y"] > 0]) if d["day"] <= FROZEN else len(rea)); na = 15 - nr
        d["ready"] = len(apt) >= na and len(top) >= 15
        if not d["ready"]: continue
        qs = [dict(q, sec="A") for q in pull("A", na)] + [dict(q, sec="R") for q in pull("R", nr)] + [dict(q, sec="T") for q in pull(d["unit"], 15)]
        for q in qs:
            k = norm(q["q"]) + "|" + norm(" ".join(q["opts"]))
            assert k not in seen, ("repeat", d["day"], seen.get(k), q["q"][:70])
            seen[k] = d["day"]
            assert len(q["opts"]) == 4 and len(set(q["opts"])) == 4, (q["f"], q["q"][:60])
            assert q["ans"] in "ABCD" and len(q["ans"]) == 1, (q["f"], q["q"][:60])
            assert "==" in q["e"] and "• " in q["e"], ("explanation needs ==answer== and • facts", q["f"], q["q"][:60])
        u = next(x for x in UNITS if x["key"] == d["unit"])
        order = [("A", "🧮 Aptitude"), ("R", "🧩 Reasoning"), ("T", "%s %s" % (u["icon"], u["short"]))]
        order = [o for o in order if any(q["sec"] == o[0] for q in qs)]
        sections = []
        for key, name in order:
            items = [dict(type="mcq", marks=1.5, text=rich(q["q"]), options=[rich(o) for o in q["opts"]],
                          answer="ABCD".index(q["ans"]), explanation=expl(q["e"])) for q in qs if q["sec"] == key]
            sections.append({"name": name, "questions": items})
            totals[key if key != "T" else d["unit"]] += len(items)
        title = "General Studies · Day %d – %s" % (d["day"], u["short"])
        test = {
          "id": d["id"], "exam": "TNPSC General Studies", "title": title, "duration": 30,
          "negativeFraction": 0, "answerNotKnown": True,
          "instructions": [
            "Day %d of your 40-day General Studies journey. Today's topic: %s — %s." % (d["day"], u["name"], d["focus"]),
            ("30 questions · 45 marks · 30 minutes: %d Aptitude, %d Reasoning and 15 %s questions, all from previous TNPSC papers." % (15 - nr, nr, u["short"])
             if all(q["y"] for q in qs) else
             "30 questions · 45 marks · 30 minutes: %d Aptitude, %d Reasoning and 15 %s questions — previous TNPSC questions together with new practice questions set in the same exam pattern." % (15 - nr, nr, u["short"])),
            "Each question carries 1½ marks. There is no negative marking. Each question has options (A) to (D) and (E) Answer not known.",
            "This test is made to teach you. After submitting, read every solution — even for the questions you got right — and note the new facts you learn.",
            "Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
          ],
          "sections": sections
        }
        out = ("// TNPSC General Studies – 40-day daily test series, Day %d (%s).\n" % (d["day"], u["short"])
               + "// Generated by tools/gen-gs-daily.py; edit tools/gs/day%02d.py, not this file.\n" % d["day"]
               + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % d["id"]
               + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
        open(os.path.join(outdir, d["id"] + ".js"), "w", encoding="utf-8").write(out)
        d["mix"] = [15 - nr, nr]
        print(d["id"], u["short"], "answers", dict(sorted(Counter(q["ans"] for q in qs).items())))
    units = []
    for u in UNITS:
        x = {k: u[k] for k in ("key", "name", "short", "icon", "tone", "plan")}
        x["total"] = 400 if u["key"] == "A" else 200 if u["key"] == "R" else 15 * u["days"]
        units.append(x)
    idx = {"units": units, "days": [{k: d[k] for k in ("day", "id", "unit", "topic", "focus", "ready", "mix") if k in d} for d in days]}
    open(os.path.join(outdir, "gs-index.js"), "w", encoding="utf-8").write(
        "// General Studies 40-day plan. Generated by tools/gen-gs-daily.py.\nwindow.GS_INDEX = "
        + json.dumps(idx, ensure_ascii=False, indent=1) + ";\n")
    print("ready days:", sum(d["ready"] for d in days), "questions:", len(seen))
    # keep the Tamil versions (tools/gs/ta/) in the regenerated files
    import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "gs-ta.py"), "merge", outdir], check=True)

if __name__ == "__main__":
    main(sys.argv[1])
