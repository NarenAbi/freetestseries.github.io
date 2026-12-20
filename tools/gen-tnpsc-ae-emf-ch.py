# Generates the four chapter-wise tests of Electric and Magnetic Fields:
#   data/tnpsc-ae-emf-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit II — Coulomb's law, electric field intensity, electric flux density,
#   Gauss's law, divergence, field and potential of point, line, plane and spherical charges, effect of dielectric medium,
#   capacitance of simple configurations; magnetic circuits, MMF, reluctance, Faraday's and Lenz's laws, Biot–Savart's law,
#   Ampere's law, Fleming's rules, Lorentz force; self and mutual inductance, dot convention and coupled circuits.
# New questions in the exam's style (short theory + easy calculator-free numericals + figure questions),
# no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-emf-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))


# ============================================================ Chapter 1
chapter(1, "Coulomb's Law, Electric Field, Gauss's Law & Potential",
        "Coulomb's law, electric field intensity, electric flux density, Gauss's law, divergence and the field and potential of point, line, plane and spherical charge distributions")

Q("Three point charges lie on a straight line in air as shown. The net force on the +1 μC charge in the middle is",
  "zero", "18 mN towards the +8 μC charge", "18 mN towards the +2 μC charge", "36 mN towards the +8 μC charge",
  "Force from +2 μC (1 m away): 9 × 10^{9} × 2 × 10^{−6} × 1 × 10^{−6} / 1^{2} = 18 mN, pushing right.\n"
  "Force from +8 μC (2 m away): 9 × 10^{9} × 8 × 10^{−12} / 2^{2} = 18 mN, pushing left.\n"
  "They are equal and opposite, so the net force is ==zero==.\n"
  "• F = 9 × 10^{9} Q_{1}Q_{2}/r^{2} (in air)\n• Like charges repel; forces add as vectors", fig="f1_line")

Q("For the closed surface S shown, the total electric flux leaving the surface is",
  "5 nC", "10 nC", "9 nC", "0",
  "By Gauss's law, flux = charge enclosed. Only the charges inside S count.\n"
  "Ψ = 7 − 2 = ==5 nC==. The +5 nC charge outside adds nothing to the net flux.\n"
  "• Ψ = Q_{enclosed} (in coulombs)\n• Outside charges change E on S but not the total flux", fig="f1_gauss")

Q("Charges +q, +q, −q and −q are placed at the corners of a square as shown. At the centre O,",
  "the potential is zero but the electric field is not zero", "both the potential and the field are zero",
  "the field is zero but the potential is not zero", "both the potential and the field are non-zero",
  "Potential is a scalar: V = k(q + q − q − q)/r = ==0==.\n"
  "Field is a vector: the two +q charges push O downwards and the two −q charges pull it downwards too, so ==E ≠ 0== (pointing from the + side to the − side).\n"
  "• Potentials add as numbers; fields add as vectors\n• V = 0 at a point does not mean E = 0", fig="f1_square")

Q("Two infinite parallel sheets carry the same surface charge density +ρ_{s}, as shown. The electric field in the region II between them is",
  "zero", "ρ_{s}/ε_{0}", "ρ_{s}/(2ε_{0})", "2ρ_{s}/ε_{0}",
  "Each sheet gives ρ_{s}/(2ε_{0}) directed away from it. Between the sheets the two fields point in opposite directions and cancel: E = ==0==.\n"
  "Outside (regions I and III) they add: E = ρ_{s}/ε_{0}.\n"
  "• One sheet: ρ_{s}/(2ε_{0}), independent of distance\n• Equal and opposite sheets: ρ_{s}/ε_{0} between, zero outside", fig="f1_sheets")

Q("In Coulomb's law F = kQ_{1}Q_{2}/r^{2} for charges in free space, the constant k = 1/(4πε_{0}) is approximately",
  "9 × 10^{9} N·m^{2}/C^{2}", "8.85 × 10^{−12} N·m^{2}/C^{2}", "4π × 10^{−7} N·m^{2}/C^{2}", "1.6 × 10^{−19} N·m^{2}/C^{2}",
  "With ε_{0} = 8.85 × 10^{−12} F/m, 1/(4πε_{0}) ≈ ==9 × 10^{9} N·m^{2}/C^{2}==.\n"
  "• ε_{0} = 8.85 × 10^{−12} F/m (permittivity)\n• μ_{0} = 4π × 10^{−7} H/m (permeability)")

Q("A charge of 2 μC is placed in a uniform electric field of 500 V/m. The force on it is",
  "1 mN", "250 N", "1 N", "0.25 mN",
  "F = QE = 2 × 10^{−6} × 500 = 10^{−3} N = ==1 mN==, along the field (the charge is positive).\n"
  "• F = QE\n• A negative charge feels a force opposite to E")

Q("Two point charges of 1 μC and 4 μC are placed 3 m apart in air. The force between them is",
  "4 mN", "12 mN", "1.33 mN", "36 mN",
  "F = 9 × 10^{9} × (1 × 10^{−6})(4 × 10^{−6}) / 3^{2} = 9 × 10^{9} × 4 × 10^{−12} / 9 = 4 × 10^{−3} N = ==4 mN== (repulsive).\n"
  "• Keep 9 × 10^{9} and the 9 in r^{2} together — they cancel\n• Like charges repel")

Q("Charges of +4 μC and −1 μC are placed 1 m apart. The point on the line through them where the electric field is zero lies",
  "1 m beyond the −1 μC charge, on the side away from the +4 μC charge", "midway between the two charges",
  "0.5 m from the −1 μC charge, between the charges", "1 m beyond the +4 μC charge",
  "For unlike charges, E can be zero only outside the pair, on the side of the smaller charge.\n"
  "Let the point be d beyond the −1 μC charge: 4/(1 + d)^{2} = 1/d^{2} → 2d = 1 + d → d = 1 m.\n"
  "Answer: ==1 m beyond the −1 μC charge==.\n"
  "• Like charges → null point between them, nearer the smaller charge\n• Unlike charges → null point outside, beyond the smaller charge")

Q("A point charge of 8π μC is placed in a medium of relative permittivity 3. The electric flux density at a distance of 2 m is",
  "0.5 μC/m^{2}", "1.5 μC/m^{2}", "0.167 μC/m^{2}", "2 μC/m^{2}",
  "D = Q/(4πr^{2}) = 8π × 10^{−6} / (4π × 4) = ==0.5 μC/m^{2}==.\n"
  "D does not depend on the medium, so ε_{r} = 3 does not matter.\n"
  "• D = Q/(4πr^{2}) — independent of ε\n• E = D/ε does depend on the medium")

Q("A charge of 3 μC is placed inside a medium of relative permittivity 4. The total electric flux coming out of the charge is",
  "3 μC", "12 μC", "0.75 μC", "3 μC × ε_{0}",
  "In SI units, electric flux Ψ equals the charge: ==Ψ = Q = 3 μC==, whatever the medium.\n"
  "• Electric flux is measured in coulombs\n• Number of flux lines does not depend on ε")

Q("To find the electric field of an infinitely long uniform line charge using Gauss's law, the most suitable Gaussian surface is a",
  "cylinder coaxial with the line charge", "sphere centred on the line", "cube enclosing part of the line", "flat plane through the line",
  "On a ==coaxial cylinder==, D is radial, has the same value everywhere on the curved surface and is parallel to the end faces (no flux through them).\n"
  "• Point charge → sphere\n• Line charge → coaxial cylinder\n• Infinite sheet → pill box (short cylinder through the sheet)")

Q("A point charge Q is placed at the centre of a cube. The electric flux passing through any ONE face of the cube is",
  "Q/6", "Q", "Q/4", "Q/8",
  "The total flux Q leaves equally through the six identical faces, so each face carries ==Q/6==.\n"
  "• By symmetry, flux divides equally among identical faces\n• Total flux through the closed cube = Q")

Q("The divergence of a vector field D at a point is",
  "the net outward flux per unit volume as the volume shrinks to the point", "the circulation per unit area around the point",
  "the rate of change of D along a line", "the magnitude of D at the point",
  "Divergence = ==outward flux per unit volume== of a very small volume around the point. Positive divergence → a source; negative → a sink.\n"
  "• ∇ · D = ρ_{v} (Gauss's law in point form)\n• Curl measures circulation per unit area")

