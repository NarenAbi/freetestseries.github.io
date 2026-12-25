# Mock test 3 · Aptitude · NEW questions in TNPSC style, one per syllabus area (made by tools/gen-gs-practice.py mock)
Q('Simplify: (123 × 123 − 77 × 77) ÷ (123 − 77)',
  ['46', '200', '210', '94'], 'B',
  'a² − b² = (a + b)(a − b) → answer = a + b = ==200==\n• a³ − b³ = (a − b)(a² + ab + b²) · a³ + b³ = (a + b)(a² − ab + b²).\n• BODMAS: Brackets, Orders, Division, Multiplication, Addition, Subtraction.', y=0)

Q('In an election between two candidates, one got 30% of the valid votes and lost by 2,400 votes. Find the total number of valid votes.',
  ['6,000', '5,000', '7,000', '8,000'], 'A',
  'Winner 70%, loser 30% → margin = 40% of total = 2,400 → total = 2,400 × 100 ÷ 40 = ==6,000==\n• Gain% and loss% are always on the cost price; discount is always on the marked price.\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).', y=0)

Q('An article bought for ₹600 is sold for ₹690. Find the profit percent.',
  ['15% profit', '13 1/23% profit', '15% loss', '20% profit'], 'A',
  'Profit = ₹90 on cost ₹600 → 90/600 × 100 = ==15% profit==\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Gain% and loss% are always on the cost price; discount is always on the marked price.', y=0)

Q('Find the greatest number that divides 201, 282 and 516 leaving the same remainder in each case.',
  ['18', '3', '10', '9'], 'D',
  "Use differences: 282 − 201 = 81 and 516 − 282 = 234 → HCF(81, 234) = ==9==\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.", y=0)

Q('What is the least number of equal square tiles needed to pave a floor 2,000 cm by 2,500 cm?',
  ['80', '29', '20', '40'], 'C',
  "Largest tile side = HCF = 500 cm → tiles = (2000 × 2500) ÷ (500 × 500) = 4 × 5 = ==20==\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.\n• Product of two numbers = HCF × LCM (only for TWO numbers).", y=0)

Q('Find the mean proportional between 48 and 243.',
  ['145', '108', '111', '216'], 'B',
  'Mean proportional = √(48 × 243) = √11664 = ==108==\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.\n• If a : b = c : d, then ad = bc (product of extremes = product of means).', y=0)

Q('Two numbers are in the ratio 3 : 4. If 6 is added to each, the ratio becomes 5 : 6. Find the smaller number.',
  ['6', '9', '12', '15'], 'B',
  'Let them be 3k and 4k: 6(3k + 6) = 5(4k + 6) → k = 3 → smaller = ==9==\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).\n• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.', y=0)

Q('At what rate per annum will ₹12,000 give ₹1,200 simple interest in 2 years?',
  ['5%', '10%', '7%', '6%'], 'A',
  'R = 100 × SI/(P × T) = 100 × 1,200/(12,000 × 2) = ==5%==\n• For SI the interest is the same every year; for CI it grows every year.\n• A sum becomes n times in T years at SI → R = 100(n − 1)/T.', y=0)

Q('A sum amounts to ₹6,720 in 3 years and to ₹7,440 in 6 years at simple interest. Find the rate of interest.',
  ['5%', '6%', '8%', '4%'], 'D',
  "One year's interest = (₹7,440 − ₹6,720)/3 = ₹240; sum = ₹6,720 − 3 × 240 = ₹6,000 → R = 240/6,000 × 100 = ==4%==\n• For SI the interest is the same every year; for CI it grows every year.\n• SI = PRT/100 · Amount = P + SI.", y=0)

Q('Find the compound interest on ₹5,000 for 3 years at 10% per annum, compounded annually.',
  ['₹1,755', '₹6,655', '₹1,655', '₹1,500'], 'C',
  'Amount = 5,000 × (110/100)^{3} = ₹6,655 → CI = ₹6,655 − ₹5,000 = ==₹1,655==\n• Half-yearly compounding: take R/2 per period and 2n periods.\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).', y=0)

Q('A sum of money at compound interest becomes 3 times itself in 4 years. In how many years will it become 9 times itself?',
  ['12 years', '32 years', '8 years', '7 years'], 'C',
  '9 = 3^{2}, so it takes 2 × 4 = ==8 years==\nTip: Under CI the multiplying factor goes up as a power, not by addition.\n• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total.\n• Amount = P(1 + R/100)ⁿ · CI = Amount − P.', y=0)

Q('The diagonals of a rhombus are 18 cm and 24 cm. Find its perimeter.',
  ['216 cm', '60 cm', '84 cm', '64 cm'], 'B',
  'Diagonals bisect at right angles → side = √(9² + 12²) = 15 cm → perimeter = 4 × 15 = ==60 cm==\n• Rectangle: area lb, perimeter 2(l + b), diagonal √(l² + b²).\n• Circle: area πr², circumference 2πr · semicircle perimeter = πr + 2r.', y=0)

Q('How many cubes of side 3 cm can be cut from a cube of side 9 cm?',
  ['27', '9', '26', '54'], 'A',
  '(9 ÷ 3)³ = 3³ = ==27==\n• Cube: V = a³, TSA = 6a² · cuboid: V = lbh, TSA = 2(lb + bh + hl).\n• Sphere: V = ⁴⁄₃πr³, SA = 4πr² · hemisphere TSA = 3πr².', y=0)

Q('A can finish a work in 6 days and B in 12 days. How long will they take working together?',
  ['9 days', '3 days', '6 days', '4 days'], 'D',
  'Together = ab/(a + b) = 6 × 12/18 = ==4 days==\n• If A takes a days, A does 1/a of the work in one day.\n• M₁D₁H₁/W₁ = M₂D₂H₂/W₂ (men × days × hours ÷ work).', y=0)

Q('A and B can do a work in 20 and 60 days. They work together for 4 days and then A leaves. In how many more days will B finish the work?',
  ['43 days', '48 days', '46 days', '44 days'], 'D',
  'In 4 days they finish 4(1/20 + 1/60) = 4/15. Left = 11/15 → B needs 11/15 × 60 = ==44 days==\n• A and B together: ab/(a + b) days.\n• M₁D₁H₁/W₁ = M₂D₂H₂/W₂ (men × days × hours ÷ work).', y=0)

