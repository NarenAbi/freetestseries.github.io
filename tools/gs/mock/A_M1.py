# Mock test 1 · Aptitude · NEW questions in TNPSC style, one per syllabus area (made by tools/gen-gs-practice.py mock)
Q('Simplify: 50 + 2 × 2 − 4 ÷ 2',
  ['52', '102', '25', '54'], 'A',
  'BODMAS: 2 × 2 = 4 and 4 ÷ 2 = 2 → 50 + 4 − 2 = ==52==\n• a³ − b³ = (a − b)(a² + ab + b²) · a³ + b³ = (a + b)(a² − ab + b²).\n• BODMAS: Brackets, Orders, Division, Multiplication, Addition, Subtraction.', y=0)

Q('The price of a book increases by 10% in the first year and 10% in the second year. The total increase in two years is',
  ['10%', '20%', '23%', '21%'], 'D',
  'Net = 10 + 10 + (10 × 10)/100 = ==21%==\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).\n• Gain% and loss% are always on the cost price; discount is always on the marked price.', y=0)

Q('An article bought for ₹2,000 is sold for ₹1,900. Find the loss percent.',
  ['5 5/19% loss', '10% loss', '5% loss', '5% profit'], 'C',
  'Loss = ₹100 on cost ₹2,000 → 100/2000 × 100 = ==5% loss==\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Gain% and loss% are always on the cost price; discount is always on the marked price.', y=0)

Q('The HCF of two numbers is 4 and their LCM is 84. If one number is 12, find the other.',
  ['21', '28', '32', '24'], 'B',
  'Other = HCF × LCM ÷ given number = 4 × 84 ÷ 12 = ==28==\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.', y=0)

Q('Find the least number which when divided by 16, 24 and 36 leaves a remainder 1 in each case.',
  ['143', '145', '144', '289'], 'B',
  "LCM(16, 24, 36) = 144 → required = 144 + 1 = ==145==\nTip: Same remainder in each case → LCM + remainder.\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.", y=0)

Q("Divide ₹2,500 among A, B and C in the ratio 2 : 3 : 5. What is C's share?",
  ['₹1,250', '₹750', '₹500', '₹2,000'], 'A',
  "Total parts = 2 + 3 + 5 = 10 → one part = ₹2,500 ÷ 10 = ₹250.\nC's share = 5 × ₹250 = ==₹1,250==\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).", y=0)

Q('Two numbers are in the ratio 2 : 3. If 8 is added to each, the ratio becomes 10 : 13. Find the smaller number.',
  ['20', '18', '10', '12'], 'D',
  'Let them be 2k and 3k: 13(2k + 8) = 10(3k + 8) → k = 6 → smaller = ==12==\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).', y=0)

Q('At what rate per annum will ₹10,000 give ₹4,000 simple interest in 4 years?',
  ['11%', '20%', '10%', '12%'], 'C',
  'R = 100 × SI/(P × T) = 100 × 4,000/(10,000 × 4) = ==10%==\n• SI = PRT/100 · Amount = P + SI.\n• A sum becomes n times in T years at SI → R = 100(n − 1)/T.', y=0)

Q('At what rate per annum will ₹15,000 give ₹2,400 simple interest in 4 years?',
  ['6%', '5%', '4%', '8%'], 'C',
  'R = 100 × SI/(P × T) = 100 × 2,400/(15,000 × 4) = ==4%==\n• For SI the interest is the same every year; for CI it grows every year.\n• SI = PRT/100 · Amount = P + SI.', y=0)

Q('Find the difference between compound interest and simple interest on ₹12,500 for 2 years at 12% per annum.',
  ['₹360', '₹180', '₹190', '₹1,500'], 'B',
  'For 2 years, CI − SI = P(R/100)² = 12,500 × (12/100)² = ==₹180==\n• Half-yearly compounding: take R/2 per period and 2n periods.\n• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total.', y=0)

Q('Find the compound interest on ₹10,000 for 2 years at 4% per annum, compounded annually.',
  ['₹816', '₹800', '₹916', '₹10,816'], 'A',
  'Amount = 10,000 × (104/100)^{2} = ₹10,816 → CI = ₹10,816 − ₹10,000 = ==₹816==\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).\n• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total.', y=0)

Q('A wheel of radius 28 cm makes 250 revolutions. How far does it travel? (π = 22/7)',
  ['220 m', '880 m', '462 m', '440 m'], 'D',
  'One revolution = circumference = 2 × 22/7 × 28 = 176 cm → 250 × 176 = 44,000 cm = ==440 m==\n• Rhombus area = ½ d₁d₂ · square area = ½ (diagonal)².\n• Side up by x% → area up by (2x + x²/100)%.', y=0)

Q('Find the volume of a cylinder of radius 21 cm and height 4 cm. (π = 22/7)',
  ['528 cm³', '11,088 cm³', '1,848 cm³', '5,544 cm³'], 'D',
  'V = πr²h = 22/7 × 21² × 4 = ==5,544 cm³==\n• Cube: V = a³, TSA = 6a² · cuboid: V = lbh, TSA = 2(lb + bh + hl).\n• Sphere: V = ⁴⁄₃πr³, SA = 4πr² · hemisphere TSA = 3πr².', y=0)

Q('Anbu can finish a work in 12 days and Selvam in 24 days. How long will they take working together?',
  ['12 days', '18 days', '8 days', '10 days'], 'C',
  'Together = ab/(a + b) = 12 × 24/36 = ==8 days==\n• M₁D₁H₁/W₁ = M₂D₂H₂/W₂ (men × days × hours ÷ work).\n• Wages are shared in the ratio of work done (efficiency × days).', y=0)

Q('A and B can do a work in 15 and 30 days. They work together for 6 days and then A leaves. In how many more days will B finish the work?',
  ['14 days', '12 days', '11 days', '18 days'], 'B',
  'In 6 days they finish 6(1/15 + 1/30) = 3/5. Left = 2/5 → B needs 2/5 × 30 = ==12 days==\n• If A takes a days, A does 1/a of the work in one day.\n• Wages are shared in the ratio of work done (efficiency × days).', y=0)

