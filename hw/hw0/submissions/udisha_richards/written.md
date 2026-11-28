# HW0 Written Answers

**Name: Udisha Richards**
**Student ID: 1013469**

---

## Part B: Written Problems

### B1. State spaces and uninformed search

### 1. State space for states 1 to 15

```
Level 0:                      1
                         /         \
Level 1:                2           3
                      /   \       /   \
Level 2:             4     5     6     7
                    / \   / \   / \   / \
Level 3:           8   9 10 11 12 13 14 15


2. Visit orders (goal = 11)

- BreadthFirstSearch: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
- Depth-limited (limit 3): 1, 2, 4, 8, 9, 5, 10, 11
- Iterative deepening:
  - Limit 0: 1
  - Limit 1: 1, 2, 3
  - Limit 2: 1, 2, 4, 5, 3, 6, 7
  - Limit 3: 1, 2, 4, 8, 9, 5, 10, 11
  Therefore at Limit 3: 1,2,3,4,8,9,5,10,11

3. Bidirectional searching will definitely work well here. This is because forward search will contain 2 branching factors which are (k → 2k or 2k+1).
Backward branching, on the other hand, only contains 1. Every state has exactly one parent, ⌊k/2⌋. From 11 you go 11 → 5 → 2 → 1, with no choices to make. It is just a straight line so the two searches meet almost immediately. 

4. Value of the goal state 11 in binary is 1011. Drop the leading 1 and read the remaining bits left to right (0 = left, 1 = right). Therefore 011 will be left,, right, right which are: 1->2->5->11.
It tells you that a search can be made unnecessary with a clever search problem. The right way of looking at the search problem can turn a search into a simple calculation. 

### B2. Problem formulation and heuristics

1. n² × (n² − 1) × ... × (n² − n + 1) = (n²)! / (n² − n)! 

2. Every vehicle picks one of 5 actions (up, down, left, right, stay), so roughly 5ⁿ combined actions. If there is a collision some can be removed and a hop-over can add a few extra. So 5ⁿ is the order of magnitude.

3. Admissible heuristic for vehicle i at (x, y)

The goal square is (n − i + 1, n). Using the Manhattan distance:

      h_i = |x − (n − i + 1)| + |y − n|

With no other vehicles around, each step moves you one square, so you cannot reach the goal faster than this. That makes it admissible.

4. Combining heuristics
  Since all vehicles move simultaneously, the true cost is at least the cost of the slowest vehicle.
- (a) Sum: not admissible. One step can reduce every h_i by 1, so the sum can be up to n times the true cost.
- (b) Max: admissible. It is a lower bound because the whole task can't finish before the slowest vehicle does.
- (c) Min: admissible since min <= max <= true cost, but it is weak because it ignores all but the closest vehicle. 

### B3. Proofs about heuristics

1. Consistency implies admissibility

    Base case: n is the goal. Then h(n) = 0 = h*(n). ✓
    Inductive step: asssumg the claim is true for every node that is k steps from the goal. Take n whose best path is k + 1 steps. It will first move to n′ at cost c. Then h*(n) = c + h*(n′). By consistency, h(n) ≤ c + h(n′). By the inductive hypothesis, h(n′) ≤ h*(n′). Putting them together we get: h(n) ≤ c + h(n′) ≤ c + h*(n′) = h*(n). ✓

2.  Combining heuristics.

    max is admissible: h₁(n) ≤ h*(n) and h₂(n) ≤ h*(n), so max(h₁, h₂) ≤ h*(n). ✓
    Sum, on the other hand, is NOT admissible. A counter example is: node n is exactly one step from the goal at cost 1, so h*(n) = 1. Let h₁(n) = h₂(n) = 1. Both are admissible. However, h₁ + h₂ = 2 > 1. This overestimates so Not admissible.


3. 

    Let C* be the optimal cost. Suppose weighted A* returns a goal G. Since h(G) = 0, f(G) = g(G).
    While the optimal path has not been completed, some node n on an optimal path is still on the frontier.
    Since G was was chosen before n, f(G) ≤ f(n), so g(G) ≤ g(n) + w·h(n).
    Since n is on an optimal path, g(n) is optimal, so g(n) + h(n) ≤ g(n) + h*(n) = C*.
    Because w ≥ 1: g(n) + w·h(n) ≤ w·g(n) + w·h(n) = w·(g(n) + h(n)) ≤ w·C*.
    Combining 2 and 4: g(G) ≤ w·C*. ✓
    Why accept a suboptimal answer? A larger w makes the search more greedy, so it expands far fewer nodes and uses less time and memory. However, you still get a guarantee (never worse than w × optimal).


### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

| Town | h (km) |
|---|---|
| | |

**BFS** (expansion order, fringe at each step):
| Step | Expand | Fringe after |
|---|---|---|
| 1 | Bartica | Mahdia, Parika |
| 2 | Mahdia | Parika, Linden |
| 3 | Parika | Linden, Anna Regina, Vreed en Hoop |
| 4 | Linden | Anna Regina, Vreed en Hoop, Ituni, Kurupukari, Kwakwani, Soesdyke |
| 5 | Anna Regina | Vreed en Hoop, Ituni, Kurupukari, Kwakwani, Soesdyke, Charity |
| 6 | Vreed en Hoop | Ituni, Kurupukari, Kwakwani, Soesdyke, Charity, Georgetown |
| 7 | Ituni | goal reached |

**UCS** (expansion order, fringe and g at each step):
| Step | Expand (g) | Fringe after (node: g) |
|---|---|---|
| 1 | Bartica (0) | Parika 235.2, Mahdia 265.8 |
| 2 | Parika (235.2) | Mahdia 265.8, Vreed en Hoop 266.1, Anna Regina 293.3 |
| 3 | Mahdia (265.8) | Vreed en Hoop 266.1, Anna Regina 293.3, Linden 461.3 |
| 4 | Vreed en Hoop (266.1) | Georgetown 281.6, Anna Regina 293.3, Linden 461.3 |
| 5 | Georgetown (281.6) | Ogle 288.6, Anna Regina 293.3, Diamond 294.6, Timehri 325.4, Linden 461.3 |
| 6 | Ogle (288.6) | Anna Regina 293.3, Diamond 294.6, Mahaica 321.6, Timehri 325.4, Linden 461.3 |
| 7 | Anna Regina (293.3) | Diamond 294.6, Charity 318.5, Mahaica 321.6, Timehri 325.4, Linden 461.3 |
| 8 | Diamond (294.6) | Soesdyke 315.7, Charity 318.5, Mahaica 321.6, Timehri 325.4, Linden 461.3 |
| 9 | Soesdyke (315.7) | Charity 318.5, Mahaica 321.6, Timehri 324.2, Linden 391.0 |
| 10 | Charity (318.5) | Mahaica 321.6, Timehri 324.2, Linden 391.0 |
| 11 | Mahaica (321.6) | Timehri 324.2, Rosignol 387.2, Linden 391.0 |
| 12 | Timehri (324.2) | Rosignol 387.2, Linden 391.0 |
| 13 | Rosignol (387.2) | Linden 391.0, New Amsterdam 399.7 |
| 14 | Linden (391.0) | New Amsterdam 399.7, Ituni 456.8, Kwakwani 498.2, Kurupukari 617.8 |
| 15 | New Amsterdam (399.7) | Ituni 456.8, Corriverton 473.9, Kwakwani 498.2, Kurupukari 617.8 |
| 16 | Ituni (456.8) | goal reached |

**A\*** (expansion order, fringe with g, h, f at each step):

| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---|---|
| BFS | | | |
| UCS | | | |
| A* | | | |

Why A* expanded fewer (or not fewer) nodes than UCS:

---

## Part C: Route Planning in Guyana

### Autograder output

Paste the final lines of `python autograder.py --no-graphics`:

```
Provisional grades
==================
Question q1: 3/3
Question q2: 3/3
Question q3: 3/3
Question q4: 3/3
Question q5: 3/3
Question q6: 3/3
Question q7: 4/4
Question q8: 3/3
Question q9: 4/4
Question q10: 4/4
------------------
Total: 33/33
```

### Heuristic for the "hours" cost mode

Explain the speed you divide by and why it guarantees admissibility:

### C3.1 Results table

| Start → Goal | Mode | Algorithm | Cost | Expanded | ms | Route |
|--------------|---|---|------|---|---|--------------------------|
| Bartica -> Ituni | km | BFS |527.1 | 7| 0.03| Bartica -> Mahdia -> Linden -> Ituni|
| Bartica -> Ituni | km | DFS |558.0 |16 | 0.04| Bartica -> Parika -> Vreed en Hoop-> Georgetown -> Timehri -> Soesdyke -> Linden -> Ituni |
| Bartica -> Ituni | km | UCS |456.8 |15 |0.04 | Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni |
| Bartica -> Ituni | km | Greedy | 527.1| 3 |0.05 | Bartica -> Mahdia -> Linden -> Ituni |
| Bartica -> Ituni | km | A* | 456.8 | 11 | 0.09 | Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni |
| Charity -> Corriverton | hours | BFS | 9.5 | 20 | 0.05 | Charity -> Anna Regina -> Parika -> Vreed en Hoop -> Georgetown -> Ogle -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton |
| Charity -> Corriverton | hours | DFS| 26.6| 15 | 0.03 | Charity -> Anna Regina -> Parika -> Bartica -> Mahdia -> Linden -> Soesdyke -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton |
| Charity -> Corriverton | hours | UCS | 9.5 | 13 | 0.04 | Charity -> Anna Regina -> Parika -> Vreed en Hoop -> Georgetown -> Ogle -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton | 
| Charity -> Corriverton | hours | Greedy | 10.9 | 10 | 0.18 | Charity -> Anna Regina -> Parika -> Vreed en Hoop -> Georgetown -> Timehri -> Soesdyke -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton |
| Charity -> Corriverton | hours | A* | 9.5 | 12 | 0.28 | Charity -> Anna Regina -> Parika -> Vreed en Hoop -> Georgetown -> Ogle -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton |
| Georgetown -> Lethem | km | BFS | 555.6 | 20 | 0.05 | Georgetown -> Diamond -> Soesdyke -> Linden -> Kurupukari -> Annai -> Lethem |
| Georgetown -> Lethem km | km | DFS | 573.8| 20 | 0.04 | Georgetown -> Timehri -> Soesdyke -> Linden ->Kurupukari -> Annai -> Lethem |
| Georgetown -> Lethem | km | UCS | 555.6 | 20 | 0.05 | Georgetown -> Diamond -> Soesdyke -> Linden -> Kurupukari -> Annai -> Lethem |
| Georgetown -> Lethem | km | Greedy | 573.8 | 6 | 0.06 | Georgetown -> Timehri -> Soesdyke -> Linden ->Kurupukari -> Annai -> Lethem |
| Georgetown -> Lethem | km | A* | 555.6 | 16 | 0.12 | Georgetown -> Diamond -> Soesdyke -> Linden -> Kurupukari -> Annai -> Lethem |
| Parika -> Kwakwani | hours |  BFS | 19.3 | 15 | 0.05 | Parika -> Bartica -> Mahdia -> Linden -> Kwakwani |
| Parika -> Kwakwani | hours |  DFS | 19.3 | 4 | 0.02 | Parika -> Bartica -> Mahdia -> Linden -> Kwakwani|
| Parika -> Kwakwani | hours |  UCS | 5.3 | 15 | 0.04 | Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Kwakwani |
| Parika -> Kwakwani | hours |  Greedy | 19.3 | 4 | 0.15 | Parika -> Bartica -> Mahdia -> Linden -> Kwakwani |
| Parika -> Kwakwani | hours |  A* | 5.3 | 12 | 0.29| Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Kwakwani |
| Ogle -> Mahdia | km |  BFS | 372.9 | 16 | 0.05 | Ogle -> Mahaica -> Soesdyke -> Linden -> Mahdia |
| Ogle -> Mahdia | km |  DFS | 306.4 | 10 | 0.03 | Ogle -> Diamond -> Soesdyke -> Linden -> Mahdia |
| Ogle -> Mahdia | km |  UCS | 306.4 | 17 | 0.06 | Ogle -> Diamond -> Soesdyke -> Linden -> Mahdia |
| Ogle -> Mahdia | km |  Greedy | 306.4 | 4 | 0.07 | Ogle -> Diamond -> Soesdyke -> Linden -> Mahdia |
| Ogle -> Mahdia | km |  A* | 306.4 | 10 | 0.10 | Ogle -> Diamond -> Soesdyke -> Linden -> Mahdia |

### C3.2 The algorithms that found the optimal cost 

### C3.3 Formulation critique

---

## Part D: Search vs. LLMs

### D1. Transcripts

For each instance: model and version, exact prompt, full response.

#### Instance 1

#### Instance 2

#### Instance 3

#### Instance 4 (8-puzzle)

#### Instance 5 (8-puzzle)

### D2. Evaluation

| Instance | LLM answer valid? | LLM cost | Optimal cost (A*/BFS) | Hallucinations? |
|---|---|---|---|---|
| | | | | |

### D3. Reflection (200–300 words)

---

## Generative AI Log

List every use of generative AI for this homework, excluding the Part D experiments above.

| Tool | What I asked | How I used the answer |
|---|---|---|
| MetaAI |Asked it to explain the graph-search Depth First Search for question 1 in search.py and asked it to explain the visited aspect and how it prevents looping. | I used the explanation to understand the different parts of the code then typed it. |

| MetaAI |Asked it to explain the graph-search Breadth First Search for question 2 in search.py and asked it to explain the visited aspect and how it prevents looping. | I used the explanation to understand the different parts of the code then typed it. I also asked it to help debug a TypeError and it pointed out I had written actions + [actions] instead of actions + [action], which I then fixed.|

| MetaAI | Asked it to debug syntax errors for me in search.py and to explain the concept of UCS| Used it to debug the syntax errors in search.py (missing comma, typo) and also to help run pacman.py/autograder on mac with python3. I typed the code that i understand.|


| MetaAI | Asked it to explain the A* search for question 4 step by step, Explain the maths aspect with a small example | I then wrote my version of the code in search.py and used worked out f = g + h by hand with manhattan distance. 

| MetaAI | Asked it to debug syntax errors for me in searchAgent.py and to explain the concept of the CornersProblem| Used it to debug the syntax and logic errors in searchAgent.py (misspelt word and addition of brackets that had to be taken out). 

| MetaAI | Asked it to explain the design for cornersHeuristic in Q6, asked it to debug why A* was expanding 1,592,396 nodes on mediumCorners | I then wrote the code myself in searchAgents.py, change the code after debugging and got the final expansion count dropped to 692 |

| MetaAI | Asked it to explain the design for foodHeuristic in Q7, asked it t0 debug why A* was expanding 9342 nodes on trickySearch | I then wrote the code myself in searchAgents.py, change the code after debugging and got the final expansion count dropped to 8600 |

| MetaAI | Asked it to explain closestDotSearchAgent for Q8 in searchAgent.py I used the explanation to explain the different parts for the code then typed it out. |

| Claude (free version) | Help with B1 to B3: the state space and search orders, vehicle-grid state space and heuristics, and the heuristic proofs (consistency, max vs sum, weighted A*) | Copied parts of Claude's worked solutions and adapted them with my own edits. Used the explanations to understand the reasoning. |

| Claude (free version) | Help with Q9 and Q10: the route problem model, greedySearch, a km/hours straight-line heuristic, and debugging autograder errors. | Copied and adapted Claude's code into guyanaRoutes.py, used its explanation for my hours-heuristic justification, then re-ran the autograder until q9 and q10 passed |