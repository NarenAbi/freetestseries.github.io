# Aptitude · NEW practice questions in TNPSC previous-year style (made by tools/gen-gs-practice.py)
Q('Ravi can finish a work in 15 days and Kumar in 30 days. How long will they take working together?',
  ['15 days', '22½ days', '12 days', '10 days'], 'D',
  'Together = ab/(a + b) = 15 × 30/45 = ==10 days==\n• Wages are shared in the ratio of work done (efficiency × days).\n• M₁D₁H₁/W₁ = M₂D₂H₂/W₂ (men × days × hours ÷ work).', y=0)

Q('Pipes A and B can fill a tank in 12 and 20 hours; pipe C can empty it in 15 hours. If all three are opened together, in how many hours will the tank be full?',
  ['15 hours', '30 hours', '7½ hours', '17 hours'], 'A',
  'Net per hour = 1/12 + 1/20 − 1/15 = 1/15 → time = ==15 hours==\n• Wages are shared in the ratio of work done (efficiency × days).\n• A and B together: ab/(a + b) days.', y=0)

Q('What will ₹10,000 amount to in 3 years at 20% per annum compound interest?',
  ['₹17,280', '₹16,000', '₹17,180', '₹17,480'], 'A',
  'Amount = 10,000 × (1 + 20/100)^{3} = ==₹17,280==\n• Half-yearly compounding: take R/2 per period and 2n periods.\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).', y=0)

Q('If A : B = 4 : 5 and B : C = 2 : 3, find A : B : C.',
  ['4 : 2 : 3', '8 : 10 : 15', '12 : 10 : 15', '4 : 5 : 3'], 'B',
  'Make B the same in both ratios: A : B = 8 : 10 and B : C = 10 : 15 → ==8 : 10 : 15==\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).\n• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.', y=0)

Q("A's salary is 25% more than B's. By what percent is B's salary less than A's?",
  ['33⅓%', '25%', '12½%', '20%'], 'D',
  'Take B = 100 → A = 125. B is less by 25 on 125 → 25/125 × 100 = ==20%==\n• Gain% and loss% are always on the cost price; discount is always on the marked price.\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('By selling a watch for ₹600, a shopkeeper gains 20%. What is the cost price?',
  ['₹480', '₹450', '₹600', '₹500'], 'D',
  'CP = SP × 100/(100 + gain%) = ₹600 × 100/120 = ==₹500==\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('A sum amounts to ₹3,300 in 4 years and to ₹3,900 in 7 years at simple interest. Find the rate of interest.',
  ['10%', '9%', '8%', '16%'], 'C',
  "One year's interest = (₹3,900 − ₹3,300)/3 = ₹200; sum = ₹3,300 − 4 × 200 = ₹2,500 → R = 200/2,500 × 100 = ==8%==\n• For SI the interest is the same every year; for CI it grows every year.\n• SI = PRT/100 · Amount = P + SI.", y=0)

Q('Find the smallest four-digit number exactly divisible by 18, 24 and 30.',
  ['360', '1080', '720', '1440'], 'B',
  'LCM(18, 24, 30) = 360; next multiple of 360 after 1000 = ==1080==\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.', y=0)

Q('Two numbers are in the ratio 5 : 7. If 10 is added to each, the ratio becomes 10 : 13. Find the smaller number.',
  ['25', '42', '40', '30'], 'D',
  'Let them be 5k and 7k: 13(5k + 10) = 10(7k + 10) → k = 6 → smaller = ==30==\n• If a : b = c : d, then ad = bc (product of extremes = product of means).\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.', y=0)

Q('Find the least number which when divided by 12, 18 and 30 leaves a remainder 1 in each case.',
  ['180', '179', '181', '361'], 'C',
  'LCM(12, 18, 30) = 180 → required = 180 + 1 = ==181==\nTip: Same remainder in each case → LCM + remainder.\n• Product of two numbers = HCF × LCM (only for TWO numbers).\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.', y=0)

Q('Three bells toll at intervals of 9, 12 and 15 seconds. If they toll together now, after how many seconds will they next toll together?',
  ['360 seconds', '3 seconds', '36 seconds', '180 seconds'], 'D',
  "LCM(9, 12, 15) = ==180 seconds==\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.", y=0)

Q('Find the LCM of 3/4 and 9/8.',
  ['9/8', '9/4', '3', '3/8'], 'B',
  "LCM = LCM(3, 9) ÷ HCF(4, 8) = 9/4 = ==9/4==\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.\n• HCF always divides the LCM; two consecutive numbers always have HCF 1.", y=0)

Q('Find the compound interest on ₹10,000 for 1 year at 20% per annum, compounded half-yearly.',
  ['₹2,000', '₹2,200', '₹12,100', '₹2,100'], 'D',
  'Half-yearly: rate 10% for 2 periods → 10,000 × (110/100)² = ₹12,100 → CI = ==₹2,100==\n• For 2 years: CI − SI = P(R/100)² · for 3 years: P(R/100)²(3 + R/100).\n• Half-yearly compounding: take R/2 per period and 2n periods.', y=0)

Q('Find the value of 1³ + 2³ + 3³ + … + 20³.',
  ['2,870', '4,200', '44,100', '36,100'], 'C',
  '= [n(n + 1)/2]² = 210² = ==44,100==\n• 1² + 2² + … + n² = n(n + 1)(2n + 1)/6 · 1³ + … + n³ = [n(n + 1)/2]².\n• nth term of an AP = a + (n − 1)d · sum = n/2 [2a + (n − 1)d] = n/2 (first + last).', y=0)

Q('The total surface area of a cube is 96 cm². Find its volume.',
  ['32 cm³', '125 cm³', '96 cm³', '64 cm³'], 'D',
  '6a² = 96 → a² = 16 → a = 4 cm → volume = 4³ = ==64 cm³==\n• Cylinder: V = πr²h, CSA = 2πrh · cone: V = ⅓πr²h, CSA = πrl.\n• Cube: V = a³, TSA = 6a² · cuboid: V = lbh, TSA = 2(lb + bh + hl).', y=0)

Q('Find the mean proportional between 32 and 50.',
  ['80', '40', '41', '42'], 'B',
  'Mean proportional = √(32 × 50) = √1600 = ==40==\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).', y=0)

Q('Find the greatest number which divides 239 and 201 leaving remainders 11 and 9 respectively.',
  ['24', '12', '14', '10'], 'B',
  'Subtract the remainders: 228 and 192 → HCF(228, 192) = ==12==\n• Product of two numbers = HCF × LCM (only for TWO numbers).\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.', y=0)

Q('Find the perimeter of a semicircular plate of radius 7 cm. (π = 22/7)',
  ['36 cm', '22 cm', '44 cm', '43 cm'], 'A',
  "Perimeter = πr + 2r = 22 + 14 = ==36 cm==\nTip: Don't forget the straight edge (the diameter).\n• Side up by x% → area up by (2x + x²/100)%.\n• Circle: area πr², circumference 2πr · semicircle perimeter = πr + 2r.", y=0)

Q('A student needs 45% marks to pass. He gets 165 marks and fails by 15 marks. What are the maximum marks?',
  ['400', '500', '350', '366'], 'A',
  'Pass mark = 165 + 15 = 180 = 45% of maximum → maximum = 180 × 100 ÷ 45 = ==400==\n• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).', y=0)

Q('24 is what percent of 80?',
  ['40%', '35%', '30%', '60%'], 'C',
  '24/80 × 100 = ==30%==\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).', y=0)

