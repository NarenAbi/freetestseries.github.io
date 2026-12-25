# Aptitude · NEW practice questions in TNPSC previous-year style (made by tools/gen-gs-practice.py)
Q('What will ₹10,000 amount to in 2 years at 4% per annum compound interest?',
  ['₹10,816', '₹10,716', '₹11,016', '₹10,800'], 'A',
  'Amount = 10,000 × (1 + 4/100)^{2} = ==₹10,816==\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).\n• 10% for 2 years → 21% total · 10% for 3 years → 33.1% total.', y=0)

Q('In an election between two candidates, one got 40% of the valid votes and lost by 1,600 votes. Find the total number of valid votes.',
  ['8,000', '4,000', '7,000', '9,000'], 'A',
  'Winner 60%, loser 40% → margin = 20% of total = 1,600 → total = 1,600 × 100 ÷ 20 = ==8,000==\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).', y=0)

Q('An article bought for ₹500 is sold for ₹560. Find the profit percent.',
  ['12% loss', '10 5/7% profit', '17% profit', '12% profit'], 'D',
  'Profit = ₹60 on cost ₹500 → 60/500 × 100 = ==12% profit==\n• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('The HCF of two numbers is 18 and their LCM is 360. If one number is 72, find the other.',
  ['90', '20', '108', '72'], 'A',
  'Other = HCF × LCM ÷ given number = 18 × 360 ÷ 72 = ==90==\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.\n• Product of two numbers = HCF × LCM (only for TWO numbers).', y=0)

Q('How many terms are there in the AP 9, 13, 17, …, 133?',
  ['32', '33', '31', '34'], 'A',
  'n = (last − first)/d + 1 = (133 − 9)/4 + 1 = ==32==\n• nth term of an AP = a + (n − 1)d · sum = n/2 [2a + (n − 1)d] = n/2 (first + last).\n• 1 + 2 + … + n = n(n + 1)/2 · sum of first n odd numbers = n².', y=0)

Q('A rectangular lawn 25 m × 20 m has a path 2 m wide all around it (outside). Find the area of the path.',
  ['180 m²', '196 m²', '336 m²', '212 m²'], 'B',
  'Outer = 29 × 24 = 696 m², lawn = 500 m² → path = ==196 m²==\nTip: Outside path area = 2w(l + b) + 4w².\n• Rectangle: area lb, perimeter 2(l + b), diagonal √(l² + b²).\n• Side up by x% → area up by (2x + x²/100)%.', y=0)

Q('The length and breadth of a rectangle are 42 m and 40 m. Find its diagonal.',
  ['57 m', '82 m', '58 m', '59 m'], 'C',
  'Diagonal = √(42² + 40²) = √3364 = ==58 m==\n• Circle: area πr², circumference 2πr · semicircle perimeter = πr + 2r.\n• Side up by x% → area up by (2x + x²/100)%.', y=0)

Q("Divide ₹12,000 among A, B and C in the ratio 5 : 6 : 9. What is C's share?",
  ['₹3,600', '₹6,600', '₹3,000', '₹5,400'], 'D',
  "Total parts = 5 + 6 + 9 = 20 → one part = ₹12,000 ÷ 20 = ₹600.\nC's share = 9 × ₹600 = ==₹5,400==\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).\n• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.", y=0)

Q('Find the least number which when divided by 8, 12 and 18 leaves a remainder 2 in each case.',
  ['74', '72', '70', '146'], 'A',
  'LCM(8, 12, 18) = 72 → required = 72 + 2 = ==74==\nTip: Same remainder in each case → LCM + remainder.\n• Product of two numbers = HCF × LCM (only for TWO numbers).\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.', y=0)

Q('Three bells toll at intervals of 5, 10 and 15 seconds. If they toll together now, after how many seconds will they next toll together?',
  ['5 seconds', '60 seconds', '30 seconds', '15 seconds'], 'C',
  "LCM(5, 10, 15) = ==30 seconds==\n• Product of two numbers = HCF × LCM (only for TWO numbers).\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.", y=0)

