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
| Annai | 200.5 |
| Anna Regina | 193.9 |
| Bartica | 105.1 |
| Charity | 210.6 |
| Corriverton | 130.2 |
| Diamond | 131.6 |
| Georgetown | 141.8 |
| Ituni | 0.0 |
| Kurupukari | 106.7 |
| Kwakwani | 36.7 |
| Lethem | 294.4 |
| Linden | 53.5 |
| Mahaica | 133.1 |
| Mahdia | 102.6 |
| New Amsterdam | 113.8 |
| Ogle | 138.3 |
| Parika | 148.7 |
| Rosignol | 114.6 |
| Soesdyke | 112.5 |
| Timehri | 108.8 |
| Vreed en Hoop | 142.2 |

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
| Step | Expand | g | h | f | Fringe after |
|---|---|---|---|---|---|
| 1 | Bartica | 0.0 | 105.1 | 105.1 | Mahdia(265.8, 102.6, 368.4), Parika(235.2, 148.7, 383.9) |
| 2 | Mahdia | 265.8 | 102.6 | 368.4 | Parika(235.2, 148.7, 383.9), Linden(461.3, 53.5, 514.8) |
| 3 | Parika | 235.2 | 148.7 | 383.9 | Vreed en Hoop(266.1, 142.2, 408.3), Anna Regina(293.3, 193.9, 487.2), Linden(461.3, 53.5, 514.8) |
| 4 | Vreed en Hoop | 266.1 | 142.2 | 408.3 | Georgetown(281.6, 141.8, 423.4), Anna Regina(293.3, 193.9, 487.2), Linden(461.3, 53.5, 514.8) |
| 5 | Georgetown | 281.6 | 141.8 | 423.4 | Diamond(294.6, 131.6, 426.2), Ogle(288.6, 138.3, 426.9), Timehri(325.4, 108.8, 434.2), Anna Regina(293.3, 193.9, 487.2), Linden(461.3, 53.5, 514.8) |
| 6 | Diamond | 294.6 | 131.6 | 426.2 | Ogle(288.6, 138.3, 426.9), Soesdyke(315.7, 112.5, 428.2), Timehri(325.4, 108.8, 434.2), Anna Regina(293.3, 193.9, 487.2), Linden(461.3, 53.5, 514.8) |
| 7 | Ogle | 288.6 | 138.3 | 426.9 | Soesdyke(315.7, 112.5, 428.2), Timehri(325.4, 108.8, 434.2), Mahaica(321.6, 133.1, 454.7), Anna Regina(293.3, 193.9, 487.2), Linden(461.3, 53.5, 514.8) |
| 8 | Soesdyke | 315.7 | 112.5 | 428.2 | Timehri(324.2, 108.8, 433.0), Linden(391.0, 53.5, 444.5), Mahaica(321.6, 133.1, 454.7), Anna Regina(293.3, 193.9, 487.2) |
| 9 | Timehri | 324.2 | 108.8 | 433.0 | Linden(391.0, 53.5, 444.5), Mahaica(321.6, 133.1, 454.7), Anna Regina(293.3, 193.9, 487.2) |
| 10 | Linden | 391.0 | 53.5 | 444.5 | Mahaica(321.6, 133.1, 454.7), Ituni(456.8, 0.0, 456.8), Anna Regina(293.3, 193.9, 487.2), Kwakwani(498.2, 36.7, 534.9), Kurupukari(617.8, 106.7, 724.5) |
| 11 | Mahaica | 321.6 | 133.1 | 454.7 | Ituni(456.8, 0.0, 456.8), Anna Regina(293.3, 193.9, 487.2), Rosignol(387.2, 114.6, 501.8), Kwakwani(498.2, 36.7, 534.9), Kurupukari(617.8, 106.7, 724.5) |
| 12 | Ituni | 456.8 | 0.0 | 456.8 | goal reached |

| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---|---|
| BFS | Bartica → Mahdia → Linden → Ituni | 527.1 | No |
| UCS | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |
| A* | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |

