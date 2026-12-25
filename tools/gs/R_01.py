# Reasoning pool · TNPSC 2024 (Group IV)
Q("Find the missing term: 16 D 7, 18 G 10, 21 K 14, 25 P 19, ?",
  ["30 V 20", "30 V 24", "30 V 25", "29 V 25"], "C",
  "Look at the three parts separately.\n"
  "First numbers: 16, 18, 21, 25 → +2, +3, +4, so next +5 = 30.\n"
  "Letters: D(4), G(7), K(11), P(16) → +3, +4, +5, so next +6 = 22 = V.\n"
  "Last numbers: 7, 10, 14, 19 → +3, +4, +5, so next +6 = 25.\n"
  "Answer: ==30 V 25==\n"
  "• Letter positions: A1 E5 J10 O15 T20 Y25 — the 'EJOTY' trick makes counting fast.\n"
  "• In mixed series, split the number and letter parts and solve each one alone.", y=2024)

Q("In a certain code language, BEAT is written as YVZG. How will MILD be written in that code?",
  ["ONRW", "NOWR", "ONWR", "NROW"], "D",
  "Each letter is replaced by its opposite letter (A↔Z, B↔Y, C↔X …). The pair always adds to 27.\n"
  "B(2)→Y(25), E(5)→V(22), A(1)→Z(26), T(20)→G(7) ✓\n"
  "M(13)→N(14), I(9)→R(18), L(12)→O(15), D(4)→W(23) → ==NROW==\n"
  "• Opposite pairs to remember: A-Z, B-Y, C-X, D-W, E-V, F-U, G-T, H-S, I-R, J-Q, K-P, L-O, M-N.\n"
  "• Quick check: position + opposite position = 27.", y=2024)

Q("RJPL : NNLP :: YAWC : ?  (A = 1, B = 2, C = 3, …, Z = 26)",
  ["UESG", "UUSG", "SEUG", "SSUG"], "A",
  "Find the rule in the first pair: R(18)→N(14) is −4, J(10)→N(14) is +4, P(16)→L(12) is −4, L(12)→P(16) is +4.\n"
  "So the pattern is −4, +4, −4, +4.\n"
  "Y(25)−4 = U, A(1)+4 = E, W(23)−4 = S, C(3)+4 = G → ==UESG==\n"
  "• In letter analogies, write the position number under each letter — the rule becomes easy to see.", y=2024)

Q("What is the difference between the 7th term and the 6th term of the Fibonacci sequence?",
  ["3", "5", "8", "13"], "B",
  "Fibonacci: each term is the sum of the two terms before it: 1, 1, 2, 3, 5, 8, 13, …\n"
  "7th term = 13, 6th term = 8 → difference = ==5==\n"
  "Tip: The difference of two neighbouring Fibonacci terms is the term just before them (13 − 8 = 5, the 5th term).\n"
  "• Fibonacci numbers: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144.", y=2024)