Q("The electric flux density in a region is D = 4xy a_{x} + 2x^{2} a_{y} C/m^{2}. The volume charge density at the point (1, 2, 0) is",
  "8 C/m^{3}", "4 C/m^{3}", "12 C/m^{3}", "2 C/m^{3}",
  "ρ_{v} = ∇ · D = ∂(4xy)/∂x + ∂(2x^{2})/∂y = 4y + 0.\n"
  "At y = 2: ρ_{v} = ==8 C/m^{3}==.\n"
  "• ∇ · D = ∂D_{x}/∂x + ∂D_{y}/∂y + ∂D_{z}/∂z\n• Differentiate each component only with respect to its own variable")

Q("A thin circular ring carries a uniformly distributed charge. The electric field at the centre of the ring is",
  "zero", "maximum", "Q/(4πε_{0}r^{2})", "Q/(2πε_{0}r)",
  "Each small charge on the ring has an equal charge diametrically opposite, so their fields at the centre cancel: E = ==0==.\n"
  "The potential at the centre is not zero: V = Q/(4πε_{0}r).\n"
  "• Symmetry → field cancels at the centre\n• On the axis, E is maximum at some distance from the centre")

Q("The electric field due to an infinite line charge is 90 V/m at a perpendicular distance of 1 m. At a distance of 3 m it is",
  "30 V/m", "10 V/m", "270 V/m", "45 V/m",
  "For a line charge E = ρ_{L}/(2πε_{0}r), so E ∝ 1/r.\n"
  "E at 3 m = 90 × 1/3 = ==30 V/m==.\n"
  "• Point charge: E ∝ 1/r^{2}\n• Line charge: E ∝ 1/r\n• Sheet: E independent of r")

Q("Two point charges of 1 μC and 2 μC are 0.9 m apart in air. The potential energy of this system is",
  "20 mJ", "2 mJ", "18 mJ", "40 mJ",
  "W = kQ_{1}Q_{2}/r = 9 × 10^{9} × 2 × 10^{−12} / 0.9 = 18 × 10^{−3}/0.9 = ==20 mJ==.\n"
  "This is the work needed to bring the charges together from infinity.\n"
  "• Potential energy W = kQ_{1}Q_{2}/r (varies as 1/r)\n• Force varies as 1/r^{2}")

Q("A charge of 2 μC is moved 0.5 m directly against a uniform electric field of 100 V/m. The work done by the external agent is",
  "100 μJ", "400 μJ", "50 μJ", "1 mJ",
  "Potential difference over the path = E × d = 100 × 0.5 = 50 V.\n"
  "W = QV = 2 × 10^{−6} × 50 = 10^{−4} J = ==100 μJ==.\n"
  "• Moving a positive charge against E needs positive work\n• W = Q × (V_{final} − V_{initial})")

Q("A uniform field E = 20 a_{x} V/m exists in a region. Taking V = 0 at x = 0, the potential at x = 3 m is",
  "−60 V", "60 V", "6.67 V", "−6.67 V",
  "V = −∫E · dl = −20 × 3 = ==−60 V==. Potential falls in the direction of the field.\n"
  "• E = −∇V → field points from high to low potential\n• Uniform field: V changes linearly with distance")

Q("At a large distance r from an electric dipole, the electric field intensity varies as",
  "1/r^{3}", "1/r^{2}", "1/r", "r",
  "Dipole potential ∝ 1/r^{2}; the field is the derivative of the potential, so it varies as ==1/r^{3}==.\n"
  "• Point charge: V ∝ 1/r, E ∝ 1/r^{2}\n• Dipole: V ∝ 1/r^{2}, E ∝ 1/r^{3}")

Q("An electron is accelerated from rest through a potential difference of 100 V. The kinetic energy it gains is",
  "1.6 × 10^{−17} J (100 eV)", "1.6 × 10^{−19} J", "100 J", "1.6 × 10^{−21} J",
  "Energy = qV = 1.6 × 10^{−19} × 100 = ==1.6 × 10^{−17} J==, i.e. 100 electron-volts.\n"
  "• 1 eV = 1.6 × 10^{−19} J\n• Energy gained = charge × potential difference")

Q("A uniform volume charge density of 2 C/m^{3} fills a cube of side 0.5 m. The total charge in the cube is",
  "0.25 C", "1 C", "0.5 C", "4 C",
  "Volume = 0.5^{3} = 0.125 m^{3}. Q = ρ_{v} × volume = 2 × 0.125 = ==0.25 C==.\n"
  "• Q = ∫ρ_{v} dv (= ρ_{v} × volume when uniform)\n• Line: Q = ρ_{L} × length; surface: Q = ρ_{s} × area")

Q("When a point charge is placed in a medium of relative permittivity ε_{r} instead of air, at the same distance",
  "E is reduced ε_{r} times but D remains the same", "both E and D are reduced ε_{r} times",
  "D is reduced ε_{r} times but E remains the same", "both E and D are increased ε_{r} times",
  "D = Q/(4πr^{2}) depends only on the charge. E = D/(ε_{0}ε_{r}), so ==E falls ε_{r} times while D stays the same==.\n"
  "• Dielectric medium weakens E (and the force)\n• D is fixed by free charge alone")

Q("Charges of +1 nC and −1 nC are 2 m apart in air. The electric field at the midpoint between them is",
  "18 V/m, directed towards the −1 nC charge", "zero", "9 V/m, directed towards the +1 nC charge", "4.5 V/m, directed towards the −1 nC charge",
  "Each charge is 1 m away: field from each = 9 × 10^{9} × 10^{−9}/1^{2} = 9 V/m.\n"
  "Both fields point towards the negative charge, so they add: E = ==18 V/m towards −1 nC==.\n"
  "• Unlike charges → fields add at the midpoint\n• Like charges → fields cancel at the midpoint")

Q("Charges of +2 nC and −2 nC are separated by 5 mm. The electric dipole moment is",
  "10 pC·m (10^{−11} C·m)", "10 nC·m", "0.4 nC·m", "2.5 pC·m",
  "p = Qd = 2 × 10^{−9} × 5 × 10^{−3} = 10^{−11} C·m = ==10 pC·m==, directed from −Q to +Q.\n"
  "• Dipole moment p = Q × d\n• Direction: from the negative to the positive charge")

Q("The principle that the total electric field of several charges is the vector sum of the fields due to each charge acting alone is the",
  "principle of superposition", "principle of duality", "reciprocity theorem", "principle of conservation of charge",
  "Because the field equations are linear, fields from separate charges simply add as vectors: the ==principle of superposition==.\n"
  "• Fields add as vectors, potentials add as scalars\n• Valid in linear media")

Q("Gauss's law is most useful for finding the electric field when the charge distribution",
  "has a high degree of symmetry (spherical, cylindrical or planar)", "is completely irregular",
  "consists of moving charges only", "is inside a conductor",
  "Gauss's law gives E easily only when D is constant on a suitable closed surface, which needs ==symmetry==.\n"
  "• Sphere, infinite line, infinite sheet → easy with Gauss's law\n• Irregular shapes → use Coulomb's law and superposition")

Q("The SI unit of electric flux is the",
  "coulomb", "volt per metre", "weber", "coulomb per square metre",
  "In SI units electric flux Ψ equals the charge it comes from, so it is measured in ==coulombs==.\n"
  "Flux density D is in C/m^{2}; field E in V/m.\n"
  "• Ψ → C; D → C/m^{2}; E → V/m (= N/C)\n• Magnetic flux → weber")

Q("The electric field at a point 3 m from a point charge in air is 40 V/m. The potential at that point (zero at infinity) is",
  "120 V", "13.3 V", "360 V", "40 V",
  "For a point charge, E = kQ/r^{2} and V = kQ/r, so V = E × r.\n"
  "V = 40 × 3 = ==120 V==.\n"
  "• Point charge: V = E·r\n• V ∝ 1/r, E ∝ 1/r^{2}")

Q("The electric field due to an infinite plane sheet of uniform charge is 200 V/m at a distance of 1 m from the sheet. At a distance of 5 m it is",
  "200 V/m", "40 V/m", "8 V/m", "1000 V/m",
  "E = ρ_{s}/(2ε_{0}) does not contain the distance, so it stays ==200 V/m==.\n"
  "Field lines of an infinite sheet are parallel and do not spread out.\n"
  "• Infinite sheet → uniform field on each side\n• Real (finite) sheets behave this way only close to the sheet")