Why A* expanded fewer (or not fewer) nodes than UCS:
A* expanded fewer nodes than UCS because it orders the fringe by f = g + h, so towns far from Ituni (like Anna Regina, Charity, Rosignol and New Amsterdam) keep a high f and are never expanded. 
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

In hours mode I use h(n) = (straight-line km from n to the goal) ÷ 71.7,
where 71.7 km/h is the highest speed (km ÷ hours) of any road in the
network. It belongs to the Soesdyke–Linden road (75.3 km in 1.05 h).

This is admissible because any real route covers at least the straight-line
distance d and no segment is travelled faster than 71.7 km/h, so the true
travel time is at least d ÷ 71.7. The heuristic never overestimates. A
slower speed, such as an average, would give a larger h and could
overestimate. Ferries are much slower (for example Parika–Anna Regina at
about 11.6 km/h), so they do not affect the maximum.

It is consistent because straight-line distance satisfies the triangle
inequality, and dividing every distance by the same constant keeps it true.
It is non-trivial because it is zero only at the goal.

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


### C3.2 Analysis

**Optimal algorithms.** UCS and A* were optimal on all 5 queries, because UCS expands the cheapest g first and my heuristic is admissible and consistent. BFS was optimal on 2 queries, and DFS and Greedy on 1 (Ogle → Mahdia). BFS counts roads and DFS ignores cost, so they win only by luck.

**Greedy failures.** Greedy was suboptimal on 4 of 5 queries (e.g. Bartica → Ituni: 527.1 vs 456.8 km). It ranks the fringe by h only, so it chases the town that looks closest in a straight line and ignores the cost already paid. That led it onto the long western ferry chain (Parika–Bartica–Mahdia–Linden).

**Heuristic vs UCS.** A* expanded fewer nodes on every query: 61 vs 80 in total (about 24% fewer). UCS sorts the fringe by g and expands every town cheaper than the optimum. A* sorts by f = g + h, so towns far from the goal keep a high f and stay on the fringe. The saving was smallest in hours mode (1 node), where dividing by the fastest road speed makes h weak, but still admissible.


### C3.3 Formulation critique

**Two things the model ignores.** (1) **Ferry schedules and waiting time.** The model treats a ferry leg as a road with a fixed cost, but real ferries run at set times, can be full and can be cancelled, so a traveller may wait hours. (2) **Rainy-season road conditions.** Unpaved sections such as the road south of Linden toward Lethem can become slow or impassable, so the real travel time varies by season.

**Capturing ferry schedules.** Right now a state is just a town name. I would make the state a pair (town, time of day), and give each ferry action a departure time. If the traveller arrives at Parika at 14:00 and the ferry leaves twice a day at 06:00 and 18:00, the action "take the ferry" is only possible at 18:00, so the step cost becomes waiting time plus crossing time. A new action, "wait one hour", would let the traveller stay in a town. Ordinary roads keep their travel time and arrival time moves the clock forward.

**Effect on the search space.** With 21 towns the state space is 21. With a time dimension in hourly steps over one day it becomes 21 × 24 = 504 states and then over a week 21 × 168 = 3,528. The branching factor also rises by one, because "wait" is now an action in every state. The search is larger and slower, but the answer is more realistic. The straight-line heuristic still works, since it never overestimates the remaining travel time, but it is weaker because it ignores waiting, so A* would prune less.

---

## Part D: Search vs. LLMs

### D1. Transcripts

For each instance: model and version, exact prompt, full response.

#### Instance 1
**Query:** Ogle → Mahdia (km)
**Model and version:** Claude Sonnet 5.5

