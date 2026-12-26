# Tamil versions of the General Studies tests (40 daily tests + 4 full mocks).
#
# Tamil text lives in tools/gs/ta/<test-id>.txt, one block per question:
#   @<key>                 key = 8-char hash of the English question and its options (see qkey)
#   Q: Tamil question      (more lines may follow; a line break inside the question is kept)
#   A: Tamil option        one line per option, matched to the ENGLISH option shown in the export;
#   B: …                   write "=" to keep the English option as it is (numbers, names, symbols)
#   C: …
#   D: …
#   E: Tamil solution      same markup as the pools: ==answer==, _{x} ^{x}, "Tip: …" line, "• fact" lines
#
# Usage:
#   python3 tools/gs-ta.py export <test-id> [hints]   print the English of a test in the format above (to translate)
#   python3 tools/gs-ta.py merge data                 add q.ta = {text, options, explanation} to every GS test file
# The merge is matched by question text + option text, so it survives option shuffles and re-generation.
import sys, os, re, json, glob, html, hashlib, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
TADIR = os.path.join(HERE, "gs", "ta")
spec = importlib.util.spec_from_file_location("gsdaily", os.path.join(HERE, "gen-gs-daily.py"))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)

def strip(h): return html.unescape(re.sub(r"<[^>]+>", "", h))
def norm(t): return re.sub(r"[^a-z0-9]+", " ", strip(t).lower()).strip()
def qkey(text, options):
    return hashlib.sha1((norm(text) + "||" + "|".join(sorted(norm(o) for o in options))).encode()).hexdigest()[:8]

def osig(o): return hashlib.sha1(norm(o).encode()).hexdigest()[:3]

def to_markup(h):
    """HTML produced by gen-gs-daily (rich/expl) -> pool markup."""
    pts = []
    m = re.search(r'<div class="pts"><b>[^<]*</b><ul>(.*?)</ul></div>', h, re.S)
    if m:
        pts = re.findall(r"<li>(.*?)</li>", m.group(1), re.S); h = h[:m.start()] + h[m.end():]
    h = re.sub(r'<span class="tip">💡 Tip: (.*?)</span>', lambda m: "\nTip: " + m.group(1) + "\n", h, flags=re.S)
    def inl(s):
        s = re.sub(r'<mark class="key">(.*?)</mark>', r"==\1==", s, flags=re.S)
        s = re.sub(r"<sub>(.*?)</sub>", r"_{\1}", s); s = re.sub(r"<sup>(.*?)</sup>", r"^{\1}", s)
        s = s.replace("<br>", "\n")
        return html.unescape(re.sub(r"<[^>]+>", "", s))
    lines = [l.strip() for l in inl(h).split("\n")]
    lines = [l for l in lines if l] + ["• " + inl(p).strip() for p in pts]
    return "\n".join(lines)

def tests(datadir):
    for f in sorted(glob.glob(os.path.join(datadir, "tnpsc-gs-day*.js")) + glob.glob(os.path.join(datadir, "tnpsc-gs-mock*.js"))):
        s = open(f, encoding="utf-8").read()
        a = s.index("] = ") + 4; b = s.rstrip().rindex(";")
        yield f, s[:a], json.loads(s[a:b])

# ---------- Tamil rendering ----------
def expl_ta(s):
    body, pts = [], []
    for line in s.split("\n"):
        line = line.rstrip()
        if not line: continue
        if line.startswith("• "): pts.append(line[2:])
        elif line.startswith(("Tip: ", "குறிப்பு: ")):
            body.append('<span class="tip">💡 குறிப்பு: %s</span>' % D.inline(line.split(": ", 1)[1]))
        else: body.append(D.inline(line))
    out = "<br>".join(body).replace("</span><br>", "</span>")
    if pts:
        out += '<div class="pts"><b>📚 இதையும் அறிக</b><ul>' + "".join("<li>%s</li>" % D.inline(p) for p in pts) + "</ul></div>"
    return out

def load_ta():
    recs = {}
    for f in sorted(glob.glob(os.path.join(TADIR, "*.txt"))):
        cur, field = None, None
        for raw in open(f, encoding="utf-8").read().split("\n"):
            if raw.startswith("@"):
                parts = raw[1:].split()
                k = parts[0]; sig = parts[1].split(",") if len(parts) > 1 and "," in parts[1] else None
                assert k not in recs, ("duplicate key", k, f)
                cur = recs[k] = {"q": "", "o": {}, "e": "", "sig": sig, "file": os.path.basename(f)}; field = None; continue
            if cur is None: continue
            m = re.match(r"^(Q|A|B|C|D|E): ?(.*)$", raw)
            if m:
                field = m.group(1)
                if field == "Q": cur["q"] = m.group(2)
                elif field == "E": cur["e"] = m.group(2)
                else: cur["o"][field] = m.group(2)
            elif field in ("Q", "E") and raw.strip():
                cur["q" if field == "Q" else "e"] += "\n" + raw
    return recs

