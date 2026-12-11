"""Convert one of the author's single-page TNPSC mock tests into a data/<id>.js file.

Usage:
  python3 tools/convert-mock-page.py SOURCE.html TEST_ID "Subject name" "CODE" OUT.js
e.g.
  python3 tools/convert-mock-page.py emf02.html tnpsc-ae-emf-02 "Electric and Magnetic Fields" EMF-02 data/tnpsc-ae-emf-02.js

The page keeps its questions in `var Q = [...]` with fields q (question), o (options),
a (answer index) and s (solution: text or a list of lines). Text may use _{x} for
subscripts and ^{x} for superscripts, which become <sub>/<sup> here.
"""
import html, json, re, sys
from collections import Counter

src_path, test_id, subject, code, out_path = sys.argv[1:6]
src = open(src_path, encoding="utf-8").read()
Q = json.loads(re.search(r"var Q = (\[.*?\]);\n", src, re.S).group(1))
duration = int(re.search(r"var DURATION = (\d+)", src).group(1)) // 60
mark = float(re.search(r"MARK = ([\d.]+)", src).group(1))

def rich(s):
    s = html.escape(s, quote=False).replace("\n", "<br>")
    return re.sub(r"([_^])\{([^}]*)\}", lambda m: f"<{'sub' if m[1] == '_' else 'sup'}>{m[2]}</{'sub' if m[1] == '_' else 'sup'}>", s)

def lines(s):
    """Solution lines -> HTML. Items may be text, {"row": [...]} (a Routh-array row:
    consecutive rows become one table) or {"fig": dataURI} (a figure)."""
    parts, rows = [], []
    def flush():
        if rows:
            width = max(len(r) for r in rows)
            body = "".join("<tr>" + "".join(f"<td>{rich(c)}</td>" for c in r) + "<td></td>" * (width - len(r)) + "</tr>" for r in rows)
            parts.append(f'<table class="routh">{body}</table>')
            rows.clear()
    for x in (s if isinstance(s, list) else [s]):
        if isinstance(x, str):
            flush(); parts.append(rich(x) + "<br>")
        elif "row" in x:
            rows.append(x["row"])
        elif "fig" in x:
            flush(); parts.append(f'<img class="sol-fig" src="{check_img(x["fig"])}" alt="Figure for the solution">')
        else:
            raise ValueError(f"unknown solution item {x!r}")
    flush()
    out = "".join(parts)
    return out[:-4] if out.endswith("<br>") else out

def check_img(uri):
    import base64
    m = re.fullmatch(r"data:image/(png|jpeg|gif|webp);base64,([A-Za-z0-9+/=]+)", uri)
    assert m, "unexpected image format"
    raw = base64.b64decode(m[2], validate=True)
    assert raw[:8] == b"\x89PNG\r\n\x1a\n" or m[1] != "png", "PNG data is damaged"
    return uri

for i, q in enumerate(Q):
    assert isinstance(q["q"], str) and len(q["o"]) == 4 and q["a"] in (0, 1, 2, 3), i + 1
    assert set(q) <= {"q", "o", "a", "s", "f"}, (i + 1, set(q))
qs = []
for q in Q:
    item = {"type": "mcq", "marks": mark, "text": rich(q["q"]), "options": [rich(o) for o in q["o"]],
            "answer": q["a"], "explanation": lines(q["s"])}
    if q.get("f"):
        item["figures"] = [check_img(u) for u in q["f"]]
    qs.append(item)
total = len(Q) * mark
data = {
    "id": test_id, "exam": "TNPSC AE",
    "title": f"TNPSC AE Electrical – {subject} Mock Test {code}",
    "duration": duration, "negativeFraction": 0, "answerNotKnown": True,
    "instructions": [
        f"{len(Q)} questions on {subject}. Each question carries 1½ marks (total {total:g} marks).",
        "Each question has five options, (A) to (E). Choose (E) Answer not known if you do not know the answer.",
        "There is no negative marking for wrong answers.",
        "The timer keeps running even if you close the page. The test submits itself when the time is over.",
        "Your marks, the answer key and the solutions appear after you submit."],
    "sections": [{"name": subject, "questions": qs}]}
with open(out_path, "w", encoding="utf-8") as f:
    f.write(f"// TNPSC AE (Electrical) Mock Test {code}: {subject}. Converted from the author's mock test page.\n")
    f.write(f'(window.TEST_DATA = window.TEST_DATA || {{}})["{test_id}"] = ' + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
print(f"{sum(1 for q in qs if 'figures' in q)} questions with figures;", end=" ")
print(f"{len(Q)} questions, {duration} min, {total:g} marks, answers", dict(Counter('ABCD'[q['a']] for q in Q)))