# ============================================================ Chapter 2
chapter(2, "Conductors, Dielectrics, Boundary Conditions & Capacitance",
        "conductors in electrostatic fields, the effect of a dielectric medium, polarisation, boundary conditions, energy in the electric field and the capacitance of simple configurations")

Q("A parallel-plate capacitor has a capacitance of 9 pF with air between its plates, 3 mm apart. A dielectric slab 2 mm thick with ε_{r} = 2 is now placed between the plates as shown. The new capacitance is",
  "13.5 pF", "18 pF", "27 pF", "12 pF",
  "C = ε_{0}A / (d − t + t/ε_{r}). Effective gap = 3 − 2 + 2/2 = 2 mm (instead of 3 mm).\n"
  "C = 9 pF × 3/2 = ==13.5 pF==.\n"
  "• A slab of thickness t acts like an air gap of t/ε_{r}\n• Layers in series → add the 'air-equivalent' thicknesses", fig="f2_slab")

Q("An air capacitor has a capacitance of 4 pF. Two dielectrics, ε_{r} = 2 and ε_{r} = 4, are placed side by side, each filling half the plate area, as shown. The new capacitance is",
  "12 pF", "24 pF", "10.7 pF", "6 pF",
  "Side-by-side dielectrics act like two capacitors in parallel, each with half the area.\n"
  "C = (C_{0}/2)(2) + (C_{0}/2)(4) = 4 + 8 = ==12 pF==.\n"
  "• Side by side → parallel: C = C_{0}(ε_{r1} + ε_{r2})/2\n• One above the other → series", fig="f2_side")

Q("A spherical capacitor is made of two concentric spheres with a = 10 cm and b = 20 cm and air between them, as shown. Its capacitance is about (1/(4πε_{0}) = 9 × 10^{9})",
  "22.2 pF", "11.1 pF", "44.4 pF", "5.6 pF",
  "C = 4πε_{0} ab/(b − a) = (1/9 × 10^{9}) × (0.1 × 0.2)/0.1 = 0.2/(9 × 10^{9}) F ≈ ==22.2 pF==.\n"
  "• Spherical capacitor: C = 4πε ab/(b − a)\n• b → ∞ gives an isolated sphere: C = 4πεa", fig="f2_sphere")

Q("The equipotential lines of a uniform field are shown. The electric field at P is",
  "1000 V/m, directed from the 30 V line towards the 10 V line", "1000 V/m, directed from the 10 V line towards the 30 V line",
  "10 V/m, directed towards the 30 V line", "2000 V/m, along the equipotential lines",
  "E = ΔV/Δd = (30 − 20) V / 0.01 m = ==1000 V/m==.\n"
  "E points from higher to lower potential, i.e. towards the 10 V line, and is perpendicular to the equipotentials.\n"
  "• E = −∇V → E ⟂ equipotentials\n• E points 'downhill' in potential", fig="f2_equip")

Q("Polarisation P in a dielectric is defined as",
  "the electric dipole moment per unit volume", "the charge per unit area on the plates",
  "the ratio D/E", "the magnetic dipole moment per unit volume",
  "P = ==dipole moment per unit volume== (C/m^{2}). It measures how strongly the dielectric's charges have been displaced by the field.\n"
  "• P = ε_{0}χ_{e}E = ε_{0}(ε_{r} − 1)E\n• Magnetisation M = magnetic dipole moment per unit volume")

Q("In a dielectric with ε_{r} = 3, the electric field is E. The polarisation P equals",
  "2ε_{0}E", "3ε_{0}E", "ε_{0}E", "4ε_{0}E",
  "P = ε_{0}(ε_{r} − 1)E = ε_{0}(3 − 1)E = ==2ε_{0}E==.\n"
  "Check: D = ε_{0}E + P = 3ε_{0}E = ε_{0}ε_{r}E ✓\n"
  "• D = ε_{0}E + P\n• χ_{e} = ε_{r} − 1")

Q("Molecules of a non-polar dielectric such as hydrogen or nitrogen",
  "have no permanent dipole moment; dipoles are induced only when a field is applied", "have a permanent dipole moment even without a field",
  "conduct electricity in an electric field", "cannot be polarised at all",
  "In non-polar molecules the centres of positive and negative charge coincide, so ==there is no permanent dipole==. An applied field shifts them apart and induces dipoles.\n"
  "• Non-polar: H_{2}, N_{2}, O_{2}, CO_{2}\n• Polar: H_{2}O, HCl (permanent dipoles)")

Q("Excess charge placed on an isolated conductor in electrostatic equilibrium",
  "resides entirely on its outer surface", "spreads uniformly through its volume",
  "collects at its centre", "leaks away immediately",
  "Inside a conductor E = 0, so by Gauss's law there is no charge inside. All excess charge ==sits on the outer surface==, densest at sharp points.\n"
  "• E = 0 inside; the conductor is an equipotential\n• Charge density is highest at sharp points (corona, lightning conductors)")

Q("The surface charge density on a conductor in air is 8.85 nC/m^{2}. The electric field just outside the surface is",
  "1000 V/m, normal to the surface", "500 V/m, normal to the surface", "1000 V/m, tangential to the surface", "zero",
  "Just outside a conductor E = ρ_{s}/ε_{0} = 8.85 × 10^{−9} / 8.85 × 10^{−12} = ==1000 V/m==, normal to the surface.\n"
  "• Conductor surface: E_{n} = ρ_{s}/ε_{0}, E_{t} = 0\n• Compare: an isolated sheet gives ρ_{s}/(2ε_{0})")

Q("At a boundary between two dielectrics carrying a free surface charge density ρ_{s}, the normal components of D satisfy",
  "D_{n1} − D_{n2} = ρ_{s}", "D_{n1} = D_{n2}", "D_{n1} + D_{n2} = ρ_{s}", "D_{n1}/D_{n2} = ε_{1}/ε_{2}",
  "Applying Gauss's law to a thin pill box across the boundary: ==D_{n1} − D_{n2} = ρ_{s}==.\n"
  "With no free surface charge, D_{n} is continuous.\n"
  "• Normal D jumps by ρ_{s}\n• Tangential E is always continuous")

Q("Medium 1 has ε_{r1} = 2 and medium 2 has ε_{r2} = 6, with no surface charge at the boundary. If the normal component of E in medium 1 is 30 V/m, the normal component of E in medium 2 is",
  "10 V/m", "90 V/m", "30 V/m", "15 V/m",
  "D_{n} is continuous: ε_{1}E_{n1} = ε_{2}E_{n2} → E_{n2} = (2/6) × 30 = ==10 V/m==.\n"
  "• ε_{1}E_{n1} = ε_{2}E_{n2}\n• E_{t1} = E_{t2}")

Q("Treating the earth as an isolated conducting sphere of radius 6400 km, its capacitance is about (1/(4πε_{0}) = 9 × 10^{9})",
  "711 μF", "711 pF", "7.1 F", "71 nF",
  "C = 4πε_{0}R = R/(9 × 10^{9}) = 6.4 × 10^{6}/(9 × 10^{9}) ≈ 0.711 × 10^{−3} F = ==711 μF==.\n"
  "Even the whole earth has less than 1 mF — the farad is a very large unit.\n"
  "• Isolated sphere: C = 4πε_{0}R\n• C ∝ radius")

Q("A coaxial cable has b/a = e (e = 2.718) and a dielectric of ε_{r} = 4. Its capacitance per metre length is",
  "8πε_{0} F/m", "2πε_{0} F/m", "4πε_{0} F/m", "πε_{0}/2 F/m",
  "C = 2πε/ln(b/a) = 2π(4ε_{0})/ln e = ==8πε_{0} F/m== (since ln e = 1).\n"
  "• Coaxial: C = 2πε/ln(b/a) per metre\n• Larger b/a → smaller capacitance")

Q("A 5 μF capacitor holds a charge of 100 μC. The energy stored in it is",
  "1 mJ", "0.5 mJ", "2 mJ", "10 mJ",
  "W = Q^{2}/(2C) = (100 × 10^{−6})^{2} / (2 × 5 × 10^{−6}) = 10^{−8}/10^{−5} = 10^{−3} J = ==1 mJ==.\n"
  "(V = Q/C = 20 V; ½CV^{2} = ½ × 5 μ × 400 = 1 mJ ✓)\n"
  "• W = ½CV^{2} = ½QV = Q^{2}/(2C)")