**Exact prompt:**
```
Here is a road network. Each line is a two-way road in the format:
ROAD | town A | town B | distance in km | travel time in hours | ferry crossing (yes/no)

ROAD Georgetown | Ogle | 7.0 | 0.21 | no
ROAD Ogle | Mahaica | 33.0 | 0.68 | no
ROAD Mahaica | Rosignol | 65.6 | 1.05 | no
ROAD Rosignol | New Amsterdam | 12.5 | 0.24 | no
ROAD New Amsterdam | Corriverton | 74.2 | 1.18 | no
ROAD Georgetown | Diamond | 13.0 | 0.28 | no
ROAD Diamond | Soesdyke | 21.1 | 0.39 | no
ROAD Soesdyke | Timehri | 8.5 | 0.23 | no
ROAD Soesdyke | Linden | 75.3 | 1.05 | no
ROAD Georgetown | Vreed en Hoop | 15.5 | 0.26 | no
ROAD Vreed en Hoop | Parika | 30.9 | 0.48 | no
ROAD Parika | Anna Regina | 58.1 | 5.01 | yes
ROAD Anna Regina | Charity | 25.2 | 0.41 | no
ROAD Linden | Ituni | 65.8 | 1.67 | no
ROAD Ituni | Kwakwani | 41.6 | 1.17 | yes
ROAD Linden | Kurupukari | 226.8 | 5.66 | no
ROAD Kurupukari | Annai | 102.5 | 2.71 | yes
ROAD Annai | Lethem | 116.9 | 2.96 | no
ROAD Linden | Mahdia | 195.5 | 5.00 | yes
ROAD Mahdia | Bartica | 265.8 | 6.90 | yes
ROAD Parika | Bartica | 235.2 | 4.53 | yes
ROAD Ogle | Diamond | 14.5 | 0.36 | no
ROAD Georgetown | Timehri | 43.8 | 0.87 | no
ROAD Linden | Kwakwani | 107.2 | 2.83 | yes
ROAD Mahaica | Soesdyke | 69.1 | 1.20 | no

Find the shortest route by total distance in km from Ogle to Mahdia.
Give the route as a list of towns and the total distance in km
```
**Full response:**
```
Ogle to Mahdia: the only road into Mahdia is from Linden (195.5 km) or Bartica (265.8 km), so I need the shortest distance from Ogle to Linden, or to Bartica.

Distances from Ogle:

Ogle → Diamond: 14.5
Ogle → Georgetown: 7.0
Diamond → Soesdyke: 14.5 + 21.1 = 35.6
Ogle → Mahaica → Soesdyke: 33.0 + 69.1 = 102.1 (longer, ignore)
Soesdyke → Linden: 35.6 + 75.3 = 110.9

Alternative via Georgetown → Diamond: 7.0 + 13.0 = 20.0 (longer than 14.5 direct).

To Mahdia via Linden: 110.9 + 195.5 = 306.4 km

To Mahdia via Bartica:

Ogle → Georgetown → Vreed en Hoop → Parika: 7.0 + 15.5 + 30.9 = 53.4
Parika → Bartica: 53.4 + 235.2 = 288.6
Bartica → Mahdia: 288.6 + 265.8 = 554.4 (much longer)

Shortest route:

Ogle
Diamond
Soesdyke
Linden
Mahdia

Total distance: 306.4 km (14.5 + 21.1 + 75.3 + 195.5)
```

#### Instance 2
**Query:** Parika → Kwakwani (km)
**Model and version:** Claude Sonnet 5.5

