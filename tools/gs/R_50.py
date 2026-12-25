# Reasoning · NEW practice questions in TNPSC previous-year style (made by tools/gen-gs-practice.py)
Q('If today is Saturday, what day of the week will it be after 75 days?',
  ['Wednesday', 'Friday', 'Thursday', 'Saturday'], 'C',
  '75 ÷ 7 leaves 5 (odd days) → Saturday + 5 = ==Thursday==\n• Leap year: divisible by 4; century years must be divisible by 400.\n• Clock angle = |30H − 5.5M| · the hands coincide 11 times in 12 hours.', y=0)

Q('If 7 + 6 = 48 and 5 + 3 = 18, then 6 + 2 = ?',
  ['15', '14', '12', '8'], 'B',
  'Rule: a + b means a × b + b. Check: 48, 18 ✓ → 6 + 2 = ==14==\n• Try common rules: a × b ± a, a² + b², a × b + (a + b), (a + b) × (a − b).\n• The rule must work for EVERY given example before you use it.', y=0)

Q('Find the missing term: 2, 2, 4, ?, 48, 240',
  ['12', '14', '11', '13'], 'A',
  'Pattern: ×1, ×2, ×3, ×4, ×5 → ==12==\n• Check differences first; if they grow, check the differences of the differences.\n• Look for ×, squares (n²), cubes (n³), n² ± 1 or two series mixed alternately.', y=0)

Q('If CLOUD is written as 3-12-15-21-4, how is GOLD written? (A = 1, B = 2, …)',
  ['7-15-12-4', '8-16-13-5', '20-12-15-23', '4-12-15-7'], 'A',
  'Each letter is written as its position number → ==7-15-12-4==\n• Opposite letters add up to 27: A–Z, B–Y, C–X, M–N.\n• Write the position numbers of both words and compare letter by letter.', y=0)

Q('Find the odd one out: 31, 63, 19, 17, 23',
  ['17', '23', '31', '63'], 'D',
  'All the others are prime numbers; ==63== is not.\n• For letter groups, find the gap pattern inside each group.\n• Test simple properties first: even/odd, prime, square, cube, multiple of a number.', y=0)

Q('Find the next term: 5, 33, 8, 38, 11, ?',
  ['42', '44', '45', '43'], 'D',
  'Pattern: two series mixed: 5, 8, 11 … and 33, 38, 43 … → ==43==\n• Check differences first; if they grow, check the differences of the differences.\n• Squares 1–20 and cubes 1–12 save a lot of time in series questions.', y=0)

Q("If '+' means −, '−' means ×, '÷' means +, then find the value of 37 − 4 + 4 ÷ 30.",
  ['171', '178', '176', '174'], 'D',
  'Replace the symbols: 37 × 4 − 4 + 30 → BODMAS → ==174==\n• BODMAS: Brackets, Orders, Division, Multiplication, Addition, Subtraction.\n• Replace every symbol first, then apply BODMAS.', y=0)

Q("Pointing to a man, Karthik said, 'He is the son of my father's only son.' How is the man related to Karthik?",
  ['Son', 'Brother', 'Nephew', 'Father'], 'A',
  "'My father's only son' is Karthik himself, so the man is Karthik's son. → ==Son==\n• 'Only son of my father' = me (if I am male) · 'my mother's only daughter' = me (if I am female) or my sister.\n• Draw a small family tree: + for male, − for female, = for couple.", y=0)

Q('Find the missing group: EFG, ?, KLM, NOP, QRS',
  ['HJI', 'IIJ', 'HIJ', 'HIK'], 'C',
  "Inside a group letters go +1; each group starts 3 letters after the previous one → ==HIJ==\n• Letter positions: A1 E5 J10 O15 T20 Z26 — remember 'EJOTY' (5, 10, 15, 20, 25).\n• In letter series, find the gap between letters inside a group and between groups.", y=0)