Q("A parallel-plate capacitor is charged and then disconnected from the supply. A dielectric of ε_{r} = 4 is now inserted to fill the gap. The stored energy",
  "falls to one-fourth", "becomes four times", "stays the same", "falls to one-half",
  "Disconnected → Q stays constant. C becomes 4 times, so W = Q^{2}/(2C) ==falls to one-fourth==. The voltage also falls to one-fourth.\n"
  "The 'missing' energy is used in pulling the dielectric into the gap.\n"
  "• Isolated capacitor → Q constant → use Q^{2}/2C\n• Connected to supply → V constant → use ½CV^{2}")

Q("A parallel-plate capacitor stays connected to a battery while the distance between its plates is doubled. Then",
  "the capacitance and the charge both become half, the voltage stays the same", "the voltage doubles and the charge stays the same",
  "the capacitance doubles and the charge doubles", "the charge and voltage both stay the same",
  "Connected → V fixed by the battery. C = εA/d halves, so Q = CV ==halves as well==; the field E = V/d also halves.\n"
  "• Battery connected → V constant\n• Battery removed → Q constant")

Q("A uniform electric field of 10^{6} V/m exists in air. The energy stored per cubic metre of the field is about",
  "4.43 J/m^{3}", "8.85 J/m^{3}", "0.443 J/m^{3}", "4.43 × 10^{6} J/m^{3}",
  "w = ½ε_{0}E^{2} = ½ × 8.85 × 10^{−12} × 10^{12} = ==4.43 J/m^{3}==.\n"
  "• Energy density w = ½εE^{2} = ½DE = D^{2}/(2ε)\n• Total energy = w × volume (for a uniform field)")

Q("A point charge Q is placed at a height h above a large grounded conducting plane. By the method of images, the plane can be replaced by",
  "a charge −Q at a depth h below the plane", "a charge +Q at a depth h below the plane",
  "a charge −Q/2 on the plane", "a charge −Q at a depth 2h below the plane",
  "The grounded plane must stay at zero potential. ==A charge −Q at an equal distance h below== the plane gives V = 0 on the plane, so it reproduces the field above it.\n"
  "• Image = equal and opposite charge at the mirror position\n• Valid only for the region above the plane")

Q("A multi-plate capacitor has 5 parallel plates, alternate plates being connected together. If the capacitance between one pair of facing plates is C, the total capacitance is",
  "4C", "5C", "2.5C", "C/4",
  "n plates form (n − 1) capacitors in parallel. 5 plates → 4 gaps → ==4C==.\n"
  "• C_{total} = (n − 1)εA/d\n• Used in variable (gang) capacitors")

Q("The capacitance of a parallel-plate capacitor does NOT depend on",
  "the voltage applied or the charge on its plates", "the area of the plates",
  "the distance between the plates", "the dielectric between the plates",
  "C = εA/d depends only on geometry and the dielectric. It is ==independent of the voltage and the charge== (for a linear dielectric).\n"
  "• C = Q/V, but C is fixed by A, d and ε\n• Doubling V doubles Q; C stays the same")

Q("Laplace's equation ∇^{2}V = 0 is satisfied by the potential",
  "in a charge-free region", "only inside conductors carrying current",
  "only where the charge density is maximum", "only at the surface of a conductor",
  "From ∇ · D = ρ_{v} and E = −∇V: ∇^{2}V = −ρ_{v}/ε (Poisson's equation). In a ==charge-free region== ρ_{v} = 0, giving Laplace's equation.\n"
  "• Poisson: ∇^{2}V = −ρ_{v}/ε\n• Laplace: ∇^{2}V = 0 (used between electrodes)")

Q("A potential difference of 200 V is applied between two parallel plates 2 mm apart. The electric field between them is",
  "10^{5} V/m (1 kV/cm)", "100 V/m", "400 V/m", "10^{4} V/m",
  "E = V/d = 200/(2 × 10^{−3}) = ==10^{5} V/m== = 1 kV/cm, uniform between the plates.\n"
  "• Parallel plates: E = V/d\n• Compare with the dielectric strength to check for breakdown")

Q("A parallel-plate air capacitor has a plate area of 1 m^{2} and a gap of 8.85 mm. Its capacitance is",
  "1 nF", "1 pF", "1 μF", "10 nF",
  "C = ε_{0}A/d = 8.85 × 10^{−12} × 1 / 8.85 × 10^{−3} = 10^{−9} F = ==1 nF==.\n"
  "• C = ε_{0}ε_{r}A/d\n• Choosing d in multiples of 8.85 makes ε_{0} cancel neatly")

Q("The SI unit of permittivity is",
  "farad per metre (F/m)", "henry per metre (H/m)", "coulomb per metre (C/m)", "volt per metre (V/m)",
  "From C = εA/d → ε = Cd/A, so ε is in ==F/m==.\n"
  "• Permittivity → F/m\n• Permeability → H/m")

Q("Inside a hollow, closed conducting box (a Faraday cage) with no charge inside the cavity, the electric field due to external charges is",
  "zero", "equal to the external field", "doubled", "uniform and non-zero",
  "Charges on the conductor rearrange so that the field inside the cavity is ==zero==. This is electrostatic shielding.\n"
  "• Faraday cage → protects equipment from external fields\n• The conductor surface remains an equipotential")

Q("Two dielectrics meet at a charge-free boundary. Which statement is correct?",
  "Tangential E and normal D are continuous", "Normal E and tangential D are continuous",
  "Both E and D are fully continuous", "Neither E nor D has a continuous component",
  "At a charge-free dielectric boundary, ==E_{t1} = E_{t2} and D_{n1} = D_{n2}==. So E_{n} and D_{t} change in the ratio of the permittivities.\n"
  "• D_{t1}/D_{t2} = ε_{1}/ε_{2}\n• E_{n1}/E_{n2} = ε_{2}/ε_{1}")

Q("A capacitor uses a dielectric of relative permittivity 5 and stores 2 mJ at a certain voltage. With air in place of the dielectric, at the same voltage, it would store",
  "0.4 mJ", "10 mJ", "2 mJ", "50 mJ",
  "W = ½CV^{2} with V fixed, so W ∝ C ∝ ε_{r}.\n"
  "With air: W = 2/5 = ==0.4 mJ==.\n"
  "• At constant V: W ∝ C\n• At constant Q: W ∝ 1/C")

Q("A good dielectric (insulator) is characterised by",
  "very low conductivity and relative permittivity ε_{r} ≥ 1", "very high conductivity and ε_{r} = 1",
  "very high conductivity and ε_{r} < 1", "zero permittivity",
  "A dielectric has ==σ ≪ 1 (almost no free charges) and ε_{r} ≥ 1==. It stores electric energy instead of conducting current.\n"
  "• Conductor: σ very large, E = 0 inside\n• Dielectric: σ ≈ 0, can be polarised")

Q("The total charge of a parallel-plate capacitor connected to a 50 V supply is 200 μC. If the supply is raised to 100 V, the capacitance becomes",
  "4 μF (unchanged)", "8 μF", "2 μF", "16 μF",
  "C = Q/V = 200 μC/50 V = 4 μF. C depends only on geometry and the dielectric, so it ==stays 4 μF==; only the charge doubles to 400 μC.\n"
  "• C = Q/V is a constant for a given capacitor\n• Q ∝ V")

Q("Two capacitors of 3 μF and 6 μF are connected in series across a 90 V supply. The voltage across the 3 μF capacitor is",
  "60 V", "30 V", "45 V", "90 V",
  "In series both carry the same charge: C_{eq} = 3 × 6/9 = 2 μF, Q = 2 μ × 90 = 180 μC.\n"
  "V_{3μF} = 180/3 = ==60 V== (and 30 V across 6 μF).\n"
  "• Series capacitors: same Q, V ∝ 1/C\n• The smaller capacitor takes the larger voltage")


# ============================================================ Chapter 3
chapter(3, "Magnetic Fields, Forces, Faraday's Law & Magnetic Circuits",
        "Biot–Savart's law, Ampere's law, Lorentz force, Fleming's rules, Faraday's and Lenz's laws, MMF, reluctance and magnetic circuits")