**Exact prompt:**
```
Here is a road network. Each line is a two-way road in the format:
ROAD | town A | town B | distance in km | travel time in hours | ferry crossing (yes/no)

ROAD Georgetown | Ogle | 7.0 | 0.21 | no
ROAD Ogle | Mahaica | 33.0 | 0.68 | no
ROAD Mahaica | Rosignol | 65.6 | 1.05 | no
ROAD Rosignol | New Amsterdam | 12.5 | 0.24 | no
ROAD New Amsterdam | Corriverton | 74.2 | 1.18 | no
ROAD Georgetown | Diamond | 13.0 | 0.28 | no
ROAD Diamond | Soesdyke | 21.1 | 0.39 | no
ROAD Soesdyke | Timehri | 8.5 | 0.23 | no
ROAD Soesdyke | Linden | 75.3 | 1.05 | no
ROAD Georgetown | Vreed en Hoop | 15.5 | 0.26 | no
ROAD Vreed en Hoop | Parika | 30.9 | 0.48 | no
ROAD Parika | Anna Regina | 58.1 | 5.01 | yes
ROAD Anna Regina | Charity | 25.2 | 0.41 | no
ROAD Linden | Ituni | 65.8 | 1.67 | no
ROAD Ituni | Kwakwani | 41.6 | 1.17 | yes
ROAD Linden | Kurupukari | 226.8 | 5.66 | no
ROAD Kurupukari | Annai | 102.5 | 2.71 | yes
ROAD Annai | Lethem | 116.9 | 2.96 | no
ROAD Linden | Mahdia | 195.5 | 5.00 | yes
ROAD Mahdia | Bartica | 265.8 | 6.90 | yes
ROAD Parika | Bartica | 235.2 | 4.53 | yes
ROAD Ogle | Diamond | 14.5 | 0.36 | no
ROAD Georgetown | Timehri | 43.8 | 0.87 | no
ROAD Linden | Kwakwani | 107.2 | 2.83 | yes
ROAD Mahaica | Soesdyke | 69.1 | 1.20 | no

Find the shortest route by total distance in km from Parika to Kwakwani.
Give the route as a list of towns and the total distance in km
```

**Full response:**
```
Kwakwani connects only to Ituni (41.6 km) and Linden (107.2 km), so I need the shortest distance from Parika to Linden, or to Ituni via Linden. Linden is reached only through Soesdyke (75.3), Ituni, Kurupukari, Mahdia, or Kwakwani.

Distances from Parika:

Parika → Vreed en Hoop: 30.9
Parika → Georgetown (via Vreed en Hoop): 30.9 + 15.5 = 46.4
Georgetown → Diamond: 46.4 + 13.0 = 59.4
Diamond → Soesdyke: 59.4 + 21.1 = 80.5
Georgetown → Ogle → Diamond: 46.4 + 7.0 + 14.5 = 67.9 (longer than 59.4)
Soesdyke → Linden: 80.5 + 75.3 = 155.8

Linden to Kwakwani:

Direct: 155.8 + 107.2 = 263.0
Via Ituni: 155.8 + 65.8 + 41.6 = 263.2

The direct road is shorter by 0.2 km.

Other routes to Linden:

Via Georgetown → Timehri → Soesdyke: 46.4 + 43.8 + 8.5 = 98.7 to Soesdyke (longer than 80.5)
Via Parika → Bartica → Mahdia → Linden: 235.2 + 265.8 + 195.5 = 696.5 (far longer)

Shortest route:

Parika
Vreed en Hoop
Georgetown
Diamond
Soesdyke
Linden
Kwakwani

Total distance: 263.0 km (30.9 + 15.5 + 13.0 + 21.1 + 75.3 + 107.2)
```

#### Instance 3
**Query:** Georgetown → Lethem (km)
**Model and version:** Claude Sonnet 5.5