Q('8 : 512 :: 6 : ?',
  ['215', '222', '216', '217'], 'C',
  'Rule: n → n³. So 6 → ==216==\n• Check differences first; if they grow, check the differences of the differences.\n• Squares 1–20 and cubes 1–12 save a lot of time in series questions.', y=0)

Q('Find the missing term: 5, ?, 11, 17, 25, 35',
  ['8', '9', '7', '6'], 'C',
  'Pattern: differences grow by 2 (2, 4, 6, 8, 10) → ==7==\n• Squares 1–20 and cubes 1–12 save a lot of time in series questions.\n• Check differences first; if they grow, check the differences of the differences.', y=0)

Q('In a certain code, WINDOW is written as WODNIW. How is TEMPLE written?',
  ['EMPLET', 'ETEMPL', 'ELPMET', 'FMQNFU'], 'C',
  'The letters are written in reverse order → ==ELPMET==\n• Write the position numbers of both words and compare letter by letter.\n• Common codes: shift +k / −k, opposite letter (27 − n), reverse order, position sum.', y=0)

Q('Find the missing term: 5, ?, 9, 13, 22, 35',
  ['6', '4', '5', '3'], 'B',
  'Pattern: each term = sum of the two before it → ==4==\n• Squares 1–20 and cubes 1–12 save a lot of time in series questions.\n• Check differences first; if they grow, check the differences of the differences.', y=0)

Q('Find the odd one out: 216, 729, 1000, 512, 400',
  ['1000', '729', '512', '400'], 'D',
  'All the others are perfect cubes; ==400== is not.\n• Test simple properties first: even/odd, prime, square, cube, multiple of a number.\n• For letter groups, find the gap pattern inside each group.', y=0)

Q('Senthil walks 3 km north and then 4 km east. How far is Senthil from the starting point?',
  ['1 km', '6 km', '7 km', '5 km'], 'D',
  'The two walks are at right angles → distance = √(3² + 4²) = ==5 km==\n• Directions: N up, S down, E right, W left — draw it.\n• Pythagorean triples (3-4-5, 6-8-10, 5-12-13) give the shortest distance quickly.', y=0)

Q('If today is Friday, what day of the week will it be after 45 days?',
  ['Tuesday', 'Sunday', 'Monday', 'Wednesday'], 'C',
  '45 ÷ 7 leaves 3 (odd days) → Friday + 3 = ==Monday==\n• Leap year: divisible by 4; century years must be divisible by 400.\n• Clock angle = |30H − 5.5M| · the hands coincide 11 times in 12 hours.', y=0)

Q('If 8 + 5 = 31 and 7 + 2 = 20, then 7 + 5 = ?',
  ['29', '12', '27', '30'], 'A',
  'Rule: a + b means 2a + 3b. Check: 31, 20 ✓ → 7 + 5 = ==29==\n• Try common rules: a × b ± a, a² + b², a × b + (a + b), (a + b) × (a − b).\n• The rule must work for EVERY given example before you use it.', y=0)

Q('In a row of students, Bala is 9th from the front and 16th from the back. How many students are in the row?',
  ['26', '25', '24', '23'], 'C',
  'Total = 9 + 16 − 1 = ==24==\n• Letter positions from the right = 27 − position from the left.\n• Total = position from top + position from bottom − 1.', y=0)

Q('In a certain code, MANGO is written as OGNAM. How is RAIN written?',
  ['NRAI', 'NIAR', 'AINR', 'OJBS'], 'B',
  'The letters are written in reverse order → ==NIAR==\n• Write the position numbers of both words and compare letter by letter.\n• Common codes: shift +k / −k, opposite letter (27 − n), reverse order, position sum.', y=0)

Q('Find the missing term: 10, 17, 26, 37, ?, 65',
  ['52', '50', '51', '49'], 'B',
  'Pattern: n² + 1 (n = 3, 4, …) → ==50==\n• Check differences first; if they grow, check the differences of the differences.\n• Squares 1–20 and cubes 1–12 save a lot of time in series questions.', y=0)

