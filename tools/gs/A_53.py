# Aptitude · NEW practice questions in TNPSC previous-year style (made by tools/gen-gs-practice.py)
Q('A sum of money at compound interest becomes 2 times itself in 5 years. In how many years will it become 8 times itself?',
  ['20 years', '15 years', '35 years', '14 years'], 'B',
  '8 = 2^{3}, so it takes 3 × 5 = ==15 years==\nTip: Under CI the multiplying factor goes up as a power, not by addition.\n• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total.\n• Amount = P(1 + R/100)ⁿ · CI = Amount − P.', y=0)

Q('A cone and a cylinder have the same radius and the same height. The ratio of their volumes is',
  ['1 : 2', '3 : 1', '1 : 3', '2 : 3'], 'C',
  '⅓πr²h : πr²h = ==1 : 3==\n• 1 m³ = 1000 litres · 1 litre = 1000 cm³.\n• Sphere: V = ⁴⁄₃πr³, SA = 4πr² · hemisphere TSA = 3πr².', y=0)

Q('Find the volume of a cylinder of radius 14 cm and height 5 cm. (π = 22/7)',
  ['6,160 cm³', '1,026 cm³', '440 cm³', '3,080 cm³'], 'D',
  'V = πr²h = 22/7 × 14² × 5 = ==3,080 cm³==\n• Cube: V = a³, TSA = 6a² · cuboid: V = lbh, TSA = 2(lb + bh + hl).\n• Sphere: V = ⁴⁄₃πr³, SA = 4πr² · hemisphere TSA = 3πr².', y=0)

Q("A can do a job in 20 days and B in 30 days. They finish it together and get ₹2,000. What is A's share?",
  ['₹1,300', '₹800', '₹1,200', '₹1,000'], 'C',
  "Work done is in the ratio of efficiency 1/20 : 1/30 = 30 : 20 → A's share = ₹2,000 × 30/50 = ==₹1,200==\nTip: The faster worker (fewer days) gets more.\n• A and B together: ab/(a + b) days.\n• If A takes a days, A does 1/a of the work in one day.", y=0)

Q('Priya can finish a work in 10 days and Meena in 40 days. How long will they take working together?',
  ['30 days', '25 days', '10 days', '8 days'], 'D',
  'Together = ab/(a + b) = 10 × 40/50 = ==8 days==\n• A and B together: ab/(a + b) days.\n• If A takes a days, A does 1/a of the work in one day.', y=0)

Q('Pipes A and B can fill a tank in 4 and 6 hours; pipe C can empty it in 12 hours. If all three are opened together, in how many hours will the tank be full?',
  ['6 hours', '5 hours', '2 2/5 hours', '3 hours'], 'D',
  'Net per hour = 1/4 + 1/6 − 1/12 = 1/3 → time = ==3 hours==\n• Wages are shared in the ratio of work done (efficiency × days).\n• A and B together: ab/(a + b) days.', y=0)

Q('Find the sum of the first 60 natural numbers.',
  ['1,830', '1,770', '3,600', '3,660'], 'A',
  'n(n + 1)/2 = 60 × 61/2 = ==1,830==\n• nth term of an AP = a + (n − 1)d · sum = n/2 [2a + (n − 1)d] = n/2 (first + last).\n• 1 + 2 + … + n = n(n + 1)/2 · sum of first n odd numbers = n².', y=0)

Q('What will ₹20,000 amount to in 2 years at 20% per annum compound interest?',
  ['₹28,000', '₹28,700', '₹28,800', '₹29,000'], 'C',
  'Amount = 20,000 × (1 + 20/100)^{2} = ==₹28,800==\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).\n• Amount = P(1 + R/100)ⁿ · CI = Amount − P.', y=0)

Q('At what rate per annum will ₹15,000 give ₹3,600 simple interest in 2 years?',
  ['24%', '13%', '12%', '14%'], 'C',
  'R = 100 × SI/(P × T) = 100 × 3,600/(15,000 × 2) = ==12%==\n• A sum becomes n times in T years at SI → R = 100(n − 1)/T.\n• SI = PRT/100 · Amount = P + SI.', y=0)

