# Builds the 4 General Studies FULL MOCK TESTS (exam pattern: 100 questions · 150 marks · 90 minutes):
#   data/tnpsc-gs-mock01.js … mock04.js   and   data/gs-mocks.js (window.GS_MOCKS, read by gs.html)
# Pattern of every mock (Part B + Part C of the syllabus):
#   General Science 5 · Geography 5 · Indian History 10 · Indian Polity 15 · Economy & TN Admin 20 · TN History 20
#   Aptitude 15 · Reasoning 10
# Questions are NEVER repeated from the 40 daily tests (checked against data/tnpsc-gs-day*.js) or between mocks.
# Sources, in order: previous-year questions not used in the daily tests (tools/gs/<U>_NN.py), then NEW questions in
# tools/gs/mock/ (hand-written P_M, E_M*, T_M*, R_D; generated A_Mn, R_Mn by `tools/gen-gs-practice.py mock`).
# Usage: python3 tools/gen-gs-mock.py data
import json, os, re, sys, glob, random, importlib.util
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("gsdaily", os.path.join(HERE, "gen-gs-daily.py"))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)

PATTERN = [("S", 5), ("G", 5), ("H", 10), ("P", 15), ("E", 20), ("T", 20), ("A", 15), ("R", 10)]
N = 4
norm = lambda t: re.sub(r"[^a-z0-9]+", " ", re.sub(r"<[^>]+>", " ", t).lower()).strip()

def load(path):
    out = []
    def Q(q, opts, ans, e, y=0): out.append(dict(q=q, opts=list(opts), ans=ans, e=e, y=y, f=os.path.basename(path)))
    exec(open(path, encoding="utf-8").read(), {"Q": Q})
    return out

def main(outdir):
    # questions already used in the 40 daily tests
    used = set()
    for f in glob.glob(os.path.join(outdir, "tnpsc-gs-day*.js")):
        s = open(f, encoding="utf-8").read()
        for sec in json.loads(s[s.index("] = ") + 4: s.rstrip().rindex(";")])["sections"]:
            for q in sec["questions"]: used.add(norm(q["text"]))
    assert len(used) > 1000, "daily tests not found"
    pools = D.load_pools(HERE)
    left = {k: [q for q in v if norm(D.rich(q["q"])) not in used] for k, v in pools.items()}

    mockdir = os.path.join(HERE, "gs", "mock")
    hand = {u: [] for u in "PETR"}
    for u, files in (("P", ["P_M.py"]), ("E", ["E_M1.py", "E_M2.py"]), ("T", ["T_M1.py", "T_M2.py"])):
        for fn in files: hand[u] += load(os.path.join(mockdir, fn))
    dice = load(os.path.join(mockdir, "R_D.py"))
    rng = random.Random(4040)
    for q in [q for u in "PET" for q in hand[u]] + dice:     # hand-written: correct answer was written first
        assert q["ans"] == "A", (q["f"], q["q"][:50])
        q["shuffle"] = True

    mocks = [{k: [] for k, _ in PATTERN} for _ in range(N)]
    for k, n in PATTERN:
        if k in "AR":
            for m in range(N):
                got = load(os.path.join(mockdir, "%s_M%d.py" % (k, m + 1)))
                if k == "R": got = got[:7] + [dice[m]] + got[7:]
                mocks[m][k] = got
            continue
        cand = left.get(k, []) + hand.get(k, [])
        assert len(cand) >= n * N, ("not enough", k, len(cand), n * N)
        for i, q in enumerate(cand[: n * N]): mocks[i % N][k].append(q)

    seen, index = {}, []
    names = {"S": "🔬 General Science", "G": "🌏 Geography", "H": "🏛️ Indian History", "P": "⚖️ Indian Polity",
             "E": "📈 Economy & TN Admin", "T": "🛕 Tamil Nadu History & Culture", "A": "🧮 Aptitude", "R": "🧩 Reasoning"}
    for m in range(N):
        pos = 0; sections = []
        letters = Counter()
        for k, n in PATTERN:
            qs = mocks[m][k]
            assert len(qs) == n, (m, k, len(qs))
            items = []
            for q in qs:
                key = norm(q["q"]) + "|" + norm(" ".join(q["opts"]))
                assert norm(D.rich(q["q"])) not in used, ("repeats a daily test", q["q"][:60])
                assert key not in seen, ("repeat inside mocks", q["q"][:60], seen[key])
                seen[key] = m + 1
                opts, ans = q["opts"], "ABCD".index(q["ans"])
                assert len(opts) == 4 and len(set(opts)) == 4, (q["f"], q["q"][:60])
                assert "==" in q["e"] and "• " in q["e"], ("explanation needs ==answer== and • facts", q["f"], q["q"][:60])
                if q.get("shuffle"):
                    p = [0, 1, 2, 3][(pos * 3 + pos // 4 + m) % 4]; pos += 1
                    rest = opts[1:]; rng.shuffle(rest)
                    opts = rest[:p] + [opts[0]] + rest[p:]; ans = p
                letters["ABCD"[ans]] += 1
                items.append(dict(type="mcq", marks=1.5, text=D.rich(q["q"]), options=[D.rich(o) for o in opts],
                                  answer=ans, explanation=D.expl(q["e"])))
            sections.append({"name": names[k], "questions": items})
        tid = "tnpsc-gs-mock%02d" % (m + 1)
        test = {
          "id": tid, "exam": "TNPSC General Studies", "title": "General Studies · Full Mock Test %d" % (m + 1),
          "duration": 90, "negativeFraction": 0, "answerNotKnown": True,
          "instructions": [
            "This full mock test is designed as per the TNPSC General Studies syllabus (Part B and Part C). It strictly follows the exam pattern and is built to give you the actual exam experience.",
            "100 questions · 150 marks · 90 minutes. General Science 5, Geography 5, Indian History 10, Indian Polity 15, Economy & TN Development Administration 20, Tamil Nadu History & Culture 20, Aptitude 15 and Reasoning 10.",
            "Each question carries 1½ marks. There is no negative marking. Each question has options (A) to (D) and (E) Answer not known.",
            "Take the four mock tests after your 40-day journey. Together they revise the most important facts, years, formulas and concepts of every unit once more — and no question repeats from the daily tests.",
            "After submitting, read every solution, including the 'Also know' points. Each one is a quick revision of that whole topic.",
            "Keep calm, be patient, read every question carefully, understand it and then give your answer. All the best!"
          ],
          "sections": sections
        }
        out = ("// TNPSC General Studies – Full Mock Test %d (100 questions, exam pattern).\n" % (m + 1)
               + "// Generated by tools/gen-gs-mock.py; edit the question pools in tools/gs/, not this file.\n"
               + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
               + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
        open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
        index.append(dict(id=tid, no=m + 1, title=test["title"], questions=100, marks=150, duration=90))
        print(tid, "answers", dict(sorted(letters.items())))
    open(os.path.join(outdir, "gs-mocks.js"), "w", encoding="utf-8").write(
        "// General Studies full mock tests. Generated by tools/gen-gs-mock.py.\nwindow.GS_MOCKS = "
        + json.dumps({"pattern": [[names[k], n] for k, n in PATTERN], "mocks": index}, ensure_ascii=False, indent=1) + ";\n")
    print("mock questions:", len(seen))
    # keep the Tamil versions (tools/gs/ta/) in the regenerated files
    import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "gs-ta.py"), "merge", outdir], check=True)

if __name__ == "__main__":
    main(sys.argv[1])
