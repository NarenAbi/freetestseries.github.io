# Aptitude · NEW practice questions in TNPSC previous-year style (made by tools/gen-gs-practice.py)
Q('24 men can build a wall in 10 days. How many days will 30 men take to build the same wall?',
  ['11 days', '6 days', '10 days', '8 days'], 'D',
  'M₁D₁ = M₂D₂ → 24 × 10 = 30 × D → D = ==8 days==\nTip: More men → fewer days (inverse proportion).\n• A and B together: ab/(a + b) days.\n• If A takes a days, A does 1/a of the work in one day.', y=0)

Q('A is twice as efficient as B. Together they finish a work in 14 days. How long will A alone take?',
  ['35 days', '21 days', '42 days', '28 days'], 'B',
  'Efficiency A : B = 2 : 1 → together 3 units/day. Work = 3 × 14 = 42 units → A alone = 42 ÷ 2 = ==21 days==\n• If A takes a days, A does 1/a of the work in one day.\n• A and B together: ab/(a + b) days.', y=0)

Q('Find the perimeter of a semicircular plate of radius 42 cm. (π = 22/7)',
  ['132 cm', '264 cm', '223 cm', '216 cm'], 'D',
  "Perimeter = πr + 2r = 132 + 84 = ==216 cm==\nTip: Don't forget the straight edge (the diameter).\n• Side up by x% → area up by (2x + x²/100)%.\n• Circle: area πr², circumference 2πr · semicircle perimeter = πr + 2r.", y=0)

Q('If A : B = 5 : 7 and B : C = 3 : 7, find A : B : C.',
  ['15 : 21 : 49', '5 : 7 : 7', '15 : 49 : 21', '5 : 3 : 7'], 'A',
  'Make B the same in both ratios: A : B = 15 : 21 and B : C = 21 : 49 → ==15 : 21 : 49==\n• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.\n• If a : b = c : d, then ad = bc (product of extremes = product of means).', y=0)

Q('By selling a watch for ₹540, a shopkeeper gains 8%. What is the cost price?',
  ['₹496', '₹450', '₹500', '₹600'], 'C',
  'CP = SP × 100/(100 + gain%) = ₹540 × 100/108 = ==₹500==\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).\n• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).', y=0)

Q('Find the greatest four-digit number exactly divisible by 6, 8 and 10.',
  ['9840', '9960', '10080', '9720'], 'B',
  'LCM(6, 8, 10) = 120; 9999 ÷ 120 leaves 39 → 9999 − 39 = ==9960==\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.\n• Product of two numbers = HCF × LCM (only for TWO numbers).', y=0)

Q("The present ages of Arun and Bala are in the ratio 2 : 3. After 12 years the ratio will be 5 : 6. What is Arun's present age?",
  ['20 years', '12 years', '8 years', '6 years'], 'C',
  'Let the ages be 2k and 3k: (2k + 12)/(3k + 12) = 5/6 → 6(2k + 12) = 5(3k + 12) → k = 4.\nArun = 2 × 4 = ==8 years==\nTip: Check — 8 and 12 now; after 12 years 20 and 24, which is 5 : 6 ✓\n• To divide N in the ratio p : q : r, each share = N × part ÷ (p + q + r).\n• Mean proportional of a and b = √(ab) · fourth proportional to a, b, c = bc/a.', y=0)

Q('Find the value of √64 + √225 + √100.',
  ['19', '34', '31', '33'], 'D',
  '8 + 15 + 10 = ==33==\n• Squares to remember: 11² = 121, 12² = 144, 13² = 169, 14² = 196, 15² = 225.\n• √(a + b) is NOT √a + √b.', y=0)

Q('A number is first increased by 25% and then decreased by 25%. The net change is',
  ['an increase of 6¼%', 'a decrease of 6¼%', 'no change', 'a decrease of 2½%'], 'B',
  'Net = 25 − 25 − (25 × 25)/100 = −6¼ → a ==decrease of 6¼%==\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).\n• Gain% and loss% are always on the cost price; discount is always on the marked price.', y=0)

Q('The HCF of two numbers is 15 and their LCM is 180. If one number is 45, find the other.',
  ['45', '12', '75', '60'], 'D',
  'Other = HCF × LCM ÷ given number = 15 × 180 ÷ 45 = ==60==\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.\n• Product of two numbers = HCF × LCM (only for TWO numbers).', y=0)