Q("Two long parallel wires 20 cm apart carry 5 A each in opposite directions, as shown. The magnetic field intensity H at the point P midway between them is",
  "50/π A/m (about 15.9 A/m)", "zero", "25/π A/m (about 8 A/m)", "100/π A/m (about 31.8 A/m)",
  "Each wire: H = I/(2πr) = 5/(2π × 0.1) = 25/π A/m.\n"
  "With opposite currents, the two fields at the midpoint point the same way, so they add: H = ==50/π ≈ 15.9 A/m==.\n"
  "• Long wire: H = I/(2πr)\n• Same-direction currents → fields cancel at the midpoint; opposite → they add", fig="f3_wires")

Q("A current of 4 A flows through the semicircular loop of radius 0.1 m shown, with straight leads along the diameter line. The magnetic field intensity at the centre O is",
  "10 A/m", "20 A/m", "5 A/m", "40 A/m",
  "A full loop gives H = I/(2r); a semicircle gives half: H = I/(4r) = 4/(4 × 0.1) = ==10 A/m==.\n"
  "The straight leads point straight at O, so they add nothing (dl × r = 0).\n"
  "• Full loop centre: I/(2r); semicircle: I/(4r)\n• A straight wire along a line through the point gives zero field there", fig="f3_semi")

Q("The magnetic circuit shown has an iron path of reluctance 2 × 10^{5} AT/Wb and an air gap of reluctance 6 × 10^{5} AT/Wb, excited by 400 AT. The flux in the circuit is",
  "0.5 mWb", "2 mWb", "0.67 mWb", "0.2 mWb",
  "Reluctances in series add: ℛ = 2 × 10^{5} + 6 × 10^{5} = 8 × 10^{5} AT/Wb.\n"
  "Φ = MMF/ℛ = 400/(8 × 10^{5}) = 5 × 10^{−4} Wb = ==0.5 mWb==.\n"
  "• Φ = F/ℛ (magnetic Ohm's law)\n• The small air gap usually has the largest reluctance", fig="f3_circuit")

Q("A conductor carrying current into the page is placed in the field between a N pole (left) and a S pole (right), as shown. The force on the conductor is",
  "downward", "upward", "towards the N pole", "towards the S pole",
  "F = I l × B. B points from N to S (to the right); I is into the page.\n"
  "(−z) × (+x) = −y, so the force is ==downward==. Fleming's left-hand rule gives the same result.\n"
  "• Fleming's left-hand rule: First finger Field, seCond finger Current, thuMb Motion\n• Force is perpendicular to both I and B", fig="f3_force")

Q("For a long straight current-carrying wire, the magnetic field at a point lying ON the line of the wire, beyond its end, is",
  "zero", "maximum", "I/(2πr)", "infinite",
  "Biot–Savart: dH ∝ I dl × a_{R}. For a point on the wire's own line, dl and a_{R} are parallel, so dl × a_{R} = 0 and H = ==zero==.\n"
  "• dH = I dl × a_{R}/(4πR^{2})\n• Only the perpendicular part of dl contributes")

Q("A long solid round conductor of radius a carries a uniformly distributed current. The magnetic field at a radius a/2 inside the conductor is",
  "half the field at its surface", "equal to the field at its surface",
  "twice the field at its surface", "zero",
  "Inside, the enclosed current ∝ r^{2}, so H = Ir/(2πa^{2}) ∝ r. At r = a/2 the field is ==half the surface value==.\n"
  "Outside, H = I/(2πr) falls as 1/r.\n"
  "• Inside a solid conductor: H ∝ r\n• Maximum H is at the surface")

Q("For an ideal toroid with N turns carrying current I, the magnetic field outside the toroid is",
  "zero", "NI/(2πr)", "NI/l", "μ_{0}NI",
  "An Amperian loop outside the toroid encloses N currents going in and N coming out, net zero, so H outside = ==zero==. Inside, H = NI/(2πr).\n"
  "• Toroid: field confined inside the core\n• The same holds outside a coaxial cable (equal and opposite currents)")

Q("An infinite current sheet carries a surface current density K = 10 A/m. The magnetic field intensity near it is",
  "5 A/m, parallel to the sheet", "10 A/m, normal to the sheet", "20 A/m, parallel to the sheet", "5 A/m, normal to the sheet",
  "H = K/2 = ==5 A/m==, parallel to the sheet and at right angles to K. It does not depend on the distance from the sheet.\n"
  "• Infinite current sheet: H = K/2\n• Compare: infinite charge sheet E = ρ_{s}/(2ε_{0})")

Q("A uniform flux density of 0.4 T passes through a flat area of 50 cm^{2}. The normal to the area makes 60° with the field. The flux through the area is",
  "1 mWb", "2 mWb", "1.73 mWb", "0.5 mWb",
  "Φ = BA cos θ = 0.4 × 50 × 10^{−4} × cos 60° = 0.4 × 0.005 × 0.5 = ==1 mWb==.\n"
  "• Φ = ∫B · dS = BA cos θ (θ between B and the normal)\n• 1 Wb = 1 T·m^{2}")

Q("In a velocity selector, a charged particle passes undeflected through crossed fields E = 2000 V/m and B = 0.1 T. Its speed is",
  "2 × 10^{4} m/s", "200 m/s", "2 × 10^{5} m/s", "2 × 10^{3} m/s",
  "Lorentz force F = q(E + v × B) = 0 → qE = qvB → v = E/B = 2000/0.1 = ==2 × 10^{4} m/s==.\n"
  "• Lorentz force: F = q(E + v × B)\n• Undeflected → electric and magnetic forces balance")

Q("A charged particle moves in a circle at right angles to a uniform magnetic field. If its speed is doubled, the radius of its path",
  "doubles", "halves", "stays the same", "becomes four times",
  "qvB = mv^{2}/r → r = mv/(qB). So r ∝ v: doubling v ==doubles the radius==. (The time for one revolution, 2πm/(qB), stays the same.)\n"
  "• r = mv/(qB)\n• Magnetic force does no work: the speed stays constant")

Q("Two long parallel conductors carry currents in opposite directions. They",
  "repel each other", "attract each other", "feel no force", "rotate to become perpendicular",
  "Like currents attract, unlike currents ==repel==. Force per metre F/l = μ_{0}I_{1}I_{2}/(2πd).\n"
  "• Same direction → attract; opposite → repel\n• This is the basis of the definition of the ampere")

Q("A rectangular coil of 100 turns and area 10 cm^{2} carries 2 A in a uniform field of 0.1 T. The plane of the coil is parallel to the field. The torque on it is",
  "0.02 N·m", "0.2 N·m", "zero", "2 N·m",
  "T = NBIA sin θ, with θ between B and the normal to the coil. Plane parallel to B → θ = 90°.\n"
  "T = 100 × 0.1 × 2 × 10 × 10^{−4} = ==0.02 N·m== (maximum).\n"
  "• T = NBIA sin θ = m × B\n• Torque is zero when the plane is perpendicular to B")

Q("A coil of 50 turns with area 0.01 m^{2} carries 2 A. Its magnetic dipole moment is",
  "1 A·m^{2}", "0.1 A·m^{2}", "100 A·m^{2}", "0.02 A·m^{2}",
  "m = NIA = 50 × 2 × 0.01 = ==1 A·m^{2}==, directed along the normal (right-hand rule).\n"
  "• Magnetic moment m = NIA\n• Torque T = m × B")

Q("An iron path 1 m long with μ_{r} = 1000 is compared with an air gap 1 mm long of the same cross-section. Their reluctances are",
  "equal", "iron 1000 times the air gap", "air gap 1000 times the iron", "iron 10^{6} times the air gap",
  "ℛ = l/(μ_{0}μ_{r}A).\nIron: 1/(1000μ_{0}A) = 10^{−3}/(μ_{0}A). Air gap: 10^{−3}/(μ_{0}A). They are ==equal==.\n"
  "• ℛ = l/(μA)\n• A short air gap can match a long iron path")