**Exact prompt:**
```
Here is a road network. Each line is a two-way road in the format:
ROAD | town A | town B | distance in km | travel time in hours | ferry crossing (yes/no)

ROAD Georgetown | Ogle | 7.0 | 0.21 | no
ROAD Ogle | Mahaica | 33.0 | 0.68 | no
ROAD Mahaica | Rosignol | 65.6 | 1.05 | no
ROAD Rosignol | New Amsterdam | 12.5 | 0.24 | no
ROAD New Amsterdam | Corriverton | 74.2 | 1.18 | no
ROAD Georgetown | Diamond | 13.0 | 0.28 | no
ROAD Diamond | Soesdyke | 21.1 | 0.39 | no
ROAD Soesdyke | Timehri | 8.5 | 0.23 | no
ROAD Soesdyke | Linden | 75.3 | 1.05 | no
ROAD Georgetown | Vreed en Hoop | 15.5 | 0.26 | no
ROAD Vreed en Hoop | Parika | 30.9 | 0.48 | no
ROAD Parika | Anna Regina | 58.1 | 5.01 | yes
ROAD Anna Regina | Charity | 25.2 | 0.41 | no
ROAD Linden | Ituni | 65.8 | 1.67 | no
ROAD Ituni | Kwakwani | 41.6 | 1.17 | yes
ROAD Linden | Kurupukari | 226.8 | 5.66 | no
ROAD Kurupukari | Annai | 102.5 | 2.71 | yes
ROAD Annai | Lethem | 116.9 | 2.96 | no
ROAD Linden | Mahdia | 195.5 | 5.00 | yes
ROAD Mahdia | Bartica | 265.8 | 6.90 | yes
ROAD Parika | Bartica | 235.2 | 4.53 | yes
ROAD Ogle | Diamond | 14.5 | 0.36 | no
ROAD Georgetown | Timehri | 43.8 | 0.87 | no
ROAD Linden | Kwakwani | 107.2 | 2.83 | yes
ROAD Mahaica | Soesdyke | 69.1 | 1.20 | no

Find the shortest route by total distance in km from Georgetown to Lethem.
Give the route as a list of towns and the total distance in km
```
**Full response:**
```
Lethem connects only to Annai (116.9 km), Annai connects to Kurupukari (102.5 km), and Kurupukari connects to Linden (226.8 km). So the route must pass through Linden, and I need the shortest distance from Georgetown to Linden.

Georgetown to Linden:

Georgetown → Diamond → Soesdyke: 13.0 + 21.1 = 34.1
Georgetown → Timehri → Soesdyke: 43.8 + 8.5 = 52.3 (longer)
Georgetown → Ogle → Diamond → Soesdyke: 7.0 + 14.5 + 21.1 = 42.6 (longer)
Georgetown → Ogle → Mahaica → Soesdyke: 7.0 + 33.0 + 69.1 = 109.1 (longer)
Soesdyke → Linden: 34.1 + 75.3 = 109.4

Linden to Lethem:

Linden → Kurupukari: 109.4 + 226.8 = 336.2
Kurupukari → Annai: 336.2 + 102.5 = 438.7
Annai → Lethem: 438.7 + 116.9 = 555.6

Shortest route:

Georgetown
Diamond
Soesdyke
Linden
Kurupukari
Annai
Lethem

Total distance: 555.6 km (13.0 + 21.1 + 75.3 + 226.8 + 102.5 + 116.9)
```

#### Instance 4 (8-puzzle)
**Query:** 8-puzzle
**Model and version:** Claude Sonnet 5.5
**Exact prompt:**
```
Here is an 8-puzzle. The board is a 3x3 grid and _ is the blank.

Start:
3 2 8
4 1 _
6 5 7

Goal:
_ 1 2
3 4 5
6 7 8

A move slides a tile that is next to the blank into the blank's position.
Describe each move as the direction the blank moves: up, down, left or right.
Give the shortest sequence of moves that solves the puzzle.
```
**Full response:**
```
Shortest solution (9 moves): up, left, down, down, right, up, left, left, up

Each move shows the blank's direction and the resulting board:

Move	Board
Start	3 2 8 / 4 1 _ / 6 5 7
1. up	3 2 _ / 4 1 8 / 6 5 7
2. left	3 _ 2 / 4 1 8 / 6 5 7
3. down	3 1 2 / 4 _ 8 / 6 5 7
4. down	3 1 2 / 4 5 8 / 6 _ 7
5. right	3 1 2 / 4 5 8 / 6 7 _
6. up	3 1 2 / 4 5 _ / 6 7 8
7. left	3 1 2 / 4 _ 5 / 6 7 8
8. left	3 1 2 / _ 4 5 / 6 7 8
9. up	_ 1 2 / 3 4 5 / 6 7 8 (goal)

This is optimal because the sum of the tiles' Manhattan distances from the start is 9, and every move changes that sum by exactly one. No solution can be shorter than 9 moves, and this one uses exactly 9.
```