Q('What principal will earn ₹4,500 simple interest at 12½% per annum in 3 years?',
  ['₹11,500', '₹13,000', '₹12,000', '₹24,000'], 'C',
  'P = 100 × SI/(RT) = 100 × 4,500/(12½ × 3) = ==₹12,000==\n• For SI the interest is the same every year; for CI it grows every year.\n• A sum becomes n times in T years at SI → R = 100(n − 1)/T.', y=0)

Q("The present ages of Arun and Bala are in the ratio 2 : 3. After 6 years the ratio will be 4 : 5. What is Arun's present age?",
  ['6 years', '12 years', '9 years', '4 years'], 'A',
  'Let the ages be 2k and 3k: (2k + 6)/(3k + 6) = 4/5 → 5(2k + 6) = 4(3k + 6) → k = 3.\nArun = 2 × 3 = ==6 years==\nTip: Check — 6 and 9 now; after 6 years 12 and 15, which is 4 : 5 ✓\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.', y=0)

Q('The marked price of a mixer is ₹800. Two successive discounts of 20% and 10% are given. Find the selling price.',
  ['₹626', '₹560', '₹536', '₹576'], 'D',
  '₹800 × 80/100 = ₹640, then × 90/100 = ==₹576==\nTip: Successive discounts are NOT added — 20% + 10% gives less than 30%.\n• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('Find the perimeter of a semicircular plate of radius 14 cm. (π = 22/7)',
  ['72 cm', '88 cm', '44 cm', '79 cm'], 'A',
  "Perimeter = πr + 2r = 44 + 28 = ==72 cm==\nTip: Don't forget the straight edge (the diameter).\n• Rhombus area = ½ d₁d₂ · square area = ½ (diagonal)².\n• Side up by x% → area up by (2x + x²/100)%.", y=0)

Q('A trader marks his goods 30% above cost price and gives a discount of 10%. His profit percent is',
  ['no profit, no loss', '19% profit', '17% profit', '20% profit'], 'C',
  'Take CP = 100 → MP = 130 → SP = 130 × 90/100 = 117 → ==17% profit==\n• Gain% and loss% are always on the cost price; discount is always on the marked price.\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('If x : y = 5 : 7, find (2x + 3y) : (x + 2y).',
  ['19 : 31', '31 : 19', '29 : 17', '32 : 19'], 'B',
  'Put x = 5 and y = 7: (10 + 21) : (5 + 14) = 31 : 19 = ==31 : 19==\nTip: For a ratio question, any pair in the given ratio works — take the simplest.\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).\n• If a : b = c : d, then ad = bc (product of extremes = product of means).', y=0)

Q('The average of 8 numbers is 15. If each number is multiplied by 3, what is the new average?',
  ['18', '15', '45', '360'], 'C',
  'Every item × 3 → average × 3 = ==45==\n• If every item increases by k, the average increases by k.\n• Average of first n natural numbers = (n + 1)/2.', y=0)

Q('Simplify: (11 + 9)² − (11 − 9)²',
  ['198', '397', '396', '40'], 'C',
  '(a + b)² − (a − b)² = 4ab = 4 × 11 × 9 = ==396==\n• Take out the common factor first: a×b + a×c = a(b + c).\n• a³ − b³ = (a − b)(a² + ab + b²) · a³ + b³ = (a + b)(a² − ab + b²).', y=0)

Q("A's salary is 10% more than B's. By what percent is B's salary less than A's?",
  ['10%', '9 1/11%', '14 1/11%', '11 1/9%'], 'B',
  'Take B = 100 → A = 110. B is less by 10 on 110 → 10/110 × 100 = ==9 1/11%==\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Gain% and loss% are always on the cost price; discount is always on the marked price.', y=0)

Q('A sum amounts to ₹6,200 in 3 years and to ₹7,400 in 6 years at simple interest. Find the sum.',
  ['₹5,000', '₹5,400', '₹4,600', '₹5,800'], 'A',
  'Interest for 3 years = ₹7,400 − ₹6,200 = ₹1,200 → one year = ₹400 → 3 years = ₹1,200 → sum = ₹6,200 − ₹1,200 = ==₹5,000==\n• For SI the interest is the same every year; for CI it grows every year.\n• SI = PRT/100 · Amount = P + SI.', y=0)