Q("Fringing of flux at an air gap in a magnetic circuit",
  "increases the effective gap area and so reduces the gap reluctance", "reduces the effective gap area and increases the reluctance",
  "has no effect on the reluctance", "makes the gap reluctance infinite",
  "At the gap the flux bulges outwards, so the ==effective area is larger== and the gap reluctance is a little lower than l_{g}/(μ_{0}A).\n"
  "• Fringing → flux density in the gap slightly less than in the core\n• Correction: add the gap length to each side of the area")

Q("Aluminium, with a relative permeability slightly greater than 1, is a",
  "paramagnetic material", "diamagnetic material", "ferromagnetic material", "ferrite",
  "μ_{r} slightly > 1 → ==paramagnetic== (aluminium, platinum, air).\n"
  "• Diamagnetic: μ_{r} slightly < 1 (copper, bismuth, water)\n• Ferromagnetic: μ_{r} ≫ 1 (iron, nickel, cobalt)")

Q("The area enclosed by the B–H (hysteresis) loop of a magnetic material represents",
  "the energy lost per cycle per unit volume", "the energy stored permanently in the core",
  "the eddy-current loss per cycle", "the permeability of the material",
  "Loop area = ==hysteresis loss per cycle per unit volume== (J/m^{3}). Hysteresis power ∝ loop area × frequency.\n"
  "• Steinmetz: P_{h} = η B_{m}^{1.6} f V\n• Soft iron/silicon steel → narrow loop → low loss")

Q("A material suitable for a permanent magnet should have",
  "high retentivity and high coercivity", "low retentivity and low coercivity",
  "high permeability and a narrow hysteresis loop", "low retentivity and high permeability",
  "A permanent magnet must keep its magnetism and resist demagnetisation: ==high retentivity (B_{r}) and high coercivity (H_{c})==, i.e. a wide loop (e.g. alnico, ferrite, NdFeB).\n"
  "• Hard material → wide loop → permanent magnets\n• Soft material → narrow loop → transformer and machine cores")

Q("A coil of 100 turns has an emf of 2 V induced in it. The rate of change of flux through the coil is",
  "20 mWb/s", "200 Wb/s", "0.2 Wb/s", "2 mWb/s",
  "Faraday's law: e = N dΦ/dt → dΦ/dt = 2/100 = 0.02 Wb/s = ==20 mWb/s==.\n"
  "• e = −N dΦ/dt\n• 1 V = 1 Wb/s")

Q("The N pole of a bar magnet is pushed towards the face of a closed coil. According to Lenz's law, the face of the coil nearest the magnet becomes",
  "a N pole, repelling the magnet", "a S pole, attracting the magnet", "neutral", "a N pole, attracting the magnet",
  "The induced current opposes the cause (the approaching N pole), so the near face ==becomes a N pole== and repels it. Work done against this repulsion appears as electrical energy.\n"
  "• Lenz's law: the induced emf opposes the change producing it\n• This is why e = −N dΦ/dt has a minus sign")

Q("A conductor 0.5 m long moves at 10 m/s through a uniform field of 0.2 T. Its velocity makes 30° with the field. The emf induced across it is",
  "0.5 V", "1 V", "0.87 V", "0.25 V",
  "e = Blv sin θ = 0.2 × 0.5 × 10 × sin 30° = 1 × 0.5 = ==0.5 V==.\n"
  "• Motional emf e = Blv sin θ\n• Direction by Fleming's right-hand rule (generators)")

Q("In Fleming's left-hand rule, the middle finger points in the direction of",
  "the current", "the magnetic field", "the force (motion)", "the induced emf",
  "Left-hand rule (motors): First finger → Field, seCond (middle) finger → ==Current==, thuMb → Motion (force).\n"
  "• Left hand → motors (force on a current)\n• Right hand → generators (induced emf)")

Q("Transformer and machine cores are built of thin insulated laminations mainly to",
  "reduce eddy-current loss", "reduce hysteresis loss", "increase the permeability", "reduce copper loss",
  "Laminations break the paths of circulating currents, so ==eddy-current loss falls== (∝ t^{2}, t = lamination thickness). Silicon in the steel reduces hysteresis loss.\n"
  "• Eddy loss P_{e} ∝ B_{m}^{2}f^{2}t^{2}\n• Hysteresis loss ∝ f, eddy loss ∝ f^{2}")

Q("A core of μ_{r} = 1000 has a magnetic field intensity of 400 A/m. The flux density in it is about (μ_{0} = 4π × 10^{−7} H/m)",
  "0.5 T", "0.4 T", "5 T", "0.05 T",
  "B = μ_{0}μ_{r}H = 4π × 10^{−7} × 1000 × 400 = 0.16π ≈ ==0.5 T==.\n"
  "• B = μ_{0}μ_{r}H\n• Take π ≈ 3.14 for a quick estimate")

Q("A proton moves in a uniform magnetic field (no electric field). The magnetic force on it",
  "does no work, so its speed and kinetic energy stay constant", "increases its kinetic energy steadily",
  "decreases its speed steadily", "does work equal to qvB per second",
  "F = q v × B is always at right angles to v, so F · v = 0. The force ==does no work==: it changes only the direction of motion, not the speed.\n"
  "• Magnetic force → bends the path, speed unchanged\n• Only an electric field can change the particle's energy")
Q("The weber, the unit of magnetic flux, is equal to",
  "1 volt-second", "1 ampere-turn", "1 tesla per square metre", "1 henry per metre",
  "From e = dΦ/dt, flux = emf × time, so 1 Wb = ==1 V·s==. Also 1 Wb = 1 T·m^{2}.\n"
  "• Flux Φ → weber (Wb)\n• Flux density B → tesla (Wb/m^{2})")

Q("Which statement about magnetic field lines is correct?",
  "They always form closed loops, so ∇ · B = 0", "They begin on N poles and end on S poles only, like electric field lines",
  "They can cross each other", "They begin on positive charges",
  "There are no isolated magnetic poles, so B lines ==always form closed loops==: ∇ · B = 0 and ∮B · dS = 0 (Gauss's law for magnetism).\n"
  "• ∇ · B = 0 → no magnetic monopoles\n• Field lines never cross")

Q("The magnetomotive force (MMF) of a coil depends on",
  "the number of turns and the current (NI)", "the core material only",
  "the length of the core only", "the flux density only",
  "MMF F = ==NI== ampere-turns. It drives flux through the reluctance: Φ = NI/ℛ.\n"
  "• MMF ↔ EMF, flux ↔ current, reluctance ↔ resistance\n• Unit: ampere-turn (AT)")

Q("The magnetic flux density at the centre of a long solenoid is B. At either end of the solenoid it is about",
  "B/2", "B", "2B", "zero",
  "At the end only half of the 'infinite' solenoid lies on one side, so the field is about ==B/2== = μ_{0}NI/(2l).\n"
  "• Centre: B = μ_{0}NI/l\n• End: B/2")


# ============================================================ Chapter 4
chapter(4, "Self & Mutual Inductance, Dot Convention & Coupled Circuits",
        "inductance, self and mutual inductance, coefficient of coupling, energy stored, dot convention and coupled circuits")

Q("Two coupled coils L_{1} = 5 H and L_{2} = 3 H with M = 2 H are connected in series as shown (dots as marked). The total inductance between the terminals is",
  "4 H", "12 H", "8 H", "6 H",
  "The current enters the dotted end of L_{1} but leaves by the dotted end of L_{2}, so the coils oppose.\n"
  "L = L_{1} + L_{2} − 2M = 5 + 3 − 4 = ==4 H==.\n"
  "• Current enters both dots → aiding: L_{1} + L_{2} + 2M\n• Enters one dot, leaves the other → opposing: L_{1} + L_{2} − 2M", fig="f4_series")

Q("The current in coil 1 changes as shown, and the mutual inductance between the coils is 10 mH. The voltage induced in coil 2 during the first 2 ms is",
  "20 V", "40 V", "2 V", "80 V",
  "di_{1}/dt = 4 A / 2 ms = 2000 A/s.\nv_{2} = M di_{1}/dt = 10 × 10^{−3} × 2000 = ==20 V==. After 2 ms the current is constant, so v_{2} = 0.\n"
  "• v_{2} = M di_{1}/dt\n• Constant current → no induced voltage", fig="f4_ramp")

