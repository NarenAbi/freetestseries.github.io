// TNPSC AE (Electrical) – Power Systems. Converted from the author's mock test page.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-power-systems-01"] = {
 "id": "tnpsc-ae-power-systems-01",
 "exam": "TNPSC AE",
 "title": "Power Systems – Test 1",
 "duration": 90,
 "negativeFraction": 0,
 "answerNotKnown": true,
 "instructions": [
  "100 questions on Power Systems, covering generation, transmission and cables, insulators, load flow, faults, stability, switchgear and protection, and energy conservation. 90 minutes.",
  "Power Systems has the most questions in the paper. Every topic you master here moves you closer to selection.",
  "Each question carries 1½ marks (150 marks in all) and has five options, (A) to (E). Choose (E) Answer not known only if you really cannot work it out. There is no negative marking.",
  "The timer keeps running even if you close the page. The test submits itself when the time is over.",
  "After you submit, read the solutions carefully — they explain every step and turn each question into quick revision."
],
 "sections": [
  {
   "name": "Power Systems",
   "questions": [
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a single line diagram of a power system, a balanced three-phase system is represented by",
     "options": [
      "One line and the neutral, with the components shown by standard symbols",
      "Three lines, one for each phase",
      "Four lines, including the neutral",
      "A phasor diagram of the three phases"
     ],
     "answer": 0,
     "explanation": "A balanced three-phase system can be solved on a per-phase basis, so it is enough to show one phase.<br>In the single line (one-line) diagram each component, such as a generator, transformer, line or circuit breaker, is shown by its standard symbol and the neutral is usually omitted.<br>It gives the significant information about the system in a concise form."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a three-phase system with a base of 100 MVA and 11 kV, the base impedance is",
     "options": [
      "0.11 Ω",
      "1.21 Ω",
      "12.1 Ω",
      "9.09 Ω"
     ],
     "answer": 1,
     "explanation": "Base impedance Z<sub>b</sub> = (base kV)<sup>2</sup>/base MVA.<br>Z<sub>b</sub> = 11<sup>2</sup>/100 = 121/100 = 1.21 Ω.<br>(Line-to-line kV and three-phase MVA are used.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A generator has a reactance of 0.2 pu on a base of 50 MVA, 11 kV. Its per-unit reactance on a base of 100 MVA, 11 kV is",
     "options": [
      "0.1 pu",
      "0.2 pu",
      "0.8 pu",
      "0.4 pu"
     ],
     "answer": 3,
     "explanation": "Z<sub>pu,new</sub> = Z<sub>pu,old</sub> × (MVA<sub>new</sub>/MVA<sub>old</sub>) × (kV<sub>old</sub>/kV<sub>new</sub>)<sup>2</sup>.<br>Z<sub>pu,new</sub> = 0.2 × (100/50) × (11/11)<sup>2</sup> = 0.2 × 2 × 1 = 0.4 pu.<br>The per-unit impedance is directly proportional to the base MVA."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The per-unit impedance of an element is 0.30. If both the base kV and the base MVA are doubled, the new per-unit impedance is",
     "options": [
      "0.60",
      "0.30",
      "0.15",
      "0.075"
     ],
     "answer": 2,
     "explanation": "Z<sub>pu,new</sub> = Z<sub>pu,old</sub> × (MVA<sub>new</sub>/MVA<sub>old</sub>) × (kV<sub>old</sub>/kV<sub>new</sub>)<sup>2</sup>.<br>Z<sub>pu,new</sub> = 0.30 × (2) × (1/2)<sup>2</sup> = 0.30 × 2 × 0.25 = 0.15.<br>(If both bases were halved instead, the value would become 0.30 × 0.5 × 4 = 0.60.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 5 MVA, 33/11 kV transformer has a leakage reactance of 2.42 Ω referred to the 11 kV side. Its per-unit reactance is",
     "options": [
      "0.1 pu",
      "0.02 pu",
      "0.22 pu",
      "0.484 pu"
     ],
     "answer": 0,
     "explanation": "Base impedance on the 11 kV side: Z<sub>b</sub> = (kV)<sup>2</sup>/MVA = 11<sup>2</sup>/5 = 24.2 Ω.<br>X<sub>pu</sub> = actual reactance/base impedance = 2.42/24.2 = 0.1 pu.<br>(Referred to the 33 kV side, X = 2.42 × 9 = 21.78 Ω and Z<sub>b</sub> = 33<sup>2</sup>/5 = 217.8 Ω, giving the same 0.1 pu.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "One of the main advantages of the per-unit system is that the per-unit impedance of a transformer",
     "options": [
      "Is zero on both sides",
      "Is the same whether referred to the primary or to the secondary side",
      "Depends on the winding connection only",
      "Is always unity"
     ],
     "answer": 1,
     "explanation": "The ohmic impedance referred to the two sides differs by the square of the turns ratio, and so does the base impedance.<br>The ratio (actual/base) is therefore the same on either side, so the transformer is represented by a single per-unit impedance and the ideal transformer disappears from the per-unit circuit.<br>Other advantages: per-unit values of similar equipment lie in a narrow range, and the factor √3 is eliminated."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The turbine best suited for a high-head, low-discharge hydroelectric station is the",
     "options": [
      "Kaplan turbine",
      "Francis turbine",
      "Propeller turbine",
      "Pelton wheel"
     ],
     "answer": 3,
     "explanation": "The Pelton wheel is an impulse turbine used for high heads (above about 300 m) and low discharge.<br>The Francis turbine (reaction type) is used for medium heads, and Kaplan and propeller turbines for low heads with large discharge."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The function of a surge tank in a hydroelectric station is to",
     "options": [
      "Store water for the dry season",
      "Increase the head on the turbine",
      "Protect the penstock against water hammer when the load changes suddenly",
      "Remove silt from the water"
     ],
     "answer": 2,
     "explanation": "When the load on the turbine is suddenly reduced, the gates close and the momentum of the water in the penstock produces a high pressure (water hammer).<br>The surge tank, placed near the power house, absorbs the excess water by a rise of its level and supplies water when the load suddenly increases.<br>It thus relieves the penstock of excessive pressure variations."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A hydroelectric station operates under an effective head of 100 m with a discharge of 50 m<sup>3</sup>/s. If the overall efficiency is 90%, the power developed is approximately",
     "options": [
      "44.1 MW",
      "49.1 MW",
      "4.41 MW",
      "54.5 MW"
     ],
     "answer": 0,
     "explanation": "P = 9.81 × Q × H × η kW, where Q is in m<sup>3</sup>/s and H in metres.<br>P = 9.81 × 50 × 100 × 0.9 = 44145 kW ≈ 44.1 MW."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The function of the economiser in a steam power station is to",
     "options": [
      "Heat the air supplied to the furnace",
      "Heat the feed water using the heat of the flue gases",
      "Superheat the steam",
      "Condense the exhaust steam"
     ],
     "answer": 1,
     "explanation": "The economiser is placed in the path of the flue gases between the boiler and the air preheater.<br>It recovers part of the heat of the flue gases to raise the temperature of the feed water before it enters the boiler, which improves the boiler efficiency.<br>(The air preheater heats the combustion air, the superheater raises the steam temperature and the condenser condenses the exhaust steam.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A steam power station works on the",
     "options": [
      "Otto cycle",
      "Brayton cycle",
      "Diesel cycle",
      "Rankine cycle"
     ],
     "answer": 3,
     "explanation": "Steam power stations work on the Rankine cycle: water is pumped to the boiler, converted to steam, expanded in the turbine and condensed.<br>Gas turbine plants work on the Brayton cycle; diesel plants work on the Diesel cycle."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A thermal power station has an overall efficiency of 30% and burns coal of calorific value 24000 kJ/kg. The coal consumption per kWh generated is",
     "options": [
      "0.15 kg",
      "0.3 kg",
      "0.5 kg",
      "2 kg"
     ],
     "answer": 2,
     "explanation": "1 kWh = 3600 kJ.<br>Heat input required per kWh = 3600/0.30 = 12000 kJ.<br>Coal consumption = 12000/24000 = 0.5 kg per kWh."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The function of the moderator in a nuclear reactor is to",
     "options": [
      "Slow down the fast neutrons",
      "Absorb the excess neutrons",
      "Remove the heat from the core",
      "Shield the operators from radiation"
     ],
     "answer": 0,
     "explanation": "Neutrons released in fission are fast. Fission of U-235 is far more probable with slow (thermal) neutrons.<br>The moderator (heavy water, graphite or ordinary water) reduces the energy of the neutrons by collisions without absorbing them.<br>(Absorbing neutrons is the job of the control rods; removing heat is the job of the coolant.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The control rods of a nuclear reactor are made of",
     "options": [
      "Graphite or beryllium",
      "Cadmium or boron",
      "Uranium or thorium",
      "Sodium or potassium"
     ],
     "answer": 1,
     "explanation": "Control rods must absorb neutrons strongly, so they are made of cadmium, boron or hafnium.<br>Inserting them into the core reduces the number of neutrons and the rate of the chain reaction; withdrawing them increases it.<br>(Graphite and beryllium are moderators; uranium and thorium are fuels; liquid sodium is a coolant.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Pumped storage plants are mostly used as",
     "options": [
      "Base load plants",
      "Run-of-river plants",
      "Stand-by plants only",
      "Peak load plants"
     ],
     "answer": 3,
     "explanation": "During off-peak hours, surplus cheap energy from base-load stations is used to pump water from the tail-race pond to the head-race reservoir.<br>During peak hours this water is used to generate power. The plant therefore supplies the peak load and improves the load factor of the base-load stations."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Cogeneration means",
     "options": [
      "Generation of power by two alternators in parallel",
      "Generation of power from two different fuels",
      "Simultaneous production of electricity and useful heat from the same fuel source",
      "Generation of power at two different frequencies"
     ],
     "answer": 2,
     "explanation": "In cogeneration, or combined heat and power (CHP), the heat that would be rejected in the condenser or exhaust is used for process steam or heating.<br>The overall efficiency of fuel utilisation rises from about 35% for power-only generation to 70–85%.<br>It is widely used in sugar mills, paper mills and chemical plants."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A power station has a maximum demand of 50 MW and generates 219 × 10<sup>6</sup> kWh in a year. Its annual load factor is",
     "options": [
      "50%",
      "25%",
      "43.8%",
      "60%"
     ],
     "answer": 0,
     "explanation": "Average load = energy generated in a year/8760 h = 219 × 10<sup>6</sup>/8760 = 25000 kW = 25 MW.<br>Load factor = average load/maximum demand = 25/50 = 0.5 = 50%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Three consumers have maximum demands of 10 MW, 15 MW and 25 MW. The maximum demand on the station is 40 MW. The diversity factor is",
     "options": [
      "0.8",
      "1.25",
      "1.6",
      "0.625"
     ],
     "answer": 1,
     "explanation": "Diversity factor = sum of individual maximum demands/maximum demand on the station.<br>Diversity factor = (10 + 15 + 25)/40 = 50/40 = 1.25.<br>It is always greater than 1, because the individual maximum demands do not occur at the same time."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A consumer has a connected load of 80 kW and a maximum demand of 60 kW. The demand factor is",
     "options": [
      "1.33",
      "0.6",
      "0.8",
      "0.75"
     ],
     "answer": 3,
     "explanation": "Demand factor = maximum demand/connected load = 60/80 = 0.75.<br>It is always less than or equal to 1."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A generating station has a maximum demand of 40 MW, a load factor of 50% and a plant capacity factor of 40%. The reserve capacity of the station is",
     "options": [
      "5 MW",
      "20 MW",
      "10 MW",
      "8 MW"
     ],
     "answer": 2,
     "explanation": "Average load = load factor × maximum demand = 0.5 × 40 = 20 MW.<br>Plant capacity = average load/plant capacity factor = 20/0.4 = 50 MW.<br>Reserve capacity = plant capacity − maximum demand = 50 − 40 = 10 MW."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The daily load curve of a power station is shown in the figure. The daily load factor of the station is",
     "options": [
      "0.75",
      "0.60",
      "0.67",
      "0.80"
     ],
     "answer": 0,
     "explanation": "Energy supplied in a day = area under the load curve.<br>Energy = 20 × 6 + 50 × 12 + 30 × 6 = 120 + 600 + 180 = 900 MWh.<br>Average load = 900/24 = 37.5 MW.<br>Maximum demand = 50 MW.<br>Load factor = 37.5/50 = 0.75.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAkAAAAGZAQMAAABbjRwPAAAABlBMVEX///8AAABVwtN+AAAEF0lEQVR42u2cv2/bRhTHvycypoAIldPJBQJTKRCgo8YOgq0inYMOGTo6/0CR0UDV+AKn6JjOBdp66d6tSwaqBZolg8cAARL2x+DBARjYgalaFDuIinmydbZ4r62Sfr+LTYn86N073h2f3tMBFEVRFOWsIQDE6jt8nnh7LqA2AGzUAtyO8GuF62vmoQ9sIXroDloCACg3UHfFA0b3dOvaSLuAvM2b7+kGgHvQThblt+KhBj5CJU4J5OPhCpADy7twdzbwPvrKFdQDKrZrCvQxANSxv+cGao3/PMaoJuKjqvJf/5cN/TqAFPu+EzH/LT3+PmmEV9J6XWlnAxuVx9qZLfXcnV1zBU38e1yaTBx843BjT/SOs3fFbsgCdGXhLGqJWaQXrWnd7sJYNJlEIimLWgvmbIXlRXN2Y+HGGkEEEUQQQQQRRBBBBBFE0BsL8tI1KYuuSxn1i1TgNxJztv6nei3MbZoFUgng9eO0EwbbcdJba37Vj60f3tzuJ5trzaAfp72wWWrNSl9POXvdapGe1bTDU68OlEX+vzFEZHrNFzGrBqCxIzRonzyFyPfOg2XOkAQRRBBBBBFEEEEEEUQQQQQRRBBBBBFE0P8NFCRCeZHsg+tSTduQAQ0XLy+SznnNlpGTGJ7kRXbLeZHN1WbQjyYH4+xHJwxOUiGdqzM/oX0qL/Kh1SIzSzI6qaeetxxfnVX/fHaChXkR5kUIIogggggiiKC3NBaJpWKRT6VikfjtjEWKqiTPLLwa1KWCmrQTBtvRODCJ085qsB29jkVKB0lnNdBGLNI044sYc/+E0h//bD1TEs6W6H14gGpd21j6qzIhGAgVDZ6EWZfSHakbUioWqXOGJIgggggiiCCCCCKIIIIIIogggggiiCCCCPrPQHekQA0pkKelfLQhBbo6K8GyeFvNWYu9pjYPXQK2hlIW/SkF2ilvoeqg7L6QRYdSvfY1KAoAQvPQmiVvr5ePmpFfnkbeNUf0fRuo+3v55MGP9XLmuG2ea0tuq+5L4zhaPixZZE6QKrKAcm2cnBaJ58lY66Jq8WmxIWiVQTu1v3bLArprBb0weiaxTf5fnrseljqxO7XJ9MVl3Ee4faP6clTuGfWz2bSo8sKoj8sgs0fnWXZVdqkM2rV54dS1ZfMvJ7ZB27NhhuagTXzOeRRFzZwx8gMAwGcXmJXt7wbjNWulWGJdYxE1/wQ8TRjvx+8tXWCBsFqUA4DuFuu73nFoWtA8unHHU8mz9h8H8XnFXrZ3s+ybVw+O8C1+2tv/obXr5Gy/cHcSC0WQyjUUVYUlw8gRlBe1YFlLKjj+RAjku/ooA5CvO9a6rT94/sVB6oW9u+HRI/caVa/CI7T1Doqcna3Pjwfmefj0HAat8VDu/IUORVHUm6W/AQe2VlW90mq8AAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A plant having a low capital cost but a high operating cost is best suited for supplying the",
     "options": [
      "Base load",
      "Peak load",
      "Entire load throughout the year",
      "Load at 100% load factor"
     ],
     "answer": 1,
     "explanation": "A peak-load plant runs for only a few hours a day, so its fixed (capital) charges must be low; a high running cost matters little as the energy generated is small.<br>Diesel, gas turbine and pumped storage plants are used for peak loads.<br>Base-load plants (nuclear, large thermal) have a high capital cost but a low operating cost and run at a high load factor."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the economic dispatch of load among the generating units of a station, neglecting transmission losses, all the units should operate at",
     "options": [
      "Equal output",
      "Equal efficiency",
      "Their rated capacity",
      "Equal incremental fuel cost"
     ],
     "answer": 3,
     "explanation": "The total fuel cost is minimum when the incremental fuel cost dF/dP is the same for all the units: dF<sub>1</sub>/dP<sub>1</sub> = dF<sub>2</sub>/dP<sub>2</sub> = … = λ.<br>If one unit had a lower incremental cost, shifting load to it would reduce the total cost.<br>When transmission losses are included, each incremental cost is multiplied by its penalty factor."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transmission line is classified as a medium line when its length is",
     "options": [
      "Less than 80 km",
      "More than 500 km",
      "Between about 80 km and 240 km",
      "Less than 10 km"
     ],
     "answer": 2,
     "explanation": "Short line: up to about 80 km; the shunt capacitance is neglected.<br>Medium line: about 80 km to 240 km; the capacitance is lumped (nominal-T or nominal-π model).<br>Long line: above about 240 km; the parameters are treated as uniformly distributed."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The effective radius (GMR) of a solid round conductor of radius r, used in inductance calculations, is",
     "options": [
      "0.7788 r",
      "r",
      "1.26 r",
      "0.5 r"
     ],
     "answer": 0,
     "explanation": "The internal flux linkage of the conductor is accounted for by using a fictitious radius r′ = r e<sup>−1/4</sup> = 0.7788 r.<br>Inductance per phase L = 2 × 10<sup>−7</sup> ln(D/r′) H/m, where D is the spacing (GMD)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The conductors of a three-phase line are rearranged from a horizontal configuration with spacing d between adjacent conductors to an equilateral triangle of side d. As a result,",
     "options": [
      "Both the inductance and the capacitance increase",
      "The inductance decreases and the capacitance increases",
      "The inductance increases and the capacitance decreases",
      "Both remain unchanged"
     ],
     "answer": 1,
     "explanation": "Horizontal spacing: GMD = (d × d × 2d)<sup>1/3</sup> = 1.26 d.<br>Equilateral spacing: GMD = d, which is smaller.<br>L = 2 × 10<sup>−7</sup> ln(GMD/r′) decreases when the GMD decreases.<br>C = 2πε/ln(GMD/r) increases when the GMD decreases."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Transposition of the conductors of a transmission line is done in order to",
     "options": [
      "Reduce the corona loss",
      "Reduce the skin effect",
      "Increase the mechanical strength of the line",
      "Balance the inductance and capacitance of the three phases"
     ],
     "answer": 3,
     "explanation": "With unsymmetrical spacing the flux linkages, and hence the inductances and capacitances, of the three phases are unequal, giving unbalanced voltage drops.<br>In transposition each conductor occupies each of the three positions for one-third of the line length, so the average values become equal.<br>It also reduces interference with neighbouring communication lines."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Bundled conductors are used in EHV transmission lines mainly to",
     "options": [
      "Reduce the cost of the line",
      "Increase the line reactance",
      "Reduce corona loss and line reactance",
      "Reduce the capacitance of the line"
     ],
     "answer": 2,
     "explanation": "Two or more sub-conductors per phase increase the effective (GMR) radius of the phase.<br>The voltage gradient at the conductor surface is reduced, which reduces corona loss and radio interference.<br>The inductive reactance is reduced and the capacitance increased, so the surge impedance loading and the power transfer capability increase."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Skin effect in a conductor",
     "options": [
      "Increases with increase in frequency and conductor diameter",
      "Is maximum with direct current",
      "Reduces the effective resistance of the conductor",
      "Is independent of frequency"
     ],
     "answer": 0,
     "explanation": "With alternating current the current density is higher near the surface than at the centre, so the effective area is reduced and the AC resistance is higher than the DC resistance.<br>The effect increases with frequency, conductor diameter and permeability. It is absent with direct current."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a short transmission line of series impedance Z, the ABCD constants are",
     "options": [
      "A = 0, B = Z, C = 1, D = 0",
      "A = 1, B = Z, C = 0, D = 1",
      "A = 1, B = 0, C = Z, D = 1",
      "A = Z, B = 1, C = 1, D = Z"
     ],
     "answer": 1,
     "explanation": "For a short line, V<sub>S</sub> = V<sub>R</sub> + I<sub>R</sub>Z and I<sub>S</sub> = I<sub>R</sub>.<br>Comparing with V<sub>S</sub> = AV<sub>R</sub> + BI<sub>R</sub> and I<sub>S</sub> = CV<sub>R</sub> + DI<sub>R</sub>: A = 1, B = Z, C = 0, D = 1.<br>Check: AD − BC = 1, which holds for every passive line."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The rise of the receiving-end voltage above the sending-end voltage of a long transmission line on no load or light load is called the",
     "options": [
      "Skin effect",
      "Proximity effect",
      "Corona effect",
      "Ferranti effect"
     ],
     "answer": 3,
     "explanation": "On no load or light load the line draws mainly a leading charging current.<br>This current flowing through the series inductance produces a voltage drop that is in phase opposition to the sending-end voltage, so the receiving-end voltage becomes higher.<br>The effect is prominent in long lines and cables. It is controlled by shunt reactors."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transmission line has an inductance of 1 mH/km and a capacitance of 0.01 μF/km. Its surge impedance is approximately",
     "options": [
      "100 Ω",
      "1000 Ω",
      "316 Ω",
      "31.6 Ω"
     ],
     "answer": 2,
     "explanation": "Surge impedance Z<sub>c</sub> = √(L/C).<br>Z<sub>c</sub> = √(1 × 10<sup>−3</sup>/(0.01 × 10<sup>−6</sup>)) = √(10<sup>5</sup>) = 316.2 Ω ≈ 316 Ω.<br>It does not depend on the length of the line, as L and C are both per unit length."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The surge impedance loading of a 220 kV transmission line having a surge impedance of 400 Ω is",
     "options": [
      "121 MW",
      "550 MW",
      "88 MW",
      "242 MW"
     ],
     "answer": 0,
     "explanation": "SIL = (kV<sub>L</sub>)<sup>2</sup>/Z<sub>c</sub> MW.<br>SIL = 220<sup>2</sup>/400 = 48400/400 = 121 MW.<br>At this load the reactive power generated by the line capacitance equals that absorbed by the line inductance, and the voltage profile is flat."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The receiving-end voltage of a transmission line is 135 kV on no load and 132 kV on full load. The voltage regulation of the line is",
     "options": [
      "2.22%",
      "2.27%",
      "3%",
      "1.02%"
     ],
     "answer": 1,
     "explanation": "Voltage regulation = (V<sub>R,no load</sub> − V<sub>R,full load</sub>)/V<sub>R,full load</sub> × 100.<br>Regulation = (135 − 132)/132 × 100 = 3/132 × 100 = 2.27%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The insulation resistance of a 1 km length of cable is 500 MΩ. The insulation resistance of a 5 km length of the same cable is",
     "options": [
      "2500 MΩ",
      "500 MΩ",
      "250 MΩ",
      "100 MΩ"
     ],
     "answer": 3,
     "explanation": "Insulation resistance R = (ρ/2πl) ln(R<sub>2</sub>/r), so it is inversely proportional to the length of the cable.<br>The leakage paths of successive lengths are in parallel.<br>R for 5 km = 500/5 = 100 MΩ."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a single-core cable of given sheath radius R and working voltage, the maximum stress at the conductor surface is minimum when the ratio R/r is",
     "options": [
      "1.0",
      "2.0",
      "2.718",
      "3.14"
     ],
     "answer": 2,
     "explanation": "Maximum stress at the conductor surface: g<sub>max</sub> = V/(r ln(R/r)). g<sub>max</sub> is minimum when r ln(R/r) is maximum. Differentiating with respect to r: ln(R/r) − 1 = 0.<br>R/r = e = 2.718. This is the most economical conductor size."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Compared with EHV AC transmission, an HVDC transmission line has",
     "options": [
      "No charging current and no skin effect",
      "A larger charging current",
      "A higher skin effect",
      "A need for more conductors"
     ],
     "answer": 0,
     "explanation": "With direct current in the steady state there is no charging current, no skin effect and no reactive power flow along the line.<br>Only two conductors (bipolar) are needed, the corona loss and radio interference are lower, and two systems of different frequencies can be linked asynchronously.<br>The drawbacks are the costly converter stations and the difficulty of DC circuit breaking."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The HVDC link that uses two conductors, one at positive and the other at negative polarity with respect to earth, is the",
     "options": [
      "Monopolar link",
      "Bipolar link",
      "Homopolar link",
      "Back-to-back link"
     ],
     "answer": 1,
     "explanation": "Bipolar link: two conductors, one positive and one negative, with the mid-point of the converters earthed at each end. It is the most widely used type; if one pole fails, the other can carry half the power with earth return.<br>Monopolar link: a single conductor (usually negative) with earth or sea return.<br>Homopolar link: two or more conductors of the same polarity with earth return."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The converters of an HVDC link",
     "options": [
      "Generate reactive power in the rectifier mode only",
      "Generate reactive power in both rectifier and inverter modes",
      "Neither absorb nor generate reactive power",
      "Absorb reactive power in both rectifier and inverter modes"
     ],
     "answer": 3,
     "explanation": "In a line-commutated converter the current always lags the voltage because of the firing delay angle and the commutation overlap.<br>Hence both the rectifier and the inverter draw lagging reactive power from the AC system, typically 50 to 60% of the active power transferred.<br>This is supplied by AC harmonic filters, shunt capacitors or synchronous condensers at the converter stations."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transmission line conductor is supported at equal levels over a span of 200 m, as shown in the figure. The conductor weighs 1 kg/m and the tension is 1000 kg. The sag S is",
     "options": [
      "2.5 m",
      "10 m",
      "5 m",
      "20 m"
     ],
     "answer": 2,
     "explanation": "For supports at equal levels, sag S = wL<sup>2</sup>/(8T).<br>S = (1 × 200<sup>2</sup>)/(8 × 1000) = 40000/8000 = 5 m.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAlwAAAEBAQMAAACXKulHAAAABlBMVEX///8AAABVwtN+AAAETElEQVR42u2azW7bRhDHh6Qr+iBIPupgVHqBAjrkoENaC+2DxI/gW4zAhTd1EOSoJwiUl+ihQBEaMYrcygfogTFy4FEWBIQmSG0PbUVLnJn9kA9FO3OSyeWPs/8d7s7OGkBMTExMTOxfbAPiepxd9BX9WIJePSdaH0x+GyQ0rGh+hptfEfn2T8mA6VAHg3Wp1hVUwHQzSBDYGdMeRs/fknfHjSCbBxRopKX++23vfgeIKhTWa3vW4SUu/mD8bsFKGjbiQ0q3YVrdB4iFD0SpsQYBLJEBmJGvPuU9SxHYih57DRnTyykCq6lYCtQBF2clFrQwJ1p/9WWaM738iMLoJ37+knzzhHJuKlOkmNj/04YfipOr4uSqOIkXl/HiMs7W/Wzdz6rhdTW8rrjb7Zn4gntTyN0MilaziG1v96bmFzMzN0s1Zt02rPCeMY9UexEecw9wbg+RRfiQac/dg18QzV5zD0xtBvMB7B0nC5fsLRDYIvHT/3COpQdcssPcGysEth74JVXfYuGrX3mJFlygX90Hr8EMcxSWKh/9u1i2dQYxnYRFbPyfI56VRz6ePcNnKt31gb0gpr3vPVhRQcA+eYxANyVg+anHZJYQsMpjBJ4pAlZ399N/e935YT/9t2GZ2kv/bZj7CGzpvw0rB3vpvw3TB46s4AWz8LuOQFgwsDTZR/8dWDFyg42nDMx1BH7lkiX92k3/is28rp3CtpOzsNQpFxrMWdhq7AI7VSyMnji+QyT70ZCtkmGLqNlZGWAZEbbBT0jKkhpg+dg7ZNuwkhAt1MaQbefR+opKN1pBE62M24U5Ltq63f3uwgijROu1JZsbtwuEaLq9SXkfGj2jRJvuxllUWmyxCNFaX203t4ARoq3MkiFbLFy0cL37SbQlQzzDRWvp3ymttqWEaDtXBx+tYPkEY+1+6KfcNNpUo4M1kiBHmp7+zxnP9EtkIah3ROutLLfyM4v8ZZxa7r5Xx2bY+9DSszoysuLSumIxyoyLXG4Ny41ZQja3hpWxKZXFa9chXvs2pFbHK4cqTzoxLOUzh8LMku9ndBk6eGbo5/HSqZjF9zObOcHYfsZaOcH0lInbydKxZpceM+dpM0fYkj4H7JGnLSF5ZvPwhLJ6uHk4+wyuBcAbaghiFTjXOWu1wAt7k3uPoumshx6vRskbD9gyyLBl7mmtPGB69HXzx6Jx7LNXbfg2QAL3qR55wfR0UzTNGsduPavWN03v/qFdcI6xsHrUT7Yl66tb73r67WaT8xc0WtQjb5g+CortE/Ub8IbBnYqLJmYv4d5yB4mfyQdaFwAQAwBovQb+nxZCw7H2IcRaQQXQ1+0czdEzgL7eGLXI2HoGcLcpqr00CmYu2NwFGgCgtijt2FR/AutqDjyiCUxgAhOYwAQmMIEJTGACE5jABCYwgQlMYAITmMAEJjCBCUxgAhOYwP67MAAY6kex5PE9ExMTExPbtT8BRWp6llUwhMgAAAAASUVORK5CYII="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A conductor has a cross-sectional area of 1.5 cm<sup>2</sup> and a breaking stress of 4200 kg/cm<sup>2</sup>. With a factor of safety of 3, the maximum working tension is",
     "options": [
      "2100 kg",
      "6300 kg",
      "1400 kg",
      "18900 kg"
     ],
     "answer": 0,
     "explanation": "Breaking (ultimate) strength = breaking stress × area = 4200 × 1.5 = 6300 kg.<br>Working tension = breaking strength/factor of safety = 6300/3 = 2100 kg."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A conductor has a weight w per metre, an ice loading w<sub>i</sub> per metre and a wind loading w<sub>w</sub> per metre. The resultant loading per metre used for sag calculation is",
     "options": [
      "w + w<sub>i</sub> + w<sub>w</sub>",
      "√((w + w<sub>i</sub>)<sup>2</sup> + w<sub>w</sub><sup>2</sup>)",
      "√(w<sup>2</sup> + w<sub>i</sub><sup>2</sup> + w<sub>w</sub><sup>2</sup>)",
      "(w + w<sub>i</sub>) − w<sub>w</sub>"
     ],
     "answer": 1,
     "explanation": "The conductor weight and the ice weight act vertically downwards, so they add directly: (w + w<sub>i</sub>).<br>The wind pressure acts horizontally, at right angles to them.<br>Resultant loading w<sub>t</sub> = √((w + w<sub>i</sub>)<sup>2</sup> + w<sub>w</sub><sup>2</sup>).<br>The sag calculated with w<sub>t</sub> is the slant sag; the vertical sag is the slant sag × cos θ, where tan θ = w<sub>w</sub>/(w + w<sub>i</sub>)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The vibrations of overhead transmission line conductors caused by wind are damped by using",
     "options": [
      "Arcing horns",
      "Guard rings",
      "Spacers",
      "Stockbridge dampers"
     ],
     "answer": 3,
     "explanation": "Aeolian vibrations are high-frequency, low-amplitude vibrations caused by steady wind.<br>They can cause fatigue failure of the strands near the clamps.<br>A Stockbridge damper, two weights on a short stranded cable clamped to the conductor near the support, absorbs the vibration energy.<br>(Arcing horns and guard rings protect insulator strings; spacers keep the sub-conductors of a bundle apart.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A string of two suspension insulator discs has a ratio of shunt (pin-to-earth) capacitance to self-capacitance of 0.2. The string efficiency is approximately",
     "options": [
      "83.3%",
      "75%",
      "91.7%",
      "100%"
     ],
     "answer": 2,
     "explanation": "Let the voltage across the top disc be V<sub>1</sub> and across the disc nearest the conductor be V<sub>2</sub>, with K = 0.2.<br>V<sub>2</sub> = V<sub>1</sub>(1 + K) = 1.2 V<sub>1</sub>.<br>Total voltage V = V<sub>1</sub> + V<sub>2</sub> = 2.2 V<sub>1</sub>.<br>String efficiency = V/(n × voltage across the disc nearest the conductor) = 2.2 V<sub>1</sub>/(2 × 1.2 V<sub>1</sub>) = 0.9167 = 91.7%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The string efficiency of a suspension insulator string can be improved by",
     "options": [
      "Using a guard ring",
      "Using a shorter cross-arm",
      "Increasing the number of discs",
      "Reducing the conductor size"
     ],
     "answer": 0,
     "explanation": "A guard (grading) ring connected to the line conductor introduces capacitances between the ring and the pins, which supply the charging currents of the shunt capacitances.<br>The voltage distribution across the discs then becomes nearly uniform.<br>Other methods are a longer cross-arm (smaller K) and capacitance grading. Adding discs or shortening the cross-arm reduces the string efficiency."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Corona loss in a transmission line can be reduced by",
     "options": [
      "Reducing the spacing between conductors",
      "Using conductors of larger diameter or bundled conductors",
      "Using conductors of smaller diameter",
      "Raising the operating voltage"
     ],
     "answer": 1,
     "explanation": "Corona occurs when the voltage gradient at the conductor surface exceeds the critical disruptive value.<br>A larger conductor diameter, hollow or bundled conductors and a larger spacing all reduce the surface gradient (raise the critical disruptive voltage) and so reduce corona.<br>Corona loss is also higher in bad weather and with rough or dirty conductors."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following statements about the bus admittance matrix Y<sub>bus</sub> of a power system is NOT true?",
     "options": [
      "It is a symmetric matrix",
      "It is a sparse matrix for large systems",
      "Each diagonal element is the sum of the admittances connected to that bus",
      "It is a full matrix with no zero elements"
     ],
     "answer": 3,
     "explanation": "An off-diagonal element Y<sub>ij</sub> is the negative of the admittance connecting buses i and j; it is zero when the two buses are not directly connected.<br>In a large system each bus is connected to only a few others, so most off-diagonal elements are zero: the matrix is sparse (statement D is false).<br>Y<sub>bus</sub> is symmetric when there are no phase-shifting transformers, and Y<sub>ii</sub> is the sum of all admittances connected to bus i."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the three-bus network shown in the figure, the values marked are the per-unit series impedances of the lines. The element Y<sub>22</sub> of the bus admittance matrix is",
     "options": [
      "j14 pu",
      "−j10 pu",
      "−j14 pu",
      "−j0.35 pu"
     ],
     "answer": 2,
     "explanation": "Line admittances: y<sub>12</sub> = 1/(j0.1) = −j10 pu, y<sub>13</sub> = 1/(j0.2) = −j5 pu, y<sub>23</sub> = 1/(j0.25) = −j4 pu.<br>The diagonal element is the sum of the admittances connected to the bus.<br>Y<sub>22</sub> = y<sub>12</sub> + y<sub>23</sub> = −j10 − j4 = −j14 pu.<br>(The off-diagonal elements are Y<sub>12</sub> = +j10, Y<sub>13</sub> = +j5 and Y<sub>23</sub> = +j4 pu.)",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAkUAAAFjAQMAAAAJre00AAAABlBMVEX///8AAABVwtN+AAAC00lEQVR42u3cT4vTQBgG8Gcm0UQRm2MXFreCoCCCJxEW3X4Drx7rNxBPggfn4OJNvCme/Ah+ASHqYY9WQehJsguixxS60mrbeGjrn5pkpubdNSzPc1w6v8xk30waOhOAYRiGYQ47r1J0ZKQ3TSQy0vGm59Qnbf9IOoGIpGIfON3fsUq+7QMZAOyfvygxugUnImEgJqFm0lhMitw0uzRBAkQtAWna856q3rqpXJnIIkBHtfrf+XJVEEt12gOAhgFTu6jlPzRSt4b9yFZPkWMXQmtltv51dH9dDH3l1rB5ROZxSpQoUaJEiRKlFXJmLt2uLJ2NZ1L1B4C9WZ88geG1AA1MqvcpEzvju7+kjWyRt1lmfw4LsuzzzxZpcRWs+EU6BJDUrzJ1LCX5RkoKxEZ3skBKVmOGs4eYubSrlFpT87StjUeLj64ppSLghnQVeI+kH2Sb1drwjkCJEiVKlChRokSJEiVKlChRokSJEiVKlChRokSJEgCoh/GGsTe6lQbJfUufjj3vdxwOf2FyE7lLjGc5NQDen+t96VqlDye+fttPFm0KzlPstCA2HdvOk2ciYHNn3QIlPgD18WpSLE0B4N0zW78MAGTbXVNeBYnTWv/h9eUfoHXOAbsOUmsbU1MuqdipDi9Pja3GtXGSOtarJXVaczLO6fmy1NaAvaQiZczyipklaeA9SdA21m0Tn4baaL9M+t4Bgs4d2LZNAPew6T1G8Qrr0TUg3ILDtgng9Z9LyA9qfgorzI4654qyJrFLEwC4Yj1NbQBQL8A1D5QOTPJ/X0aWW4a6bOPcKMzrU1q22UQVrljCSjuKAGVYBZQoUaJEiRIlSpQoUaJEiRIlSpQoUYLEu3FQ/CIxxTN+RCWGYZj/kLtid7JshR/VyqXgpdjsa2p3R8iM2OECsbtUKCZdEhtdQ0zyTA2/F7SFJOX0Ds1DHt0DsVllyimaYRiGYWb5AVCLmok9YwNWAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The bus impedance matrix Z<sub>bus</sub> is",
     "options": [
      "The inverse of Y<sub>bus</sub>, generally a full matrix, used mainly for short-circuit studies",
      "A sparse matrix used mainly for load flow studies",
      "The transpose of Y<sub>bus</sub>",
      "A diagonal matrix"
     ],
     "answer": 0,
     "explanation": "Z<sub>bus</sub> = [Y<sub>bus</sub>]<sup>−1</sup>.<br>Although Y<sub>bus</sub> is sparse, its inverse is a full matrix.<br>The diagonal element Z<sub>kk</sub> is the Thevenin impedance seen at bus k, so the fault current at bus k is V/Z<sub>kk</sub>. Hence Z<sub>bus</sub> is used for fault analysis."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In load flow studies, the quantities specified at a load bus (PQ bus) are",
     "options": [
      "Voltage magnitude and phase angle",
      "Real power and reactive power",
      "Real power and voltage magnitude",
      "Reactive power and phase angle"
     ],
     "answer": 1,
     "explanation": "Load (PQ) bus: P and Q specified; |V| and δ are to be found.<br>Generator (PV or voltage-controlled) bus: P and |V| specified; Q and δ are to be found.<br>Slack (swing) bus: |V| and δ specified; P and Q are to be found."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A slack (swing) bus is necessary in load flow studies because",
     "options": [
      "The system frequency is not known",
      "The voltages of all the buses are unknown",
      "The load powers are not known",
      "The transmission losses are not known until the solution is complete"
     ],
     "answer": 3,
     "explanation": "The total generation must equal the total load plus the line losses, but the losses can be calculated only after the bus voltages are found.<br>So the real and reactive power of one generator bus are left unspecified; this bus supplies the losses. Its voltage magnitude and angle (taken as the reference, δ = 0) are specified."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A power system has 20 buses, of which one is the slack bus and 5 are voltage-controlled (PV) buses. The size of the Jacobian matrix in the Newton-Raphson load flow solution is",
     "options": [
      "38 × 38",
      "40 × 40",
      "33 × 33",
      "14 × 14"
     ],
     "answer": 2,
     "explanation": "Number of PQ buses = 20 − 1 − 5 = 14.<br>Unknowns: δ at all buses except the slack bus = 19; |V| at the PQ buses = 14.<br>Number of equations = 19 + 14 = 33, i.e. 2(n − 1) − (number of PV buses) = 38 − 5 = 33.<br>The Jacobian is a 33 × 33 matrix."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the Gauss-Seidel method of load flow solution, the convergence is speeded up by using",
     "options": [
      "An acceleration factor of about 1.6",
      "A slack bus at every load centre",
      "A flat voltage start of zero",
      "A decoupled Jacobian"
     ],
     "answer": 0,
     "explanation": "After each iteration the change in bus voltage is multiplied by an acceleration factor α:<br>V<sub>new</sub> = V<sub>old</sub> + α(V<sub>calculated</sub> − V<sub>old</sub>).<br>A value of α between 1.4 and 1.6 (commonly 1.6) reduces the number of iterations.<br>The Gauss-Seidel method has linear convergence; the Newton-Raphson method has quadratic convergence."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Shunt capacitors are connected at the receiving end of a transmission line in order to",
     "options": [
      "Reduce the line current to zero",
      "Improve the power factor and the voltage profile",
      "Increase the line reactance",
      "Limit the fault current"
     ],
     "answer": 1,
     "explanation": "Shunt capacitors supply the lagging reactive power required by the load locally.<br>The reactive current drawn through the line is reduced, so the voltage drop and the losses fall and the receiving-end voltage and power factor improve.<br>(Shunt reactors are used at light load to absorb the excess charging VARs and limit the Ferranti effect.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transmission line has a steady-state power limit of 400 MW. If 50% series capacitive compensation is provided, the power limit becomes",
     "options": [
      "200 MW",
      "600 MW",
      "400 MW",
      "800 MW"
     ],
     "answer": 3,
     "explanation": "P<sub>max</sub> = V<sub>S</sub>V<sub>R</sub>/X.<br>With 50% series compensation the net reactance is X − 0.5X = 0.5X.<br>P<sub>max,new</sub> = V<sub>S</sub>V<sub>R</sub>/(0.5X) = 2 × 400 = 800 MW."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following FACTS devices does NOT provide series compensation?",
     "options": [
      "Static Synchronous Series Compensator (SSSC)",
      "Thyristor Controlled Series Capacitor (TCSC)",
      "Static Synchronous Compensator (STATCOM)",
      "Thyristor Switched Series Capacitor (TSSC)"
     ],
     "answer": 2,
     "explanation": "SSSC, TCSC and TSSC are connected in series with the line and control its effective reactance.<br>The STATCOM is a shunt-connected voltage source converter that injects or absorbs reactive current at a bus to control its voltage; like the SVC, it is a shunt compensator."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Sub-synchronous resonance in a power system is associated with",
     "options": [
      "Series capacitor compensation of transmission lines",
      "Shunt reactor compensation",
      "Tap-changing transformers",
      "Shunt capacitor banks at load buses"
     ],
     "answer": 0,
     "explanation": "A series capacitor with the line inductance forms a circuit resonant at a frequency below the power frequency.<br>If this electrical frequency is the complement of a torsional natural frequency of the turbine-generator shaft, the oscillations build up and can damage the shaft.<br>This limits the degree of series compensation, normally to 25–70%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The most frequently occurring fault in a power system is the",
     "options": [
      "Three-phase fault",
      "Single line-to-ground fault",
      "Line-to-line fault",
      "Double line-to-ground fault"
     ],
     "answer": 1,
     "explanation": "Approximate frequency of occurrence: single line-to-ground 70–80%, line-to-line 10–15%, double line-to-ground about 10%, three-phase about 5%.<br>The three-phase fault is the rarest but generally the most severe, and it is used to fix circuit breaker ratings."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the system shown in the figure, all the reactances are in per unit on a common base of 100 MVA. For a three-phase fault at the point F, the fault level is",
     "options": [
      "500 MVA",
      "1000 MVA",
      "50 MVA",
      "200 MVA"
     ],
     "answer": 3,
     "explanation": "Total reactance up to the fault = X<sub>G</sub> + X<sub>T</sub> + X<sub>line</sub> = 0.2 + 0.1 + 0.2 = 0.5 pu.<br>Short-circuit MVA = base MVA/X<sub>pu</sub> = 100/0.5 = 200 MVA.<br>(Fault current = 1/0.5 = 2 pu.)",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An unloaded alternator with a solidly earthed neutral has X<sub>1</sub> = 0.25 pu, X<sub>2</sub> = 0.35 pu and X<sub>0</sub> = 0.10 pu. For a single line-to-ground fault at its terminals with a pre-fault voltage of 1.0 pu, the fault current is approximately",
     "options": [
      "1.43 pu",
      "2.86 pu",
      "4.29 pu",
      "10 pu"
     ],
     "answer": 2,
     "explanation": "For a single line-to-ground fault the three sequence networks are in series: I<sub>a1</sub> = I<sub>a2</sub> = I<sub>a0</sub> = E/(X<sub>1</sub> + X<sub>2</sub> + X<sub>0</sub>).<br>I<sub>a1</sub> = 1.0/(0.25 + 0.35 + 0.10) = 1/0.70 = 1.43 pu.<br>Fault current I<sub>f</sub> = I<sub>a1</sub> + I<sub>a2</sub> + I<sub>a0</sub> = 3I<sub>a1</sub> = 3 × 1.43 = 4.29 pu."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a line-to-line fault on an unloaded alternator, the zero-sequence component of the fault current is",
     "options": [
      "Zero",
      "Equal to the positive-sequence component",
      "Three times the positive-sequence component",
      "Equal and opposite to the negative-sequence component"
     ],
     "answer": 0,
     "explanation": "In a line-to-line fault there is no connection to earth, so no current can return through the neutral: I<sub>a0</sub> = 0.<br>The positive- and negative-sequence networks are connected in parallel: I<sub>a1</sub> = −I<sub>a2</sub> = E/(Z<sub>1</sub> + Z<sub>2</sub>).<br>The fault current magnitude is √3 I<sub>a1</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a double line-to-ground fault, the sequence networks are connected as follows :",
     "options": [
      "All three in series",
      "All three in parallel",
      "Positive and negative in series, zero-sequence open",
      "Positive-sequence network alone"
     ],
     "answer": 1,
     "explanation": "Three-phase fault: positive-sequence network only.<br>Single line-to-ground fault: all three sequence networks in series.<br>Line-to-line fault: positive- and negative-sequence networks in parallel.<br>Double line-to-ground fault: all three sequence networks in parallel."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the neutral of a star-connected generator is earthed through an impedance Z<sub>n</sub>, the impedance that appears in the zero-sequence network is",
     "options": [
      "Z<sub>n</sub>",
      "Z<sub>n</sub>/3",
      "√3 Z<sub>n</sub>",
      "3Z<sub>n</sub>"
     ],
     "answer": 3,
     "explanation": "The neutral carries the sum of the three zero-sequence currents, 3I<sub>a0</sub>.<br>Voltage drop in the neutral = 3I<sub>a0</sub>Z<sub>n</sub>.<br>The zero-sequence network carries only I<sub>a0</sub> per phase, so to give the same drop the neutral impedance is represented as 3Z<sub>n</sub>: Z<sub>0,total</sub> = Z<sub>g0</sub> + 3Z<sub>n</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Series reactors are used in power systems to",
     "options": [
      "Improve the power factor",
      "Improve the voltage regulation",
      "Limit the short-circuit current",
      "Reduce the corona loss"
     ],
     "answer": 2,
     "explanation": "A current-limiting reactor is a coil of high inductive reactance and negligible resistance connected in series with generators, feeders or bus-bar sections.<br>It increases the reactance up to the fault point and so limits the short-circuit current to a value the circuit breakers can interrupt.<br>Its drawbacks are the additional voltage drop and reactive loss under normal conditions."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The maximum power that can be transmitted over a lossless line of reactance X, with sending-end and receiving-end voltages V<sub>S</sub> and V<sub>R</sub>, is",
     "options": [
      "V<sub>S</sub>V<sub>R</sub>/X",
      "V<sub>S</sub>V<sub>R</sub>X",
      "(V<sub>S</sub> − V<sub>R</sub>)/X",
      "V<sub>S</sub><sup>2</sup>V<sub>R</sub><sup>2</sup>/X"
     ],
     "answer": 0,
     "explanation": "Power transferred P = (V<sub>S</sub>V<sub>R</sub>/X) sin δ.<br>It is maximum at δ = 90°: P<sub>max</sub> = V<sub>S</sub>V<sub>R</sub>/X.<br>This is the steady-state stability limit of the line."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following does NOT improve the steady-state stability limit of a power system?",
     "options": [
      "Raising the transmission voltage",
      "Increasing the reactance of the transmission line",
      "Using series capacitors",
      "Using parallel lines"
     ],
     "answer": 1,
     "explanation": "Steady-state stability limit P<sub>max</sub> = V<sub>S</sub>V<sub>R</sub>/X.<br>It is raised by a higher voltage and by a lower reactance (series capacitors, parallel lines, bundled conductors).<br>Increasing the line reactance reduces P<sub>max</sub>, so it does not improve stability."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The swing equation of a synchronous machine is",
     "options": [
      "M dδ/dt = P<sub>m</sub> − P<sub>e</sub>",
      "M d<sup>2</sup>δ/dt<sup>2</sup> = P<sub>e</sub> − P<sub>m</sub>",
      "M d<sup>2</sup>δ/dt<sup>2</sup> = P<sub>m</sub> + P<sub>e</sub>",
      "M d<sup>2</sup>δ/dt<sup>2</sup> = P<sub>m</sub> − P<sub>e</sub>"
     ],
     "answer": 3,
     "explanation": "The rotor accelerates when the mechanical input exceeds the electrical output.<br>M d<sup>2</sup>δ/dt<sup>2</sup> = P<sub>a</sub> = P<sub>m</sub> − P<sub>e</sub>, where M is the angular momentum and δ the rotor (power) angle.<br>In per-unit form: (2H/ω<sub>s</sub>) d<sup>2</sup>δ/dt<sup>2</sup> = P<sub>m</sub> − P<sub>e</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 100 MVA synchronous generator has an inertia constant H of 5 MJ/MVA. The kinetic energy stored in its rotor at synchronous speed is",
     "options": [
      "20 MJ",
      "50 MJ",
      "500 MJ",
      "2500 MJ"
     ],
     "answer": 2,
     "explanation": "H = kinetic energy stored at synchronous speed/MVA rating.<br>Stored energy = H × G = 5 × 100 = 500 MJ."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 200 MVA generator has an inertia constant of 4 MJ/MVA on its own rating. Its inertia constant on a base of 100 MVA is",
     "options": [
      "8 MJ/MVA",
      "2 MJ/MVA",
      "4 MJ/MVA",
      "16 MJ/MVA"
     ],
     "answer": 0,
     "explanation": "The stored energy is fixed: H<sub>old</sub> × MVA<sub>old</sub> = H<sub>new</sub> × MVA<sub>new</sub>.<br>H<sub>new</sub> = 4 × 200/100 = 8 MJ/MVA.<br>(Stored energy = 800 MJ in both cases.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The power-angle curve of a machine connected to an infinite bus is shown in the figure. A fault reduces the electrical output to zero until it is cleared at the angle δ<sub>c</sub>, and the rotor swings up to δ<sub>m</sub>. According to the equal area criterion, the system is stable if",
     "options": [
      "A<sub>1</sub> is greater than A<sub>2</sub>",
      "The accelerating area A<sub>1</sub> is equal to the decelerating area A<sub>2</sub>",
      "A<sub>1</sub> is zero",
      "A<sub>2</sub> is zero"
     ],
     "answer": 1,
     "explanation": "From δ<sub>0</sub> to δ<sub>c</sub> the output is zero, so P<sub>m</sub> &gt; P<sub>e</sub> and the rotor accelerates: area A<sub>1</sub> represents the kinetic energy gained.<br>After the fault is cleared P<sub>e</sub> &gt; P<sub>m</sub> and the rotor decelerates: area A<sub>2</sub> represents the kinetic energy given back.<br>The rotor stops swinging forward at δ<sub>m</sub>, where A<sub>2</sub> = A<sub>1</sub>. If an area A<sub>2</sub> equal to A<sub>1</sub> is available before the curve again falls below P<sub>m</sub>, the system is stable.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAmEAAAGYAQMAAAAwTqdEAAAABlBMVEX///8AAABVwtN+AAAJhUlEQVR42u1dv4skxxV+/aY9MxIrTdtGMIJmZxAOHK4Tc5jldmyUW/+BzwrkVIFBGwirEcK+UKkNxhsqVODIgek7LnBgoXVmg4PeQ+ATHKbXWnCv6J1WMDM73dX1ql69KsFa7opmZne+fa/q+9579aNrAYY2tKENbWhD+99qUR0CZbR78fknAdBw9+LLLCRakLZH+zEAJMHQXrrI03/+KhTan36Kz3/3x1BoCUQvwDoQ2mEGcbhRuAA4g9OADMEP37+jfAP4NCDaVVktVqFiSDUpjvJ1NURTpzYNypA4KFoSnr3B0F67w7ZFQdFWd9HTbWuyuzsKgToOQw7p1+IpwvLuMiS9wzod0Aa0AW1AG9AGtAFtQPs/QJs0TTi0UQXcFSEG2rsAEJWBastJU0PE9NVu270mhgahCGJb1OQAAIs6CNqs3oJmIdBOti4uygBo0a77R3WAURhfb1/cjAKgzf+ye7Us/D19b8+7yhutvRi/9vZ0fAWdxWo/tPn5/vV57uvpe+1YUvqi1eQbgaejq/a79z1tm3W6apH52ZZ00J498EP7WbcTEz9PK8OYONs2UtB+4oUWn3ffX2Q+aHOF/c9WPv12X/W88LHtPnRdW8890KJfKh80H3igYU/mjz3Q4l43/S2Tj8KiX0Xkctv6aPVSjna/98k6kXta6asvmW3Rs/5nj8Vo4wJAHcMLMdpUM4BlJkVLNN+sV1K0heaz9VKK9iPNZ00iZUhJFegS2/RF/WMhGmpD44UQ7UCr8DKT9dtCPxfJZbYtAPpamJqjCDpEEACAm0SGRnDhoQgtIormJ6JRoHLnoci2mEC7FKFNCSpUmcTTBVU35RLbKDRjTEIz3XrsNcckdKSbmXDoSDcz4UjbyInLUwEakoVfJGDIhKTVLHNHm9GrLbm7pzRaLeg3Wtwm+lJox+Q3GCk1JQiSaU5+nDrbZlohe+KMptDtAZO+BJpy+iRjx0ttvynkLXnEptC6dIs+ZtIXWeTNmPRFFnmnTPoih7zdEbbTNyWi28ZFTDtGnjrappK3ZNKXtU4ec6MvcqQQ/QfAYy1aIWg83i0BTc2xT4+m/P7BeLpiiQE55K2jasma0OjR1r3oXbDoq0dTfj3hRl/kxPG3DoqVy6m7lGBrpqTkDdqpk239OB7xxIC8sgF5YmDuQMXgEstTSxEyK6yFQE6h2aSz+WsnOQDMSgCAKIPRkvLUhrYRwz/OAOC/39+RsKBss511igoAgPkRAIwP2gOADCn0SxGqSESzFDL9CdSdtE42xIy++H2xzig062HrXV3+aAOLh5+/ASsKzbr0vxHDEQDAAQA05Rq+dUag2evkp/tuWG6/MD4n0FrCMpUckzMAiD5qM1eHFtOFRtWS1nUGJ2WzBICbIwPa1FoE7aaV21G4PREp23dWM0NhQJsxMaMcAEbN4TuoECEl4jjB3qgAgBNcAsweffu73xl98enppCAORNv3hpoEAB4hAFyukvLVf7+0pYrO05XdyYe3ngKkz42xl/sUQ7OJDlcHJjTObvoTYzZI1aGytMPbBZjot394zYQ2YqC9zM5ZMQMtYucsDnmJogt5cZq5iqxBS8CqBWrXGB3XxMyJCCXCIks4FAnLHJQ7Y8raXj5l2sY7pvKE62nBQXvKROPF9pKJxhGWRVqtUZgAg72EtFD46EzN9JSZsVY8NN6xKP3sCJ1LQUagSZ1zDMXxRd5BY57bOCU8/dfHklIkp/rtI3eZEk9NIX9pliFU7P2ZnKUFffciywOuUFFVib2wNO9ajOcAi8ajZW3bor9DwDbuaOGY228FZxS4J/q0ORBF+Y/KgSgtLLVRFQEAmhZjr4DHXm0OjAFe/fknmcvOBhjXVDsnebgy1QsVWZGGGy5RKFNDn/x1lbrOsfQZFQVlqpXmqVNhSU4EUJRNqYyKomxK9YmKdhxztaB7nhbtJ3Mctj7RpTq28hwlRa+N6KnDbNJAJpQfpC+taLGDbZHV04mDbRqhovx58drq6Qz47NUkJJTKVPu7KJWp9pdRlpvN2wzpbTaN+Un0bZttpxbrKjMB0HE11TxHRddTB8aJLIpKaObcNncZhUsLWuy0tFDZbMucOi4zo7ldElFbbJs5oZF1aCp5wDuybFQt3a4fsHh67OZpYkZzvNrEMqaZ5z0hqIreIZL3ZY9y0Wtkj3LR6ybesoKckD2qoq8dhqUyasFRWP1sj7KCnJA9grn2dJM9SjO9tixHVfQu7G2Mnh67epqY0JzvMzKOaQae1wOhPtOPAOQr0hv2tiLzRPYoCxKiz0SyR73ox7IiH/WZnlkVXhs6oNVZL+Qi2aM63nEnmpi10HMB9Zm+Wopkj4ToM5HsUZ/pl+Czvp0CANzbvz8pRRRBfSdcrOYS2aN+6W3FjMNTGq1ldjEtJHN7JDI9M09/RttW7Nmb8dhrmMi3Xo6OfiEa01g7p79JmAV1RJvqHMh7mQT97oCrM0oLLwumDsoiHFLJ8YfSuf3WtmOBp8qUAWVzeiKIoGC9na4dUB1tl6oG1CU99KKbKnsULeRR82N0DhuMLe+UdywELAuEKJ4s6KYMKFi9txaQqduyIFU7oGvJZpwyoMpqR/Z2FYTiyYKudkDhCoFe9ugVQlTZo18I0as7dVzII3b6ULYsSCgIfbfsPtPbVoD/hTfoe6lOqUXb1Q2uWoj0hmbgH0TQ++7YTIfWCMF0Z9dShw1AzYHQnm3ie6eXOrSlEKzRjsKx1LZEhya+P/mhbhRKkLG3PZ/a21ZKbYs1aPJd/0KDhgWEuPfbq25QuwhV780rjRVrczGdiPutXTug9/XTtcbTRozWTp2oHv+NXQ+srDW2LQUHSPtfRb+6QemjADcVf9hHq0LeRp6WcrR7/ZuxPdDivqcFhAgi6H8ZH+67Dn1DCMDlvp63nPRjRHKo9t6iXxWy++4cQt1eWPemLl7nBpum2Z5S20bOWelp4GXS8tT7fxucQ7g2a4LeIXkdFO0ZhPQ06G2ZNzC0b1yrnbbBbFOQ8Z+1fOveG6Le4jfLHbe1E9M29XXmdvgyMu5oTi2TLTRWRVPm4b5myVlDOID+gWxte5v4/IHp2yPLnS+9MX2j/e4V5acvEqOA39N/PursFf0gM18ZePutA71tXV+OlJ9S21Ijqpy5aiM0asl5Zl556MfeOYS8qfj1kGh1ZTowUhieDLDqNFI3b3+zdsoyo7J9e+KJIq3Fr990vLHoA5NQx29+g+6yngZFe/41/BeboQ1taEMb2tD821e9o3pOgdzquwAAAABJRU5ErkJggg=="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A generator connected to an infinite bus has a maximum power transfer capability of 2.0 pu. If it delivers 1.0 pu, the rotor angle δ is",
     "options": [
      "60°",
      "45°",
      "90°",
      "30°"
     ],
     "answer": 3,
     "explanation": "P = P<sub>max</sub> sin δ. sin δ = P/P<sub>max</sub> = 1.0/2.0 = 0.5.<br>δ = 30°."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The frequency of a power system is controlled by",
     "options": [
      "Controlling the excitation of the generators",
      "Switching shunt capacitors",
      "Controlling the real power input to the generators through the governors",
      "Changing transformer taps"
     ],
     "answer": 2,
     "explanation": "The frequency depends on the balance between the real power generated and the real power demand (including losses).<br>If the load exceeds the generation, the machines slow down and the frequency falls. The speed governor then admits more steam or water to restore the balance.<br>This is load-frequency control (the P–f loop)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The voltage at a bus of a power system is controlled mainly by controlling the",
     "options": [
      "Reactive power flow",
      "Real power flow",
      "System frequency",
      "Prime mover input"
     ],
     "answer": 0,
     "explanation": "The voltage drop in a line of high X/R ratio is approximately QX/V, so the bus voltage depends mainly on the reactive power flow.<br>It is controlled by generator excitation (AVR), tap-changing transformers, shunt capacitors and reactors, synchronous condensers and static VAR compensators (the Q–V loop)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 200 MW generator operating at 50 Hz has a speed regulation (droop) of 4%. If the load on it increases by 50 MW, the steady-state frequency, with no change in the speed-changer setting, becomes",
     "options": [
      "49 Hz",
      "49.5 Hz",
      "48 Hz",
      "50.5 Hz"
     ],
     "answer": 1,
     "explanation": "A droop of 4% means that a load change of 100% (200 MW) changes the frequency by 4% of 50 Hz = 2 Hz.<br>Frequency drop for 50 MW = 2 × 50/200 = 0.5 Hz.<br>New frequency = 50 − 0.5 = 49.5 Hz."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the automatic generation control of an interconnected power system, the area control error (ACE) is given by",
     "options": [
      "ΔP<sub>tie</sub> only",
      "Δf only",
      "ΔP<sub>tie</sub> − Δf",
      "ΔP<sub>tie</sub> + BΔf"
     ],
     "answer": 3,
     "explanation": "In tie-line bias control each area tries to correct both its tie-line power deviation and the frequency deviation.<br>ACE = ΔP<sub>tie</sub> + BΔf, where B is the frequency bias factor of the area.<br>The integral of the ACE is used to change the speed-changer settings until the ACE becomes zero, so each area absorbs its own load changes."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The velocity of propagation of a travelling wave in a cable whose insulation has a relative permittivity of 4 is",
     "options": [
      "3 × 10<sup>8</sup> m/s",
      "0.75 × 10<sup>8</sup> m/s",
      "1.5 × 10<sup>8</sup> m/s",
      "6 × 10<sup>8</sup> m/s"
     ],
     "answer": 2,
     "explanation": "v = 1/√(LC) = c/√(ε<sub>r</sub>μ<sub>r</sub>), with μ<sub>r</sub> = 1. v = 3 × 10<sup>8</sup>/√4 = 1.5 × 10<sup>8</sup> m/s.<br>(On an overhead line ε<sub>r</sub> = 1, so the velocity is 3 × 10<sup>8</sup> m/s.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When a travelling voltage wave reaches the open-circuited end of a transmission line,",
     "options": [
      "The voltage at the end becomes double the incident voltage",
      "The voltage at the end becomes zero",
      "The current at the end becomes double the incident current",
      "The wave is completely absorbed"
     ],
     "answer": 0,
     "explanation": "At an open end the current must be zero, so the current wave is reflected with a change of sign and the voltage wave is reflected without a change of sign.<br>Voltage at the end = incident + reflected = 2V.<br>(At a short-circuited end the voltage is zero and the current is doubled.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A surge of 100 kV travels along an overhead line of surge impedance 400 Ω and enters a cable of surge impedance 50 Ω. The voltage transmitted into the cable is approximately",
     "options": [
      "11.1 kV",
      "22.2 kV",
      "88.9 kV",
      "177.8 kV"
     ],
     "answer": 1,
     "explanation": "Transmitted (refracted) voltage = 2Z<sub>2</sub>V/(Z<sub>1</sub> + Z<sub>2</sub>).<br>V<sub>t</sub> = (2 × 50 × 100)/(400 + 50) = 10000/450 = 22.2 kV.<br>(Reflected voltage = (Z<sub>2</sub> − Z<sub>1</sub>)V/(Z<sub>1</sub> + Z<sub>2</sub>) = −77.8 kV.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Overhead transmission lines are protected against direct lightning strokes by",
     "options": [
      "Circuit breakers",
      "Fuses",
      "Surge absorbers",
      "Overhead ground (earth) wires"
     ],
     "answer": 3,
     "explanation": "Ground wires are run above the phase conductors and earthed at every tower. They intercept the direct strokes and conduct the lightning current to earth, shielding the phase conductors.<br>Substation equipment is protected against the travelling surges by lightning (surge) arresters placed close to the equipment."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The protection provided for an alternator against the failure of its prime mover is the",
     "options": [
      "Over-voltage relay",
      "Negative phase sequence relay",
      "Reverse power relay",
      "Differential relay"
     ],
     "answer": 2,
     "explanation": "If the prime mover fails, the alternator continues to run as a synchronous motor, drawing power from the bus-bars.<br>The direction of power flow is reversed. A reverse power (directional power) relay detects this and trips the machine, preventing damage to the turbine."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a circuit, the inductance and the capacitance up to the circuit breaker are 1 H and 0.01 μF respectively. The value of the resistance to be connected across the breaker contacts to give critical damping of the restriking voltage is",
     "options": [
      "5 kΩ",
      "10 kΩ",
      "20 kΩ",
      "2.5 kΩ"
     ],
     "answer": 0,
     "explanation": "For critical damping of the restriking voltage, R = 0.5√(L/C).<br>√(L/C) = √(1/(0.01 × 10<sup>−6</sup>)) = √(10<sup>8</sup>) = 10<sup>4</sup> Ω.<br>R = 0.5 × 10<sup>4</sup> = 5000 Ω = 5 kΩ.<br>With R equal to or less than this value the restriking voltage transient is non-oscillatory."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Current chopping in a circuit breaker",
     "options": [
      "Occurs while interrupting heavy short-circuit currents",
      "Occurs while interrupting small inductive currents and produces high over-voltages",
      "Reduces the restriking voltage to zero",
      "Occurs only in oil circuit breakers"
     ],
     "answer": 1,
     "explanation": "When a breaker with a powerful arc-quenching action (air-blast or vacuum) interrupts a small inductive current, such as a transformer magnetising current, the arc is extinguished before the natural current zero.<br>The energy ½Li<sup>2</sup> trapped in the inductance is transferred to the stray capacitance, giving a prospective voltage i√(L/C), which can be several times the system voltage."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Consider the following statements about SF<sub>6</sub> gas used in circuit breakers :<br>1. It is an electronegative gas.<br>2. Its dielectric strength is higher than that of air.<br>3. It is highly inflammable.<br>Which of the statements given above are correct?",
     "options": [
      "1 only",
      "2 and 3 only",
      "1, 2 and 3",
      "1 and 2 only"
     ],
     "answer": 3,
     "explanation": "Statement 1 is correct: SF<sub>6</sub> is strongly electronegative; it captures free electrons to form heavy negative ions, which gives excellent arc-quenching.<br>Statement 2 is correct: its dielectric strength is about 2.5 times that of air at atmospheric pressure and rises with pressure.<br>Statement 3 is wrong: SF<sub>6</sub> is non-inflammable, chemically inert, non-toxic, colourless and odourless."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The type of circuit breaker generally preferred for EHV systems of 400 kV and above is the",
     "options": [
      "Miniature circuit breaker",
      "Air-break circuit breaker",
      "SF<sub>6</sub> circuit breaker",
      "Bulk oil circuit breaker"
     ],
     "answer": 2,
     "explanation": "SF<sub>6</sub> breakers have a very high interrupting capacity, a short arcing time, no fire risk and little maintenance, and they are compact (also used in gas-insulated substations).<br>They are the standard choice at 132 kV and above. Vacuum circuit breakers are preferred at 11 kV and 33 kV."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A three-phase circuit breaker is rated 1000 MVA, 33 kV. Its symmetrical breaking current is approximately",
     "options": [
      "17.5 kA",
      "30.3 kA",
      "10.1 kA",
      "52.5 kA"
     ],
     "answer": 0,
     "explanation": "Breaking capacity (MVA) = √3 × rated voltage (kV) × symmetrical breaking current (kA).<br>I = 1000/(√3 × 33) = 1000/57.16 = 17.5 kA.<br>(The making current is 2.55 × 17.5 = 44.6 kA peak.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The scheme most commonly used for the protection of bus-bars is",
     "options": [
      "Distance protection",
      "Differential (circulating current) protection",
      "Buchholz protection",
      "Thermal overload protection"
     ],
     "answer": 1,
     "explanation": "In bus-bar differential protection the secondaries of the CTs on all the incoming and outgoing circuits are connected in parallel.<br>For a healthy bus or an external fault the sum of the currents entering the bus is zero and the relay does not operate. For a bus fault the sum is not zero and the relay trips all the breakers connected to the bus."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An over-current relay with a current setting of 125% is connected to a 400/5 A current transformer. For a fault current of 2000 A, the plug setting multiplier is",
     "options": [
      "2",
      "5",
      "3.2",
      "4"
     ],
     "answer": 3,
     "explanation": "Relay coil current = fault current/CT ratio = 2000 × 5/400 = 25 A.<br>Pick-up current = current setting × rated CT secondary current = 1.25 × 5 = 6.25 A.<br>Plug setting multiplier = relay current/pick-up current = 25/6.25 = 4."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "On the R-X diagram, the characteristic of a mho relay is a",
     "options": [
      "Straight line parallel to the R-axis",
      "Circle with its centre at the origin",
      "Circle passing through the origin",
      "Straight line through the origin"
     ],
     "answer": 2,
     "explanation": "Mho (admittance) relay: a circle passing through the origin; it is inherently directional.<br>Impedance relay: a circle with its centre at the origin; it is non-directional.<br>Reactance relay: a straight line parallel to the R-axis."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The distance relay preferred for the protection of short transmission lines, because it is unaffected by arc resistance, is the",
     "options": [
      "Reactance relay",
      "Impedance relay",
      "Mho relay",
      "Over-current relay"
     ],
     "answer": 0,
     "explanation": "A reactance relay measures only the reactive component of the impedance, so fault arc resistance does not affect its reach.<br>Arc resistance is significant compared with the impedance of a short line, so reactance relays are used for short lines. Impedance relays are used for medium lines and mho relays for long lines."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The restraining (bias) coil of a percentage differential relay is provided to",
     "options": [
      "Speed up the operation of the relay",
      "Prevent maloperation on heavy through (external) faults due to CT errors",
      "Increase the sensitivity for internal faults",
      "Measure the fault current"
     ],
     "answer": 1,
     "explanation": "During heavy external faults the CTs on the two sides may saturate unequally, giving a spill current through the operating coil.<br>The restraining coil carries the through current and produces a restraining torque proportional to it, so the relay operates only when the differential current exceeds a fixed percentage of the through current."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The protection scheme shown in the figure, in which the relay R is connected across the pilot wires joining two identical current transformers, is",
     "options": [
      "Distance protection",
      "Over-current protection",
      "Earth-leakage protection by core-balance CT",
      "Differential (circulating current) protection"
     ],
     "answer": 3,
     "explanation": "Identical CTs at the two ends of the protected equipment are connected by pilot wires so that their secondary currents circulate round the loop.<br>Under normal conditions or an external fault the current entering equals the current leaving, and no current flows through the relay connected across the equipotential points.<br>For an internal fault the two currents differ and the difference flows through the relay, which trips. This is the Merz-Price circulating current (differential) scheme.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAuoAAAEiAQMAAACV+mWhAAAABlBMVEX///8AAABVwtN+AAAEtElEQVR42u2cMWwbVRjH/+98qi/gxqZC4lAtchQhdbQAVR06XMXA0gFlQl2IxApS6EAbKcIvJYKOWZDYysDQCbVzJThAKhmzMCGRq2tQWfA1DLHN+R5DnNbOnev3LvcFp3z/LXfPv3z+v+999+783gEsFovFYrEoJaY3KcXZx3vO9M9aGcfU94l5nM1tpYcXa631sQNrIlPeWKOLH/+oh7fkgQNSx+RA1xwbS+bmWLitaY7KlSNSu2sLTMgR/HKR/CCFrxSJP5/Cl2SB+BNp75eKND9I4ev73ZLna0h//O/GMMlTVSXOE+2TkVKNAADz6cTcizrJE7zypxal/bDVF9FYxZzQ3h3/9E/dUetVlMJHEwqyFv5Az6p0124UmDlDs+yRI2sF4vupvN/RTelQo9Fm6sikvt/3vinHh59rVtKCKQHd8Q2sz1WQ7bHOQr5L+dFq3/vGrzdvLlS3F6rhdO9Hvq62Hr1QP7Xy0akVSWKOiKVGAuTGz/vIMYHQ9waQJyVOXiPLHLkD7Dizk5izg7/0Yudu5+rdztUNkmFlcjkZGVbVKN8tRllN/5wF1Gaj5uQx53+TmIx/lvFLMxZ9nlHr0IzaGqX35Z8f1B90k+5q89xhvHCxBGmlzal8+Gblg8rb7r1Xv0qbU0ENvtCMXhjOJAHAw9eW1MLX4Jt77Gh6b0NmNi4Nb3vfyP4HvtDDW8KBl9FysD7pvmNoZ83WwQvrm8qGcQ6uXbE2HZ0ZchzXOhdDw9GcfLoZe399poFPVLcfPkwT/gmfe373y84v3y2ey7rZudCLtJ4WuNcQlj7PKgqN8fowlvd1LIsfpNawevI4Rh8PAELOcr33ketJj645T5lGHQNzGF+sbIPHGyjm14ejjX4gOHMYz3jGM57xjGc84xnPeMYznvGMZzzjGc94xjN+qAVJiS+Fq5T4er9EiX+/7AR0eHEF/QYd3tqCukSHt32gRYd/CcCfdPhXAMSSDP8WgMQnw0cAlEeGl4DhamUT/N4K4YAs+gAAHCr83iqKNhXefty/JHh1FFerPhXeoY0+0d2hldecsgrMdl6YrY3qtzw6c2JA1Y71NEqarbQwxycFRC9UhsK9c82MU38rpVSiswjYfThpb2HPEaHyRHKYTYtPWernQqgga6HJ5K1ght63yUuaVcD6nEnm3A+zl+sUZA7lqLVpR20E4AZlR1nuPbPvYBuFMnAMr7gm0XdBOs85uOWvYPyAuN5L452m5jMFugm4Dzze2kowCfSM55hGGzKWASAkK2mbursM8+HbAKyAzJx5AFWQmdOTk/CFmBP7wGWQmYMuRERnDt7B/BZAdoHbUmZ3D4bR76AHwuhVuQ9+TMp4xjOe8YxnPCF+jhbfkKR436f13sMh5zlTNrtnnx3YutHnuneKi0m0Znish1VYzPsAYPbqLxT6OigWi8VisVisZ0sXKCeB1Ufvmk+k9PG7Z0mtOeFWzBehWP/NG7MyWlZWeqfbzW+D1xbuU0Sf4Mxl3Hiv9XqLxBwPQLKOXRrvxS0AqPl6Ly0yxisPCqoLvPwH1WpSYBFo/06XmEIa/SBsil8FcIYCP3d98bdPEM6d3T7N1Z3FYrFYLNYx0L+UCySNpkCgzAAAAABJRU5ErkJggg=="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Carrier current protection is used for the protection of",
     "options": [
      "Alternators",
      "Power transformers",
      "EHV transmission lines",
      "Induction motors"
     ],
     "answer": 2,
     "explanation": "A high-frequency carrier signal (50 to 500 kHz) is transmitted over the power line itself, through coupling capacitors, to compare conditions at the two ends of the line.<br>Line traps confine the carrier to the protected section. The scheme gives fast, simultaneous tripping at both ends for faults anywhere on the line."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Match List I (relay) with List II (equipment protected) and select the correct answer :<br>List I : (a) Buchholz relay<br>(b) Negative phase sequence relay<br>(c) Distance relay<br>(d) Thermal overload relay<br>List II :<br>1. Transmission line<br>2. Induction motor<br>3. Oil-immersed transformer<br>4. Alternator",
     "options": [
      "a-3, b-4, c-1, d-2",
      "a-4, b-3, c-1, d-2",
      "a-3, b-1, c-4, d-2",
      "a-2, b-4, c-1, d-3"
     ],
     "answer": 0,
     "explanation": "Buchholz relay: a gas-actuated relay for oil-immersed transformers with a conservator (a-3).<br>Negative phase sequence relay: protects an alternator against unbalanced loading, which overheats the rotor (b-4).<br>Distance relay: protection of transmission lines (c-1).<br>Thermal overload relay: protection of induction motors against sustained overload (d-2)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the differential protection of a power transformer, harmonic restraint is provided to prevent maloperation due to",
     "options": [
      "External faults",
      "Magnetising inrush current",
      "Over-voltage",
      "Tap changing"
     ],
     "answer": 1,
     "explanation": "When a transformer is energised, a large magnetising inrush current flows in the primary only, which looks like an internal fault to the differential relay.<br>The inrush current is rich in second harmonic (the fault current is not). The second-harmonic component is filtered out and used to restrain the relay."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A uniformly loaded distributor of total current I and total resistance R is fed at both ends at the same voltage. Compared with feeding it at one end only, the maximum voltage drop is",
     "options": [
      "The same",
      "One-half",
      "Twice",
      "One-fourth"
     ],
     "answer": 3,
     "explanation": "Fed at one end: maximum drop (at the far end) = IR/2.<br>Fed at both ends at equal voltages: maximum drop (at the mid-point) = IR/8.<br>Ratio = (IR/8)/(IR/2) = 1/4."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The secondary distribution system commonly used in India is",
     "options": [
      "Three-phase, three-wire, 11 kV",
      "Single-phase, two-wire, 110 V",
      "Three-phase, four-wire, 415/240 V",
      "Two-phase, three-wire, 230 V"
     ],
     "answer": 2,
     "explanation": "Primary distribution is three-phase, three-wire at 11 kV (or 33 kV).<br>Distribution transformers (delta/star) step it down to 415 V between lines and 240 V between line and neutral.<br>The three-phase, four-wire system supplies three-phase loads at 415 V and single-phase loads at 240 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A two-wire DC distributor AD is fed at A at 250 V and supplies loads of 40 A at C and 20 A at D, as shown in the figure. The resistances marked are the go-and-return resistances of the sections. The voltage at D is",
     "options": [
      "240 V",
      "244 V",
      "246 V",
      "238 V"
     ],
     "answer": 0,
     "explanation": "Current in section AC = 40 + 20 = 60 A.<br>Drop in AC = 60 × 0.1 = 6 V.<br>Current in section CD = 20 A.<br>Drop in CD = 20 × 0.2 = 4 V.<br>Voltage at D = 250 − (6 + 4) = 240 V. (Voltage at C = 244 V.)",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAugAAACgAQMAAABkAAv7AAAABlBMVEX///8AAABVwtN+AAAC7klEQVR42u2aMW/TQBTH/3d24ggiHHWKREU8hgkPDCBVwqxMjB3zEZhRhU5CAgY+TCbmQ2IrQhUTE7p06lS5qGpNldgMTcEBx+98xBVI7780ql5+93z3/N7LswEWi8VisVis35TSJoFqk/4oI02KahORWTgwJE22d35+lJu/PBxW0+k9FTb4k0q6/GDhWNbkSsv0wsLc2ECV676j0eWV6f7hptcp03O0Sb85azMR9EPSxNM0Zjuo9H1OfzOPerRRr5I+yFSL+26hYmBhFFbSbW7DNxb4O5X/3RuZjWTgFCwWi3WNCkweqhdhS3T/QT7UQx/AhDbuWgBXqqM/VLHe9u261BFdvry0XD3mAFTaA6SFY1FC78UfdTWyKdkAkER00fZ/LbT8e7F1BF8UNqWVtFis+J7tNe1tm/QE0Y3yepumxwsAg7bok2XPPS8EKfWeNCl1az4gNGDyBMgtmmAtaJuV8JPCi7XQdidrkTCEKe9MJ/OOLuPMogM9twhZs3o3nZ1r6H8hoTbLYrJVX5jO9P+HPkIXYf2PIJGGWuRO9C3Vw91xvXPj79Nux4keY4zstL67AHSRKxd6gQPExM6mWV3qqT3VhD52/8rOLWayv+lBpP3AYu0MUTjTB2StTeT6yiOb9LOVmmTu9+pRn6rReiGdIhIaONslugup8n0n3wWA+5+JcxEInjtF5MEtYGenvt0V+2nwWtXeDWt0rB4+JkIm//KVOw6mM53pTGc605nOdKYznelMvzaJIgVeGjyrsRkVCMweAoe3FQAI7ylltNh94rYzKWSXnnzMNKCc9r2AQVT/WtYcc0gH3xUgKc/z5RTAwXcDHxCn9DQqTJrTtcWbZXMgu1ykse/a5unI1bk4nOoAkN+IB0IxcC9qTjdAAhQ9Ygw4AWYuEakwmmRUyAhdOKWCEMDb2Pfqn2ZJ8QpJXD/9WZcKLkirzskn5xy5mN7ua2K0+k5MP6Ll2ZLXNAVbPMc0BiwWi8VisTauH8I8t6YNUsDmAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a deregulated (restructured) power system, the entity responsible for the secure and reliable operation of the grid, independent of the market participants, is the",
     "options": [
      "Generating company",
      "Independent system operator",
      "Distribution company",
      "Retail supplier"
     ],
     "answer": 1,
     "explanation": "Deregulation unbundles the vertically integrated utility into separate generation, transmission and distribution companies and introduces competition in generation and supply.<br>The independent system operator (ISO) controls the grid, provides open access to the transmission network without discrimination, schedules transactions and maintains security. It does not own generation."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The statutory body set up under the Energy Conservation Act, 2001 to promote energy efficiency in India is the",
     "options": [
      "Central Electricity Authority",
      "Central Electricity Regulatory Commission",
      "Power Grid Corporation of India",
      "Bureau of Energy Efficiency"
     ],
     "answer": 3,
     "explanation": "The Bureau of Energy Efficiency (BEE) was established in March 2002 under the Energy Conservation Act, 2001.<br>Its functions include standards and labelling of appliances (star rating), energy conservation building codes, and certification of energy managers and energy auditors."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An energy audit recommends replacing a set of motors at a cost of Rs. 60,000. The replacement saves Rs. 20,000 per year in energy cost. The simple payback period is",
     "options": [
      "2 years",
      "4 years",
      "3 years",
      "6 years"
     ],
     "answer": 2,
     "explanation": "An energy audit is the verification, monitoring and analysis of the use of energy, with a report recommending measures to improve efficiency along with their cost-benefit analysis.<br>Simple payback period = investment/annual saving.<br>Payback period = 60000/20000 = 3 years."
    }
   ]
  }
 ]
};
