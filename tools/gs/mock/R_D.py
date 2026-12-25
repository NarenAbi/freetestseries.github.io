# Mock tests · Reasoning · dice questions (one per mock), NEW in TNPSC style (y=0). Correct option first; the mock builder shuffles.
Q("On an ordinary die, the numbers on opposite faces add up to 7. If 4 is on the top face, which number is on the bottom face?",
  ["3", "2", "1", "6"], "A",
  "Opposite faces add up to 7 → 7 − 4 = ==3==.\n• On a standard die the opposite pairs are 1–6, 2–5 and 3–4.\n• Two faces that touch each other (adjacent faces) can never be opposite faces.\n• A die (cube) has 6 faces, 12 edges and 8 corners.", y=0)

Q("Two positions of the same die show: (1) top 2, front 3, right 1 and (2) top 2, front 6, right 4. Which number is opposite to 3?",
  ["6", "4", "1", "2"], "A",
  "The top face 2 is common to both positions, so the four faces around it are 3, 1, 6, 4 in order. 3 and 6 are not neighbours → ==6== is opposite to 3 (and 1 is opposite to 4).\n• Rule: when one face is common, the other faces taken in the same clockwise order are opposite to each other.\n• The face opposite the common face (2) is the number not seen in either position — here 5.\n• Adjacent faces of a number can never be its opposite.", y=0)

Q("A cube painted red on all faces is cut into 27 equal small cubes. How many small cubes have exactly two faces painted?",
  ["12", "8", "6", "1"], "A",
  "For a cube cut into n × n × n (n = 3): two faces painted = 12(n − 2) = ==12== (one on the middle of each edge).\n• Three faces painted = 8 (the corners, always).\n• One face painted = 6(n − 2)² = 6.\n• No face painted = (n − 2)³ = 1 (the centre cube).\n• Check: 8 + 12 + 6 + 1 = 27.", y=0)

Q("A die is numbered 1 to 6. Faces 1, 2 and 3 meet at one corner; faces 1, 4 and 5 meet at another corner. Which number is opposite to 1?",
  ["6", "4", "2", "5"], "A",
  "Faces 2, 3, 4 and 5 all touch 1 (they meet it at a corner), so none of them is opposite to 1. The only face left is ==6==.\n• Faces meeting at a corner are always adjacent (neighbours).\n• Each face of a cube has exactly 4 neighbours and 1 opposite face.\n• Eliminate the neighbours first — the remaining number is the opposite face.", y=0)