Q("The toroid shown has N = 100 turns, μ_{r} = 1000, cross-section A = 1 cm^{2} and mean length l = 0.2π m. Its inductance is (μ_{0} = 4π × 10^{−7} H/m)",
  "2 mH", "20 mH", "0.2 mH", "2 H",
  "L = μ_{0}μ_{r}N^{2}A/l = 4π × 10^{−7} × 1000 × 10^{4} × 10^{−4} / (0.2π)\n"
  "= 4π × 10^{−4} / 0.2π = 2 × 10^{−3} H = ==2 mH==.\n"
  "• L = N^{2}/ℛ = μN^{2}A/l\n• L ∝ N^{2}", fig="f4_toroid")

Q("The coupled coils L_{1} = 6 H and L_{2} = 4 H with M = 2 H (aiding, common terminal at the bottom) are replaced by the T-equivalent shown. The values of X, Y and Z are",
  "X = 4 H, Y = 2 H, Z = 2 H", "X = 6 H, Y = 4 H, Z = 2 H",
  "X = 8 H, Y = 6 H, Z = −2 H", "X = 2 H, Y = 4 H, Z = 2 H",
  "T-equivalent of aiding coupled coils: series arms L_{1} − M and L_{2} − M, shunt arm M.\n"
  "X = 6 − 2 = 4 H, Y = 4 − 2 = 2 H, Z = 2 H → ==X = 4 H, Y = 2 H, Z = 2 H==.\n"
  "• Series arms: L_{1} − M, L_{2} − M; shunt: M\n• If the dots are on opposite ends, replace M by −M", fig="f4_tee")

Q("The henry, the unit of inductance, is equal to",
  "1 volt-second per ampere", "1 ampere per volt-second", "1 weber per metre", "1 ohm per second",
  "v = L di/dt → L = v/(di/dt), so 1 H = ==1 V·s/A== = 1 Wb/A = 1 Ω·s.\n"
  "• L = λ/i (flux linkage per ampere)\n• 1 H = 1 Wb/A = 1 Ω·s")

Q("An air-cored coil is given an iron core of relative permeability 500, with the flux path otherwise unchanged and the core unsaturated. Its inductance",
  "becomes 500 times", "falls to 1/500", "stays the same", "becomes √500 times",
  "L = μ_{0}μ_{r}N^{2}A/l ∝ μ_{r}, so L ==becomes 500 times==.\n"
  "• L ∝ μ_{r}, N^{2}, A; L ∝ 1/l\n• Saturation lowers the effective μ_{r} and so lowers L")

Q("The length of a long solenoid is doubled, keeping the same number of turns and the same cross-section. Its inductance",
  "becomes half", "doubles", "becomes four times", "stays the same",
  "L = μN^{2}A/l. N and A unchanged, l doubled → L ==halves==.\n"
  "• Solenoid: L = μN^{2}A/l\n• Doubling turns (same length) → L × 4")

Q("A coil has a flux linkage of 0.5 Wb-turn when it carries 2 A. The energy stored in its magnetic field is",
  "0.5 J", "1 J", "0.25 J", "2 J",
  "L = λ/I = 0.5/2 = 0.25 H. W = ½LI^{2} = ½ × 0.25 × 4 = ==0.5 J==.\n(Or W = ½λI = ½ × 0.5 × 2 = 0.5 J.)\n"
  "• W = ½LI^{2} = ½λI\n• L = λ/I")

Q("A current of 2 A in coil 1 produces a flux of 0.1 mWb that links all 200 turns of coil 2. The mutual inductance is",
  "10 mH", "1 mH", "40 mH", "0.1 mH",
  "M = N_{2}Φ_{21}/I_{1} = 200 × 0.1 × 10^{−3} / 2 = ==10 mH==.\n"
  "• M = N_{2}Φ_{21}/I_{1} = N_{1}Φ_{12}/I_{2}\n• M = k√(L_{1}L_{2})")

Q("Two coils are placed with their axes at right angles to each other. Their mutual inductance is",
  "approximately zero", "maximum", "equal to √(L_{1}L_{2})", "equal to L_{1} + L_{2}",
  "With perpendicular axes, the flux of one coil hardly links the other, so k ≈ 0 and ==M ≈ 0==. Coils are arranged this way to avoid unwanted coupling.\n"
  "• M depends on the relative position and orientation\n• Coaxial and close → M maximum")

Q("Two identical coils (L_{1} = L_{2}) give 12 H in series aiding and 4 H in series opposing. The coefficient of coupling is",
  "0.5", "0.33", "0.25", "0.67",
  "L_{a} − L_{o} = 4M → M = (12 − 4)/4 = 2 H. L_{1} + L_{2} = (12 + 4)/2 = 8 H → L_{1} = L_{2} = 4 H.\n"
  "k = M/√(L_{1}L_{2}) = 2/4 = ==0.5==.\n"
  "• M = (L_{aiding} − L_{opposing})/4\n• k = M/√(L_{1}L_{2}), 0 ≤ k ≤ 1")

Q("Two coupled coils with L_{1} = L_{2} = 4 H and M = 2 H are connected in parallel with their fields opposing. The equivalent inductance is",
  "1 H", "3 H", "4 H", "0.5 H",
  "Parallel opposing: L = (L_{1}L_{2} − M^{2})/(L_{1} + L_{2} + 2M) = (16 − 4)/(4 + 4 + 4) = 12/12 = ==1 H==.\n"
  "• Parallel aiding: (L_{1}L_{2} − M^{2})/(L_{1} + L_{2} − 2M)\n• Parallel opposing: (L_{1}L_{2} − M^{2})/(L_{1} + L_{2} + 2M)")

Q("Two coupled coils have L_{1} = 2 H, L_{2} = 2 H and M = 1 H. Coil 1 carries 2 A into its dot and coil 2 carries 2 A out of its dot. The total magnetic energy stored is",
  "4 J", "8 J", "6 J", "2 J",
  "W = ½L_{1}I_{1}^{2} + ½L_{2}I_{2}^{2} ± MI_{1}I_{2}. One current leaves its dot → minus sign.\n"
  "W = 4 + 4 − 1 × 2 × 2 = ==4 J==.\n"
  "• Both currents into dots → +MI_{1}I_{2}\n• One in, one out → −MI_{1}I_{2}")

Q("For two coupled coils with both currents entering their dotted terminals, the voltage across coil 1 is",
  "v_{1} = L_{1} di_{1}/dt + M di_{2}/dt", "v_{1} = L_{1} di_{1}/dt − M di_{2}/dt",
  "v_{1} = M di_{1}/dt + L_{1} di_{2}/dt", "v_{1} = L_{1} di_{1}/dt only",
  "Self voltage L_{1} di_{1}/dt plus the mutual voltage M di_{2}/dt. Both currents enter the dots, so the mutual term is ==positive==.\n"
  "• Dot rule: current into a dot → mutual voltage positive at the dot of the other coil\n• Phasor form: V_{1} = jωL_{1}I_{1} + jωMI_{2}")

Q("In sinusoidal steady state, the mutually induced voltage in coil 2, V_{2} = jωMI_{1}, compared with the current I_{1} in coil 1,",
  "leads it by 90°", "lags it by 90°", "is in phase with it", "is 180° out of phase",
  "The factor j means a +90° shift, so V_{2} ==leads I_{1} by 90°==, just as the voltage across an inductor leads its current.\n"
  "• Mutual reactance X_{M} = ωM\n• Same phase behaviour as self-inductance")

Q("A pair of coupled coils behaves as an ideal transformer when",
  "k = 1 and the self-inductances are very large", "k = 0", "k = 0.5 and L_{1} = L_{2}", "M = 0 and L_{1} = L_{2}",
  "An ideal transformer needs ==perfect coupling (k = 1, no leakage) and L → ∞== (no magnetising current), plus no losses. Then V_{2}/V_{1} = N_{2}/N_{1} = √(L_{2}/L_{1}).\n"
  "• Ideal: k = 1, L → ∞, no losses\n• Turns ratio n = √(L_{2}/L_{1})")

Q("A load of 5 Ω is connected to the secondary of an ideal transformer with turns ratio N_{1} : N_{2} = 2 : 1. The impedance seen at the primary is",
  "20 Ω", "10 Ω", "2.5 Ω", "1.25 Ω",
  "Z_{in} = (N_{1}/N_{2})^{2} Z_{L} = 4 × 5 = ==20 Ω==.\n"
  "• Reflected impedance = a^{2}Z_{L}, a = N_{1}/N_{2}\n• Step-down transformer → larger impedance seen at the primary")