Q('Find the fourth proportional to 5, 8 and 10.',
  ['26', '16', '21', '8'], 'B',
  'a : b = c : x → x = bc/a = 8 × 10 ÷ 5 = ==16==\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).', y=0)

Q('If each side of a square is increased by 30%, by what percent does its area increase?',
  ['60%', '73%', '69%', '30%'], 'C',
  '(1 + 30/100)² = 1 69/100 → increase = ==69%==\n• Side up by x% → area up by (2x + x²/100)%.\n• Circle: area πr², circumference 2πr · semicircle perimeter = πr + 2r.', y=0)

Q('Find the least number which when divided by 6, 8 and 12 leaves a remainder 2 in each case.',
  ['50', '26', '22', '24'], 'B',
  'LCM(6, 8, 12) = 24 → required = 24 + 2 = ==26==\nTip: Same remainder in each case → LCM + remainder.\n• Product of two numbers = HCF × LCM (only for TWO numbers).\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.', y=0)

Q('Three traffic lights change every 6, 8 and 12 minutes. They change together at 8:00 a.m. When will they next change together?',
  ['8:26 a.m.', '8:48 a.m.', '8:24 a.m.', '8:12 a.m.'], 'C',
  'LCM(6, 8, 12) = 24 minutes → 8:00 a.m. + 24 min = ==8:24 a.m.==\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.\n• Product of two numbers = HCF × LCM (only for TWO numbers).', y=0)

Q('The salary of an officer increases by 20% in the first year and 20% in the second year. The total increase in two years is',
  ['46%', '43%', '40%', '44%'], 'D',
  'Net = 20 + 20 + (20 × 20)/100 = ==44%==\n• Gain% and loss% are always on the cost price; discount is always on the marked price.\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('The price of cooking oil rises by 60%. By what percent must a family reduce its use so that its spending does not change?',
  ['42½%', '150%', '37½%', '60%'], 'C',
  'Reduction = r/(100 + r) × 100 = 60/160 × 100 = ==37½%==\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).\n• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).', y=0)

Q('The diagonals of a rhombus are 20 cm and 48 cm. Find its perimeter.',
  ['108 cm', '104 cm', '136 cm', '480 cm'], 'B',
  'Diagonals bisect at right angles → side = √(10² + 24²) = 26 cm → perimeter = 4 × 26 = ==104 cm==\n• Rectangle: area lb, perimeter 2(l + b), diagonal √(l² + b²).\n• Rhombus area = ½ d₁d₂ · square area = ½ (diagonal)².', y=0)

Q('Two numbers are in the ratio 4 : 7 and their HCF is 9. Find their LCM.',
  ['280', '504', '99', '252'], 'D',
  'Numbers = 4k and 7k with k = HCF = 9 → 36 and 63 → LCM = 9 × 4 × 7 = ==252==\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.', y=0)

Q('Find the greatest number that divides 102, 245 and 765 leaving the same remainder in each case.',
  ['14', '13', '11', '26'], 'B',
  "Use differences: 245 − 102 = 143 and 765 − 245 = 520 → HCF(143, 520) = ==13==\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.", y=0)

Q('The difference between CI and SI on a sum for 2 years at 8% per annum is ₹96. Find the sum.',
  ['₹15,000', '₹1,200', '₹30,000', '₹16,000'], 'A',
  'P(R/100)² = ₹96 → P = 96 × (100/8)² = ==₹15,000==\n• Amount = P(1 + R/100)ⁿ · CI = Amount − P.\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).', y=0)

Q("Divide ₹6,000 among A, B and C in the ratio 3 : 5 : 7. What is A's share?",
  ['₹1,200', '₹3,200', '₹2,800', '₹2,000'], 'A',
  "Total parts = 3 + 5 + 7 = 15 → one part = ₹6,000 ÷ 15 = ₹400.\nA's share = 3 × ₹400 = ==₹1,200==\n• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).", y=0)

