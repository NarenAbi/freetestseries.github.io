# Builds NEW practice questions for the General Studies daily tests (Aptitude + Reasoning),
# written in the same style as TNPSC previous-year questions and only from the areas the papers ask again and again.
# Every answer is computed here, so the key is always right. Output: tools/gs/A_5N.py and tools/gs/R_5N.py (y=0 → used after real PYQs).
# Usage: python3 tools/gen-gs-practice.py   (deterministic: fixed seed)
import random, os, re, glob
from fractions import Fraction as F
from math import gcd, isqrt
from functools import reduce

rng = random.Random(2027)
HERE = os.path.dirname(os.path.abspath(__file__))
lcm2 = lambda a, b: a * b // gcd(a, b)
lcm = lambda *xs: reduce(lcm2, xs)
hcf = lambda *xs: reduce(gcd, xs)

def inr(n):
    s = str(int(n)); neg = s.startswith("-"); s = s.lstrip("-")
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ",".join(parts + [tail])
    return ("-" if neg else "") + s
def rs(n): return "₹" + inr(n)
def fr(x):
    x = F(x)
    if x.denominator == 1: return str(x.numerator)
    w, r = divmod(x.numerator, x.denominator)
    sup = {"1/2": "½", "1/3": "⅓", "2/3": "⅔", "1/4": "¼", "3/4": "¾", "1/5": "⅕", "1/6": "⅙", "5/6": "⅚", "1/8": "⅛", "3/8": "⅜", "5/8": "⅝", "7/8": "⅞"}
    k = "%d/%d" % (r, x.denominator)
    return (str(w) if w else "") + sup[k] if k in sup else ("%d %d/%d" % (w, r, x.denominator) if w else k)
