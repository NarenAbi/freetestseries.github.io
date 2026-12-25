# Mock test 2 · Reasoning · NEW questions in TNPSC style, one per syllabus area (made by tools/gen-gs-practice.py mock)
Q('Find the next term: 2, 5, 11, 20, 32, ?',
  ['46', '47', '49', '48'], 'B',
  'Pattern: differences grow by 3 (3, 6, 9, 12, 15) → ==47==\n• Look for ×, squares (n²), cubes (n³), n² ± 1 or two series mixed alternately.\n• Check differences first; if they grow, check the differences of the differences.', y=0)

Q('Find the next term: 5, 15, 45, 135, 405, ?',
  ['1215', '1216', '1217', '1214'], 'A',
  'Pattern: × 3 each time → ==1215==\n• Look for ×, squares (n²), cubes (n³), n² ± 1 or two series mixed alternately.\n• Squares 1–20 and cubes 1–12 save a lot of time in series questions.', y=0)

Q('Which letter is 6th to the right of the 9th letter from the left in the English alphabet?',
  ['P', 'C', 'N', 'O'], 'D',
  '9th letter from the left = I. Moving 6 to the right → position 15 = ==O==\n• Total = position from top + position from bottom − 1.\n• Letter positions from the right = 27 − position from the left.', y=0)

Q('If MARKET = 68, then PLANT = ? (A = 1, B = 2, …, Z = 26)',
  ['61', '64', '68', '63'], 'D',
  'Add the letter positions: PLANT = 16 + 12 + 1 + 14 + 20 → ==63==\n• Common codes: shift +k / −k, opposite letter (27 − n), reverse order, position sum.\n• Write the position numbers of both words and compare letter by letter.', y=0)

Q('RAIN : IZRM :: BOOK : ?',
  ['PLLY', 'CPPL', 'YLLP', 'ZMMQ'], 'C',
  'Each letter is paired with its opposite letter (A↔Z, B↔Y …) → ==YLLP==\n• Write the position numbers of both words and compare letter by letter.\n• Opposite letters add up to 27: A–Z, B–Y, C–X, M–N.', y=0)

Q('Find the odd one out: 53, 29, 13, 21, 59',
  ['13', '21', '59', '29'], 'B',
  'All the others are prime numbers; ==21== is not.\n• For letter groups, find the gap pattern inside each group.\n• Test simple properties first: even/odd, prime, square, cube, multiple of a number.', y=0)

Q('If 8 + 4 = 28 and 8 + 6 = 34, then 8 + 2 = ?',
  ['22', '20', '10', '23'], 'A',
  'Rule: a + b means 2a + 3b. Check: 28, 34 ✓ → 8 + 2 = ==22==\n• Try common rules: a × b ± a, a² + b², a × b + (a + b), (a + b) × (a − b).\n• The rule must work for EVERY given example before you use it.', y=0)

Q("Divya's husband's father is Arun. How is Arun related to Divya?",
  ['Father-in-law', 'Father', 'Brother-in-law', 'Uncle'], 'A',
  "The father of one's husband is one's father-in-law. → ==Father-in-law==\n• Draw a small family tree: + for male, − for female, = for couple.\n• 'Only son of my father' = me (if I am male) · 'my mother's only daughter' = me (if I am female) or my sister.", y=0)

Q('Meena walks 9 km north and then 12 km west. How far is Meena from the starting point?',
  ['3 km', '16 km', '21 km', '15 km'], 'D',
  'The two walks are at right angles → distance = √(9² + 12²) = ==15 km==\n• Pythagorean triples (3-4-5, 6-8-10, 5-12-13) give the shortest distance quickly.\n• Directions: N up, S down, E right, W left — draw it.', y=0)

