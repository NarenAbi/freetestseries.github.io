# Aptitude pool · TNPSC 2024 (Group IV, General Studies part)
Q("Find the number of days between 12 January 2004 and 7 March 2004.",
  ["52 days", "53 days", "54 days", "51 days"], "C",
  "Let us count it step by step. 2004 is a leap year (2004 ÷ 4 = 501), so February has 29 days.\n"
  "January 13 to 31 = 19 days · February = 29 days · March 1 to 6 = 6 days.\n"
  "19 + 29 + 6 = ==54 days==\n"
  "Tip: 'Between' two dates means we do not count the first and the last date.\n"
  "• Leap year: divisible by 4. A century year must be divisible by 400 (2000 is a leap year, 1900 is not).\n"
  "• 31-day months: Jan, Mar, May, Jul, Aug, Oct, Dec · 30-day months: Apr, Jun, Sep, Nov.", y=2024)

Q("Find the first term of a G.P. in which S_{6} = 4095 and r = 4.",
  ["2", "3", "4", "5"], "B",
  "Sum of n terms of a G.P. (r > 1): S_{n} = a(r^{n} − 1)/(r − 1).\n"
  "S_{6} = a(4^{6} − 1)/(4 − 1) = a(4096 − 1)/3 = 1365a.\n"
  "1365a = 4095 → a = ==3==\n"
  "• G.P.: each term = previous term × r. n-th term t_{n} = ar^{n−1}.\n"
  "• Powers of 4 to remember: 4, 16, 64, 256, 1024, 4096.\n"
  "• If r < 1, use S_{n} = a(1 − r^{n})/(1 − r).", y=2024)

Q("If the circumference of the base of a conical wooden piece is 484 cm, find its volume when its height is 105 cm. (Take π = 22/7)",
  ["6,51,190 cm³", "6,52,290 cm³", "6,52,190 cm³", "5,52,190 cm³"], "C",
  "First find the radius: 2πr = 484 → r = 484 × 7 / 44 = 77 cm.\n"
  "Volume of cone = ⅓πr^{2}h = ⅓ × 22/7 × 77 × 77 × 105\n"
  "= 22 × 11 × 77 × 35 = ==6,52,190 cm³==\n"
  "Tip: Cancel 7 with 77 and 3 with 105 first — the numbers become small and easy.\n"
  "• Cone: volume ⅓πr^{2}h · curved surface πrl · slant height l = √(r^{2} + h^{2}).\n"
  "• A cone holds exactly ⅓ of a cylinder with the same base and height.", y=2024)

Q("The ratio of the volumes of two cones is 2 : 9. If the height of the first cone is half the height of the second cone, find the ratio of their radii.",
  ["2 : 9", "2 : 3", "√2 : 3", "4 : 9"], "B",
  "V_{1}/V_{2} = (r_{1}^{2}h_{1})/(r_{2}^{2}h_{2}) — the ⅓π cancels.\n"
  "2/9 = (r_{1}^{2}/r_{2}^{2}) × (1/2) → r_{1}^{2}/r_{2}^{2} = 4/9 → r_{1} : r_{2} = ==2 : 3==\n"
  "• Ratio questions on solids: write the formula for both, cancel the common constants, then compare.\n"
  "• If only radii change (same height), volume ratio = square of radius ratio.", y=2024)

Q("Arun lent ₹5,000 to Balaji for 2 years and ₹3,000 to Charles for 4 years at the same rate of simple interest. He received ₹2,200 in all as interest. Find the rate of interest.",
  ["5%", "7.5%", "10%", "12.5%"], "C",
  "Simple interest I = PNR/100.\n"
  "From Balaji: 5000 × 2 × R/100 = 100R · From Charles: 3000 × 4 × R/100 = 120R.\n"
  "100R + 120R = 2200 → 220R = 2200 → R = ==10%==\n"
  "• Simple interest: I = PNR/100 · Amount A = P + I.\n"
  "• R = 100I/(PN) and N = 100I/(PR) — the same formula turned around.", y=2024)

Q("Manohar pays an interest of ₹750 for 2 years on a sum of ₹4,500. Find the rate of simple interest.",
  ["7½%", "8⅓%", "8½%", "7⅓%"], "B",
  "R = 100 × I / (P × N) = 100 × 750 / (4500 × 2) = 75000 / 9000 = 25/3 = ==8⅓%==\n"
  "Tip: 1/3 = 33⅓%, 1/12 = 8⅓%, 1/8 = 12½%, 1/6 = 16⅔% — fractions like these appear often.\n"
  "• Simple interest is the same every year: here ₹375 per year.\n"
  "• Rate per year = interest of one year ÷ principal × 100 = 375 ÷ 4500 × 100.", y=2024)

Q("60 workers can spin a bale of cotton in 7 days. In how many days will 42 workers spin it?",
  ["10", "12", "20", "8"], "A",
  "More workers → fewer days. This is inverse proportion, so men × days stays the same.\n"
  "60 × 7 = 42 × D → D = 420 / 42 = ==10 days==\n"
  "• Work rule: M_{1}D_{1} = M_{2}D_{2} (add hours H and work W if given: M_{1}D_{1}H_{1}/W_{1} = M_{2}D_{2}H_{2}/W_{2}).\n"
  "• Direct proportion: both increase together (more work, more days). Inverse: one up, other down.", y=2024)

Q("What is the smallest 5-digit number that is exactly divisible by 156 and 124?",
  ["10208", "14308", "14108", "14508"], "D",
  "A number divisible by both must be a multiple of their LCM.\n"
  "156 = 2^{2} × 3 × 13 and 124 = 2^{2} × 31 → LCM = 4 × 3 × 13 × 31 = 4836.\n"
  "Multiples: 4836, 9672 (4 digits), 14508 (5 digits) → ==14508==\n"
  "• LCM = product of the highest powers of all prime factors. HCF = product of the lowest powers of common factors.\n"
  "• For two numbers: HCF × LCM = product of the numbers.", y=2024)