def pct(x): return fr(x) + "%"
def ratio(*xs):
    g = hcf(*xs); return " : ".join(str(x // g) for x in xs)

# ---------- question assembly ----------
OUT = {"A": [], "R": []}
SEEN = set()
norm = lambda t: re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()
SKEL = []
NAMES = None
def skel(q):
    ws = re.findall(r"[a-z0-9]+", q.lower())
    return set(w for w in ws if w not in (NAMES or ()))
def existing():
    def Q(q, o, a, e, y=0): SEEN.add(norm(q)); SKEL.append(q)
    for p in glob.glob(os.path.join(HERE, "gs", "[AR]_*.py")) + (glob.glob(os.path.join(HERE, "gs", "mock", "[AR]_*.py")) if MOCK_MODE else []):
        if MOCK_MODE:
            if os.path.basename(p).startswith(("A_M", "R_M")): continue   # rebuilt now
        elif re.search(r"_5\d\.py$", p): continue
        exec(open(p, encoding="utf-8").read(), {"Q": Q})
import sys as _sys
MOCK_MODE = len(_sys.argv) > 1 and _sys.argv[1] == "mock"
existing()

POS = {"A": 0, "R": 0}
CUR = [""]
def add(unit, q, correct, wrong, expl):
    k = norm(q)
    if k in SEEN: return False
    if MOCK_MODE:   # mock tests: also refuse questions that differ from an earlier one only by a name or one word
        a = skel(q)
        for old in SKEL:
            b = old if isinstance(old, set) else skel(old)
            if a and b and len(a & b) / len(a | b) >= 0.8: return False
    opts = [correct] + [w for w in dict.fromkeys(wrong) if w != correct][:3]
    if len(opts) < 4: return False
    # balanced answer letters
    p = [0, 1, 2, 3][(POS[unit] * 3 + POS[unit] // 4) % 4]
    rest = opts[1:]; rng.shuffle(rest)
    opts = rest[:p] + [correct] + rest[p:]
    assert "==" in expl and "\n• " in expl, q
    SEEN.add(k); SKEL.append(q); POS[unit] += 1
    OUT[unit].append((q, opts, "ABCD"[p], expl, CUR[0]))
    return True

def near(x, steps, fmt=str, positive=True):
    out = []
    for s in steps:
        v = x + s
        if (not positive or v > 0) and v != x: out.append(fmt(v))
    return out

# ======================================================================
# APTITUDE
# ======================================================================
FACT = {
 "ratio": ["• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.",
           "• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.",
           "• If a : b = c : d, then ad = bc (product of extremes = product of means).",
           "• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r)."],
 "pct":   ["• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).",
           "• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).",
           "• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.",
           "• Gain% and loss% are always on the cost price; discount is always on the marked price."],
 "hcf":   ["• Product of two numbers = HCF × LCM (only for TWO numbers).",
           "• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.",
           "• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.",
           "• HCF always divides the LCM; two consecutive numbers always have HCF 1."],
 "si":    ["• SI = PRT/100 · Amount = P + SI.",
           "• A sum becomes n times in T years at SI → R = 100(n − 1)/T.",
           "• For SI the interest is the same every year; for CI it grows every year."],
 "ci":    ["• Amount = P(1 + R/100)ⁿ · CI = Amount − P.",
           "• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).",
           "• Half-yearly compounding: take R/2 per period and 2n periods.",
           "• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total."],
 "work":  ["• If A takes a days, A does 1/a of the work in one day.",
           "• A and B together: ab/(a + b) days.",
           "• M₁D₁H₁/W₁ = M₂D₂H₂/W₂ (men × days × hours ÷ work).",
           "• Wages are shared in the ratio of work done (efficiency × days)."],
 "area":  ["• Rectangle: area lb, perimeter 2(l + b), diagonal √(l² + b²).",
           "• Circle: area πr², circumference 2πr · semicircle perimeter = πr + 2r.",
           "• Rhombus area = ½ d₁d₂ · square area = ½ (diagonal)².",
           "• Side up by x% → area up by (2x + x²/100)%."],
 "vol":   ["• Cube: V = a³, TSA = 6a² · cuboid: V = lbh, TSA = 2(lb + bh + hl).",
           "• Cylinder: V = πr²h, CSA = 2πrh · cone: V = ⅓πr²h, CSA = πrl.",
           "• Sphere: V = ⁴⁄₃πr³, SA = 4πr² · hemisphere TSA = 3πr².",
           "• 1 m³ = 1000 litres · 1 litre = 1000 cm³."],
 "ap":    ["• nth term of an AP = a + (n − 1)d · sum = n/2 [2a + (n − 1)d] = n/2 (first + last).",
           "• 1 + 2 + … + n = n(n + 1)/2 · sum of first n odd numbers = n².",
           "• 1² + 2² + … + n² = n(n + 1)(2n + 1)/6 · 1³ + … + n³ = [n(n + 1)/2]².",
           "• Number of terms = (last − first)/d + 1."],
 "simp":  ["• BODMAS: Brackets, Orders, Division, Multiplication, Addition, Subtraction.",
           "• a² − b² = (a + b)(a − b) · (a + b)² − (a − b)² = 4ab.",
           "• a³ − b³ = (a − b)(a² + ab + b²) · a³ + b³ = (a + b)(a² − ab + b²).",
           "• Take out the common factor first: a×b + a×c = a(b + c)."],
 "avg":   ["• Average = sum ÷ number of items.",
           "• If every item increases by k, the average increases by k.",
           "• Average of first n natural numbers = (n + 1)/2."],
}
def facts(k, n=2): return "\n".join(rng.sample(FACT[k], n))

def T_ratio_abc():
    a, b = rng.choice([(2, 3), (3, 4), (4, 5), (5, 6), (3, 5), (2, 5), (5, 7), (4, 7), (7, 9)])
    c, d = rng.choice([(2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (3, 7), (5, 8), (8, 9)])
    A, B, C = a * c, b * c, b * d
    g = hcf(A, B, C); A, B, C = A // g, B // g, C // g
    q = "If A : B = %d : %d and B : C = %d : %d, find A : B : C." % (a, b, c, d)
    e = ("Make B the same in both ratios: A : B = %d : %d and B : C = %d : %d → ==%s==\n%s"
         % (a * c, b * c, b * c, b * d, ratio(A, B, C), facts("ratio")))
    add("A", q, ratio(A, B, C), [ratio(a, b, d), ratio(a * d, b * c, b * d), ratio(a, c, d), ratio(A, C, B)], e)

def T_ratio_share():
    p, qq, r = rng.choice([(2, 3, 5), (3, 4, 5), (1, 2, 3), (2, 5, 7), (3, 5, 7), (4, 5, 6), (5, 6, 9), (2, 3, 4)])
    k = rng.choice([150, 200, 250, 300, 400, 500, 600, 750, 900, 1200])
    N = (p + qq + r) * k; who = rng.choice(["A", "B", "C"])
    sh = {"A": p, "B": qq, "C": r}[who] * k
    q = "Divide %s among A, B and C in the ratio %d : %d : %d. What is %s's share?" % (rs(N), p, qq, r, who)
    e = ("Total parts = %d + %d + %d = %d → one part = %s ÷ %d = %s.\n%s's share = %d × %s = ==%s==\n%s"
         % (p, qq, r, p + qq + r, rs(N), p + qq + r, rs(k), who, {"A": p, "B": qq, "C": r}[who], rs(k), rs(sh), facts("ratio")))
    add("A", q, rs(sh), [rs(x * k) for x in (p, qq, r, p + qq, qq + r) if x * k != sh], e)

def T_ratio_expr():
    m, n = rng.choice([(2, 3), (3, 4), (3, 5), (4, 5), (5, 7), (2, 5), (1, 3)])
    a, b, c, d = rng.choice([(2, 3, 1, 2), (3, 2, 2, 5), (4, 1, 1, 3), (5, 2, 3, 1), (2, 1, 1, 4), (3, 4, 4, 3)])
    X, Y = a * m + b * n, c * m + d * n
    q = "If x : y = %d : %d, find (%sx + %sy) : (%sx + %sy)." % (m, n, a if a > 1 else "", b if b > 1 else "", c if c > 1 else "", d if d > 1 else "")
    e = ("Put x = %d and y = %d: (%d + %d) : (%d + %d) = %d : %d = ==%s==\n"
         "Tip: For a ratio question, any pair in the given ratio works — take the simplest.\n%s"
         % (m, n, a * m, b * n, c * m, d * n, X, Y, ratio(X, Y), facts("ratio")))
    add("A", q, ratio(X, Y), [ratio(Y, X), ratio(a * n + b * m, c * n + d * m), ratio(X + 1, Y), ratio(a + b, c + d)], e)

def T_ratio_mean():
    if rng.random() < .5:
        m, u, v = rng.choice([1, 2, 3, 5]), rng.choice([2, 3, 4]), rng.choice([5, 6, 7, 9])
        a, b = m * u * u, m * v * v; ans = m * u * v
        q = "Find the mean proportional between %d and %d." % (a, b)
        e = "Mean proportional = √(%d × %d) = √%d = ==%d==\n%s" % (a, b, a * b, ans, facts("ratio"))
        add("A", q, str(ans), [str((a + b) // 2), str(ans + m), str(ans * 2), str(ans - m)], e)
    else:
        a = rng.choice([3, 4, 5, 6, 8, 9, 12]); k = rng.choice([2, 3, 4, 5, 7])
        b, c = a * k // gcd(a, k) // 1, rng.choice([7, 10, 14, 15, 21])
        b = rng.choice([x for x in range(a + 1, 40) if (x * c) % a == 0][:6] or [a * 2])
        ans = b * c // a
        q = "Find the fourth proportional to %d, %d and %d." % (a, b, c)
        e = "a : b = c : x → x = bc/a = %d × %d ÷ %d = ==%d==\n%s" % (b, c, a, ans, facts("ratio"))
        add("A", q, str(ans), [str(a * c // b) if (a * c) % b == 0 else str(ans + c), str(ans + a), str(ans - b), str(b + c - a)], e)

def T_ratio_ages():
    a, b = rng.choice([(3, 4), (4, 5), (5, 6), (2, 3), (5, 7), (3, 5), (6, 7)])
    for _ in range(50):
        k, n = rng.randint(3, 9), rng.choice([4, 5, 6, 8, 10, 12])
        A, B = a * k, b * k
        g = gcd(A + n, B + n); c, d = (A + n) // g, (B + n) // g
        if c < 15 and d < 15 and (c, d) != (a, b): break
    else: return
    if rng.random() < .5:
        q = "The present ages of Arun and Bala are in the ratio %d : %d. After %d years the ratio will be %d : %d. What is Arun's present age?" % (a, b, n, c, d)
        e = ("Let the ages be %dk and %dk: (%dk + %d)/(%dk + %d) = %d/%d → %d(%dk + %d) = %d(%dk + %d) → k = %d.\n"
             "Arun = %d × %d = ==%d years==\nTip: Check — %d and %d now; after %d years %d and %d, which is %d : %d ✓\n%s"
             % (a, b, a, n, b, n, c, d, d, a, n, c, b, n, k, a, k, A, A, B, n, A + n, B + n, c, d, facts("ratio")))
        add("A", q, "%d years" % A, ["%d years" % x for x in (B, A + n, A - 2, A + 4, a * (k + 1))], e)
    else:
        q = "Two numbers are in the ratio %d : %d. If %d is added to each, the ratio becomes %d : %d. Find the smaller number." % (a, b, n, c, d)
        e = ("Let them be %dk and %dk: %d(%dk + %d) = %d(%dk + %d) → k = %d → smaller = ==%d==\n%s"
             % (a, b, d, a, n, c, b, n, k, A, facts("ratio")))
        add("A", q, str(A), [str(x) for x in (B, A + n, A - a, A + a, a * n)], e)

def T_pct_consume():
    r, ans = rng.choice([(25, F(20)), (20, F(50, 3)), (50, F(100, 3)), (60, F(75, 2)), (100, F(50)), (10, F(100, 11)), (40, F(200, 7))])
    item = rng.choice(["sugar", "rice", "petrol", "milk", "cooking oil", "wheat"])
    q = "The price of %s rises by %d%%. By what percent must a family reduce its use so that its spending does not change?" % (item, r)
    e = ("Reduction = r/(100 + r) × 100 = %d/%d × 100 = ==%s==\n%s" % (r, 100 + r, pct(ans), facts("pct")))
    add("A", q, pct(ans), [pct(r), pct(F(r * 100, 100 - r)) if r < 100 else "25%", pct(ans + 5), pct(F(r, 2))], e)

def T_pct_updown():
    r = rng.choice([10, 20, 30, 40, 5, 15, 25])
    q = "A number is first increased by %d%% and then decreased by %d%%. The net change is" % (r, r)
    net = F(r * r, 100)
    e = "Net = %d − %d − (%d × %d)/100 = −%s → a ==decrease of %s==\n%s" % (r, r, r, r, fr(net), pct(net), facts("pct"))
    add("A", q, "a decrease of %s" % pct(net), ["no change", "an increase of %s" % pct(net), "a decrease of %s" % pct(F(r, 10) if r > 10 else r * 2), "an increase of %d%%" % r], e)

def T_pct_succ():
    a, b = rng.choice([(10, 20), (20, 10), (10, 10), (20, 25), (30, 10), (25, 20), (15, 20), (20, 20)])
    item = rng.choice(["population of a town", "salary of an officer", "price of a book", "production of a factory"])
    net = F(a + b) + F(a * b, 100)
    q = "The %s increases by %d%% in the first year and %d%% in the second year. The total increase in two years is" % (item, a, b)
    e = "Net = %d + %d + (%d × %d)/100 = ==%s==\n%s" % (a, b, a, b, pct(net), facts("pct"))
    add("A", q, pct(net), [pct(a + b), pct(net + 2), pct(net - 1), pct(F(a + b, 2))], e)

def T_pct_more():
    r, ans = rng.choice([(25, F(20)), (20, F(50, 3)), (50, F(100, 3)), (100, F(50)), (60, F(75, 2)), (10, F(100, 11))])
    q = "A's salary is %d%% more than B's. By what percent is B's salary less than A's?" % r
    e = "Take B = 100 → A = %d. B is less by %d on %d → %d/%d × 100 = ==%s==\n%s" % (100 + r, r, 100 + r, r, 100 + r, pct(ans), facts("pct"))
    add("A", q, pct(ans), [pct(r), pct(ans + 5), pct(F(r * 100, 100 - r)) if r < 100 else "100%", pct(F(r, 2))], e)

def T_pct_votes():
    p = rng.choice([35, 40, 42, 45, 38, 30]); T = rng.choice([4000, 5000, 6000, 8000, 10000, 12000])
    m = T * (100 - 2 * p) // 100
    if T * (100 - 2 * p) % 100: return
    q = "In an election between two candidates, one got %d%% of the valid votes and lost by %s votes. Find the total number of valid votes." % (p, inr(m))
    e = "Winner %d%%, loser %d%% → margin = %d%% of total = %s → total = %s × 100 ÷ %d = ==%s==\n%s" % (100 - p, p, 100 - 2 * p, inr(m), inr(m), 100 - 2 * p, inr(T), facts("pct"))
    add("A", q, inr(T), [inr(x) for x in (m * 100 // p, T + 1000, T - 1000, T * 2)], e)

def T_pct_pass():
    p = rng.choice([33, 35, 36, 40, 30, 45]); M = rng.choice([300, 400, 500, 600, 200, 800])
    if (p * M) % 100: return
    need = p * M // 100; f = rng.randint(8, 30); got = need - f
    q = "A student needs %d%% marks to pass. He gets %d marks and fails by %d marks. What are the maximum marks?" % (p, got, f)
    e = "Pass mark = %d + %d = %d = %d%% of maximum → maximum = %d × 100 ÷ %d = ==%d==\n%s" % (got, f, need, p, need, p, M, facts("pct"))
    add("A", q, str(M), [str(x) for x in (M + 100, M - 50, got * 100 // p, M + 50)], e)

def T_pl_basic():
    cp = rng.choice([400, 500, 600, 800, 1200, 1500, 2000, 2500]); g = rng.choice([10, 12, 15, 20, 25, -10, -15, -20, -5])
    sp = cp * (100 + g) // 100
    if cp * (100 + g) % 100: return
    word = "profit" if g > 0 else "loss"
    q = "An article bought for %s is sold for %s. Find the %s percent." % (rs(cp), rs(sp), word)
    e = "%s = %s on cost %s → %d/%d × 100 = ==%s %s==\n%s" % (word.title(), rs(abs(sp - cp)), rs(cp), abs(sp - cp), cp, pct(abs(g)), word, facts("pct"))
    alt = "loss" if word == "profit" else "profit"
    add("A", q, "%s %s" % (pct(abs(g)), word), ["%s %s" % (pct(abs(g)), alt), "%s %s" % (pct(F(abs(sp - cp) * 100, sp)), word), "%s %s" % (pct(abs(g) + 5), word)], e)

def T_pl_cp():
    g = rng.choice([10, 20, 25, 12, 8, 15, 5]); cp = rng.choice([400, 500, 600, 800, 1000, 1200, 2000, 2400])
    if cp * (100 + g) % 100: return
    sp = cp * (100 + g) // 100
    q = "By selling a watch for %s, a shopkeeper gains %d%%. What is the cost price?" % (rs(sp), g)
    e = "CP = SP × 100/(100 + gain%%) = %s × 100/%d = ==%s==\n%s" % (rs(sp), 100 + g, rs(cp), facts("pct"))
    add("A", q, rs(cp), [rs(sp * (100 - g) // 100), rs(cp - 50), rs(cp + 100), rs(sp - g * 10)], e)

def T_pl_disc():
    mp = rng.choice([1000, 2000, 1500, 2500, 4000, 800, 5000]); d1, d2 = rng.choice([(10, 10), (20, 10), (10, 5), (20, 20), (25, 10), (15, 10), (10, 20)])
    sp = F(mp) * (100 - d1) * (100 - d2) / 10000
    if sp.denominator != 1: return
    q = "The marked price of a mixer is %s. Two successive discounts of %d%% and %d%% are given. Find the selling price." % (rs(mp), d1, d2)
    e = "%s × %d/100 = %s, then × %d/100 = ==%s==\nTip: Successive discounts are NOT added — %d%% + %d%% gives less than %d%%.\n%s" % (rs(mp), 100 - d1, rs(mp * (100 - d1) // 100), 100 - d2, rs(sp), d1, d2, d1 + d2, facts("pct"))
    add("A", q, rs(sp), [rs(mp * (100 - d1 - d2) // 100), rs(sp + 50), rs(sp - 40), rs(mp * (100 - d1) // 100)], e)

def T_pl_same():
    r = rng.choice([10, 20, 15, 25, 5, 30])
    q = "Two cycles are sold for the same price; one at a gain of %d%% and the other at a loss of %d%%. The overall result is" % (r, r)
    net = F(r * r, 100)
    e = "Same SP, same %% gain and loss → always a loss of (r/10)²%% = (%d/10)² = ==%s loss==\n%s" % (r, pct(net), facts("pct"))
    add("A", q, "%s loss" % pct(net), ["no profit, no loss", "%s gain" % pct(net), "%d%% loss" % r, "%s loss" % pct(net * 2)], e)

def T_pl_markup():
    m, d = rng.choice([(20, 10), (25, 20), (40, 25), (50, 20), (30, 10), (20, 20), (60, 25), (40, 10)])
    net = F((100 + m) * (100 - d), 100) - 100
    q = "A trader marks his goods %d%% above cost price and gives a discount of %d%%. His %s percent is" % (m, d, "profit" if net >= 0 else "loss")
    e = "Take CP = 100 → MP = %d → SP = %d × %d/100 = %s → ==%s %s==\n%s" % (100 + m, 100 + m, 100 - d, fr(100 + net), pct(abs(net)), "profit" if net >= 0 else "loss", facts("pct"))
    w = "profit" if net >= 0 else "loss"
    add("A", q, "%s %s" % (pct(abs(net)), w), ["%d%% %s" % (abs(m - d), w), "%s %s" % (pct(abs(net) + 2), w), "no profit, no loss" if net else "2% profit", "%d%% %s" % (m, w)], e)

def T_pl_articles():
    x, y = rng.choice([(12, 10), (20, 16), (15, 12), (25, 20), (11, 10), (18, 15), (10, 8), (24, 20)])
    g = F((x - y) * 100, y)
    q = "The cost price of %d pens equals the selling price of %d pens. The gain percent is" % (x, y)
    e = "Gain = (%d − %d)/%d × 100 = ==%s==\nTip: Divide by the number SOLD (%d), not the number bought.\n%s" % (x, y, y, pct(g), y, facts("pct"))
    add("A", q, pct(g), [pct(F((x - y) * 100, x)), pct(g + 5), pct(x - y), pct(g * 2)], e)

def T_pct_of():
    A = rng.choice([40, 60, 80, 120, 150, 200, 250, 400]); p = rng.choice([5, 10, 15, 20, 25, 30, 40, 75, 12, 35])
    B = F(A * p, 100)
    if B.denominator != 1: return
    q = "%d is what percent of %d?" % (B, A) if rng.random() < .5 else "What is %d%% of %d%% of %d?" % (p, 50, A * 2)
    if q.startswith("What"):
        ans = F(p, 100) * F(1, 2) * A * 2
        e = "%d%% of %d = %d, and %d%% of that = ==%s==\n%s" % (50, A * 2, A, p, fr(ans), facts("pct"))
        add("A", q, fr(ans), [fr(ans * 2), fr(ans + 5), fr(ans / 2), fr(ans + 10)], e)
    else:
        e = "%d/%d × 100 = ==%d%%==\n%s" % (B, A, p, facts("pct"))
        add("A", q, "%d%%" % p, ["%d%%" % x for x in (p + 5, p * 2, p + 10, max(1, p - 5)) if x != p], e)

def T_hcf_prod():
    h = rng.choice([4, 6, 8, 9, 11, 12, 13, 14, 15, 16, 18]); a, b = rng.choice([(2, 3), (3, 4), (3, 5), (4, 5), (2, 5), (5, 6), (3, 7), (4, 7), (5, 7)])
    x, y = h * a, h * b; L = h * a * b
    q = "The HCF of two numbers is %d and their LCM is %d. If one number is %d, find the other." % (h, L, x)
    e = "Other = HCF × LCM ÷ given number = %d × %d ÷ %d = ==%d==\n%s" % (h, L, x, y, facts("hcf"))
    add("A", q, str(y), [str(v) for v in (y + h, L // h, y - h, x + h, h * b * 2)], e)

def T_hcf_lcm_rem():
    s = rng.choice([(6, 8, 12), (12, 15, 20), (8, 12, 18), (6, 9, 15), (10, 15, 25), (16, 24, 36), (9, 12, 15), (5, 6, 8), (12, 18, 30)])
    r = rng.choice([2, 3, 4, 5, 1, 7])
    if r >= min(s): r = 1
    L = lcm(*s)
    q = "Find the least number which when divided by %d, %d and %d leaves a remainder %d in each case." % (s + (r,))
    e = "LCM(%d, %d, %d) = %d → required = %d + %d = ==%d==\nTip: Same remainder in each case → LCM + remainder.\n%s" % (s + (L, L, r, L + r, facts("hcf")))
    add("A", q, str(L + r), [str(L), str(L - r), str(L * 2 + r), str(L + r + s[0])], e)

def T_hcf_rems():
    h = rng.choice([7, 9, 11, 12, 13, 15, 17, 19, 23]); rems = rng.sample(range(1, h), 2)
    m1, m2 = rng.sample(range(8, 40), 2)
    x, y = h * m1 + rems[0], h * m2 + rems[1]
    if hcf(x - rems[0], y - rems[1]) != h: return
    q = "Find the greatest number which divides %d and %d leaving remainders %d and %d respectively." % (x, y, rems[0], rems[1])
    e = "Subtract the remainders: %d and %d → HCF(%d, %d) = ==%d==\n%s" % (x - rems[0], y - rems[1], x - rems[0], y - rems[1], h, facts("hcf"))
    add("A", q, str(h), [str(v) for v in (h * 2, h + 2, h - 2, h + 4) if v > 0], e)

def T_hcf_same_rem():
    h = rng.choice([4, 6, 8, 9, 11, 12, 13, 15]); r = rng.randint(1, h - 1)
    ms = sorted(rng.sample(range(5, 60), 3))
    xs = [h * m + r for m in ms]
    if hcf(xs[1] - xs[0], xs[2] - xs[1]) != h: return
    q = "Find the greatest number that divides %d, %d and %d leaving the same remainder in each case." % tuple(xs)
    e = "Use differences: %d − %d = %d and %d − %d = %d → HCF(%d, %d) = ==%d==\n%s" % (xs[1], xs[0], xs[1] - xs[0], xs[2], xs[1], xs[2] - xs[1], xs[1] - xs[0], xs[2] - xs[1], h, facts("hcf"))
    add("A", q, str(h), [str(v) for v in (h * 2, r, h + 1, h * 3)], e)

def T_hcf_bells():
    s = rng.choice([(6, 8, 12), (4, 6, 10), (5, 10, 15), (8, 12, 18), (9, 12, 15), (10, 15, 20), (6, 9, 12), (12, 16, 24)])
    L = lcm(*s)
    if rng.random() < .5:
        q = "Three bells toll at intervals of %d, %d and %d seconds. If they toll together now, after how many seconds will they next toll together?" % s
        e = "LCM(%d, %d, %d) = ==%d seconds==\n%s" % (s + (L, facts("hcf")))
        add("A", q, "%d seconds" % L, ["%d seconds" % v for v in (hcf(*s), L * 2, sum(s), L // 2)], e)
    else:
        q = "Three traffic lights change every %d, %d and %d minutes. They change together at 8:00 a.m. When will they next change together?" % s
        t = 8 * 60 + L
        e = "LCM(%d, %d, %d) = %d minutes → 8:00 a.m. + %d min = ==%d:%02d %s==\n%s" % (s + (L, L, (t // 60 - 1) % 12 + 1, t % 60, "a.m." if t < 720 else "p.m.", facts("hcf")))
        ans = "%d:%02d %s" % ((t // 60 - 1) % 12 + 1, t % 60, "a.m." if t < 720 else "p.m.")
        alt = [8 * 60 + v for v in (L // 2, L * 2, sum(s))]
        add("A", q, ans, ["%d:%02d %s" % ((x // 60 - 1) % 12 + 1, x % 60, "a.m." if x < 720 else "p.m.") for x in alt], e)

def T_hcf_tiles():
    h = rng.choice([20, 25, 30, 40, 45, 50, 60]); a, b = rng.choice([(3, 4), (4, 5), (5, 6), (2, 3), (3, 5), (5, 7)])
    l, w = h * a * 10, h * b * 10; side = h * 10
    if rng.random() < .5:
        q = "A room is %s cm long and %s cm wide. What is the largest square tile (side) that fits the floor exactly?" % (inr(l), inr(w))
        e = "Side = HCF(%d, %d) = ==%d cm==\n%s" % (l, w, side, facts("hcf"))
        add("A", q, "%d cm" % side, ["%d cm" % v for v in (side // 2, side * 2, side + 10, h)], e)
    else:
        q = "What is the least number of equal square tiles needed to pave a floor %s cm by %s cm?" % (inr(l), inr(w))
        e = "Largest tile side = HCF = %d cm → tiles = (%d × %d) ÷ (%d × %d) = %d × %d = ==%d==\n%s" % (side, l, w, side, side, a * 10 // 10 * 1 if False else l // side, w // side, (l // side) * (w // side), facts("hcf"))
        n = (l // side) * (w // side)
        add("A", q, str(n), [str(v) for v in (n * 4, n + a + b, n * 2, (l // side) + (w // side))], e)

def T_hcf_frac():
    a, b, c, d = rng.choice([(2, 3, 4, 9), (1, 2, 3, 4), (2, 5, 4, 15), (3, 4, 9, 8), (4, 9, 8, 27), (2, 7, 4, 21), (3, 5, 6, 25)])
    H = F(gcd(a, c), lcm(b, d)); L = F(lcm(a, c), gcd(b, d))
    if rng.random() < .5:
        q = "Find the HCF of %d/%d and %d/%d." % (a, b, c, d)
        e = "HCF = HCF(%d, %d) ÷ LCM(%d, %d) = %d/%d = ==%s==\n%s" % (a, c, b, d, gcd(a, c), lcm(b, d), "%d/%d" % (H.numerator, H.denominator), facts("hcf"))
        add("A", q, "%d/%d" % (H.numerator, H.denominator), ["%d/%d" % (L.numerator, L.denominator), "%d/%d" % (gcd(a, c), gcd(b, d)), "%d/%d" % (lcm(a, c), lcm(b, d)), "1/%d" % (b * d)], e)
    else:
        q = "Find the LCM of %d/%d and %d/%d." % (a, b, c, d)
        s = str(L.numerator) if L.denominator == 1 else "%d/%d" % (L.numerator, L.denominator)
        e = "LCM = LCM(%d, %d) ÷ HCF(%d, %d) = %d/%d = ==%s==\n%s" % (a, c, b, d, lcm(a, c), gcd(b, d), s, facts("hcf"))
        add("A", q, s, ["%d/%d" % (H.numerator, H.denominator), "%d/%d" % (lcm(a, c), lcm(b, d)), (lambda z: "%d/%d" % (z.numerator, z.denominator) if z.denominator > 1 else str(z.numerator))(F(a * c, gcd(b, d) * 2 + 1)), "%d" % (lcm(a, c) * 2)], e)

def T_hcf_ratio():
    a, b = rng.choice([(2, 3), (3, 4), (3, 5), (4, 5), (5, 6), (2, 5), (4, 7)]); h = rng.choice([6, 8, 12, 15, 9, 14, 16])
    q = "Two numbers are in the ratio %d : %d and their HCF is %d. Find their LCM." % (a, b, h)
    e = "Numbers = %dk and %dk with k = HCF = %d → %d and %d → LCM = %d × %d × %d = ==%d==\n%s" % (a, b, h, a * h, b * h, h, a, b, h * a * b, facts("hcf"))
    add("A", q, str(h * a * b), [str(v) for v in (h * (a + b), h * a * b * 2, a * b * (h + 1), h * h * a)], e)

def T_hcf_greatest4():
    s = rng.choice([(12, 15, 20), (15, 25, 40), (16, 20, 24), (18, 24, 30), (6, 8, 10), (14, 21, 35), (9, 15, 21)])
    L = lcm(*s)
    kind = rng.choice(["greatest four-digit", "smallest four-digit", "smallest five-digit"])
    if kind == "greatest four-digit": ans = 9999 - 9999 % L
    elif kind == "smallest four-digit": ans = 1000 + (-1000) % L
    else: ans = 10000 + (-10000) % L
    q = "Find the %s number exactly divisible by %d, %d and %d." % ((kind,) + s)
    how = ("9999 ÷ %d leaves %d → 9999 − %d" % (L, 9999 % L, 9999 % L)) if kind.startswith("greatest") else ("next multiple of %d after %d" % (L, 1000 if "four" in kind else 10000))
    e = "LCM(%d, %d, %d) = %d; %s = ==%s==\n%s" % (s + (L, how, ans, facts("hcf")))
    add("A", q, str(ans), [str(v) for v in (ans - L, ans + L, ans - 2 * L, ans + 2)], e)

def T_si_basic():
    P = rng.choice([2000, 2500, 4000, 5000, 6000, 8000, 10000, 12000, 15000]); R = rng.choice([4, 5, 6, 8, 10, 12, F(15, 2), F(25, 2)]); T = rng.choice([2, 3, 4, 5, 6])
    SI = F(P) * R * T / 100
    if SI.denominator != 1: return
    mode = rng.randint(0, 3)
    if mode == 0:
        q = "Find the simple interest on %s at %s per annum for %d years." % (rs(P), pct(R), T)
        e = "SI = PRT/100 = %s × %s × %d/100 = ==%s==\n%s" % (inr(P), fr(R), T, rs(SI), facts("si"))
        add("A", q, rs(SI), [rs(SI + P * F(1, 100) * T) if (P * T) % 100 == 0 else rs(SI + 100), rs(SI * 2), rs(P + SI), rs(SI - 100)], e)
    elif mode == 1:
        q = "At what rate per annum will %s give %s simple interest in %d years?" % (rs(P), rs(SI), T)
        e = "R = 100 × SI/(P × T) = 100 × %s/(%s × %d) = ==%s==\n%s" % (inr(SI), inr(P), T, pct(R), facts("si"))
        add("A", q, pct(R), [pct(R + 1), pct(R * 2), pct(R + 2), pct(R - 1) if R > 1 else "3%"], e)
    elif mode == 2:
        q = "In how many years will %s amount to %s at %s per annum simple interest?" % (rs(P), rs(P + SI), pct(R))
        e = "SI = %s → T = 100 × SI/(PR) = 100 × %s/(%s × %s) = ==%d years==\n%s" % (rs(SI), inr(SI), inr(P), fr(R), T, facts("si"))
        add("A", q, "%d years" % T, ["%d years" % v for v in (T + 1, T + 2, T * 2, T - 1) if v > 0], e)
    else:
        q = "What principal will earn %s simple interest at %s per annum in %d years?" % (rs(SI), pct(R), T)
        e = "P = 100 × SI/(RT) = 100 × %s/(%s × %d) = ==%s==\n%s" % (inr(SI), fr(R), T, rs(P), facts("si"))
        add("A", q, rs(P), [rs(P + 1000), rs(P * 2), rs(P - 500), rs(SI * 10)], e)

def T_si_two():
    P = rng.choice([4000, 5000, 6000, 8000, 10000, 12000, 2500]); R = rng.choice([4, 5, 6, 8, 10]); t1, t2 = rng.choice([(2, 5), (3, 5), (2, 4), (3, 6), (4, 7), (2, 6)])
    yearly = P * R // 100
    A1, A2 = P + yearly * t1, P + yearly * t2
    if rng.random() < .5:
        q = "A sum amounts to %s in %d years and to %s in %d years at simple interest. Find the sum." % (rs(A1), t1, rs(A2), t2)
        e = "Interest for %d years = %s − %s = %s → one year = %s → %d years = %s → sum = %s − %s = ==%s==\n%s" % (t2 - t1, rs(A2), rs(A1), rs(A2 - A1), rs(yearly), t1, rs(yearly * t1), rs(A1), rs(yearly * t1), rs(P), facts("si"))
        add("A", q, rs(P), [rs(P + yearly), rs(P - yearly), rs(A1 - yearly), rs(P + 2 * yearly)], e)
    else:
        q = "A sum amounts to %s in %d years and to %s in %d years at simple interest. Find the rate of interest." % (rs(A1), t1, rs(A2), t2)
        e = "One year's interest = (%s − %s)/%d = %s; sum = %s − %d × %s = %s → R = %s/%s × 100 = ==%d%%==\n%s" % (rs(A2), rs(A1), t2 - t1, rs(yearly), rs(A1), t1, inr(yearly), rs(P), inr(yearly), inr(P), R, facts("si"))
        add("A", q, "%d%%" % R, ["%d%%" % v for v in (R + 1, R + 2, R * 2, R - 1) if v > 0], e)

def T_si_times():
    n, T = rng.choice([(2, 8), (2, 10), (3, 10), (2, 12), (3, 8), (2, 16), (4, 15), (2, 20), (3, 16)])
    R = F(100 * (n - 1), T)
    word = {2: "double", 3: "three times", 4: "four times"}[n]
    q = "A sum of money becomes %s itself in %d years at simple interest. What is the rate of interest?" % (word, T)
    e = "Interest = %d × P in %d years → R = %d × 100/%d = ==%s==\n%s" % (n - 1, T, n - 1, T, pct(R), facts("si"))
    add("A", q, pct(R), [pct(F(100 * n, T)), pct(R + 2), pct(F(100, T)), pct(R * 2)], e)

def T_ci_basic():
    P = rng.choice([5000, 8000, 10000, 12000, 15000, 20000, 25000, 16000]); R = rng.choice([5, 10, 20, 4, 8]); n = rng.choice([2, 2, 3])
    A = F(P) * F(100 + R, 100) ** n
    if A.denominator != 1: return
    CI = A - P
    if rng.random() < .5:
        q = "Find the compound interest on %s for %d years at %d%% per annum, compounded annually." % (rs(P), n, R)
        e = "Amount = %s × (%d/100)^{%d} = %s → CI = %s − %s = ==%s==\n%s" % (inr(P), 100 + R, n, rs(A), rs(A), rs(P), rs(CI), facts("ci"))
        add("A", q, rs(CI), [rs(P * R * n // 100), rs(A), rs(CI + 100), rs(CI - P * R // 100 // 10)], e)
    else:
        q = "What will %s amount to in %d years at %d%% per annum compound interest?" % (rs(P), n, R)
        e = "Amount = %s × (1 + %d/100)^{%d} = ==%s==\n%s" % (inr(P), R, n, rs(A), facts("ci"))
        add("A", q, rs(A), [rs(P + P * R * n // 100), rs(A + 200), rs(A - 100), rs(CI)], e)

def T_ci_diff():
    R = rng.choice([4, 5, 8, 10, 12, 20, 6]); P = rng.choice([5000, 6000, 8000, 10000, 12500, 15000, 20000, 25000])
    D = F(P) * R * R / 10000
    if D.denominator != 1: return
    if rng.random() < .5:
        q = "Find the difference between compound interest and simple interest on %s for 2 years at %d%% per annum." % (rs(P), R)
        e = "For 2 years, CI − SI = P(R/100)² = %s × (%d/100)² = ==%s==\n%s" % (inr(P), R, rs(D), facts("ci"))
        add("A", q, rs(D), [rs(D * 2), rs(D + 10), rs(P * R // 100), rs(D * R // 2) if D * R // 2 != D else rs(D + 25)], e)
    else:
        q = "The difference between CI and SI on a sum for 2 years at %d%% per annum is %s. Find the sum." % (R, rs(D))
        e = "P(R/100)² = %s → P = %s × (100/%d)² = ==%s==\n%s" % (rs(D), inr(D), R, rs(P), facts("ci"))
        add("A", q, rs(P), [rs(P * 2), rs(P + 1000), rs(D * 100 // R), rs(P // 2)], e)

def T_ci_half():
    P = rng.choice([8000, 10000, 16000, 20000, 40000]); R = rng.choice([10, 20, 8])
    A = F(P) * F(100 + R // 2, 100) ** 2
    if A.denominator != 1: return
    q = "Find the compound interest on %s for 1 year at %d%% per annum, compounded half-yearly." % (rs(P), R)
    e = "Half-yearly: rate %d%% for 2 periods → %s × (%d/100)² = %s → CI = ==%s==\n%s" % (R // 2, inr(P), 100 + R // 2, rs(A), rs(A - P), facts("ci"))
    add("A", q, rs(A - P), [rs(P * R // 100), rs(A), rs(A - P + 100), rs(P * R // 200)], e)

def T_ci_power():
    k, n = rng.choice([(2, 3), (2, 4), (2, 5), (3, 4), (2, 6), (3, 5)]); m = rng.choice([2, 3])
    q = "A sum of money at compound interest becomes %d times itself in %d years. In how many years will it become %d times itself?" % (k, n, k ** m)
    e = "%d = %d^{%d}, so it takes %d × %d = ==%d years==\nTip: Under CI the multiplying factor goes up as a power, not by addition.\n%s" % (k ** m, k, m, m, n, m * n, facts("ci"))
    add("A", q, "%d years" % (m * n), ["%d years" % v for v in (n * k ** m // k, m * n + n, n * (k ** m - 1), m * n - 1)], e)

def T_work_two():
    a, b = rng.choice([(10, 15), (12, 24), (20, 30), (15, 30), (12, 18), (24, 40), (6, 12), (18, 36), (10, 40), (20, 60), (14, 21), (36, 45)])
    t = F(a * b, a + b)
    if t.denominator != 1: return
    names = rng.choice([("A", "B"), ("Ravi", "Kumar"), ("Priya", "Meena"), ("Anbu", "Selvam")])
    q = "%s can finish a work in %d days and %s in %d days. How long will they take working together?" % (names[0], a, names[1], b)
    e = "Together = ab/(a + b) = %d × %d/%d = ==%s days==\n%s" % (a, b, a + b, fr(t), facts("work"))
    add("A", q, "%s days" % fr(t), ["%s days" % fr(x) for x in (F(a + b, 2), t + 2, b - a, t - 1) if x > 0], e)

def T_work_back():
    a, b = rng.choice([(10, 15), (12, 24), (20, 30), (15, 30), (12, 18), (24, 40), (6, 12), (18, 36), (10, 40), (20, 60), (14, 21)])
    t = F(a * b, a + b)
    if t.denominator != 1: return
    q = "A and B together can do a piece of work in %d days. A alone can do it in %d days. In how many days can B alone do it?" % (t, a)
    e = "B's one day = 1/%d − 1/%d = 1/%d → B alone = ==%d days==\n%s" % (t, a, b, b, facts("work"))
    add("A", q, "%d days" % b, ["%d days" % v for v in (a - t, a + t, b + a, b - 2) if v > 0], e)

def T_work_pipes():
    a, b, c = rng.choice([(10, 15, 30), (12, 15, 20), (6, 8, 12), (20, 30, 15), (12, 20, 15), (10, 20, 40), (4, 6, 12)])
    r = F(1, a) + F(1, b) - F(1, c)
    if r <= 0: return
    t = 1 / r
    q = "Pipes A and B can fill a tank in %d and %d hours; pipe C can empty it in %d hours. If all three are opened together, in how many hours will the tank be full?" % (a, b, c)
    e = "Net per hour = 1/%d + 1/%d − 1/%d = %d/%d → time = ==%s hours==\n%s" % (a, b, c, r.numerator, r.denominator, fr(t), facts("work"))
    add("A", q, "%s hours" % fr(t), ["%s hours" % fr(x) for x in (F(a * b, a + b), t + 2, t * 2, F(a + b + c, 3))], e)

def T_work_men():
    M1, D1 = rng.choice([(12, 20), (15, 16), (10, 24), (18, 15), (20, 12), (8, 30), (24, 10)])
    M2 = rng.choice([x for x in (6, 8, 10, 12, 15, 16, 20, 24, 30, 40) if (M1 * D1) % x == 0 and x != M1])
    D2 = M1 * D1 // M2
    q = "%d men can build a wall in %d days. How many days will %d men take to build the same wall?" % (M1, D1, M2)
    e = "M₁D₁ = M₂D₂ → %d × %d = %d × D → D = ==%d days==\nTip: More men → fewer days (inverse proportion).\n%s" % (M1, D1, M2, D2, facts("work"))
    add("A", q, "%d days" % D2, ["%d days" % v for v in (D1 * M2 // M1 if D1 * M2 % M1 == 0 else D2 + 3, D2 + 2, D2 - 2, D1) if v > 0], e)

def T_work_leave():
    a, b = rng.choice([(10, 15), (12, 24), (20, 30), (15, 30), (12, 18), (20, 60), (18, 36), (16, 48)])
    k = rng.choice([3, 4, 5, 6])
    done = F(k, a) + F(k, b)
    if done >= 1: return
    rem = (1 - done) * b
    if rem.denominator != 1: return
    q = "A and B can do a work in %d and %d days. They work together for %d days and then A leaves. In how many more days will B finish the work?" % (a, b, k)
    e = "In %d days they finish %d(1/%d + 1/%d) = %s. Left = %s → B needs %s × %d = ==%s days==\n%s" % (k, k, a, b, fr(done), fr(1 - done), fr(1 - done), b, fr(rem), facts("work"))
    add("A", q, "%s days" % fr(rem), ["%s days" % fr(x) for x in (rem + 2, rem + k, rem - 1, F(a * b, a + b))], e)

def T_work_wage():
    a, b = rng.choice([(6, 8), (10, 15), (12, 18), (5, 10), (8, 12), (20, 30)]); W = rng.choice([1200, 1500, 2000, 2400, 3000, 3600])
    shA = F(W) * b / (a + b)
    if shA.denominator != 1: return
    q = "A can do a job in %d days and B in %d days. They finish it together and get %s. What is A's share?" % (a, b, rs(W))
    e = "Work done is in the ratio of efficiency 1/%d : 1/%d = %d : %d → A's share = %s × %d/%d = ==%s==\nTip: The faster worker (fewer days) gets more.\n%s" % (a, b, b, a, rs(W), b, a + b, rs(shA), facts("work"))
    add("A", q, rs(shA), [rs(W - shA), rs(W // 2), rs(shA + 100), rs(W * a // (a + b))], e)

def T_work_eff():
    k, t = rng.choice([(2, 12), (2, 14), (3, 16), (2, 20), (3, 12), (2, 10), (3, 20)])
    A = F(t * (k + 1), k)
    if A.denominator != 1: return
    q = "A is %s as efficient as B. Together they finish a work in %d days. How long will A alone take?" % ({2: "twice", 3: "three times"}[k], t)
    e = "Efficiency A : B = %d : 1 → together %d units/day. Work = %d × %d = %d units → A alone = %d ÷ %d = ==%d days==\n%s" % (k, k + 1, k + 1, t, (k + 1) * t, (k + 1) * t, k, A, facts("work"))
    add("A", q, "%d days" % A, ["%d days" % v for v in (t * (k + 1), A + t, t * 2, A + 3) if v != A], e)

def T_area_path():
    l, b, w = rng.choice([(20, 15, 2), (30, 20, 2), (40, 30, 3), (25, 20, 2), (50, 40, 5), (60, 40, 2), (30, 24, 3)])
    out = (l + 2 * w) * (b + 2 * w) - l * b
    q = "A rectangular lawn %d m × %d m has a path %d m wide all around it (outside). Find the area of the path." % (l, b, w)
    e = "Outer = %d × %d = %d m², lawn = %d m² → path = ==%d m²==\nTip: Outside path area = 2w(l + b) + 4w².\n%s" % (l + 2 * w, b + 2 * w, (l + 2 * w) * (b + 2 * w), l * b, out, facts("area"))
    add("A", q, "%d m²" % out, ["%d m²" % v for v in (2 * w * (l + b), out + 4 * w * w, (l - 2 * w) * (b - 2 * w), out - 4 * w * w) if v != out], e)

def T_area_circle():
    r = rng.choice([7, 14, 21, 28, 35, 42, 3.5, 10.5]); C = F(44, 7) * F(r).limit_denominator(2); A = F(22, 7) * F(r).limit_denominator(2) ** 2
    if A.denominator != 1 or C.denominator != 1: return
    mode = rng.randint(0, 2)
    if mode == 0:
        q = "The circumference of a circle is %s cm. Find its area. (π = 22/7)" % fr(C)
        e = "2πr = %s → r = %s cm → area = 22/7 × %s² = ==%s cm²==\n%s" % (fr(C), fr(F(r).limit_denominator(2)), fr(F(r).limit_denominator(2)), inr(A), facts("area"))
        add("A", q, "%s cm²" % inr(A), ["%s cm²" % inr(v) for v in (A * 2, A + 44, C * 2, A // 2)], e)
    elif mode == 1:
        n = rng.choice([100, 200, 250, 500, 1000])
        d = C * n
        q = "A wheel of radius %s cm makes %d revolutions. How far does it travel? (π = 22/7)" % (fr(F(r).limit_denominator(2)), n)
        e = "One revolution = circumference = 2 × 22/7 × %s = %s cm → %d × %s = %s cm = ==%s m==\n%s" % (fr(F(r).limit_denominator(2)), fr(C), n, fr(C), inr(d), fr(d / 100), facts("area"))
        add("A", q, "%s m" % fr(d / 100), ["%s m" % fr(v) for v in (d / 200, d / 50, d / 100 + 22, A * n / 100)], e)
    else:
        P = C / 2 + 2 * F(r).limit_denominator(2)
        q = "Find the perimeter of a semicircular plate of radius %s cm. (π = 22/7)" % fr(F(r).limit_denominator(2))
        e = "Perimeter = πr + 2r = %s + %s = ==%s cm==\nTip: Don't forget the straight edge (the diameter).\n%s" % (fr(C / 2), fr(2 * F(r).limit_denominator(2)), fr(P), facts("area"))
        add("A", q, "%s cm" % fr(P), ["%s cm" % fr(v) for v in (C / 2, C, P + 7, P - F(r).limit_denominator(2))], e)

def T_area_rhombus():
    a, b = rng.choice([(6, 8), (10, 24), (12, 16), (16, 30), (18, 24), (14, 48), (24, 32), (20, 48)])
    s = isqrt((a // 2) ** 2 + (b // 2) ** 2)
    if rng.random() < .5:
        q = "The diagonals of a rhombus are %d cm and %d cm. Find its area." % (a, b)
        e = "Area = ½ × d₁ × d₂ = ½ × %d × %d = ==%d cm²==\n%s" % (a, b, a * b // 2, facts("area"))
        add("A", q, "%d cm²" % (a * b // 2), ["%d cm²" % v for v in (a * b, a + b, 4 * s * 2, a * b // 4)], e)
    else:
        q = "The diagonals of a rhombus are %d cm and %d cm. Find its perimeter." % (a, b)
        e = "Diagonals bisect at right angles → side = √(%d² + %d²) = %d cm → perimeter = 4 × %d = ==%d cm==\n%s" % (a // 2, b // 2, s, s, 4 * s, facts("area"))
        add("A", q, "%d cm" % (4 * s), ["%d cm" % v for v in (2 * (a + b), 4 * s + 4, a * b // 2, 2 * s)], e)

def T_area_rect():
    a, b, c = rng.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25), (20, 21, 29)])
    k = rng.choice([1, 2, 3])
    l, w, d = b * k, a * k, c * k
    if rng.random() < .5:
        q = "The length and breadth of a rectangle are %d m and %d m. Find its diagonal." % (l, w)
        e = "Diagonal = √(%d² + %d²) = √%d = ==%d m==\n%s" % (l, w, d * d, d, facts("area"))
        add("A", q, "%d m" % d, ["%d m" % v for v in (l + w, d + 1, d - 1, 2 * (l + w))], e)
    else:
        q = "The diagonal of a rectangle is %d m and its length is %d m. Find its area." % (d, l)
        e = "Breadth = √(%d² − %d²) = %d m → area = %d × %d = ==%d m²==\n%s" % (d, l, w, l, w, l * w, facts("area"))
        add("A", q, "%d m²" % (l * w), ["%d m²" % v for v in (d * l, 2 * (l + w), l * w + l, d * w)], e)

def T_area_sq():
    x = rng.choice([10, 20, 30, 40, 50, 25, 5])
    inc = 2 * x + F(x * x, 100)
    q = "If each side of a square is increased by %d%%, by what percent does its area increase?" % x
    e = "(1 + %d/100)² = %s → increase = ==%s==\n%s" % (x, fr(F(100 + x, 100) ** 2), pct(inc), facts("area"))
    add("A", q, pct(inc), [pct(2 * x), pct(x), pct(inc + 4), pct(x * x // 10 if x * x // 10 else x + 1)], e)

def T_area_sqdiag():
    d = rng.choice([10, 12, 14, 16, 20, 8, 18, 24])
    q = "The diagonal of a square is %d cm. Find its area." % d
    e = "Area = ½ × d² = ½ × %d = ==%d cm²==\n%s" % (d * d, d * d // 2, facts("area"))
    add("A", q, "%d cm²" % (d * d // 2), ["%d cm²" % v for v in (d * d, d * d // 4, 2 * d, d * d // 2 + d)], e)

def T_vol_cube():
    a = rng.choice([3, 4, 5, 6, 7, 8, 9, 10, 12])
    if rng.random() < .5:
        q = "The total surface area of a cube is %d cm². Find its volume." % (6 * a * a)
        e = "6a² = %d → a² = %d → a = %d cm → volume = %d³ = ==%d cm³==\n%s" % (6 * a * a, a * a, a, a, a ** 3, facts("vol"))
        add("A", q, "%d cm³" % a ** 3, ["%d cm³" % v for v in (a * a * 6, (a + 1) ** 3, a ** 3 // 2 if a % 2 == 0 else a ** 3 + a, 4 * a * a)], e)
    else:
        k = rng.choice([2, 3, 4])
        q = "How many cubes of side %d cm can be cut from a cube of side %d cm?" % (a, a * k)
        e = "(%d ÷ %d)³ = %d³ = ==%d==\n%s" % (a * k, a, k, k ** 3, facts("vol"))
        add("A", q, str(k ** 3), [str(v) for v in (k * k, 3 * k, k ** 3 * 2, k ** 3 - 1)], e)

def T_vol_cyl():
    r, h = rng.choice([(7, 10), (14, 5), (7, 20), (3.5, 10), (21, 4), (14, 10), (7, 12)])
    R = F(r).limit_denominator(2)
    V = F(22, 7) * R * R * h; C = F(44, 7) * R * h
    mode = rng.randint(0, 2)
    if mode == 0:
        q = "Find the volume of a cylinder of radius %s cm and height %d cm. (π = 22/7)" % (fr(R), h)
        e = "V = πr²h = 22/7 × %s² × %d = ==%s cm³==\n%s" % (fr(R), h, inr(V), facts("vol"))
        add("A", q, "%s cm³" % inr(V), ["%s cm³" % inr(v) for v in (C, V * 2, V / 3, V + 154)], e)
    elif mode == 1:
        q = "Find the curved surface area of a cylinder of radius %s cm and height %d cm. (π = 22/7)" % (fr(R), h)
        e = "CSA = 2πrh = 2 × 22/7 × %s × %d = ==%s cm²==\n%s" % (fr(R), h, inr(C), facts("vol"))
        add("A", q, "%s cm²" % inr(C), ["%s cm²" % inr(v) for v in (V, C / 2, C + F(44, 7) * R * R, C * 2)], e)
    else:
        L = V / 1000
        q = "A cylindrical tank has radius %s cm and height %d cm. How many litres of water can it hold? (π = 22/7)" % (fr(R * 10), h * 10)
        L = F(22, 7) * (R * 10) ** 2 * h * 10 / 1000
        e = "V = 22/7 × %s² × %d = %s cm³ = ==%s litres== (1 litre = 1000 cm³)\n%s" % (fr(R * 10), h * 10, inr(L * 1000), fr(L), facts("vol"))
        add("A", q, "%s litres" % fr(L), ["%s litres" % fr(v) for v in (L * 10, L / 10, L * 2, L + 44)], e)

def T_vol_sphere():
    R, r = rng.choice([(6, 2), (8, 2), (9, 3), (12, 3), (10, 5), (12, 4), (6, 3), (15, 5)])
    if rng.random() < .5:
        q = "A metal sphere of radius %d cm is melted and recast into small spheres of radius %d cm. How many small spheres are made?" % (R, r)
        e = "Number = (%d/%d)³ = %d³ = ==%d==\n%s" % (R, r, R // r, (R // r) ** 3, facts("vol"))
        add("A", q, str((R // r) ** 3), [str(v) for v in ((R // r) ** 2, R // r * 3, (R // r) ** 3 * 2, (R // r) ** 3 - 1)], e)
    else:
        k = rng.choice([2, 3])
        q = "If the radius of a sphere is made %s, its volume becomes how many times?" % {2: "double", 3: "three times"}[k]
        e = "V ∝ r³ → %d³ = ==%d times==\n%s" % (k, k ** 3, facts("vol"))
        add("A", q, "%d times" % k ** 3, ["%d times" % v for v in (k, k * k, 2 * k ** 3, k ** 3 - 1)], e)

def T_vol_cone():
    r, h = rng.choice([(7, 12), (14, 6), (3, 7), (7, 9), (21, 10), (7, 15), (6, 7)])
    V = F(22, 7) * r * r * h / 3
    if V.denominator != 1: return
    if rng.random() < .5:
        q = "Find the volume of a cone of radius %d cm and height %d cm. (π = 22/7)" % (r, h)
        e = "V = ⅓πr²h = ⅓ × 22/7 × %d² × %d = ==%s cm³==\n%s" % (r, h, inr(V), facts("vol"))
        add("A", q, "%s cm³" % inr(V), ["%s cm³" % inr(v) for v in (V * 3, V * 2, V + 22, V // 2)], e)
    else:
        q = "A cone and a cylinder have the same radius and the same height. The ratio of their volumes is"
        e = "⅓πr²h : πr²h = ==1 : 3==\n%s" % facts("vol")
        add("A", q, "1 : 3", ["3 : 1", "1 : 2", "2 : 3", "1 : 1"], e)

def T_vol_bricks():
    L, B, H = rng.choice([(10, 5, 4), (8, 6, 3), (12, 10, 4), (20, 15, 2), (6, 4, 3)])
    l, b, h = rng.choice([(25, 10, 8), (20, 10, 10), (25, 12.5, 8), (20, 10, 5)])
    n = F(L * B * H * 1000000) / (F(l).limit_denominator(2) * F(b).limit_denominator(2) * F(h).limit_denominator(2))
    if n.denominator != 1: return
    q = "How many bricks of size %s cm × %s cm × %s cm are needed to build a wall %d m × %d m × %d m (ignore mortar)?" % (fr(F(l).limit_denominator(2)), fr(F(b).limit_denominator(2)), fr(F(h).limit_denominator(2)), L, B, H)
    e = "Wall = %d m³ = %s cm³; one brick = %s cm³ → ==%s bricks==\n%s" % (L * B * H, inr(L * B * H * 1000000), fr(F(l).limit_denominator(2) * F(b).limit_denominator(2) * F(h).limit_denominator(2)), inr(n), facts("vol"))
    add("A", q, inr(n), [inr(n * 10), inr(n // 10), inr(n * 2), inr(n + 1000)], e)

def T_ap():
    mode = rng.randint(0, 4)
    if mode == 0:
        a, d, n = rng.randint(2, 15), rng.choice([2, 3, 4, 5, 6, 7]), rng.choice([15, 20, 25, 30, 18, 22])
        q = "Find the %dth term of the AP %d, %d, %d, …" % (n, a, a + d, a + 2 * d)
        t = a + (n - 1) * d
        e = "a_{n} = a + (n − 1)d = %d + %d × %d = ==%d==\n%s" % (a, n - 1, d, t, facts("ap"))
        add("A", q, str(t), [str(v) for v in (a + n * d, t - d, t + 1, a * n)], e)
    elif mode == 1:
        n = rng.choice([20, 25, 30, 40, 50, 60, 75, 100])
        if rng.random() < .5:
            q = "Find the sum of the first %d natural numbers." % n
            e = "n(n + 1)/2 = %d × %d/2 = ==%s==\n%s" % (n, n + 1, inr(n * (n + 1) // 2), facts("ap"))
            add("A", q, inr(n * (n + 1) // 2), [inr(n * n), inr(n * (n - 1) // 2), inr(n * (n + 1)), inr(n * (n + 1) // 2 + n)], e)
        else:
            q = "Find the sum of the first %d odd natural numbers." % n
            e = "Sum of first n odd numbers = n² = %d² = ==%s==\n%s" % (n, inr(n * n), facts("ap"))
            add("A", q, inr(n * n), [inr(n * (n + 1) // 2), inr(n * (n + 1)), inr(n * n - n), inr(2 * n * n)], e)
    elif mode == 2:
        k = rng.choice([3, 4, 6, 8, 9, 11, 12, 13]); m = rng.choice([20, 25, 30, 40, 50])
        q = "Find the sum %d + %d + %d + … + %d." % (k, 2 * k, 3 * k, k * m)
        S = k * m * (m + 1) // 2
        e = "= %d(1 + 2 + … + %d) = %d × %d × %d/2 = ==%s==\n%s" % (k, m, k, m, m + 1, inr(S), facts("ap"))
        add("A", q, inr(S), [inr(S - k * m), inr(S + k * m), inr(k * m * m // 2), inr(S + k)], e)
    elif mode == 3:
        a, d = rng.randint(3, 20), rng.choice([3, 4, 5, 6, 7]); n = rng.randint(18, 45)
        l = a + (n - 1) * d
        q = "How many terms are there in the AP %d, %d, %d, …, %d?" % (a, a + d, a + 2 * d, l)
        e = "n = (last − first)/d + 1 = (%d − %d)/%d + 1 = ==%d==\n%s" % (l, a, d, n, facts("ap"))
        add("A", q, str(n), [str(v) for v in (n - 1, n + 1, l // d, n + 2)], e)
    else:
        n = rng.choice([10, 12, 15, 20, 9])
        S = (n * (n + 1) // 2) ** 2
        q = "Find the value of 1³ + 2³ + 3³ + … + %d³." % n
        e = "= [n(n + 1)/2]² = %d² = ==%s==\n%s" % (n * (n + 1) // 2, inr(S), facts("ap"))
        add("A", q, inr(S), [inr(n * (n + 1) * (2 * n + 1) // 6), inr(S - n ** 3), inr(n * (n + 1) // 2 * n), inr(S + 100)], e)

def T_avg():
    mode = rng.randint(0, 2)
    if mode == 0:
        n, a = rng.choice([(5, 40), (10, 25), (6, 30), (8, 45), (20, 35), (12, 50)]); new = rng.randint(a + 5, a + 3 * n + 5)
        na = F(n * a + new, n + 1)
        if na.denominator != 1: return
        q = "The average of %d numbers is %d. When one more number is added the average becomes %s. What is the new number?" % (n, a, fr(na))
        e = "New total %d × %s = %d, old total %d × %d = %d → new number = ==%d==\n%s" % (n + 1, fr(na), (n + 1) * na, n, a, n * a, new, facts("avg"))
        add("A", q, str(new), [str(v) for v in (new - (n + 1), na, new + n, new - 1)], e)
    elif mode == 1:
        n = rng.choice([20, 25, 30, 50, 100, 40])
        kind = rng.choice(["natural", "even"])
        avg = F(n + 1, 2) if kind == "natural" else F(n + 1)
        q = "Find the average of the first %d %s numbers." % (n, "natural" if kind == "natural" else "even natural")
        e = ("Average of 1 to n = (n + 1)/2 = ==%s==\n%s" % (fr(avg), facts("avg")) if kind == "natural" else "2 + 4 + … + 2n = n(n + 1) → average = n + 1 = ==%s==\n%s" % (fr(avg), facts("avg")))
        add("A", q, fr(avg), [fr(avg + 1), fr(avg - 1), fr(n), fr(avg * 2)], e)
    else:
        n, a, k = rng.choice([(5, 20, 4), (8, 15, 3), (10, 30, 5), (6, 12, 2), (7, 18, 6)])
        q = "The average of %d numbers is %d. If each number is multiplied by %d, what is the new average?" % (n, a, k)
        e = "Every item × %d → average × %d = ==%d==\n%s" % (k, k, a * k, facts("avg"))
        add("A", q, str(a * k), [str(v) for v in (a + k, a * k * n, a, a * k + k)], e)

def T_simp():
    mode = rng.randint(0, 4)
    if mode == 0:
        a, b = rng.choice([(87, 13), (75, 25), (68, 32), (99, 1), (55, 45), (123, 77), (346, 54)])
        q = "Simplify: (%d × %d − %d × %d) ÷ (%d − %d)" % (a, a, b, b, a, b)
        e = "a² − b² = (a + b)(a − b) → answer = a + b = ==%d==\n%s" % (a + b, facts("simp"))
        add("A", q, str(a + b), [str(a - b), str(a * b // 100 or 1), str(a + b + 10), str(2 * a)], e)
    elif mode == 1:
        a, b, c = rng.choice([(47, 98, 2), (365, 99, 1), (128, 75, 25), (56, 999, 1), (73, 64, 36), (248, 97, 3)])
        q = "Evaluate %d × %d + %d × %d." % (a, b, a, c)
        e = "= %d × (%d + %d) = %d × %d = ==%s==\n%s" % (a, b, c, a, b + c, inr(a * (b + c)), facts("simp"))
        add("A", q, inr(a * (b + c)), [inr(a * (b + c) + a), inr(a * (b + c) - a), inr(a * b), inr(a * (b + c) * 10)], e)
    elif mode == 2:
        a, b = rng.choice([(7, 3), (12, 8), (15, 5), (25, 15), (11, 9), (2.5, 1.5)])
        A, B = F(a).limit_denominator(2), F(b).limit_denominator(2)
        q = "Simplify: (%s + %s)² − (%s − %s)²" % (fr(A), fr(B), fr(A), fr(B))
        e = "(a + b)² − (a − b)² = 4ab = 4 × %s × %s = ==%s==\n%s" % (fr(A), fr(B), fr(4 * A * B), facts("simp"))
        add("A", q, fr(4 * A * B), [fr(2 * A * B), fr(A * A - B * B), fr(4 * A * B + 1), fr(2 * (A * A + B * B))], e)
    elif mode == 3:
        a, b, c, d, f = rng.randint(10, 60), rng.randint(2, 9), rng.randint(2, 9), rng.choice([2, 3, 4, 5, 6]), rng.randint(2, 8)
        dd = d * f
        val = a + b * c - dd // d
        q = "Simplify: %d + %d × %d − %d ÷ %d" % (a, b, c, dd, d)
        e = "BODMAS: %d × %d = %d and %d ÷ %d = %d → %d + %d − %d = ==%d==\n%s" % (b, c, b * c, dd, d, f, a, b * c, f, val, facts("simp"))
        wrong = (a + b) * c - f
        add("A", q, str(val), [str(wrong), str(a + b * c - dd + d), str(val + 2), str((a + b * c - dd) // d)], e)
    else:
        xs = rng.sample([16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225], 3)
        s = sum(isqrt(x) for x in xs)
        q = "Find the value of √%d + √%d + √%d." % tuple(xs)
        e = "%d + %d + %d = ==%d==\n• Squares to remember: 11² = 121, 12² = 144, 13² = 169, 14² = 196, 15² = 225.\n• √(a + b) is NOT √a + √b." % (isqrt(xs[0]), isqrt(xs[1]), isqrt(xs[2]), s)
        add("A", q, str(s), [str(isqrt(sum(xs))), str(s + 1), str(s - 2), str(s + 3)], e)

A_PLAN = [  # (template, weight) — weights follow how often TNPSC asks each area
 (T_ratio_abc, 4), (T_ratio_share, 4), (T_ratio_expr, 3), (T_ratio_mean, 3), (T_ratio_ages, 4),
 (T_pct_consume, 2), (T_pct_updown, 2), (T_pct_succ, 2), (T_pct_more, 2), (T_pct_votes, 2), (T_pct_pass, 2), (T_pct_of, 2),
 (T_pl_basic, 2), (T_pl_cp, 2), (T_pl_disc, 2), (T_pl_same, 1), (T_pl_markup, 2), (T_pl_articles, 2),
 (T_hcf_prod, 3), (T_hcf_lcm_rem, 3), (T_hcf_rems, 2), (T_hcf_same_rem, 2), (T_hcf_bells, 3), (T_hcf_tiles, 2), (T_hcf_frac, 2), (T_hcf_ratio, 2), (T_hcf_greatest4, 2),
 (T_si_basic, 7), (T_si_two, 3), (T_si_times, 3),
 (T_ci_basic, 4), (T_ci_diff, 4), (T_ci_half, 2), (T_ci_power, 1),
 (T_work_two, 3), (T_work_back, 2), (T_work_pipes, 3), (T_work_men, 3), (T_work_leave, 2), (T_work_wage, 2), (T_work_eff, 2),
 (T_area_path, 2), (T_area_circle, 3), (T_area_rhombus, 2), (T_area_rect, 2), (T_area_sq, 1), (T_area_sqdiag, 1),
 (T_vol_cube, 2), (T_vol_cyl, 3), (T_vol_sphere, 2), (T_vol_cone, 2), (T_vol_bricks, 1),
 (T_ap, 6), (T_avg, 3), (T_simp, 5),
]

# ======================================================================
# REASONING
# ======================================================================
RF = {
 "ns":  ["• Check differences first; if they grow, check the differences of the differences.",
         "• Look for ×, squares (n²), cubes (n³), n² ± 1 or two series mixed alternately.",
         "• Squares 1–20 and cubes 1–12 save a lot of time in series questions."],
 "ls":  ["• Letter positions: A1 E5 J10 O15 T20 Z26 — remember 'EJOTY' (5, 10, 15, 20, 25).",
         "• Opposite letters add up to 27: A–Z, B–Y, C–X, M–N.",
         "• In letter series, find the gap between letters inside a group and between groups."],
 "cd":  ["• Write the position numbers of both words and compare letter by letter.",
         "• Common codes: shift +k / −k, opposite letter (27 − n), reverse order, position sum.",
         "• Opposite letters add up to 27: A–Z, B–Y, C–X, M–N."],
 "odd": ["• Test simple properties first: even/odd, prime, square, cube, multiple of a number.",
         "• For letter groups, find the gap pattern inside each group."],
 "sym": ["• Replace every symbol first, then apply BODMAS.",
         "• BODMAS: Brackets, Orders, Division, Multiplication, Addition, Subtraction."],
 "puz": ["• Try common rules: a × b ± a, a² + b², a × b + (a + b), (a + b) × (a − b).",
         "• The rule must work for EVERY given example before you use it."],
 "rel": ["• Draw a small family tree: + for male, − for female, = for couple.",
         "• 'Only son of my father' = me (if I am male) · 'my mother's only daughter' = me (if I am female) or my sister."],
 "cal": ["• Odd days: normal year 1, leap year 2 · 7 days later is the same weekday.",
         "• Leap year: divisible by 4; century years must be divisible by 400.",
         "• Clock angle = |30H − 5.5M| · the hands coincide 11 times in 12 hours."],
 "dir": ["• Directions: N up, S down, E right, W left — draw it.",
         "• Pythagorean triples (3-4-5, 6-8-10, 5-12-13) give the shortest distance quickly."],
 "rank": ["• Total = position from top + position from bottom − 1.",
          "• Letter positions from the right = 27 − position from the left."],
}
def rf(k, n=2): return "\n".join(rng.sample(RF[k], min(n, len(RF[k]))))
L = lambda i: chr(64 + i)
P = lambda c: ord(c) - 64

def R_series():
    kind = rng.randint(0, 9); s0 = rng.randint(2, 12)
    if kind == 0:
        d = rng.choice([3, 4, 6, 7, 9, 11, 13]); seq = [s0 + d * i for i in range(6)]; how = "add %d each time" % d
    elif kind == 1:
        k = rng.choice([2, 3]); s0 = rng.randint(2, 7); seq = [s0 * k ** i for i in range(6)]; how = "× %d each time" % k
    elif kind == 2:
        st = rng.randint(1, 6); c = rng.choice([1, -1, 2, 3]); seq = [(st + i) ** 2 + c for i in range(6)]; how = "n² %s %d (n = %d, %d, …)" % ("+" if c > 0 else "−", abs(c), st, st + 1)
    elif kind == 3:
        st = rng.randint(1, 4); c = rng.choice([0, 1, -1, 2]); seq = [(st + i) ** 3 + c for i in range(6)]; how = "n³%s (n = %d, %d, …)" % ((" %s %d" % ("+" if c > 0 else "−", abs(c))) if c else "", st, st + 1)
    elif kind == 4:
        a = rng.choice([2, 3, 4]); seq = [s0]; d = a
        for i in range(5): seq.append(seq[-1] + d); d += a
        how = "differences grow by %d (%s)" % (a, ", ".join(str(seq[i + 1] - seq[i]) for i in range(5)))
    elif kind == 5:
        k, c = rng.choice([(2, 1), (2, -1), (3, 1), (2, 2), (3, -1)]); seq = [rng.randint(2, 5)]
        for i in range(5): seq.append(seq[-1] * k + c)
        how = "×%d then %s%d" % (k, "+" if c > 0 else "−", abs(c))
    elif kind == 6:
        seq = [rng.randint(1, 4)]
        for i in range(5): seq.append(seq[-1] * (i + 1) + (0 if rng.random() < 2 else 0))
        how = "×1, ×2, ×3, ×4, ×5"
    elif kind == 7:
        a, b = rng.randint(2, 6), rng.randint(20, 40); da, db = rng.choice([2, 3, 4]), rng.choice([-2, -3, -5, 5])
        seq = []
        for i in range(3): seq += [a + da * i, b + db * i]
        how = "two series mixed: %d, %d, %d … and %d, %d, %d …" % (seq[0], seq[2], seq[4], seq[1], seq[3], seq[5])
    elif kind == 8:
        pr = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]; st = rng.randint(0, 7); seq = pr[st:st + 6]; how = "consecutive prime numbers"
    else:
        a, b = rng.randint(1, 5), rng.randint(1, 6); seq = [a, b]
        for i in range(4): seq.append(seq[-1] + seq[-2])
        how = "each term = sum of the two before it"
    ans = seq[-1]
    if rng.random() < .6:
        q = "Find the next term: %s, ?" % ", ".join(map(str, seq[:-1]))
    else:
        i = rng.randint(1, 4); ans = seq[i]
        q = "Find the missing term: %s" % ", ".join("?" if j == i else str(x) for j, x in enumerate(seq))
    e = "Pattern: %s → ==%d==\n%s" % (how, ans, rf("ns"))
    add("R", q, str(ans), [str(v) for v in (ans + 1, ans - 1, ans + 2, ans - 2, ans + 3) if v > 0], e)

def R_letters():
    kind = rng.randint(0, 2)
    if kind == 0:
        st, g, d = rng.randint(1, 6), rng.choice([1, 2]), rng.choice([3, 4, 5, 6])
        groups = ["".join(L(st + j * d + k * g) for k in range(3)) for j in range(5)]
        if P(groups[-1][-1]) > 26 or any(P(c) < 1 for c in groups[-1]): return
        i = rng.randint(1, 4)
        q = "Find the missing group: %s" % ", ".join("?" if j == i else x for j, x in enumerate(groups))
        e = "Inside a group letters go +%d; each group starts %d letters after the previous one → ==%s==\n%s" % (g, d, groups[i], rf("ls"))
        ans = groups[i]
        w = [ans[0] + ans[2] + ans[1], L(P(ans[0]) + 1) + ans[1:], ans[:2] + L(P(ans[2]) + 1), ans[::-1]]
        add("R", q, ans, w, e)
    elif kind == 1:
        st, d = rng.randint(1, 4), rng.choice([2, 3, 4, 5])
        seq = [L(st + d * i) for i in range(6) if st + d * i <= 26]
        if len(seq) < 6: return
        q = "Find the next letter: %s, ?" % ", ".join(seq[:-1])
        e = "Each letter moves +%d (%s) → ==%s==\n%s" % (d, ", ".join(str(P(c)) for c in seq), seq[-1], rf("ls"))
        a = seq[-1]
        add("R", q, a, [L(P(a) + 1) if P(a) < 26 else "Y", L(P(a) - 1), L(P(a) - 2), L(min(26, P(a) + 2))], e)
    else:
        n = rng.randint(4, 16); k = rng.randint(3, 9); side = rng.choice(["left", "right"])
        if side == "left": pos = n + k
        else: pos = n - k
        if not 1 <= pos <= 26: return
        q = "Which letter is %d%s to the %s of the %d%s letter from the left in the English alphabet?" % (k, "th" if k > 3 else ["", "st", "nd", "rd"][k], side, n, "th" if 3 < n < 21 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))
        e = "%d%s letter = %s (%d); %s %d → %d = ==%s==\n%s" % (n, "th", L(n), n, "+" if side == "right" else "−", k, pos, L(pos), rf("rank"))
        # 'right' means later in alphabet
        pos = n + k if side == "right" else n - k
        if not 1 <= pos <= 26: return
        e = "%dth letter from the left = %s. Moving %d to the %s → position %d = ==%s==\n%s" % (n, L(n), k, side, pos, L(pos), rf("rank"))
        add("R", q, L(pos), [L(x) for x in (n - k if side == "right" else n + k, pos + 1, pos - 1, 27 - pos) if 1 <= x <= 26 and x != pos], e)

WORDS = ["PEN", "BOOK", "TIGER", "MANGO", "RIVER", "CHAIR", "PLANT", "WATER", "HOUSE", "TRAIN", "PAPER", "LIGHT", "SCHOOL", "MOTHER", "GARDEN", "MARKET", "TEMPLE", "FLOWER", "BRIDGE", "CANDLE", "SILVER", "GOLD", "STAR", "MOON", "RAIN", "FARM", "LAMP", "KITE", "BOAT", "ROAD", "CLOUD", "STONE", "SUGAR", "TABLE", "WINDOW", "PENCIL", "RABBIT", "DOCTOR", "NATION", "PLANET", "ORANGE", "LEMON"]
def shift(w, k): return "".join(L((P(c) - 1 + k) % 26 + 1) for c in w)
def R_code():
    kind = rng.randint(0, 4); w1, w2 = rng.sample(WORDS, 2)
    if kind == 0:
        k = rng.choice([1, 2, 3, -1, -2])
        c1, c2 = shift(w1, k), shift(w2, k)
        q = "In a certain code, %s is written as %s. How is %s written in that code?" % (w1, c1, w2)
        e = "Each letter moves %s%d (%s → %s) → %s becomes ==%s==\n%s" % ("+" if k > 0 else "−", abs(k), w1[0], c1[0], w2, c2, rf("cd"))
        add("R", q, c2, [shift(w2, -k), shift(w2, k + (1 if k > 0 else -1)), shift(w2, k)[::-1], shift(w2, k)[:-1] + w2[-1]], e)
    elif kind == 1:
        o = lambda w: "".join(L(27 - P(c)) for c in w)
        q = "If %s is coded as %s, how is %s coded?" % (w1, o(w1), w2)
        e = "Each letter is replaced by its opposite (A↔Z, B↔Y…; positions add to 27) → ==%s==\n%s" % (o(w2), rf("cd"))
        add("R", q, o(w2), [o(w2)[::-1], shift(w2, 1), o(shift(w2, 1)), shift(o(w2), 1)], e)
    elif kind == 2:
        q = "In a certain code, %s is written as %s. How is %s written?" % (w1, w1[::-1], w2)
        e = "The letters are written in reverse order → ==%s==\n%s" % (w2[::-1], rf("cd"))
        add("R", q, w2[::-1], [w2[1:] + w2[0], w2[-1] + w2[:-1], shift(w2[::-1], 1), w2[::-1][1:] + w2[::-1][0]], e)
    elif kind == 3:
        v1, v2 = sum(P(c) for c in w1), sum(P(c) for c in w2)
        q = "If %s = %d, then %s = ? (A = 1, B = 2, …, Z = 26)" % (w1, v1, w2)
        e = "Add the letter positions: %s = %s → ==%d==\n%s" % (w2, " + ".join(str(P(c)) for c in w2), v2, rf("cd"))
        add("R", q, str(v2), [str(v2 + 1), str(v2 - 2), str(v2 + len(w2)), str(sum(27 - P(c) for c in w2))], e)
    else:
        q = "If %s is written as %s, how is %s written? (A = 1, B = 2, …)" % (w1, "-".join(str(P(c)) for c in w1), w2)
        c2 = "-".join(str(P(c)) for c in w2)
        e = "Each letter is written as its position number → ==%s==\n%s" % (c2, rf("cd"))
        add("R", q, c2, ["-".join(str(P(c) + 1) for c in w2), "-".join(str(27 - P(c)) for c in w2), "-".join(str(P(c)) for c in w2[::-1]), "-".join(str(P(c) - 1) for c in w2)], e)

def R_analogy():
    kind = rng.randint(0, 2)
    if kind == 0:
        k = rng.choice([1, 2, 3, 4]); a, b = rng.sample(["AC", "BD", "CF", "DH", "EG", "FK", "GJ", "HM", "KP", "LO", "MR", "PT", "JN"], 2)
        q = "%s : %s :: %s : ?" % (a, shift(a, k), b)
        e = "Each letter moves +%d → %s becomes ==%s==\n%s" % (k, b, shift(b, k), rf("ls"))
        add("R", q, shift(b, k), [shift(b, k + 1), shift(b, k - 1) if k > 1 else shift(b, 5), shift(b, k)[::-1], shift(b, -k)], e)
    elif kind == 1:
        f = rng.choice([("n²", lambda n: n * n), ("n³", lambda n: n ** 3), ("n² + 1", lambda n: n * n + 1), ("n² − 1", lambda n: n * n - 1), ("n(n + 1)", lambda n: n * (n + 1))])
        a, b = rng.sample(range(3, 13), 2)
        q = "%d : %d :: %d : ?" % (a, f[1](a), b)
        e = "Rule: n → %s. So %d → ==%d==\n%s" % (f[0], b, f[1](b), rf("ns"))
        v = f[1](b)
        add("R", q, str(v), [str(x) for x in (v + 1, v - 1, v + b, b * b if v != b * b else b ** 3)], e)
    else:
        w1, w2 = rng.sample([w for w in WORDS if len(w) <= 5], 2)
        o = lambda w: "".join(L(27 - P(c)) for c in w)
        q = "%s : %s :: %s : ?" % (w1, o(w1), w2)
        e = "Each letter is paired with its opposite letter (A↔Z, B↔Y …) → ==%s==\n%s" % (o(w2), rf("cd"))
        add("R", q, o(w2), [o(w2)[::-1], shift(w2, 1), shift(o(w2), 1), o(w2)[1:] + o(w2)[0]], e)

def R_odd():
    kind = rng.randint(0, 4)
    if kind == 0:
        base = [n * n for n in rng.sample(range(4, 20), 4)]; odd = rng.choice([x for x in range(20, 400) if isqrt(x) ** 2 != x and x % 2 == base[0] % 2])
        prop, nm = base, "perfect squares"
    elif kind == 1:
        pr = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        base = rng.sample(pr, 4); odd = rng.choice([51, 57, 87, 91, 49, 77, 33, 39, 69, 93, 21, 63])
        nm = "prime numbers"
    elif kind == 2:
        k = rng.choice([7, 11, 13, 17]); base = [k * m for m in rng.sample(range(3, 12), 4)]; odd = k * rng.randint(3, 11) + rng.choice([1, 2, 3])
        nm = "multiples of %d" % k
    elif kind == 3:
        base = [n ** 3 for n in rng.sample(range(2, 11), 4)]; odd = rng.choice([x for x in (100, 144, 200, 250, 300, 400, 500, 600, 700) if round(x ** (1 / 3)) ** 3 != x])
        nm = "perfect cubes"
    else:
        g = rng.choice([1, 2, 3]); starts = rng.sample(range(1, 26 - 2 * g), 4)
        base = ["".join(L(s + i * g) for i in range(3)) for s in starts]
        s = rng.randint(1, 20); odd = L(s) + L(s + g) + L(s + g + 1 if g != 1 else s + 3)
        items = base + [odd]; rng.shuffle(items)
        q = "Find the odd one out: %s" % ", ".join(items)
        e = "In the others the letters move +%d each time; ==%s== breaks the pattern.\n%s" % (g, odd, rf("odd") + "\n" + RF["ls"][0])
        add("R", q, odd, base[:3], e); return
    items = base + [odd]; rng.shuffle(items)
    q = "Find the odd one out: %s" % ", ".join(map(str, items))
    e = "All the others are %s; ==%d== is not.\n%s" % (nm, odd, rf("odd"))
    add("R", q, str(odd), [str(x) for x in base[:3]], e)

def R_symbol():
    ops = {"+": lambda a, b: a + b, "−": lambda a, b: a - b, "×": lambda a, b: a * b, "÷": lambda a, b: a // b}
    for _ in range(40):
        perm = rng.sample(["+", "−", "×", "÷"], 4)
        m = dict(zip(["+", "−", "×", "÷"], perm))  # shown symbol -> real
        if any(k == v for k, v in m.items()): continue
        a, b, c, d, e_ = rng.randint(10, 40), rng.randint(2, 9), rng.randint(2, 9), rng.choice([2, 3, 4, 5]), rng.randint(2, 9)
        shown = ["+", "−", "×", "÷"]; rng.shuffle(shown)
        # expression a s1 b s2 c s3 (d*k) s4? keep 3 operators
        nums = [a, b, c, d * e_]
        s = shown[:3]
        real = [m[x] for x in s]
        # make divisions exact: put the ÷ before a divisible number
        expr = "%d %s %d %s %d %s %d" % (nums[0], real[0], nums[1], real[1], nums[2], real[2], nums[3])
        try:
            val = eval(expr.replace("×", "*").replace("÷", "/").replace("−", "-"))
        except ZeroDivisionError: continue
        if val != int(val) or val < 0: continue
        val = int(val)
        mapping = ", ".join("'%s' means %s" % (k, v) for k, v in m.items() if k in s)
        q = "If %s, then find the value of %d %s %d %s %d %s %d." % (mapping, nums[0], s[0], nums[1], s[1], nums[2], s[2], nums[3])
        e = "Replace the symbols: %s → BODMAS → ==%d==\n%s" % (expr, val, rf("sym"))
        direct = eval(("%d %s %d %s %d %s %d" % (nums[0], s[0], nums[1], s[1], nums[2], s[2], nums[3])).replace("×", "*").replace("÷", "/").replace("−", "-"))
        w = [str(int(direct)) if direct == int(direct) and direct >= 0 else str(val + 4), str(val + 2), str(val - 3), str(val + 10)]
        if add("R", q, str(val), w, e): return

def R_puzzle():
    rules = [("a × b + a", lambda a, b: a * b + a), ("a × b + b", lambda a, b: a * b + b), ("a² + b²", lambda a, b: a * a + b * b),
             ("a × b − (a + b)", lambda a, b: a * b - a - b), ("(a + b) × (a − b)", lambda a, b: (a + b) * (a - b)),
             ("a × b + (a + b)", lambda a, b: a * b + a + b), ("a² − b", lambda a, b: a * a - b), ("2a + 3b", lambda a, b: 2 * a + 3 * b)]
    nm, f = rng.choice(rules)
    pairs = []
    while len(pairs) < 3:
        a, b = rng.randint(3, 9), rng.randint(2, 8)
        if (nm.startswith("(a + b) × (a − b)") or nm == "a² − b") and a <= b: continue
        if (a, b) not in pairs: pairs.append((a, b))
    q = "If %d + %d = %d and %d + %d = %d, then %d + %d = ?" % (pairs[0][0], pairs[0][1], f(*pairs[0]), pairs[1][0], pairs[1][1], f(*pairs[1]), pairs[2][0], pairs[2][1])
    v = f(*pairs[2])
    e = "Rule: a + b means %s. Check: %d, %d ✓ → %d + %d = ==%d==\n%s" % (nm, f(*pairs[0]), f(*pairs[1]), pairs[2][0], pairs[2][1], v, rf("puz"))
    add("R", q, str(v), [str(x) for x in (pairs[2][0] + pairs[2][1], v + 1, v - 2, pairs[2][0] * pairs[2][1]) if x != v], e)

MALE = ["Ravi", "Kumar", "Arun", "Senthil", "Murugan", "Karthik", "Bala", "Vijay", "Siva", "Gopal"]
FEMALE = ["Meena", "Priya", "Lakshmi", "Kavitha", "Divya", "Anitha", "Revathi", "Malathi", "Sudha", "Geetha"]
NAMES = set(w.lower() for w in MALE + FEMALE)
REL = [
 ("Pointing to a man, {m} said, 'He is the son of my father's only son.' How is the man related to {m}?", "Son", ["Brother", "Nephew", "Father"], "'My father's only son' is {m} himself, so the man is {m}'s son."),
 ("Pointing to a woman, {m} said, 'She is the daughter of my grandfather's only son.' How is the woman related to {m}?", "Sister", ["Cousin", "Daughter", "Mother"], "Grandfather's only son = {m}'s father, so she is his father's daughter — his sister."),
 ("{f} said to {m}, 'Your mother is the only daughter of my mother.' How is {f} related to {m}?", "Mother", ["Aunt", "Sister", "Grandmother"], "The only daughter of {f}'s mother is {f} herself, so {f} is {m}'s mother."),
 ("Pointing to a photo, {m} said, 'His mother is the only daughter of my mother.' How is {m} related to the person in the photo?", "Maternal uncle", ["Brother", "Father", "Cousin"], "The only daughter of {m}'s mother is {m}'s sister. Her son is {m}'s nephew, so {m} is his maternal uncle."),
 ("{m}'s father is {m2}'s son. How is {m2} related to {m}?", "Grandfather", ["Father", "Uncle", "Brother"], "{m2}'s son is {m}'s father, so {m2} is {m}'s grandfather."),
 ("{f} is the sister of {m}. {m} is the son of {f2}. How is {f2} related to {f}?", "Mother", ["Aunt", "Sister", "Grandmother"], "{m} is {f2}'s son and {f} is {m}'s sister, so {f2} is {f}'s mother."),
 ("A is the brother of B. B is the daughter of C. C is the husband of D. How is D related to A?", "Mother", ["Aunt", "Sister", "Grandmother"], "B is C's daughter, A is B's brother → A is C's son; D is C's wife → D is A's mother."),
 ("Introducing a man, {f} said, 'His wife is the only daughter of my father.' How is the man related to {f}?", "Husband", ["Brother", "Father-in-law", "Son"], "The only daughter of {f}'s father is {f} herself, so the man is her husband."),
 ("{m} is the father of {m2}. {m2} is the brother of {f}. {f} is the mother of {f2}. How is {m} related to {f2}?", "Grandfather", ["Father", "Uncle", "Brother"], "{f} is {m}'s daughter; {f2} is {f}'s child → {m} is {f2}'s grandfather."),
 ("Pointing to a boy, {f} said, 'He is the son of the only son of my mother.' How is the boy related to {f}?", "Nephew", ["Son", "Brother", "Cousin"], "The only son of {f}'s mother is {f}'s brother; his son is {f}'s nephew."),
 ("If P is the mother of Q and Q is the father of R, how is P related to R?", "Grandmother", ["Mother", "Aunt", "Sister"], "P is the mother of R's father, so P is R's (paternal) grandmother."),
 ("{m}'s mother's brother is {m2}. How is {m2} related to {m}?", "Maternal uncle", ["Paternal uncle", "Cousin", "Grandfather"], "A mother's brother is the maternal uncle."),
]
REL_MOCK = [
 ("Pointing to a girl, {m} said, 'She is the only daughter of my father's wife.' How is the girl related to {m}?", "Sister", ["Daughter", "Cousin", "Niece"], "{m}'s father's wife is {m}'s mother; her only daughter is {m}'s sister."),
 ("{f}'s husband's father is {m}. How is {m} related to {f}?", "Father-in-law", ["Father", "Uncle", "Brother-in-law"], "The father of one's husband is one's father-in-law."),
 ("{m} is the son of {m2}. {f} is the wife of {m2}. {f2} is the daughter of {f}. How is {f2} related to {m}?", "Sister", ["Mother", "Cousin", "Aunt"], "{m} and {f2} are both children of {m2} and {f}, so {f2} is {m}'s sister."),
 ("Pointing to an old man, {f} said, 'His son is my son's uncle.' How is the old man related to {f}, if she has no brother?", "Father-in-law", ["Father", "Grandfather", "Uncle"], "{f} has no brother, so her son's uncle is her husband's brother; his father is her husband's father — her father-in-law."),
]
def R_rel(i):
    t, ans, wr, ex = (REL_MOCK if MOCK_MODE else REL)[i]
    m, m2 = rng.sample(MALE, 2); f, f2 = rng.sample(FEMALE, 2)
    fm = dict(m=m, m2=m2, f=f, f2=f2)
    e = "%s → ==%s==\n%s" % (ex.format(**fm), ans, rf("rel"))
    add("R", t.format(**fm), ans, wr, e)

DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
def R_cal():
    kind = rng.randint(0, 3)
    if kind == 0:
        d = rng.randrange(7); n = rng.choice([45, 52, 61, 75, 100, 38, 66, 90, 123])
        q = "If today is %s, what day of the week will it be after %d days?" % (DAYS[d], n)
        a = DAYS[(d + n) % 7]
        e = "%d ÷ 7 leaves %d (odd days) → %s + %d = ==%s==\n%s" % (n, n % 7, DAYS[d], n % 7, a, rf("cal"))
        add("R", q, a, [DAYS[(d + n + k) % 7] for k in (1, -1, 2)], e)
    elif kind == 1:
        import datetime
        y = rng.choice([2021, 2022, 2023, 2025, 2026, 2027, 2030, 2014, 2015, 2018, 2019]); d = (datetime.date(y, 1, 1).weekday() + 1) % 7
        q = "1 January %d is a %s. What day is 1 January %d?" % (y, DAYS[d], y + 1)
        e = "%d is not a leap year → 1 odd day → ==%s==\n%s" % (y, DAYS[(d + 1) % 7], rf("cal"))
        add("R", q, DAYS[(d + 1) % 7], [DAYS[(d + k) % 7] for k in (0, 2, 6)], e)
    elif kind == 2:
        h, m = rng.randint(1, 11), rng.choice([0, 10, 15, 20, 30, 40, 45, 50])
        ang = abs(F(30 * h) - F(11 * m, 2))
        if ang > 180: ang = 360 - ang
        q = "Find the smaller angle between the hour and minute hands of a clock at %d:%02d." % (h, m)
        e = "Angle = |30H − 5.5M| = |%d − %s| = ==%s°==\n%s" % (30 * h, fr(F(11 * m, 2)), fr(ang), rf("cal"))
        add("R", q, "%s°" % fr(ang), ["%s°" % fr(x) for x in (abs(30 * h - 6 * m) % 360, ang + 5, ang + 15, 360 - ang if ang != 180 else 90) if x != ang], e)
    else:
        y = rng.choice([1900, 2000, 1800, 2100, 2400, 1600, 2024, 2028, 2100, 1700])
        ly = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
        ys = [y] + rng.sample([x for x in (1900, 2000, 1800, 2100, 2400, 1600, 2024, 2028, 2200, 1700, 2026, 2030) if x != y], 3)
        lp = [x for x in ys if (x % 4 == 0 and x % 100 != 0) or x % 400 == 0]
        if len(lp) != 1: return
        q = "Which of these is a leap year? %s" % ", ".join(map(str, sorted(ys)))
        e = "A century year must be divisible by 400; others by 4 → ==%d==\n%s" % (lp[0], rf("cal"))
        add("R", q, str(lp[0]), [str(x) for x in ys if x != lp[0]], e)

def R_dir():
    a, b, c = rng.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20)])
    nm = rng.choice(MALE + FEMALE)
    d1, d2 = rng.choice([("north", "east"), ("south", "west"), ("east", "north"), ("west", "south"), ("north", "west"), ("south", "east")])
    q = "%s walks %d km %s and then %d km %s. How far is %s from the starting point?" % (nm, a, d1, b, d2, nm)
    e = "The two walks are at right angles → distance = √(%d² + %d²) = ==%d km==\n%s" % (a, b, c, rf("dir"))
    add("R", q, "%d km" % c, ["%d km" % v for v in (a + b, b - a, c + 1, c - 1) if v != c and v > 0], e)

def R_rank():
    kind = rng.randint(0, 1)
    t, b = rng.randint(7, 25), rng.randint(7, 25)
    nm = rng.choice(MALE + FEMALE)
    if kind == 0:
        q = "In a row of students, %s is %dth from the front and %dth from the back. How many students are in the row?" % (nm, t, b)
        e = "Total = %d + %d − 1 = ==%d==\n%s" % (t, b, t + b - 1, rf("rank"))
        add("R", q, str(t + b - 1), [str(t + b), str(t + b - 2), str(t + b + 1), str(abs(t - b) + 1)], e)
    else:
        n = t + b - 1
        q = "In a class of %d students, %s ranks %dth from the top. What is %s's rank from the bottom?" % (n, nm, t, nm)
        e = "Rank from bottom = %d − %d + 1 = ==%d==\n%s" % (n, t, b, rf("rank"))
        add("R", q, str(b), [str(b - 1), str(b + 1), str(n - t - 1), str(b + 2)], e)

R_PLAN = [(R_series, 12), (R_letters, 5), (R_code, 7), (R_analogy, 3), (R_odd, 5), (R_symbol, 3), (R_puzzle, 3), (R_cal, 4), (R_dir, 2), (R_rank, 2)]

def run(plan, unit, target, extra=None):
    bag = [f for f, w in plan for _ in range(w)]
    i = 0; tries = 0
    ri = 0
    while len(OUT[unit]) < target and tries < 20000:
        tries += 1
        if extra and len(OUT[unit]) % 12 == 5 and ri < len(REL):
            before = len(OUT[unit]); CUR[0] = "rel"; extra(ri); ri += 1
            if len(OUT[unit]) > before: continue
        f = bag[i % len(bag)]; i += 1; CUR[0] = f.__name__
        if i % len(bag) == 0: rng.shuffle(bag)
        try: f()
        except (ZeroDivisionError, ValueError, IndexError): pass
    assert len(OUT[unit]) >= target, (unit, len(OUT[unit]))

def spread(items):
    # same-kind questions are spread out so one day never gets several of one kind
    groups = {}
    for it in items: groups.setdefault(it[4], []).append(it)
    keyed = []
    for k, g in groups.items():
        off = rng.random()
        keyed += [((i + off) / len(g), rng.random(), it) for i, it in enumerate(g)]
    return [it for _, _, it in sorted(keyed, key=lambda t: (t[0], t[1]))]

def write(unit, items, start):
    items = spread(items)
    for c in range(0, len(items), 20):
        fn = os.path.join(HERE, "gs", "%s_%d.py" % (unit, start + c // 20))
        with open(fn, "w", encoding="utf-8") as fh:
            fh.write("# %s · NEW practice questions in TNPSC previous-year style (made by tools/gen-gs-practice.py)\n" % ("Aptitude" if unit == "A" else "Reasoning"))
            for q, o, a, e, _ in items[c:c + 20]:
                fh.write("Q(%r,\n  %r, %r,\n  %r, y=0)\n\n" % (q, o, a, e))


# ---------- mock-test mode: 4 full GS mock tests, every syllabus area once per mock ----------
# python3 tools/gen-gs-practice.py mock  →  tools/gs/mock/A_M1..4.py (15 each) and R_M1..4.py (9 each; the 10th is a dice question in R_D.py)
MOCK_A = [  # one row per slot; column m is used in mock m
  [T_simp, T_simp, T_simp, T_simp],
  [T_pct_succ, T_pct_consume, T_pct_votes, T_pct_updown],
  [T_pl_disc, T_pl_basic, T_pl_markup, T_pl_articles],
  [T_hcf_prod, T_hcf_greatest4, T_hcf_same_rem, T_hcf_frac],
  [T_hcf_bells, T_hcf_lcm_rem, T_hcf_tiles, T_hcf_rems],
  [T_ratio_share, T_ratio_abc, T_ratio_mean, T_ratio_expr],
  [T_ratio_ages, T_avg, T_ratio_ages, T_ap],
  [T_si_basic, T_si_two, T_si_times, T_si_basic],
  [T_si_times, T_si_basic, T_si_two, T_si_two],
  [T_ci_diff, T_ci_half, T_ci_basic, T_ci_diff],
  [T_ci_basic, T_ci_diff, T_ci_power, T_ci_half],
  [T_area_circle, T_area_path, T_area_rhombus, T_area_sqdiag],
  [T_vol_cyl, T_vol_cone, T_vol_sphere, T_vol_cube],
  [T_work_two, T_work_men, T_work_eff, T_work_back],
  [T_work_pipes, T_work_leave, T_work_pipes, T_work_wage],
]
MOCK_R = [
  [R_series] * 4, [R_series] * 4, [R_letters] * 4, [R_code] * 4, [R_analogy] * 4, [R_odd] * 4,
  [R_symbol, R_puzzle, R_symbol, R_puzzle], ["rel"] * 4, [R_cal, R_dir, R_rank, R_cal],
]
def mock_main():
    rng.seed(5150)
    os.makedirs(os.path.join(HERE, "gs", "mock"), exist_ok=True)
    ri = 0
    for m in range(4):
        for unit, rows in (("A", MOCK_A), ("R", MOCK_R)):
            OUT[unit] = []
            for row in rows:
                done = False
                for f in [row[m]] + [x for x in row if x != row[m]]:   # same syllabus area: another template if one runs dry
                    for _ in range(300):
                        before = len(OUT[unit])
                        try:
                            if f == "rel": CUR[0] = "rel"; R_rel(ri % len(REL_MOCK)); ri += 1
                            else: CUR[0] = f.__name__; f()
                        except (ZeroDivisionError, ValueError, IndexError): pass
                        if len(OUT[unit]) > before: done = True; break
                    if done: break
                if not done: raise SystemExit("could not make %s" % row[m])
            fn = os.path.join(HERE, "gs", "mock", "%s_M%d.py" % (unit, m + 1))
            with open(fn, "w", encoding="utf-8") as fh:
                fh.write("# Mock test %d · %s · NEW questions in TNPSC style, one per syllabus area (made by tools/gen-gs-practice.py mock)\n" % (m + 1, "Aptitude" if unit == "A" else "Reasoning"))
                for q, o, a, e, _ in OUT[unit]:
                    fh.write("Q(%r,\n  %r, %r,\n  %r, y=0)\n\n" % (q, o, a, e))
            print(fn, len(OUT[unit]), dict(__import__("collections").Counter(x[2] for x in OUT[unit])))

if __name__ == "__main__" and MOCK_MODE:
    mock_main()
elif __name__ == "__main__":
    import sys
    nA, nR = int(sys.argv[1]), int(sys.argv[2])
    for p in glob.glob(os.path.join(HERE, "gs", "[AR]_[5-9]?.py")): os.remove(p)
    rng.shuffle(A_PLAN)
    run(A_PLAN, "A", nA)
    run(R_PLAN, "R", nR, extra=R_rel)
    write("A", OUT["A"], 50); write("R", OUT["R"], 50)
    print("A", len(OUT["A"]), "R", len(OUT["R"]))