Q('The diagonal of a square is 10 cm. Find its area.',
  ['25 cm²', '50 cm²', '100 cm²', '20 cm²'], 'B',
  'Area = ½ × d² = ½ × 100 = ==50 cm²==\n• Rhombus area = ½ d₁d₂ · square area = ½ (diagonal)².\n• Rectangle: area lb, perimeter 2(l + b), diagonal √(l² + b²).', y=0)

Q('In how many years will ₹8,000 amount to ₹13,000 at 12½% per annum simple interest?',
  ['6 years', '5 years', '7 years', '10 years'], 'B',
  'SI = ₹5,000 → T = 100 × SI/(PR) = 100 × 5,000/(8,000 × 12½) = ==5 years==\n• SI = PRT/100 · Amount = P + SI.\n• A sum becomes n times in T years at SI → R = 100(n − 1)/T.', y=0)

Q('Find the 22th term of the AP 2, 5, 8, …',
  ['65', '62', '68', '66'], 'A',
  'a_{n} = a + (n − 1)d = 2 + 21 × 3 = ==65==\n• 1 + 2 + … + n = n(n + 1)/2 · sum of first n odd numbers = n².\n• Number of terms = (last − first)/d + 1.', y=0)

Q('How many cubes of side 12 cm can be cut from a cube of side 48 cm?',
  ['12', '16', '64', '128'], 'C',
  '(48 ÷ 12)³ = 4³ = ==64==\n• Cube: V = a³, TSA = 6a² · cuboid: V = lbh, TSA = 2(lb + bh + hl).\n• Sphere: V = ⁴⁄₃πr³, SA = 4πr² · hemisphere TSA = 3πr².', y=0)

Q('A student needs 40% marks to pass. He gets 297 marks and fails by 23 marks. What are the maximum marks?',
  ['750', '900', '742', '800'], 'D',
  'Pass mark = 297 + 23 = 320 = 40% of maximum → maximum = 320 × 100 ÷ 40 = ==800==\n• Gain% and loss% are always on the cost price; discount is always on the marked price.\n• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).', y=0)

Q('The marked price of a mixer is ₹1,500. Two successive discounts of 10% and 10% are given. Find the selling price.',
  ['₹1,175', '₹1,215', '₹1,200', '₹1,265'], 'B',
  '₹1,500 × 90/100 = ₹1,350, then × 90/100 = ==₹1,215==\nTip: Successive discounts are NOT added — 10% + 10% gives less than 20%.\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Successive changes a% and b% → net change = a + b + ab/100 (use − for a decrease).', y=0)

Q('A trader marks his goods 50% above cost price and gives a discount of 20%. His profit percent is',
  ['20% profit', '30% profit', '22% profit', 'no profit, no loss'], 'A',
  'Take CP = 100 → MP = 150 → SP = 150 × 80/100 = 120 → ==20% profit==\n• x% of y = y% of x (e.g. 8% of 50 = 50% of 8 = 4).\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.', y=0)

Q('If x : y = 1 : 3, find (3x + 4y) : (4x + 3y).',
  ['1 : 1', '16 : 13', '13 : 15', '15 : 13'], 'D',
  'Put x = 1 and y = 3: (3 + 12) : (4 + 9) = 15 : 13 = ==15 : 13==\nTip: For a ratio question, any pair in the given ratio works — take the simplest.\n• a : b and b : c → make the common term equal: multiply to get a·c : b·c : b·d.\n• If a : b = c : d, then ad = bc (product of extremes = product of means).', y=0)

Q('A room is 2,000 cm long and 2,400 cm wide. What is the largest square tile (side) that fits the floor exactly?',
  ['200 cm', '800 cm', '410 cm', '400 cm'], 'D',
  "Side = HCF(2000, 2400) = ==400 cm==\n• 'Greatest number that divides…' → HCF · 'least number divisible by…' → LCM.\n• HCF of fractions = HCF of numerators ÷ LCM of denominators; LCM of fractions = LCM of numerators ÷ HCF of denominators.", y=0)

Q("A's salary is 50% more than B's. By what percent is B's salary less than A's?",
  ['100%', '50%', '33⅓%', '38⅓%'], 'C',
  'Take B = 100 → A = 150. B is less by 50 on 150 → 50/150 × 100 = ==33⅓%==\n• Price up by r% → cut use by r/(100 + r) × 100% to keep spending the same.\n• Gain% and loss% are always on the cost price; discount is always on the marked price.', y=0)