def cmd_export(tid, hints=False):
    f = os.path.join(os.path.dirname(HERE), "data", tid + ".js")
    s = open(f, encoding="utf-8").read(); t = json.loads(s[s.index("] = ") + 4: s.rstrip().rindex(";")])
    H = official_hints() if hints else None
    n = 0
    for sec in t["sections"]:
        print("## " + sec["name"])
        for q in sec["questions"]:
            n += 1; k = qkey(q["text"], q["options"])
            print("@%s %s   (Q%d, answer %s)" % (k, ",".join(osig(o) for o in q["options"]), n, "ABCD"[q["answer"]]))
            print("Q: " + to_markup(q["text"]).replace("\n", "\n   "))
            for L, o in zip("ABCD", q["options"]): print("%s: %s" % (L, to_markup(o)))
            print("E: " + to_markup(q["explanation"]))
            if H:
                h = H(strip(q["text"]))
                if h: print("   [paper Tamil] " + h)
            print()

def official_hints():
    """Find a question's Tamil lines in the Tamil OCR of the past papers (rough; for wording only)."""
    pages = {}
    for p in glob.glob("/tmp/claude-0/s/781232398478/scratchpad/tess/ocr/*.txt"):
        pages[p] = open(p, encoding="utf-8").read()
    idx = [(p, re.sub(r"\s+", " ", t)) for p, t in pages.items()]
    def find(en):
        words = re.findall(r"[A-Za-z]{3,}", en)
        if len(words) < 4: return ""
        for st in range(0, max(1, len(words) - 5), 3):
            pat = r"\W+".join(map(re.escape, words[st:st + 5]))
            for p, t in idx:
                m = re.search(pat, t)
                if m:
                    tail = t[m.end(): m.end() + 900]
                    ta = re.findall(r"[^A-Za-z(]*[\u0B80-\u0BFF][^A-Za-z(]*", tail.split("(A)")[0])
                    out = " ".join(x.strip() for x in ta if re.search(r"[\u0B80-\u0BFF]{2}", x))
                    return out[:400]
        return ""
    return find

def cmd_merge(datadir):
    recs = load_ta(); used = set(); total = have = 0
    for f, head, t in tests(datadir):
        for sec in t["sections"]:
            for q in sec["questions"]:
                total += 1; q.pop("ta", None)
                k = qkey(q["text"], q["options"]); r = recs.get(k)
                if not r: continue
                # options were written against the export order; the signature maps them back even after a shuffle
                bysig = {osig(o): o for o in q["options"]}
                sig = r["sig"] or [osig(o) for o in q["options"]]
                assert set(sig) == set(bysig), ("option mismatch", k, r["file"])
                vals = [r["o"].get(L, "=").strip() for L in "ABCD"]
                vals = ["" if v in ("", "=") else D.rich(v) for v in vals]
                cur = [osig(o) for o in q["options"]]
                if cur == sig: opts = vals                      # same order as exported
                else:                                           # options were shuffled since export
                    assert len(set(sig)) == 4, ("ambiguous options after shuffle", k, r["file"])
                    pos = {sg: i for i, sg in enumerate(sig)}; opts = [vals[pos[c]] for c in cur]
                q["ta"] = {"text": D.rich(r["q"].strip()), "options": opts, "explanation": expl_ta(r["e"])}
                assert q["ta"]["text"] and r["e"].strip(), ("empty Tamil", k, r["file"])
                assert "==" in r["e"], ("Tamil solution needs ==answer==", k, r["file"])
                used.add(k); have += 1
        open(f, "w", encoding="utf-8").write(head + json.dumps(t, ensure_ascii=False, indent=1) + ";\n")
    unused = [k for k in recs if k not in used]
    print("Tamil: %d of %d questions" % (have, total) + (" · unused keys: %s" % unused[:10] if unused else ""))

if __name__ == "__main__":
    if sys.argv[1] == "export": cmd_export(sys.argv[2], len(sys.argv) > 3)
    elif sys.argv[1] == "merge": cmd_merge(sys.argv[2])
