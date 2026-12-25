# Mock test 4 · Aptitude · NEW questions in TNPSC style, one per syllabus area (made by tools/gen-gs-practice.py mock)
Q('Simplify: 23 + 7 × 8 − 10 ÷ 5',
  ['74', '79', '77', '238'], 'C',
  'BODMAS: 7 × 8 = 56 and 10 ÷ 5 = 2 → 23 + 56 − 2 = ==77==\n• a² − b² = (a + b)(a − b) · (a + b)² − (a − b)² = 4ab.\n• BODMAS: Brackets, Orders, Division, Multiplication, Addition, Subtraction.', y=0)

Q('The production of a factory increases by 20% in the first year and 20% in the second year. The total increase in two years is',
  ['46%', '44%', '43%', '40%'], 'B',
  'Net = 20 + 20 + (20 × 20)/100 = ==44%==\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).', y=0)

Q('The cost price of 18 pens equals the selling price of 15 pens. The gain percent is',
  ['20%', '3%', '16⅔%', '25%'], 'A',
  'Gain = (18 − 15)/15 × 100 = ==20%==\nTip: Divide by the number SOLD (15), not the number bought.\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('Find the HCF of 3/5 and 6/25.',
  ['3/25', '3/5', '6/5', '6/25'], 'A',
  "HCF = HCF(3, 6) ÷ LCM(5, 25) = 3/25 = ==3/25==\n• Product of two numbers = HCF × LCM (only for TWO numbers).\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.", y=0)

Q('Find the greatest number which divides 374 and 99 leaving remainders 2 and 3 respectively.',
  ['10', '24', '14', '12'], 'D',
  'Subtract the remainders: 372 and 96 → HCF(372, 96) = ==12==\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.\n• Product of two numbers = HCF × LCM (only for TWO numbers).', y=0)

Q('If x : y = 5 : 7, find (3x + 2y) : (2x + 5y).',
  ['2 : 3', '45 : 29', '29 : 45', '31 : 39'], 'C',
  'Put x = 5 and y = 7: (15 + 14) : (10 + 35) = 29 : 45 = ==29 : 45==\nTip: For a ratio question, any pair in the given ratio works — take the simplest.\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).\n• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.', y=0)

Q('Find the 25th term of the AP 12, 14, 16, …',
  ['58', '60', '61', '62'], 'B',
  'a_{n} = a + (n − 1)d = 12 + 24 × 2 = ==60==\n• nth term of an AP = a + (n − 1)d · sum = n/2 [2a + (n − 1)d] = n/2 (first + last).\n• 1² + 2² + … + n² = n(n + 1)(2n + 1)/6 · 1³ + … + n³ = [n(n + 1)/2]².', y=0)

Q('At what rate per annum will ₹15,000 give ₹9,375 simple interest in 5 years?',
  ['14½%', '12½%', '25%', '13½%'], 'B',
  'R = 100 × SI/(P × T) = 100 × 9,375/(15,000 × 5) = ==12½%==\n• A sum becomes n times in T years at SI → R = 100(n − 1)/T.\n• SI = PRT/100 · Amount = P + SI.', y=0)

Q('A sum amounts to ₹6,000 in 2 years and to ₹7,000 in 4 years at simple interest. Find the rate of interest.',
  ['10%', '11%', '20%', '12%'], 'A',
  "One year's interest = (₹7,000 − ₹6,000)/2 = ₹500; sum = ₹6,000 − 2 × 500 = ₹5,000 → R = 500/5,000 × 100 = ==10%==\n• For SI the interest is the same every year; for CI it grows every year.\n• A sum becomes n times in T years at SI → R = 100(n − 1)/T.", y=0)

Q('Find the compound interest on ₹5,000 for 2 years at 8% per annum, compounded annually.',
  ['₹5,832', '₹800', '₹932', '₹832'], 'D',
  'Amount = 5,000 × (108/100)^{2} = ₹5,832 → CI = ₹5,832 − ₹5,000 = ==₹832==\n• Half-yearly compounding: take R/2 per period and 2n periods.\n• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total.', y=0)

Q('What will ₹8,000 amount to in 3 years at 5% per annum compound interest?',
  ['₹9,200', '₹9,161', '₹9,261', '₹9,461'], 'C',
  'Amount = 8,000 × (1 + 5/100)^{3} = ==₹9,261==\n• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total.\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).', y=0)

Q('A wheel of radius 35 cm makes 1000 revolutions. How far does it travel? (π = 22/7)',
  ['4400 m', '1100 m', '2200 m', '2222 m'], 'C',
  'One revolution = circumference = 2 × 22/7 × 35 = 220 cm → 1000 × 220 = 2,20,000 cm = ==2200 m==\n• Rectangle: area lb, perimeter 2(l + b), diagonal √(l² + b²).\n• Circle: area πr², circumference 2πr · semicircle perimeter = πr + 2r.', y=0)

Q('How many cubes of side 5 cm can be cut from a cube of side 15 cm?',
  ['9', '27', '26', '54'], 'B',
  '(15 ÷ 5)³ = 3³ = ==27==\n• Cube: V = a³, TSA = 6a² · cuboid: V = lbh, TSA = 2(lb + bh + hl).\n• Sphere: V = ⁴⁄₃πr³, SA = 4πr² · hemisphere TSA = 3πr².', y=0)

Q('A and B together can do a piece of work in 4 days. A alone can do it in 6 days. In how many days can B alone do it?',
  ['12 days', '18 days', '10 days', '2 days'], 'A',
  "B's one day = 1/4 − 1/6 = 1/12 → B alone = ==12 days==\n• If A takes a days, A does 1/a of the work in one day.\n• M₁D₁H₁/W₁ = M₂D₂H₂/W₂ (men × days × hours ÷ work).", y=0)

Q("A can do a job in 8 days and B in 12 days. They finish it together and get ₹3,600. What is A's share?",
  ['₹2,260', '₹1,440', '₹1,800', '₹2,160'], 'D',
  "Work done is in the ratio of efficiency 1/8 : 1/12 = 12 : 8 → A's share = ₹3,600 × 12/20 = ==₹2,160==\nTip: The faster worker (fewer days) gets more.\n• A and B together: ab/(a + b) days.\n• Wages are shared in the ratio of work done (efficiency × days).", y=0)

