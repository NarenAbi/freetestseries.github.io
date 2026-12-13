// TNPSC AE (Electrical) – Electric and Magnetic Fields. Converted from the author's mock test page.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-em-fields-01"] = {
 "id": "tnpsc-ae-em-fields-01",
 "exam": "TNPSC AE",
 "title": "Electric and Magnetic Fields – Test 1",
 "duration": 90,
 "negativeFraction": 0,
 "answerNotKnown": true,
 "instructions": [
  "100 questions on Electric and Magnetic Fields, covering Coulomb's and Gauss's laws, potential and capacitance, boundary conditions, Biot–Savart and Ampere's laws, magnetic circuits, forces and inductance. 90 minutes.",
  "Fields questions reward clear concepts. One careful round here and the formulas will stay with you.",
  "Each question carries 1½ marks (150 marks in all) and has five options, (A) to (E). Choose (E) Answer not known only if you really cannot work it out. There is no negative marking.",
  "The timer keeps running even if you close the page. The test submits itself when the time is over.",
  "After you submit, read the solutions carefully — they explain every step and turn each question into quick revision."
],
 "sections": [
  {
   "name": "Electric and Magnetic Fields",
   "questions": [
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "According to Coulomb's law, the force between two point charges is",
     "options": [
      "Directly proportional to the distance between them",
      "Inversely proportional to the distance between them",
      "Inversely proportional to the square of the distance between them",
      "Independent of the medium between them"
     ],
     "answer": 2,
     "explanation": "F = Q<sub>1</sub>Q<sub>2</sub>/(4πεr<sup>2</sup>).<br>The force is directly proportional to the product of the charges and inversely proportional to the square of the distance. It also depends on the permittivity of the medium."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two point charges of 2 μC and 3 μC are placed 3 m apart in free space. The force between them is",
     "options": [
      "6 mN",
      "18 mN",
      "2 mN",
      "54 mN"
     ],
     "answer": 0,
     "explanation": "F = 9 × 10<sup>9</sup> × Q<sub>1</sub>Q<sub>2</sub>/r<sup>2</sup>, since 1/(4πε<sub>0</sub>) = 9 × 10<sup>9</sup> m/F.<br>F = 9 × 10<sup>9</sup> × (2 × 10<sup>−6</sup>)(3 × 10<sup>−6</sup>)/3<sup>2</sup> = 9 × 10<sup>9</sup> × 6 × 10<sup>−12</sup>/9<br>F = 6 × 10<sup>−3</sup> N = 6 mN (repulsive, as both charges are positive)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the distance between two point charges is doubled, the force between them",
     "options": [
      "Is doubled",
      "Is halved",
      "Becomes one-fourth",
      "Becomes four times"
     ],
     "answer": 2,
     "explanation": "F ∝ 1/r<sup>2</sup>.<br>When r becomes 2r, F' = F/(2)<sup>2</sup> = F/4."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two point charges placed in air exert a force F on each other. If the same charges are placed at the same distance in a medium of relative permittivity 4, the force becomes",
     "options": [
      "4F",
      "F/4",
      "F/2",
      "F/16"
     ],
     "answer": 1,
     "explanation": "F = Q<sub>1</sub>Q<sub>2</sub>/(4πε<sub>0</sub>ε<sub>r</sub>r<sup>2</sup>), so F ∝ 1/ε<sub>r</sub>.<br>F' = F/ε<sub>r</sub> = F/4."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit of electric field intensity is",
     "options": [
      "C/m<sup>2</sup>",
      "V/m",
      "Wb/m<sup>2</sup>",
      "A/m"
     ],
     "answer": 1,
     "explanation": "E = force per unit charge = N/C. Also E = −dV/dx, so its unit is V/m (1 N/C = 1 V/m).<br>C/m<sup>2</sup> is the unit of D, Wb/m<sup>2</sup> of B and A/m of H."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The electric field intensity at a distance of 2 m from a point charge of 4 nC in free space is",
     "options": [
      "18 V/m",
      "4.5 V/m",
      "36 V/m",
      "9 V/m"
     ],
     "answer": 3,
     "explanation": "E = Q/(4πε<sub>0</sub>r<sup>2</sup>) = 9 × 10<sup>9</sup> × Q/r<sup>2</sup>.<br>E = 9 × 10<sup>9</sup> × 4 × 10<sup>−9</sup>/2<sup>2</sup> = 36/4 = 9 V/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit of electric flux density is",
     "options": [
      "V/m",
      "C/m",
      "N/C",
      "C/m<sup>2</sup>"
     ],
     "answer": 3,
     "explanation": "Electric flux density D = electric flux per unit area = ψ/A.<br>Flux is measured in coulombs, so D is in C/m<sup>2</sup>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The relation between electric flux density D and electric field intensity E in a medium of permittivity ε is",
     "options": [
      "D = εE",
      "D = E/ε",
      "D = ε<sup>2</sup>E",
      "D = μE"
     ],
     "answer": 0,
     "explanation": "D = εE = ε<sub>0</sub>ε<sub>r</sub>E.<br>For free space, D = ε<sub>0</sub>E."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The electric flux density at a given distance from a point charge is independent of –––––––",
     "options": [
      "The magnitude of the charge",
      "The distance from the charge",
      "The permittivity of the medium",
      "Both the charge and the distance"
     ],
     "answer": 2,
     "explanation": "D = Q/(4πr<sup>2</sup>).<br>The expression contains only the charge and the distance, not the permittivity. (E = D/ε does depend on the medium.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Gauss's law states that the total electric flux passing through any closed surface is equal to",
     "options": [
      "The total charge enclosed by the surface",
      "The total charge outside the surface",
      "The potential of the surface",
      "Zero always"
     ],
     "answer": 0,
     "explanation": "Gauss's law: ψ = ∮ D · dS = Q<sub>enclosed</sub>.<br>Charges outside the closed surface contribute no net flux through it."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A closed surface encloses three point charges of +5 μC, −3 μC and +2 μC. The net electric flux leaving the surface is",
     "options": [
      "10 μC",
      "4 μC",
      "6 μC",
      "Zero"
     ],
     "answer": 1,
     "explanation": "By Gauss's law, net flux = algebraic sum of the enclosed charges.<br>ψ = +5 − 3 + 2 = 4 μC."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The point (differential) form of Gauss's law, which is Maxwell's first equation, is",
     "options": [
      "∇ · D = ρ<sub>v</sub>",
      "∇ · B = 0",
      "∇ × E = −∂B/∂t",
      "∇ × H = J"
     ],
     "answer": 0,
     "explanation": "Applying the divergence theorem to ∮ D · dS = ∫ ρ<sub>v</sub> dv gives ∇ · D = ρ<sub>v</sub>.<br>The divergence of D at a point equals the volume charge density at that point."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The electric flux density in a region is D = x<sup>2</sup> a<sub>x</sub> + y<sup>2</sup> a<sub>y</sub> + z<sup>2</sup> a<sub>z</sub> C/m<sup>2</sup>. The volume charge density at the point (1, 2, 3) is",
     "options": [
      "6 C/m<sup>3</sup>",
      "14 C/m<sup>3</sup>",
      "12 C/m<sup>3</sup>",
      "36 C/m<sup>3</sup>"
     ],
     "answer": 2,
     "explanation": "ρ<sub>v</sub> = ∇ · D = ∂D<sub>x</sub>/∂x + ∂D<sub>y</sub>/∂y + ∂D<sub>z</sub>/∂z = 2x + 2y + 2z.<br>At (1, 2, 3): ρ<sub>v</sub> = 2(1) + 2(2) + 2(3) = 12 C/m<sup>3</sup>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The divergence theorem converts a",
     "options": [
      "Line integral into a surface integral",
      "Closed surface integral into a volume integral",
      "Line integral into a volume integral",
      "Volume integral into a line integral"
     ],
     "answer": 1,
     "explanation": "Divergence theorem: ∮ A · dS = ∫ (∇ · A) dv.<br>(Stokes' theorem converts a closed line integral into a surface integral.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The divergence of the curl of any vector field is",
     "options": [
      "Unity",
      "The vector itself",
      "Infinite",
      "Zero"
     ],
     "answer": 3,
     "explanation": "Vector identity: ∇ · (∇ × A) = 0 for any vector A.<br>(Similarly, the curl of the gradient of any scalar is zero.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A vector field whose divergence is zero everywhere is called",
     "options": [
      "An irrotational field",
      "A solenoidal field",
      "A conservative field",
      "A lamellar field"
     ],
     "answer": 1,
     "explanation": "∇ · A = 0 means the field has no sources or sinks; its lines are continuous. Such a field is solenoidal. Example: magnetic flux density B.<br>(A field with zero curl is irrotational or conservative.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For an electrostatic field, which one of the following is true?",
     "options": [
      "∇ × E = 0",
      "∇ × E = −∂B/∂t",
      "∇ × E = J",
      "∇ · E = 0 everywhere"
     ],
     "answer": 0,
     "explanation": "The electrostatic field is conservative: ∮ E · dl = 0. By Stokes' theorem, ∇ × E = 0 (irrotational field)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The relation between the electric field intensity E and the electric potential V is",
     "options": [
      "E = ∇V",
      "E = −∇V",
      "E = −∇<sup>2</sup>V",
      "E = ∇ × V"
     ],
     "answer": 1,
     "explanation": "The electric field is the negative gradient of potential: E = −∇V.<br>The negative sign shows that E points in the direction of decreasing potential."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The potential in a region is V = 2x<sup>2</sup> + 3y volts. The electric field intensity at the point (1, 2, 3) is",
     "options": [
      "4a<sub>x</sub> + 3a<sub>y</sub> V/m",
      "−4a<sub>x</sub> − 3a<sub>y</sub> V/m",
      "−2a<sub>x</sub> − 3a<sub>y</sub> V/m",
      "−4a<sub>x</sub> − 6a<sub>y</sub> V/m"
     ],
     "answer": 1,
     "explanation": "E = −∇V = −(∂V/∂x a<sub>x</sub> + ∂V/∂y a<sub>y</sub> + ∂V/∂z a<sub>z</sub>) = −(4x a<sub>x</sub> + 3 a<sub>y</sub>).<br>At (1, 2, 3): E = −4a<sub>x</sub> − 3a<sub>y</sub> V/m. (Magnitude = 5 V/m.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The potential at a distance of 3 m from a point charge of 1 nC in free space is",
     "options": [
      "1 V",
      "9 V",
      "3 V",
      "27 V"
     ],
     "answer": 2,
     "explanation": "V = Q/(4πε<sub>0</sub>r) = 9 × 10<sup>9</sup> × Q/r.<br>V = 9 × 10<sup>9</sup> × 1 × 10<sup>−9</sup>/3 = 3 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The potential due to a point charge at a distance r from it varies as",
     "options": [
      "1/r<sup>2</sup>",
      "r",
      "1/r<sup>3</sup>",
      "1/r"
     ],
     "answer": 3,
     "explanation": "V = Q/(4πεr), so V ∝ 1/r.<br>(The field of a point charge varies as 1/r<sup>2</sup>.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The electric field intensity due to an infinitely long uniform line charge, at a perpendicular distance ρ from it, varies as",
     "options": [
      "1/ρ",
      "1/ρ<sup>2</sup>",
      "ρ",
      "It is independent of ρ"
     ],
     "answer": 0,
     "explanation": "Applying Gauss's law to a coaxial cylindrical surface: E = ρ<sub>L</sub>/(2πε<sub>0</sub>ρ).<br>Hence E ∝ 1/ρ."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An infinitely long line charge of density 2 nC/m is placed in free space. The electric field intensity at a perpendicular distance of 2 m from it is",
     "options": [
      "9 V/m",
      "36 V/m",
      "18 V/m",
      "4.5 V/m"
     ],
     "answer": 2,
     "explanation": "E = ρ<sub>L</sub>/(2πε<sub>0</sub>r) = 18 × 10<sup>9</sup> × ρ<sub>L</sub>/r, since 1/(2πε<sub>0</sub>) = 18 × 10<sup>9</sup>.<br>E = 18 × 10<sup>9</sup> × 2 × 10<sup>−9</sup>/2 = 18 V/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The electric field intensity due to an infinite plane sheet of uniform surface charge density ρ<sub>s</sub> in free space is",
     "options": [
      "ρ<sub>s</sub>/ε<sub>0</sub>",
      "ρ<sub>s</sub>/(2ε<sub>0</sub>)",
      "ρ<sub>s</sub>/(4πε<sub>0</sub>r<sup>2</sup>)",
      "ρ<sub>s</sub>/(2πε<sub>0</sub>r)"
     ],
     "answer": 1,
     "explanation": "By Gauss's law (pill-box surface), E = ρ<sub>s</sub>/(2ε<sub>0</sub>), directed normal to the sheet.<br>It is independent of the distance from the sheet."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An infinite plane sheet in free space carries a uniform surface charge density of 17.7 nC/m<sup>2</sup>. The electric field intensity at a point 5 m from the sheet is approximately",
     "options": [
      "2000 V/m",
      "500 V/m",
      "100 V/m",
      "1000 V/m"
     ],
     "answer": 3,
     "explanation": "E = ρ<sub>s</sub>/(2ε<sub>0</sub>); it does not depend on the distance of 5 m.<br>E = 17.7 × 10<sup>−9</sup>/(2 × 8.854 × 10<sup>−12</sup>) = 17.7 × 10<sup>−9</sup>/(17.708 × 10<sup>−12</sup>) ≈ 1000 V/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The electric field intensity inside a hollow charged conducting sphere is",
     "options": [
      "Zero",
      "The same as that at the surface",
      "Maximum at the centre",
      "Proportional to the distance from the centre"
     ],
     "answer": 0,
     "explanation": "The charge resides entirely on the outer surface. A Gaussian surface drawn inside the sphere encloses no charge, so D = 0 and E = 0 inside."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The potential at any point inside a charged conducting sphere of radius a is",
     "options": [
      "Zero",
      "Inversely proportional to the distance from the centre",
      "Constant and equal to the potential at the surface",
      "Infinite at the centre"
     ],
     "answer": 2,
     "explanation": "Inside the sphere E = 0, so there is no change of potential from the surface to any interior point.<br>V<sub>inside</sub> = V<sub>surface</sub> = Q/(4πε<sub>0</sub>a)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For points outside a uniformly charged sphere, the electric field is the same as if",
     "options": [
      "The charge were spread on an infinite plane",
      "The charge were distributed along a diameter",
      "Half the charge were placed at the centre",
      "The entire charge were concentrated at its centre"
     ],
     "answer": 3,
     "explanation": "A spherical Gaussian surface of radius r &gt; a encloses the total charge Q, giving E = Q/(4πε<sub>0</sub>r<sup>2</sup>).<br>This is the field of a point charge Q placed at the centre."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A sphere of radius a carries a uniform volume charge density. At a point inside the sphere at distance r (r &lt; a) from the centre, the electric field intensity is",
     "options": [
      "Inversely proportional to r<sup>2</sup>",
      "Directly proportional to r",
      "Constant",
      "Zero"
     ],
     "answer": 1,
     "explanation": "Charge enclosed by a Gaussian sphere of radius r is ρ<sub>v</sub> × (4/3)πr<sup>3</sup>.<br>E × 4πr<sup>2</sup> = ρ<sub>v</sub>(4/3)πr<sup>3</sup>/ε<sub>0</sub>, so E = ρ<sub>v</sub>r/(3ε<sub>0</sub>), i.e. E ∝ r."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A conducting sphere of radius 0.1 m in free space carries a charge of 1 nC. The potential at its surface is",
     "options": [
      "9 V",
      "900 V",
      "90 V",
      "0.9 V"
     ],
     "answer": 2,
     "explanation": "V = Q/(4πε<sub>0</sub>a) = 9 × 10<sup>9</sup> × 1 × 10<sup>−9</sup>/0.1 = 90 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The work done in moving a charge from one point to another on an equipotential surface is",
     "options": [
      "Zero",
      "Maximum",
      "Dependent on the path followed",
      "Equal to the product of charge and potential"
     ],
     "answer": 0,
     "explanation": "W = Q(V<sub>2</sub> − V<sub>1</sub>). On an equipotential surface V<sub>2</sub> = V<sub>1</sub>, so W = 0.<br>The electric field is everywhere perpendicular to an equipotential surface."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The work done in moving a charge of 2 C through a potential difference of 10 V is",
     "options": [
      "5 J",
      "20 J",
      "0.2 J",
      "12 J"
     ],
     "answer": 1,
     "explanation": "W = QV = 2 × 10 = 20 J."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The dielectric strength of air at normal temperature and pressure is approximately",
     "options": [
      "3 kV/cm",
      "30 kV/mm",
      "300 kV/cm",
      "30 kV/cm"
     ],
     "answer": 3,
     "explanation": "Air breaks down at a field of about 3 × 10<sup>6</sup> V/m = 3 kV/mm = 30 kV/cm (peak)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a dielectric medium with polarization P, the electric flux density is given by",
     "options": [
      "D = ε<sub>0</sub>E − P",
      "D = ε<sub>0</sub>(E + P)",
      "D = ε<sub>0</sub>E + P",
      "D = P/ε<sub>0</sub>"
     ],
     "answer": 2,
     "explanation": "The applied field polarizes the dielectric. The flux density is the free-space term plus the polarization: D = ε<sub>0</sub>E + P.<br>With P = ε<sub>0</sub>χ<sub>e</sub>E, D = ε<sub>0</sub>(1 + χ<sub>e</sub>)E = ε<sub>0</sub>ε<sub>r</sub>E."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The electric susceptibility χ<sub>e</sub> of a dielectric is related to its relative permittivity ε<sub>r</sub> by",
     "options": [
      "χ<sub>e</sub> = ε<sub>r</sub> + 1",
      "χ<sub>e</sub> = 1/ε<sub>r</sub>",
      "χ<sub>e</sub> = ε<sub>r</sub>",
      "χ<sub>e</sub> = ε<sub>r</sub> − 1"
     ],
     "answer": 3,
     "explanation": "D = ε<sub>0</sub>E + P = ε<sub>0</sub>(1 + χ<sub>e</sub>)E = ε<sub>0</sub>ε<sub>r</sub>E.<br>Hence ε<sub>r</sub> = 1 + χ<sub>e</sub>, i.e. χ<sub>e</sub> = ε<sub>r</sub> − 1."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "At a charge-free boundary between two perfect dielectrics, the quantities that are continuous are",
     "options": [
      "Tangential component of E and normal component of D",
      "Tangential component of D and normal component of E",
      "Normal components of both E and D",
      "Tangential components of both E and D"
     ],
     "answer": 0,
     "explanation": "Boundary conditions: E<sub>t1</sub> = E<sub>t2</sub> and D<sub>n1</sub> − D<sub>n2</sub> = ρ<sub>s</sub>.<br>For a charge-free boundary ρ<sub>s</sub> = 0, so D<sub>n1</sub> = D<sub>n2</sub>. Tangential E and normal D are continuous."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Under static conditions, the electric field at the surface of a perfect conductor is",
     "options": [
      "Tangential to the surface",
      "Normal to the surface",
      "Zero in all directions",
      "Inclined at 45° to the surface"
     ],
     "answer": 1,
     "explanation": "The conductor surface is an equipotential, so the tangential component of E is zero.<br>The field is entirely normal to the surface, with D<sub>n</sub> = ρ<sub>s</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The relative permittivity of free space is",
     "options": [
      "8.854 × 10<sup>−12</sup>",
      "1",
      "Zero",
      "4π × 10<sup>−7</sup>"
     ],
     "answer": 1,
     "explanation": "ε<sub>r</sub> = ε/ε<sub>0</sub>. For free space ε = ε<sub>0</sub>, so ε<sub>r</sub> = 1. (8.854 × 10<sup>−12</sup> F/m is the absolute permittivity ε<sub>0</sub>; 4π × 10<sup>−7</sup> H/m is μ<sub>0</sub>.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The capacitance of a parallel-plate capacitor with plate area A, plate separation d and dielectric of permittivity ε is",
     "options": [
      "εd/A",
      "A/(εd)",
      "εA/d",
      "ε/(Ad)"
     ],
     "answer": 2,
     "explanation": "C = Q/V = (DA)/(Ed) = εA/d."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A parallel-plate capacitor has a plate area of 0.1 m<sup>2</sup>, a plate separation of 1 mm and a mica dielectric of relative permittivity 5. Its capacitance is",
     "options": [
      "0.885 nF",
      "4.43 nF",
      "44.3 nF",
      "4.43 pF"
     ],
     "answer": 1,
     "explanation": "C = ε<sub>0</sub>ε<sub>r</sub>A/d = 8.854 × 10<sup>−12</sup> × 5 × 0.1/(1 × 10<sup>−3</sup>)<br>C = 4.427 × 10<sup>−9</sup> F ≈ 4.43 nF."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An air capacitor has a capacitance of 10 pF. If the space between the plates is completely filled with a dielectric of relative permittivity 6, the capacitance becomes",
     "options": [
      "1.67 pF",
      "16 pF",
      "60 pF",
      "360 pF"
     ],
     "answer": 2,
     "explanation": "C = ε<sub>r</sub> × C<sub>air</sub> = 6 × 10 = 60 pF."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the plate area of a parallel-plate capacitor is doubled and the separation between the plates is halved, the capacitance",
     "options": [
      "Remains unchanged",
      "Is doubled",
      "Is halved",
      "Becomes four times"
     ],
     "answer": 3,
     "explanation": "C = εA/d.<br>C' = ε(2A)/(d/2) = 4εA/d = 4C."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The energy stored in a 10 μF capacitor charged to 200 V is",
     "options": [
      "0.2 J",
      "0.4 J",
      "2 J",
      "1 mJ"
     ],
     "answer": 0,
     "explanation": "W = ½CV<sup>2</sup> = ½ × 10 × 10<sup>−6</sup> × 200<sup>2</sup> = ½ × 10 × 10<sup>−6</sup> × 40000 = 0.2 J."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The energy density in an electrostatic field is",
     "options": [
      "εE<sup>2</sup>",
      "½εE",
      "½ε<sup>2</sup>E",
      "½εE<sup>2</sup>"
     ],
     "answer": 3,
     "explanation": "Energy stored per unit volume = ½ D E = ½εE<sup>2</sup> J/m<sup>3</sup>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The capacitance of an isolated conducting sphere of radius 9 cm in free space is",
     "options": [
      "1 pF",
      "10 pF",
      "100 pF",
      "81 pF"
     ],
     "answer": 1,
     "explanation": "C = 4πε<sub>0</sub>a = a/(9 × 10<sup>9</sup>).<br>C = 0.09/(9 × 10<sup>9</sup>) = 10 × 10<sup>−12</sup> F = 10 pF."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The capacitance per unit length of a coaxial cable with inner conductor radius a, outer conductor radius b and dielectric of permittivity ε is",
     "options": [
      "2πε/ln(b/a)",
      "2πε ln(b/a)",
      "4πε ab/(b − a)",
      "πε/ln(b/a)"
     ],
     "answer": 0,
     "explanation": "Field between the conductors: E = ρ<sub>L</sub>/(2περ). Potential difference V = (ρ<sub>L</sub>/2πε) ln(b/a).<br>C per unit length = ρ<sub>L</sub>/V = 2πε/ln(b/a) F/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The capacitance of a spherical capacitor formed by two concentric spheres of radii a and b (b &gt; a) with a dielectric of permittivity ε is",
     "options": [
      "4πε(b − a)/(ab)",
      "4πε ab/(b − a)",
      "2πε/ln(b/a)",
      "4πεa"
     ],
     "answer": 1,
     "explanation": "V = (Q/4πε)(1/a − 1/b) = Q(b − a)/(4πε ab).<br>C = Q/V = 4πε ab/(b − a)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The charge stored in a 5 μF capacitor connected across a 100 V DC supply is",
     "options": [
      "20 μC",
      "50 μC",
      "500 μC",
      "5 mC"
     ],
     "answer": 2,
     "explanation": "Q = CV = 5 × 10<sup>−6</sup> × 100 = 500 × 10<sup>−6</sup> C = 500 μC."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Assertion (A) : The electrostatic field is a conservative field.<br>Reason (R) : The line integral of the electrostatic field intensity around any closed path is zero.",
     "options": [
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"
     ],
     "answer": 0,
     "explanation": "A field is conservative when the work done around any closed path is zero. For the electrostatic field ∮ E · dl = 0, so the work done in carrying a charge around a closed path is zero.<br>Both statements are true and (R) is the reason for (A)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Consider the following statements regarding electric lines of force in an electrostatic field :<br>1. They originate on positive charges and terminate on negative charges.<br>2. Two lines of force never intersect each other.<br>3. They form closed loops.<br>Which of the statements given above are correct?",
     "options": [
      "1 only",
      "1 and 2 only",
      "2 and 3 only",
      "1, 2 and 3"
     ],
     "answer": 1,
     "explanation": "Statement 1 is correct: electric flux lines start on positive charges and end on negative charges.<br>Statement 2 is correct: if two lines crossed, the field would have two directions at one point, which is impossible.<br>Statement 3 is wrong: electrostatic lines of force do not form closed loops (magnetic flux lines do)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit of magnetomotive force is",
     "options": [
      "Weber",
      "Ampere-turn per weber",
      "Tesla",
      "Ampere-turn"
     ],
     "answer": 3,
     "explanation": "MMF = NI, the product of the number of turns and the current. Its unit is the ampere-turn (AT)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit of reluctance is",
     "options": [
      "Ampere-turn per weber",
      "Weber per ampere-turn",
      "Henry",
      "Ampere-turn per metre"
     ],
     "answer": 0,
     "explanation": "Reluctance S = MMF/flux = AT/Wb (also written as H<sup>−1</sup>).<br>(Wb/AT is the unit of permeance; AT/m is the unit of H.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The reluctance of a magnetic path of length l, cross-sectional area A and permeability μ is",
     "options": [
      "μA/l",
      "l/(μA)",
      "μl/A",
      "A/(μl)"
     ],
     "answer": 1,
     "explanation": "S = l/(μA) = l/(μ<sub>0</sub>μ<sub>r</sub>A).<br>This is similar to the resistance R = l/(σA) of an electric circuit."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the analogy between magnetic and electric circuits, permeance corresponds to",
     "options": [
      "Resistance",
      "EMF",
      "Conductance",
      "Current"
     ],
     "answer": 2,
     "explanation": "Permeance is the reciprocal of reluctance, just as conductance is the reciprocal of resistance.<br>MMF ↔ EMF, flux ↔ current, reluctance ↔ resistance, permeance ↔ conductance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A coil of 500 turns carries a current of 2 A. The magnetomotive force produced is",
     "options": [
      "250 AT",
      "1000 AT",
      "502 AT",
      "4000 AT"
     ],
     "answer": 1,
     "explanation": "MMF = NI = 500 × 2 = 1000 AT."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An iron ring has a mean length of 0.5 m, a cross-sectional area of 5 cm<sup>2</sup> and a relative permeability of 1000. Its reluctance is approximately",
     "options": [
      "7.96 × 10<sup>8</sup> AT/Wb",
      "7.96 × 10<sup>3</sup> AT/Wb",
      "7.96 × 10<sup>5</sup> AT/Wb",
      "1.26 × 10<sup>−6</sup> AT/Wb"
     ],
     "answer": 2,
     "explanation": "S = l/(μ<sub>0</sub>μ<sub>r</sub>A), with A = 5 cm<sup>2</sup> = 5 × 10<sup>−4</sup> m<sup>2</sup>.<br>S = 0.5/(4π × 10<sup>−7</sup> × 1000 × 5 × 10<sup>−4</sup>) = 0.5/(6.283 × 10<sup>−7</sup>)<br>S = 7.96 × 10<sup>5</sup> AT/Wb."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A magnetic circuit has a reluctance of 2 × 10<sup>6</sup> AT/Wb and is excited by an MMF of 1000 AT. The flux in the circuit is",
     "options": [
      "2 mWb",
      "0.5 Wb",
      "5 mWb",
      "0.5 mWb"
     ],
     "answer": 3,
     "explanation": "Flux φ = MMF/reluctance = 1000/(2 × 10<sup>6</sup>) = 0.5 × 10<sup>−3</sup> Wb = 0.5 mWb."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A coil of 200 turns wound uniformly on a ring of mean length 0.6 m carries a current of 3 A. The magnetic field intensity in the ring is",
     "options": [
      "1000 AT/m",
      "360 AT/m",
      "100 AT/m",
      "600 AT/m"
     ],
     "answer": 0,
     "explanation": "H = NI/l = 200 × 3/0.6 = 1000 AT/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit of magnetic flux density is",
     "options": [
      "Weber",
      "Tesla",
      "Ampere per metre",
      "Henry"
     ],
     "answer": 1,
     "explanation": "B = flux per unit area = Wb/m<sup>2</sup> = tesla (T)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit of magnetic field intensity is",
     "options": [
      "Wb/m<sup>2</sup>",
      "H/m",
      "A/m",
      "AT/Wb"
     ],
     "answer": 2,
     "explanation": "H = MMF per unit length = NI/l, measured in ampere-turns per metre, i.e. A/m.<br>(H/m is the unit of permeability.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The effect of introducing an air gap in the iron core of a magnetic circuit is to",
     "options": [
      "Reduce the total reluctance",
      "Increase the flux for the same MMF",
      "Leave the reluctance unchanged",
      "Increase the total reluctance"
     ],
     "answer": 3,
     "explanation": "The permeability of air is very small compared with that of iron, so even a short air gap adds a large reluctance in series with the core.<br>For the same MMF the flux decreases."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The leakage factor of a magnetic circuit is defined as",
     "options": [
      "Useful flux / total flux",
      "Total flux / useful flux",
      "Leakage flux / useful flux",
      "Useful flux / leakage flux"
     ],
     "answer": 1,
     "explanation": "Leakage factor λ = total flux produced/useful flux = (useful flux + leakage flux)/useful flux.<br>It is always greater than 1 (typically 1.1 to 1.25)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a magnetic material, a field intensity of 1000 A/m produces a flux density of 1.2 T. The relative permeability of the material is approximately",
     "options": [
      "1200",
      "477",
      "955",
      "1.2 × 10<sup>−3</sup>"
     ],
     "answer": 2,
     "explanation": "B = μ<sub>0</sub>μ<sub>r</sub>H, so μ<sub>r</sub> = B/(μ<sub>0</sub>H).<br>μ<sub>r</sub> = 1.2/(4π × 10<sup>−7</sup> × 1000) = 1.2/(1.2566 × 10<sup>−3</sup>) ≈ 955."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The energy stored per unit volume in a magnetic field of flux density B in a medium of permeability μ is",
     "options": [
      "B<sup>2</sup>/(2μ)",
      "B<sup>2</sup>/μ",
      "½μB<sup>2</sup>",
      "BH"
     ],
     "answer": 0,
     "explanation": "Energy density = ½BH = ½μH<sup>2</sup> = B<sup>2</sup>/(2μ) J/m<sup>3</sup>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "According to Faraday's law of electromagnetic induction, the EMF induced in a coil is proportional to",
     "options": [
      "The flux linking the coil",
      "The resistance of the coil",
      "The square of the flux linking the coil",
      "The rate of change of flux linkage"
     ],
     "answer": 3,
     "explanation": "Faraday's second law: e = −N dφ/dt = −dλ/dt.<br>The induced EMF equals the rate of change of flux linkage, not the flux itself."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The flux linking a coil of 100 turns falls uniformly from 0.05 Wb to 0.01 Wb in 0.2 s. The EMF induced in the coil is",
     "options": [
      "2 V",
      "20 V",
      "25 V",
      "0.8 V"
     ],
     "answer": 1,
     "explanation": "e = N × (change in flux)/(time) = 100 × (0.05 − 0.01)/0.2 = 100 × 0.04/0.2 = 20 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The flux linking a coil of 100 turns is given by φ = (3t<sup>2</sup> + 2t) mWb, where t is in seconds. The magnitude of the EMF induced in the coil at t = 2 s is",
     "options": [
      "1.6 V",
      "0.14 V",
      "1.4 V",
      "14 V"
     ],
     "answer": 2,
     "explanation": "dφ/dt = (6t + 2) mWb/s. At t = 2 s: dφ/dt = 14 mWb/s = 14 × 10<sup>−3</sup> Wb/s.<br>|e| = N dφ/dt = 100 × 14 × 10<sup>−3</sup> = 1.4 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Lenz's law is a consequence of the law of conservation of",
     "options": [
      "Charge",
      "Momentum",
      "Flux",
      "Energy"
     ],
     "answer": 3,
     "explanation": "The induced current opposes the change that causes it, so mechanical work has to be done against this opposition. This work is converted into electrical energy, in keeping with conservation of energy.<br>The negative sign in e = −N dφ/dt represents Lenz's law."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A conductor of length 0.5 m moves at a velocity of 10 m/s at right angles to a uniform magnetic field of flux density 0.8 T. The EMF induced in the conductor is",
     "options": [
      "4 V",
      "16 V",
      "0.4 V",
      "40 V"
     ],
     "answer": 0,
     "explanation": "Dynamically induced EMF: e = Blv sin θ = 0.8 × 0.5 × 10 × sin 90° = 4 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Statically induced EMF is produced in a",
     "options": [
      "DC generator",
      "Transformer",
      "DC motor",
      "Alternator"
     ],
     "answer": 1,
     "explanation": "In a transformer both the windings and the core are stationary; the EMF is induced by the time-varying flux alone (statically induced EMF).<br>In generators, motors and alternators there is relative motion between conductors and flux (dynamically induced EMF)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "According to the Biot-Savart law, the magnetic field intensity dH produced at a distance r by a current element I dl, where θ is the angle between the element and the line joining it to the point, is",
     "options": [
      "I dl sin θ/(4πr)",
      "I dl cos θ/(4πr<sup>2</sup>)",
      "I dl sin θ/(4πr<sup>2</sup>)",
      "μ<sub>0</sub> I dl/(2πr)"
     ],
     "answer": 2,
     "explanation": "Biot-Savart law: dH = I dl sin θ/(4πr<sup>2</sup>) A/m.<br>In vector form, dH = I dl × a<sub>r</sub>/(4πr<sup>2</sup>)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A circular loop of radius 0.1 m carries a current of 5 A. The magnetic field intensity at the centre of the loop is",
     "options": [
      "50 A/m",
      "7.96 A/m",
      "2.5 A/m",
      "25 A/m"
     ],
     "answer": 3,
     "explanation": "At the centre of a circular loop, H = I/(2a).<br>H = 5/(2 × 0.1) = 25 A/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An infinitely long straight conductor carries a current of 10 A. The magnetic field intensity at a perpendicular distance of 0.5 m from it is",
     "options": [
      "3.18 A/m",
      "10 A/m",
      "6.37 A/m",
      "20 A/m"
     ],
     "answer": 0,
     "explanation": "H = I/(2πr) = 10/(2π × 0.5) = 10/π = 3.18 A/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Ampere's circuital law states that the line integral of the magnetic field intensity H around any closed path is equal to",
     "options": [
      "The flux enclosed by the path",
      "The current enclosed by the path",
      "The charge enclosed by the path",
      "Zero always"
     ],
     "answer": 1,
     "explanation": "Ampere's circuital law: ∮ H · dl = I<sub>enclosed</sub>.<br>The MMF around a closed path equals the net current passing through the surface bounded by the path."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The point form of Ampere's circuital law for steady currents is",
     "options": [
      "∇ · B = 0",
      "∇ × E = 0",
      "∇ × H = J",
      "∇ · D = ρ<sub>v</sub>"
     ],
     "answer": 2,
     "explanation": "Applying Stokes' theorem to ∮ H · dl = ∫ J · dS gives ∇ × H = J.<br>The curl of H at a point equals the conduction current density at that point."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The magnetic flux density inside a long air-cored solenoid having n turns per metre and carrying a current I is",
     "options": [
      "μ<sub>0</sub>nI",
      "μ<sub>0</sub>I/(2πn)",
      "μ<sub>0</sub>n<sup>2</sup>I",
      "nI/μ<sub>0</sub>"
     ],
     "answer": 0,
     "explanation": "By Ampere's law, H inside a long solenoid = NI/l = nI.<br>B = μ<sub>0</sub>H = μ<sub>0</sub>nI."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The equation ∇ · B = 0 signifies that",
     "options": [
      "The magnetic field is conservative",
      "The magnetic flux density is constant",
      "The current density is zero",
      "Isolated magnetic poles do not exist"
     ],
     "answer": 3,
     "explanation": "Zero divergence means the lines of B have no starting or ending points; they are closed loops.<br>Hence there are no isolated magnetic poles (monopoles): ∮ B · dS = 0."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Fleming's left-hand rule is used to find the",
     "options": [
      "Direction of induced EMF in a generator",
      "Direction of force on a current-carrying conductor in a magnetic field",
      "Polarity of a solenoid",
      "Direction of the magnetic field around a conductor"
     ],
     "answer": 1,
     "explanation": "Fleming's left-hand rule (motor rule): forefinger = field, middle finger = current, thumb = force (motion).<br>Fleming's right-hand rule gives the direction of induced EMF in a generator."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In Fleming's right-hand rule, the forefinger points in the direction of the field and the thumb in the direction of motion of the conductor. The middle finger then indicates the direction of the",
     "options": [
      "Force on the conductor",
      "Magnetic flux",
      "Induced EMF (current)",
      "Applied torque"
     ],
     "answer": 2,
     "explanation": "Fleming's right-hand rule (generator rule): forefinger = field, thumb = motion, middle finger = induced EMF or current."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A conductor of length 2 m carrying a current of 5 A is placed at right angles to a uniform magnetic field of flux density 0.4 T. The force on the conductor is",
     "options": [
      "4 N",
      "0.4 N",
      "1 N",
      "25 N"
     ],
     "answer": 0,
     "explanation": "F = BIl sin θ = 0.4 × 5 × 2 × sin 90° = 4 N."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Lorentz force on a charge q moving with velocity v in a region having electric field E and magnetic flux density B is",
     "options": [
      "F = qE",
      "F = q(v × B)",
      "F = q(E + v × B)",
      "F = q(E × B)"
     ],
     "answer": 2,
     "explanation": "Electric force = qE; magnetic force = q(v × B).<br>Total (Lorentz) force F = q(E + v × B)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The force on a charge moving parallel to the direction of a uniform magnetic field is",
     "options": [
      "qvB",
      "qvB/2",
      "Infinite",
      "Zero"
     ],
     "answer": 3,
     "explanation": "F = qvB sin θ. For motion parallel to the field θ = 0°, so F = 0.<br>The force is maximum (qvB) when the charge moves at right angles to the field."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An electron (charge 1.6 × 10<sup>−19</sup> C) moves with a velocity of 10<sup>6</sup> m/s at right angles to a magnetic field of flux density 0.5 T. The force on the electron is",
     "options": [
      "3.2 × 10<sup>−13</sup> N",
      "8 × 10<sup>−14</sup> N",
      "8 × 10<sup>−20</sup> N",
      "1.6 × 10<sup>−13</sup> N"
     ],
     "answer": 1,
     "explanation": "F = qvB sin 90° = 1.6 × 10<sup>−19</sup> × 10<sup>6</sup> × 0.5 = 0.8 × 10<sup>−13</sup> N = 8 × 10<sup>−14</sup> N."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two long parallel conductors carrying currents in the same direction",
     "options": [
      "Attract each other",
      "Repel each other",
      "Exert no force on each other",
      "Tend to rotate about each other"
     ],
     "answer": 0,
     "explanation": "Each conductor lies in the field of the other. By Fleming's left-hand rule the forces are directed towards each other, so like (same-direction) currents attract.<br>Currents in opposite directions repel."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two long parallel conductors placed 0.1 m apart in air carry currents of 100 A each. The force per metre length on each conductor is",
     "options": [
      "0.2 N/m",
      "2 N/m",
      "0.02 N/m",
      "0.002 N/m"
     ],
     "answer": 2,
     "explanation": "F/l = μ<sub>0</sub>I<sub>1</sub>I<sub>2</sub>/(2πd) = 2 × 10<sup>−7</sup> × I<sub>1</sub>I<sub>2</sub>/d.<br>F/l = 2 × 10<sup>−7</sup> × 100 × 100/0.1 = 0.02 N/m."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The work done by a steady magnetic field on a moving charged particle is",
     "options": [
      "Equal to qvB times the distance moved",
      "Zero",
      "Maximum when the velocity is perpendicular to the field",
      "Equal to the kinetic energy of the particle"
     ],
     "answer": 1,
     "explanation": "The magnetic force q(v × B) is always perpendicular to the velocity, so it has no component along the direction of motion.<br>It changes only the direction of the velocity, not the speed; work done = 0."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A coil of 500 turns carrying a current of 4 A produces a flux of 2 mWb. The self-inductance of the coil is",
     "options": [
      "1 H",
      "4 H",
      "0.025 H",
      "0.25 H"
     ],
     "answer": 3,
     "explanation": "L = Nφ/I = 500 × 2 × 10<sup>−3</sup>/4 = 1/4 = 0.25 H."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the number of turns of a coil is doubled, with the core dimensions and material unchanged, its self-inductance",
     "options": [
      "Is doubled",
      "Is halved",
      "Becomes four times",
      "Remains unchanged"
     ],
     "answer": 2,
     "explanation": "L = N<sup>2</sup>/S = μN<sup>2</sup>A/l, so L ∝ N<sup>2</sup>.<br>When N becomes 2N, L' = (2)<sup>2</sup>L = 4L."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An air-cored solenoid has 1000 turns, a length of 0.5 m and a cross-sectional area of 10 cm<sup>2</sup>. Its self-inductance is approximately",
     "options": [
      "2.51 mH",
      "25.1 mH",
      "1.26 mH",
      "0.251 H"
     ],
     "answer": 0,
     "explanation": "L = μ<sub>0</sub>N<sup>2</sup>A/l, with A = 10 cm<sup>2</sup> = 1 × 10<sup>−3</sup> m<sup>2</sup>.<br>L = 4π × 10<sup>−7</sup> × (1000)<sup>2</sup> × 1 × 10<sup>−3</sup>/0.5 = 4π × 10<sup>−4</sup>/0.5<br>L = 2.513 × 10<sup>−3</sup> H ≈ 2.51 mH."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An inductor opposes any sudden change in",
     "options": [
      "Voltage",
      "Current",
      "Both voltage and current",
      "Resistance"
     ],
     "answer": 1,
     "explanation": "v = L di/dt. A sudden change of current would need an infinite voltage, so the current through an inductor cannot change instantaneously.<br>(A capacitor opposes a sudden change in voltage.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two coils of 200 turns and 400 turns are wound on a common magnetic core of reluctance 4 × 10<sup>5</sup> AT/Wb. Assuming that all the flux of one coil links the other, the mutual inductance between the coils is",
     "options": [
      "0.1 H",
      "0.4 H",
      "2 H",
      "0.2 H"
     ],
     "answer": 3,
     "explanation": "M = N<sub>1</sub>N<sub>2</sub>/S = 200 × 400/(4 × 10<sup>5</sup>) = 80000/400000 = 0.2 H.<br>(L<sub>1</sub> = N<sub>1</sub><sup>2</sup>/S = 0.1 H and L<sub>2</sub> = N<sub>2</sub><sup>2</sup>/S = 0.4 H; M = √(L<sub>1</sub>L<sub>2</sub>) = 0.2 H, since k = 1.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two coils have self-inductances of 0.4 H and 0.9 H and a coefficient of coupling of 0.5. The mutual inductance between them is",
     "options": [
      "0.6 H",
      "0.18 H",
      "0.3 H",
      "0.65 H"
     ],
     "answer": 2,
     "explanation": "M = k√(L<sub>1</sub>L<sub>2</sub>) = 0.5 × √(0.4 × 0.9) = 0.5 × √0.36 = 0.5 × 0.6 = 0.3 H."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two coils have self-inductances of 2 H and 8 H and a mutual inductance of 3 H. The coefficient of coupling is",
     "options": [
      "0.75",
      "0.1875",
      "0.3",
      "1.33"
     ],
     "answer": 0,
     "explanation": "k = M/√(L<sub>1</sub>L<sub>2</sub>) = 3/√(2 × 8) = 3/4 = 0.75."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Assertion (A) : The coefficient of coupling between two coils cannot exceed unity.<br>Reason (R) : The flux of one coil that links the other coil cannot be more than the total flux produced by the first coil.",
     "options": [
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"
     ],
     "answer": 0,
     "explanation": "k = M/√(L<sub>1</sub>L<sub>2</sub>) is the fraction of the flux produced by one coil that links the other.<br>This fraction is at most 1 (all the flux links, perfect coupling), so k ≤ 1 and M ≤ √(L<sub>1</sub>L<sub>2</sub>).<br>Both statements are true and (R) explains (A)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two coils of self-inductances 3 H and 5 H, with a mutual inductance of 1 H, are connected in series aiding. The equivalent inductance is",
     "options": [
      "8 H",
      "10 H",
      "6 H",
      "9 H"
     ],
     "answer": 1,
     "explanation": "Series aiding: L<sub>eq</sub> = L<sub>1</sub> + L<sub>2</sub> + 2M = 3 + 5 + 2(1) = 10 H.<br>(Series opposing: L<sub>1</sub> + L<sub>2</sub> − 2M = 6 H.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The equivalent inductance of two coils is 1.0 H when connected in series aiding and 0.6 H when connected in series opposing. The mutual inductance between the coils is",
     "options": [
      "0.4 H",
      "0.2 H",
      "0.1 H",
      "0.8 H"
     ],
     "answer": 2,
     "explanation": "L<sub>aiding</sub> = L<sub>1</sub> + L<sub>2</sub> + 2M and L<sub>opposing</sub> = L<sub>1</sub> + L<sub>2</sub> − 2M.<br>Subtracting: L<sub>aiding</sub> − L<sub>opposing</sub> = 4M.<br>M = (1.0 − 0.6)/4 = 0.1 H."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The mutual inductance between two coils is 0.2 H. If the current in the first coil changes at the rate of 50 A/s, the EMF induced in the second coil is",
     "options": [
      "250 V",
      "100 V",
      "4 mV",
      "10 V"
     ],
     "answer": 3,
     "explanation": "e<sub>2</sub> = M di<sub>1</sub>/dt = 0.2 × 50 = 10 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "According to the dot convention for coupled coils, a current entering the dotted terminal of one coil induces a voltage in the other coil that is",
     "options": [
      "Positive at the dotted terminal of the second coil",
      "Positive at the undotted terminal of the second coil",
      "Zero",
      "Independent of the dot positions"
     ],
     "answer": 0,
     "explanation": "Dot rule: when the current enters the dotted terminal of one coil, the mutually induced voltage in the other coil has its positive polarity at the dotted terminal of that coil.<br>If the current leaves the dotted terminal, the polarity is positive at the undotted terminal."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two coupled coils of self-inductances L<sub>1</sub> and L<sub>2</sub> and mutual inductance M are connected in parallel aiding. The equivalent inductance is",
     "options": [
      "(L<sub>1</sub>L<sub>2</sub> − M<sup>2</sup>)/(L<sub>1</sub> + L<sub>2</sub> + 2M)",
      "(L<sub>1</sub>L<sub>2</sub> − M<sup>2</sup>)/(L<sub>1</sub> + L<sub>2</sub> − 2M)",
      "L<sub>1</sub> + L<sub>2</sub> + 2M",
      "(L<sub>1</sub>L<sub>2</sub> + M<sup>2</sup>)/(L<sub>1</sub> + L<sub>2</sub> − 2M)"
     ],
     "answer": 1,
     "explanation": "Parallel aiding: L<sub>eq</sub> = (L<sub>1</sub>L<sub>2</sub> − M<sup>2</sup>)/(L<sub>1</sub> + L<sub>2</sub> − 2M).<br>Parallel opposing: L<sub>eq</sub> = (L<sub>1</sub>L<sub>2</sub> − M<sup>2</sup>)/(L<sub>1</sub> + L<sub>2</sub> + 2M)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two coupled coils have L<sub>1</sub> = 2 H, L<sub>2</sub> = 3 H and M = 1 H. They carry currents of 2 A and 1 A respectively, both currents entering the dotted terminals. The total energy stored in the magnetic field is",
     "options": [
      "5.5 J",
      "3.5 J",
      "7.5 J",
      "9.5 J"
     ],
     "answer": 2,
     "explanation": "With both currents entering the dotted terminals the fluxes aid, so the mutual term is positive:<br>W = ½L<sub>1</sub>I<sub>1</sub><sup>2</sup> + ½L<sub>2</sub>I<sub>2</sub><sup>2</sup> + MI<sub>1</sub>I<sub>2</sub><br>W = ½ × 2 × 2<sup>2</sup> + ½ × 3 × 1<sup>2</sup> + 1 × 2 × 1 = 4 + 1.5 + 2 = 7.5 J."
    }
   ]
  }
 ]
};
