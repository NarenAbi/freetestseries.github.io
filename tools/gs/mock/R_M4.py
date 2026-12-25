# Mock test 4 · Reasoning · NEW questions in TNPSC style, one per syllabus area (made by tools/gen-gs-practice.py mock)
Q('Find the next term: 4, 4, 8, 24, 96, ?',
  ['481', '479', '482', '480'], 'D',
  'Pattern: ×1, ×2, ×3, ×4, ×5 → ==480==\n• Check differences first; if they grow, check the differences of the differences.\n• Squares 1–20 and cubes 1–12 save a lot of time in series questions.', y=0)

Q('Find the next term: 11, 13, 17, 23, 31, ?',
  ['40', '43', '42', '41'], 'D',
  'Pattern: differences grow by 2 (2, 4, 6, 8, 10) → ==41==\n• Look for ×, squares (n²), cubes (n³), n² ± 1 or two series mixed alternately.\n• Check differences first; if they grow, check the differences of the differences.', y=0)

Q('Find the next letter: D, G, J, M, P, ?',
  ['R', 'Q', 'S', 'T'], 'C',
  'Each letter moves +3 (4, 7, 10, 13, 16, 19) → ==S==\n• Opposite letters add up to 27: A–Z, B–Y, C–X, M–N.\n• In letter series, find the gap between letters inside a group and between groups.', y=0)

Q('In a certain code, FARM is written as DYPK. How is BOAT written in that code?',
  ['YLXQ', 'ZMYR', 'DQCV', 'RYMZ'], 'B',
  'Each letter moves −2 (F → D) → BOAT becomes ==ZMYR==\n• Opposite letters add up to 27: A–Z, B–Y, C–X, M–N.\n• Write the position numbers of both words and compare letter by letter.', y=0)

Q('LO : NQ :: EG : ?',
  ['GI', 'FH', 'IG', 'HJ'], 'A',
  "Each letter moves +2 → EG becomes ==GI==\n• Letter positions: A1 E5 J10 O15 T20 Z26 — remember 'EJOTY' (5, 10, 15, 20, 25).\n• In letter series, find the gap between letters inside a group and between groups.", y=0)

Q('Find the odd one out: KMO, LNP, CEF, ACE, FHJ',
  ['CEF', 'LNP', 'ACE', 'KMO'], 'A',
  "In the others the letters move +2 each time; ==CEF== breaks the pattern.\n• For letter groups, find the gap pattern inside each group.\n• Test simple properties first: even/odd, prime, square, cube, multiple of a number.\n• Letter positions: A1 E5 J10 O15 T20 Z26 — remember 'EJOTY' (5, 10, 15, 20, 25).", y=0)

Q('If 9 + 5 = 33 and 4 + 6 = 26, then 3 + 5 = ?',
  ['22', '8', '19', '21'], 'D',
  'Rule: a + b means 2a + 3b. Check: 33, 26 ✓ → 3 + 5 = ==21==\n• Try common rules: a × b ± a, a² + b², a × b + (a + b), (a + b) × (a − b).\n• The rule must work for EVERY given example before you use it.', y=0)

Q("Pointing to an old man, Sudha said, 'His son is my son's uncle.' How is the old man related to Sudha, if she has no brother?",
  ['Grandfather', 'Uncle', 'Father-in-law', 'Father'], 'C',
  "Sudha has no brother, so her son's uncle is her husband's brother; his father is her husband's father — her father-in-law. → ==Father-in-law==\n• Draw a small family tree: + for male, − for female, = for couple.\n• 'Only son of my father' = me (if I am male) · 'my mother's only daughter' = me (if I am female) or my sister.", y=0)

Q('If today is Thursday, what day of the week will it be after 90 days?',
  ['Friday', 'Wednesday', 'Thursday', 'Tuesday'], 'B',
  '90 ÷ 7 leaves 6 (odd days) → Thursday + 6 = ==Wednesday==\n• Odd days: normal year 1, leap year 2 · 7 days later is the same weekday.\n• Leap year: divisible by 4; century years must be divisible by 400.', y=0)