#### Instance 5 (8-puzzle2)
**Query:** 8-puzzle
**Model and version:** Claude Sonnet 5.5
**Exact prompt:**
```
Here is an 8-puzzle. The board is a 3x3 grid and _ is the blank.

Start:
1 2 5
6 3 8
4 _ 7

Goal:
_ 1 2
3 4 5
6 7 8

A move slides a tile that is next to the blank into the blank's position.
Describe each move as the direction the blank moves: up, down, left or right.
Give the shortest sequence of moves that solves the puzzle.
```
**Full response:**
```
Shortest solution (9 moves): left, up, right, down, right, up, up, left, left

Move	Board
Start	1 2 5 / 6 3 8 / 4 _ 7
1. left	1 2 5 / 6 3 8 / _ 4 7
2. up	1 2 5 / _ 3 8 / 6 4 7
3. right	1 2 5 / 3 _ 8 / 6 4 7
4. down	1 2 5 / 3 4 8 / 6 _ 7
5. right	1 2 5 / 3 4 8 / 6 7 _
6. up	1 2 5 / 3 4 _ / 6 7 8
7. up	1 2 _ / 3 4 5 / 6 7 8
8. left	1 _ 2 / 3 4 5 / 6 7 8
9. left	_ 1 2 / 3 4 5 / 6 7 8 (goal)

This is optimal because the sum of the tiles' Manhattan distances from the start is 9 (tiles 1, 2, 5, 6, 3, 8 and 7 are each 1 away, and tile 4 is 2 away). Every move changes that sum by exactly one, so no solution can be shorter than 9 moves. This one uses exactly 9.
```
### D2. Evaluation

| Instance | LLM answer valid? | LLM cost | Optimal cost (A*/BFS) | Hallucinations? |
|---|---|---|---|---|
| 1. Ogle -> Mahdia (km) | Yes | 306.4 | 306.4| None found|
| 2. Parika -> Kwakwani (km) | Yes | 263.0 | 263.0 | None Found |
| 3. Georgetown -> Lethem (km) | Yes | 555.6 | 555.6 | None found |
| 4. 8-puzzle | Yes | 9 | 9 | None Found | 
| 5. 8-puzzle2 | Yes | 9 | 9 |None Found |

### D3. Reflection (200–300 words)
An algorithm like A* with an admissible heuristic is guaranteed to return a valid, optimal route if one exists and it can never invent a road. An LLM gives no such guarantee. In my five tests (three routes and two 8-puzzles) the LLM was valid and optimal every time, with no invented roads, distances or moves. However, I had to verify every hop and move by hand, because nothing guaranteed the answers were correct. A* returns a route that is valid by construction.
My tests were also easy. The Guyana map is small, and Lethem and Kwakwani can only be reached through a few roads, so the problem reduces to finding the way to Linden. Both puzzles had a Manhattan sum equal to the optimal length. I ran each query once, so another run could differ. These results do not show that an LLM is reliable on harder problems.
I would still prefer an LLM for messy natural-language requests, such as "get me to Lethem without ferries if possible", for problems that have not been formalised, or when a route needs to be explained.
The two can be combined in such a way that an LLM can formulate the problem as states, actions and costs and A* can then solve it exactly, as in Part C.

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

| Claude (free version) | Help with B1 to B4: the state space and search orders, vehicle-grid state space and heuristics, the heuristic proofs (consistency, max vs sum, weighted A*), and the Bartica → Ituni hand trace (BFS, UCS, A* and the h table). | Copied parts of Claude's worked solutions and traces and adapted them with my own edits. Used its explanations to understand the reasoning and also had it quiz me on B4 |

| Claude (free version) | Help with Q9 and Q10 code, fixing autograder and git errors, and drafting the C3 analysis and formulation critique. | I copied and adapted Claude's code, edited its drafts of the C3 write-up, and ran everything myself to get the numbers. |