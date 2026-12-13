// TNPSC AE (Electrical) – Electrical Machines. Converted from the author's question paper and solution bank PDFs.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-machines-01"] = {
 "id": "tnpsc-ae-machines-01",
 "exam": "TNPSC AE",
 "title": "Electrical Machines – Test 1",
 "duration": 90,
 "negativeFraction": 0,
 "answerNotKnown": true,
 "instructions": [
  "100 questions on Electrical Machines, covering DC machines, transformers, induction, synchronous and special machines. 90 minutes.",
  "Machines carries a big share of the marks. Strong preparation here gives you a real lead.",
  "Each question carries 1½ marks (150 marks in all) and has five options, (A) to (E). Choose (E) Answer not known only if you really cannot work it out. There is no negative marking.",
  "The timer keeps running even if you close the page. The test submits itself when the time is over.",
  "After you submit, read the solutions carefully — they explain every step and turn each question into quick revision."
],
 "sections": [
  {
   "name": "Electrical Machines",
   "questions": [
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The armature core of a DC machine is built of thin laminations in order to reduce",
     "options": [
      "Hysteresis loss",
      "Armature copper loss",
      "Eddy current loss",
      "Friction loss"
     ],
     "answer": 2,
     "explanation": "The armature core rotates in the field, so an alternating flux passes through it and EMFs are induced in the core itself.<br>Thin laminations insulated from each other break up the paths of the circulating (eddy) currents and increase their resistance.<br>Eddy current loss is proportional to the square of the lamination thickness, so it is greatly reduced. (Hysteresis loss is reduced by using silicon steel.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The function of the commutator in a DC generator is to",
     "options": [
      "Convert the alternating EMF induced in the armature conductors into a direct voltage at the brushes",
      "Reduce the armature reaction",
      "Increase the generated EMF",
      "Support the armature winding mechanically"
     ],
     "answer": 0,
     "explanation": "The EMF induced in each armature conductor is alternating, because the conductor passes under north and south poles in turn.<br>The commutator, together with the brushes, reverses the connection of each coil to the external circuit at the instant its EMF reverses.<br>It therefore acts as a mechanical rectifier in a generator (and as an inverter in a motor)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A lap winding is suitable for ––––––– machines.",
     "options": [
      "High-voltage, low-current",
      "Low-voltage, high-current",
      "High-voltage, high-current",
      "Low-voltage, low-current"
     ],
     "answer": 1,
     "explanation": "In a lap winding the number of parallel paths A equals the number of poles P. A large number of parallel paths means a large total current but few conductors in series per path, hence a low voltage.<br>Lap winding is therefore used for low-voltage, high-current machines. A wave winding (A = 2) suits high-voltage, low-current machines."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 4-pole, wave-wound DC generator has 240 armature conductors and a flux per pole of 0.02 Wb. The EMF generated at 1500 rpm is",
     "options": [
      "120 V",
      "480 V",
      "60 V",
      "240 V"
     ],
     "answer": 3,
     "explanation": "E = φZNP/(60A).<br>For a wave winding, A = 2.<br>E = (0.02 × 240 × 1500 × 4)/(60 × 2) = 28800/120 = 240 V.<br>(With a lap winding, A = P = 4, the EMF would be 120 V.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A DC generator develops an EMF of 220 V at 1000 rpm. If the flux remains unchanged, the EMF at 1200 rpm is",
     "options": [
      "183.3 V",
      "264 V",
      "220 V",
      "316.8 V"
     ],
     "answer": 1,
     "explanation": "E = φZNP/(60A), so E ∝ φN. With constant flux, E ∝ N.<br>E<sub>2</sub> = E<sub>1</sub> × N<sub>2</sub>/N<sub>1</sub> = 220 × 1200/1000 = 264 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The shunt field winding of a DC machine has",
     "options": [
      "A few turns of thick wire",
      "Many turns of thick wire",
      "Many turns of fine wire",
      "A few turns of fine wire"
     ],
     "answer": 2,
     "explanation": "The shunt field is connected across the armature terminals, so it must have a high resistance to take only a small current.<br>It is made of many turns of fine wire. The required ampere-turns are obtained from the large number of turns.<br>(A series field carries the full armature current and has a few turns of thick wire.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the DC shunt generator shown in the figure, the terminal voltage is 230 V and the load current is 48 A. The generated EMF is",
     "options": [
      "240 V",
      "220 V",
      "239.6 V",
      "230 V"
     ],
     "answer": 0,
     "explanation": "Shunt field current I<sub>sh</sub> = V/R<sub>sh</sub> = 230/115 = 2 A.<br>Armature current I<sub>a</sub> = I<sub>L</sub> + I<sub>sh</sub> = 48 + 2 = 50 A.<br>Generated EMF E<sub>g</sub> = V + I<sub>a</sub>R<sub>a</sub> = 230 + 50 × 0.2 = 230 + 10 = 240 V.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAt4AAAFgCAIAAAAD3umQAAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3deWBMV+P/8ZMFiYQsthD7UmtiTT2EqgqKaj3aIkG19rYalFbReuiirdJW1Pal1iykWmqvXYk8obaEIiIJgpAEkURCZjK/P86v9zvfLGOSzGRukvfrrzt37nJmuDefOfcsVjqdTgAAAKiDtaULAAAA8L+IJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEWIJgAAQEVsLV0AACiVMjMzN2/enGull5dX69atLVKeXJKTk9etW9e3b18PD49c63/99deLFy9mZWW5ubn16tWrR48ehT34L7/8cvHixRo1arz//vumKzLw/xFNAKAobGxsrKysoqOj58+fL4R45ZVX+vTpU6lSJUuX6/8bM2bM9u3bnZ2d9aPJtm3bRo4c6ezsPGnSJGdn53379n3xxRf9+/ffsmWLvb29kUfOzs5+7733kpOTraysBgwY0LBhQ7N8AJRnOgBAMch7aUhIiKUL8r+WL18uS7Vq1Spl5e3bt+3t7W1tbWNjY5WVvr6+QoipU6caf/Dt27fXrl27du3aQoi5c+eastyATqfT6WhrAgBlyuXLl2fOnJm3MmPr1q2ZmZleXl6NGjVSVo4cOVIIERQUZPzxAwMDhw0b5ufnJ4TYsGGD7p9wBpgK0QQAyo6nT5/6+fnNmjWrefPmud5KSEgQQri5uemvrFOnjhDi3r172dnZxhw/LS1tx44dfn5+MtPExsYeO3bMNEUH/kFbEwCwvJMnT548edLwNqNGjapSpYrhbWbPnu3i4jJ9+vSDBw/mekuGkgcPHuivvH//vhDC1dW1QoUKxpRzy5Yt9erV69SpkxDCw8MjKipq3bp1L7zwgjH7AkYimgCA5Z05c2b16tWGtxk8eLDhaHLw4MF169adO3fOysoq390/+uijM2fOpKamOjk5yZV//PGHEEK2ODFGYGDg8OHD5fLIkSM//vjjLVu2/PTTT5UrVzbyCMCzWbqxCwCUbvJeavFmsCkpKe7u7lu2bJEv+/btK/5vM1idTrd582Y7O7tu3bpt3br10KFDn332WcWKFV944YW0tDRjTpGQkGBtbX316lX58tatW9bW1uKfFieAqVBrAgBlwbhx4/r27fv6668b2GbAgAF+fn5r1qz566+/7O3tHzx4UL169W+//dbR0dGYUwQHB3fq1Klp06byZZ06dXr16rV///7169fLpieASdAMFgBKvdWrV0dGRi5evNjANg8ePOjevfu2bdt27tyZkZFx//7969evd+jQoWvXruvWrTPmLIGBgbJjjkImkkOHDt24caMYxQf+D2pNAMDyitMMNjo6evr06fv27TNc+TFv3ryzZ88uWLBgwIABck39+vV/+eUXd3f39957r3///jVr1jSw+4ULFyIjI1esWLFx40Zl5ZMnT4QQOp1uw4YNn376qeHyA0YimgCAKSUkJGzatEl52apVq/79+z9zr7/++mvFihWGtymoGezw4cM7dOgQGxsbGxurrExMTBRCnDp1ytHRsUmTJl5eXnJYfW9vb/19q1at2qlTpyNHjmzbtm38+PEGzr5x40YvL685c+bkWr906dK9e/euX7+eaAKTsXRjFwAo3eS9VL8ZbEJCQps2bWrXrh0TE5OdnW3WsxszHsmYMWOePn0qly9evJjrCG+88YYQYvbs2QbOkpOTU69eveXLl+d9a9u2bfLIx48fN+UHQzlGrQkAmJi7u7uDg0NaWlqTJk3MfS4bGxtlWHp9S5Ys+fvvv0eMGOHt7d2yZcsKFSpUqlTpyZMnGRkZubZ89OiREMJwt+QjR47cuXNHhphcXn75ZScnp9TU1HXr1uWqkgGKhmgCAKWYlZXVxIkT867ftm3b33//3aNHj7Fjx8o13t7ehw4dOnPmjJeXl7JZdnb2mTNnhBDdunUzcJbAwMDevXtXr14971uVKlUaNGjQ+vXrQ0NDAwICjJ8mECgIPXQAoFyYO3eura3tggULrly5Itc8efJk8uTJycnJAwYMMFDhkZWV9euvvxoYlm3o0KFCiEePHm3dutXkxUY5RDQBgKJITU318fGRc9AIIcaOHevl5bV9+3bLlsqA7t2779u3z9nZ2cPDo23btt7e3nXq1AkODv7www9DQ0ML2qt379716tVLTU319/fv0qXLkSNH9N89c+ZM9+7dlUFN3nnnHQ8Pj4CAALN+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cuWKtbX1hx9+aM7yAuZR/E4+ynAmRRjwozTatWuX/Ly7du0ycpe8nYd///13eZDff/+9yCVZunRp62fJ29FXun37tizAgwcP9NffvXtXrr99+/YzCxAYGFi5cuXQ0FAjC/zgwQPZ4HfChAn5dgedNWuWEKJhw4ZF6FGJojHVfaA4h8rbeXjq1KlCCCcnJyOH5XB3d58xY4aRp3vmVTN79mxjjlP8zsP56tKli8gz4FAusqK6WrVq58+fz/tuTEyMbCT79ddfG3lSFJkarqCyxwTfgo+Pj/xC09PTi380I2VmZkZFRR09enTHjh0HDhyIiIgw5k+pSSiNIfz9/Y3cJd9xTd58800hRK1atZKTk81QzGdzdXUVQly8eFF/pexR7OLi8szdAwICqlevfvToUSNPp9FotFptUlKSrF/p0KHDqlWrZARJSUlZv369nOKgT58+t27d0mq12dnZRfhQKCw13FjzRpP09HT5KKd37955RzvNq1DRxFTMFE3kI5i5c+cWtMGTJ090Ol1ISEj16tXt7OwmT5586NAh+daJEydmzJhRpUoVJyen1atXKxvDfNRwBZU9xW0epdFoDhw4IITw9PQsgVl509PTFy9e3KVLFycnJw8Pjx49egwcONDHx6dz58516tSpUqXKSy+99OWXX/7111/mK0ONGjVkD1s540yRLVmyxMXF5e7du++++26ut9LT0y9evBgZGWl8W9QikJkyKipKf6X86nr37m14308//fT7778/fvy44UFK9P3P//zPlClTqlevvnXr1nPnzg0YMGDOnDlydrdt27ZNnTq1W7duERERf/zxR506db744gsjK+dRJjk4OKxcuVIIsX//fqUpmyIhISE8PDw6Olq/sZRs7BkTE3P27FmNRlOSpS2aNWvW5G1rIoSQz8cbN25c0I5NmjS5e/fusGHDrl+/vnLlyhs3bigT7gwdOvT8+fPff//9jRs3xowZk56eroyECZhJamrqpn/IPFB8xW0akpCQIBcMz71pEqGhoRMnTnzw4IEQonLlyqNHj/bx8XF3d7exsbl161ZYWNjmzZsPHz58+PDhFStWKAUzhyFDhshcEh8fX+TO0rVq1Vq4cOGYMWN++eWXTZs2KcOL/fXXX4MHDx4+fLhWq12zZs2mTZuUeinTmjBhQmho6Pbt24cOHaqs/OWXX+Rbypr9+/fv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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following is NOT a condition for the voltage build-up of a self-excited DC shunt generator?",
     "options": [
      "There must be residual magnetism in the poles",
      "The field circuit resistance must be less than the critical resistance",
      "The field connection must be such that the field flux aids the residual flux",
      "The generator must be started with full load connected"
     ],
     "answer": 3,
     "explanation": "Conditions for build-up: (i) residual magnetism; (ii) field winding connected so that its flux aids the residual flux; (iii) field circuit resistance less than the critical value; (iv) speed above the critical speed.<br>A shunt generator is started on no load. Loading it heavily at start reduces the terminal voltage and can prevent build-up, so option D is not a condition."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The effect of armature reaction in a DC generator is to",
     "options": [
      "Increase the main field flux",
      "Shift the magnetic neutral axis against the direction of rotation",
      "Distort the main field and reduce the flux per pole",
      "Reduce the armature resistance"
     ],
     "answer": 2,
     "explanation": "The armature MMF acts at right angles to the main field (cross-magnetising effect) and distorts the flux distribution under the poles.<br>Because of saturation at the crowded pole tips, the total flux per pole is reduced (demagnetising effect).<br>In a generator the magnetic neutral axis is shifted in the direction of rotation; in a motor it shifts against the direction of rotation."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Compensating windings in a DC machine are",
     "options": [
      "Placed in slots in the pole faces and connected in series with the armature",
      "Placed on the interpoles and connected across the armature",
      "Placed on the yoke and connected in series with the shunt field",
      "Placed in the armature slots along with the main winding"
     ],
     "answer": 0,
     "explanation": "The compensating winding is embedded in slots cut in the main pole faces and carries the armature current in the direction opposite to that in the armature conductors under the pole.<br>Being in series with the armature, its MMF neutralises the cross-magnetising armature reaction at all loads.<br>It is used in large machines subject to heavy overloads and sudden load changes."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Interpoles are provided in a DC machine to",
     "options": [
      "Increase the generated EMF",
      "Improve commutation",
      "Reduce the iron loss",
      "Increase the speed"
     ],
     "answer": 1,
     "explanation": "Interpoles (commutating poles) are narrow poles placed between the main poles, with their winding in series with the armature.<br>They induce in the coil undergoing commutation an EMF that cancels the reactance voltage, and they also neutralise the armature reaction in the commutating zone. The result is sparkless commutation."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A DC compound generator whose full-load terminal voltage is equal to its no-load terminal voltage is said to be",
     "options": [
      "Over-compounded",
      "Under-compounded",
      "Differentially compounded",
      "Flat (level) compounded"
     ],
     "answer": 3,
     "explanation": "In a cumulative compound generator the series field strengthens the flux as the load increases.<br>If the series field just makes up for the drop due to armature resistance and armature reaction, the full-load voltage equals the no-load voltage: flat or level compounding. Over-compounded: full-load voltage higher than no-load. Under-compounded: full-load voltage lower than no-load."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 250 V DC shunt motor takes an armature current of 40 A. If the armature resistance is 0.25 Ω, the back EMF is",
     "options": [
      "260 V",
      "250 V",
      "240 V",
      "210 V"
     ],
     "answer": 2,
     "explanation": "For a motor, V = E<sub>b</sub> + I<sub>a</sub>R<sub>a</sub>.<br>E<sub>b</sub> = V − I<sub>a</sub>R<sub>a</sub> = 250 − 40 × 0.25 = 250 − 10 = 240 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A DC motor develops a back EMF of 240 V with an armature current of 40 A when running at 1200 rpm. The torque developed by the armature is approximately",
     "options": [
      "76.4 N·m",
      "8 N·m",
      "152.8 N·m",
      "38.2 N·m"
     ],
     "answer": 0,
     "explanation": "Power developed by the armature P = E<sub>b</sub>I<sub>a</sub> = 240 × 40 = 9600 W.<br>Angular speed ω = 2πN/60 = 2π × 1200/60 = 125.66 rad/s.<br>Torque T = P/ω = 9600/125.66 = 76.4 N·m.<br>(Also T = 9.55 × E<sub>b</sub>I<sub>a</sub>/N = 9.55 × 9600/1200 = 76.4 N·m.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In an unsaturated DC series motor, if the armature current is doubled, the torque developed becomes",
     "options": [
      "Double",
      "Four times",
      "Half",
      "Eight times"
     ],
     "answer": 1,
     "explanation": "T ∝ φI<sub>a</sub>. In a series motor the field current is the armature current, so before saturation φ ∝ I<sub>a</sub>.<br>Hence T ∝ I<sub>a</sub><sup>2</sup>.<br>When I<sub>a</sub> is doubled, T becomes 2<sup>2</sup> = 4 times."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Assertion (A) : A DC series motor should never be started on no load.<br>Reason (R) : At no load the field flux of a series motor is very small, so the speed rises to a dangerously high value.",
     "options": [
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"
     ],
     "answer": 0,
     "explanation": "N ∝ E<sub>b</sub>/φ. In a series motor φ depends on the armature current.<br>At no load the current, and hence the flux, is very small, so the speed becomes dangerously high and the armature may be damaged by centrifugal forces.<br>Both statements are true and (R) explains (A). Series motors are therefore always coupled to the load directly or through gears, never by belt."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The torque versus armature current characteristics of two DC motors are shown in the figure. The curve Q corresponds to a",
     "options": [
      "DC shunt motor",
      "Separately excited DC motor",
      "Differentially compounded DC motor",
      "DC series motor"
     ],
     "answer": 3,
     "explanation": "For a shunt (or separately excited) motor the flux is constant, so T ∝ I<sub>a</sub>: a straight line through the origin, which is curve P.<br>For a series motor φ ∝ I<sub>a</sub> before saturation, so T ∝ I<sub>a</sub><sup>2</sup>: a parabola, which is curve Q. Hence curve Q is that of a DC series motor.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAjoAAAG/CAIAAADev+phAAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3de3wTVf7/8dOWWqRQLnIJlyItiEptQMAfAlUXaSuFRcALmvJdXGXhCwLtYn0s4pVULfpQHtxBBZaLbVSElcu2QFvhC7YoahehAnIPFrASAYGGIg3N74/5Ot8xTUPaJplM8nr+lZlMJqeh5N1zPmfOhNjtdgEAgH8LVbsBAADcGHEFANAA4goAoAHEFQBAA4grAIAGEFcAAA0grgAAGkBcAQA0gLgCAGgAcQUA0ADiCgCgAcQVAEADiCsAgAYQVwAADSCuAAAaQFwBADSAuAIAaABxBQDQAOIKAKABxBUAQAOIKwCABhBXAAANIK4AABpAXAEANKCR2g2om3//+9+//PKLO0d27959wIAB3m4PAMA3Qux2u9ptqIO+ffv++OOPsbGxUVFRERERYWFhO3bs+PXXX2NjY2+//farV6/+9ttvly5dMpvNTzzxxLJly9RuLwDAMzTWuxJCmEymxMREebNv374lJSWjRo1699135Z2zZs06duyYGq0DAHiF9mpXMTExHjkGAKAhGutdTZ06tXPnzjc8bMCAAc2bN/deM6qrq6urqxs10tinBwDapbEv3Keeesqdwzp37qxMte+//37VqlWlpaWVlZU6nS4xMXHs2LERERHSs2+99Zb0YPjw4XFxcbt27Vq9enVsbOw//vEPaf/GjRs/++wzs9kshGjbtq1Op/vkk0/++te/vvXWW//5z3/y8/Olw9LT02+++WYhxJIlSy5evCiEaN68+aRJk+RmXL9+PTs7Ozc3t7y8vEWLFoMHDx4/fnyTJk0a9pEAQHCwa1yfPn2EEBkZGbUdMHfu3NDQ0GHDhuXm5u7cuXPmzJmNGzfu0aPH6dOnpQP27t07fPhwIcTzzz+flJQkfSzjxo2z2+3Xrl175JFHhBCjR4/Oy8v74osvNm3aJB08ffp0u91+6dKlgoICKfksFot0wmPHjr3//vtCiFtvvVVuRmVl5aBBg8LDw998880dO3a88cYboaGhvXr1qqio8N6HAwABI8Dj6quvvgoNDe3bt6/NZpN3fvDBB0KIIUOGyHsyMjKEEIMGDdq8eXN5eXl2drYUV2+88YYQ4rHHHlOe87XXXpPjShIZGamMK7vdfuTIEYe4euWVV4QQL7zwgrxn2rRpQojMzMx6/+wAEDy0N9WiTubNm1ddXT127NiwsDB551//+tdmzZpt2bLlhx9+UB784IMPDhkypF27dgaDYfLkydevX58/f74QQh4VbAgpI5WDmUOGDBFCrF+/vuEnB4CAF+BxtXPnTiFEfHy8cmd4eLi0p6ioyOmrQkND77777gMHDpw9ezYiIkLqwDXEiRMnfv75ZyFEbGysvLNjx45CCCbcA4A7NDbVok6qq6vPnDkjhLjlllscnmrTpo0Q4tSpUy5efvLkSSFE+/btQ0MbGupSM0JDQ5OTk+WdlZWVQgir1drAkwNAMAjkuJLqVUII5UigJDw8XAhx7do1Fy+/evWqfGTDWyKEiIyMlGchykJCQhp+fgAIeIEcVzfddFOTJk2uXLlSswdz6dIlIUTLli1dvDwqKkoI8euvvza8JdKpKisr77333oafDQCCUIDXrnr27CmEOHHihMP+o0ePCiH0er2L13bv3l0IYbFYysvLXb+L1EOy1776Yvfu3UNDQ20226FDh9xrOADgDwI8rkaPHi2EKCwsVO48ePDg8ePHW7du/ac//cnFa7t06dKjRw8hxD//+U/X79KqVSvxe63LqcjIyPvuu0/8Pj8QAFBXAR5XkyZNio+PX7169bZt26Q9Fy5cmDBhQkhIyNy5c+WFLWrz+uuvCyGMRuPChQvPnj174cKFAwcO7N+/3+Gwe+65RwgxderUbdu2lZSUbNmypeZi8K+//npYWNicOXOmT59++PDhy5cvnzlz5ttvv/3+++8986MCQGBT+8KvesrPz7/vvvs6duwoDcSFh4d369YtOTlZXqtCZrFYUlNTb7rpprvvvvv+++9v2rTpbbfdtm7dOvmAJ598UpooqNPpHn744e3btytfvnLlyrZt28ofV/fu3aV1LpSXCR86dKhr167SAY0bNx41atTatWuFEI0aNUpOTt6zZ4902JYtW6TumiQkJGTAgAFFRUXe+owAIIBo7H5X9VZRUXHo0KFr16516NDh1ltvrdNrr1+/fvDgwYsXL7Zv3z42NjYrK+ull16aPn26cppfVVWVdP64uDjXnbaysrLTp0+HhYXddtttLVq0qOfPAwBBJpBnBio1bdq03lf7hoWF3XXXXfJmVVVVzWPCw8OVx7gQHR0dHR1dv5YAQNDyx9qVn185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IXr06DFs2LB//etfGzdu/PHHH7t27frcc8/ddddd5eXla9eu3blz57lz5+Li4l5++eW2bdvKp/3uu+9yc3MPHTp0/vz50NDQuLi4iRMn3nrrrUKIysrKgoKCZ5555ty5c2+++WZoaOhdd93VoUOH/Px86bXp6ek333yzEGLJkiXSSFfz5s0nTZokhDCZTD/++KMQomfPnikpKcePH1++fHlZWdnq1aul127bti0nJ+fYsWM33XRT3759n3322U6dOrn+oOx2+/r16zdt2mQ2m6urq1u0aBETEzNq1KgePXosW7ZMOmbUqFG33367ECI3N7e0tFTaOWnSpObNmxcVFRUVFQkhWrZs+d///d8XL15ctWrVli1bVq1atXz5cqef7T/+8Q8hxPXr17Ozs3Nzc8vLy1u0aDF48ODx48c3adJECLF+/foffvhBCKHX6x966KH169dv3LixrKyse/fuL774YufOnWv7GP/85z/X7bfEU+wAUC9Xrlxp1qzZjh07pM2hQ4cKIR588MGaR+7du3f48OFCiOeffz4pKUn68hk3blxZWdnrr78uhIiOju7Zs+c999zzwAMPtGrVSgjRvHlzg8HQrl27//f//t/999/ftGlTIUTPnj2rq6vl02ZkZNx+++2LFy/esWPHsmXLmjRp0rZt27Nnz9rt9q1bt2ZkZEhv9Nxzz2VkZJhMpkuXLhUUFERERAghLBaLdJJjx469//77Qohbb71V2nPy5MlXXnlFCJGSkjJ58uRGjRoJIbp27So9+8ILLwghxo4du3379lWrVrVu3bpVq1alpaUuPqiLFy8OGjQoLCzsueee2759e0FBwbvvvtupU6eMjIyqqqqvvvrq7rvvFkJ8+umn0vFnz57dunVry5YthRAnTpyw2+0XLlz47LPPhBCtW7desGCB9JQQoqysrLbP1m63V1ZWDho0KDw8/M0339yxY8cbb7wRGhraq1eviooKu91++vRp6ceMjY198MEHU1JSHn300Y4dOwohOnbsaLVaa/sY6/nr0mDEFYB6MplM0dHRcn589NFHQoiQkBCz2VzzYOlbb9CgQZs3by4vL8/Ozpa+UgsKCoQQCQkJ8pG//vprt27dhBDz5s2Td544cSIyMlIIsWfPHuU55a94u90+YcIEh1dJ37NVVVXKlkjnkePKbrcfOXJEGVd2u33Tpk3Snuzs7JMnTx45cuTOO++02+2ff/65EKJ///7ykRs2bKgtpGX/9V//JYTIyspS7nzrrbcyMjKkx9IFAMqfxW63S8khxZXdbr98+bL08c6fP//AgQMVFRV33HFHWVmZi89WSqMXXnhBPue0adOEEJmZmcofc/DgwfIBly5dkrqna9ascf0x+h61KwD1lJ2dbTAY5JnrI0aMiIqKstvtH374YW0vefDBB4cMGdKuXTuDwTB58mR5f1hYmPy4efPmI0aMEEKcO3dO3tmlS5e+ffsKIaRhOsnf//535cBUbGysEEIaXfSIbt26jRkzpnPnzt26dZN+KKkfphztTE5ODgkJ2b59+6VLl5yexGw2m0ymxo0bp6WlKfcPGTIkOjq6rk0KDQ2dOnXqnXfeGRkZuW7dultuuUV+quZn+8EHHwghnnrqKeWbCiHWr19f2/mbNWsmHWM2m+vaNm8jrgDUh8Viyc/PT01NlffcfPPNjz32mHBvfmBoaKg0AuaUNPT322+/1dx57do1eU+nTp0aN24sb0qZ56UJbNLUx6+++kr8nouSxo0b33LLLXa7vbaY3LZtW3V1dc+ePaVenaxnz57p6ekNaVKPHj2k8psD6bM9ceLEzz//7NBaqcd27NgxF6d1+uH7A1a1AFAfH3/88fXr18eNG6fc+csvvwghjh49WlRUlJCQ4O02WK3WjRs3/uc//7FYLBUVFQcPHvT2O/70009CiBkzZmRlZck7pX5VbVMiT548KYRo3769t9vm4MyZM0KI0NDQ5ORkeWdlZaWoval+jrgCUB/Z2dlPP/30qFGjHPZPnDjx9OnTq1at8nZcHT16dNCgQVeuXHnppZeGDx8eFRWVk5Nz4MAB772j3W6Xum7Tpk2TqmtKcXFxTl9VVVUl/jja6RtSUyMjI+VpmTKNrjxCXAGosyNHjnz99derVq264447HJ56/PHH586du2bNmvnz5zsdqvKUV1555dSpU0uXLv3b3/4m7SksLPTe2wkhQkJCmjVrdunSpS5dutx7771uvkqa6Kisw/lGVFSUEKKystL9pvo5alcA6iw7O7tXr141s0oI8cQTTwghLl269K9//curbdi7d6/4vaRUJ1Lfwl6vS06lH3n//v3uv6RXr15CiO+++07qZnm8SbXp3r17aGiozWY7dOiQB0+rIuIKQJ3l5OQYDAanT917771dunQR3l+QSZq5cOHCBRfHhIaGij/OzhC/d3ekklJdpaSkCCGWL19eXV3t5kseeOCB9u3b//rrrytWrKjtmIY0qTaRkZH33Xef+H1+YEM4/Rh9j7gCUDdffvnl8ePHn3zyydoOGD16tBDi888/P3XqlPea0a9fPyGE0Wjcv3///v37s7OzP/74Y4djpEuI/vnPf16+fPnYsWNSxtxzzz1CiKlTp27btq2kpGTLli3yuhI3NHXqVJ1O980334wcOfLrr7++ePGixWL5/vvvpSUnnAoPD1+8eHFoaOiUKVNeeeUV6ZKpc+fOHTx4cOvWrdIxUpPefffdTz/9dM+ePf/zP/+zaNGi2mbGu+/1118PCwubM2fO9OnTDx8+fPny5TNnznz77bfff/99nc7j9GNUgapXfQHQkv379997773SEj4dOnR48MEHlRfb2u32lStX9u7dWzpACNGsWbN+/fpt3779ySefbNOmjRBCp9M9/PDD27dvl46fPXv2nXfeKYRo0qTJQw89tHXr1lOnTj366KPt2rUTQrRt23bUqFFHjhz54osvUlJSpAnW3bp1e/nll+12+5kzZ3r27Cm9UVhY2OjRo9euXSuEaN269ZNPPimdf/ny5fIch7vuuuvq1at2u/3QoUNdu3aVdjZu3HjUqFHSCxs1apScnLxnz55Zs2ZJiyFFRkYOHjx48eLFyp/x8OHDSUlJytkK3bp1W7ZsmeuPbuvWrQ4T9zt27Dhnzhzp2crKSnlBitDQ0AEDBqxcuVL6ZPr27WsymTZt2jRw4EDpgP79+z/77LPymWv7bCVbtmzp0aOH/KYhISEDBgwoKiqy2+0LFy6Uf8xhw4ZJOfr4449LZ+vQoUN6erqLj9H3WDMQgFZdv379yJEjFy9evP3221u0aOH0mJ9++qmsrCw6Olo5lbyqqurQoUPXrl2Li4uT1mSqq/Pnzx87dsxms3Xu3Fm6mMkd5eXlJ0+eDA8Pj46OllJBZrfbT5w4YbFYunfvLq+x5CllZWWnT58OCwu77bbbavugXHP6MfoYcQUA0ABqVwAADSCuAAAaQFwBADSAuAIAaABxBQDQAOIKAKABxBUAQAOIKwCABhBXAAANIK4AABpAXAEANIC4AgBoAHEFANAA4goAoAHEFQBAA4grAIAGEFcAAA0grgAAGkBcAQA0gLgCAGgAcQUA0ADiCgCgAcQVAEADiCsAgAYQVwAADfj/qNTqWEpQthoAAAAASUVORK5CYII="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The DC motor best suited for traction and crane duty, where a very high starting torque is required, is the",
     "options": [
      "Shunt motor",
      "Differential compound motor",
      "Series motor",
      "Separately excited motor"
     ],
     "answer": 2,
     "explanation": "In a series motor T ∝ I<sub>a</sub><sup>2</sup>, so it develops a very high starting torque.<br>Its speed falls as the load increases, so the power drawn does not rise in proportion to the torque: a self-relieving property ideal for traction, cranes and hoists.<br>Shunt motors are used for constant-speed drives such as lathes and blowers."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A starter is necessary for a DC motor because",
     "options": [
      "The back EMF is zero at starting, so the armature current would be excessive",
      "The starting torque is zero",
      "The field flux is zero at starting",
      "The motor would otherwise run in the reverse direction"
     ],
     "answer": 0,
     "explanation": "I<sub>a</sub> = (V − E<sub>b</sub>)/R<sub>a</sub>. At standstill E<sub>b</sub> = 0 and R<sub>a</sub> is very small.<br>Without a starter the armature current would be V/R<sub>a</sub>, many times the rated current, damaging the commutator and windings.<br>The starter inserts resistance in series with the armature and cuts it out in steps as the motor speeds up and the back EMF builds up."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a three-point starter, the no-volt release coil is connected",
     "options": [
      "In series with the armature",
      "In series with the shunt field winding",
      "Across the supply lines directly",
      "In parallel with the starting resistance"
     ],
     "answer": 1,
     "explanation": "The no-volt (hold-on) coil carries the shunt field current. It holds the starter handle in the ON position against a spring.<br>If the supply fails or the field circuit opens, the coil is de-energised and the handle returns to the OFF position.<br>(In a four-point starter the no-volt coil is connected across the supply through a separate resistance.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Speeds above the rated (base) speed of a DC shunt motor are obtained by",
     "options": [
      "Armature resistance control",
      "Armature voltage control",
      "Increasing the field current",
      "Field weakening (flux control)"
     ],
     "answer": 3,
     "explanation": "N ∝ E<sub>b</sub>/φ. Reducing the field current by a rheostat in the field circuit reduces the flux and raises the speed.<br>Field control gives speeds above the base speed (constant-power drive).<br>Armature resistance or voltage control gives speeds below the base speed (constant-torque drive)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The Ward-Leonard system of speed control of a DC motor provides",
     "options": [
      "Speed control above base speed only",
      "Speed control in one direction only",
      "Smooth speed control over a wide range in both directions",
      "Speed control without any additional machines"
     ],
     "answer": 2,
     "explanation": "The motor armature is fed from a separately excited generator whose voltage can be varied smoothly from zero to maximum, and reversed, by its field current.<br>This gives smooth, wide-range speed control in both directions, with regenerative braking.<br>The drawback is the high cost, as two additional machines (a motor-generator set) are required."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 220 V DC shunt motor with an armature resistance of 0.5 Ω runs at 1000 rpm when the armature current is 20 A. With the flux unchanged, its speed when the armature current is 40 A is approximately",
     "options": [
      "952 rpm",
      "1050 rpm",
      "905 rpm",
      "500 rpm"
     ],
     "answer": 0,
     "explanation": "E<sub>b1</sub> = V − I<sub>a1</sub>R<sub>a</sub> = 220 − 20 × 0.5 = 210 V.<br>E<sub>b2</sub> = V − I<sub>a2</sub>R<sub>a</sub> = 220 − 40 × 0.5 = 200 V.<br>With constant flux, N ∝ E<sub>b</sub>.<br>N<sub>2</sub> = N<sub>1</sub> × E<sub>b2</sub>/E<sub>b1</sub> = 1000 × 200/210 = 952.4 rpm ≈ 952 rpm."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The method of electric braking in which the kinetic energy of the drive is returned to the supply is",
     "options": [
      "Plugging",
      "Regenerative braking",
      "Rheostatic (dynamic) braking",
      "Mechanical braking"
     ],
     "answer": 1,
     "explanation": "In regenerative braking the machine works as a generator (E<sub>b</sub> &gt; V) and feeds power back to the supply.<br>In rheostatic braking the energy is dissipated in a resistance connected across the armature.<br>In plugging the armature connections are reversed, and both the kinetic energy and additional energy from the supply are wasted in the resistance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Swinburne's test on a DC machine is",
     "options": [
      "A full-load test on series machines",
      "A regenerative test on two identical machines",
      "A brake test at rated load",
      "A no-load test used to determine the constant losses of shunt machines"
     ],
     "answer": 3,
     "explanation": "In Swinburne's test the machine is run as a motor on no load at rated voltage and speed. The no-load input, less the small armature copper loss, gives the constant losses. The efficiency at any load is then predetermined. It is economical, but it applies only to machines of constant flux (shunt and compound) and cannot be used for series machines.<br>(The regenerative test on two identical machines is Hopkinson's test.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A DC shunt machine has constant losses of 500 W and an armature resistance of 0.2 Ω. The armature current at which its efficiency is maximum is",
     "options": [
      "25 A",
      "100 A",
      "50 A",
      "2500 A"
     ],
     "answer": 2,
     "explanation": "Efficiency is maximum when the variable loss equals the constant loss.<br>I<sub>a</sub><sup>2</sup>R<sub>a</sub> = W<sub>c</sub>, so I<sub>a</sub> = √(W<sub>c</sub>/R<sub>a</sub>).<br>I<sub>a</sub> = √(500/0.2) = √2500 = 50 A."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An ideal transformer is one which has",
     "options": [
      "No losses, no leakage flux and a core of infinite permeability",
      "No core but only windings",
      "Equal primary and secondary turns",
      "A very high leakage reactance"
     ],
     "answer": 0,
     "explanation": "Ideal transformer: winding resistances are zero (no copper loss), the core has no hysteresis or eddy current loss, all the flux links both windings (no leakage), and the core permeability is infinite (no magnetising current).<br>Then V<sub>1</sub>/V<sub>2</sub> = N<sub>1</sub>/N<sub>2</sub> = I<sub>2</sub>/I<sub>1</sub> and the efficiency is 100%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 50 Hz transformer has 200 turns on its primary winding and a maximum core flux of 0.05 Wb. The RMS value of the EMF induced in the primary is",
     "options": [
      "500 V",
      "2220 V",
      "1570 V",
      "3140 V"
     ],
     "answer": 1,
     "explanation": "E = 4.44 f N φ<sub>m</sub>.<br>E<sub>1</sub> = 4.44 × 50 × 200 × 0.05 = 2220 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the number of secondary turns of a transformer is doubled and, at the same time, the primary voltage is reduced to half, the secondary voltage will",
     "options": [
      "Be doubled",
      "Be halved",
      "Become four times",
      "Remain unchanged"
     ],
     "answer": 3,
     "explanation": "V<sub>2</sub> = V<sub>1</sub> × N<sub>2</sub>/N<sub>1</sub>.<br>New secondary voltage = (V<sub>1</sub>/2) × (2N<sub>2</sub>)/N<sub>1</sub> = V<sub>1</sub>N<sub>2</sub>/N<sub>1</sub> = V<sub>2</sub>.<br>The two changes cancel, so the secondary voltage is unchanged."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a shell-type transformer,",
     "options": [
      "The windings surround the core limbs",
      "There is only one winding",
      "The core surrounds a considerable part of the windings",
      "No laminations are used"
     ],
     "answer": 2,
     "explanation": "Shell type: both windings are placed on the central limb and the core surrounds them, giving a double magnetic circuit.<br>Core type: the windings surround the limbs of the core and there is a single magnetic circuit."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "As the load on a practical transformer is increased from no load to full load at constant supply voltage, the flux in the core",
     "options": [
      "Remains approximately constant",
      "Increases in proportion to the load",
      "Decreases to zero",
      "Becomes double"
     ],
     "answer": 0,
     "explanation": "V<sub>1</sub> ≈ E<sub>1</sub> = 4.44 f N<sub>1</sub> φ<sub>m</sub>. With constant voltage and frequency, φ<sub>m</sub> is fixed.<br>When the secondary carries load current, the primary draws an additional current whose MMF cancels the secondary MMF.<br>Hence the net core flux stays practically constant at all loads (it falls very slightly because of the primary impedance drop)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The humming noise of a transformer is mainly due to",
     "options": [
      "Loose windings",
      "Magnetostriction of the core",
      "Oil circulation",
      "Leakage flux"
     ],
     "answer": 1,
     "explanation": "Magnetostriction is the small change in the dimensions of the core laminations when they are magnetised.<br>With alternating flux the laminations expand and contract twice every cycle, producing a hum at twice the supply frequency (100 Hz on a 50 Hz supply)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The open-circuit test on a transformer is conducted to determine",
     "options": [
      "The copper loss",
      "The equivalent resistance and leakage reactance",
      "The efficiency at full load directly",
      "The core loss and the shunt branch parameters"
     ],
     "answer": 3,
     "explanation": "In the open-circuit test rated voltage is applied to one winding (normally the LV winding) with the other open.<br>The no-load current is very small, so the copper loss is negligible and the wattmeter reads the core (iron) loss.<br>From the readings the no-load current, R<sub>0</sub> and X<sub>m</sub> of the shunt branch are obtained."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The short-circuit test on a transformer is normally conducted by",
     "options": [
      "Applying rated voltage to the LV side with the HV side shorted",
      "Applying rated voltage to the HV side with the LV side open",
      "Applying a reduced voltage to the HV side with the LV side short-circuited",
      "Applying a reduced voltage to the LV side with the HV side open"
     ],
     "answer": 2,
     "explanation": "The LV winding is short-circuited and a small voltage (about 5 to 10% of rated) is applied to the HV winding until full-load current flows.<br>The instruments are placed on the HV side because the current there is lower and the required voltage is conveniently measurable.<br>The wattmeter reads the full-load copper loss, and the readings give the equivalent resistance and leakage reactance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The test circuit shown in the figure is used to determine",
     "options": [
      "The iron loss of the transformer",
      "The full-load copper loss of the transformer",
      "The leakage reactance of the transformer",
      "The temperature rise of the transformer"
     ],
     "answer": 0,
     "explanation": "Rated voltage is applied to the LV winding and the HV winding is left open: this is the open-circuit (no-load) test.<br>Only the small no-load current flows, so the copper loss is negligible. The wattmeter reading is practically the iron (core) loss.<br>The copper loss and leakage reactance are found from the short-circuit test.",
     "figures": [
      "data:image/png;base64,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c3NzTExMcXExfqADQIcWLFggnByE9moqLi6uq6v705/+1LNnT1H2cuHCBVG24y5YIZCw+Nm9YDQVt8Z6fbRXYEmx8Trs9xIZMmQIIcRsNttsNkLIuXPnCCErVqz4jQDdkcsaiMsovqmvr2ctn+69996JEydKmx+X2bRp0z/+8Y/WM/vNnTt37ty5ZrP5tttuazH1FABAe+jATxs2bKAvP/vss2PHjr3++us9evRYtGiRWHuhvSWIYCxSz3bmzBmaELc82wWmTJlCh4U5efKk42M4gFTYufv+++/tTOTG2v+wSRza5OvrS/7XpJj877fK8uXLW1/eLhtJQ0blo/3797/rrrs+/fTT5OTkNkcikAnRR90bOnRoeHh4796923xXqVQ6IxhlPS4xHB2AtAIDA2nixIkTYm1z6dKlwolAV6xYUVxcPG3atK5OjwwMm13Z7UK6u+++myZoyw1wUxMmTAgODiaEfPHFF3ZWo+/269evvTFKKTpMRGBgYI8ePXx8fOjgHqGhoZNbcXzcj06SUTzq7+//4IMP3n///VJnpAPst4Jb132wJ5/9ltEA4GxsICE77bS6Kjw8XDjw0969ex2fk6kFJ43ELE88z+fk5BBClEql28WjUVFRNPHuu++69WPLy/Xo0ePPf/4zIaSgoIAO/NQmOgXXk08+ab/9KG0oyH6r0FYoX331lYgZ7ioZxaN21NTUtBiPU0KeMZJ8aWkp8ZpnCYCcsbY6rAZcFKmpqS32kpCQINbGWZMyL6lgSUtLo1McueOQ8gqFQqvVEkIMBgPrTw3u6K9//evo0aNPnTq1adOmNld4/fXXjx49OmLEiPT0dPub+uCDDwghGo2GvqQ/X7dv324n0nU294hHk5KSDh06JMqmHP91yDqgiVi55mJsfDJWMAMAUlEoFEqlkog99+a0adOE458nJyfTFmOiOHbsGE1Mnz5drG3KltFopH3ClErl2rVrpc5Od7zwwgs0kZqaKtboPOB6AQEBe/bsGT9+/NNPP7169erLly+zt65evfriiy8uXrx49OjRe/fuvf322+1s54033vj4448nT568YMECuiQ1NVWpVB4+fHjWrFlffPHF5cuXLRbL8ePHy8rKnPsvCUgTj164cKHzM6eXlpa211qiubn5ypUrNsHQwS1Yrdb6+nr6U37//v0xMTFsDGfmp59+amho6HTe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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Sumpner's (back-to-back) test on transformers requires",
     "options": [
      "One transformer and a loading resistance",
      "Two identical transformers",
      "Three identical transformers",
      "A transformer and an alternator"
     ],
     "answer": 1,
     "explanation": "The primaries of two identical transformers are connected in parallel to the supply and the secondaries are connected in series opposition.<br>A small voltage injected into the secondary circuit circulates full-load current. The supply provides only the losses.<br>The test gives the iron loss, copper loss and temperature rise under full-load conditions with small power consumption."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 2200/220 V transformer has a primary resistance of 2 Ω and a secondary resistance of 0.02 Ω. The equivalent resistance referred to the primary is",
     "options": [
      "2.02 Ω",
      "2.2 Ω",
      "0.04 Ω",
      "4 Ω"
     ],
     "answer": 3,
     "explanation": "Transformation ratio K = V<sub>2</sub>/V<sub>1</sub> = 220/2200 = 0.1.<br>Secondary resistance referred to the primary R<sub>2</sub>′ = R<sub>2</sub>/K<sup>2</sup> = 0.02/0.01 = 2 Ω. R<sub>01</sub> = R<sub>1</sub> + R<sub>2</sub>′ = 2 + 2 = 4 Ω."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The full-load copper loss of a transformer is 1600 W. Its copper loss at half full load is",
     "options": [
      "800 W",
      "1600 W",
      "400 W",
      "200 W"
     ],
     "answer": 2,
     "explanation": "Copper loss = I<sup>2</sup>R, so it varies as the square of the load.<br>Copper loss at half load = (1/2)<sup>2</sup> × 1600 = 400 W.<br>(The iron loss does not change with load.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transformer has an iron loss of 900 W and a full-load copper loss of 1600 W. Its efficiency is maximum at",
     "options": [
      "75% of full load",
      "56.25% of full load",
      "100% of full load",
      "133% of full load"
     ],
     "answer": 0,
     "explanation": "Efficiency is maximum when copper loss = iron loss.<br>x<sup>2</sup> × 1600 = 900, where x is the fraction of full load.<br>x = √(900/1600) = 30/40 = 0.75, i.e. 75% of full load."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 100 kVA transformer has an iron loss of 1 kW and a full-load copper loss of 1.5 kW. Its efficiency at full load and unity power factor is approximately",
     "options": [
      "98.5%",
      "97.56%",
      "97.5%",
      "96.4%"
     ],
     "answer": 1,
     "explanation": "Output = kVA × power factor = 100 × 1 = 100 kW.<br>Total losses = 1 + 1.5 = 2.5 kW.<br>Efficiency = output/(output + losses) = 100/102.5 = 0.9756 = 97.56%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The all-day efficiency of a transformer is defined as the ratio of",
     "options": [
      "Output power to input power at full load",
      "Output kVA to input kVA",
      "Iron loss to copper loss over 24 hours",
      "Output energy in kWh to input energy in kWh over 24 hours"
     ],
     "answer": 3,
     "explanation": "All-day efficiency = (output in kWh over 24 hours)/(input in kWh over 24 hours). It is used for distribution transformers, which are energised for all 24 hours (constant iron loss) but carry load for only part of the day (variable copper loss).<br>It is always lower than the commercial (power) efficiency, and is improved by keeping the iron loss low."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A transformer has a percentage resistance of 2% and a percentage reactance of 4%. Its voltage regulation at full load and 0.8 power factor lagging is",
     "options": [
      "6%",
      "2.8%",
      "4%",
      "−0.8%"
     ],
     "answer": 2,
     "explanation": "Approximate regulation = %R cos φ + %X sin φ for a lagging power factor. cos φ = 0.8, so sin φ = 0.6.<br>Regulation = 2 × 0.8 + 4 × 0.6 = 1.6 + 2.4 = 4%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the transformer having 2% resistance and 4% reactance, the voltage regulation at full load and 0.8 power factor leading is",
     "options": [
      "−0.8%",
      "4%",
      "0.8%",
      "−4%"
     ],
     "answer": 0,
     "explanation": "For a leading power factor, regulation = %R cos φ − %X sin φ.<br>Regulation = 2 × 0.8 − 4 × 0.6 = 1.6 − 2.4 = −0.8%.<br>The negative sign shows that the secondary terminal voltage rises on load at this leading power factor."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following is NOT an essential condition for the parallel operation of two single-phase transformers?",
     "options": [
      "The same voltage ratio",
      "The same kVA rating",
      "The same polarity",
      "The same per-unit impedance, for load sharing in proportion to ratings"
     ],
     "answer": 1,
     "explanation": "Essential conditions: the same polarity and the same voltage ratio (to avoid circulating currents).<br>Desirable conditions: equal per-unit impedances and equal X/R ratios, so that the load is shared in proportion to the kVA ratings and at the same power factor.<br>Transformers of different kVA ratings can operate in parallel, so equal ratings are not necessary."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two transformers of equal kVA rating, with per-unit impedances of 0.04 and 0.06 respectively, operate in parallel and supply a total load of 500 kVA. The loads shared by them are respectively",
     "options": [
      "200 kVA and 300 kVA",
      "250 kVA and 250 kVA",
      "333 kVA and 167 kVA",
      "300 kVA and 200 kVA"
     ],
     "answer": 3,
     "explanation": "The load is shared in inverse proportion to the impedances.<br>S<sub>1</sub> = S × Z<sub>2</sub>/(Z<sub>1</sub> + Z<sub>2</sub>) = 500 × 0.06/0.10 = 300 kVA.<br>S<sub>2</sub> = S × Z<sub>1</sub>/(Z<sub>1</sub> + Z<sub>2</sub>) = 500 × 0.04/0.10 = 200 kVA.<br>The transformer with the lower impedance takes the larger share."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a three-phase transformer, the winding connection that provides a closed path for the third-harmonic component of the magnetising current is the",
     "options": [
      "Star connection with isolated neutral",
      "Zig-zag connection",
      "Delta connection",
      "Open-star connection"
     ],
     "answer": 2,
     "explanation": "The third-harmonic currents of the three phases are in phase with one another (co-phasal).<br>They cannot flow in a star connection with isolated neutral, but they circulate freely within a closed delta.<br>A delta winding therefore allows the third-harmonic magnetising current to flow, keeping the flux and the phase voltages sinusoidal."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A three-phase delta-star transformer has a primary-to-secondary turns ratio of 15 : 1 per phase. If the primary is supplied at a line voltage of 6600 V, the secondary line voltage is approximately",
     "options": [
      "762 V",
      "440 V",
      "254 V",
      "1320 V"
     ],
     "answer": 0,
     "explanation": "Primary is delta connected: phase voltage = line voltage = 6600 V.<br>Secondary phase voltage = 6600/15 = 440 V.<br>Secondary is star connected: line voltage = √3 × phase voltage = 1.732 × 440 = 762 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When one transformer of a delta-delta bank of three single-phase transformers is removed, the remaining open-delta (V-V) bank can supply, without overloading,",
     "options": [
      "33.3% of the original rating",
      "57.7% of the original rating",
      "66.7% of the original rating",
      "86.6% of the original rating"
     ],
     "answer": 1,
     "explanation": "In open delta, the line current equals the phase (winding) current instead of √3 times it. V-V capacity = √3 V I, whereas delta-delta capacity = 3 V I.<br>Ratio = √3/3 = 1/√3 = 0.577, i.e. 57.7% of the original rating (not 66.7%)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the auto-transformer shown in the figure, the input voltage is 250 V, the output voltage is 200 V and the load current I<sub>2</sub> is 50 A. Neglecting losses, the current in the common winding BC is",
     "options": [
      "40 A",
      "50 A",
      "90 A",
      "10 A"
     ],
     "answer": 3,
     "explanation": "Neglecting losses, V<sub>1</sub>I<sub>1</sub> = V<sub>2</sub>I<sub>2</sub>.<br>I<sub>1</sub> = V<sub>2</sub>I<sub>2</sub>/V<sub>1</sub> = 200 × 50/250 = 40 A.<br>The common winding carries the difference between the load current and the input current.<br>Current in BC = I<sub>2</sub> − I<sub>1</sub> = 50 − 40 = 10 A.",
     "figures": [
      "data:image/png;base64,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LUeUDAaDO8IAPE5UVNQrr7wSHR2tziEDAJTELT0x6oIjflkCZbJp06b+/fs3btw4IyND61gAQO/c8muvW7ducpDo9OnTpXTGqPu1c/QBqixFUX777beMjIycnJwFCxbIvkmbzWYymeLi4mbMmEGXDACUxC2rk9LT03v06CGEiI2NTUpKuu02QFVjt9vj4+PViWJGo3HDhg2RkZHaRgXVN998k5ub61rTuHHjhx56qILD+Oqrr4qtj4qKatSokWvN6dOnly9ffvz48YCAgF69evXr169atbJ1wNvt9jlz5gghhg4deu+9995uyIB7ON0gPz/faDTK6ycmJhZtkJ2drTZITU11RwyA50pNTVU/IEKIkydPah0R/ldqauq0adMaNmwohIiMjPzggw+2bdtW8WGU9H2+du1a12aJiYk1atQYPHjwwoUL33zzTX9//z59+ly6dKlM95o5c6a8+NNPP12ubwIoB+7a7C4jI0MuPhJCxMbGfvrpp3KijMPhSE5OVs8iiIuL+/TTT90RAODRHA7HmDFjZJeM0Wg8deoU40r60bt3761bt77wwgvz58/XJACDwTBhwoSAgIBC9WazuUWLFrK8d+/eLl26DBgwYM2aNbImJSVl4MCBTz31VJnWhLZv395gMOzZsycgIMBms3FWDPTFffnRlClTCt3L9celEMJkMuXn57svAMDTRUVFyQ9LXFyc1rHgv3r16iWEeOGFF7QKQAiRlZVVeptHH31UCJGenu5aKX9bHjhw4BZv9Ntvv/n4+Bw5csTX11cIsXjx4tuMGHAPN55iPXnyZIvF4pq4qKcmCSESEhL27NnDj0ugFN9++638BM2aNYv1Srh1ly9f/v777318fDp27OhaL9Pi5cuX3+J1lixZEh0d3aJFi5iYGFHyXBxAK+7NISIjI0+dOrVixYpdu3Zt2bIlOzu7T58+AwYM6NatW+lbyAAQQvj7+y9cuFAeQxYdHc2gUqUxe/bs0hu0bt36TuYL79q1Kz8/PyIiwsfHx7Vezsz96aefbuUiTqczKSlp+vTpQoiRI0d+++23W7ZsyczMbNq06W0HBpQvt38hent7m81mTkcCbk9MTExsbOyyZctsNtuuXbuKPccDHueLL74ovcGjjz56J0nM0aNHhcuWXSrZsSefvant27fb7fZBgwYJIQYMGFC3bt0LFy58/fXXb7/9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776ltwG4k5+f3+rVq3fs2PHzzz+rlUOGDDl27BgzeQGgdG5MYv79738LIQYPHnzfffe51n/22We1a9euW7duaGho7dq1Q0JCzGbzgQMH1AZ5eXlCCDkpuBA/Pz+1QekaNmz42GOPCSGWLFni2v706dMpKSkvvfTSbb4roFxdu3ataOWaNWuSk5MrPhgA8CzuSmIuXLjw8ccfhwldkhIAACAASURBVISEJCQkuNa/9tprS5cuPXz4cH5+fn5+/u+///7SSy+tWrWqQ4cOa9eulW2uX78uhPDy8ip6Wdm5IhvclJzee/ny5aVLl6qVn3/+eaNGjfr373+77wwoT35+fnv27LFYLImJibGxsWr98OHDzWazw+HQMDYA0Dt3LHkqKCgYNGiQv79/enr6rbR/7733hBD169e/evWq0+n8+OOPhRBGo7FoS7leaeTIkbcYidwozGQyyYf5+fmhoaHvv//+Lb4cqGD5+flTpkxRP55yZozWQQGATrmlJ+bll1/evHnz999/X2ir3JKMHDlSCHH27NmdO3cKIerWrSuEuHLlStGW8odpsdNliiWHjSwWy44dO4QQ3377bU5OzrPPPnuLLwcqmLe39+TJk9VNYmw2W//+/TMyMrSOCwD0qJyTmIKCgjFjxqxZs2br1q09e/a8xVc1aNBADh5ZrVbxn9VMubm5+fn5hVpmZ2eLsix3GjFihMx45s6dK4SYN2/ek08+WXTRE6ArkZGRp06diouLkw+jo6MVRdE2JADQofJMYq5cufL444/v3Llz165d999//62/0GAwyKOL5GTeNm3ayJym0Cqk/Px8meW0bdv2Fq9cs2bNv/3tb0KIVatWbd++/ccff2RKLzyCt7f3p59+KmfJ2Gy2UaNGaR0RAOhOuSUxFy5c6Nu374ULF9LT011PfHR14MCBQYMGFa3/888/5Q9NubtdYGBg165dhRB79+51bbZ///7r168HBgbe4iiV9OKLL1arVu3atWtPPPFEhw4dOnXqdOuvBbS1YMECOa60bNmytLQ0rcMBAH0pnyTmzJkzDzzwQMOGDdevX1+nTp2Smvn5+f3www9FO8aXL18uhDCZTG3atJE1siN9xYoVrs2WLFkihHjxxRflGqVb1Lx580ceeUQIcfbsWbph4Fn8/f1XrVoly88++yyLlQDg/yiX6cFy91uvEvj5+clmche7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eeSjjz568cUX1VU/UlZW1ltvvXXixAl57K3RaHz99dePHj06f/582eD69etxcXEFBQUffvhhsVt8utuQIUN69OiRmJio7lx39uzZt99+u1atWnJBKYCiQkJCOnfuHBkZWWwGowoICGjXrl379u1vO4ORunTpUvTgyfLkjnXbAMqRunN/VFRUuV+8oKBgxYoVvXr18vf379q165AhQ/r379+6dWsvL6+7777bbDbn5OSoLadPn163bt127doNHDiwYcOG4eHhy5cvl8/euHHj6aeflh1FJpPp9ddfdzqdU6dOlWs7g4KChg0bdvDgwe3btz/22GNy7m2fPn2+//77jz76qFWrVkKIhg0bjhw5Mjs7e+XKlXI+oJeXV0xMzJo1a2w224gRIxo0aCCEuPfee2fMmCFvmpubO3r0aH9//969ez/yyCO1atXq1q3bvn375LMbN27s2bOnECIgIGDYsGGZmZmZmZnDhg2T02V69+79448/lvu/J4CKZHCyzhDQvTZt2shTId33gb169WpmZubFixerV68uN/4vdm7sjRs3jhw5cvny5ZCQEDnOpTmHw3H06NEbN240adJEbhAMoIogiQE8wNSpU9955x0hRHZ2trvPVAIAT8GcGMADREREyMIt7k0HAFUBSQwAAPBIJDEAAMAjkcQAHkCe6izYiBYAXDCxF/AAFbA6CQA8Dj0xgN7Z7XaZwURFRWkdCwDoCEkMoHfLly+XhVdeeUXbSABAVxhOAnTNarWqe8rl5eUxJwYAVPTEAPqlKMqgQYNkOTExkQwGAFxxijWgX/Pnz1dnw5jNZq3DKR+ZmZnyrGkhRLdu3e655x5t4wHgueiJAXQqKSlp/PjxalnbYFQLFiyYNGlSfn7+bV8hKCioWbNm69atGzNmzI8//liOVwZQ1dATA+iO3W43m82bNm2SDxMTE3VyXlJOTs7zzz8vhOjcufPAgQNv7yK1atV68MEHd+zYsXr16vK9MoCqhiQG0Je0tLT+/furDxMSEvQzkFS3bt0RI0ZkZmZ27drVU64MoBIjiQG0Z7VaL1++/M0336xevVpOghFCmEym5OTksLAwTUP7PwwGw5IlS8rrUm66sqQoirc3329AJceHHNCS3W4PCQkpWh8XFzdjxgxP/DOcnZ0dGBjo6+tb9Cmn05mTk+N0Ou+66y4fH59yvLIQ4sKFC3/99VdISIjMhz766KNvv/22RYsWZX4DADwHE3sBLRU72WXixIluzWAyMzMHDRrUunXrVq1ade3aVZ0+XMjWrVuHDBliMpm6du06e/bsM2fOPPXUUyaTqVWrVjt37pRtnn32WVnz008/TZo0qVGjRvXr1/f393/55Zdd96C6du3axIkTjUZjy5Yte/bs2bx58/fee0999k6uXFBQ8OGHHzZu3Lhdu3aDBg0KCgoKCQl54YUXPvjgAzIYoPJzAtBOdnZ206ZNa9euXeiDaTKZTp486dZb9+7dWwixdu1a18qRI0euXr3atSYyMjIlJUV9+OSTTwohNm7cWKhm9OjRy5cv37Jly9dff200GoUQa9asUdsMGDBACDFjxowbN27ImmnTpgkhEhIS7vDKkyZNEkJMnTpVPrRarUFBQXXr1pVdPgAqN3piAC0FBwdbrdbc3Fyn02mxWKZMmSLrLRZLeHj47NmzFUVx061HjRolhEhMTFRrjhw5smTJktmzZ7vWnDlzJjo6+qZXGzFixLBhw3r16jVy5Mi33npLCJGeni6f+u6771JSUqKjo1999dVq1cr8nVPKlQsKChISEqpVq/b666/LmqZNmw4dOvTChQvffvttWW8EwOOQxAB6ERkZOXny5OzsbPWgx/Hjx7dv395NecwTTzxRo0aN7777zuFwyJrFixcLIbZs2fLHH3/ImhUrVgwbNqys81eaN28uhDh//rx8uHLlSiHEkCFD7jzmQle+ePFibm7uXXfdVb16dbVNgwYNhBDqWwBQiZHEAPoSHBy8ceNGtYPEYrFMmDDBHTeqVavW4MGD//rrL9lpUVBQkJiYOHjwYKfTuXTpUtlm5cqVt7HAW648cv5n5kpGRoYQomXLlncec6Er16lTx8fH5+LFiwUFBWobmeLUrVv3zm8HQOdIYgA9MpvN2dnZcgrIrFmzZB5Q7kaOHCn+M6K0efPmRo0ayakqcrXzkSNHLl261L179zu8S25urhCi6LyfO+fl5TVgwID8/Py1a9fKmmvXrq1du9bPz089cwpAJeZ5CziBKiI4OHjhwoVy47vo6OhTp06V+3ql6Ohoo9G4cePGc+fOff3116NHj77vvvvatWu3d+/eX375Zd26dbGxsYU2dLkNclH0tWvXyiPkwubOnSsXNz311FNBQUHr1693Op2rV69u2rSpO24HQFfoiQH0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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The main disadvantage of an auto-transformer compared with a two-winding transformer is that",
     "options": [
      "It requires more copper",
      "Its efficiency is lower",
      "There is no electrical isolation between the primary and secondary circuits",
      "Its voltage regulation is poorer"
     ],
     "answer": 2,
     "explanation": "An auto-transformer has a single winding common to both circuits, so the two circuits are directly connected.<br>If the common winding opens, the full primary voltage appears across the load. Its advantages are a saving in copper, higher efficiency, smaller size and better regulation, particularly when the voltage ratio is close to unity."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A three-phase induction motor works on the principle of",
     "options": [
      "Electromagnetic induction, the rotor currents being induced by the rotating magnetic field",
      "Electrostatic induction",
      "Direct conduction of current to the rotor through brushes",
      "Magnetic hysteresis"
     ],
     "answer": 0,
     "explanation": "The three-phase stator winding produces a rotating magnetic field.<br>This field cuts the rotor conductors and induces EMFs in them (as in a transformer); since the rotor circuit is closed, currents flow.<br>The interaction of the rotor currents with the rotating field produces torque in the direction of the field. Hence it is called an induction motor."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 6-pole, 50 Hz, three-phase induction motor runs at 960 rpm. The slip of the motor is",
     "options": [
      "2%",
      "4%",
      "5%",
      "40%"
     ],
     "answer": 1,
     "explanation": "Synchronous speed N<sub>s</sub> = 120f/P = 120 × 50/6 = 1000 rpm.<br>Slip s = (N<sub>s</sub> − N)/N<sub>s</sub> = (1000 − 960)/1000 = 0.04 = 4%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When balanced three-phase currents flow in a three-phase winding, the resultant magnetic field is",
     "options": [
      "Pulsating and stationary",
      "Rotating with a magnitude varying between zero and maximum",
      "Stationary and of constant magnitude",
      "Of constant magnitude 1.5 φ<sub>m</sub>, rotating at synchronous speed"
     ],
     "answer": 3,
     "explanation": "Three windings displaced by 120° in space carry currents displaced by 120° in time. The resultant of the three pulsating fluxes has a constant magnitude of 1.5 φ<sub>m</sub>, where φ<sub>m</sub> is the maximum flux of one phase.<br>It rotates at the synchronous speed N<sub>s</sub> = 120f/P."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A three-phase, 50 Hz induction motor runs with a slip of 4%. The frequency of the rotor current is",
     "options": [
      "50 Hz",
      "48 Hz",
      "2 Hz",
      "4 Hz"
     ],
     "answer": 2,
     "explanation": "Rotor frequency f<sub>r</sub> = s × f.<br>f<sub>r</sub> = 0.04 × 50 = 2 Hz.<br>(At standstill s = 1 and the rotor frequency equals the supply frequency.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The rotor bars of a squirrel-cage induction motor are skewed in order to",
     "options": [
      "Reduce magnetic locking (cogging) and noise",
      "Increase the rotor resistance to a high value",
      "Reduce the rotor copper loss",
      "Increase the starting current"
     ],
     "answer": 0,
     "explanation": "Skewing the rotor slots by about one stator slot pitch makes the air-gap reluctance uniform.<br>It prevents magnetic locking between stator and rotor teeth (cogging), reduces the harmonic torques and makes the motor run quietly and smoothly."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The main advantage of a slip-ring induction motor over a squirrel-cage motor is",
     "options": [
      "Lower cost",
      "High starting torque with low starting current, by adding external rotor resistance",
      "Higher efficiency",
      "Less maintenance"
     ],
     "answer": 1,
     "explanation": "The rotor winding is brought out to slip rings, so external resistance can be added to the rotor circuit at starting.<br>This limits the starting current and at the same time increases the starting torque (up to the maximum torque). The resistance can also be used for speed control.<br>Its disadvantages are higher cost, lower efficiency and more maintenance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the supply voltage of a three-phase induction motor is reduced to half its rated value, the starting torque becomes",
     "options": [
      "Half",
      "Double",
      "One-eighth",
      "One-fourth"
     ],
     "answer": 3,
     "explanation": "Starting torque T<sub>st</sub> ∝ V<sup>2</sup>, because both the flux and the rotor current are proportional to the applied voltage.<br>At half voltage, T<sub>st</sub> = (1/2)<sup>2</sup> = 1/4 of its value at rated voltage."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 4-pole, 50 Hz induction motor has a rotor resistance of 0.5 Ω and a standstill rotor reactance of 2.5 Ω per phase. The speed at which maximum torque occurs is",
     "options": [
      "1500 rpm",
      "1425 rpm",
      "1200 rpm",
      "300 rpm"
     ],
     "answer": 2,
     "explanation": "Maximum torque occurs when R<sub>2</sub> = sX<sub>2</sub>.<br>Slip at maximum torque s<sub>m</sub> = R<sub>2</sub>/X<sub>2</sub> = 0.5/2.5 = 0.2.<br>N<sub>s</sub> = 120 × 50/4 = 1500 rpm.<br>Speed = N<sub>s</sub>(1 − s<sub>m</sub>) = 1500 × 0.8 = 1200 rpm."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The torque-speed characteristics of a slip-ring induction motor for two values of rotor circuit resistance are shown in the figure. Compared with curve 1, curve 2 corresponds to",
     "options": [
      "A lower supply voltage",
      "A higher rotor circuit resistance",
      "A lower rotor circuit resistance",
      "A higher supply frequency"
     ],
     "answer": 1,
     "explanation": "Both curves have the same maximum torque, so the voltage and frequency are unchanged (T<sub>max</sub> does not depend on R<sub>2</sub>).<br>In curve 2 the maximum torque occurs at a lower speed, i.e. at a higher slip s<sub>m</sub> = R<sub>2</sub>/X<sub>2</sub>, and the starting torque is higher.<br>This is the effect of adding resistance to the rotor circuit. Curve 2 therefore corresponds to a higher rotor circuit resistance.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAApYAAAHhCAIAAABbX2m5AAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3df1xUVf748YMMaIJmJTquv8DI1GLIxKUAV81BN/Sz1urSDrj2ca395CfBzPZr2ScJKm17RK1i2ebWlgWubG3RApZSZoJGauaw+SuVUWwhxsqSMZARvn/cT/dzd4CRHzNz5955Pf+693KZOQww7znnvM/7BLW2tgoAAKA1vdRuAAAA6A5COAAAmkQIBwBAkwjhAABoEiEcAABNIoQDAKBJhHAAADSJEA4AgCYRwgEA0CRCOAAAmkQIBwBAkwjhAABoEiEcAABNIoQDAKBJhHAAADSJEA4AgCYRwgEA0CRCOAAAmkQIBwBAkwjhAABoEiEcAABNIoQDAKBJhHAAADSJEA4AgCYZ1G6Af2lpadm6dWvn709MTOzXr5/32gMAQEeCWltb1W6DH2lsbLzsssuEEFdccUX//v379OljMBhOnTp17ty53r17Dx06tKmpqamp6YcffnA4HEKI/fv333DDDWq3GgAQiOiFt+PgwYNjx46VT2fNmlVSUnL99dfv3btXvnj+/PkrrrhCjdYBACAEc+FtBQcHR0dHX/K2vn37jhw50gftAQCgXYTwf9OrV6+UlJSQkJDO3DxjxoywsDBvNwkAgHYxkP5vQkND33nnnU7enJeXpzxtamravXv38ePHnU7n0KFDJ02adPnll8tfPXPmTGNjo/QUgwYNEkJ89913W7dunTBhwqhRo6R7fvjhh/Ly8urq6paWloEDB15zzTXbtm07evToiy++KISora29ePGiEKJ3794RERHSt5w+fVo6CAoKGjp0qLI9ra2tn376qdVqbWpqioqKmjx5cp8+fbr+kgAA/BQh3DP++te/3nfffS0tLdOmTevVq9cHH3zw3XffPfjgg4888khQUJAQ4u9//3t+fv5HH30UHR1dUVHx2GOP/fnPf25sbHzrrbekEP7aa68tXbr0/PnzU6dOveKKKxwOx5EjRw4dOiQP169fv76oqMhqtcbHx3/88cfSxWeeeWbfvn0fffRR7969pY8IEpvNdscdd3z66ac///nPQ0NDt23bFh4enp+fP3XqVJ+/NgAA72jFpcycOVMIMWHChI5u+Pvf/x4UFDRhwoSzZ89KVxoaGm655RYhxCOPPCLftn//fiFEnz59xo8f/9vf/vbxxx8fPHjwW2+91draunnzZiHEsGHDTpw4Id+/fft2IcTIkSPlK6+99poQIj4+Xvnshw4dEkL07t1bvnL+/Pno6OigoKD33ntPfurevXtffvnltbW1PXkpAAD+g7nwnmppabn//vtbW1tXrVolj5yHhYU999xzQognn3yyrq5OeX9wcPC+ffteeumlhx9+ePXq1f3797948eL9998vhHjqqaeioqJ63qSXX3752LFjM2bMmD59unTlhhtu+PnPf/7dd9+9+uqrPX98AIA/IIT31J49e2w2W3Bw8OTJk5XXx4wZc/XVVzc3N7/99tsu3yINrQshFixYcMstt5SXl3/55ZchISGzZ8/2SJP+8Y9/CCEmTZqkvBgTEyOE2L17t0eeAgCgOubCe+qzzz4TQgwZMqR3794uXxo9evTx48cPHDjg/hGkAfbIyMi+fft6pEkHDx4UQgQHB9tsNvliS0uLEKK+vt4jTwEAUB0hvKe+/vprIUR4eHjbL/Xv318I8c0337h/BLvdLoS48sorPdWkb7/9VgixevXqZ599Vnl98ODBUpMAADpACO+p4OBg8WMf14W0Bky64ZJaPVfpVnrGvLy83/zmN556TACAv2EuvKeMRqMQ4rvvvmv7Jan/PXjwYPePIPW/PTjEfdVVV4lO9P4BAJpGCO+pn/70p0KIr7766uzZsy5fkpZ7TZw40f0jSIlmJ0+evGQU79Wrl/ixc++GyWQSQuzbt8/9bQAATSOE99TYsWPj4uKEEMXFxcrr5eXltbW1AwYM+MUvfuH+ESZPnnzllVe2trauW7fO/Z1Sh/7EiRNNTU1ubrv99tuFEG+88caJEyc68yMAALSIEH5pl5ylXr9+fd++fR988EEpFVwIceLEibvuuisoKGjdunXtZrop9e7de/Xq1UKIJ5544tFHH/3iiy9Onz69b9++LVu2uNx5ww03hIeHf/PNN2lpaVu2bNm6devGjRufeuopl9vS0tImTpz4ww8/TJ48+dVXXz127NhXX3118ODB4uLi48ePd+EnBwD4M3Ury/izt956a/z48codRfv3728ymV566aW2N+/du3fSpEnBwcExMTEmk0k6KC4ulm/IycmRNkALCgqKiYmZM2dOc3Oz8hFeeOEFufK5EOInP/nJfffdJ/69Oltra+vGjRulHc2FEAMGDLjzzjvfffdd6XTChAlvvvmmdNvZs2cXLlwo3ymEuOyyy1JTU0+dOuX5VwoAoIagVs8lQsNut1dXV7e2to4YMWLIkCFd/faWlpbDhw9/++23AwcOHD169O7duxMTE0eOHKlc3i2EOHfu3JEjR/r27TtmzBhpdrwjTU1NR44c+f777wcMGDB69OjQ0NCuNgkA4LcI4f5rx44dU6ZMaRvCAQAQgTYXXlFRoXYTuoBPVwAANwIohNvt9rlz5zqdTrUbAgCABwRQCF+/fn1dXV1lZaXaDemUs2fPfv7550KIH3744ejRo2o3BwDgdwJlLtzpdA4fPryurs5sNm/btk3t5lza0qVLz507J58+/PDDHtmHFACgG4ESwisqKpKSkqTj+vp65fItAAC0KFAG0h999FH5eP369eo1BAAAzwiIXrjdbh80aJB8ajQaa2pqDAZ2aQMAaFhA9MJdut0aSmoDAKAj+u+Fy4lsyotaSWoDAKAj+g/hykQ2JZLaAACapv+BdGUimxJJbQAATdN5L9wlkU2JpDYAgKbpvBfupqtNUhsAQNP03AtvN5FNiaQ2AIB26TmEd5TIpkRSGwBAo/Q8kN5RIpsSSW0AAI3SbS/cTSKbEkltAACN0m0vvJPda5LaAAAapdte+JAhQ9wksimR1AYA0CJ9hvDOJLIpkdQGANAcfc4Bnzx50mKxuFzctGmTdND2S0ePHiWEAwC0RZ+98HYFBQVJB4HzIwMAdEy36WwAAOgbIRwAAE0ihAMAoEmEcAAANIkQDgCAJhHCAQDQJEI4AACaRAgHAECTCOEAAGiSPgusAqpramqy2Wx2u/27777r27dvVFRUZGSk2o1CYPn+++8//fRTIcTkyZPl8pTQE0I44GH19fVms/nQoUNOp1N5fdiwYffcc8+yZcv69OmjVtsQIFpbW1999dUHH3zwq6++EkI0NzcbDLzb6xA10gEPs9lsUVFR/fv3f+SRR5KTkx0Ox0svvfTyyy9LX01MTCwrKyOKw3v27NmTkZFRWVkpXyGE6xVz4YBXzJs374EHHoiNjU1ISHjppZduu+026XpFRcXTTz+tbtugV2fOnFm4cGF8fLwyfkPHCOGAV9x8883K07vuuks+Liws9HlzEBCKiooqKyuzsrK2bt2qdlvgCwytAB4WHh6enp4+efJk5UVlLtupU6d83SYEhvnz5y9cuFAIcfr0abXbAl8ghAMeNnDgwNdff93l4vnz5+Xj8PBw37YIgSIkJETtJsCnGEgHfOHkyZPysclkUrElAHSDEA74wvbt2+XjX//61yq2BIBusKgM8Lpz586NGDHi7NmzQojY2Nh9+/YFBwer3Sjo2enTp4cPHy6fsqhMr+iFA16Xk5Mjxe8rr7zyzTffJH4D8AhCOOBdW7dufeaZZ4QQERER27Ztu/rqq9VuEQCdIIQDXvTZZ5/96le/amlpufrqqysqKm688Ua1WwRAPwjhgLccOnRo+vTp33///c9+9rOPP/74mmuuUbtFAHSFEA54xeHDh2+55Ra73X7XXXeVlZUNHDhQ7RYB0BtCOOB5X3zxxS233FJfX5+bm7thwwYKbgDwBpYZAB528uTJadOm1dbWLl++PCEh4eOPP257z+jRo6+88krftw2AnrAuHPAws9n8/vvvu7/nb3/729y5c33THgQg1oUHCH6pgIc1NDSo3QQEqLq6ut27d58+ffrIkSPK64888sjw4cOHDRuWmJh41VVXqdU8eBwhHAB04u233160aFHb608++aR0wPCPzjCQDgCAJpGRDgCAJhHCAQDQJM/MhRcXF585c6Yzd44ePTohIcEjTwoAQCDzzFx4XFzcqVOnRo0a1b9//969ewcHB+/YsePs2bOjRo269tprGxsbm5qavv/+e5vNdscdd/z5z3/u+TN2A3PhAAA98VhGekFBgdlslk/j4uL27dt3++23P/300/LF1atXHz9+3FPPCABAIPPYXHhUVJRH7gEAAJ3hmV54RkbGiBEjLnlbQkLC5Zdf7pFnBAAgwHkmhN95552duW3EiBGdifQAAOCSqM4GeIbT6Tx9+nRXvysyMtILbUFAa/unGBERERYWplZ74D2EcOD/2Gw26eDLL788efKkdPzNN9/s2rVLedumTZu82gyz2RwRESEdR0RExMfHS8cjR44cOnSoECIsLEy+AYHM4XCcOHGiqqqqsrLSbrdf8i/TYrGMGTMmLi5u4sSJ/AnpQCCGcHl1mZLLSrN27/HSnS63OZ3OjraX7vadDocjPDxcrTt9+WJ2/s7s7OzDhw8LIT7//HOr1drRo6mirKysG9+Vn58fExPTr18/qcvlny87f+2evbOrLhnjedm1xVs10qVFZcuWLVMuKlMX68J1z263OxwOqQMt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/uxnP3O5eO7cucTExGefffb999+fNWvW5s2bVWmbks5D+IABA5566qlTp0499thj0pXPPvvs6aefHjNmzO9//3t12wYA8E+9evV65ZVX+vXrp7z4yiuvOJ3OP/3pTw8//PBf//rXgQMHqtU8mc5DuBDinnvu+dOf/vT8889fe+21iYmJN91009SpUz/44AOX3w0AIEC8/vrr48ePf+ihh44fPz5ixIgZM2Y0NTW53BMVFfXMM88or1y8ePHIkSN79uwRQowdO3batGm+a3EH9L/ZqKS5ufnQoUONjY2jRo3yh49OAABtsdvtP/vZzw4fPpyYmPi73/1u/vz5arcoYEI4/OTcSwAACLFJREFUAAA9dOHCheLi4ldfffWdd975/e9//9RTT6nbHkI4AACXVl9fP2jQIOk4IyOjqKjo1KlT6jZJ/3PhAAD03Lp1606cOCEdDx48eMiQIeq2RwhhULsBAABowFVXXTVlypTbbrvt4sWLH3300YYNG9RuEQPpAAB0TmNjY21tbWho6JAhQ3r1Un8YmxAOAIAmqf8hAgAAdAMhHAAATSKEAwCgSYRwAAA0iRAOAIAmEcIBANAkQjgAAJpEdTYAnvT5559/8cUX0vGIESNuvPFGddsD6BghHNASp9O5e/fuQ4cOnTt3rm/fvldccUV0dPS4ceP69u2rdtP+T01NzV//+tddu3bdeeedr7zyitrNAXSLEA5oxp///OeHH3743LlzCQkJRqPxq6++slqt9fX1vXr1stlsw4cPV7uBQghx3XXXXXfddV9//fWuXbvUbgugc4RwQBv++Mc/Ll26NDk5uaCgYODAgdLFCxcurF+//r777rt48aK6zQPge6SzARrQ2Ni4cuVKIcTLL78sx28hRGhoaEZGRv/+/dVrGgDVEMIBDZAmv0NDQ4cNG+bypV69emVmZoaFhanSsI74wyZOgO4xkA5ogBQRL1y48O677/785z93+epjjz0mH9fW1kqD6pdffnlISMjOnTuPHz9+2WWXJSQkXHPNNW0fuampqby8/Pjx48HBwddff/1Pf/rToKAgl3u+/fbbHTt21NbWhoeH33zzzdHR0W0f5+uvv965c2dtba3BYBgyZMi3337bwx8ZwKW1AvB7P/zwg9TPDgsLe+2115xOZ0d3Pvzww5GRkUKIm2666aqrrurTp89ll10m/bPfeeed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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The power transferred across the air gap of a three-phase induction motor is 20 kW and the slip is 4%. The rotor copper loss is",
     "options": [
      "80 W",
      "400 W",
      "1920 W",
      "800 W"
     ],
     "answer": 3,
     "explanation": "Rotor copper loss = s × rotor input (air-gap power).<br>Rotor copper loss = 0.04 × 20000 = 800 W.<br>(Mechanical power developed = (1 − s) × 20 kW = 19.2 kW.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a three-phase induction motor, the ratio of rotor input : rotor copper loss : gross mechanical power developed is",
     "options": [
      "1 : (1 − s) : s",
      "s : 1 : (1 − s)",
      "1 : s : (1 − s)",
      "(1 − s) : s : 1"
     ],
     "answer": 2,
     "explanation": "If the rotor input (air-gap power) is P<sub>2</sub>: rotor copper loss = sP<sub>2</sub> and gross mechanical power developed = (1 − s)P<sub>2</sub>.<br>Hence rotor input : rotor copper loss : mechanical power = 1 : s : (1 − s)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The no-load test on a three-phase induction motor gives",
     "options": [
      "The core loss together with the friction and windage losses",
      "The full-load copper loss",
      "The rotor resistance",
      "The leakage reactance"
     ],
     "answer": 0,
     "explanation": "At no load the slip is very small, so the rotor current and rotor copper loss are negligible. The input power equals the stator core loss + friction and windage loss + a small stator copper loss.<br>The test also gives the no-load current and the magnetising branch parameters. It corresponds to the open-circuit test of a transformer."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following CANNOT be determined from the blocked-rotor test on a three-phase induction motor?",
     "options": [
      "Full-load copper loss",
      "Core loss",
      "Equivalent resistance referred to the stator",
      "Equivalent leakage reactance referred to the stator"
     ],
     "answer": 1,
     "explanation": "In the blocked-rotor test the rotor is held stationary and a reduced voltage is applied to circulate full-load current.<br>Because the applied voltage is low, the flux and hence the core loss are negligible; the wattmeter reads the copper loss.<br>The test gives the equivalent resistance, leakage reactance and short-circuit current. The core loss is obtained from the no-load test."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the per-phase equivalent circuit of a three-phase induction motor shown in the figure, the power consumed in the resistance R represents the gross mechanical power developed. The value of R is",
     "options": [
      "R<sub>2</sub>′/s",
      "sR<sub>2</sub>′",
      "R<sub>2</sub>′(1 − s)",
      "R<sub>2</sub>′(1 − s)/s"
     ],
     "answer": 3,
     "explanation": "The total rotor circuit resistance referred to the stator is R<sub>2</sub>′/s.<br>It is split into two parts: R<sub>2</sub>′/s = R<sub>2</sub>′ + R<sub>2</sub>′(1 − s)/s.<br>The power in R<sub>2</sub>′ is the rotor copper loss; the power in R<sub>2</sub>′(1 − s)/s is the electrical equivalent of the mechanical power developed.<br>Hence R = R<sub>2</sub>′(1 − s)/s.",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "With a star-delta starter, the starting line current and the starting torque of a three-phase induction motor, compared with direct-on-line starting, are each reduced to",
     "options": [
      "1/√3 times",
      "1/2 times",
      "1/3 times",
      "1/9 times"
     ],
     "answer": 2,
     "explanation": "In star, the voltage per phase is V/√3, so the phase current is 1/√3 of its delta value. Line current in star = phase current, whereas in delta the line current is √3 times the phase current. Ratio of line currents = (1/√3)/(√3) = 1/3.<br>Torque ∝ (phase voltage)<sup>2</sup> = (1/√3)<sup>2</sup> = 1/3."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A squirrel-cage induction motor is started with an auto-transformer starter set to a 60% tapping. The starting torque, as a fraction of the direct-on-line starting torque, is",
     "options": [
      "0.36",
      "0.6",
      "0.775",
      "0.216"
     ],
     "answer": 0,
     "explanation": "With a tapping of x, the motor voltage is xV.<br>Starting torque ∝ (voltage)<sup>2</sup>, so T<sub>st</sub> = x<sup>2</sup> × T<sub>st(DOL)</sub>.<br>T<sub>st</sub> = (0.6)<sup>2</sup> = 0.36 of the direct-on-line value. (The supply line current is also reduced to x<sup>2</sup> = 0.36 times.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a double squirrel-cage induction motor, the outer cage has ––––––– compared with the inner cage.",
     "options": [
      "Low resistance and high reactance",
      "High resistance and low reactance",
      "Low resistance and low reactance",
      "High resistance and high reactance"
     ],
     "answer": 1,
     "explanation": "The outer cage bars are of small cross-section and high-resistivity material (brass), and being near the air gap they have low leakage reactance.<br>The inner cage bars are of large cross-section (copper) with high leakage reactance, as they are deeply embedded in iron.<br>At starting (rotor frequency = supply frequency) the current flows mainly in the outer cage, giving a high starting torque; at normal speed it flows in the inner cage, giving high efficiency."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The method of speed control of a three-phase induction motor in which the air-gap flux is kept constant is",
     "options": [
      "Stator voltage control",
      "Rotor resistance control",
      "Pole changing",
      "V/f control"
     ],
     "answer": 3,
     "explanation": "Air-gap flux φ ∝ V/f.<br>If the voltage and frequency are varied in the same ratio, the flux and hence the maximum torque remain constant while the synchronous speed changes.<br>V/f control from an inverter is therefore the most widely used method for smooth, wide-range speed control."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When external resistance is added to the rotor circuit of a slip-ring induction motor driving a constant-torque load, the speed of the motor",
     "options": [
      "Increases",
      "Remains unchanged",
      "Decreases",
      "Becomes synchronous"
     ],
     "answer": 2,
     "explanation": "For a given torque, the slip is proportional to the rotor circuit resistance (T ∝ s/R<sub>2</sub> in the working region).<br>Adding resistance increases the slip, so the speed N = N<sub>s</sub>(1 − s) decreases.<br>This method gives speeds below the normal speed only, with reduced efficiency because of the additional rotor copper loss."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Plugging of a three-phase induction motor is carried out by",
     "options": [
      "Interchanging any two of the three supply leads to the stator",
      "Disconnecting the supply and applying DC to the stator",
      "Short-circuiting the stator terminals",
      "Opening one supply lead"
     ],
     "answer": 0,
     "explanation": "Interchanging two supply leads reverses the phase sequence and hence the direction of the rotating field, while the rotor is still running in the original direction.<br>A braking torque is produced and the motor stops quickly. The slip at the instant of plugging is (2 − s).<br>(Applying DC to the stator after disconnecting the supply is dynamic braking.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The tendency of a three-phase squirrel-cage induction motor to run stably at about one-seventh of its synchronous speed is called",
     "options": [
      "Cogging",
      "Crawling",
      "Hunting",
      "Creeping"
     ],
     "answer": 1,
     "explanation": "The air-gap flux contains space harmonics. The seventh harmonic field rotates in the forward direction at N<sub>s</sub>/7.<br>It produces a harmonic torque which can hold the motor at about one-seventh of the synchronous speed. This is called crawling.<br>(Cogging is the refusal of the motor to start at all owing to magnetic locking of stator and rotor teeth.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase induction motor is not self-starting because",
     "options": [
      "The rotor is short-circuited",
      "The supply voltage is too low",
      "It has no commutator",
      "The stator produces a pulsating, not a rotating, magnetic field"
     ],
     "answer": 3,
     "explanation": "A single-phase winding produces an alternating (pulsating) field, which is equivalent to two fields of equal magnitude rotating in opposite directions (double revolving field theory).<br>At standstill the two fields produce equal and opposite torques, so the net starting torque is zero.<br>An auxiliary winding is used to produce a rotating field at starting."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The single-phase motor whose connection diagram is shown in the figure is a",
     "options": [
      "Shaded-pole motor",
      "Split-phase (resistance-start) motor",
      "Capacitor-start induction-run motor",
      "Permanent-split capacitor motor"
     ],
     "answer": 2,
     "explanation": "The auxiliary winding has a capacitor C in series with it, which makes its current lead the main winding current by nearly 90° and gives a high starting torque.<br>The switch S in series with the auxiliary winding is a centrifugal switch. It opens at about 75% of synchronous speed and disconnects the capacitor and the auxiliary winding.<br>The motor then runs on the main winding alone. It is therefore a capacitor-start induction-run motor. (A permanent-split capacitor motor has no switch.)",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Among single-phase induction motors, the one with the lowest starting torque is the",
     "options": [
      "Shaded-pole motor",
      "Capacitor-start motor",
      "Split-phase motor",
      "Capacitor-start capacitor-run motor"
     ],
     "answer": 0,
     "explanation": "In a shaded-pole motor the weak rotating field is produced by short-circuited copper shading rings on a part of each pole.<br>Its starting torque, efficiency and power factor are very low, so it is used only for very small loads such as small fans and toys.<br>The capacitor-start motor has the highest starting torque (3 to 4.5 times full-load torque)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A linear induction motor has a pole pitch of 0.5 m and is supplied at 50 Hz. Its synchronous (linear) speed is",
     "options": [
      "25 m/s",
      "50 m/s",
      "100 m/s",
      "12.5 m/s"
     ],
     "answer": 1,
     "explanation": "In a linear induction motor the travelling field moves through two pole pitches in one cycle.<br>Synchronous speed v<sub>s</sub> = 2fτ, where τ is the pole pitch.<br>v<sub>s</sub> = 2 × 50 × 0.5 = 50 m/s. (The speed does not depend on the number of poles.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The rotor of a hysteresis motor is made of",
     "options": [
      "Laminated silicon steel with a squirrel cage",
      "Soft iron with salient poles",
      "Aluminium",
      "Hard magnetic material such as chrome or cobalt steel, with high retentivity"
     ],
     "answer": 3,
     "explanation": "The rotor is a smooth cylinder of hard magnetic material with a wide hysteresis loop (chrome steel or cobalt steel) and has no teeth or windings.<br>Torque is produced by the hysteresis lag between the rotor magnetisation and the rotating field. The motor runs at synchronous speed and is practically noiseless. It is used in record players, tape recorders and electric clocks."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A reluctance motor",
     "options": [
      "Has a DC-excited rotor and runs at synchronous speed",
      "Has a wound rotor with slip rings",
      "Has an unexcited salient-pole rotor and runs at synchronous speed",
      "Runs at a speed that varies widely with load"
     ],
     "answer": 2,
     "explanation": "The rotor has salient poles (unequal reluctance along the two axes) but no field winding and no DC excitation.<br>It starts as an induction motor; near synchronous speed the rotor is pulled into step, because it tends to align itself in the position of minimum reluctance with the rotating field.<br>It then runs at synchronous speed. The torque developed is called the reluctance torque."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Salient-pole rotors are used in alternators driven by",
     "options": [
      "Low-speed prime movers such as hydraulic turbines",
      "High-speed steam turbines",
      "Gas turbines only",
      "Any prime mover running above 3000 rpm"
     ],
     "answer": 0,
     "explanation": "Hydraulic turbines run at low speeds, so a large number of poles is needed (P = 120f/N). Salient-pole rotors, with a large diameter and short axial length, accommodate many poles.<br>Cylindrical (non-salient) rotors with 2 or 4 poles, small diameter and long axial length are used for high-speed turbo-alternators."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 12-pole alternator is driven at 500 rpm. The frequency of the generated EMF is",
     "options": [
      "25 Hz",
      "50 Hz",
      "60 Hz",
      "100 Hz"
     ],
     "answer": 1,
     "explanation": "f = PN/120.<br>f = 12 × 500/120 = 50 Hz."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The coils of an alternator are short-pitched by 60 electrical degrees. The pitch factor is",
     "options": [
      "0.5",
      "0.966",
      "1.0",
      "0.866"
     ],
     "answer": 3,
     "explanation": "Pitch factor k<sub>p</sub> = cos(α/2), where α is the angle by which the coil is short-pitched. k<sub>p</sub> = cos(60°/2) = cos 30° = 0.866."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When an alternator supplies a load at lagging power factor, the armature reaction is mainly",
     "options": [
      "Magnetising",
      "Cross-magnetising only",
      "Demagnetising",
      "Absent"
     ],
     "answer": 2,
     "explanation": "At zero power factor lagging the armature MMF directly opposes the main field MMF: wholly demagnetising.<br>At unity power factor it is cross-magnetising, and at zero power factor leading it is magnetising.<br>For a lagging load the demagnetising component reduces the air-gap flux, which is why the terminal voltage of an alternator falls on lagging loads."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The voltage regulation of an alternator obtained by the synchronous impedance (EMF) method is",
     "options": [
      "Higher than the actual value",
      "Lower than the actual value",
      "Equal to the actual value",
      "Always zero"
     ],
     "answer": 0,
     "explanation": "The synchronous impedance is calculated from the open-circuit and short-circuit characteristics, i.e. at unsaturated conditions, so its value is higher than under actual saturated operation.<br>The regulation calculated with it is therefore higher than the actual value; it is called the pessimistic method.<br>(The MMF method gives a lower value and is called the optimistic method. The ZPF or Potier method is the most accurate.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The full-load terminal voltage of an alternator is 2000 V per phase. When the load is thrown off, with the speed and excitation unchanged, the voltage rises to 2400 V per phase. The voltage regulation is",
     "options": [
      "16.7%",
      "20%",
      "25%",
      "83.3%"
     ],
     "answer": 1,
     "explanation": "Voltage regulation = (E<sub>0</sub> − V)/V × 100.<br>Regulation = (2400 − 2000)/2000 × 100 = 20%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "At a certain field current, an alternator gives an open-circuit voltage of 200 V per phase and a short-circuit current of 25 A. Its synchronous impedance per phase is",
     "options": [
      "0.125 Ω",
      "5000 Ω",
      "4 Ω",
      "8 Ω"
     ],
     "answer": 3,
     "explanation": "Z<sub>s</sub> = open-circuit voltage per phase/short-circuit current, both at the same field current. Z<sub>s</sub> = 200/25 = 8 Ω."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A high value of the short-circuit ratio (SCR) of a synchronous machine indicates",
     "options": [
      "A large synchronous reactance and poor voltage regulation",
      "A small air gap",
      "A small synchronous reactance and a high stability limit",
      "A low short-circuit current"
     ],
     "answer": 2,
     "explanation": "SCR = 1/(per-unit synchronous reactance).<br>A high SCR means a low synchronous reactance: better voltage regulation, higher synchronising power and higher steady-state stability limit, but a larger short-circuit current.<br>It corresponds to a large air gap, so the machine is bigger and costlier."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following is NOT a necessary condition for connecting an alternator in parallel with the bus-bars?",
     "options": [
      "The same kVA rating as the other machines",
      "The same terminal voltage as the bus-bar voltage",
      "The same frequency as the bus-bar frequency",
      "The same phase sequence as the bus-bars"
     ],
     "answer": 0,
     "explanation": "Conditions for synchronising: equal voltage, equal frequency, the same phase sequence and the voltages in phase at the instant of closing the switch.<br>The kVA ratings of the machines need not be equal; alternators of different ratings share the load according to their governor characteristics."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The active power (kW) shared by an alternator operating in parallel with others is changed by",
     "options": [
      "Changing its field excitation",
      "Changing the input to its prime mover",
      "Changing its power factor",
      "Changing the bus-bar voltage"
     ],
     "answer": 1,
     "explanation": "The active power output can come only from the mechanical input, so the load share is altered by changing the steam or water supply to the prime mover (governor setting). Changing the excitation alters only the reactive power (kVAR) share and the power factor of the machine, not its kW share."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A cylindrical-rotor synchronous generator has E = 1.2 pu, V = 1.0 pu and a synchronous reactance of 0.8 pu, with negligible resistance. The maximum power it can deliver is",
     "options": [
      "0.96 pu",
      "1.2 pu",
      "0.67 pu",
      "1.5 pu"
     ],
     "answer": 3,
     "explanation": "P = (EV/X<sub>s</sub>) sin δ.<br>The power is maximum at δ = 90°: P<sub>max</sub> = EV/X<sub>s</sub>.<br>P<sub>max</sub> = (1.2 × 1.0)/0.8 = 1.5 pu."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A synchronous motor is made self-starting by",
     "options": [
      "Increasing the supply frequency",
      "Connecting a capacitor across its terminals",
      "Providing a damper (squirrel-cage) winding in the pole faces",
      "Short-circuiting the stator winding"
     ],
     "answer": 2,
     "explanation": "The torque on the stationary rotor reverses every half cycle, so the average starting torque is zero and the motor is not self-starting.<br>With a damper winding in the pole faces, the motor starts as an induction motor. Near synchronous speed the DC excitation is applied and the rotor pulls into synchronism. The damper winding also suppresses hunting."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following statements about a synchronous motor is FALSE?",
     "options": [
      "It is inherently self-starting",
      "It runs at a constant speed at all loads",
      "Its power factor can be varied by changing the field excitation",
      "It can be used for power factor improvement"
     ],
     "answer": 0,
     "explanation": "A synchronous motor is not self-starting; it needs a damper winding or an auxiliary starting device. Statement A is false.<br>Its speed is N<sub>s</sub> = 120f/P at all loads up to the pull-out torque, its power factor can be controlled by excitation, and when over-excited it is used as a synchronous condenser."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The V-curve of a synchronous motor operating at constant load is shown in the figure. At the point P the motor is",
     "options": [
      "Under-excited and operating at lagging power factor",
      "Over-excited and operating at leading power factor",
      "Normally excited and operating at unity power factor",
      "Under-excited and operating at leading power factor"
     ],
     "answer": 1,
     "explanation": "The V-curve shows the armature current against the field current at constant load. The armature current is minimum at unity power factor (normal excitation).<br>To the left of the minimum (point M) the field current is lower than normal: the motor is under-excited and draws a lagging current.<br>To the right of the minimum (point P) the field current is higher than normal: the motor is over-excited and draws a leading current.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAkcAAAHLCAIAAABNu6ueAAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3dfXhTVYLH8ZMS2tLyUl5SwkKXUlBRIDAyyDCtiCWgtDuCIygtj1VE13EHCsqMPOra2rqwjsrjYquM+MzOiLQMigo6FCgVlrUVGKejpKMi8hIp0tooL9IKbdNm/zizd7NJG/qS9CYn389fuSc3956kbX49555zrsHlcgkAAJQQoXcFAADwG1INAKAOUg0AoA5SDQCgDlINAKAOUg0AoA5SDQCgDlINAKAOUg0AoA5SDQCgDlINAKAOUg0AoA5SDQCgDlINAKAOUg0AoA5SDQCgDlINAKAOUg0AoA5SDQCgDlINAKAOUg0AoA5SDQCgDlINAKAOo94V8PTee+999dVX/fv3z8rK0rsuAIAQY3C5XHrX4f9cvnzZbDZfuHBBCPHll1+OGTNG7xoBAEJJcPVAvvfee5GRkX369BFCvPbaa3pXBwAQYoIr1TZt2rRw4cK5c+cKITZu3BhU7Uh3CxYsqKys1LsWCnr++edffvllvWsBIIQFUaqdPXt2586dixYtuvvuu4UQp06d2rt3r96VasPBgwe3bt166dIlvSuimoaGhmeeeebs2bN6VwRACAui0SJbtmz5x3/8x6lTpzqdzqFDh37zzTevvfbazJkzPXZramqqq6uTj4cMGRIdHS2EqKystNvtt9122zfffCOfGjx4cJ8+fc6dO/df//VftbW1V1999c033xwRESGEuHz58ocffnjs2LFhw4alpqbGxsa6H7+5ufnIkSN2u/3cuXPR0dGTJk26+uqrtWdbW1tXr14thHA4HKdPnxZCjBgxoqampqWlRQgRFRVlMpnknvJZIYTBYBg+fLgQ4uLFi/KSoRBi+PDhBoPB6XTu3bs3JiYmJSVFljc2NpaXlx8/frxXr17jx4+/4YYbDAZDRz69b7/9try8vKamxmg0xsXFJSUljR07NjY2tvt1Gzt27OXLl4UQkZGR8fHxQogLFy6UlpZOnjw5KSlJvuTcuXP79++vqanp27fvtGnTtAuiLS0tNTU17j+s8+fP79+/v66ubuzYsTfeeKP7W3j55Ze/++6777//XlbPZDJFRUV15L0DwP9xBY2f/vSnTz75pHy8YsUKIURMTMz333/vsdupU6cWL148ePBgIcSmTZu2bdtmsViEEBMnTqytrV2yZIn85l25cuUDDzzg/rU4ffr0Q4cOZWVlucfY6NGja2tr3Y8/ZMiQXr16zZgxIysr69prrxVCLF68WD61devWkSNHyhdGRkZGRUVFRUW5XK4nn3xS1mHq1KnacR5++OHp06cLIeQ+Lpdr37598+fP79WrlxDi5MmTzz///NChQ4UQy5cvlzuUlpYOHz48Li4uIyPDarVGRERMmTLl1KlTvj+3S5cuPfTQQ0ajcezYsffcc8/Pf/7zxMREIcSSJUv8UrdXXnlF7jxmzJhvvvlm6dKl8j+Jd955R772+eefj4mJSUpKysrKmjhxohAiKyvr8uXLLpfr7Nmz999//5AhQ4QQjz322AMPPCBfKy1YsEAe4ciRIz/60Y/k/xxGo1F+sPv377/yLw0A/H/BkmonTpwwGAyff/653NSuWv3ud79rc3957S0pKenmm29+9NFH77777okTJ8qn7rrrLiHErFmz/vjHPx46dKiysvKZZ56R35g333zzq6++un///sOHD2/atGnQoEHy29b9yHFxcYcPH5aPGxsbR48eLYTYtm2btoP8uv/ggw/cX/X66697JIfL5fr888/dk0MaMGCAEGLcuHF33HHHk08+mZycLFOtqqoqMjLSbDZXV1fLPeUVJo9jemhtbZ0zZ44Q4uGHH25padEK7733Xplqfqnbxx9/LISIjo7+0Y9+dN999/3bv/3b0KFDZapt2LBBCJGamtrY2ChPvXDhQiHEqlWrPH5Yd9xxx549e44dO2a32wsLC2UbtKSkRNtN/uCefvppH+8XAHwLllTLz8+//vrr3UvGjRsnG1ht7i+/KJ999lm5eenSpfvvv18+bvPLccGCBUKIX//61+6FeXl5Qohbb73VvfBf/uVf3Dfvv/9+j+TzS6r9+c9/lptVVVXPPPOMy+WaP3++EEI+llpaWmTuHjx4sM0PweVyvfHGG0KIkSNHNjc3u5dv3bq1y6nmXTeZarGxsa2trfKp//zP/3z//fedTuewYcM8aih37t+/v8w51//+sJ577jn3c8kwzsvL00pINQDdFyyjRYqKihYtWuReIseMfPDBBydOnGjvVdo1p+jo6FdffdXH8ceOHSuEcDgc7oXy8s+3337rXvjSSy+5b8over8PYdBqPn78+FWrVrW2tpaUlAgh3C81RUREXHfddUKIAwcOtHecjRs3CiFuu+02o/H/XSKdPXv2gw8+6Je6tfnU4sWLU1NTP/roo5qamujo6ClTpmj7jBs3zmAwfP/995999pmPs8gP3+MnAgDdFBSjRT766KMvvvhi7Nixn3zyiVY4fvx4IYTL5Xrttddko6o7ZA+k6/9PFWizUON0Oi9duiQHSgSa3W7/4YcfhBDNzc12u10rj4yMFEJoo2O8ya5a2a51169fP/ekCRCZW3FxcadOnXIv79Onzw8//OCj2uJKHz4AdE1QpNqmTZsMBsNtt93mUW4wGFwu18aNG5966qkODgXspsbGxoKCgrfeeuvLL7+MioqKiYk5d+5cD5xXO8uCBQvk171m6NCh7iMsPHz33XdCiLi4uIBWrz2y2g6H4yc/+Yl7eb9+/fr16+fxRgCgB+ifai0tLVu2bFm3bt2yZcs8nnrppZeWLl1qt9v3798/Y8aMHqjMXXfdtX379uzs7N27d/fv318I8atf/Wrt2rWBPq8cfCiEqKysTEhI6OwLnU5nQKrVsbOPHDny+PHjulQAADzo/990aWnpt99+e+edd3o/tWDBAvm92TOrZx09enT79u19+/Z97rnnZKT1GDlRQXT+Ap7ZbBZCnDlzxv916gBZbeZNAwge+qfapk2bZs6cKQcWeoiPj09NTRVCbN26taGhIdA1kcNSRowYIa9mdYrsbZPznbsgISFh4MCB4n+vk3Xc1KlThRD79+8PXN18kDPhzp8/72NEDwD0JJ1TraGhYfv27ZmZme3tICc/1dfXb926NdCVkcPov/nmG98der179xZCeKyYJVP5xIkTjY2NXTv7vHnzhBDr1q1ramrq+KuWLFkihNi1a5ePcZLdr1t7LBaLXF7k2Wef7f7R2vxgAaBTdE61t99+2+l03n777e3t8POf/1y2nP7whz8EujLjxo0bNGjQuXPnli1bVllZuXfv3tWrV7/99tseu8l52evXrz916tSXX3759ddfCyEmTZrUt2/fs2fPZmZm7ty5s7S0dOPGjZ36rs/NzY2Li7PZbKmpqbt27aqurj5z5szHH3+8ZcsWH+MwrVbrAw880NLScsstt6xZs+bw4cO1tbUnT548dOjQpk2b5D7dr1t7DAbD2rVrDQbDK6+8snjx4oMHD9bU1Hz11VcHDhzYvn17Z48mP9g33njj008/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N3Sskno++OCDe+65R+9aAH5DDySCWkpKSnR0tHzct2/fW265JaCni4gIu//zVq9e7XQ69a4F4DekGoLa+vXrhRCtra1nzpyRJVFRUSaTyWO3c+fO7d+/v6ampm/fvtOmTRszZkwHj3/58uWKioqTJ086nc7BgwdfunSp43W7dOmS9toBAwYkJCSMHTvWZDKdPXv2hx9+kPuMGDFCPnA4HI2NjfJxfHx8ZGRkU1NTXV2dLBkyZIgM78rKSrvdPnv27AsXLsinhg8fbjAYnE7n3r17Y2JiUlJSZHljY2N5efnx48d79eo1fvz4G264wWAwyKdqa2tlUPXr12/AgAFNTU0VFRVHjx4dMWJEamqqe6fuRx99tHv37pSUlNOnTwsh+vfv379//45/AkAwcgG6euKJJ4QQUVFRPvapr6//5S9/ed111wkhbrrpJo9nn3/++ZiYmKSkpKysrIkTJwohsrKyLl++rO1QUFAghLjllls8XlhUVGQymfr06ZOWlrZo0aJ58+Zde+21QoiRI0desdqFhYUDBw40mUwLFy7MzMy8/vrrhRCjR492uVzFxcXaxIBLly7J/V955ZXbb7+9d+/eQogDBw64XK5Tp04tXrx48ODBQohNmzZt27bNYrEIISZOnLhv37758+f36tVLCHHy5Mnnn39+6NChQojly5fLo5WWlg4fPjwuLi4jI8NqtUZEREyZMuXUqVPy2ZycnGuuuUYIcdttt+Xl5cnXStdee63D4ZC7Wa3WqKgoIURERERUVFRUVNTTTz99xTcOBDlSDTprL9XuvffeiooK95JXX33VO9U2bNgghEhNTW1sbHS5XK2trXL4yapVq7R92ky1t956y2AwDB8+/Pjx41rhvn37OpJq//7v/y6EmD59+oULF7TC3//+9zLVXC5XdXW1R6pJMmBkqklz584VQiQlJd18882PPvro3XffPXHiRPmUHB0zbty4O+6448knn0xOTpapVlVVFRkZaTabq6ur5Z4vv/yyEGLq1KnaYV944QX52m3btn3++eenT5/+05/+FB8fL4R49NFHtd1kU3jmzJm+3y8QQsLuKgJCxaFDh1pbW33v09LSkpubK4RYs2ZNZGSkEMJgMKxatUoIsX79+qampvZe2NraumLFCpfL9Zvf/CYpKalTFTtz5kxOTo4Q4tVXX3Xvr/unf/qnLl+W+8UvfrF3797f/OY3GzZsmDJlivtTv//977du3Zqfn//b3/522LBhQoi8vLympqYVK1Zo3ZsPPvjgoEGDDh06dOjQIffXJiYmzp07d+zYscOHD09PT1+5cqUQ4qOPPupaJYGQwHU1BIXGxkaz2exeol1z8uGjjz6qqamJjo52T4Jx48YZDIbvv//+s88+mzRpUpsvrKioqK6uNhqN8+bN62xVN2/e3NzcPGHChKuvvtq9fMiQIbLp0wXaJbHo6GjZJPV+avz48ePHj29tbS0pKRFC3Hjjjdo+ERER1113XXl5+YEDB6ZOndreWeTlRofD0bVKAiGBVENQ6N279x//+Ef3krvuuuuKr5KrYcXFxZ06dcq9vE+fPj/88IOPXPzrX/8qhEhMTIyNje1sVSsrK4UQ48aN835q5syZnT1aZ9ntdjkUpbm52X0BFNlU9f2vgGxKulyuwFYR0BWphqAQERExY8YM95LJkydf8VXnzp0TQjgcDrn4iKZfv379+vXz0R8o2yuDBg3qQlW/++47od9kcPmWhRALFizweINDhw7VZkEAYYtUQ5Bas2ZNQkKC733kKMGRI0fKNbc6Tl6x0zr3OkWeVK85XvLsQojKysorfj5AGGK0CILUpEmT5Kh3H+QOZ8+e7ezBBw4cKLp6hUle/9Pmz/Uw7TPpwrsGwgGphhAmJ3idP3/+xIkTnXrhhAkThBB2u112J3aKHI5x8OBBH2Mstb7BlpaWzh7ft4SEBBnJ8vIeAA+kGkKYxWKR4/KfffbZTr1wxowZcXFxra2tcqZXp9x55519+/Y9e/bsunXr2tvHZDLJYPv88887e/wrkuM2161b5yNWO0jOCu/UiipAkCPVEMIMBsPatWsNBsMrr7yyePHigwcP1tTUfPXVVwcOHNi+fbuPF0ZHR69Zs0YIkZeX9/TTT3/55ZenT5/+8MMPN2/efMWTDhw4cP369REREatWrXrwwQfLy8vPnDlTXV19+PDh119/XY7m6N279w033CCEWLx48Ztvvrl3794333zzySef1NbB6o7c3Ny4uDibzZaamrpr167q6uozZ858/PHHW7ZsuXz5cqcOJRePlutmnTlzRg4NBUKb3tPAEb5efvnlpKQkbchGnz59rrnmmnvvvdd7z927d8+cOVMu/xgVFTVlypRf//rX2rPvvvuuXExLc80112zYsEE+lZqaOmTIECFEdHT0DTfc8Pjjj7tXwH1JybFjx8qmW69evaZNm/bBBx/4qPyuXbt+/OMfu5+0X79+S5Ysqa+vlzu4j+aIjIy89dZbt23bNnbsWCFEUlJSbm7u0aNHU1NTY2JihBCDBw+eMWPGli1b5Gu3bds2ZcoU+cmMHDkyLS2tqqrK/eyffvqpXChLO7vJZHrkkUeamppcLtd9990nlxHp06fPTTfddPDgQZfLdc8998hZ20ajMSUl5ZNPPnG5XK2trWlpafIIBoNh1qxZXfpJAkHE4GLyCpTw9ddfnz592uVyJSYmekzo9qGlpeXIkSPnz58fNmxYZxcZEUI4HA673e5yuUaMGGE2mz2G2jc1NR09erSpqenaa691X1PYX86fP3/8+PHGxsahQ4e6/3/QKS6X68iRI5cuXRo1apS8YgeENFINAKAOrqsBANRBqgEA1EGqAQDUQaoBANRBqgEA1EGqAQDUQaoBANRBqgEA1EGqAQDUQaoBANRBqgEA1EGqAQDUQaoBANRBqgEA1EGqAQDUQaoBANRBqgEA1EGqAQDUQaoBANRBqgEA1EGqAQDUQaoBANRBqgEA1EGqAQDUQaoBANRBqgEA1PE/HMJfj8f4q/cAAAAASUVORK5CYII="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The inverted V-curves of a synchronous motor show the variation of",
     "options": [
      "Armature current with field current",
      "Speed with load",
      "Torque with load angle",
      "Power factor with field current"
     ],
     "answer": 3,
     "explanation": "V-curves: armature current against field current at constant load.<br>Inverted V-curves: power factor against field current at constant load.<br>The power factor rises to unity at normal excitation and falls on either side (lagging when under-excited, leading when over-excited), giving the shape of an inverted V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A synchronous condenser is",
     "options": [
      "An under-excited synchronous motor running on full load",
      "A capacitor bank connected across a synchronous motor",
      "An over-excited synchronous motor running on no load",
      "A synchronous generator supplying a capacitive load"
     ],
     "answer": 2,
     "explanation": "An over-excited synchronous motor draws a leading current. Run without mechanical load, it takes almost purely leading reactive power, like a capacitor.<br>It is connected in parallel with the load to improve the power factor, and its kVAR can be controlled smoothly through the field current."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A load of 100 kW operates at a power factor of 0.6 lagging. The leading kVAR to be supplied by a synchronous condenser to raise the power factor to unity is approximately",
     "options": [
      "133.3 kVAR",
      "80 kVAR",
      "60 kVAR",
      "166.7 kVAR"
     ],
     "answer": 0,
     "explanation": "cos φ = 0.6, so φ = 53.13° and tan φ = 0.8/0.6 = 1.333.<br>Reactive power of the load Q = P tan φ = 100 × 1.333 = 133.3 kVAR (lagging). For unity power factor the condenser must supply the whole of it: 133.3 kVAR leading."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 500 kVA alternator supplies its full load at 0.8 power factor. If the total losses are 20 kW, its efficiency is approximately",
     "options": [
      "96.15%",
      "95%",
      "96%",
      "95.24%"
     ],
     "answer": 3,
     "explanation": "Output = kVA × power factor = 500 × 0.8 = 400 kW.<br>Input = output + losses = 400 + 20 = 420 kW.<br>Efficiency = 400/420 = 0.9524 = 95.24%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a permanent magnet synchronous motor (PMSM),",
     "options": [
      "The rotor field is produced by a DC winding fed through slip rings",
      "The rotor has a squirrel cage only",
      "The rotor field is produced by permanent magnets, so no field winding or slip rings are required",
      "The stator carries permanent magnets"
     ],
     "answer": 2,
     "explanation": "The stator has a three-phase distributed winding like that of a synchronous motor; the rotor carries permanent magnets (surface-mounted or interior).<br>As there is no field winding, there is no field copper loss and no slip rings or brushes, giving high efficiency and high power density.<br>The back EMF is sinusoidal and the motor is fed with sinusoidal currents from an inverter."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The permanent magnets used in modern permanent magnet brushless DC motors are generally made of",
     "options": [
      "Rare-earth materials such as neodymium-iron-boron or samarium-cobalt",
      "Soft iron",
      "Silicon steel",
      "Copper-nickel alloy"
     ],
     "answer": 0,
     "explanation": "Rare-earth magnets (NdFeB, SmCo) have very high remanence and coercivity and a high energy product.<br>They give a high air-gap flux density with a small magnet volume, so the motor has a high torque-to-weight ratio. Ferrite magnets are used in low-cost motors."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a permanent magnet brushless DC (BLDC) motor, commutation is carried out",
     "options": [
      "By carbon brushes and a commutator",
      "Electronically, using rotor position sensors and an inverter",
      "By a centrifugal switch",
      "By slip rings"
     ],
     "answer": 1,
     "explanation": "The armature winding is on the stator and the permanent magnets are on the rotor. Rotor position sensors (usually Hall-effect sensors) signal the inverter to switch the stator phases in sequence, which is electronic commutation.<br>The back EMF is trapezoidal and the phase currents are rectangular. With no brushes there is no sparking and little maintenance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A four-phase stepper motor has 50 rotor teeth. Its step angle is",
     "options": [
      "7.2°",
      "3.6°",
      "0.9°",
      "1.8°"
     ],
     "answer": 3,
     "explanation": "Step angle β = 360°/(m × N<sub>r</sub>), where m is the number of stator phases and N<sub>r</sub> the number of rotor teeth.<br>β = 360°/(4 × 50) = 360°/200 = 1.8°.<br>(The motor makes 200 steps per revolution.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A stepper motor with a step angle of 1.8° is driven at 1000 pulses per second. Its speed is",
     "options": [
      "1800 rpm",
      "200 rpm",
      "300 rpm",
      "500 rpm"
     ],
     "answer": 2,
     "explanation": "Steps per revolution = 360°/1.8° = 200.<br>Revolutions per second = pulse rate/steps per revolution = 1000/200 = 5 rev/s. Speed = 5 × 60 = 300 rpm."
    }
   ]
  }
 ]
};