Q("The number of turns of both coupled coils is doubled, with the magnetic path unchanged. The mutual inductance",
  "becomes four times", "doubles", "stays the same", "halves",
  "M = N_{1}N_{2}/ℛ. Both N_{1} and N_{2} doubled → M ==× 4==.\n"
  "• M ∝ N_{1}N_{2}\n• L ∝ N^{2}")

Q("An air gap is introduced in the iron core of an inductor. Compared with the gapless core, the inductance",
  "decreases, but becomes more constant (more linear) with current", "increases and becomes more linear",
  "decreases and becomes more non-linear", "is unaffected",
  "The gap adds a large reluctance, so L = N^{2}/ℛ ==decreases==. But the gap reluctance is constant, so the core is less likely to saturate and L becomes nearly independent of current.\n"
  "• Gapped cores are used in filter chokes and smoothing reactors\n• L = N^{2}/(ℛ_{core} + ℛ_{gap})")

Q("When an iron-cored inductor is driven into saturation, its inductance",
  "decreases", "increases", "stays the same", "becomes infinite",
  "In saturation the permeability falls, the reluctance rises, so L = N^{2}/ℛ ==decreases==.\n"
  "• Saturation → μ falls → L falls\n• Inrush current in transformers is due to core saturation")

Q("Coil 1 links a fraction k_{1} = 0.8 of its flux with coil 2, and coil 2 links a fraction k_{2} = 0.8 of its flux with coil 1. The coefficient of coupling is",
  "0.8", "0.64", "1.6", "0.4",
  "k = √(k_{1}k_{2}) = √(0.8 × 0.8) = ==0.8==.\n"
  "• k = √(k_{1}k_{2})\n• Tight coupling (k ≈ 1): iron core, coils wound together")

Q("For two coupled coils in a linear medium, the mutual inductances M_{12} and M_{21}",
  "are always equal", "are equal only when L_{1} = L_{2}", "add to give M", "are in the ratio N_{1} : N_{2}",
  "By the reciprocity principle (from the energy stored), ==M_{12} = M_{21} = M== for any linear medium.\n"
  "• Reciprocity: M_{12} = M_{21}\n• So a single value M describes the pair")

Q("For a coil wound on a non-magnetic (air) core, the self-inductance",
  "is independent of the current", "is directly proportional to the current",
  "is inversely proportional to the current", "depends on the square of the current",
  "With an air core μ is constant, so λ ∝ i and L = λ/i is ==constant==; it depends only on N, the geometry and μ.\n"
  "• Linear medium → constant L\n• Iron core → L can vary with current (saturation)")

Q("Two identical coils, each of inductance L, are perfectly coupled (k = 1) and connected in series aiding. The total inductance is",
  "4L", "2L", "L", "zero",
  "M = k√(L × L) = L. Series aiding: L + L + 2M = ==4L==. (Series opposing would give zero.)\n"
  "• Perfect coupling: M = √(L_{1}L_{2})\n• Identical coils: aiding 4L, opposing 0")

Q("The energy of a current-carrying inductor is stored in",
  "its magnetic field", "its electric field", "the resistance of the winding", "the insulation of the wire",
  "The energy ½LI^{2} is stored in the ==magnetic field==, with density ½BH = B^{2}/(2μ) J/m^{3}.\n"
  "• Capacitor → electric field (½CV^{2})\n• Inductor → magnetic field (½LI^{2})")

Q("A magnetic field with B = 0.5 T and H = 2000 A/m exists in a region. The energy stored per unit volume is",
  "500 J/m^{3}", "1000 J/m^{3}", "250 J/m^{3}", "4000 J/m^{3}",
  "w = ½BH = ½ × 0.5 × 2000 = ==500 J/m^{3}==.\n"
  "• Magnetic energy density: ½BH = B^{2}/(2μ) = ½μH^{2}\n• Electric: ½DE = ½εE^{2}")

Q("A current of 10 A at 50 Hz flows in coil 1, whose mutual inductance with coil 2 is 0.1 H. The rms voltage induced in coil 2 is about",
  "314 V", "31.4 V", "100 V", "157 V",
  "V_{2} = ωMI_{1} = 2π × 50 × 0.1 × 10 = 100π ≈ ==314 V==.\n"
  "• V_{2} = ωMI_{1} (X_{M} = ωM)\n• ω = 2πf = 314 rad/s at 50 Hz")

Q("The external inductance per metre of a coaxial cable is (μ_{0}/2π) ln(b/a). For an air-filled cable with b/a = e, it is",
  "0.2 μH/m", "2 μH/m", "0.4 μH/m", "0.1 μH/m",
  "μ_{0}/2π = 4π × 10^{−7}/2π = 2 × 10^{−7} H/m and ln e = 1.\nL = 2 × 10^{−7} H/m = ==0.2 μH/m==.\n"
  "• Coax: L = (μ/2π) ln(b/a), C = 2πε/ln(b/a)\n• So LC = με for any coaxial line")

Q("The mutual inductance between two coils in air does NOT depend on",
  "the currents flowing in the coils", "the number of turns of each coil",
  "the distance between the coils", "the relative orientation of the coils",
  "M depends on N_{1}, N_{2}, the size, spacing and orientation of the coils and the permeability of the medium (Neumann's formula). In a linear medium it is ==independent of the currents==.\n"
  "• M = N_{1}N_{2}/ℛ (common flux path)\n• Iron core → M can change with saturation")
Q("A current of 5 A in a coil changes uniformly to 1 A in 0.2 s, inducing an average emf of 4 V. The self-inductance of the coil is",
  "0.2 H", "0.8 H", "5 H", "0.16 H",
  "e = L di/dt → L = e/(di/dt) = 4/((5 − 1)/0.2) = 4/20 = ==0.2 H==.\n"
  "• e = L di/dt\n• A fall in current induces an emf that tries to keep it flowing (Lenz)")
# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-emf-ch.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
from mockfig import render
FIG = render(_m.figs(), _here, os.path.join(_here, ".figcache"))

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'([_^])\{([^}]*)\}', lambda m: ('<sub>%s</sub>' if m.group(1) == '_' else '<sup>%s</sup>') % m.group(2), s)
    return re.sub(r'==(.+?)==', r'<mark class="key">\1</mark>', s)
def rich(s):
    return inline(s).replace("\n", "<br>")
def expl(s):
    body, pts = [], []
    for line in s.split("\n"):
        if line.startswith("• "): pts.append(line[2:])
        elif line.startswith("Tip: "): body.append('<span class="tip">💡 Tip: %s</span>' % inline(line[5:]))
        else: body.append(inline(line))
    out = "<br>".join(body).replace("</span><br>", "</span>")
    if pts:
        out += '<div class="pts"><b>📌 Quick recap</b><ul>' + "".join("<li>%s</li>" % inline(p) for p in pts) + "</ul></div>"
    return out

def counts(items, seed):
    r = random.Random(seed); c = Counter({0: 0, 1: 0, 2: 0, 3: 0})
    for q, opts, e, fig, ci in items:
        if ci is None:
            o = [0, 1, 2, 3]; r.shuffle(o); c[o.index(0)] += 1
        else: c[ci] += 1
    return c

outdir = sys.argv[1]
for ch in CHAPTERS:
    items = ch["qs"]
    seed = min(range(1, 20000), key=lambda s: (max(counts(items, s).values()) - min(counts(items, s).values()), s))
    rng = random.Random(seed)
    qs, answers, nfig = [], Counter(), 0
    for q, opts, e, fig, ci in items:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        assert "==" in e, ("no highlight", q)
        if ci is None:
            order = [0, 1, 2, 3]; rng.shuffle(order)
            opts = [opts[i] for i in order]; a = order.index(0)
        else: a = ci
        answers["ABCD"[a]] += 1
        item = {"type": "mcq", "marks": 1.5, "text": rich(q), "options": [rich(o) for o in opts], "answer": a, "explanation": expl(e)}
        if fig: item["figures"] = [FIG[fig]]; nfig += 1
        qs.append(item)
    assert len(qs) == 30, (ch["n"], len(qs))
    tid = "tnpsc-ae-emf-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Electromagnetic Fields · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Electric and Magnetic Fields, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-emf-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