Q("Find the smallest number which, when divided by 254 and 508, leaves the remainder 4 in each case.",
  ["512", "762", "1024", "1524"], "A",
  "Smallest number divisible by both = LCM(254, 508). Since 508 = 2 × 254, LCM = 508.\n"
  "Add the remainder: 508 + 4 = ==512==\n"
  "• 'Same remainder r in each case' → answer = LCM + r.\n"
  "• 'Remainders differ but (divisor − remainder) is the same k' → answer = LCM − k.", y=2024)

Q("Kuralmathi bought a raincoat and saved ₹25 because of a discount of 20%. What was the original price of the raincoat?",
  ["₹120", "₹125", "₹80", "₹75"], "B",
  "The saving is the discount. 20% of the marked price = ₹25.\n"
  "Marked price = 25 × 100 / 20 = ==₹125==\n"
  "• Discount is always calculated on the marked (list) price.\n"
  "• Selling price = marked price × (100 − discount%)/100 → here she paid ₹100.", y=2024)

Q("Find two consecutive odd numbers whose sum is 200.",
  ["91, 109", "97, 103", "99, 101", "95, 105"], "C",
  "Let the numbers be x and x + 2. x + x + 2 = 200 → 2x = 198 → x = 99.\n"
  "The numbers are ==99 and 101==\n"
  "Tip: Two consecutive odd numbers sit on either side of half the sum: 200 ÷ 2 = 100 → 99 and 101.\n"
  "• Consecutive numbers differ by 1; consecutive odd or even numbers differ by 2.", y=2024)

Q("12 farmers can plough a field in 49 days. By how many days will the work be reduced if 21 farmers plough the same field?",
  ["28 days", "21 days", "20 days", "27 days"], "B",
  "Farmers × days is constant: 12 × 49 = 21 × D → D = 588 / 21 = 28 days.\n"
  "Days reduced = 49 − 28 = ==21 days==\n"
  "Tip: Read the question twice — it asks how many days are REDUCED, not the new number of days (28 is a trap option).\n"
  "• Inverse proportion: M_{1}D_{1} = M_{2}D_{2}.", y=2024)

Q("A satellite is placed in its orbit in 7 hours 16 minutes 20 seconds. Express this time in seconds.",
  ["26180 seconds", "26080 seconds", "25180 seconds", "25080 seconds"], "A",
  "7 hours = 7 × 3600 = 25200 s · 16 minutes = 16 × 60 = 960 s · plus 20 s.\n"
  "25200 + 960 + 20 = ==26180 seconds==\n"
  "• 1 hour = 60 minutes = 3600 seconds · 1 day = 86,400 seconds.", y=2024)

Q("The population of a town is increasing at the rate of 6% per annum. It was 2,38,765 in the year 2018. Find the population in the year 2016.",
  ["2,12,000", "2,12,500", "2,13,000", "2,13,500"], "B",
  "Going back 2 years, divide by (1.06)^{2} = 1.1236.\n"
  "P = 238765 / 1.1236 = ==2,12,500==\n"
  "Quick check: 212500 × 1.06 = 225250 → × 1.06 = 238765 ✓.\n"
  "• Growth: P_{n} = P(1 + r/100)^{n} · Earlier population: P = P_{n} / (1 + r/100)^{n}.\n"
  "• Depreciation (value falling): P_{n} = P(1 − r/100)^{n}.", y=2024)

Q("Principal = ₹4,000, rate = 5% per annum, time = 1 year, interest compounded half-yearly. Find the compound interest.",
  ["₹202.50", "₹202.00", "₹100.50", "₹100.00"], "A",
  "Half-yearly: rate becomes 5/2 = 2.5% per half-year, and 1 year = 2 half-years.\n"
  "A = 4000 × (1.025)^{2} = 4000 × 1.050625 = 4202.50 → CI = ==₹202.50==\n"
  "• Half-yearly: R/2 and 2n · Quarterly: R/4 and 4n.\n"
  "• Simple interest here would be ₹200; compounding adds the 'interest on interest' of ₹2.50.", y=2024)

Q("Find the ratio of the volume of a cube to the volume of a sphere that exactly fits inside the cube.",
  ["π : 6", "6 : π", "π : 12", "12 : π"], "B",
  "If the cube has side a, the sphere that fits inside has diameter a, so radius a/2.\n"
  "Cube = a^{3} · Sphere = 4/3 π (a/2)^{3} = πa^{3}/6.\n"
  "Ratio = a^{3} : πa^{3}/6 = ==6 : π==\n"
  "• Sphere: volume 4/3 πr^{3}, surface area 4πr^{2} · Hemisphere: volume 2/3 πr^{3}, total surface 3πr^{2}.\n"
  "• Cube: volume a^{3}, total surface 6a^{2}, diagonal a√3.", y=2024)

Q("America's famous Golden Gate Bridge is 6480 ft long with a 756 ft tall tower. A model of this bridge shown at a fair is 60 ft long. How tall is the tower of the model?",
  ["6 ft", "5 ft", "7 ft", "8 ft"], "C",
  "A model keeps the same ratio (direct proportion).\n"
  "Scale = 60 / 6480 = 1/108 → tower = 756 / 108 = ==7 ft==\n"
  "• Direct proportion: a/b = c/d → cross-multiply.\n"
  "• Scale models, maps and recipes all use direct proportion.", y=2024)
