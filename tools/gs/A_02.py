# Aptitude pool · TNPSC 2024 (Combined Technical Services, Non-Interview)
Q("Find the single discount equivalent to two successive discounts of 25% and 20% on an article.",
  ["30%", "50%", "40%", "20%"], "C",
  "Take the price as ₹100. After 25% off → ₹75. After 20% off on ₹75 → ₹60.\n"
  "Total discount = 100 − 60 = ==40%==\n"
  "Shortcut: single discount = a + b − ab/100 = 25 + 20 − 500/100 = 40%.\n"
  "• Successive discounts are never simply added (25 + 20 = 45 is the trap).\n"
  "• The same formula a + b + ab/100 works for successive increases.", y=2024)

Q("Two dice, each with face values 2, 2, 3, 4, 5, 6, are rolled. In how many cases are the two face values relatively prime (co-prime) to each other?",
  ["12", "16", "20", "24"], "B",
  "There are 6 × 6 = 36 cases. Two numbers are co-prime when their HCF is 1.\n"
  "Count for each face of the first die: 2 → (3, 5) = 2 · 2 → 2 · 3 → (2, 2, 4, 5) = 4 · 4 → (3, 5) = 2 · 5 → (2, 2, 3, 4, 6) = 5 · 6 → (5) = 1.\n"
  "Total = 2 + 2 + 4 + 2 + 5 + 1 = ==16==\n"
  "• Co-prime numbers have no common factor other than 1 (e.g. 8 and 15). They need not be prime themselves.\n"
  "• Any two consecutive numbers are always co-prime.", y=2024)

Q("The total surface area of a cone of slant height 25 cm is 704 cm². Find its radius. (π = 22/7)",
  ["7 cm", "25 cm", "32 cm", "−32 cm"], "A",
  "Total surface area of a cone = πr(l + r).\n"
  "22/7 × r × (25 + r) = 704 → r(25 + r) = 224 → r^{2} + 25r − 224 = 0 → (r + 32)(r − 7) = 0.\n"
  "Radius cannot be negative, so r = ==7 cm==\n"
  "Tip: Try the options — 7 × (25 + 7) = 7 × 32 = 224 ✓.\n"
  "• Cone: CSA = πrl · TSA = πr(l + r) · l = √(r^{2} + h^{2}).", y=2024)

Q("Two identical cubes of side 5 cm are joined end to end. Find the total surface area of the resulting cuboid.",
  ["225 cm²", "150 cm²", "250 cm²", "200 cm²"], "C",
  "The new cuboid is 10 cm × 5 cm × 5 cm.\n"
  "TSA = 2(lb + bh + hl) = 2(50 + 25 + 50) = ==250 cm²==\n"
  "Check: two cubes have 2 × 6 × 25 = 300 cm²; joining hides 2 faces (50 cm²) → 250 cm² ✓.\n"
  "• Cuboid: volume lbh, TSA 2(lb + bh + hl), diagonal √(l^{2} + b^{2} + h^{2}).", y=2024)

Q("For which pair of numbers is the product of the pair equal to their LCM?",
  ["32, 162", "32, 81", "40, 405", "111, 39"], "B",
  "Product = HCF × LCM. So product = LCM only when HCF = 1 (co-prime numbers).\n"
  "32 = 2^{5} and 81 = 3^{4} have no common factor → ==32, 81==\n"
  "The others share factors: 32 & 162 (2), 40 & 405 (5), 111 & 39 (3).\n"
  "• For any two numbers: a × b = HCF × LCM.", y=2024)

Q("Find the ratio of the areas of the incircle and the circumcircle of a square.",
  ["2 : 1", "4 : 1", "1 : 2", "1 : 4"], "C",
  "For a square of side a: incircle radius = a/2 · circumcircle radius = half the diagonal = a/√2.\n"
  "Areas: π(a/2)^{2} : π(a/√2)^{2} = a^{2}/4 : a^{2}/2 = ==1 : 2==\n"
  "• Diagonal of a square = a√2 · area = a^{2} = (diagonal)^{2}/2.\n"
  "• Area ratio = square of the radius ratio.", y=2024)

