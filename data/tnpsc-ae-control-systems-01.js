// TNPSC AE (Electrical) – Control Systems. Converted from the author's mock test page.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-control-systems-01"] = {
 "id": "tnpsc-ae-control-systems-01",
 "exam": "TNPSC AE",
 "title": "Control Systems – Test 1",
 "duration": 90,
 "negativeFraction": 0,
 "answerNotKnown": true,
 "instructions": [
  "100 questions on Control Systems, covering transfer functions, block diagrams, time response, Routh stability, root locus, Bode and frequency response, compensators, controllers and state space. 90 minutes.",
  "Control Systems looks heavy, but the questions follow clear patterns. Practise them once and you will spot them instantly.",
  "Each question carries 1½ marks (150 marks in all) and has five options, (A) to (E). Choose (E) Answer not known only if you really cannot work it out. There is no negative marking.",
  "The timer keeps running even if you close the page. The test submits itself when the time is over.",
  "After you submit, read the solutions carefully — they explain every step and turn each question into quick revision."
],
 "sections": [
  {
   "name": "Control Systems",
   "questions": [
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The transfer function of a linear time-invariant system is defined as the",
     "options": [
      "Ratio of the Laplace transform of the output to the Laplace transform of the input, with all initial conditions zero",
      "Ratio of the output to the input in the time domain",
      "Laplace transform of the unit step response",
      "Ratio of the Laplace transform of the input to that of the output"
     ],
     "answer": 0,
     "explanation": "Transfer function G(s) = C(s)/R(s), where C(s) and R(s) are the Laplace transforms of the output and the input.<br>It is defined with all initial conditions taken as zero, so that it depends only on the system parameters and not on the input or the initial state.<br>It is also equal to the Laplace transform of the unit impulse response."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The transfer function approach is applicable to",
     "options": [
      "Non-linear systems",
      "Time-varying systems",
      "Linear time-invariant systems",
      "All types of systems"
     ],
     "answer": 2,
     "explanation": "The Laplace transform converts a linear differential equation with constant coefficients into an algebraic equation in s.<br>This is possible only when the system is linear (superposition holds) and time-invariant (constant coefficients).<br>Non-linear and time-varying systems are analysed by the state variable method."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the mechanical translational system shown in the figure, the transfer function X(s)/F(s) is",
     "options": [
      "1/(Ms + B + K/s)",
      "1/(Ms<sup>2</sup> + Bs + K)",
      "Ms<sup>2</sup> + Bs + K",
      "K/(Ms<sup>2</sup> + Bs)"
     ],
     "answer": 1,
     "explanation": "Applying Newton's second law to the mass M: f(t) = M d<sup>2</sup>x/dt<sup>2</sup> + B dx/dt + K x.<br>Taking the Laplace transform with zero initial conditions: F(s) = (Ms<sup>2</sup> + Bs + K) X(s).<br>X(s)/F(s) = 1/(Ms<sup>2</sup> + Bs + K).<br>(Option A is the transfer function V(s)/F(s) with velocity as the output.)",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAkAAAAEBAQMAAACquIghAAAABlBMVEX///8AAABVwtN+AAAFdUlEQVR42u2bv2/bRhTHP0cylpAYthAEhoB6YNEOHjoYaAcBBRK2k7canTpqKjL6Pwi7dWumoujkqciYv6BgM2UoEM9dKqAZtIV2XUAyaF4HnX5RlMw7Phcuwjc8i7T0xfHee997790RGmmkkUYaaeQ/li0AOsH8jucGpGKA49x9KN3Jn1YKkKgFaFug4QTonwCIlY5rPhp+DErpqO4cQZ/HqdefXweWv2/p2WT98fWv1wIjGnEZQ+gMNFZKKaXanHGVQFx7RDoyvlQX6AoyJIBeQyAyoghyiRGNAT9anGwfYHdcGWH7cv7x6is6p7X9CJ7+SL/+HAHft3UoAoSOVLJ8Z9eaj4zplMyIGEgBpZ47jSwDYQ3UGhXvnHdw8ex2ta8VrZY9Ln5jZ+U3h4Xr0kf7bGg/X97N3lIH6FAKqC8EVAyhylK02qfYW610RC7uXgrUjoWALiJHoOLzLjJfLSBcH23FbTpuQH5Sso46pahFPzrcd/OjreKXfv/b7dE+WXHIczegA4kU3nOL9VIgPwGhuuLmlbaS1bYQerRtKaChFBDvA1AyUwOAU2sgQz8qnCkAFVkDGWb1OlNFx5reFqk2iACOAO8I8KzpTb0xcdADWt2Z2rclNs9E7c5boBVMlU5tRhOYQhcguwTyi6lqW5t/z3wOr4DOaKp2xrZA07noKWBfAfvXQJa5Uu1JFkMvi2FEDF2rddIDZahWDXIgzYEoj4yyAZoazUuIINYRnGiMcqFaHwaohAEY1bfzo725J8SQ8ByV8BxlFyMBZKABtMcZHiRGJbzGN5bT1ehmV2ut9Qh6tIzq4kPX/EfrvGLmP6273qKNCvCvCbhW6+ZoM0OmbEFKGy4matuRaj06cMUOjCYqdAQasw+KzKhrRk5UCxkjyOIuZHEIxJET1Zpf5pPGRw/yKHXMavPoBIhOQEcpaIuMx2MetaDDgVGEfeDD6p7tA/4vMwo7TxM4PzwFdXAKamgCujVe05BcTo/nlw8BHibAqwR4ZRf++/NE6wnA5zP1gd0q8mh++SfAX5Nosau3vBLwFODdTFVfHxOhHNJzqM7K0+O6jfYi1TqIH6gFoEt3oM6jWWfcW+4C2XbZuiQyOWQahhIdLYg4ExnRt/wk0mPj5xdPy6nWQdrlVGsvg40NBMfMX/WFgESitkC19YD26gCE5VRrDzPaQLUWnh13hai2PxtFTao9WwTya/n1QIRqGREt9sEqz5HKeRYvztGcswMrqtXFRl7mWq5/gZaq+2MhoDIcNbAHGpV2qLsSVAvQcqDaL0vnKDFALyvjrClze5PlSFl0Uz6aV1TLWYkHeNWL4HxjA+GBTf4xS6TnW2Iqv5qM6L5FjGyt27X13PZlVndtPSujrTHb2DQQTuuG2tBQbWzFZCUTF06AbIxGwqYd0+oMmYU6XluujyysH6w9H1Ivq30Pe7W1gTpSQKHUsN7JVJB2UbuxfBOqae2idtNk35cC6koBvRQCkjOa1G7WA6lYKxrNNEMH1kAFqlXOIypS7XeTg2Fhw5B3m2r7ZQmPC9Ax9Y8geHXOm6zs98dCQPekrLYtBfSNFNCxFNUmQkAiRsMTMpo5OKAXJAd4opcldaBa6lCtWhAP4De1LJ2Gav8HVIsU1dJQ7Y1UGzVUe5epdrWBoMqy2kp59nC1jeogJVs+qmHI2wSS2oRyiPVbplqxk5UtqQaCGNWuHId95gjUK948TYWodnwkdRx24LiHULRat+tktXu3eBw2lDoO+0KIRlpSL1WMP5YitlRkFSmDV9rtnZq8SqvfiWrHSt1QVJQDuebLb4o04ti9938QotqtXan0+Nao1hXoQGiKSO7emwdS6fHdevOgkUYaaaSRdfIveJJcXwbRGCIAAAAASUVORK5CYII="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the force-voltage analogy, the mass M of a mechanical system is analogous to",
     "options": [
      "Capacitance",
      "Resistance",
      "Conductance",
      "Inductance"
     ],
     "answer": 3,
     "explanation": "Mechanical equation: f = M dv/dt + Bv + K∫v dt.<br>Series RLC equation: e = L di/dt + Ri + (1/C)∫i dt.<br>Comparing term by term (force ↔ voltage, velocity ↔ current): M ↔ L, B ↔ R and K<br>↔ 1/C.<br>Hence mass is analogous to inductance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the force-current analogy, the spring constant K is analogous to",
     "options": [
      "Reciprocal of inductance",
      "Capacitance",
      "Conductance",
      "Inductance"
     ],
     "answer": 0,
     "explanation": "Mechanical equation: f = M dv/dt + Bv + K∫v dt.<br>Parallel RLC equation: i = C de/dt + e/R + (1/L)∫e dt.<br>Comparing term by term (force ↔ current, velocity ↔ voltage): M ↔ C, B ↔ 1/R and<br>K ↔ 1/L.<br>Hence the spring constant is analogous to the reciprocal of inductance."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the RC network shown in the figure, the transfer function V<sub>o</sub>(s)/V<sub>i</sub>(s) is",
     "options": [
      "0.1s/(1 + 0.1s)",
      "1/(1 + 10s)",
      "1/(1 + 0.1s)",
      "1/(1 + 0.01s)"
     ],
     "answer": 2,
     "explanation": "By voltage division in the s-domain: V<sub>o</sub>(s)/V<sub>i</sub>(s) = (1/sC)/(R + 1/sC) = 1/(1 + sRC).<br>Time constant RC = 10 × 10<sup>3</sup> × 10 × 10<sup>−6</sup> = 0.1 s.<br>V<sub>o</sub>(s)/V<sub>i</sub>(s) = 1/(1 + 0.1s).",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAmYAAADjAQMAAAAVAEqLAAAABlBMVEX///8AAABVwtN+AAADOUlEQVR42u2bMW8TMRTH/7bTJkPU3NDhhkq5j5CRAYWrWBg7MlZiYURi6YCUgzIiwSdAGVj4Dkh1qcTcDwDSIZYgMVxRh6okZ4bzXVJfm55jtwXp/YdEcvx+erbf2Zd37wASiUQike5MPS8UkQMQLBPop+40tg+gLUKBZ4PGRvzqnxJgUwDIJh5oOYAJMmAXPnzDKAVa2ELL07yJ9a4IZNeLb4UCBB58m2rf4jT0QHujaXI39DDSc4xSAIiOQ2+r0BGDrdRT9AIB8PSDp+jFDJjs7Xm46k9SoH+Ytd9Pp7STkkj+pLQyeNzJPUnq78Fd+XYjtJETxLRWSfN5a9f6VtaFb+xz3NyT0LwxmVvrkR5EFgOrnf2VNdefSXNYVJ/7i9YCI1VTOW8P1HWqbspuJt6+s5rKLidGe2w2tExa4uRScpGW2+DSrHZXcDHe8MTiLj6r9a2sC5raks1pp2ak16yHFjuSqPUcOuxv4v/c31Y4ZW5tpEv+9bB/5FwgGtGIRjSiEY1oRCMa0YhGNKIRjWi3QhM6eXhm4YC6rLVTPAADANmxdsDUgJcjZbL5A7CemiolmQLQbUuwMtc7UNW8vbKdPs4BBGtjqEPdkiaJpvHWrDHnhDHGYgEAO4uPkF+quPD9rejtW/q2AQDdMNJ5tRd7OEolIAD1iU8PlB1t7Zwp9mV989fG4zGA319/9o+jMTgwy7FCUlWxBZNJVuSo+cLDUsfwL1Yhfx07hP99ADiNFtCJA+3IdPTRKr6VYasAgMcVTa3gG2eKJUCZhDxDOh+ptNhKekopJfUmUQ1K7JSrgHfMeuqKa+cUvJj+2SiNkWrfpiyxuLJajMV5DuD5n1328V7R3J6XkTxclnVduiOVSVQeSkjtW54IuGrMSppyuBbKVZXV1Mu44zhSlgXzsIgCRxrQabkcTHTWE41oRCMa0YhGNKIRjWhEIxrRiEa062lDJ8jQoG0nLjTT+odsbtur9a2sdSXzt6g5LTD7zq2LfA2XaXNaLU00t/ZbkVvmkvo2qW11VfXjjcRbckkl81WqVzInLrXHuK72eNtiTVF7PWLbqD0eWkTvZGwuimnt9x0BEolEIi3VX2tAC9kWT3sHAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit impulse response of a system is c(t) = e<sup>−2t</sup> for t ≥ 0. Its transfer function is",
     "options": [
      "1/(s + 2)",
      "2/(s + 2)",
      "1/(s − 2)",
      "s/(s + 2)"
     ],
     "answer": 0,
     "explanation": "For a unit impulse input R(s) = 1, so C(s) = G(s).<br>The transfer function is the Laplace transform of the impulse response.<br>G(s) = L[e<sup>−2t</sup>] = 1/(s + 2)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit step response of a system is c(t) = 1 − e<sup>−3t</sup> for t ≥ 0. The transfer function of the system is",
     "options": [
      "1/(s + 3)",
      "3/(s + 3)",
      "3/(s(s + 3))",
      "s/(s + 3)"
     ],
     "answer": 1,
     "explanation": "C(s) = 1/s − 1/(s + 3) = 3/(s(s + 3)).<br>For a unit step input, R(s) = 1/s.<br>G(s) = C(s)/R(s) = [3/(s(s + 3))] × s = 3/(s + 3).<br>(Option C is C(s), not the transfer function.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The open-loop transfer function of a system is G(s)H(s) = 10(s + 2)/(s(s + 1)(s + 5)). The type and order of the system are respectively",
     "options": [
      "0 and 3",
      "1 and 2",
      "3 and 1",
      "1 and 3"
     ],
     "answer": 3,
     "explanation": "Type = number of open-loop poles at the origin = 1 (the factor s in the denominator).<br>Order = highest power of s in the denominator = 3 (poles at s = 0, −1 and −5).<br>Hence it is a type-1, third-order system."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The DC gain of the system G(s) = 20/(s<sup>2</sup> + 6s + 5) is",
     "options": [
      "20",
      "5",
      "4",
      "3.33"
     ],
     "answer": 2,
     "explanation": "The DC (zero-frequency) gain is the value of G(s) at s = 0.<br>G(0) = 20/(0 + 0 + 5) = 4.<br>This is also the steady-state value of the output for a unit step input."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The closed-loop transfer function of a negative feedback system with forward-path transfer function G(s) and feedback-path transfer function H(s) is",
     "options": [
      "G(s)/(1 − G(s)H(s))",
      "G(s)/(1 + G(s)H(s))",
      "G(s)H(s)/(1 + G(s)H(s))",
      "1/(1 + G(s)H(s))"
     ],
     "answer": 1,
     "explanation": "Error E(s) = R(s) − H(s)C(s) and output C(s) = G(s)E(s).<br>C(s) = G(s)[R(s) − H(s)C(s)], so C(s)[1 + G(s)H(s)] = G(s)R(s).<br>C(s)/R(s) = G(s)/(1 + G(s)H(s)).<br>(For positive feedback the sign in the denominator becomes negative.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the block diagram shown in the figure, the closed-loop transfer function C(s)/R(s) is",
     "options": [
      "4/(s + 9)",
      "4/(s + 3)",
      "4/(s − 7)",
      "8/(s + 9)"
     ],
     "answer": 0,
     "explanation": "G(s) = 4/(s + 1) and H(s) = 2, with negative feedback.<br>C(s)/R(s) = G/(1 + GH) = [4/(s + 1)]/[1 + 8/(s + 1)].<br>Multiplying the numerator and the denominator by (s + 1): C(s)/R(s) = 4/(s + 1 + 8) = 4/(s + 9).",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAADWAQMAAADCXyfrAAAABlBMVEX///8AAABVwtN+AAADlklEQVR42u2av3LTQBDGvzsJZAYRiy7DBEa8gctUiUrKlBQUfgTKdDlSAB0pKXgHeAGYC5MHSEnFKAzDpJQ9nkFmLIlCcuzTP58tiSTDfpUyln5Z7e3u3Z4OIJFIJBLpurWf5CVWPcK7s0YXPWI5cdwCqwlNaEIT+gagWV2V376VDnFvKvrJIaywG4f8eItdq+oBr6lDPjuy/AcmGqKNs7HbeGzKbzVl8r78/qQp2hI468TqRGwB5+X33//V0OqdNtK0nBAC04oF2qN10H0JzywE72xzc/u+AwFwYLLHvFj9MQBisTH66cEBZOqQe1woMTVAHmsvLi/rsQaAgT+En6JnCRSYDT+X0caKV9haXPrAEBJONowmkgJIzY1hPfqhUKaKEXA5jxDLXwHaWVFpF5ZZYAALs+Az795R69ljWebCGnlLFUdC8mMnQyf5Cl8S7FI7PnbTKpRaNLNtDIGjRXclAaj9VggALL0Olq6LipkwDNipgTuF95Vl+ampP3MAB2AilABezZurNIFOl9otJ/1nyfwvLN/OGBMX8ysTl/AQDzL0GFO18E8Ks1RUH9jSV+fl5FmGDpFLv3eFZycrvLDw4BQJHPgZmqEnhVKvATDl0ZN68rlYLgQueJBl4+wY3nLOjOHmhnJVQ/5b8ccJhDMDOGB/eW4p+XdeKE9j7fiIAHz8zr6lDhntu6PcuDkAFxuvny6caJ6NiMBkflRMjSGrUuJhO0PH+RDpVa4KWG58yyUQZOhE5O7/CfQqTdKYfny480okeWHYtirM0VIA7wqdm2SnwIvS6cnXRYuqxcJMssNStH5trUJHu6/LV0/+nn4JrIixN4KVx8fXXtP19UlU4ajmbdK4fKEauS10YBWMg+ZovtbIrGe1g466girzjE+A8aGTlnTqApHZEN0DOurRex22/2ZnaOd2bhDxjtBHodvdyxSm7UHtFsNd2uf779H9Qjd0nVbrlqFTRsNIaEITmtCEJjShCU1oQhOa0IQmtP5+nqF+qdDY/uSt27DBE2ydr99NfB1Q8BGa0IQmNKEJna4ZQs0TbdA/X5Idt+XZVG4rJyNa+VAVB8XTg237+mVnaI2zwfzfR1bxMB2Us+77qz8t8cozQPVST6bEjRLAUj+XPkj81n020D+itK7VWS7Z/datvjoxNmndan6VjMO20Vasm+c3qahOOc0yhCY0oQlN6K7RTpubcUlnW4gkEolEIq2tv1CZN5IBrF/4AAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Two blocks with transfer functions G<sub>1</sub>(s) and G<sub>2</sub>(s) are connected in parallel, with their outputs added. The equivalent transfer function is",
     "options": [
      "G<sub>1</sub>(s)G<sub>2</sub>(s)",
      "G<sub>1</sub>(s)/G<sub>2</sub>(s)",
      "G<sub>1</sub>(s)/(1 + G<sub>1</sub>(s)G<sub>2</sub>(s))",
      "G<sub>1</sub>(s) + G<sub>2</sub>(s)"
     ],
     "answer": 3,
     "explanation": "Both blocks receive the same input R(s).<br>C(s) = G<sub>1</sub>(s)R(s) + G<sub>2</sub>(s)R(s) = [G<sub>1</sub>(s) + G<sub>2</sub>(s)]R(s).<br>Equivalent transfer function = G<sub>1</sub>(s) + G<sub>2</sub>(s). (For blocks in cascade it is the product<br>G<sub>1</sub>(s)G<sub>2</sub>(s).)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When a take-off point located after a block of gain G is shifted to a position before the block, the block to be added in the take-off branch is",
     "options": [
      "1/G",
      "1 + G",
      "G",
      "1/(1 + G)"
     ],
     "answer": 2,
     "explanation": "Originally the signal taken off is the block output, GX.<br>After shifting, the signal available at the take-off point is only X (the block input).<br>To keep the branch signal unchanged, a block of gain G is inserted in the take-off branch.<br>(Shifting a take-off point from before a block to after it requires 1/G.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the block diagram shown in the figure, the overall transfer function C(s)/R(s) is",
     "options": [
      "5/(s + 3)",
      "5/(s + 8)",
      "5/(s + 6)",
      "5/(s + 13)"
     ],
     "answer": 1,
     "explanation": "Step 1: reduce the inner loop. G = 1/(s + 1), H = 2: inner loop = [1/(s + 1)]/[1 + 2/(s + 1)] = 1/(s + 3).<br>Step 2: the forward path is now 5 × 1/(s + 3) = 5/(s + 3).<br>Step 3: close the outer unity feedback loop: C(s)/R(s) = [5/(s + 3)]/[1 + 5/(s + 3)] = 5/(s<br>+ 3 + 5) = 5/(s + 8).",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAA0QAAADwAQMAAAAaZDaTAAAABlBMVEX///8AAABVwtN+AAAEU0lEQVR42u2cT27kRBSHv9dtEiO10i0WQ5AiYnGCLFhEImL6KFnOMgcYaYxgAbscgSNwg3FQhIZbdFCEQLDoZOU0bhcLt/+17XLcSVtJ5r1Vy796/lxVz1X1qpyAmpqampqa2tO312bNwuayg96eynmQ942sXTjurU6zp9B6HyEpD+P586mTc98wPtKIUJKSOpOG9vINst9XnYa9tZ7TG2mxCelkzjBoLt8idyFdTjg5aS7fIndsvfffW11a5A6k4R8/2tqnRe4SNY6HZ/Owy13qtAvnFo8W+f6kJXvwobF8i9ytTgdwbfFokbuQjuHW4tEi20iHPr5buDQHS8rQJldjNRykIbQbDUshGBRGzCNA4tLaaF0GGKerwf0qaTQaMUnqZD4bEmfC1P6E9fLNpKH4BEbhiHDVT2FMnp0cSz7fjKt9WSPbbA/2CXHSu7jE2VS2Q0BWxepg0CInFgFICIgPkccie95x7iOBNfFqkZMyA4CBA3DGFF6nLeOOPi3MzkelGlSsRQYYCIAzABgx5+irlBSXenqv0PES1LW8Ta7EuA8gCUn+hfdAkr34hWxmFbshwLhR3k2UIPsdYYwxoRhjZpwCJlpF+XFTMyRmXj108t/P+okbHxAREUke+kJERFZvyV2S3zTKiTLNfjuIiLhGRDy8CfyWkq65LbyQt4X4NdMsaJtlW6izBPg9Jc0xhRLn9jXPefuSKE5uFwNcEzgJdAAMmHyX90pxOVqdiFrkpEwMEEcAP+PCt+kYcefgB3nrTPPxZ1qZWKpyjX0NYN4AS59rJgOT3OaLt78Uxohzkw9sN8lbU1wLV2WrXcM/YfBNPrAjfmlHpjQtDKPS2DCrmTUy+H7h8mleaidtmgUDv+RTWtEvnfW0YtgtB/grJ0Wl4JuAa/Grkx1rDjAnSkmm1OsfVoNbg9XLC+ub5WYk3yn34oG9kw+65TRxOrsDflgeBSwbgjXy562kWf0q7M6XM4tfVX616XovOt2Z2Vq9Ihv+m22UASwPQ7F4VGWXTyLZKH+aLu0LsXX5z40ztctLq0tF/ru3nY+F3xfJ27hOjt21Ro56qtOXPuydbUJyJ1aXinxhywE+uv29iWt1aZGfZp08+4TjOc+uTi1nJRsfpVRJUnwzxtlZTVAnP7T1fv3B6tIib7iDeiG6M/8SSd62zqjHZn0x6D77c/cuL4HGnpKUpCQlKekFkg6zNW70bL43arM7KRxUakQoSUlKUpKSlKSkrhb3RvoJAJltn/QWwP6NxaP203FvpKAv0nAbEfEu/+uWWQFyWNmHfijJtJaYP9a6XNa+utlJDt2vvK330whWn8Zsm7R/n8/xHoV0ZPt8ZgunrIvtk+SdD2C8F5J9AhjROVdJSlKSkpSkJF7M3vKuafhq9hnX6Uo09pSkJCUpSUlKUpKSlKQkJSlJSUpSkpKUpCQlPaLV7TlK/Ci3vvJa62TY9n/RVFNTU1NT+/jsf4awXo92Y1siAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Mason's gain formula for the overall transfer function T of a signal flow graph is",
     "options": [
      "T = Σ P<sub>k</sub>Δ<sub>k</sub>/Δ",
      "T = Σ P<sub>k</sub>/Δ",
      "T = Δ/Σ P<sub>k</sub>Δ<sub>k</sub>",
      "T = Σ P<sub>k</sub>Δ/Δ<sub>k</sub>"
     ],
     "answer": 0,
     "explanation": "T = (1/Δ) Σ P<sub>k</sub>Δ<sub>k</sub>, where P<sub>k</sub> is the gain of the k-th forward path.<br>Δ = 1 − (sum of all individual loop gains) + (sum of gain products of all pairs of non-touching loops) − (sum of gain products of three non-touching loops) + …<br>Δ<sub>k</sub> is the value of Δ for that part of the graph which does not touch the k-th forward path."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the signal flow graph shown in the figure, the number of pairs of non-touching loops is",
     "options": [
      "0",
      "3",
      "2",
      "1"
     ],
     "answer": 3,
     "explanation": "Number the nodes 1 to 6 from R(s) to C(s). The individual loops are:<br>L<sub>1</sub> = −G<sub>1</sub>H<sub>1</sub> (nodes 2 and 3), L<sub>2</sub> = −G<sub>3</sub>H<sub>2</sub> (nodes 4 and 5), L<sub>3</sub> = −G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>H<sub>3</sub> (nodes 2, 3, 4 and 5).<br>L<sub>1</sub> and L<sub>2</sub> have no common node, so they are non-touching.<br>L<sub>3</sub> shares nodes with both L<sub>1</sub> and L<sub>2</sub>, so it touches both.<br>Number of non-touching pairs = 1 (L<sub>1</sub> and L<sub>2</sub>).",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the signal flow graph shown in the figure, the transfer function C(s)/R(s) obtained by Mason's gain formula is",
     "options": [
      "G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>/(1 − G<sub>1</sub>H<sub>1</sub> − G<sub>3</sub>H<sub>2</sub> − G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>H<sub>3</sub>)",
      "G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>/(1 + G<sub>1</sub>H<sub>1</sub> + G<sub>3</sub>H<sub>2</sub> + G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>H<sub>3</sub>)",
      "G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>/(1 + G<sub>1</sub>H<sub>1</sub> + G<sub>3</sub>H<sub>2</sub> + G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>H<sub>3</sub> + G<sub>1</sub>G<sub>3</sub>H<sub>1</sub>H<sub>2</sub>)",
      "G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>/(1 + G<sub>1</sub>H<sub>1</sub> + G<sub>3</sub>H<sub>2</sub> + G<sub>1</sub>G<sub>3</sub>H<sub>1</sub>H<sub>2</sub>)"
     ],
     "answer": 2,
     "explanation": "Forward path: only one, P<sub>1</sub> = G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>.<br>Loops: L<sub>1</sub> = −G<sub>1</sub>H<sub>1</sub>, L<sub>2</sub> = −G<sub>3</sub>H<sub>2</sub>, L<sub>3</sub> = −G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>H<sub>3</sub>.<br>Non-touching pair: L<sub>1</sub>L<sub>2</sub> = G<sub>1</sub>G<sub>3</sub>H<sub>1</sub>H<sub>2</sub>.<br>Δ = 1 − (L<sub>1</sub> + L<sub>2</sub> + L<sub>3</sub>) + L<sub>1</sub>L<sub>2</sub> = 1 + G<sub>1</sub>H<sub>1</sub> + G<sub>3</sub>H<sub>2</sub> + G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>H<sub>3</sub> + G<sub>1</sub>G<sub>3</sub>H<sub>1</sub>H<sub>2</sub>.<br>All loops touch the forward path, so Δ<sub>1</sub> = 1.<br>C(s)/R(s) = P<sub>1</sub>Δ<sub>1</sub>/Δ = G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>/(1 + G<sub>1</sub>H<sub>1</sub> + G<sub>3</sub>H<sub>2</sub> + G<sub>1</sub>G<sub>2</sub>G<sub>3</sub>H<sub>3</sub> + G<sub>1</sub>G<sub>3</sub>H<sub>1</sub>H<sub>2</sub>).",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a signal flow graph, a node having only outgoing branches is called",
     "options": [
      "A sink node",
      "A source (input) node",
      "A mixed node",
      "A dummy node"
     ],
     "answer": 1,
     "explanation": "Source (input) node: only outgoing branches.<br>Sink (output) node: only incoming branches.<br>Mixed node: both incoming and outgoing branches."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a signal flow graph, two loops are said to be non-touching if they",
     "options": [
      "Have no node in common",
      "Have the same loop gain",
      "Have opposite signs of gain",
      "Lie on the same forward path"
     ],
     "answer": 0,
     "explanation": "Loops are non-touching when they do not share any node (and therefore no branch).<br>The products of the gains of such loops appear in the determinant Δ of Mason's gain formula."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The closed-loop transfer function of a system is 25/(s<sup>2</sup> + 6s + 25). The undamped natural frequency and the damping ratio are respectively",
     "options": [
      "25 rad/s and 0.6",
      "5 rad/s and 1.2",
      "5 rad/s and 0.3",
      "5 rad/s and 0.6"
     ],
     "answer": 3,
     "explanation": "Compare with the standard form ω<sub>n</sub><sup>2</sup>/(s<sup>2</sup> + 2ζω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>).<br>ω<sub>n</sub><sup>2</sup> = 25, so ω<sub>n</sub> = 5 rad/s.<br>2ζω<sub>n</sub> = 6, so ζ = 6/(2 × 5) = 0.6."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A unity feedback system has the open-loop transfer function G(s) = 16/(s(s + 4)). The damping ratio of the closed-loop system is",
     "options": [
      "0.25",
      "0.5",
      "1",
      "2"
     ],
     "answer": 1,
     "explanation": "Characteristic equation: 1 + G(s) = 0, i.e. s<sup>2</sup> + 4s + 16 = 0.<br>Comparing with s<sup>2</sup> + 2ζω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup> = 0: ω<sub>n</sub><sup>2</sup> = 16, so ω<sub>n</sub> = 4 rad/s.<br>2ζω<sub>n</sub> = 4, so ζ = 4/(2 × 4) = 0.5."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A second-order system has an undamped natural frequency of 10 rad/s and a damping ratio of 0.6. Its damped frequency of oscillation is",
     "options": [
      "6 rad/s",
      "10 rad/s",
      "8 rad/s",
      "3.6 rad/s"
     ],
     "answer": 2,
     "explanation": "ω<sub>d</sub> = ω<sub>n</sub>√(1 − ζ<sup>2</sup>) = 10 × √(1 − 0.36) = 10 × √0.64 = 10 × 0.8 = 8 rad/s."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The percentage peak overshoot of a second-order system with a damping ratio of 0.5, for a unit step input, is approximately",
     "options": [
      "16.3%",
      "4.3%",
      "25.4%",
      "50%"
     ],
     "answer": 0,
     "explanation": "M<sub>p</sub> = e<sup>−πζ/√(1 − ζ²)</sup> × 100%.<br>πζ/√(1 − ζ<sup>2</sup>) = (3.1416 × 0.5)/√0.75 = 1.5708/0.866 = 1.814.<br>M<sub>p</sub> = e<sup>−1.814</sup> × 100 = 0.163 × 100 = 16.3%.<br>(The overshoot depends only on ζ: 4.3% corresponds to ζ = 0.707 and 25.4% to ζ = 0.4.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A second-order system has ζ = 0.5 and ω<sub>n</sub> = 4 rad/s. Its settling time for the 2% tolerance band is",
     "options": [
      "0.5 s",
      "1 s",
      "1.5 s",
      "2 s"
     ],
     "answer": 3,
     "explanation": "For the 2% criterion, t<sub>s</sub> = 4T = 4/(ζω<sub>n</sub>). t<sub>s</sub> = 4/(0.5 × 4) = 4/2 = 2 s.<br>(For the 5% criterion, t<sub>s</sub> = 3/(ζω<sub>n</sub>) = 1.5 s.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A second-order system has ω<sub>n</sub> = 5 rad/s and ζ = 0.6. The peak time of its unit step response is",
     "options": [
      "0.628 s",
      "0.785 s",
      "1.047 s",
      "1.57 s"
     ],
     "answer": 1,
     "explanation": "ω<sub>d</sub> = ω<sub>n</sub>√(1 − ζ<sup>2</sup>) = 5 × √(1 − 0.36) = 5 × 0.8 = 4 rad/s.<br>Peak time t<sub>p</sub> = π/ω<sub>d</sub> = 3.1416/4 = 0.785 s."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the closed-loop poles of a second-order system lie on the imaginary axis (non-repeated), the unit step response will be",
     "options": [
      "Exponentially decaying",
      "Critically damped",
      "Sustained oscillations of constant amplitude",
      "Oscillations of increasing amplitude"
     ],
     "answer": 2,
     "explanation": "Poles on the imaginary axis at s = ±jω<sub>n</sub> correspond to ζ = 0 (undamped system). c(t) = 1 − cos ω<sub>n</sub>t, which oscillates for ever with constant amplitude at the frequency ω<sub>n</sub>.<br>The system is marginally stable."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The unit step response of a second-order system is shown in the figure. The peak value of the response is 1.25 and the final value is 1.0. The damping ratio of the system is approximately",
     "options": [
      "0.4",
      "0.25",
      "0.6",
      "0.707"
     ],
     "answer": 0,
     "explanation": "Peak overshoot M<sub>p</sub> = (peak value − final value)/final value = (1.25 − 1.0)/1.0 = 0.25.<br>M<sub>p</sub> = e<sup>−πζ/√(1 − ζ²)</sup>, which gives ζ = −ln M<sub>p</sub>/√(π<sup>2</sup> + (ln M<sub>p</sub>)<sup>2</sup>). ln 0.25 = −1.386.<br>ζ = 1.386/√(9.870 + 1.922) = 1.386/√11.792 = 1.386/3.434 = 0.404 ≈ 0.4.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAjUAAAGFAQMAAAA/+ZAzAAAABlBMVEX///8AAABVwtN+AAAEmUlEQVR42u2cvY7bRhDH/0sJWhUHUqUCCKEap1apwjgyTaoUKVMe4BfwG4gHJYALP8TBTyIGhpHWdZo9wMi5SEEEV/AAipviJGpFfYXcgc1MdhqdpNMP8707S4mAEydOnDj5P0g8svu89/wg4pxEnR76JPpoz7Pj9LcPawqzgg/BkoIz/nHQo/BProCEgDNVKEniZS3sOSTAsW+bP5t8/lOS5DMGIMlnrG051cdFSdJ/kj6RPn/RNFaMiPJw2rG6GBJxYiJOn8jAoht+roSozwuquAsajte59SIh4fTJ9Im7lYczt09wHMdxHMdxHMdxHMf5r3NmUi0oOPH6Zwp9RAyVEnB0UnCNe36NIC3C2zy8zaNlFvW0llmb88NfzRFjiEnLkeBGJHtzweJBJ204q32OKBCqFv4Rq9qLn/Bp3IaT7FtxdYd1i8Fu9pAv9+amEEDUGCOKh7zc47wEEKwa10X/m+F+Or4E8Di1nwczACKzrguRAdBvrTmeAoDfrDn9FQB8tPZPAACQK1t9njnF1JbzfKS0HtlyNl3jjS1n04Y+2Po521WZlT4bzufEjrM9KStiO463aYXl1NKuTQLqsR2n6oS/2MVLbv+4ttOn4ny041T1kCdWnOrEtkngj3CqcDcJvHfmRLtJ4L2TZdos8Ec4uwsr76zyR9Uao/1+rEHgDzlip09xQ6NPObLgeLv1Rr8h2q++t4iXrG2EKPTJkvYc8wLWY9yIc2W2LG0GbNaIM8KL4+/qYSPOTzASzjff/qER5+7k1ab7g1cirbUuTvo5qe8SNmtqbRMk9AoAero+N1yYm2qbIOPi8ULn5zlz88l6XG/dQgghRAJAaq31ASdIizAtomUeLPNomS1ktpDZIhiUgSqD+yJMizDVwFO0zKNlVmWZgQKukO7mndd7GoSGH2TNvwut9WnO/sAkjafmRy7Hq+bosdFl04sc71g7BID1YLfLf4ovcSZ3J//h+6TaNVwsksXkuuo/9dkwyLZOVo36WK/mqW3q6cLuHEDfqufO+L5ZX5UHU0IJQOrc9lzib6ER5pecfJmjp9AKadP1wj9C0jr7l98fOz9Qt1kvRkTnP2XHzqMmTM9F5zzsOqgLxTNegqld3opnHkqm11O42uUztWvC1K45ePYNxTNeQrnry+c4bZfBruezZBovrnaVRJwRU/9MmNo1d9//OdvHFE//CKZ2YUXD8ZjmswTPuEv3PcazHJ+pXRMX97OcOdM+plzcz3EEU/+0npY7ns89In36TPNZMrXLZ2pXQcSZMvXPnOm8rHjGSzC1q/20vM/xmJ7/SPCMO1e7fKZ2TZjaNWfaN1S37BKKZ/5YTIOdzh/ZMT9Lpuckfsf0mXRMn3nH6iIj0oeII6j8rGg4HpU+K5p4yY7VO5U+IwrONfAtBeeFxWGLb3BuLO6rZv6CJMWsdXkFmfm7G9G+TH0zXoP25SUS876OkW4pGV4bHJtqHxpHvPeivZ9/J6qv2Ih7ewnyY7+TaiGfd3++stHHUOQPC84aTpwwkiHRujwi4nwHgOL20U+P7r5YjvP1OQPXYpw4ceLEyReWfwDpmUTl4XzTqwAAAABJRU5ErkJggg=="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The time constant of the first-order system G(s) = 5/(s + 2) is",
     "options": [
      "2 s",
      "5 s",
      "0.2 s",
      "0.5 s"
     ],
     "answer": 3,
     "explanation": "Write the transfer function in the standard form K/(1 + sT): G(s) = 5/(2(1 + 0.5s)) = 2.5/(1 + 0.5s).<br>Time constant T = 0.5 s. (The pole is at s = −2 and T = 1/2.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The type number of the system with open-loop transfer function G(s)H(s) = K(s + 1)/(s<sup>2</sup>(s + 2)(s + 5)) is",
     "options": [
      "0",
      "1",
      "2",
      "4"
     ],
     "answer": 2,
     "explanation": "The type number is the number of open-loop poles at the origin.<br>The factor s<sup>2</sup> in the denominator gives two poles at s = 0.<br>Hence the system is of type 2. (Its order is 4.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A unity feedback system has G(s) = 20/((s + 1)(s + 4)). The steady-state error for a unit step input is",
     "options": [
      "0.05",
      "0.167",
      "0.2",
      "0"
     ],
     "answer": 1,
     "explanation": "Position error constant K<sub>p</sub> = lim (s→0) G(s) = 20/(1 × 4) = 5.<br>For a unit step input, e<sub>ss</sub> = 1/(1 + K<sub>p</sub>) = 1/(1 + 5) = 1/6 = 0.167."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A unity feedback system has G(s) = 50/(s(s + 5)). The steady-state error for a unit ramp input is",
     "options": [
      "0.1",
      "0.02",
      "10",
      "0"
     ],
     "answer": 0,
     "explanation": "Velocity error constant K<sub>v</sub> = lim (s→0) sG(s) = lim 50/(s + 5) = 50/5 = 10.<br>For a unit ramp input, e<sub>ss</sub> = 1/K<sub>v</sub> = 1/10 = 0.1."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Assertion (A) : A type-1 unity feedback system has zero steady-state error for a unit step input.<br>Reason (R) : The pole at the origin makes the position error constant K<sub>p</sub> infinite.",
     "options": [
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"
     ],
     "answer": 0,
     "explanation": "For a type-1 system G(s) has a factor 1/s, so K<sub>p</sub> = lim (s→0) G(s) = ∞. e<sub>ss</sub> for a unit step = 1/(1 + K<sub>p</sub>) = 1/(1 + ∞) = 0.<br>Both statements are true and (R) is the reason for (A)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A unity feedback system has G(s) = 10(s + 2)/(s<sup>2</sup>(s + 5)). The steady-state error for the input r(t) = t<sup>2</sup>/2 is",
     "options": [
      "4",
      "0.5",
      "0",
      "0.25"
     ],
     "answer": 3,
     "explanation": "The input is a unit parabolic input, so the acceleration error constant is required.<br>K<sub>a</sub> = lim (s→0) s<sup>2</sup>G(s) = lim 10(s + 2)/(s + 5) = (10 × 2)/5 = 4. e<sub>ss</sub> = 1/K<sub>a</sub> = 1/4 = 0.25."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The delay time of a step response is the time taken by the response to reach, for the first time,",
     "options": [
      "10% of the final value",
      "90% of the final value",
      "50% of the final value",
      "63.2% of the final value"
     ],
     "answer": 2,
     "explanation": "Delay time t<sub>d</sub> is the time required for the response to reach 50% of its final value for the first time. (63.2% of the final value is reached in one time constant of a first-order system.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a good compromise between relative stability and speed of response, the damping ratio of a control system is normally chosen in the range",
     "options": [
      "0 to 0.2",
      "0.4 to 0.7",
      "1 to 2",
      "2 to 5"
     ],
     "answer": 1,
     "explanation": "A small ζ (below 0.4) gives a large overshoot and a long oscillatory settling.<br>A large ζ (above 0.7) makes the response sluggish, with a long rise time.<br>Hence ζ is normally kept between 0.4 and 0.7 (overshoot between about 25% and 5%)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A linear time-invariant system is stable if all the poles of its closed-loop transfer function lie",
     "options": [
      "On the imaginary axis",
      "In the right half of the s-plane",
      "At the origin",
      "In the left half of the s-plane"
     ],
     "answer": 3,
     "explanation": "Each pole at s = −a contributes a term e<sup>−at</sup> to the response.<br>If every pole has a negative real part, all such terms decay to zero and the output is bounded for a bounded input (BIBO stable).<br>A pole in the right half gives a growing term; simple poles on the imaginary axis give marginal stability."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A necessary (but not sufficient) condition for the stability of a system is that",
     "options": [
      "All the coefficients of the characteristic equation have the same sign and none is missing",
      "The characteristic equation is of even order",
      "The coefficient of the highest power of s is unity",
      "The constant term of the characteristic equation is zero"
     ],
     "answer": 0,
     "explanation": "If any coefficient is zero or negative while the others are positive, at least one root lies in the right half-plane or on the imaginary axis.<br>The condition is only necessary: for third and higher order equations the Routh array must still be checked."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of roots of the characteristic equation s<sup>3</sup> + 2s<sup>2</sup> + 3s + 10 = 0 lying in the right half of the s-plane is",
     "options": [
      "0",
      "1",
      "2",
      "3"
     ],
     "answer": 2,
     "explanation": "Routh array:<br><table class=\"routh\"><tr><td>s<sup>3</sup></td><td>1</td><td>3</td></tr><tr><td>s<sup>2</sup></td><td>2</td><td>10</td></tr><tr><td>s<sup>1</sup></td><td>(2 × 3 − 1 × 10)/2 = −2</td><td></td></tr><tr><td>s<sup>0</sup></td><td>10</td><td></td></tr></table>First column: 1, 2, −2, 10. There are two sign changes (2 → −2 and −2 → 10).<br>Hence two roots lie in the right half of the s-plane and the system is unstable."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The characteristic equation of a system is s<sup>3</sup> + 6s<sup>2</sup> + 8s + K = 0. The range of K for which the system is stable is",
     "options": [
      "K &gt; 48",
      "0 &lt; K &lt; 48",
      "0 &lt; K &lt; 14",
      "K &lt; 0"
     ],
     "answer": 1,
     "explanation": "Routh array:<br><table class=\"routh\"><tr><td>s<sup>3</sup></td><td>1</td><td>8</td></tr><tr><td>s<sup>2</sup></td><td>6</td><td>K</td></tr><tr><td>s<sup>1</sup></td><td>(6 × 8 − K)/6 = (48 − K)/6</td><td></td></tr><tr><td>s<sup>0</sup></td><td>K</td><td></td></tr></table>For stability all the elements of the first column must be positive. (48 − K)/6 &gt; 0 gives K &lt; 48, and K &gt; 0.<br>Hence 0 &lt; K &lt; 48."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A unity feedback system has G(s) = K/(s(s + 1)(s + 2)). The value of K at which the system produces sustained oscillations is",
     "options": [
      "2",
      "3",
      "4",
      "6"
     ],
     "answer": 3,
     "explanation": "Characteristic equation: s(s + 1)(s + 2) + K = 0, i.e. s<sup>3</sup> + 3s<sup>2</sup> + 2s + K = 0.<br>Routh array:<br><table class=\"routh\"><tr><td>s<sup>3</sup></td><td>1</td><td>2</td></tr><tr><td>s<sup>2</sup></td><td>3</td><td>K</td></tr><tr><td>s<sup>1</sup></td><td>(6 − K)/3</td><td></td></tr><tr><td>s<sup>0</sup></td><td>K</td><td></td></tr></table>Sustained oscillations occur when the s<sup>1</sup> row becomes zero: 6 − K = 0.<br>K = 6 (the marginal value of gain)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the system G(s) = K/(s(s + 1)(s + 2)) with unity feedback, the frequency of sustained oscillations at the marginal value of K is",
     "options": [
      "1.414 rad/s",
      "2 rad/s",
      "1 rad/s",
      "2.45 rad/s"
     ],
     "answer": 0,
     "explanation": "At the marginal gain K = 6, the s<sup>1</sup> row of the Routh array is zero.<br>The auxiliary equation is formed from the s<sup>2</sup> row: 3s<sup>2</sup> + K = 3s<sup>2</sup> + 6 = 0. s<sup>2</sup> = −2, so s = ±j√2 = ±j1.414.<br>Frequency of sustained oscillations = 1.414 rad/s."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The occurrence of a complete row of zeros in the Routh array indicates",
     "options": [
      "That all the roots lie in the left half of the s-plane",
      "That there is a single root at the origin only",
      "The presence of roots located symmetrically about the origin of the s-plane",
      "That the system is absolutely stable"
     ],
     "answer": 2,
     "explanation": "A row of zeros means the characteristic polynomial has an even polynomial (the auxiliary polynomial) as a factor.<br>Its roots are symmetrical about the origin: a pair of real roots ±σ, a pair of imaginary roots ±jω, or a quadruple ±σ ± jω.<br>The array is continued by replacing the zero row with the coefficients of the derivative of the auxiliary polynomial."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the Routh array, the number of sign changes in the first column is equal to the number of roots",
     "options": [
      "On the imaginary axis",
      "In the right half of the s-plane",
      "In the left half of the s-plane",
      "At the origin"
     ],
     "answer": 1,
     "explanation": "Routh-Hurwitz criterion: the system is stable if all the elements of the first column have the same sign.<br>The number of sign changes in the first column equals the number of roots with positive real parts."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The system with the characteristic equation s<sup>4</sup> + 2s<sup>3</sup> + 3s<sup>2</sup> + 4s + 5 = 0 is",
     "options": [
      "Stable",
      "Marginally stable",
      "Unstable with one root in the right half of the s-plane",
      "Unstable with two roots in the right half of the s-plane"
     ],
     "answer": 3,
     "explanation": "Routh array:<br><table class=\"routh\"><tr><td>s<sup>4</sup></td><td>1</td><td>3</td><td>5</td></tr><tr><td>s<sup>3</sup></td><td>2</td><td>4</td><td></td></tr><tr><td>s<sup>2</sup></td><td>(2 × 3 − 1 × 4)/2 = 1</td><td>(2 × 5 − 1 × 0)/2 = 5</td><td></td></tr><tr><td>s<sup>1</sup></td><td>(1 × 4 − 2 × 5)/1 = −6</td><td></td><td></td></tr><tr><td>s<sup>0</sup></td><td>5</td><td></td><td></td></tr></table>First column: 1, 2, 1, −6, 5. There are two sign changes (1 → −6 and −6 → 5).<br>The system is unstable with two roots in the right half of the s-plane."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The closed-loop poles of a system are located in the s-plane as shown in the figure. The system is",
     "options": [
      "Absolutely stable",
      "Unstable",
      "Marginally stable",
      "Conditionally stable"
     ],
     "answer": 2,
     "explanation": "The poles are at s = −3 and s = ±j2.<br>The pole at s = −3 gives a decaying term e<sup>−3t</sup>.<br>The non-repeated pair on the imaginary axis gives a sustained oscillation of frequency 2 rad/s that neither decays nor grows.<br>No pole lies in the right half-plane, so the system is marginally (limitedly) stable.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAfgAAAFvAQMAAACchUvHAAAABlBMVEX///8AAABVwtN+AAACtklEQVR42u3cMWsbMRgG4PdOxjZtqY9MmWKPHi9k6WDCUTJ47E/w3yiU5iiBduxPKXRohw4autfdOp5NhoxnMORS7LsOnoplkPUGjMP7jcIP0ukkWSB9BygUCoXiqcfEURYfTesTZ+k+7S/O860y463T2/K0nFL9N5kS7c8QWeb5W0Cbff9dwn8AUHD114NwHwGIK6L+CE1G9t/Fl3AfI0dn8OjzN95j+JDz7zXX0tRYztPrh7y8vHyQT/GK8mNcUQ0dpRVV/zyqAJh+HugXcQkAi0lg+zvfLNBGMgmsfzW2AFCG9l/UAGh3EFp/0wDAKnz8vQfwtnBsoXw7AEDbwIbunza/jEL/hE0DoG1M8P6jyl37dW/f/ZFR871/XgAw/SKw/n6TUPPvEp8AYDYIHf/46Xwtvn6J+RI4uef2Xyfk+vuX9Ev9f8nLy8vLy8vLy8vLy8vLy8vLy8vLy8vLH58f7Lgp5+vfYEj5LjLqiUY7zmh97+/MI88zXuv2i7iA/4HWtq9urJ9/6S42vzzvLzW583dR7evLzbW4XuiZ+LrFjV9Djv/1Izz/dv3xb9/6PztLOx9zv/p3tLO3457bli/d46/nuCXpjKnbnzWJ74VUpx9tDqqD148Kllo/dq1/KbnS6v7gU/Om4vzzMeefDTh/ap2+472eJ06/Hh72/a0OPX4qT3uXuvz1bOrp7yf7rDT+688d+fzLw/Z/i31/Lzhv/nD+IdH6Ky8vLy8vLy8vLy8vLy8vLy8vv2/+dELmTw/J719k1INepiWY/OlZxOVP975aAOH509WVBYj8adMAQHj+dE3mTzc1gGsif/rd5sjahvoaAEyUg8g/R3j+dIycyp9ufc+o+d67KKj86V7Nzf+zpkvlT49ww+ZP33L50wm4/OkSyp+Wl5eXx/F9/1ChUCj+j39nSY9gqAk2CQAAAABJRU5ErkJggg=="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The branches of the root locus",
     "options": [
      "Start at the open-loop poles and terminate at the open-loop zeros",
      "Start at the open-loop zeros and terminate at the open-loop poles",
      "Start and terminate at the open-loop poles",
      "Start at the origin and terminate at infinity"
     ],
     "answer": 0,
     "explanation": "Characteristic equation: 1 + K N(s)/D(s) = 0, i.e. D(s) + K N(s) = 0.<br>At K = 0 the roots are the roots of D(s) = 0, the open-loop poles.<br>As K → ∞ the roots approach the roots of N(s) = 0, the open-loop zeros (finite zeros or zeros at infinity)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the open-loop transfer function G(s)H(s) = K(s + 25)/(s<sup>2</sup>(s + 10)(s + 100)), the number of root locus branches that terminate at infinity is",
     "options": [
      "1",
      "2",
      "3",
      "4"
     ],
     "answer": 2,
     "explanation": "Number of open-loop poles P = 4 (two at s = 0, one at −10 and one at −100).<br>Number of finite open-loop zeros Z = 1 (at s = −25).<br>Number of branches going to infinity = P − Z = 4 − 1 = 3."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a system with three more open-loop poles than zeros, the angles made by the asymptotes of the root locus with the real axis are",
     "options": [
      "90° and 270°",
      "45°, 135° and 225°",
      "0°, 120° and 240°",
      "60°, 180° and 300°"
     ],
     "answer": 3,
     "explanation": "Angle of asymptotes = (2q + 1) × 180°/(P − Z), with q = 0, 1, 2, …<br>With P − Z = 3: θ = 180°/3, 540°/3 and 900°/3.<br>θ = 60°, 180° and 300°."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For G(s)H(s) = K/(s(s + 2)(s + 4)), the centroid of the root locus asymptotes is at",
     "options": [
      "s = −3",
      "s = −2",
      "s = −6",
      "s = −1.33"
     ],
     "answer": 1,
     "explanation": "Centroid σ = (sum of poles − sum of zeros)/(P − Z).<br>Poles: 0, −2 and −4. There are no finite zeros.<br>σ = (0 − 2 − 4 − 0)/(3 − 0) = −6/3 = −2."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A point on the real axis lies on the root locus if the total number of open-loop poles and zeros on the real axis to the right of that point is",
     "options": [
      "Odd",
      "Even",
      "Zero",
      "Equal to the number of asymptotes"
     ],
     "answer": 0,
     "explanation": "Each real pole or zero to the right of the point contributes an angle of 180°; those to the left contribute 0°, and complex pairs cancel.<br>The angle condition ∠G(s)H(s) = ±(2q + 1)180° is satisfied only when this number is odd."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The breakaway point of the root locus of G(s)H(s) = K/(s(s + 4)) is at",
     "options": [
      "s = −1",
      "s = −4",
      "s = 0",
      "s = −2"
     ],
     "answer": 3,
     "explanation": "Characteristic equation: s<sup>2</sup> + 4s + K = 0, so K = −(s<sup>2</sup> + 4s).<br>At the breakaway point dK/ds = 0: −(2s + 4) = 0. s = −2. (It lies on the real-axis locus between the poles at 0 and −4, midway between them.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The open-loop poles of a system with no finite zeros are located as shown in the figure. The parts of the real axis that belong to the root locus are",
     "options": [
      "Between −2 and −4 only",
      "Between 0 and −2, and to the left of −4",
      "The entire negative real axis",
      "To the right of the origin"
     ],
     "answer": 1,
     "explanation": "Rule: a point on the real axis is on the root locus if the number of poles and zeros to its right is odd.<br>Between 0 and −2: one pole (at 0) to the right, which is odd, so this segment is on the locus.<br>Between −2 and −4: two poles to the right, which is even, so it is not on the locus.<br>To the left of −4: three poles to the right, which is odd, so this segment is on the locus.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAigAAAEpAQMAAACDd0v+AAAABlBMVEX///8AAABVwtN+AAACfElEQVR42u3aPW7UQBQH8Oe1WTuRFVsohZFQ1txgSwpELE7AEfYYKVJMieASHIBDTJFIKVLsDRilokE4EoUTmThFshuv39Pg3RmEEP9X7T7Fv7z58KwlPyIEAoFAIP5KFP0vE8zHQ6T0utBPX4MdlZ9FQUvX2Z0Qzb85r1FOtPCy0qG78oqIIi+7rnZXFHW5s1IRBa2PEX1237udLk5rH4qPk6EkdyXgN8SuS+0cYVfXXs4X8n/uQoECBQoUKFCgQIECBQoUKFCgQIECBQoUKFCgQIECBQqUP6tMNnomiIgooukwlfRbIgTlGUVqkNqnvaFySPv2EamE2Ov1nI8gt44w1LNhKlZvh6ksfWOt5a5kSlsxpVErJVRiMfUpG5FpWMWXq9f2oRGVE3YJXbM3/cH31cVhK87uOVc+MqV7bjaaaZhyxVsMznjVSq8/mocuiZlx2rc3iY87YColZ5qljvlqHve6LKR5KUt2SVXx1BO8lGoRmmNujND/sqrlThxmc8I2R23bL4200kFzxm69+gNLfV3fjRe02Tr1eMkVO18MgyP9pdetxJXIXLMjSTM4UfPHT7/EaclUPFzXjLLhXx2lR9Y9FPMT84DiYeplerDtaR7xVJJGhI4eKLtEXBPfqSOPydv1xxe32kMth5WPvbuopHkRqmulxwLTa/ubjLn5PknKe+t/TsbVMrXX347sDjTb1iJGYlXyLZdrueBKxgeUtZ1N+aGl7LsxP+gppYV1RNXIxwLrGgW/P2VHRNDxdZ1LI8ptO7UTngLEZSuXW544nVDLdE4elNAQftWgQIECBQoUKFCgQIECBQoUKFCgQIEC5V9XEAgE4n+IeyVacounGecZAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "At every point on the root locus, the magnitude of the open-loop transfer function G(s)H(s) is equal to",
     "options": [
      "Zero",
      "Infinity",
      "Unity",
      "The gain K"
     ],
     "answer": 2,
     "explanation": "Characteristic equation: 1 + G(s)H(s) = 0, so G(s)H(s) = −1 = 1∠±(2q + 1)180°.<br>Magnitude criterion: |G(s)H(s)| = 1.<br>Angle criterion: ∠G(s)H(s) = ±(2q + 1)180°."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a Bode magnitude plot, the slope contributed by a simple pole factor 1/(1 + jωT) at frequencies above its corner frequency is",
     "options": [
      "+20 dB/decade",
      "−40 dB/decade",
      "−6 dB/decade",
      "−20 dB/decade"
     ],
     "answer": 3,
     "explanation": "Magnitude in dB = −20 log√(1 + ω<sup>2</sup>T<sup>2</sup>).<br>For ωT &gt;&gt; 1 this becomes −20 log(ωT), a straight line falling by 20 dB for every tenfold increase in ω.<br>Slope = −20 dB/decade (equal to −6 dB/octave)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The asymptotic Bode magnitude plot of a minimum-phase system is shown in the figure. The transfer function of the system is",
     "options": [
      "10/(s(1 + 0.1s))",
      "10/(1 + 0.1s)",
      "100/(s(1 + 0.1s))",
      "10/(s(1 + 10s))"
     ],
     "answer": 0,
     "explanation": "The initial slope is −20 dB/decade, so there is one pole at the origin: a factor K/s.<br>The slope changes from −20 to −40 dB/decade at ω = 10 rad/s, so there is a simple pole with corner frequency 10 rad/s: a factor 1/(1 + s/10) = 1/(1 + 0.1s).<br>For the factor K/s, the magnitude at ω = 1 rad/s is 20 log K. From the plot it is 20 dB, so<br>K = 10.<br>G(s) = 10/(s(1 + 0.1s)).",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The corner frequency of the factor 1/(1 + 0.5s) is",
     "options": [
      "0.5 rad/s",
      "2 rad/s",
      "5 rad/s",
      "0.2 rad/s"
     ],
     "answer": 1,
     "explanation": "For the factor 1/(1 + sT), corner frequency ω<sub>c</sub> = 1/T.<br>ω<sub>c</sub> = 1/0.5 = 2 rad/s."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "At the corner frequency, the actual magnitude and phase of the factor 1/(1 + jωT) are",
     "options": [
      "0 dB and −45°",
      "−3 dB and −90°",
      "−3 dB and −45°",
      "−6 dB and −45°"
     ],
     "answer": 2,
     "explanation": "At ω = 1/T: 1/(1 + j1) = (1/√2)∠−45°.<br>Magnitude = 20 log(1/√2) = −3 dB (the asymptotic plot shows 0 dB, so the error is 3 dB).<br>Phase = −tan<sup>−1</sup>(1) = −45°."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The gain margin of a system is defined as the",
     "options": [
      "Reciprocal of the magnitude of G(jω)H(jω) at the phase crossover frequency",
      "Magnitude of G(jω)H(jω) at the gain crossover frequency",
      "Phase of G(jω)H(jω) at the gain crossover frequency",
      "Reciprocal of the phase crossover frequency"
     ],
     "answer": 0,
     "explanation": "The phase crossover frequency ω<sub>pc</sub> is the frequency at which the phase of G(jω)H(jω) is<br>−180°.<br>Gain margin = 1/|G(jω<sub>pc</sub>)H(jω<sub>pc</sub>)|.<br>In decibels, GM = −20 log|G(jω<sub>pc</sub>)H(jω<sub>pc</sub>)|. It is the factor by which the gain can be raised before the system becomes unstable."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The phase angle of G(jω)H(jω) at the gain crossover frequency is −150°. The phase margin of the system is",
     "options": [
      "150°",
      "−30°",
      "60°",
      "30°"
     ],
     "answer": 3,
     "explanation": "Phase margin = 180° + ∠G(jω)H(jω) at the gain crossover frequency.<br>PM = 180° + (−150°) = 30°."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The magnitude of G(jω)H(jω) at the phase crossover frequency is 0.25. The gain margin is approximately",
     "options": [
      "−12 dB",
      "12 dB",
      "6 dB",
      "4 dB"
     ],
     "answer": 1,
     "explanation": "Gain margin = 1/0.25 = 4.<br>In decibels, GM = 20 log 4 = 20 × 0.602 = 12.04 dB ≈ 12 dB."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The gain margin of the unity feedback system G(s) = 1/(s(s + 1)(s + 2)) is approximately",
     "options": [
      "6 dB",
      "9.5 dB",
      "15.6 dB",
      "Infinite"
     ],
     "answer": 2,
     "explanation": "Phase: ∠G(jω) = −90° − tan<sup>−1</sup>ω − tan<sup>−1</sup>(ω/2).<br>At the phase crossover frequency, tan<sup>−1</sup>ω + tan<sup>−1</sup>(ω/2) = 90°, which requires ω × (ω/2) = 1, so ω<sub>pc</sub> = √2 rad/s.<br>|G(j√2)| = 1/(√2 × √(1 + 2) × √(4 + 2)) = 1/(√2 × √3 × √6) = 1/√36 = 1/6.<br>Gain margin = 6 = 20 log 6 = 15.56 dB ≈ 15.6 dB.<br>(Check: by Routh's criterion the system s<sup>3</sup> + 3s<sup>2</sup> + 2s + K = 0 is stable up to K = 6.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For a minimum-phase closed-loop system to be stable,",
     "options": [
      "Both the gain margin and the phase margin must be positive",
      "The gain margin must be positive and the phase margin negative",
      "Both the gain margin and the phase margin must be negative",
      "The gain margin must be zero"
     ],
     "answer": 0,
     "explanation": "A positive gain margin (in dB) means |GH| &lt; 1 at the phase crossover frequency.<br>A positive phase margin means the phase lag is less than 180° at the gain crossover frequency.<br>Both must hold for a stable minimum-phase system."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The gain margin of the system G(s)H(s) = K/(s(s + 2)), with K &gt; 0, is",
     "options": [
      "Zero",
      "2",
      "K",
      "Infinite"
     ],
     "answer": 3,
     "explanation": "Phase: ∠G(jω)H(jω) = −90° − tan<sup>−1</sup>(ω/2).<br>The phase approaches −180° only as ω → ∞, where the magnitude is zero.<br>Gain margin = 1/0 = ∞. A second-order system of this form is stable for all positive K."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An open-loop transfer function has two poles in the right half of the s-plane. Its Nyquist plot encircles the point (−1 + j0) twice in the counter-clockwise direction. The number of closed-loop poles in the right half of the s-plane is",
     "options": [
      "4",
      "0",
      "2",
      "1"
     ],
     "answer": 1,
     "explanation": "Nyquist stability criterion: N = P − Z, where N is the number of counter-clockwise encirclements of (−1 + j0), P is the number of open-loop poles in the right half-plane and<br>Z is the number of closed-loop poles in the right half-plane.<br>Z = P − N = 2 − 2 = 0.<br>There are no closed-loop poles in the right half-plane, so the closed-loop system is stable."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The polar plot of an open-loop transfer function is shown in the figure. The transfer function is of the form",
     "options": [
      "K/(s(1 + sT))",
      "K/(1 + sT)",
      "K/((1 + sT<sub>1</sub>)(1 + sT<sub>2</sub>))",
      "K/s<sup>2</sup>"
     ],
     "answer": 2,
     "explanation": "At ω = 0 the plot starts at a finite point K on the positive real axis (phase 0°), so there is no pole at the origin: the system is of type 0.<br>As ω → ∞ the plot reaches the origin along the negative real axis, i.e. with a phase of<br>−180°. Each simple pole contributes −90°, so there are two poles.<br>Hence G(s) = K/((1 + sT<sub>1</sub>)(1 + sT<sub>2</sub>)).<br>(K/(1 + sT) would end at −90°; K/(s(1 + sT)) would start at infinity with a phase of<br>−90°.)",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The polar plot of G(jω) = 1/(1 + jωT), as ω varies from 0 to ∞, is a",
     "options": [
      "Semicircle in the fourth quadrant",
      "Straight line parallel to the imaginary axis",
      "Complete circle with centre at the origin",
      "Parabola in the first quadrant"
     ],
     "answer": 0,
     "explanation": "At ω = 0, G = 1∠0°; at ω = 1/T, G = 0.707∠−45°; as ω → ∞, G → 0∠−90°.<br>The locus is a semicircle of diameter 1, with centre at (0.5, 0), lying in the fourth quadrant."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The polar plot of G(jω) = 1/(jω) lies along the",
     "options": [
      "Positive real axis",
      "Negative real axis",
      "Positive imaginary axis",
      "Negative imaginary axis"
     ],
     "answer": 3,
     "explanation": "G(jω) = 1/(jω) = −j/ω = (1/ω)∠−90°.<br>The phase is −90° at all frequencies and the magnitude falls from ∞ to 0 as ω increases.<br>The plot is the negative imaginary axis."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A second-order system has ω<sub>n</sub> = 10 rad/s and ζ = 0.5. Its resonant frequency is",
     "options": [
      "10 rad/s",
      "7.07 rad/s",
      "8.66 rad/s",
      "5 rad/s"
     ],
     "answer": 1,
     "explanation": "Resonant frequency ω<sub>r</sub> = ω<sub>n</sub>√(1 − 2ζ<sup>2</sup>).<br>ω<sub>r</sub> = 10 × √(1 − 2 × 0.25) = 10 × √0.5 = 7.07 rad/s. (8.66 rad/s is the damped frequency ω<sub>d</sub> = ω<sub>n</sub>√(1 − ζ<sup>2</sup>).)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The bandwidth of a control system is the frequency at which the closed-loop magnitude falls, from its zero-frequency value, to",
     "options": [
      "0 dB",
      "−6 dB",
      "−3 dB",
      "−20 dB"
     ],
     "answer": 2,
     "explanation": "Bandwidth is the range of frequencies from zero up to the frequency at which the closed-loop magnitude is 3 dB below (0.707 times) its zero-frequency value.<br>A larger bandwidth corresponds to a smaller rise time, i.e. a faster response."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a phase-lead compensator with transfer function (s + z)/(s + p),",
     "options": [
      "The pole is nearer to the origin than the zero",
      "The pole and the zero coincide",
      "Both the pole and the zero lie in the right half of the s-plane",
      "The zero is nearer to the origin than the pole"
     ],
     "answer": 3,
     "explanation": "For a lead compensator z &lt; p: the zero lies to the right of the pole on the negative real axis.<br>The phase angle tan<sup>−1</sup>(ω/z) − tan<sup>−1</sup>(ω/p) is then positive, i.e. the output leads the input.<br>(In a lag compensator the pole is nearer to the origin.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A phase-lag compensator is used mainly to improve the",
     "options": [
      "Steady-state accuracy",
      "Bandwidth",
      "Speed of response",
      "Rise time"
     ],
     "answer": 0,
     "explanation": "A lag compensator raises the low-frequency gain (and hence the error constants) without changing the gain crossover region much, so the steady-state error is reduced.<br>It reduces the bandwidth and makes the response slower. A lead compensator improves the transient response."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The maximum phase lead provided by the compensator G<sub>c</sub>(s) = (1 + 0.3s)/(1 + 0.1s) is",
     "options": [
      "19.5°",
      "30°",
      "45°",
      "60°"
     ],
     "answer": 1,
     "explanation": "Compare with (1 + sT)/(1 + αsT): T = 0.3 and αT = 0.1, so α = 1/3. sin φ<sub>m</sub> = (1 − α)/(1 + α) = (1 − 1/3)/(1 + 1/3) = (2/3)/(4/3) = 0.5.<br>φ<sub>m</sub> = sin<sup>−1</sup>(0.5) = 30°."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The frequency at which the compensator G<sub>c</sub>(s) = (1 + 0.3s)/(1 + 0.1s) provides its maximum phase lead is",
     "options": [
      "3.33 rad/s",
      "10 rad/s",
      "5.77 rad/s",
      "6.67 rad/s"
     ],
     "answer": 2,
     "explanation": "The maximum phase lead occurs at the geometric mean of the two corner frequencies.<br>Corner frequencies: 1/0.3 = 3.33 rad/s and 1/0.1 = 10 rad/s.<br>ω<sub>m</sub> = √(3.33 × 10) = √33.33 = 5.77 rad/s. (Also ω<sub>m</sub> = 1/(T√α) = 1/√(0.3 × 0.1).)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The RC network shown in the figure, with output taken across R<sub>2</sub>, is a",
     "options": [
      "Phase-lag network",
      "Lag-lead network",
      "Notch (twin-T) network",
      "Phase-lead network"
     ],
     "answer": 3,
     "explanation": "Series arm impedance Z<sub>1</sub> = R<sub>1</sub>/(1 + sR<sub>1</sub>C); shunt arm impedance = R<sub>2</sub>.<br>V<sub>o</sub>(s)/V<sub>i</sub>(s) = R<sub>2</sub>/(R<sub>2</sub> + Z<sub>1</sub>) = α(1 + sT)/(1 + αsT), where T = R<sub>1</sub>C and α = R<sub>2</sub>/(R<sub>1</sub> + R<sub>2</sub>) &lt;<br>1.<br>The zero at s = −1/T is nearer to the origin than the pole at s = −1/(αT), so the network gives a phase lead.<br>(A lag network has R<sub>1</sub> in the series arm and R<sub>2</sub> in series with C in the shunt arm.)",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAokAAAEFAQMAAAC1g+9cAAAABlBMVEX///8AAABVwtN+AAADI0lEQVR42u2cvY4TMRDHvUmkSxFdIioqskg8QBAUVMQlJSXl8gbpaJBuQdSQgp4teQRKX4fQIfIIm44G6QInkZxusxSXj7ETe7+GSwL/f7fn+BePPbZnx84JAUEQBEFQcaX8yPuqcJV6Rvnt76OiyBq/YUBa5AXsyGPFjvz5F/pSBtx93RvHRas0sj5wwm94hx15dia4DW+Ie5jjbDrHbvn/6CS91nTXfumc42NvER9gjgO5+/VyOWnS5RbeTUtNIxqfW5FXZZGryGoZu6xmTwsjDuShIp0bRXfxnjtr7uGyYX/VwYQEEkggDwvZDxlY3ZAipVyX1H1rpVv04chcV4OAIp8TTMOezrhLjWmaXz0Zkr3HiyPyUftOQ40RHfOrB09pK9Uo1xan9fhG/8RNrXqbJH0T+wj0U0ei+DRmdyKl++XEW8l31Dpdf8yTM09TTfoakvT7ec7wOZ6a+fIpQaYyX1IkVK5SX2ouFRMXtuP79KEdm06kDc9bUnxpz6R/pQ8XkVH6TUNGkuEMYaQocszhRJMQSzCQW0PpkL+VEsMDJJBAAiluLKlD49KkoT+VbKV9a7jisKJlT/HUQ4y42PHRpn142uu8+z+XEnUq8VanA3AiIIHcoguE/0ACuUfIlB1Zf81uxZE12myJkptuht19VbyVx64zyUC0BsVbOc8o/3hTTtR+xwXr3lmEWb9fcCF/LCO3xONCXtby9GVW+bOtVeZvfHuVqTvnVtecKGmuWiFLm5qEL7ca9iRyxrpOdb7Qp+ECmbpaOc/w9c9KmxePlrF67JjjGa00qr5/eG34sMrrA7Ui9T9Vn5APfjU2hqYmhIjKI08nzY2MbOVlo8O/Evkba2FFVxfisTHZqr0D44UPSCCBBBJIcSi/SRF7kLitIGT/gQQSSCCBBBJIIIG0IbsscXFIkYFiQPaksNxezt2oePvt5YVUUBzZNS9OxwNiuKc6DIbHShvxEn3pG78R8IT9or4o+R9dXsXsfimtF/XzSpp1hHZRX/ZKjIbYPH2gxSx+SZ1IfCiBnJp12gM64qrEmc9MGn+IPAFBEATtVH8Aaa3PBsgR8LIAAAAASUVORK5CYII="
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The introduction of a PI controller in the forward path of a system",
     "options": [
      "Increases the type number by one and reduces the steady-state error",
      "Decreases the type number by one",
      "Increases the bandwidth without affecting the steady-state error",
      "Has no effect on the steady-state error"
     ],
     "answer": 0,
     "explanation": "G<sub>c</sub>(s) = K<sub>p</sub> + K<sub>i</sub>/s = (K<sub>p</sub>s + K<sub>i</sub>)/s.<br>The controller adds a pole at the origin (and a zero at s = −K<sub>i</sub>/K<sub>p</sub>), which raises the type number by one.<br>The steady-state error is therefore reduced, for example from a constant value to zero for a step input to a type-0 plant. The order also increases by one, which tends to make the system less stable."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Derivative control action, when the error is constant (steady),",
     "options": [
      "Eliminates the error",
      "Has no effect on the error",
      "Doubles the error",
      "Makes the system unstable"
     ],
     "answer": 1,
     "explanation": "The output of a derivative controller is K<sub>d</sub> de/dt.<br>For a constant error de/dt = 0, so the controller produces no corrective output.<br>Derivative action responds only to the rate of change of error; it improves damping but does not reduce a steady error. It is therefore never used alone."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The transfer function of a PID controller is",
     "options": [
      "K<sub>p</sub> + K<sub>i</sub>s + K<sub>d</sub>/s",
      "K<sub>p</sub> + K<sub>i</sub>/s",
      "K<sub>p</sub> + K<sub>i</sub>/s + K<sub>d</sub>s",
      "K<sub>p</sub> + K<sub>d</sub>s"
     ],
     "answer": 2,
     "explanation": "Controller output u(t) = K<sub>p</sub>e(t) + K<sub>i</sub>∫e(t)dt + K<sub>d</sub> de(t)/dt.<br>Taking the Laplace transform: U(s)/E(s) = K<sub>p</sub> + K<sub>i</sub>/s + K<sub>d</sub>s.<br>(Option B is a PI controller and option D a PD controller.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A unity feedback system has G(s) = 16/(s(s + 1.6)). A PD controller (1 + K<sub>d</sub>s) is connected in cascade with G(s). The value of K<sub>d</sub> that makes the damping ratio of the closed-loop system 0.5 is",
     "options": [
      "0.05",
      "0.1",
      "0.25",
      "0.15"
     ],
     "answer": 3,
     "explanation": "Open-loop transfer function with the controller: 16(1 + K<sub>d</sub>s)/(s(s + 1.6)).<br>Characteristic equation: s<sup>2</sup> + 1.6s + 16K<sub>d</sub>s + 16 = 0, i.e. s<sup>2</sup> + (1.6 + 16K<sub>d</sub>)s + 16 = 0.<br>ω<sub>n</sub> = √16 = 4 rad/s (unchanged by the controller).<br>2ζω<sub>n</sub> = 1.6 + 16K<sub>d</sub>, so 2 × 0.5 × 4 = 4 = 1.6 + 16K<sub>d</sub>.<br>K<sub>d</sub> = (4 − 1.6)/16 = 0.15.<br>(Without the controller ζ = 1.6/8 = 0.2; the PD controller increases the damping.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When a proportional controller alone is used with a type-0 plant, the response to a step input shows",
     "options": [
      "Zero steady-state error",
      "Sustained oscillations for all gains",
      "A finite steady-state error (offset)",
      "An infinite steady-state error"
     ],
     "answer": 2,
     "explanation": "With a proportional controller the type of the system remains 0, so K<sub>p</sub> (the position error constant) is finite. e<sub>ss</sub> = 1/(1 + K<sub>p</sub>), which is finite and non-zero. This steady error is called the offset.<br>Increasing the gain reduces the offset but cannot eliminate it; integral action is needed to remove it."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The standard form of the state model of a linear time-invariant system is",
     "options": [
      "ẋ = Ax + Bu, y = Cx + Du",
      "ẋ = Ax + Cu, y = Bx + Du",
      "ẋ = Bx + Au, y = Dx + Cu",
      "x = Aẋ + Bu, y = Cẋ + Du"
     ],
     "answer": 0,
     "explanation": "State equation: ẋ(t) = A x(t) + B u(t).<br>Output equation: y(t) = C x(t) + D u(t).<br>A is the system matrix (n × n), B the input matrix, C the output matrix and D the direct transmission matrix."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The transfer function matrix of a system described by ẋ = Ax + Bu, y = Cx + Du is",
     "options": [
      "C(sI − A)B",
      "C(sI − A)<sup>−1</sup>B + D",
      "B(sI − A)<sup>−1</sup>C",
      "(sI − A)<sup>−1</sup>"
     ],
     "answer": 1,
     "explanation": "Laplace transform with zero initial conditions: sX(s) = AX(s) + BU(s), so X(s) = (sI −<br>A)<sup>−1</sup>BU(s).<br>Y(s) = CX(s) + DU(s) = [C(sI − A)<sup>−1</sup>B + D]U(s).<br>G(s) = Y(s)/U(s) = C(sI − A)<sup>−1</sup>B + D."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of state variables required to describe an electrical network containing two independent inductors and one independent capacitor is",
     "options": [
      "1",
      "2",
      "3",
      "6"
     ],
     "answer": 2,
     "explanation": "The number of state variables equals the number of independent energy-storage elements, which is the order of the system.<br>The inductor currents (two) and the capacitor voltage (one) are chosen as the state variables.<br>Number of state variables = 2 + 1 = 3."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The eigenvalues of the system matrix A = [0 1 ; −2 −3] are (Rows of each matrix are separated by semicolons.)",
     "options": [
      "1 and 2",
      "0 and −3",
      "−2 and −3",
      "−1 and −2"
     ],
     "answer": 3,
     "explanation": "Characteristic equation: |λI − A| = 0.<br>|λ −1 ; 2 λ + 3| = λ(λ + 3) + 2 = λ<sup>2</sup> + 3λ + 2 = 0. (λ + 1)(λ + 2) = 0.<br>λ = −1 and λ = −2."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The eigenvalues of the system matrix A are the same as the",
     "options": [
      "Poles of the transfer function",
      "Zeros of the transfer function",
      "Gain constants of the transfer function",
      "Residues of the transfer function"
     ],
     "answer": 0,
     "explanation": "G(s) = C adj(sI − A) B/|sI − A| + D.<br>The denominator |sI − A| = 0 is the characteristic equation; its roots are the eigenvalues of A and also the poles of G(s) (when there are no pole-zero cancellations)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The state transition matrix φ(t) of the system ẋ = Ax is given by",
     "options": [
      "(sI − A)<sup>−1</sup>",
      "L[(sI − A)]",
      "L<sup>−1</sup>[(sI − A)<sup>−1</sup>]",
      "e<sup>−At</sup>"
     ],
     "answer": 2,
     "explanation": "Laplace transform of ẋ = Ax: sX(s) − x(0) = AX(s), so X(s) = (sI − A)<sup>−1</sup>x(0). x(t) = L<sup>−1</sup>[(sI − A)<sup>−1</sup>] x(0) = φ(t) x(0).<br>Hence φ(t) = e<sup>At</sup> = L<sup>−1</sup>[(sI − A)<sup>−1</sup>]. The matrix (sI − A)<sup>−1</sup> is called the resolvent matrix."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Which one of the following is NOT a property of the state transition matrix φ(t)?",
     "options": [
      "φ<sup>−1</sup>(t) = φ(−t)",
      "φ(t<sub>1</sub> + t<sub>2</sub>) = φ(t<sub>1</sub>) φ(t<sub>2</sub>)",
      "[φ(t)]<sup>n</sup> = φ(nt)",
      "φ(0) = 0"
     ],
     "answer": 3,
     "explanation": "φ(t) = e<sup>At</sup>, so φ(0) = e<sup>0</sup> = I, the identity matrix (not the null matrix). Option D is therefore false.<br>The other three are valid properties: φ<sup>−1</sup>(t) = e<sup>−At</sup> = φ(−t); e<sup>A(t₁ + t₂)</sup> = e<sup>At₁</sup> e<sup>At₂</sup>; and (e<sup>At</sup>)<sup>n</sup> = e<sup>Ant</sup> = φ(nt)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The state transition matrix of the system with A = [−1 0 ; 0 −2] is (Rows of each matrix are separated by semicolons.)",
     "options": [
      "[e<sup>−t</sup> 0 ; 0 e<sup>−2t</sup>]",
      "[e<sup>t</sup> 0 ; 0 e<sup>2t</sup>]",
      "[e<sup>−t</sup> e<sup>−2t</sup> ; 0 0]",
      "[1 t ; 0 1]"
     ],
     "answer": 0,
     "explanation": "(sI − A) = [s + 1 0 ; 0 s + 2]. (sI − A)<sup>−1</sup> = [1/(s + 1) 0 ; 0 1/(s + 2)].<br>φ(t) = L<sup>−1</sup>[(sI − A)<sup>−1</sup>] = [e<sup>−t</sup> 0 ; 0 e<sup>−2t</sup>].<br>(For a diagonal matrix A, e<sup>At</sup> is diagonal with elements e<sup>λt</sup>.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The state transition matrix of the system with A = [0 1 ; 0 0] is (Rows of each matrix are separated by semicolons.)",
     "options": [
      "[1 0 ; t 1]",
      "[1 t ; 0 1]",
      "[0 t ; 0 0]",
      "[e<sup>t</sup> t ; 0 e<sup>t</sup>]"
     ],
     "answer": 1,
     "explanation": "(sI − A) = [s −1 ; 0 s], and its determinant is s<sup>2</sup>. (sI − A)<sup>−1</sup> = (1/s<sup>2</sup>) [s 1 ; 0 s] = [1/s 1/s<sup>2</sup> ; 0 1/s].<br>φ(t) = L<sup>−1</sup>[(sI − A)<sup>−1</sup>] = [1 t ; 0 1].<br>(Check: A<sup>2</sup> = 0, so e<sup>At</sup> = I + At = [1 t ; 0 1].)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the system ẋ = Ax with A = [−1 0 ; 0 −2] and initial state x(0) = [1 ; 2], the free response x(t) is (Rows of each matrix are separated by semicolons.)",
     "options": [
      "[e<sup>−t</sup> ; e<sup>−2t</sup>]",
      "[2e<sup>−t</sup> ; e<sup>−2t</sup>]",
      "[e<sup>−t</sup> ; 2e<sup>−2t</sup>]",
      "[e<sup>t</sup> ; 2e<sup>2t</sup>]"
     ],
     "answer": 2,
     "explanation": "Free (zero-input) response: x(t) = φ(t) x(0).<br>φ(t) = [e<sup>−t</sup> 0 ; 0 e<sup>−2t</sup>]. x(t) = [e<sup>−t</sup> 0 ; 0 e<sup>−2t</sup>] [1 ; 2] = [e<sup>−t</sup> × 1 + 0 × 2 ; 0 × 1 + e<sup>−2t</sup> × 2]. x(t) = [e<sup>−t</sup> ; 2e<sup>−2t</sup>]."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the system ẋ = Ax + Bu with state transition matrix φ(t), the forced (zero-state) response is",
     "options": [
      "φ(t) x(0)",
      "φ(t) B",
      "∫ φ(τ) x(0) dτ, from 0 to t",
      "∫ φ(t − τ) B u(τ) dτ, from 0 to t"
     ],
     "answer": 3,
     "explanation": "Complete solution: x(t) = φ(t)x(0) + ∫ φ(t − τ) B u(τ) dτ (limits 0 to t).<br>The first term is the free (zero-input) response due to the initial state alone.<br>The second term, a convolution integral, is the forced (zero-state) response due to the input alone."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A first-order system is described by ẋ = −2x + u with x(0) = 0. For a unit step input, x(t) is",
     "options": [
      "1 − e<sup>−2t</sup>",
      "0.5(1 − e<sup>−2t</sup>)",
      "0.5e<sup>−2t</sup>",
      "2(1 − e<sup>−0.5t</sup>)"
     ],
     "answer": 1,
     "explanation": "Laplace transform with x(0) = 0: sX(s) = −2X(s) + 1/s.<br>X(s) = 1/(s(s + 2)) = 0.5/s − 0.5/(s + 2). x(t) = 0.5(1 − e<sup>−2t</sup>).<br>(By the convolution integral: x(t) = ∫ e<sup>−2(t − τ)</sup> dτ from 0 to t = 0.5(1 − e<sup>−2t</sup>).)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An n-th order system ẋ = Ax + Bu is completely state controllable if the rank of the matrix [B AB A<sup>2</sup>B … A<sup>n−1</sup>B] is",
     "options": [
      "n",
      "n − 1",
      "Zero",
      "One"
     ],
     "answer": 0,
     "explanation": "Kalman's test: the system is completely state controllable if and only if the controllability matrix Q<sub>c</sub> = [B AB … A<sup>n−1</sup>B] has rank n.<br>For a single-input system this means |Q<sub>c</sub>| ≠ 0."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A system has A = [0 1 ; −2 −3], B = [0 ; 1] and C = [1 0]. The system is (Rows of each matrix are separated by semicolons.)",
     "options": [
      "Controllable but not observable",
      "Observable but not controllable",
      "Neither controllable nor observable",
      "Both controllable and observable"
     ],
     "answer": 3,
     "explanation": "AB = [0 1 ; −2 −3][0 ; 1] = [1 ; −3].<br>Controllability matrix Q<sub>c</sub> = [B AB] = [0 1 ; 1 −3]; |Q<sub>c</sub>| = 0 − 1 = −1 ≠ 0, so the rank is 2 and the system is controllable.<br>CA = [1 0][0 1 ; −2 −3] = [0 1].<br>Observability matrix Q<sub>o</sub> = [C ; CA] = [1 0 ; 0 1]; |Q<sub>o</sub>| = 1 ≠ 0, so the rank is 2 and the system is observable.<br>Hence the system is both controllable and observable."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A system has A = [−1 0 ; 0 −2] and B = [1 ; 0]. The system is (Rows of each matrix are separated by semicolons.)",
     "options": [
      "Completely state controllable",
      "Unstable",
      "Not completely state controllable",
      "Marginally stable"
     ],
     "answer": 2,
     "explanation": "AB = [−1 0 ; 0 −2][1 ; 0] = [−1 ; 0].<br>Controllability matrix Q<sub>c</sub> = [B AB] = [1 −1 ; 0 0].<br>|Q<sub>c</sub>| = 0, so the rank is 1, which is less than n = 2.<br>The system is not completely state controllable: the input does not reach the second state variable (ẋ<sub>2</sub> = −2x<sub>2</sub>).<br>(The eigenvalues −1 and −2 are negative, so the system is stable.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The observability of the system ẋ = Ax + Bu, y = Cx is tested using the rank of the matrix",
     "options": [
      "[C ; CA ; CA<sup>2</sup> ; … ; CA<sup>n−1</sup>]",
      "[B AB A<sup>2</sup>B … A<sup>n−1</sup>B]",
      "[A B ; C D]",
      "(sI − A)<sup>−1</sup>"
     ],
     "answer": 0,
     "explanation": "Kalman's test: the system is completely observable if and only if the observability matrix<br>Q<sub>o</sub> = [C ; CA ; … ; CA<sup>n−1</sup>] has rank n.<br>(Option B is the controllability matrix.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A pole-zero cancellation in the transfer function G(s) = C(sI − A)<sup>−1</sup>B of a system implies that the system is",
     "options": [
      "Both controllable and observable",
      "Either uncontrollable or unobservable, or both",
      "Always unstable",
      "Always of type zero"
     ],
     "answer": 1,
     "explanation": "If a pole is cancelled by a zero, the corresponding mode e<sup>λt</sup> does not appear in the input-output relation.<br>That mode is either not excited by the input (uncontrollable) or not visible at the output (unobservable), or both.<br>The transfer function has no pole-zero cancellation if and only if the state model is both controllable and observable."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An eigenvector of the matrix A = [0 1 ; −2 −3] corresponding to the eigenvalue λ = −1 is (Rows of each matrix are separated by semicolons.)",
     "options": [
      "[1 ; 1]",
      "[1 ; −2]",
      "[1 ; −1]",
      "[0 ; 1]"
     ],
     "answer": 2,
     "explanation": "The eigenvector v satisfies (λI − A)v = 0.<br>For λ = −1: [−1 −1 ; 2 2][v<sub>1</sub> ; v<sub>2</sub>] = 0, which gives −v<sub>1</sub> − v<sub>2</sub> = 0, i.e. v<sub>2</sub> = −v<sub>1</sub>.<br>Taking v<sub>1</sub> = 1: v = [1 ; −1].<br>Check: Av = [0 × 1 + 1 × (−1) ; −2 × 1 + (−3)(−1)] = [−1 ; 1] = −1 × [1 ; −1]. ([1 ; −2] is the eigenvector for λ = −2.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The transfer function Y(s)/U(s) of the system with A = [0 1 ; −2 −3], B = [0 ; 1], C = [1 0] and D = 0 is (Rows of each matrix are separated by semicolons.)",
     "options": [
      "1/(s<sup>2</sup> + 3s + 2)",
      "s/(s<sup>2</sup> + 3s + 2)",
      "1/(s<sup>2</sup> + 2s + 3)",
      "(s + 3)/(s<sup>2</sup> + 3s + 2)"
     ],
     "answer": 0,
     "explanation": "(sI − A) = [s −1 ; 2 s + 3]; determinant = s(s + 3) + 2 = s<sup>2</sup> + 3s + 2. (sI − A)<sup>−1</sup> = [s + 3 1 ; −2 s]/(s<sup>2</sup> + 3s + 2). (sI − A)<sup>−1</sup>B = [1 ; s]/(s<sup>2</sup> + 3s + 2).<br>G(s) = C(sI − A)<sup>−1</sup>B = [1 0][1 ; s]/(s<sup>2</sup> + 3s + 2) = 1/(s<sup>2</sup> + 3s + 2).<br>(The model is in phase-variable form: the last row of A gives the denominator coefficients directly.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Consider the following statements :<br>1. The state model of a given system is not unique.<br>2. The transfer function of a given system is unique.<br>3. The eigenvalues of the system matrix are unchanged by a similarity transformation.<br>Which of the statements given above are correct?",
     "options": [
      "1 only",
      "1 and 2 only",
      "2 and 3 only",
      "1, 2 and 3"
     ],
     "answer": 3,
     "explanation": "Statement 1 is correct: different choices of state variables give different matrices A, B and C for the same system.<br>Statement 2 is correct: the transfer function relates only the input and the output, so it is the same whatever state variables are chosen.<br>Statement 3 is correct: for z = P<sup>−1</sup>x the new system matrix is P<sup>−1</sup>AP, and |λI − P<sup>−1</sup>AP| = |λI − A|, so the characteristic equation and the eigenvalues are unchanged.<br>All three statements are correct."
    }
   ]
  }
 ]
};
