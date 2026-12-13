// TNPSC AE (Electrical) – Analog and Digital Electronics. Converted from the author's question paper and solution bank PDFs.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-electronics-01"] = {
 "id": "tnpsc-ae-electronics-01",
 "exam": "TNPSC AE",
 "title": "Analog and Digital Electronics – Test 1",
 "duration": 90,
 "negativeFraction": 0,
 "answerNotKnown": true,
 "instructions": [
  "100 questions on Analog and Digital Electronics, covering diodes, transistors, amplifiers, op-amps, the 555 timer, logic gates, K-maps, MUX and memories. 90 minutes.",
  "Electronics rewards regular practice. Each circuit you solve today makes the next one faster.",
  "Each question carries 1½ marks (150 marks in all) and has five options, (A) to (E). Choose (E) Answer not known only if you really cannot work it out. There is no negative marking.",
  "The timer keeps running even if you close the page. The test submits itself when the time is over.",
  "After you submit, read the solutions carefully — they explain every step and turn each question into quick revision."
],
 "sections": [
  {
   "name": "Analog and Digital Electronics",
   "questions": [
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "At absolute zero temperature, an intrinsic semiconductor behaves as",
     "options": [
      "A perfect insulator",
      "A good conductor",
      "A superconductor",
      "An n-type semiconductor"
     ],
     "answer": 0,
     "explanation": "At 0 K all the valence electrons are bound in covalent bonds; the valence band is completely full and the conduction band completely empty.<br>With no free carriers the material cannot conduct, so it behaves as an insulator. As the temperature rises, bonds break and electron-hole pairs are generated, so the conductivity increases."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When a trivalent impurity such as boron is added to pure silicon, the resulting material is",
     "options": [
      "An n-type semiconductor with electrons as majority carriers",
      "A p-type semiconductor with holes as majority carriers",
      "An intrinsic semiconductor",
      "An insulator"
     ],
     "answer": 1,
     "explanation": "A trivalent (acceptor) atom has three valence electrons, one short of the four needed for covalent bonding with silicon.<br>Each impurity atom therefore creates a hole. Holes become the majority carriers and electrons the minority carriers: a p-type semiconductor.<br>(A pentavalent donor impurity such as phosphorus gives n-type material.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The mobility of charge carriers in a semiconductor is expressed in",
     "options": [
      "V/m",
      "A/m<sup>2</sup>",
      "m/s",
      "m<sup>2</sup>/V·s"
     ],
     "answer": 3,
     "explanation": "Mobility μ = drift velocity/electric field intensity.<br>Unit = (m/s)/(V/m) = m<sup>2</sup>/V·s.<br>(It is often quoted in cm<sup>2</sup>/V·s.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The barrier potential of a silicon PN junction at room temperature is approximately",
     "options": [
      "0.1 V",
      "0.3 V",
      "0.7 V",
      "1.5 V"
     ],
     "answer": 2,
     "explanation": "The barrier (cut-in) potential is the potential difference across the depletion layer. It is about 0.7 V for silicon and about 0.3 V for germanium at 25 °C.<br>It falls by about 2 mV for every 1 °C rise in temperature."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The reverse saturation current of a PN junction diode approximately doubles for every",
     "options": [
      "10 °C rise in temperature",
      "1 °C rise in temperature",
      "100 °C rise in temperature",
      "10 V rise in reverse voltage"
     ],
     "answer": 0,
     "explanation": "The reverse saturation current is due to thermally generated minority carriers. It approximately doubles for every 10 °C rise in temperature: I<sub>02</sub> = I<sub>01</sub> × 2<sup>(T₂ − T₁)/10</sup>. It is nearly independent of the reverse voltage (below breakdown)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A silicon diode carries a forward current of 2 mA at room temperature. Taking the thermal voltage as 26 mV and η = 1, its dynamic (AC) resistance is",
     "options": [
      "26 Ω",
      "13 Ω",
      "52 Ω",
      "0.077 Ω"
     ],
     "answer": 1,
     "explanation": "Dynamic resistance r<sub>d</sub> = ηV<sub>T</sub>/I.<br>r<sub>d</sub> = (1 × 26 mV)/(2 mA) = 13 Ω."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a bipolar junction transistor, the emitter region is",
     "options": [
      "Lightly doped",
      "Moderately doped",
      "Undoped",
      "Heavily doped"
     ],
     "answer": 3,
     "explanation": "The emitter is heavily doped so that it can inject a large number of carriers into the base. The base is very thin and lightly doped, so that few carriers recombine there. The collector is moderately doped and is the largest region, to dissipate heat."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of depletion layers in a transistor is",
     "options": [
      "One",
      "Three",
      "Two",
      "Four"
     ],
     "answer": 2,
     "explanation": "A transistor has two PN junctions: the emitter-base junction and the collector-base junction.<br>Each junction has its own depletion layer, so there are two depletion layers."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transistor has a current gain β of 150. If the base current is 40 μA, the collector current is",
     "options": [
      "6 mA",
      "3.75 mA",
      "0.27 mA",
      "60 mA"
     ],
     "answer": 0,
     "explanation": "I<sub>C</sub> = βI<sub>B</sub>.<br>I<sub>C</sub> = 150 × 40 × 10<sup>−6</sup> = 6 × 10<sup>−3</sup> A = 6 mA."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the common-base current gain α of a transistor is 0.98, its common-emitter current gain β is",
     "options": [
      "0.495",
      "49",
      "50",
      "98"
     ],
     "answer": 1,
     "explanation": "β = α/(1 − α).<br>β = 0.98/(1 − 0.98) = 0.98/0.02 = 49."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The transistor configuration having the highest input impedance and the lowest output impedance is the",
     "options": [
      "Common-base configuration",
      "Common-emitter configuration",
      "Both CB and CE equally",
      "Common-collector configuration"
     ],
     "answer": 3,
     "explanation": "Common collector (emitter follower): very high input impedance, very low output impedance, voltage gain nearly unity. It is used as a buffer for impedance matching. Common base: very low input impedance and very high output impedance.<br>Common emitter: medium input and output impedances, with high voltage and current gain."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transistor has I<sub>CBO</sub> = 2 μA and β = 99. Its leakage current I<sub>CEO</sub> is",
     "options": [
      "2 μA",
      "198 μA",
      "200 μA",
      "0.02 μA"
     ],
     "answer": 2,
     "explanation": "I<sub>CEO</sub> = (1 + β) I<sub>CBO</sub>.<br>I<sub>CEO</sub> = (1 + 99) × 2 μA = 200 μA.<br>The leakage current is due to the minority carriers and increases rapidly with temperature."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A field effect transistor is a",
     "options": [
      "Voltage-controlled, unipolar device",
      "Current-controlled, bipolar device",
      "Current-controlled, unipolar device",
      "Voltage-controlled, bipolar device"
     ],
     "answer": 0,
     "explanation": "In an FET the drain current is controlled by the electric field produced by the gate-source voltage; the gate draws practically no current.<br>Conduction is by majority carriers only (electrons in an n-channel, holes in a p-channel), so it is unipolar.<br>A BJT is a current-controlled, bipolar device."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An n-channel JFET has I<sub>DSS</sub> = 8 mA and V<sub>P</sub> = −4 V. The drain current at V<sub>GS</sub> = −2 V is",
     "options": [
      "4 mA",
      "2 mA",
      "6 mA",
      "1 mA"
     ],
     "answer": 1,
     "explanation": "Shockley's equation: I<sub>D</sub> = I<sub>DSS</sub>(1 − V<sub>GS</sub>/V<sub>P</sub>)<sup>2</sup>.<br>I<sub>D</sub> = 8 × (1 − (−2)/(−4))<sup>2</sup> = 8 × (1 − 0.5)<sup>2</sup> = 8 × 0.25 = 2 mA."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The very high input resistance of a MOSFET is due to",
     "options": [
      "The reverse-biased gate junction",
      "The heavily doped source",
      "The lightly doped substrate",
      "The insulating silicon dioxide layer between the gate and the channel"
     ],
     "answer": 3,
     "explanation": "In a MOSFET the gate is separated from the channel by a thin layer of SiO<sub>2</sub>, an insulator, so the input resistance is of the order of 10<sup>10</sup> to 10<sup>15</sup> Ω.<br>(In a JFET the input resistance is that of a reverse-biased PN junction, about 10<sup>8</sup> to 10<sup>9</sup> Ω.)<br>An enhancement MOSFET has no channel at V<sub>GS</sub> = 0; a depletion MOSFET has."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a JFET with I<sub>DSS</sub> = 8 mA and V<sub>P</sub> = −4 V, the transconductance at V<sub>GS</sub> = 0 is",
     "options": [
      "2 mS",
      "1 mS",
      "4 mS",
      "32 mS"
     ],
     "answer": 2,
     "explanation": "g<sub>m0</sub> = 2I<sub>DSS</sub>/|V<sub>P</sub>|.<br>g<sub>m0</sub> = (2 × 8 mA)/4 V = 4 mS.<br>At any other gate voltage, g<sub>m</sub> = g<sub>m0</sub>(1 − V<sub>GS</sub>/V<sub>P</sub>)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A Zener diode is normally operated in the",
     "options": [
      "Reverse breakdown region",
      "Forward-biased region",
      "Reverse-biased region below breakdown",
      "Unbiased condition"
     ],
     "answer": 0,
     "explanation": "In the reverse breakdown region the voltage across the Zener diode remains practically constant at V<sub>Z</sub> over a wide range of current.<br>This property is used for voltage regulation and as a voltage reference. In forward bias it behaves like an ordinary diode."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the Zener regulator shown in the figure, the current through the Zener diode is",
     "options": [
      "20 mA",
      "10 mA",
      "30 mA",
      "5 mA"
     ],
     "answer": 1,
     "explanation": "The Zener diode is in breakdown, so the load voltage = V<sub>Z</sub> = 10 V.<br>Current through R<sub>S</sub>: I<sub>S</sub> = (V<sub>i</sub> − V<sub>Z</sub>)/R<sub>S</sub> = (20 − 10)/500 = 20 mA.<br>Load current I<sub>L</sub> = V<sub>Z</sub>/R<sub>L</sub> = 10/1000 = 10 mA.<br>Zener current I<sub>Z</sub> = I<sub>S</sub> − I<sub>L</sub> = 20 − 10 = 10 mA.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAx0AAAE1CAIAAAANmxq2AAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3deVzU1f7H8cOOoriCg4q5BQmCVhbumWuoD/Vqi6KGXC0tlfpJt9QWt/S2mopraXovCmaW96eAS95yw9wXUFGDAFeuIIoryMD8/jiPO4/5DTCyHGaY4fX8w8d3zhy+8xnE8c0553u+djqdTgAAAKDS7C1dAAAAgI0gVwEAAKhBrgIAAFCDXAUAAKAGuQoAAEANchUAAIAa5CoAAAA1yFUAAABqkKsAAADUIFcBAACoQa4CAABQg1wFAACgBrkKAABADXIVAACAGuQqAAAANchVAAAAapCrAAAA1CBXAQAAqEGuAgAAUINcBQAAoAa5CgAAQA1yFQAAgBrkKgAAADXIVQAAAGo4WroA1DiFhYVRUVHF252dnevXr+/r69umTRvzV2Vkx44dmZmZxdvbt2/fqVMnw5a7d+9u3rz51KlTQoiOHTu+8sorderUKf6FJ06c2Lp1a2ZmZpMmTYYOHfrMM8+UvZgHDx4cPXo0MTExJycnLy/P3d3d29u7U6dOTz31VDnfFgCgatnpdDpL14CapaioaMOGDRcvXvziiy8ePXrk6+vbvHlznU53586dixcv3rlz58knn/z0009fffVVCxbZq1evvXv3Fm+PiIj46quv9A9Pnz49ZMiQBg0aTJw4MS8vb8mSJUKI2NhYf39/w6969913ly1bNmXKlMDAwH379q1bt87oPKW5c+fOJ598snbtWhcXl+DgYF9f31q1amVnZx8+fPi3334LCAiYPXv2sGHDKv12AQBqkKtgMfXr18/NzY2MjJwyZYpsKSgo+O6776ZOnVpUVBQTEzNy5EhL1darV6/GjRu3b9/eqL1r1679+/eXx/fv3/fz8xNCnD17Vo5RXb161c/Pr3HjxmfOnKlVq5bsFhkZGR4evnjx4vDwcNkSERGxcOHClStXTpw40UQN165d69mzZ2pq6tSpUz///HP9CaWkpKQRI0b88ccfM2bMWLBggYo3DQCoNB1gIfXq1RNCREZGGrWPGDFCCBEQEGCRqqQXXnghJibGdJ+FCxcKIebPn2/YKMPTkiVL5MO8vDxPT886derk5eXp+2RlZTk4OGg0mvz8fBPn79mzpxBi8ODBpXW4cOGCs7OzEGLz5s2Pf0sAgKrHunVUO926dRNCnD17trCw0NK1mLJp0ybx32r1+vbtK4TYuHGjfLhnz54bN2506tTJxcVF36dx48YdOnTIzMwscapR2r9//759+4QQH3zwQWl9fHx85CTgvHnzKvVOAACKsG4d1Y6MIM7Ozvb2Fc/9S5cuNd2hXbt2ffr0qfD58/Pzjx49KoRo27atYbtcWXX48OFHjx45Ozvv37+/eB/Z7cSJE/v27evXr1+J59+xY4cQwsXFJSgoyEQZPXv23LRp0+nTpzMzMzUaTYXfDgBACXIVqp3U1FQhRGBgoJ2dXYVPsnr1atMdhgwZUplclZqaKofTPDw8DNtluCksLExNTW3Xrt3FixeL99F3k8+WKD09XQjh6enp5ORkooxmzZrp+5OrAMDiyFWoXv7zn/+sX79eCDFjxozKnEdufFAZhw4dunTpUnZ2tlarbdiwYceOHfv166efzsvOzhZCODo6yhVOerVr13ZwcCgsLJQd5J9ubm5GJ3d3d9c/W6K8vDwhhOlQJf47tieEePjwYXneHACgSpCrYGHJyck7duzQ6XR37949ffr0999/f/Pmza+//tqy2wd07NjxwoULTk5OjRo1unv37oEDB2bNmuXh4bFu3bqXXnpJCPHgwQMhhFGokpydnR8+fHj//n0T3WSL7FMiLy8vYTJ4STdu3JAHTZs2LfObAwBUFXIVLGzLli1y+fb169dzcnI0Gk1KSkrLli0tW9WiRYuMWnbv3h0cHDxs2LDExEQfHx9HR0chRIkr62WjHGoqrZthnxL17t172bJld+7cOXPmTPHtHvQOHjwohGjWrJmvr2/Z3hkAoAqRq2BhM2fOlPtXHT16tEuXLpmZmXv27Bk3blwlT6t83Xrfvn2Dg4O3bdu2atWqr7/+Wm5YVVBQYNStqKjo0aNHQgjZQf4pWwzJab4Sd2aXhgwZ0rZt25SUlMjIyFWrVpXYJysr64cffhBCvPfee2V/IwCAqkOuQnXx3HPPhYeHf/PNN++++26fPn28vb2NOly9evWnn37KyMiwt7f38vLq3Llz165dSzvbypUrTb/csGHDyrtuvX379tu2bUtKShJCPPHEE0KIoqKi27dv169fX99HP3PXokULfbecnByjU2VlZen7lMjR0TE6Orp3797fffdd9+7dx44da9Th/v37ISEhubm5AwcO1O84CgCwLHIVqpF58+Zt2bIlPT19/PjxO3fuNLweMCoq6v333//73/8+fvz43Nzcn376KTw8/NixY6Wd6syZM8rLkzueyzEqLy+vhg0b5uTkXLt2zTBXXbp0SQjRoEEDuUBKbrtw7do1o1PJbnK79hIVFBQ899xz+/btCw0Nff3117ds2TJ69OhBgwa5urqmpKRs27YtMjLy0qVL77zzzhdffFFUVCSEqMy2FAAAJfggRjXi5uYm57x++eWXFStW6NuLiorefffdiIiIcePG+fn5denS5auvvqq6ldrHjh2Td/ozIu/E3Lp1a/lQbgEqh68Mv1YIod+VSh4Y9dHpdMePHxdC6G+JU9yYMWN+/vnnp59++tSpU9u3b/f29n7ttdfkeebOnbtmzZqJEyempqYuWrTI2dm5X79+cqEVAMCyyFWoXvr37y/nvN5//325kZUQIj8//9atW3LuTO+7776rohru3bv3j3/8w6ixsLBw586dQoiXX35Ztsi7+23dutWw248//qh/SgjRrl27Hj16nD9//o8//tD3OXDgQGZmZo8ePdq1a1daDe7u7kuWLElMTLx27dqzzz778ccfe3p66vduGD58+Pjx411dXf/888+4uLi9e/fKjRsAABZm6RvpoOYq7f6A2dnZciPN7t27FxYWykZ/f39HR8d58+bdvn27qgs7cuSIg4PDL7/8on/127dvh4WFCSHGjh1r2HPkyJEODg67du2SD9esWSOEGD16tGGfkydPurq69u/f/+HDhzqd7ubNmx07dqxdu/apU6dM1DBt2rTi/1r/+c9/6nS65557rvhTaWlp6r4BAIAKIlfBAkJDQ/XL0l1dXf38/MaMGWPYYcOGDfJZT0/PkJAQnU536NAhGbZcXV1feeWVffv2VV15aWlpbdu2tbOzq1ev3tNPPx0YGOjs7NyyZcvFixfrk5aUl5cXHh5eq1at559/PiAgwM3N7b333it+N+UDBw74+fk1adKkZ8+e9erV69ix4+HDh03XMHv27OLhaeHChTqdrlWrVsWfunnzptpvAgCgAux0Ol1FhrkAs7t169bq1av/8Y9/nD17Vggxd+7cjz/+uOpeLjc399q1a7m5uUKIZs2aFb8+Ue/OnTsXL150dHT08fGpXbt2ad1SUlKysrKaNm0qLxIEANgechWsz759+8aNG5eRkZGUlGTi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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Zener breakdown occurs in a junction that is",
     "options": [
      "Lightly doped, with a wide depletion layer",
      "Undoped",
      "Forward biased",
      "Heavily doped, with a narrow depletion layer"
     ],
     "answer": 3,
     "explanation": "With heavy doping the depletion layer is very narrow, so even a small reverse voltage (below about 6 V) gives a very high electric field.<br>The field pulls electrons directly out of the covalent bonds: Zener breakdown, which has a negative temperature coefficient.<br>Avalanche breakdown occurs in lightly doped junctions at higher voltages, by impact ionisation, and has a positive temperature coefficient."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A photodiode is normally operated",
     "options": [
      "With forward bias",
      "With zero bias only",
      "With reverse bias",
      "In the breakdown region"
     ],
     "answer": 2,
     "explanation": "A photodiode is reverse biased. Light falling on the junction generates electron-hole pairs, which increase the reverse current.<br>The reverse current is nearly proportional to the light intensity. The small current with no light is the dark current.<br>Applications: light detectors, optical fibre receivers, opto-couplers, counters and alarm circuits."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The ripple factor of a half-wave rectifier without a filter is",
     "options": [
      "1.21",
      "0.482",
      "0.406",
      "1.11"
     ],
     "answer": 0,
     "explanation": "Ripple factor = √((I<sub>rms</sub>/I<sub>dc</sub>)<sup>2</sup> − 1).<br>For a half-wave rectifier, I<sub>rms</sub> = I<sub>m</sub>/2 and I<sub>dc</sub> = I<sub>m</sub>/π, so I<sub>rms</sub>/I<sub>dc</sub> = 1.57.<br>Ripple factor = √(1.57<sup>2</sup> − 1) = 1.21.<br>(Its maximum efficiency is 40.6%.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The average (DC) output voltage of a full-wave centre-tapped rectifier with a peak secondary voltage V<sub>m</sub> per half, neglecting diode drops, is",
     "options": [
      "V<sub>m</sub>/π",
      "2V<sub>m</sub>/π",
      "V<sub>m</sub>/2",
      "V<sub>m</sub>/√2"
     ],
     "answer": 1,
     "explanation": "Both half-cycles are rectified.<br>V<sub>dc</sub> = (1/π)∫ V<sub>m</sub> sin θ dθ, from 0 to π = 2V<sub>m</sub>/π = 0.637 V<sub>m</sub>.<br>(For a half-wave rectifier, V<sub>dc</sub> = V<sub>m</sub>/π.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A bridge rectifier is fed from a transformer secondary of 12 V RMS. Neglecting diode drops, the peak inverse voltage across each diode is approximately",
     "options": [
      "12 V",
      "24 V",
      "33.9 V",
      "17 V"
     ],
     "answer": 3,
     "explanation": "Peak secondary voltage V<sub>m</sub> = √2 × 12 = 16.97 V.<br>In a bridge rectifier each non-conducting diode has the full secondary voltage across it, so PIV = V<sub>m</sub> = 16.97 V ≈ 17 V.<br>(In a centre-tapped full-wave rectifier, PIV = 2V<sub>m</sub>.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The ripple factor of a full-wave rectifier without a filter is",
     "options": [
      "1.21",
      "0.812",
      "0.482",
      "0.637"
     ],
     "answer": 2,
     "explanation": "For a full-wave rectifier, I<sub>rms</sub> = I<sub>m</sub>/√2 and I<sub>dc</sub> = 2I<sub>m</sub>/π, so I<sub>rms</sub>/I<sub>dc</sub> = 1.11 (the form factor). Ripple factor = √(1.11<sup>2</sup> − 1) = 0.482.<br>(Its maximum efficiency is 81.2%.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A full-wave rectifier is fed from a 50 Hz supply. The fundamental frequency of the ripple in its output is",
     "options": [
      "100 Hz",
      "50 Hz",
      "25 Hz",
      "150 Hz"
     ],
     "answer": 0,
     "explanation": "A full-wave rectifier gives two output pulses for every cycle of the input.<br>Ripple frequency = 2f = 2 × 50 = 100 Hz. (For a half-wave rectifier it is 50 Hz.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A bridge rectifier with ideal diodes is fed from a transformer secondary of 20 V RMS. The DC output voltage is approximately",
     "options": [
      "9 V",
      "18 V",
      "28.3 V",
      "20 V"
     ],
     "answer": 1,
     "explanation": "V<sub>m</sub> = √2 × 20 = 28.28 V.<br>V<sub>dc</sub> = 2V<sub>m</sub>/π = (2 × 28.28)/3.1416 = 18.0 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The output voltage of the IC voltage regulator 7912 is",
     "options": [
      "+12 V",
      "+9 V",
      "+79 V",
      "−12 V"
     ],
     "answer": 3,
     "explanation": "78XX series: fixed positive voltage regulators; 79XX series: fixed negative voltage regulators.<br>The last two digits give the output voltage.<br>7912 gives −12 V. (7805 gives +5 V; 7812 gives +12 V.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The output voltage of a regulated power supply is 12.5 V on no load and 12 V on full load. The load regulation is",
     "options": [
      "4%",
      "0.5%",
      "4.17%",
      "96%"
     ],
     "answer": 2,
     "explanation": "Load regulation = (V<sub>NL</sub> − V<sub>FL</sub>)/V<sub>FL</sub> × 100.<br>Load regulation = (12.5 − 12)/12 × 100 = 4.17%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A voltage doubler circuit is fed from a 10 V RMS sinusoidal source. With ideal diodes and no load, the DC output voltage is approximately",
     "options": [
      "28.3 V",
      "20 V",
      "14.1 V",
      "40 V"
     ],
     "answer": 0,
     "explanation": "Peak input voltage V<sub>m</sub> = √2 × 10 = 14.14 V.<br>A voltage doubler charges its capacitors so that the output is 2V<sub>m</sub>.<br>V<sub>o</sub> = 2 × 14.14 = 28.3 V.<br>Voltage multipliers use diodes and capacitors to give DC outputs of 2V<sub>m</sub>, 3V<sub>m</sub>, 4V<sub>m</sub>, … at low load currents."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The biasing method that gives the best stability of the operating point of a transistor amplifier is",
     "options": [
      "Fixed bias",
      "Voltage-divider (self) bias",
      "Collector-to-base bias",
      "Base bias with no emitter resistor"
     ],
     "answer": 1,
     "explanation": "In voltage-divider bias the base voltage is fixed by R<sub>1</sub> and R<sub>2</sub>, and the emitter resistor provides negative feedback.<br>If the collector current tends to rise, the drop across R<sub>E</sub> rises, which reduces V<sub>BE</sub> and the base current. The operating point is therefore almost independent of β and temperature. Fixed bias has the poorest stability (S = 1 + β)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the voltage-divider bias circuit shown in the figure, assuming a large β, the collector current is approximately",
     "options": [
      "0.6 mA",
      "2.4 mA",
      "3 mA",
      "1 mA"
     ],
     "answer": 3,
     "explanation": "With a large β the base current is negligible, so the base voltage is set by the divider. V<sub>B</sub> = V<sub>CC</sub> × R<sub>2</sub>/(R<sub>1</sub> + R<sub>2</sub>) = 12 × 10/(40 + 10) = 2.4 V.<br>V<sub>E</sub> = V<sub>B</sub> − V<sub>BE</sub> = 2.4 − 0.7 = 1.7 V.<br>I<sub>E</sub> = V<sub>E</sub>/R<sub>E</sub> = 1.7 V/1.7 kΩ = 1 mA.<br>I<sub>C</sub> ≈ I<sub>E</sub> = 1 mA. (V<sub>CE</sub> = 12 − 1 × 4 − 1.7 = 6.3 V, so the transistor is in the active region.)",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAkcAAAIhCAIAAADLjInnAAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3deVyUVeP//6OAG0qugDvuOyreSglaKKJmqaWpoJXLR0NDM81yS0VN01tDQwWX1G4FvdWyzC13E0grXDBzuVHIJYFBLYVQZpj5/nH97vnNPcA4wjDL4fX8o8flubYzzfLmnOtc5yqj0+kEAABSKGvrCgAAYDGkGgBAHqQaAEAepBoAQB6kGgBAHqQaAEAepBoAQB6kGgBAHqQaAEAepBoAQB6kGgBAHqQaAEAepBoAQB6kGgBAHqQaAEAepBoAQB6kGgBAHqQaAEAepBoAQB6kGgBAHqQaAEAepBoAQB6kGgBAHqQaAEAezrauAOAA9u7d26pVqyZNmhiVa7Xaa9euXbp0KSMjIycnp1q1at7e3j4+PmXKlDFxtNTU1CtXrhgVNm7cuHnz5oYlly5dunXrlmFJ7969TR8ZAKkGmPLLL7+8//77cXFxO3fuzJ9qvXv3PnLkiIeHR6dOnapUqfLbb79dvHixWbNm69evf/HFFws75v379/fv33/o0KGrV68KIbp27fr8888PGjTIKNXu3r174MCBH3744fz586+++mrnzp179+5dEq8RkIoOQEHu3Lnz9ttvOzs7Ozk5CSF27tyZf5sXX3xxwoQJarVaXxIdHS2EqFChwvnz500f/5dfflG+gzNmzDCx2YgRIzp06FC0lwCUQlxXQyk1ZMiQqVOnFrb2xIkTb7zxRps2bVJTU+vVq2fiOP3793d2/v/7PN55551//OMfjx8//vTTT01XoFOnTs8//7wQ4osvvsjNzS1wm3v37u3cufPdd981fSgAeqQaSqn79+//9ddfha318/OLj4+fNm1a3bp1TRxkypQpfn5+RoUdO3YUQuibYiaEhYUJITIyMr766qsCN9i4cWPFihVDQkKeeigAClINKICLi4s5m/Xv379y5cpGhZUqVRJC6HS6p+7+xhtveHh4CCGioqLyr9XpdGvXrh01apRyQADmINUAC1OpVEKI/ENL8itXrtzYsWOFEKdOnfr111+N1h46dOjGjRvjx48viUoCsiLVAAs7c+aMEKJ///7mbBwaGqpclsvfXIuKigoKCmrWrJnFawhIjJH9KBUyMzO3b99uWHL79u2///571apVhoWjR48uZndfYmLi9evX69SpM2rUKHO2r1u37muvvbZz584tW7YsWbJE3595+/btvXv37t69uziVAUohUg2lQkZGhtGgxMzMzFu3bt28edOwcOjQocVMtVmzZpUtW3bjxo3mHycsLGznzp2PHj3aunVraGioUrhu3bp69er169evOJUBSiFSDaVC69atb9++bVgSGBjo5eW1YcMGC54lIiLi+++/X7FixTPdLt29e3dvb++kpKSoqCgl1TQazYYNG957772yZblGADwbvjOAZWzbtm3atGkRERHvvffes+6r3JGWlJSUkJAghPjmm2/u378/ZswYy9cSkB2pBljApk2bRo8evWnTpsmTJxdh9xEjRlStWlUIsWbNGiFEVFTU0KFDa9asaeFaAqUAqQYU16JFi6ZMmbJv374333yzaEeoVKnS6NGjhRC7du2Ki4s7duwY84kARUOqAUWn0+kmTpwYFRV16tSpHj16FOdQEyZMKFu27JMnTwYPHvyPf/yjS5culqokUKowWgSl1NSpU6tUqVKcI6jV6rfeeuvXX3/98ccfTc8VaY4mTZr06dNn//796enpT51DEkBhaKuhlOrbt6+/v7/52+efAWv37t3bt2//7bffvLy8nAsSHx//TFVSpoWsXr36sGHDnmlHAHqkGlCAb7/9tmvXro0aNapYseLvv/8uhBg6dKi7u3v79u1HjhypbKPVapX/5hXCnKkgDfXp06dp06ZjxoypUKGCpV8QUFqUedYvHoCSc/r06YYNG9auXdvWFQEcFakGAJAHPZAAAHmQagAAeZBqAAB5kGoAAHmQagAAeZBqAAB5kGoAAHmQagAAeZBqAAB5kGoAAHmQagAAeZBqAAB5kGoAAHmQagAAeTjbugKwMI1G4+LiYutaAFbCs7RghOeryaZMmTK2rgJgVfyIwRA9kAAAedADKSf+ekVpQM8E8qOtBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJCHs60rAADGypQpY/GNdTpdUasDR0JbDQAgD1INACAPeiAB2K/idxs+U2cmJEBbDQAgD1INACAPUg0AIA9SDQAgD1INACAPUg0AIA9SDQAgD1INACAPUg0AIA9SDQAgD1INACAPUg0AIA9mNwaA0uvIkSOZmZlCCBcXl0GDBtm6OhZQhifpSUaZoZy3FQ5NP9G+BefsL/Kh8vLytmzZkr+8XLlyVatWbdGiRZMmTYpevxK2Z8+eu3fvvvPOO4Vt8NNPPx0/fnz69Omurq5ZWVnmHFOr1Z4/f/7s2bPp6elZWVmVKlVyd3fv2LGjj4+Ps7PtW0qkmmxINUjArlJNq9XGxMRcu3Zt6dKlubm5LVq0qFevnk6ne/jw4bVr1x4+fNisWbOFCxcOGTKkmFW1uJ9++snPz8/Dw+P27dsmNsvMzKxVq5Y5qabVatesWbNs2bK0tLQ+ffp06NChatWqDx8+/PXXX/fv3+/m5jZ58uQpU6bYONt0kAtvKyRgwR8oCx7queeeE0JERkbqS3Jzc1evXl22bFkhxLZt24p/Cgt69OhR06ZNhRB169Y1vaVKpRJCuLq6mt5MrVa/+uqrQoju3bvfuXPHaG1mZma/fv2EEAEBATk5OcWqevEwWgQAisjFxWXChAmvvfaaEGLRokW2rs7/mDhxopOTkwUPOH/+/O+++65u3bp79uypU6eO0doaNWrs2rWrZcuWx48fnzZtmgXP+6xINQAoFj8/PyHEpUuX8vLybF2X/8+uXbuOHDkSERFhqQPm5OR89tlnQojQ0FClzZpfhQoVJk2aJISIjo5W2n82YfsrewDg0MqXLy+EKFeunNIVWRyrVq0yvUGrVq169uxpepvbt2+Hhobu3LmzYsWKRavG8ePHz5w5oyz7+/v7+/vHxcVlZ2cLIbp3725iR2WtRqM5evTosGHDinb2YiLVAKBYrl+/LoTw9vbWj0wpsg0bNpjeoH///qZTTavVvvnmm2PGjAkICDh9+nTRqtG2bdulS5empKSsXLmybdu2QojU1FRlVb169UzsWLduXWVBv731kWoAUHTp6elbt24VQsyYMaP4Rzt//nwxj7B06dKHDx8uXLiwOAc5ePDg9evXT5w4ob9+9vjxY2XBxcXFxI5Ks1UIkZOTU5wKFAepBgDP4PLlywcPHtTpdI8ePbpw4cLGjRvv3bu3fPnygQMH2rpqIjEx8dNPPz19+rTp7DFtz549CxYsOHr0qOGQkNq1aysLKpWqfv36he2bkZGhLOQfTmI1pBoAPIPdu3efPHlSCHH37t379+97enomJyd7eXnZul4iOzt7+PDhS5YsadmyZZEPcuLEidGjR//yyy9G0dWtWzdnZ2eNRpOQkODj41PY7gkJCcpCQEBAketQTKSaw3imLnszN9ZxszbwjGbOnBkWFiaE+Pnnn1944YW0tLQTJ06MHDnSIgcvzmiRyZMnt2jRwsQ0Ik+VmJjYv3//R48eJSYmGuW0h4fHiBEjNm/eHB0dHRoaWuB91jqdbvXq1UKIAQMGNG/evMjVKCbmFnEYxb8QnR/vPuyTXc0tole1atW//vorMjJSSTUhxJQpUyIiIp577rmLFy8W2C+Xnp5+8ODBK1euZGVlVa5c2cPDo3Xr1v7+/pUqVSrwFMrQDBMGDhxY4DWzvXv3Dhw4cMWKFTVr1tQXJicnf/zxx9WrV9eHTYGjIpW5RVxcXOrUqTN48ODly5d7enr+9ttv1apVM9zszz//fOGFF65cufLOO++sXr06/81ws2bNWrRokZeX148//ujp6Wn6hZQgG94BjmdiwbeMdx92zj4/7fnnFsnKylLaNL169dJqtYYba7Xa+fPn16xZc8GCBWfPnk1NTY2Pj//kk0/q1Klz4sSJ4lfGyKxZs576a3/r1q0C91XuLStbtuz+/ft1Ol1QUJAQYuTIkYbbaDSavLw8lUqlXD708fFZv3793bt3dTrdvXv3vvzyS39/fyFEUFDQnTt38vLy1Gq1xV+jmeiBBIAicnV1Xbt2be/evQ8fPhwVFTVhwgT9qk8//XTevHknTpzo1q2bUtKwYcOuXbtWqVLlyZMnFq/JgAED8o+5T0lJWbp0adWqVRcvXiyEMGp7GalYsWLfvn2FENHR0W3btt28eXNISEivXr2UtevWrbt8+fLnn3++e/fuCxcufPXVV3PmzHnw4MG0adO++eabadOmjRs3bvny5V26dBFChIeHOzk5zZ492+Iv0yy2ilM8Kwu+Zbz7sHP2+WnP31ZTvPnmm0IIV1fX5ORkpeTBgweurq4DBgzIf5Bbt27ln0SxhPz444+iSPNALlu2TAjh5eWVlZWllGzdurVatWpnzpxJTU1NT09XqVSDBw/+8MMPdTrdkiVLevTooVKp0tPTf//998TExAYNGqxcubLkXpdpzJgFAMUSERFRq1at7OzskSNHarVaIcSxY8eys7P1DR1D9erVs+GodzNNnjzZx8cnNTVV37Hp5ub24MEDX19fLy8vDw+PWrVq7dq1S3kwW2Zm5rFjx2rVquXh4dGwYcNOnTrdvHnTzc3NVpUn1QDgKUaOHNmgQYO//vpLCDFt2rQ2bdoo7TNFjRo1VqxYIYSIi4urXbv28OHDr169KoRo1KiRrSpsvq+//lqZif/vv//u27fv3bt3hRBHjhx58OCBECIyMrJv377JyckFppQ+1fKvsmGqMQbSYdjnqDCgJDj6p/3jjz9euHDhkSNHnjpnIyyOthoAWFj16tWFEH/++aetK1IakWoAYGG+vr6ikEkddTqdWq22eo1KEXogHYaj98kA5nP0T7tOp+vYseOjR48uX75crlw5w1U//fRTfHz8+++/b7XKlDa01QDAwsqUKRMbG/vw4cPQ0FCjltmhQ4eKM/Uwnoq7sAHA8lq3bn3u3Lm5c+d26dLFz8+vWrVqt2/fPnfunEajWb58ua1rJzN6IB2Go/fJAOaT6dOu1Wr/+OOP7OzsKlWq1KhRQ/8EMpQQUs1hyPQ9B0zj044i47oaAEAepBoAQB6kGgBAHlYaA7lv3z5lWuj/Obezc+XKlRs1atS2bdv8D6ADAOBZWSnVKlSocPfu3Q0bNty4ccPd3b1du3ZCiJycnBs3bqSlpdWoUSMsLOzjjz8m2wAAxWHVMZADBw789ttvBw0atGvXLn3h8ePHhwwZkpmZGRoaGhUVZbXKOBxGhaH04NOOIrP9dbWAgIC5c+cKIdatW5e/lxIAAPPZPtWEEH5+fkIIrVZ76dIlW9cFAODA7CLV9DfbV6hQwbY1AQA4NLtItevXrwshypcv37JlS1vXBQDgwGyfanl5ecrD0UNDQ6tWrWrr6gAAHJgN5uxPT08/ePCgEOLx48fJyclbt269cOHC0KFDly5dav3KAABkYoNUS0pK+uCDD4QQDx8+vHXrlhDiwIEDffr0sX5NAACSsUEPZK9evX79r3r16gkhtm/fbv1qAADkY8vram5ubqtXrxZCfPnll3v27Clss7Nnz+7cudOK9QIAOCobjxbp37//G2+8IYQYN27cvXv3jNamp6f/3//9X+fOnb///ntb1A4A4GBsPwYyMjKyWrVq6enp48ePNyzPzMxcs2bN+PHjGzVqZKu6AQAci+1TzcPDY9myZUKInTt3Gl5gq1mzZnh4eKdOnWxXNQCAg7F9qgkhRo8e3aNHDyHEu+++m5aWZuvqAAAclZVSbeXKla1bt967d68Q4ptvvmncuHFQUNAff/yh32DdunUVK1a8f/9+s2bNunXrlp6ebp2KAQBkYtUn0RRN06ZNX3rppQ0bNti6IjbGszlQevBpR5HZRQ8kAAAWQaoBAORBqgEA5EGqAQDkYb+jRe7evbtq1ao//vhj586d7u7uQUFBDRo0mDlzpq3rZTNcP0fpwacdRWa/qQYjfM9RevBpR5HRAwkAkAepBgCQB6kGAJAHqQYAkAepBgCQB6kGAJAHqQYAkAepBgCQh7OtK/B0R44cyczMFEK4uLgMGjTI1tUBANivEpxbJDMzc/Pmzb17927Xrp1huVarPXDgwMmTJx89etSkSZNhw4bVq1fPxHF++umn48ePT58+3dXVNSsry5xTa7Xa8+fPnz17Nj09PSsrq1KlSu7u7h07dvTx8XF2doAgLxCzLaD00H9ELYhPeylRgj2QY8aMmTZt2pkzZwwL//rrr4CAgFGjRlWrVs3Hx2fPnj0tWrTYuXOnieN06dJlzJgxZp5Uq9WuWrWqcePGXbt23bt3r1qt9vDw0Ol0R48e7dGjR4MGDZYuXarRaIr+qgAA9kxXMqKiopTjr1+/3rD89ddfd3JyOnv2rPJPtVrt6+tbvnz5CxcumDiaSqUSQri6upo+qVqtfvXVV4UQ3bt3v3PnjtHazMzMfv36CSECAgJycnKe/TXZmAXfspJ+9wHr4GOM/EqkrXblypUZM2Z4eXkZlZ87d+7rr7/u0aNHx44dlRJnZ+ePPvroyZMn4eHhxT/v/Pnzv/vuu7p16+7Zs6dOnTpGa2vUqLFr166WLVseP3582rRpxT8dAMDeWD7VcnNzQ0JCZs6c2aJFC6NVO3bsEEL4+fkZFvbs2bNMmTJ79+4185pZYXJycj777DMhRGho6HPPPVfgNhUqVJg0aZIQIjo6Wmn/AQBkYvlUmzVrVrVq1T744IP8q06dOiWEaNq0qWGhm5tbvXr1cnNzja7AmXb8+PFP/ysuLk4IERcXl52dLYTo3r27iR2VtRqN5ujRo+afDgDgECycakePHt28efO//vWvAocwXbt2TQhRq1Yto3JPT0/9WjO1bdv25MmTmzdv7tixY9u2bYUQqampyirTIyrr1q2rLOi3BwBIw5LD3O/fv//2229HR0frk8PIvXv3hBCurq5G5W5ubkII5aY0Mx08ePD69esnTpzQXz97/PixsuDi4mJix/LlyysLOTk55p8OAOAQLNlWGzt2bO/evQu7Ufrx48darVYIUa5cOaNVSonSf2iOPXv2LFiw4OjRo4ZDQmrXrq0smL5glpGRoSzkH04CAHB0FmurbdiwISkp6dy5c4We6b+3P+fl5RmtUkpMt7H0Tpw4MXr06F9++aV+/fqG5d26dXN2dtZoNAkJCT4+PoXtnpCQoCwEBASYczoAgAOxTFvt2rVrH3zwQUxMTOXKlQvbxtnZWen9y83NNVqldB6a2FcvMTGxf//+9+7dS0xMNFrl4eExYsQIIUR0dHRh91nrdLrVq1cLIQYMGNC8efOnng4A4Fgs01YbPny4j4/PjRs3bty4oS9MS0sTQvz888+VK1du0qRJ586dGzZseO3atfv37xvtrvQZNmjQwPRZcnNzBw0aNG7cuOXLl4eFhfXo0aNatWqGG0RERJw+ffrSpUthYWGrV692cnIyOsLs2bPj4+O9vLyio6OL/GIBAPar+Ddyq9Xqp55lzJgxOp3utddeE0KsXr3acHetVlulShUhxPnz5ws7hRJ7ZcuW3b9/v06nCwoKEkKMHDnScBuNRpOXl6dSqQYOHCiE8PHxWb9+/d27d3U63b1797788kt/f38hRFBQ0J07d/Ly8tRqdfFfuzVZ8C2z4KEAG+JjjPws0FZzcnLSz49lKDIy8rfffhsxYoSfn1+rVq2EEL169dq9e/fFixcNN7t69eqjR488PDy8vb1Nn6hixYp9+/YVQkRHR7dt23bz5s0hISG9evVS1q5bt+7y5cuff/757t27L1y48NVXX82ZM+fBgwfTpk375ptvpk2bpjTyunTpIoQIDw93cnKaPXt28V8+AMCOlFxg9u7dW/zvPJAPHjyoUqVKgwYNNBqNvnD+/PlCiI8//tjEofLPA7ls2TIhhJeXV1ZWllKydevWatWqnTlzJjU1NT09XaVSDR48+MMPP9TpdEuWLOnRo4dKpUpPT//9998TExMbNGiwcuVKC7/gEmbBt8wK7z5gBXyMkZ9VnxpatWrVpUuX3rx5c8GCBUrJ+fPnly1b1rJly2edmHHy5Mk+Pj6pqamzZs1SStzc3B48eODr6+vl5eXh4VGrVq1du3Yp98BlZmYeO3asVq1aHh4eDRs27NSp082bN5Wb5AAAMrH2s7BDQ0PXrl27Zs2aFi1a+Pn5Pf/88wEBAceOHVMurRXo66+/Vmbi//vvv/v27Xv37l0hxJEjRx48eCCEiIyM7Nu3b3JycoEppU+1/KtINQCQTwk+NdQEtVp9+fLlx48fN27cuGbNmtavgCPiqaGAEeWTzMcYhmyTaigCUg0wQqohP2v3QAIAUHJINQCAPEg1AIA8SDUAgDxINQCAPEg1AIA8SDUAgDws9tRQWI3+bjMAgBHaagAAeZBqAAB50APpMMycFog5hACUZrTVAADyINUAAPIg1QAA8iDVAADyINUAAPIg1QAA8mBkPwDHk52dvXz5clvXAvaIVAPgSFJTUyMiIj7//HPlnykpKbatD+wNqQbAXCqVKjs7u8BVXl5eJX32ixcvLl68eNu2bfoST0/PO3fuWOHUcCCkGoACZGdnnz9//vfffz9z5sxvv/125MgRc/YKDAxs3bq1r69vw4YNmzdvXqtWLYtUJj4+fsKECUlJSfoST0/P5cuXDxkyxNmZHzH8jzJMrSQZZsxCkSlJdvTo0a+++sowQorM09Nz/PjxPXv27NChg6ur67PurtFoDh06NGPGDMPKeHt7r1mzxtfXlzxDgUg12ZBqeFZKeERERJhokAUGBtaqVatly5ZNmzbNvzY5OfnKlSsqlcr0Ed5///0XX3zRnHjTaDQ7duyYOnVqWlqavlDJMz8/v6fujtKMVJMNqQbzxcfH79ixQz/ywlBwcPArr7zStWtXV1fXZ+pIzM7OVqlUCQkJe/fuNbwGpjdp0qQhQ4YUFk7K4Ma5c+caVWbRokVcP4NZdJALbyvMERcX5+3tbfRr4O3tHRMTk5KSYsETpaSkxMTEBAYG5j9XXFyc4ZYZGRnh4eFGm4WHh1u2PpAeP3+yIdVgWv488/T0jIyMzMjIKNHzZmRkREZGenp65s+25OTk4ODg/HmWlZVVolWClOiBlA09kChMamrqgAEDDEdeBAYGzps3z8pXqvIP0DekDG4cMGBAEUaXAILravIh1ZCfRqOZOnWq4fUzm1+p2rVr19ixY//88099Sc2aNZcuXfrmm28yuBHFQarJhlSDkf37948ZM0Y/mDAwMHD9+vW2yrMCBzfqeXp6fvHFFy+//LL1KwZpMLsxIC2NRvPee+/169dPiRBPT8+YmJjDhw/bJNKys7NXrVpVv3794cOH6yMtODg4Li5u3759yvW2tLS0fv36vffeexqNxvo1hCRseVEPJYC3FYqMjAzDUSGTJk2y1eCLrKys/IMbg4ODDQc3qtXqSZMm6dd6e3uX9OgVyIoeSNnQAwkhRHx8vL+/v7Ls6em5a9cum9y8bDQTsSI8PHzq1KkFDgaJj48fPHiwviUXFxfHPdd4VqSabEg1GEZaYGBgbGyspeZjNF+BMxGPHz++sDzTU6lUISEh+jlKYmJiQkJCSraukIxtm4qwON7WUs6wry88PFytVlu5AgXeDxcTE2N+TdRqtdGrKNEKQzL8/MmGVCvNbBgGarV63759Rnmm3GRdtGQl2FA0/PzJhlQrtQxjYN++fVY7r1qtjomJKXDSkGIeOS4ujmDDs+LnTzakWukUExOjD4Dix4mZzBncWEwEG54Vo0Vkw2iRUshweIh1xg2qVKqoqCijmfXDw8Pfeusti98MZ/1XB4dGqsmGVCttLl68qL+aFRkZOXHiRP2qkvgYpKamzpw502gWRxOD9S1i//79/fr1U5aTkpLatWtXQieCBJhbBHBg2dnZQUFBynJ4eHhYWFjJnSs+Pr5Xr16NGjXSR5oyuDErK2vOnDklOhnxyy+/rO/qDAoKys7OLrlzwdHRVpMNbbVSpVevXsqtXcHBwbGxseK/HwCFpT4G8fHxEyZMMJzs39vb+6OPPhoyZIg1ZyIOCQlRAjUwMPDw4cNWOy8cC6kmG1Kt9Fi1apXS3+jp6Xnr1i0lYCyYagXOROzt7b1mzRqbXNzSaDT169dXKhMZGVmiDVM4LlJNNqRaKZGamtqoUSNlOSUlRT9GwyKplp2dvWnTpk8++cQwz4KDg999913bDtYo7FUDelxXAxzSgAEDlIWYmBgL/rhnZ2fPnz+/cuXKEydONJxZPyUlJTY21ubjD728vPT3MAwYMICp/ZEfbTXZ0FYrDWJjY4cPHy6E8Pb2vnDhguGqIrfVnnUmYhvSX01klkjkR6rJhlSTXnZ2dtOmTZWGVP5euCKkWpFnIrYVw37IrKws+6wkbIUeSMDBLF++XIm0SZMmFbPvMT4+vn379t7e3kaD9W/dulXSg/WLw8vLKzIyUlkeO3asbSsDe0NbTTa01eSWnZ1duXJl8b/jHg2Z01bTaDSHDh2aMWOG0WD9NWvW+Pr6WnOwfpEZjodk2AgM0VYDHMny5cv1C0WIH41GExsbW79+/X79+ukjTZmJ+MKFC35+fg4RaUIIZ2dn/f+KiIgI21YGdoW2mmxoq0nsqQ01UXhbLTs7e/ny5UYzNwYHBy9atMhBGzqGzTWurkGPthrgMIrWUFOpVMpgfcNICw8PVwbrO2ikif9trukXAD7vMsMAACAASURBVNpqsqGtJiuNRuPi4qIsq9XqwlLNsK2WkpJi/ZmIrcmwuWbi/wlKFdpqgGM4c+aMshAeHm7mz7dNZiK2Jmdn51mzZinLhw4dsm1lYCdINcAxrF69Wll46623nmlHb29vZbB+SEiINHmmN3ToUGWBMSNQ0AMpG3ogpaQfJ5J/MhEjhj2QNpyJ2Jrat2+vjOdkzAgEbTXAIZw8eVJZeKabjpXB+iVTIzuyePFiZWHTpk22rQnsAakGOICtW7cqC6NGjbJtTezQiy++qCx8++23tq0J7AE9kLKhB1JKytv61O5HUTJPDbV/+vmOGQkJ2mqAvUtNTVUWBg0aZNOK2C/9c3kuX75s25rA5kg1wN7t3btXWejZs6dta2K39J2Q+guQKLVINcDeJSQkKAsdOnSwbU3sVqtWrZQFLq2B62qy4bqafMy/qCZK63U1YXBprVS9auTHZVXArmk0GmWhTZs2tq2JnWvdurWSaiqVqlatWhY88sWLFxMTE40KBw0aVKVKFf0/b9++rZxd780333RycrJgNSzr7Nmze/bsSUtL8/DwGDBggI+Pj+ntb9y48cMPPxS2tlatWv369ctfvmXLlry8PMOSJk2adOvWzbBk7969mZmZ+n+2a9euU6dOZr2GQpBqgF27ffu2svDKK6/YtiZ2ztfXV1nIzs62bKqVL1/+/v37MTExZ8+eFUJ89NFHLVu2NEosFxeX3NzcU6dObd26dezYsV27djVsNNubyZMnr169OiwszNfX94cffujUqdPUqVOXLVtmYpeEhAQTd5X07NmzwFRzcnK6cOGCMvd0586dhw0blv+Ps/Lly9+9ezcqKqpixYpjxowpX758kV6TAR3kwtsqmX379inv6b59+8zZvtR+u+Pi4pRXHRMTUxLHP3HihHL8Xbt2FbbN9OnTmzdvrtVqS6IClvL5558LIVauXKkvmTJlihAiOjraxF5btmxxd3efm8/06dPLlCnz73//28S+L730khCiXbt2hW3w4MGDihUrWuqNK12fe4mp1eqYmBhvb2/li+ft7b1v3z61Wm3reqG4YmJilPc0JSXFnO1LbaqlpKQorzo8PLyETtGuXTshRM+ePQtc++TJE3d394iIiBI6u0U8fvzY3d29cuXKjx8/1heqVConJydPT88nT54UtuOWLVuGDBmSv3zVqlXNmjXLy8szcdJdu3Ypb82pU6cK3CAiIsLd3d3E2Z9J6frcy0r/w5dfCf3dCqsJDw9X3sqMjAxzti+1qab772sPDg4uoeNHR0cLIcqUKXP16tX8a2NjYytVqvTgwYMSOrtFHDx4UAjx0ksvGZUr19UOHTpU2I4XLlw4fvy4UeGTJ0/q16+/fv160ydVHhgkhAgJCSlwgxYtWsycOfPptTcP19UcXnZ29vDhwwtbO3z48CFDhjDbguO6cuWKsmDZa0UoghEjRkyfPv3PP/+Mjo7+7LPPjNZGRUUNHz68atWqJV2NVatWmd6gVatWhd3aeOrUKSFE06ZNjcrbtGlz9uzZH374oVevXgXuqO8HMrRx40atVvvUh0g4OTm98847s2fP3rVr14oVK4w+yceOHUtOTn7nnXdMH8R8/Ng5vKfeoHPo0KGXX37ZOpUBJObq6jpy5MgVK1Zs3rz5k08+qVixon7VpUuXTp06pVyyKmkbNmwwvUH//v0LS7Vr166Jgv5C8vT01K81k1qtXrx48ZQpU8qVK/fUjceNG7dgwYInT5588cUX06dPN1wVFRX1yiuvNGjQwPxTP4WlGn2wlQL/hjLk7e1t6zqi6IKDg5/pq1qav93Kqy65HkidTvef//xHGdy4ceNGw/J33323a9euJXdeSwkICBBCLFy40Kh8wYIFQogePXqYf6h169ZVr1790aNHZm4/YsQIIYSXl5fhRbg//vjD2dnZRM9nEZS6z71k9OO+gPxs/fG0NqXBUdJ/xvXp00cI0blzZ31JVlaWm5ubQ1zDVu5/WLp0qVH5kiVLhBC+vr5mHketVjdq1Gju3Lnmn/r06dPKx9JwNO/8+fMtPmqUGbMASCUjI6NEjx8WFiaE+Pnnn/W3ZsfExFSoUGHw4MElel6LUC6xG90ZrS9xcXEx8zhffvllRkbGxIkTzT+1r69v586dhRBRUVH6k65fv37ChAmWvbeP62qOzc/Pz9PTMy0tzcQ2Zs60BPsUEhKybds2YfZEUPZ8829JU74ISidbyenbt2+TJk2uX7++Zs2aL774QggRHR39f//3f0aXl27fvr19+3b9P8uUKePi4uLp6enn51e3bl2l8Mcff4yPjy/wLBMmTKhUqVKBq4ozWkR5onpubq5R+ePHj/Vrn0qj0SxevHjcuHE1atQwZ3u9d999d+TIkfv37//9998bNmy4d+/ee/fuvf322890kKci1RzerFmzTP/F9NFHH1mtMoD0ypYtO378+A8++GD79u3Lly+/evVqUlLSN998Y7RZvXr1goOD+/Tpk56evm7dOp1Ol5mZ+a9//SskJGT+/PkzZ84UQnTp0sXNza1t27YBAQGTJk0SQqjV6pycnGXLlo0YMaKwVFNuMDBh4MCBhaVaw4YNhRD37983KlepVEIIM4dsbN269datW1OnTjVnY0PDhg374IMPMjMz165du2jRoujo6BIZNWrB3kzYRFZWlum3mHuxHRqjRcynvOoSHS2iuH//vhI5K1asePvttwcOHFjYlr6+vg0bNjQs8ff3L1u2rEqlUv6Zk5MjhHj77bcNt5kwYcLdu3ctX2+dbuXKlUKIN954w6hcme9qxYoVTz2CRqNp1qzZmDFjilYBZQCku7v75cuXy5Yte+7cuaIdxwSuqzk8V1fXyMjIwtbGxMRws5pD0w/CVv6ahj2oVq1aSEiIEOLzzz//97//PWHCBPP3bdmypVarffjwoYltpkyZUr169eLWsiDK7WgXL140LNTpdMo1wqCgoKceITY29vr16x9++GHRKjB+/HgnJ6eMjIzBgwc///zzJfFwJVJNBmFhYVlZWZGRkcoYMCGEp6dnTExMVlaW8t2D4zKctNe2NbFz+ieGt2zZ0gqnU8aM3Lhxo0GDBoGBgWbupdFoEhISvL29vby8Ctzg77//3rNnT5MmTcy5CawIWrVq1a1btytXrvznP//RF8bFxaWlpXXr1k3/mLpHjx7Nmzdv7dq1RrtrtdpPPvlk0KBBzZs3L1oFGjRo8OqrrwohLl269O677xbtIE9h8dYfbIu3VTLMbmympKQk5VVbbYS9v7+/eFqvna+vb82aNbds2bJly5bPPvvM399/yJAhd+7c0W+g9EC+/PLLP/74448//rhx48aPPvqoRKt97ty5ChUqBAUF5eTk6HS6e/fudejQoVKlSufPn9dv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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The stability factor S of a fixed-bias circuit is",
     "options": [
      "1",
      "β",
      "1 + β",
      "1/(1 + β)"
     ],
     "answer": 2,
     "explanation": "S = dI<sub>C</sub>/dI<sub>CO</sub> = (1 + β)/(1 − β dI<sub>B</sub>/dI<sub>C</sub>).<br>In fixed bias I<sub>B</sub> = (V<sub>CC</sub> − V<sub>BE</sub>)/R<sub>B</sub> is independent of I<sub>C</sub>, so dI<sub>B</sub>/dI<sub>C</sub> = 0.<br>S = 1 + β, which is very high, so the thermal stability is poor. (The ideal value of S is 1.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The phase difference between the output and input voltages of a common-emitter amplifier is",
     "options": [
      "180°",
      "0°",
      "90°",
      "270°"
     ],
     "answer": 0,
     "explanation": "When the input voltage rises, the base and collector currents rise, the drop across R<sub>C</sub> rises, and the collector voltage V<sub>CE</sub> = V<sub>CC</sub> − I<sub>C</sub>R<sub>C</sub> falls.<br>The output is therefore inverted: a phase shift of 180°. (CB and CC amplifiers give no phase inversion.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two amplifier stages with voltage gains of 10 and 20 are connected in cascade. The overall voltage gain in decibels is approximately",
     "options": [
      "30 dB",
      "46 dB",
      "200 dB",
      "23 dB"
     ],
     "answer": 1,
     "explanation": "Overall gain = A<sub>1</sub> × A<sub>2</sub> = 10 × 20 = 200.<br>In decibels: 20 log 200 = 20 × 2.301 = 46 dB.<br>(Check: 20 log 10 + 20 log 20 = 20 + 26 = 46 dB; the decibel gains add.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the emitter bypass capacitor of a common-emitter amplifier is removed, the voltage gain",
     "options": [
      "Increases",
      "Becomes zero",
      "Is unaffected",
      "Decreases"
     ],
     "answer": 3,
     "explanation": "Without the bypass capacitor the AC emitter current flows through R<sub>E</sub>, and the AC voltage across R<sub>E</sub> opposes the input signal (negative current-series feedback). The voltage gain falls from about R<sub>C</sub>/r<sub>e</sub> to about R<sub>C</sub>/(r<sub>e</sub> + R<sub>E</sub>).<br>The input impedance and the gain stability improve."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "At the half-power (cut-off) frequencies of an amplifier, the voltage gain is",
     "options": [
      "0.5 times the mid-band gain",
      "Equal to the mid-band gain",
      "0.707 times the mid-band gain",
      "1.414 times the mid-band gain"
     ],
     "answer": 2,
     "explanation": "At the cut-off frequencies the output power is half the mid-band power.<br>Since power ∝ (voltage)<sup>2</sup>, the voltage gain is 1/√2 = 0.707 times the mid-band gain, i.e. 3 dB down.<br>Bandwidth = f<sub>2</sub> − f<sub>1</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The fall in the gain of an RC-coupled amplifier at low frequencies is due to the",
     "options": [
      "Coupling and emitter bypass capacitors",
      "Junction capacitances of the transistor",
      "Stray wiring capacitance",
      "Decrease in β of the transistor"
     ],
     "answer": 0,
     "explanation": "At low frequencies the reactances of the coupling capacitors (in series with the signal) and of the bypass capacitor become large, reducing the signal reaching the next stage and introducing negative feedback.<br>At high frequencies the gain falls because of the junction (Miller) capacitances and stray capacitances in shunt with the signal path."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The main advantage of a direct-coupled amplifier is that it",
     "options": [
      "Has no drift",
      "Can amplify DC and very low frequency signals",
      "Provides impedance matching",
      "Has the highest efficiency"
     ],
     "answer": 1,
     "explanation": "There are no coupling capacitors or transformers, so the response extends down to zero frequency (DC).<br>It is used in operational amplifiers and instrumentation. Its drawback is drift: any change in the operating point of one stage is amplified by the following stages."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Transformer coupling is used in amplifiers mainly for",
     "options": [
      "A wide frequency response",
      "Low cost and small size",
      "Amplifying DC signals",
      "Impedance matching"
     ],
     "answer": 3,
     "explanation": "The transformer reflects the load as R<sub>L</sub>′ = (N<sub>1</sub>/N<sub>2</sub>)<sup>2</sup>R<sub>L</sub>, so a low-impedance load such as a loudspeaker can be matched to the high output impedance of the transistor for maximum power transfer.<br>No DC power is lost in the collector load. The drawbacks are poor frequency response, size and cost."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The overall current gain of a Darlington pair of transistors having current gains β<sub>1</sub> and β<sub>2</sub> is approximately",
     "options": [
      "β<sub>1</sub> + β<sub>2</sub>",
      "β<sub>1</sub>/β<sub>2</sub>",
      "β<sub>1</sub>β<sub>2</sub>",
      "(β<sub>1</sub> + β<sub>2</sub>)/2"
     ],
     "answer": 2,
     "explanation": "The emitter current of the first transistor is the base current of the second.<br>Overall current gain ≈ β<sub>1</sub>β<sub>2</sub>.<br>The Darlington pair has a very high current gain and a very high input impedance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The maximum theoretical efficiency of a class B push-pull amplifier is",
     "options": [
      "78.5%",
      "25%",
      "50%",
      "100%"
     ],
     "answer": 0,
     "explanation": "For class B: output power P<sub>ac</sub> = V<sub>CC</sub>I<sub>m</sub>/2 at maximum swing, and DC input P<sub>dc</sub> = 2V<sub>CC</sub>I<sub>m</sub>/π.<br>η<sub>max</sub> = π/4 = 0.785 = 78.5%.<br>(Class A: 25% with resistive load and 50% with transformer coupling.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a class C amplifier, the collector current flows for",
     "options": [
      "The full cycle (360°)",
      "Less than half a cycle (less than 180°)",
      "Exactly half a cycle (180°)",
      "More than half but less than a full cycle"
     ],
     "answer": 1,
     "explanation": "Class A: 360°. Class B: 180°. Class AB: between 180° and 360°. Class C: less than 180°.<br>Class C has the highest efficiency but severe distortion, so it is used only as a tuned amplifier at radio frequencies."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Assertion (A) : A class B push-pull amplifier produces crossover distortion.<br>Reason (R) : Each transistor does not conduct until the input signal exceeds its cut-in voltage.",
     "options": [
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"
     ],
     "answer": 0,
     "explanation": "In class B the transistors are biased at cut-off. Near the zero crossing of the signal neither transistor conducts, because the input is below the cut-in voltage (about 0.7 V). The output therefore has a dead zone around every zero crossing: crossover distortion. Both statements are true and (R) explains (A).<br>It is removed by giving the transistors a small forward bias (class AB operation)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A class B push-pull amplifier operating from V<sub>CC</sub> = 20 V drives a 10 Ω load with a peak output voltage of 10 V. The DC input power is approximately",
     "options": [
      "5 W",
      "20 W",
      "6.37 W",
      "12.73 W"
     ],
     "answer": 3,
     "explanation": "Peak load current I<sub>m</sub> = V<sub>m</sub>/R<sub>L</sub> = 10/10 = 1 A.<br>DC input power P<sub>dc</sub> = 2V<sub>CC</sub>I<sub>m</sub>/π = (2 × 20 × 1)/3.1416 = 12.73 W.<br>(AC output power = V<sub>m</sub><sup>2</sup>/(2R<sub>L</sub>) = 100/20 = 5 W, so the efficiency is 39.3%.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An amplifier has an open-loop gain of 1000 and a feedback ratio β of 0.099, with negative feedback. The closed-loop gain is",
     "options": [
      "99",
      "10.1",
      "10",
      "1000"
     ],
     "answer": 2,
     "explanation": "A<sub>f</sub> = A/(1 + Aβ).<br>1 + Aβ = 1 + 1000 × 0.099 = 1 + 99 = 100.<br>A<sub>f</sub> = 1000/100 = 10."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Consider the following statements about the effects of negative feedback in an amplifier :<br>1. It reduces the gain.<br>2. It increases the bandwidth.<br>3. It increases the distortion.<br>Which of the statements given above are correct?",
     "options": [
      "1 and 2 only",
      "2 and 3 only",
      "1 and 3 only",
      "1, 2 and 3"
     ],
     "answer": 0,
     "explanation": "Statement 1 is correct: the gain is reduced by the factor (1 + Aβ).<br>Statement 2 is correct: the bandwidth is increased by the same factor (the gain-bandwidth product stays constant).<br>Statement 3 is wrong: distortion and noise are reduced by the factor (1 + Aβ). Negative feedback also stabilises the gain against changes in device parameters."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a voltage-series negative feedback amplifier,",
     "options": [
      "Both the input and output impedances increase",
      "The input impedance increases and the output impedance decreases",
      "The input impedance decreases and the output impedance increases",
      "Both the input and output impedances decrease"
     ],
     "answer": 1,
     "explanation": "Series mixing at the input increases the input impedance: Z<sub>if</sub> = Z<sub>i</sub>(1 + Aβ).<br>Voltage sampling at the output decreases the output impedance: Z<sub>of</sub> = Z<sub>o</sub>/(1 + Aβ). It approaches an ideal voltage amplifier. Example: the emitter follower and the non-inverting op-amp amplifier."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "According to the Barkhausen criterion, sustained oscillations are obtained when",
     "options": [
      "The loop gain is zero",
      "The loop gain is less than unity",
      "The total phase shift around the loop is 90°",
      "The loop gain is unity and the total phase shift around the loop is 0° or 360°"
     ],
     "answer": 3,
     "explanation": "Barkhausen conditions: (i) |Aβ| = 1; (ii) the phase shift around the loop is 0° or an integral multiple of 360° (positive feedback).<br>In practice the loop gain is made slightly greater than unity so that the oscillations can build up."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The feedback network of a Colpitts oscillator consists of",
     "options": [
      "A tapped inductor and a capacitor",
      "Three RC sections",
      "Two capacitors (a tapped capacitance) and an inductor",
      "A piezoelectric crystal only"
     ],
     "answer": 2,
     "explanation": "Colpitts oscillator: two capacitors C<sub>1</sub> and C<sub>2</sub> in series, with an inductor L across them; f = 1/(2π√(LC<sub>eq</sub>)), where C<sub>eq</sub> = C<sub>1</sub>C<sub>2</sub>/(C<sub>1</sub> + C<sub>2</sub>).<br>Hartley oscillator: a tapped inductor (L<sub>1</sub>, L<sub>2</sub>) and one capacitor.<br>RC phase-shift oscillator: three RC sections."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An RC phase-shift oscillator uses three identical sections with R = 10 kΩ and C = 0.01 μF. Its frequency of oscillation is approximately",
     "options": [
      "650 Hz",
      "1592 Hz",
      "3900 Hz",
      "265 Hz"
     ],
     "answer": 0,
     "explanation": "f = 1/(2πRC√6).<br>RC = 10 × 10<sup>3</sup> × 0.01 × 10<sup>−6</sup> = 10<sup>−4</sup> s.<br>f = 1/(2π × 10<sup>−4</sup> × 2.449) = 1/(1.539 × 10<sup>−3</sup>) = 650 Hz.<br>(The amplifier gain must be at least 29.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The oscillator having the highest frequency stability is the",
     "options": [
      "RC phase-shift oscillator",
      "Crystal oscillator",
      "Hartley oscillator",
      "Colpitts oscillator"
     ],
     "answer": 1,
     "explanation": "A quartz crystal behaves as a resonant circuit with a very high Q (10<sup>4</sup> to 10<sup>6</sup>) owing to the piezoelectric effect.<br>Its resonant frequency is fixed by the dimensions of the crystal and changes very little with temperature or supply voltage, so the frequency is very stable.<br>Crystal oscillators are used in clocks, microprocessors and transmitters."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following is NOT a characteristic of an ideal operational amplifier?",
     "options": [
      "Infinite open-loop voltage gain",
      "Infinite input impedance",
      "Infinite bandwidth",
      "Infinite output impedance"
     ],
     "answer": 3,
     "explanation": "Ideal op-amp: infinite open-loop gain, infinite input impedance, zero output impedance, infinite bandwidth, infinite CMRR, infinite slew rate and zero offset voltage. The output impedance is zero, not infinite, so that the output voltage does not depend on the load."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An operational amplifier has a differential gain of 10<sup>5</sup> and a common-mode gain of 10. Its common-mode rejection ratio is",
     "options": [
      "40 dB",
      "100 dB",
      "80 dB",
      "10<sup>6</sup> dB"
     ],
     "answer": 2,
     "explanation": "CMRR = differential-mode gain/common-mode gain = A<sub>d</sub>/A<sub>c</sub>.<br>CMRR = 10<sup>5</sup>/10 = 10<sup>4</sup>.<br>In decibels: 20 log 10<sup>4</sup> = 80 dB."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the ideal op-amp circuit shown in the figure, the output voltage V<sub>o</sub> is",
     "options": [
      "−10 V",
      "+10 V",
      "−0.4 V",
      "+12 V"
     ],
     "answer": 0,
     "explanation": "The circuit is an inverting amplifier; the inverting terminal is at virtual ground. V<sub>o</sub> = −(R<sub>f</sub>/R<sub>1</sub>) V<sub>i</sub>.<br>V<sub>o</sub> = −(10 kΩ/2 kΩ) × 2 = −5 × 2 = −10 V.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAz0AAAFRCAIAAADRo1QqAAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3deVxTV/7/8RNlUVFcgbgwA9ahtEgUl+oMVFtbnbZ+R60+6gi4VPvVUrVgq33UaquDfUj7daRWGUWt4/KVxa/yrdVRatVCZyqOUheMW+uooLhEQGyV4JJIfn/c3y+/DEtESLi5N6/nX+Hk5uYEkps359zPPRqLxSIAAADg8prJ3QEAAADUC7kNAABAGchtAAAAykBuAwAAUAZyGwAAgDKQ2wAAAJSB3AYAAKAM5DYAAABlILcBAAAoA7kNAABAGchtAAAAykBuAwAAUAZyGwAAgDJ4yN0BAADE/v37y8rKhBCenp5jxoyRuzuAi9JYLBa5+wAAqG737t2lpaXVGj08PFq3bh0cHNyzZ8/mzZvL0jGru3fv/vWvfx03blynTp1q3ltVVfX111///e9/v3PnzhNPPDFu3Lhu3brZ2Vt+fn5ubu7cuXN9fHwqKirq04GqqqqCgoJjx47duHGjoqKiVatW/v7+ERERffr08fBgVALqRG4DAFf07bff5ufnr1u37uLFi/7+/uHh4UKIu3fvXrx40WAwdOzYcebMmR999JEs6c1isWRmZs6dO7e4uPjs2bOhoaHVNvjll19GjBhx9uzZd955p1OnTps3bz569OjGjRtfe+01O7stKyvz8/OrT26rqqpatWrV0qVLDQbDSy+91Lt373bt2t2+ffvUqVPZ2dm+vr6zZs169913SW9QIQsAwFWNHDlSCDFmzBjbxpycHGmIKy4urum7dPDgwQEDBnTv3l2KjGfPnq25zejRo5s3b37s2DHpR5PJNGDAAG9v7xMnTtjZszS+6OPjY78DJpPpD3/4gxBi0KBBV69erXZvWVnZ8OHDhRDPP//83bt3H+eVAQpAXQIAKMzzzz+/cOFCIcTatWtrzqU61enTpzdv3pycnHzhwoUWLVrUus3x48e//PLLIUOGRERESC0eHh7vv//+/fv3ExMTG9+HRYsW/e1vf+vatevOnTu7dOlS7d6OHTtmZWWFhobm5ua+9957jX86wKWQ2wBAeSIjI4UQVVVVp0+fbsrnDQsLW7VqlfTsddm6dav4fz20euGFFzQaza5du+p57lpd7t69+9lnnwkh4uLi2rZtW+s2LVq0iI+PF0KsXr26iXMt4GzM/QOA8nh7e0s36hr0qkt+fn5+fr79bSZNmtSmTZsG9kyI77//XgjRo0cP20ZfX99u3boVFxcfPnz4hRdeqOeucnNzDx8+LN2OioqKioo6cOCA0WgUQgwaNMjOA6V7zWbzt99+O27cuAa8CsA1kdsAQHkuXLgghPD29q5ZE2DfsWPH1q1bZ3+b0aNHNya3nTt3Tgjh5+dXrV2r1RYXF587d67+ua1nz55LliwpLCxcvnx5z549hRBFRUXSXfarU7t27SrdsG4PqAO5DQAU5uHDh59//rkQIi4url27do/12Li4uLi4OOf06/+6efOmEMLHx6dau6+vrxBCukhbPe3Zs+fChQvfffed9Ty2e/fuSTc8PT3tPNA6Hnn37t36Px3g+shtAODqbty4sWfPHiHEvXv3zp8/n5aWduLEiT/+8Y9LliyRu2vV3bt3r6qqSgjh5eVV7S6pRZrlrI+dO3d+/PHH3377rW3xQefOnaUbpaWlgYGBdT22pKREulGzcAFQNHIbALg6vV4/Z84cIcTt27eLi4uFEF9//fVLL70kd79qYb1k2sOHD6vdJbXYHyez+u6776ZMmXLkyJFq4ezZZ5/18PAwm80HDx7s06dPXQ8/ePCgdOP555+vf+cB10duAwBXN3To0KysLCHE7du3w8LCrly5smXLlrpy2717944eParRaAYMGFDzqrzOrkvw8PDw9va+f//+gwcPanZMCNG6detH7uTo0aMjRoy4c+fO0aNHg4KCbO8KCAgYP378xo0bV69eHRcXV+uVdS0Wy8qVK4UQI0eODAkJadgLAVwTuQ0AFMPX13flypUjR47ctGnT6NGjR4wYUW2DsrKyESNGjBs37osvvsjNza25AtWRI0dWr15t/1kaWZfw61//+ty5c+Xl5dXapUty/OpXv7L/8AcPHowZM2batGnJyckzZ84cMmRI+/btbTdYtmzZoUOHTp8+PXPmzJUrV9bMph9++GFeXl5QUNAjXymgPHJf+BcAUKda10uQVosKCAgoKyurtv1HH30kbbxv376Kigqn9k2qPKi5XsKrr74qhFi5cqVtY1VVlZQFCwoK6tqhFOyaNWuWnZ1tsViGDRsmhHj99ddttzGbzQ8fPiwtLR01apQQok+fPl988cX169ctFsvNmzc3bdoUFRUlhBg2bNjVq1cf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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A non-inverting amplifier using an ideal op-amp has R<sub>1</sub> = 1 kΩ (from the inverting terminal to ground) and R<sub>f</sub> = 9 kΩ. For an input of 0.5 V, the output voltage is",
     "options": [
      "4.5 V",
      "5 V",
      "−4.5 V",
      "9 V"
     ],
     "answer": 1,
     "explanation": "Gain of a non-inverting amplifier = 1 + R<sub>f</sub>/R<sub>1</sub>.<br>Gain = 1 + 9/1 = 10.<br>V<sub>o</sub> = 10 × 0.5 = 5 V (in phase with the input)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An inverting summing amplifier has two input resistors and a feedback resistor of 10 kΩ each. If the inputs are 2 V and 3 V, the output voltage is",
     "options": [
      "5 V",
      "−1 V",
      "−6 V",
      "−5 V"
     ],
     "answer": 3,
     "explanation": "V<sub>o</sub> = −R<sub>f</sub>(V<sub>1</sub>/R<sub>1</sub> + V<sub>2</sub>/R<sub>2</sub>).<br>With R<sub>1</sub> = R<sub>2</sub> = R<sub>f</sub>: V<sub>o</sub> = −(V<sub>1</sub> + V<sub>2</sub>) = −(2 + 3) = −5 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The transfer function V<sub>o</sub>(s)/V<sub>i</sub>(s) of an ideal op-amp integrator with input resistance R and feedback capacitance C is",
     "options": [
      "−sRC",
      "1 + sRC",
      "−1/(sRC)",
      "−R/C"
     ],
     "answer": 2,
     "explanation": "Inverting configuration: V<sub>o</sub>/V<sub>i</sub> = −Z<sub>f</sub>/Z<sub>1</sub>, with Z<sub>1</sub> = R and Z<sub>f</sub> = 1/(sC).<br>V<sub>o</sub>(s)/V<sub>i</sub>(s) = −1/(sRC), i.e. v<sub>o</sub> = −(1/RC)∫v<sub>i</sub> dt.<br>(With R and C interchanged the circuit is a differentiator, with transfer function −sRC.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An op-amp has a slew rate of 0.5 V/μs. The maximum frequency of an undistorted sinusoidal output of 10 V peak is approximately",
     "options": [
      "7.96 kHz",
      "50 kHz",
      "15.9 kHz",
      "79.6 kHz"
     ],
     "answer": 0,
     "explanation": "Slew rate is the maximum rate of change of the output voltage. For v = V<sub>m</sub> sin ωt, the maximum slope is 2πfV<sub>m</sub>.<br>f<sub>max</sub> = slew rate/(2πV<sub>m</sub>) = (0.5 × 10<sup>6</sup>)/(2π × 10) = 500000/62.83 = 7958 Hz ≈ 7.96 kHz."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A precision rectifier using an op-amp is used to",
     "options": [
      "Rectify high-power AC supplies",
      "Rectify signals smaller than the diode cut-in voltage",
      "Multiply the input voltage",
      "Generate square waves"
     ],
     "answer": 1,
     "explanation": "An ordinary diode cannot rectify signals below its cut-in voltage (about 0.7 V). When the diode is placed in the feedback loop of an op-amp, its drop is divided by the open-loop gain, so the circuit behaves as an ideal diode and rectifies millivolt signals. Precision diodes are used in precision rectifiers, peak detectors, clippers and clampers."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Match List I with List II and select the correct answer :<table class=\"match\"><tr><th>List I</th><th>List II</th></tr><tr><td>(a) Astable multivibrator</td><td>1. One-shot</td></tr><tr><td>(b) Monostable multivibrator</td><td>2. Flip-flop</td></tr><tr><td>(c) Bistable multivibrator</td><td>3. Free-running oscillator</td></tr><tr><td>(d) Schmitt trigger</td><td>4. Squaring circuit</td></tr></table>",
     "options": [
      "a-1, b-3, c-2, d-4",
      "a-3, b-2, c-1, d-4",
      "a-4, b-1, c-2, d-3",
      "a-3, b-1, c-2, d-4"
     ],
     "answer": 3,
     "explanation": "Astable multivibrator: no stable state; it switches continuously between two quasi-stable states (free-running oscillator) (a-3).<br>Monostable multivibrator: one stable state; it gives one pulse for each trigger (one-shot) (b-1).<br>Bistable multivibrator: two stable states; it is a flip-flop (c-2).<br>Schmitt trigger: converts a slowly varying input into a square wave (squaring circuit) (d-4)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 555 timer is connected as a monostable multivibrator with R = 10 kΩ and C = 10 μF. The width of the output pulse is",
     "options": [
      "0.069 s",
      "1.1 s",
      "0.11 s",
      "0.1 s"
     ],
     "answer": 2,
     "explanation": "For the 555 monostable, pulse width T = 1.1RC.<br>T = 1.1 × 10 × 10<sup>3</sup> × 10 × 10<sup>−6</sup> = 1.1 × 0.1 = 0.11 s."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A voltage controlled oscillator is a circuit whose",
     "options": [
      "Output frequency is controlled by an input control voltage",
      "Output voltage is controlled by the input frequency",
      "Output amplitude is controlled by the load",
      "Output frequency is fixed by a crystal"
     ],
     "answer": 0,
     "explanation": "In a VCO the frequency of oscillation varies, ideally linearly, with a DC control voltage: it is a voltage-to-frequency converter.<br>The IC 566 is a VCO. VCOs are used in phase-locked loops (IC 565), frequency modulation, function generators and frequency synthesisers."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the 555 timer astable multivibrator shown in the figure, the duty cycle of the output is",
     "options": [
      "50%",
      "60%",
      "66.7%",
      "33.3%"
     ],
     "answer": 1,
     "explanation": "The capacitor charges through R<sub>A</sub> + R<sub>B</sub> and discharges through R<sub>B</sub>.<br>T<sub>high</sub> = 0.693(R<sub>A</sub> + R<sub>B</sub>)C and T<sub>low</sub> = 0.693 R<sub>B</sub>C.<br>Duty cycle = T<sub>high</sub>/(T<sub>high</sub> + T<sub>low</sub>) = (R<sub>A</sub> + R<sub>B</sub>)/(R<sub>A</sub> + 2R<sub>B</sub>).<br>Duty cycle = (10 + 20)/(10 + 40) = 30/50 = 0.6 = 60%.",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 555 timer astable multivibrator has R<sub>A</sub> = 10 kΩ, R<sub>B</sub> = 20 kΩ and C = 0.1 μF. Its frequency of oscillation is",
     "options": [
      "144 Hz",
      "480 Hz",
      "200 Hz",
      "288 Hz"
     ],
     "answer": 3,
     "explanation": "f = 1.44/((R<sub>A</sub> + 2R<sub>B</sub>)C).<br>R<sub>A</sub> + 2R<sub>B</sub> = 10 + 40 = 50 kΩ.<br>f = 1.44/(50 × 10<sup>3</sup> × 0.1 × 10<sup>−6</sup>) = 1.44/(5 × 10<sup>−3</sup>) = 288 Hz."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The fastest of the following logic families is",
     "options": [
      "TTL",
      "CMOS",
      "ECL",
      "DTL"
     ],
     "answer": 2,
     "explanation": "In emitter-coupled logic the transistors are never driven into saturation, so there is no storage-time delay.<br>Its propagation delay is about 1 ns or less, the lowest of all the families. The price is a high power dissipation and a small noise margin."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The logic family with the lowest power dissipation is",
     "options": [
      "CMOS",
      "ECL",
      "TTL",
      "DTL"
     ],
     "answer": 0,
     "explanation": "In a CMOS gate one of the complementary transistors (PMOS or NMOS) is always off in the steady state, so there is no DC path from the supply to ground.<br>The static power dissipation is of the order of nanowatts; power is drawn only during switching. This, with its high packing density, makes CMOS the choice for VLSI chips."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The input stage of a standard TTL NAND gate uses",
     "options": [
      "A diode bridge",
      "A multiple-emitter transistor",
      "A differential amplifier",
      "A CMOS inverter"
     ],
     "answer": 1,
     "explanation": "In TTL the input logic is performed by a multiple-emitter transistor, each emitter acting as one input.<br>The output stage is a totem-pole (active pull-up) circuit, which gives fast switching. Standard TTL works on a 5 V supply and has a fan-out of 10."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In diode-transistor logic (DTL),",
     "options": [
      "The logic is performed by transistors and the inversion by diodes",
      "Only MOS transistors are used",
      "The transistors operate only in the active region",
      "The logic is performed by diodes and the inversion by a transistor"
     ],
     "answer": 3,
     "explanation": "A DTL gate has a diode AND (or OR) network at the input, followed by a transistor inverter that also restores the logic levels.<br>The basic DTL gate is a NAND gate. DTL was superseded by TTL, in which the input diodes are replaced by a multiple-emitter transistor."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The fan-out of a logic gate is the",
     "options": [
      "Number of inputs of the gate",
      "Number of supply voltages it needs",
      "Maximum number of similar gates that its output can drive",
      "Time taken for the output to change"
     ],
     "answer": 2,
     "explanation": "Fan-out is the maximum number of inputs of gates of the same family that the output of a gate can drive without the logic levels going out of their specified limits.<br>Fan-in is the number of inputs of the gate. MOS and CMOS families have a very high fan-out because of their very high input impedance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The universal logic gates are",
     "options": [
      "NAND and NOR",
      "AND and OR",
      "XOR and XNOR",
      "AND and NOT"
     ],
     "answer": 0,
     "explanation": "Any Boolean function can be realised using NAND gates alone or NOR gates alone, since AND, OR and NOT can each be built from them.<br>Hence NAND and NOR are called universal gates."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The logic gate whose output is 1 only when all its inputs are 0 is the",
     "options": [
      "OR gate",
      "NOR gate",
      "NAND gate",
      "AND gate"
     ],
     "answer": 1,
     "explanation": "NOR output Y = (A + B)′. It is 1 only when A = 0 and B = 0; if any input is 1 the output is 0.<br>(A NAND gate gives 0 only when all the inputs are 1.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The output of a two-input XOR gate is 1 when",
     "options": [
      "Both inputs are 0",
      "Both inputs are 1",
      "Both inputs are the same",
      "The two inputs are different"
     ],
     "answer": 3,
     "explanation": "Y = A ⊕ B = A′B + AB′.<br>It is 1 when the inputs are different (01 or 10) and 0 when they are the same. It is used in adders, comparators and parity generators and checkers."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The minimum number of two-input NAND gates required to realise a two-input XOR gate is",
     "options": [
      "2",
      "3",
      "4",
      "5"
     ],
     "answer": 2,
     "explanation": "Let P = (AB)′. Then Q = (A·P)′ and R = (B·P)′, and Y = (Q·R)′ = A ⊕ B.<br>This uses four NAND gates. (Five NOR gates are needed for XOR.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the logic circuit shown in the figure, the output Y is (A′ denotes the complement of A.)",
     "options": [
      "AB + C′",
      "(A + B)C′",
      "AB + C",
      "(AB)′ + C"
     ],
     "answer": 0,
     "explanation": "The upper gate is an AND gate; its output is AB.<br>The lower gate is an inverter; its output is C′.<br>These two signals are the inputs of the OR gate.<br>Y = AB + C′.",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "According to De Morgan's theorem, (A + B)′ is equal to (A′ denotes the complement of A.)",
     "options": [
      "A′ + B′",
      "A′B′",
      "AB",
      "A + B"
     ],
     "answer": 1,
     "explanation": "De Morgan's theorems: (A + B)′ = A′B′ and (AB)′ = A′ + B′.<br>The complement of a sum equals the product of the complements."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Boolean expression A + A′B simplifies to (A′ denotes the complement of A.)",
     "options": [
      "A",
      "B",
      "AB",
      "A + B"
     ],
     "answer": 3,
     "explanation": "Using the distributive law A + BC = (A + B)(A + C):<br>A + A′B = (A + A′)(A + B) = 1 · (A + B) = A + B."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Boolean expression (A + B)(A + C) simplifies to",
     "options": [
      "AB + C",
      "A + B + C",
      "A + BC",
      "ABC"
     ],
     "answer": 2,
     "explanation": "(A + B)(A + C) = AA + AC + AB + BC = A + AC + AB + BC.<br>= A(1 + C + B) + BC = A + BC.<br>(This is the distributive law of OR over AND.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Karnaugh map of a function F(A, B, C, D) is shown in the figure. The minimised expression for F is (B′ denotes the complement of B.)",
     "options": [
      "B′D′",
      "A′C′",
      "BD",
      "B′D′ + A′C′"
     ],
     "answer": 0,
     "explanation": "The 1s are in the cells AB CD = 0000, 0010, 1000 and 1010, i.e. minterms 0, 2, 8 and 10: the four corner cells.<br>The four corners are adjacent (the map wraps around), so they form one group of four. Within the group A changes (0 and 1) and C changes (0 and 1), so they are eliminated. B = 0 and D = 0 throughout.<br>F = B′D′.",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The function F(A, B, C) = Σm(1, 3, 5, 7), with A as the most significant bit, simplifies to",
     "options": [
      "A",
      "C",
      "B",
      "A′C"
     ],
     "answer": 1,
     "explanation": "Minterms 1, 3, 5 and 7 are 001, 011, 101 and 111.<br>In all four, C = 1, while A and B take every combination of values.<br>They form one group of four on the K-map, so A and B are eliminated: F = C."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a half adder with inputs A and B, the sum and carry outputs are respectively",
     "options": [
      "A + B and AB",
      "AB and A ⊕ B",
      "A ⊕ B and A + B",
      "A ⊕ B and AB"
     ],
     "answer": 3,
     "explanation": "Truth table: 0 + 0 = 0 carry 0; 0 + 1 = 1 carry 0; 1 + 0 = 1 carry 0; 1 + 1 = 0 carry 1. Sum = A′B + AB′ = A ⊕ B (XOR gate).<br>Carry = AB (AND gate)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of full adders required to construct a 4-bit parallel adder that also accepts an input carry is",
     "options": [
      "2",
      "3",
      "4",
      "8"
     ],
     "answer": 2,
     "explanation": "An n-bit parallel (ripple-carry) adder needs one full adder for each bit position. For 4 bits with a carry input, 4 full adders are required.<br>(If there is no input carry, the least significant stage can be a half adder: 3 full adders and 1 half adder.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A decoder with 4 input lines can have a maximum of",
     "options": [
      "16 output lines",
      "8 output lines",
      "4 output lines",
      "2 output lines"
     ],
     "answer": 0,
     "explanation": "A decoder with n inputs has up to 2<sup>n</sup> outputs, one for each input combination. For n = 4: 2<sup>4</sup> = 16 outputs (a 4-to-16 line decoder)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Gray code equivalent of the binary number 1011 is",
     "options": [
      "1101",
      "1110",
      "1010",
      "0110"
     ],
     "answer": 1,
     "explanation": "Rule: the first Gray bit is the same as the first binary bit; each following Gray bit is the XOR of the adjacent pair of binary bits.<br>Binary: 1 0 1 1.<br>G<sub>3</sub> = 1; G<sub>2</sub> = 1 ⊕ 0 = 1; G<sub>1</sub> = 0 ⊕ 1 = 1; G<sub>0</sub> = 1 ⊕ 1 = 0.<br>Gray code = 1110. (Gray code is a non-weighted, unit-distance code.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of select lines required for an 8 : 1 multiplexer is",
     "options": [
      "8",
      "2",
      "4",
      "3"
     ],
     "answer": 3,
     "explanation": "A multiplexer with 2<sup>n</sup> data inputs needs n select lines.<br>8 = 2<sup>3</sup>, so 3 select lines are required."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the 4 : 1 multiplexer shown in the figure, with select inputs S<sub>1</sub> = A and S<sub>0</sub> = B, the output Y is",
     "options": [
      "A + B",
      "AB",
      "A ⊕ B",
      "(A ⊕ B)′"
     ],
     "answer": 2,
     "explanation": "Y = S<sub>1</sub>′S<sub>0</sub>′I<sub>0</sub> + S<sub>1</sub>′S<sub>0</sub>I<sub>1</sub> + S<sub>1</sub>S<sub>0</sub>′I<sub>2</sub> + S<sub>1</sub>S<sub>0</sub>I<sub>3</sub>.<br>With I<sub>0</sub> = 0, I<sub>1</sub> = 1, I<sub>2</sub> = 1 and I<sub>3</sub> = 0:<br>Y = A′B′(0) + A′B(1) + AB′(1) + AB(0) = A′B + AB′.<br>Y = A ⊕ B.",
     "figures": [
      "data:image/png;base64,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q03XOjs7u7q6Xr16VXk9840cHR1btGghhCgoKCgvLzddZWdn5+7ufouagUbCCGti6T/3sLCwG7/Drq6uhYWFt/jUm2++WeuX/6OPPiovL7exqX02bzAY8vPz1Z14eXldt8GLL75oNBonTpx4s39c4eHhymeffvrp61b5+/tL/YuSzaK/RVautLT06NGj69ate/zxx9UvpI2NzZdffvnLL7+cP39e2+H4llgXS8+Y6urq9PT0t99++7pf2e+///7NPnLt2rU2bdqYbmxjY7N79+6LFy8qG5SUlOzbt890m/79+//xxx+lpaWm+6msrExLS5s9e7YQYvLkyRkZGTU1NUajsaamJj09/YMPPjAdYvTo0enp6dXV1cpna2pqMjIyIiIihBCjRo36448/rl27Ju0vqSFY9LfIypk+erlWlZWVGg7Ht8S6WHrGKDZs2CD+9xaN9u3bq7/Qr6PcAWC6sa2t7Y2bdejQQd1gzJgxNxt61apVQoiPPvroxlWmL4BydXXNzMw0Xbt9+3ZbW9uePXuWl5fX709rlhrBtwgNg3P+sFSPPfaY2k5PT9+4cWOtm73//vtCiIEDB8qu5+OPP1bOvgghioqK/vOf/6irMjMzo6KiWrZsmZKS4ujoKLsSwHxIzJjMzMydO3ceOnRI3hCwZn369Onatau6eN3RKsWPP/74xx9/hISE9OzZU3Y9rVu3XrRokbr4/fffr1y5UghRXl4eERFRUFCwevVqb29v2WUAZkVKxpSUlMyaNcvf379v375TpkyRMQQghDA9srxjx46jR49et4EyiZkxY0bD1DNu3Lj+/furi9OmTcvLy5swYcKBAwcWLFjw6KOPNkwZgPnQPmNWrVrVqVOn+fPnq2+NBiSJiooyfUzshx9+aLo2NTX1+++/b9++/RNPPNFgJX322WdNmzZV2vn5+SEhIStWrIiKimqwnAPMipYZc+TIkUceeWTEiBHZ2dka7ha4GQcHB9PTHl999dWlS5fUReVis6lTp97s6mQZfH1933rrLXXx5MmTgYGBy5Yta7ACALOi5T2YixYtsrW1jYuLKy8vf+mllzTcMxrYxo0b1dfkKYKDg/v27atXPbcwYcIEddJcXl7+2WefzZo1Swhx+fLlxMTE5s2bjx8/voFLmjp16jfffPP7778ri0VFRUaeHQlrpeX/75YtW7Zjx46JEye2atVKw92i4QUGBvr7+ycnJ8+cOXPbtm0BAQGavx1PK61atYqKilIXly5dqrwS45NPPiktLX3++eddXFwauCQbG5tPP/1UXczMzHzttdcauAbATGiZMfb29hruDTry9fWNiIjo2LGjECIoKGjo0KE33uVuPqZNm6a2s7Ozk5OTKyoq4uLi7Ozs9LrkRLmNRrV06dJffvlFl0oAfXF/DCxely5dHnnkEXXxww8//Oabb3JycoYPH37PPfc0fD0pKSkLFy4cMGDA/fffr/QYjcbnnnvuukeWAdaAjEFjYDqV2bt3b0xMjKjnJcums/BbnD5RVtnZ3fRE5vHjx8eNG9euXbtVq1bFx8fb2toq/ampqTJeZAuYOTIGjcGwYcN8fX3Vxdzc3D59+nTv3r3ue2jZsqXavnz58s02U1bd7DHPRUVFERERVVVV33333V133dW9e/fp06era9977z1uSYa1IWPQGNjY2EyePNm0p773ozz44INqe9++fdc9xl+1d+9eIUTnzp1rXTt27NgTJ07897//Vfc2b9485bSWEKKqqio6Olq5JAGwEpaRMQZoRO+fpETR0dHqJWQdOnQYOnRovT5uenHahQsX4uPjb9zm1KlTycnJ/v7+AQEBN66dP3/+d999N2nSpNGjR6udTZo0+fzzz9W/+UOHDr377rv1KgywaJaRMcA/at68+dixY5X2tGnT6nvfZUhIyFNPPaUuTpkyZcmSJabPqvjpp58ee+yx8vLy+fPn3/jx7du3z5kzJyQkRHl6jalHH3303//+t7o4b9681NTUetUGWC4yBpbkypUrv/zyy/bt24UQ+/fv/+GHH86dO6euffHFFw0GQ4sWLcaNG6d2ZmZmbt269eDBg2qP0WhctWqV8hIX052vWLFCnf1UVFRMnTpVOafSq1evNm3ahIWFZWZmLliwQHkNjKKmpuavv/5KTEyMioqqqal58sknU1NTTY+GVVVV/fnnnz169FCnMuXl5aNHj163bt3Zs2e1/KsBzJOMFwYkJiaq+w8JCZExBG5PvX7uytsbp06dKruqugsNDb3xO6zcSK8IDw+PiYlRF69cuXKLL3+tbzZLTk7u16/fdU/gb9KkybBhw/bs2XPdxnv27Llxt0lJSeoGSUlJNxu91tfYWAp5vz3QyGj5LBk0eh988MHq1as9PDxqamqaNGnyxhtvBAUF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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A demultiplexer",
     "options": [
      "Routes a single input to one of several outputs, as chosen by the select lines",
      "Selects one of several inputs and routes it to a single output",
      "Converts binary code to Gray code",
      "Adds two binary numbers"
     ],
     "answer": 0,
     "explanation": "A 1-to-2<sup>n</sup> demultiplexer has one data input, n select lines and 2<sup>n</sup> outputs. The select lines decide which output receives the data.<br>It is the reverse of a multiplexer. A decoder with an enable input can be used as a demultiplexer."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The main difference between a latch and a flip-flop is that",
     "options": [
      "A latch has two outputs and a flip-flop has one",
      "A latch is level-triggered and a flip-flop is edge-triggered",
      "A latch can store two bits",
      "A latch needs a clock and a flip-flop does not"
     ],
     "answer": 1,
     "explanation": "A latch is transparent: its output follows the input for as long as the enable (clock level) is active.<br>A flip-flop changes state only at the rising or falling edge of the clock.<br>Both are bistable elements that store one bit."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The inputs of a JK flip-flop that produce the toggle mode are",
     "options": [
      "J = 0, K = 0",
      "J = 0, K = 1",
      "J = 1, K = 0",
      "J = 1, K = 1"
     ],
     "answer": 3,
     "explanation": "JK flip-flop: 00 no change; 01 reset (Q = 0); 10 set (Q = 1); 11 toggle (Q changes to its complement).<br>Characteristic equation: Q<sub>n+1</sub> = JQ<sub>n</sub>′ + K′Q<sub>n</sub>. With J = K = 1, Q<sub>n+1</sub> = Q<sub>n</sub>′."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The flip-flop known as the delay flip-flop is the",
     "options": [
      "SR flip-flop",
      "JK flip-flop",
      "D flip-flop",
      "T flip-flop"
     ],
     "answer": 2,
     "explanation": "In a D flip-flop the output takes the value of the D input at the clock edge: Q<sub>n+1</sub> = D. The input appears at the output after a delay of one clock period, hence the name delay (or data) flip-flop. It is the basic element of registers."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The race-around condition in a JK flip-flop is eliminated by using",
     "options": [
      "A master-slave configuration",
      "A higher supply voltage",
      "An SR latch in its place",
      "A wider clock pulse"
     ],
     "answer": 0,
     "explanation": "With J = K = 1 and a level clock whose width exceeds the propagation delay, the output toggles repeatedly during one clock pulse: the race-around condition.<br>In a master-slave flip-flop the master responds while the clock is high and the slave copies the master only when the clock goes low, so the output changes only once per clock pulse.<br>Edge triggering also removes the problem."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The minimum number of flip-flops required to construct a mod-10 (decade) counter is",
     "options": [
      "3",
      "4",
      "5",
      "10"
     ],
     "answer": 1,
     "explanation": "n flip-flops give a maximum of 2<sup>n</sup> states.<br>2<sup>3</sup> = 8 is less than 10, and 2<sup>4</sup> = 16 is greater than 10.<br>Hence 4 flip-flops are required; the six unused states are skipped."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A clock of frequency 50 kHz is applied to a mod-10 counter. The frequency at the output of the last flip-flop is",
     "options": [
      "500 kHz",
      "50 kHz",
      "3.125 kHz",
      "5 kHz"
     ],
     "answer": 3,
     "explanation": "A mod-N counter divides the clock frequency by N.<br>Output frequency = 50 kHz/10 = 5 kHz."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 4-bit ripple counter uses flip-flops having a propagation delay of 25 ns each. The maximum clock frequency at which it can operate reliably is",
     "options": [
      "40 MHz",
      "2.5 MHz",
      "10 MHz",
      "100 MHz"
     ],
     "answer": 2,
     "explanation": "In a ripple (asynchronous) counter the clock ripples through the flip-flops, so the total delay is n × t<sub>pd</sub>.<br>Total delay = 4 × 25 ns = 100 ns.<br>f<sub>max</sub> = 1/(n t<sub>pd</sub>) = 1/(100 × 10<sup>−9</sup>) = 10 MHz."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of states in a Johnson (twisted-ring) counter using 4 flip-flops is",
     "options": [
      "8",
      "4",
      "16",
      "15"
     ],
     "answer": 0,
     "explanation": "In a Johnson counter the complemented output of the last flip-flop is fed back to the first.<br>With n flip-flops it has 2n states: 2 × 4 = 8.<br>(A ring counter has n = 4 states; a binary counter has 2<sup>n</sup> = 16 states.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of clock pulses required to load an 8-bit word serially into an 8-bit shift register is",
     "options": [
      "1",
      "8",
      "16",
      "7"
     ],
     "answer": 1,
     "explanation": "In serial loading one bit enters the register at each clock pulse.<br>An 8-bit word therefore needs 8 clock pulses.<br>(In parallel loading all the bits are entered with one clock pulse.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Shifting a binary number in a register one position to the left, with a 0 entering at the least significant bit, is equivalent to",
     "options": [
      "Dividing the number by 2",
      "Adding 2 to the number",
      "Complementing the number",
      "Multiplying the number by 2"
     ],
     "answer": 3,
     "explanation": "Each left shift moves every bit to the next higher weight, so the value is doubled. Example: 0011 (3) shifted left gives 0110 (6).<br>A right shift divides the number by 2."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A Schmitt trigger is",
     "options": [
      "An amplifier with negative feedback and a linear output",
      "A free-running oscillator",
      "A comparator with positive feedback that exhibits hysteresis",
      "A one-shot multivibrator"
     ],
     "answer": 2,
     "explanation": "Positive feedback gives the circuit two different threshold levels: the upper trigger point (UTP) and the lower trigger point (LTP).<br>The output switches high when the input crosses the UTP and returns only when the input falls below the LTP. The difference UTP − LTP is the hysteresis.<br>It converts slowly varying or noisy signals into clean square waves and prevents false triggering by noise."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a programmable logic array (PLA),",
     "options": [
      "Both the AND array and the OR array are programmable",
      "The AND array is fixed and the OR array is programmable",
      "The AND array is programmable and the OR array is fixed",
      "Both the AND array and the OR array are fixed"
     ],
     "answer": 0,
     "explanation": "PLA: programmable AND array and programmable OR array.<br>PROM: fixed AND array (a full decoder) and programmable OR array.<br>PAL: programmable AND array and fixed OR array."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of address lines required for a 64 K × 8 memory chip is",
     "options": [
      "8",
      "16",
      "64",
      "13"
     ],
     "answer": 1,
     "explanation": "Number of memory locations = 64 K = 64 × 1024 = 65536 = 2<sup>16</sup>.<br>Hence 16 address lines are required.<br>(The 8 in 64 K × 8 is the word length, which needs 8 data lines.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The basic logic element of a field programmable gate array (FPGA) is the",
     "options": [
      "Fusible-link diode matrix",
      "Fixed OR array",
      "Mask-programmed ROM cell",
      "Configurable logic block based on look-up tables"
     ],
     "answer": 3,
     "explanation": "An FPGA consists of an array of configurable logic blocks (CLBs), programmable interconnections and input/output blocks.<br>Each CLB contains look-up tables (small RAMs that can realise any function of their inputs), flip-flops and multiplexers.<br>The configuration is usually stored in SRAM cells, so the device can be reprogrammed by the user any number of times."
    }
   ]
  }
 ]
};