Q("If x^{2} + 4y^{2} = 4xy, then x : y is",
  ["1 : 2", "2 : 1", "1 : 4", "4 : 1"], "B",
  "Bring everything to one side: x^{2} − 4xy + 4y^{2} = 0 → (x − 2y)^{2} = 0 → x = 2y.\n"
  "So x : y = ==2 : 1==\n"
  "• (a − b)^{2} = a^{2} − 2ab + b^{2} · (a + b)^{2} = a^{2} + 2ab + b^{2} · a^{2} − b^{2} = (a + b)(a − b).", y=2024)

Q("In an A.P., the 4th and 7th terms are 3a + 2d and 4a + 4d respectively. What is the 19th term?",
  ["8a + 12d", "7a + 12d", "8a + 13d", "7a + 13d"], "A",
  "Let the common difference be D. From the 4th to the 7th term we add 3D:\n"
  "3D = (4a + 4d) − (3a + 2d) = a + 2d.\n"
  "19th term = 7th term + 12D = (4a + 4d) + 4(a + 2d) = ==8a + 12d==\n"
  "• A.P.: t_{n} = first term + (n − 1) × common difference · t_{m} − t_{n} = (m − n) × common difference.\n"
  "• Sum of n terms S_{n} = n/2 [2a + (n − 1)d].", y=2024)

Q("A is twice as fast as B, and A is thrice as fast as C. If A and B together can do a work in 10 days, how many days will C alone take?",
  ["20", "30", "60", "45"], "D",
  "Give speeds that fit both conditions: A = 6 units/day, B = 3, C = 2.\n"
  "A + B = 9 units/day × 10 days → total work = 90 units.\n"
  "C alone = 90 ÷ 2 = ==45 days==\n"
  "Tip: Choosing the total work as an LCM ('units' method) avoids fractions.\n"
  "• If A is n times as fast as B, A takes 1/n of B's time for the same work.\n"
  "• Together: 1/T = 1/a + 1/b, so T = ab/(a + b).", y=2024)

Q("Find the compound interest on ₹12,000 at 8% per annum for 2¼ years, interest compounded yearly.",
  ["₹2,261.74", "₹2,266.74", "₹2,271.74", "₹2,276.74"], "D",
  "For 2 full years: 12000 × 1.08 × 1.08 = ₹13,996.80.\n"
  "For the extra ¼ year, use simple interest at 8/4 = 2%: 13996.80 × 1.02 = ₹14,276.74.\n"
  "CI = 14276.74 − 12000 = ==₹2,276.74==\n"
  "• For fractional years: A = P(1 + R/100)^{n} × (1 + (f × R)/100), where f is the fraction of the year.", y=2024)

Q("In how many years will a sum of money double itself at 20% per annum simple interest?",
  ["5 years 3 months", "5 years", "5 years 6 months", "5 years 9 months"], "B",
  "To double, the interest must equal the principal (100%).\n"
  "Time = 100 ÷ 20 = ==5 years==\n"
  "• Simple interest: time to become n times = (n − 1) × 100 / R.\n"
  "• At compound interest, money doubles in about 72 ÷ R years (rule of 72).", y=2024)

Q("In an examination, 80% of the students passed in Science, 85% in Mathematics, and 75% passed in both. If 40 students failed in both subjects, find the total number of students.",
  ["100", "200", "300", "400"], "D",
  "Passed in at least one subject = 80 + 85 − 75 = 90%.\n"
  "Failed in both = 100 − 90 = 10%. 10% of total = 40 → total = ==400==\n"
  "• n(A ∪ B) = n(A) + n(B) − n(A ∩ B) — draw two overlapping circles (Venn diagram) to see it.", y=2024)

Q("Arcs of the same length in two circles subtend angles of 60° and 75° at their centres. Find the ratio of their radii.",
  ["4 : 5", "1 : 2", "2 : 1", "5 : 4"], "D",
  "Arc length l = (θ/360) × 2πr, so r is inversely proportional to θ when l is the same.\n"
  "r_{1} : r_{2} = 75 : 60 = ==5 : 4==\n"
  "Tip: Bigger angle for the same arc means a smaller circle.\n"
  "• Area of a sector = (θ/360) × πr^{2} = ½ × l × r.", y=2024)

Q("The HCF of two consecutive even numbers is",
  ["1", "4", "3", "2"], "D",
  "Two consecutive even numbers, like 2k and 2k + 2, differ by 2. Both are divisible by 2, and no larger number can divide both. So HCF = ==2==\n"
  "• HCF of two consecutive numbers = 1 · HCF of two consecutive odd numbers = 1.\n"
  "• LCM of two consecutive numbers = their product.", y=2024)
