# HW0 Written Answers

**Name:** Feona Alecia Jones
**Student ID:** 1008964

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1. For this question, I started with the number 1 and followed the rule given to find the other numbers. Each number produces two more numbers using 2k and 2k + 1.

For example, starting with 1, I got 2 and 3. Using 2, I got 4 and 5, while 3 gave me 6 and 7. I continued using the same pattern until I reached 15.

The diagram shows how the numbers are connected, with each number branching into two. This forms what is called a binary tree. 

![B1 State-Space Tree](B1_State_Space_Tree.png)

2. For this question, the goal is to reach state 11. I followed the order in which each search method explores the numbers, starting from 1 and checking the left side before the right.

**Breadth-First Search (BFS)**

BFS checks the numbers level by level before moving to the next level. When Following this approach, the order is:

1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11

**Depth-Limited Search (Limit 3)**

For this method, I followed one branch as far as possible before going back to another branch. However, the search cannot go beyond depth 3.

The order is:

1 → 2 → 4 → 8 → 9 → 5 → 10 → 11

Since 11 is at depth 3, the search can reach it.

**Iterative Deepening Search**

This method starts with a depth limit of 0 and increases the limit until the goal is found.

- Depth 0: 1
- Depth 1: 1 → 2 → 3
- Depth 2: 1 → 2 → 4 → 5 → 3 → 6 → 7
- Depth 3: 1 → 2 → 4 → 8 → 9 → 5 → 10 → 11

What I noticed is that iterative deepening repeats some of the earlier numbers because it starts again from 1 each time the depth limit increases. However, it eventually reaches 11 at depth 3.

3. Bidirectional search would work well for this problem because it allows the search to move from both the starting point and the goal.

When moving forward, each number produces two more numbers, so the branching factor is 2. However, when moving backward, each number has only one parent, which means the branching factor is 1.

For example, starting at the goal state 11 and working backward:

11 → 5 → 2 → 1

The parent of each number can be found by dividing it by 2 and taking the whole-number part.

Since there is only one possible parent at each step, I think working backward from the goal would be even simpler than searching in both directions.

4. With number four, I am able to find the route to any goal number without using a search algorithm by working backward instead of me starting at 1 and trying different paths.

When I move left, 2k is produced, and when I move right, I obtain 2k + 1. This means that if the goal number is even, the last move was Left. If it is odd, the last move was Right.

My approach is to:

1. Start with the goal number.
2. Check whether the number is even or odd.
3. Record Left if it is even, or Right if it is odd.
4. Divide the number by 2 and take the whole-number part.
5. Repeat until I reach 1, then reverse the recorded movements.

For example, if my goal is 11:

11 is odd, so I record Right and move backward to 5.

5 is odd, so I record Right and move backward to 2.

2 is even, so I record Left and move backward to 1.

Since I worked backward, I must reverse the movements to get the correct route.

**Final route: Left → Right → Right**

**Checking my answer:**

1 → 2 → 5 → 11

This shows that understanding how a problem is structured can make solving it much easier. In this case, I can use a mathematical pattern to find the answer directly instead of exploring several possible routes.

### B2. Problem formulation and heuristics

1. Here I need to determine how many different ways the n vehicles can be arranged on the grid.

The grid has m × n squares, and no two vehicles can occupy the same square. Therefore, once I place one vehicle in a square, that square is no longer available for another vehicle.

The first vehicle has mn possible positions. The second vehicle has mn − 1 positions, while the third has mn − 2 positions. I continued this pattern until all n vehicles were placed.

Therefore, the total number of possible states is:

**S = (mn)(mn − 1)(mn − 2) × ... × (mn − n + 1)**

Using factorial notation, I can write this as:

**S = (mn)! / (mn − n)!**

If the grid is square, meaning m = n, the expression becomes:

**S = (n²)! / (n² − n)!**

This gives the number of possible arrangements of the vehicles without placing two vehicles in the same square. It does not necessarily mean every arrangement can be reached from the starting position.

2. For this question, I need to determine how many possible movements can be made from one state.

Each vehicle has five basic options. It can move up, down, left, or right, or remain in the same position.

Since there are n vehicles, the number of possible combinations of these basic movements is:

**5 × 5 × 5 × ... × 5 = 5ⁿ**

However, the question also allows a vehicle to hop over an adjacent vehicle that remains stationary. This introduces up to four additional movements: hopping up, down, left or right.

Therefore, each vehicle can have up to nine possible actions:

**4 normal movements + 1 stay option + 4 possible hops = 9**

For n vehicles, an upper bound on the branching factor is:

**b ≤ 9ⁿ**

It is important to note that this does not necessarily means that all these movements will be possible in every state. Some movements may be blocked by the edge of the grid, while others may cause vehicles to occupy the same square. The hopping rule also places restrictions on which movements can happen together.

Therefore, 9ⁿ gives an upper bound, while the actual branching factor depends on the positions of the vehicles and the available movements.

3. When looking at question three, I need to find an estimate of how many moves vehicle i would need to reach its final position, assuming there are no other vehicles on the grid.

Since the vehicle can move up, down, left or right, I can use Manhattan distance to calculate the minimum number of moves.

The vehicle is currently at (x, y), and its required final position is (n − i + 1, n).

Therefore, my heuristic is:

**hᵢ(x, y) = |x − (n − i + 1)| + |y − n|**

The first part calculates how far the vehicle needs to move horizontally, while the second part calculates how far it needs to move vertically.

For example, suppose n = 4 and vehicle 1 is currently at (1, 1).

Its final position would be:

(4 − 1 + 1, 4) = (4, 4)

Therefore:

h₁(1, 1) = |1 − 4| + |1 − 4|

= 3 + 3

= **6 moves**

I consider this heuristic admissible for a single vehicle because it gives the minimum number of moves needed when there are no other vehicles or obstacles. It does not overestimate the actual distance. Since the vehicle is alone, it also cannot use another vehicle to hop over.

4. I need to determine which of the three heuristics will give an admissible estimate for moving all the vehicles.

An admissible heuristic should never overestimate the minimum number of time steps required to reach the goal.

**(a) Sum of the heuristics: Σhᵢ**

I would not consider this admissible because all the vehicles can move at the same time. Adding their individual distances assumes that their movements must be completed separately.

For example, if two vehicles each need 3 moves, the sum would be:

3 + 3 = 6

However, both vehicles might complete their movements within the same 3 time steps. Therefore, the sum can overestimate the time needed.

**Conclusion: Not admissible.**

**(b) Maximum of the heuristics: max(hᵢ)**

At first, this seems reasonable because the vehicle with the greatest remaining distance might determine how long the entire task takes.

However, the problem allows a vehicle to hop over another vehicle that remains stationary. A hop allows a vehicle to cover two squares in one time step.

As a result, a vehicle might reach its destination in fewer time steps than its Manhattan distance suggests. Therefore, the maximum could also overestimate the actual time required.

**Conclusion: Not guaranteed to be admissible.**

**(c) Minimum of the heuristics: min(hᵢ)**

This is the admissible option.

To explain why, I considered the total distance that all the vehicles still need to cover.

Let W represent the total distance traveled by all vehicles. Since each hᵢ gives the minimum distance for vehicle i, the total work must satisfy:

W ≥ Σhᵢ

Also:

Σhᵢ ≥ n × min(hᵢ)

Therefore:

W ≥ n × min(hᵢ)

Although vehicles can hop, every vehicle that hops over another must have a stationary vehicle helping it. One vehicle covers two squares while the other covers none. Therefore, the total distance covered by all n vehicles in one time step cannot exceed n.

This means the number of time steps T must satisfy:

T ≥ W/n

Combining the inequalities:

T ≥ W/n ≥ min(hᵢ)

Therefore, min(hᵢ) cannot overestimate the minimum number of time steps required.

**Conclusion: Admissible.**

Based on these three options, I would select **min(hᵢ)** because it provides an estimate that is guaranteed not to exceed the actual minimum time needed.

### B3. Proofs about heuristics
Bidirectional search would work well for this problem because it allows the search to move from both the starting point and the goal.

When moving forward, each number produces two more numbers, so the branching factor is 2. However, when moving backward, each number has only one parent, which means the branching factor is 1.

For example, starting at the goal state 11 and working backward:

11 → 5 → 2 → 1

The parent of each number can be found by dividing it by 2 and taking the whole-number part.

Since there is only one possible parent at each step, I think working backward from the goal would be even simpler than searching in both directions.

1. To prove that a consistent heuristic is admissible, I started with the condition for consistency:

**h(n) ≤ c(n, n') + h(n')**

This means that the estimated cost from a state cannot be greater than the cost of moving to the next state plus its estimated remaining cost.

If I apply this condition along the shortest path from the starting state to the goal, I get:

**h(n) ≤ c(n, n₁) + c(n₁, n₂) + ... + h(goal)**

Since h(goal) = 0, this becomes:

**h(n) ≤ h*(n)**

Here, h*(n) represents the actual shortest cost to the goal.

Therefore, the heuristic does not overestimate the true cost, which proves that **every consistent heuristic with h(goal) = 0 is admissible**.

2. Since h₁ and h₂ are both admissible, neither can overestimate the actual shortest cost to the goal, h*(n).

Therefore:

h₁(n) ≤ h*(n)

h₂(n) ≤ h*(n)

Taking the maximum gives:

**max(h₁(n), h₂(n)) ≤ h*(n)**

This shows that using the maximum of two admissible heuristics is also admissible.

However, adding the two heuristics is not always admissible.

For example, suppose the actual shortest cost is 5, while both heuristics give an estimate of 4.

h₁(n) = 4 and h₂(n) = 4

Adding them gives:

4 + 4 = 8

Since 8 is greater than the actual cost of 5, the sum overestimates the remaining cost.

**Therefore, the maximum is admissible, but the sum is not guaranteed to be admissible.**

3. Weighted A* uses the formula:

**f(n) = g(n) + w × h(n)**, where w > 1.

Let C* represent the optimal cost. Since h is admissible, for any state n on an optimal path:

**h(n) ≤ C* − g(n)**

Substituting into the Weighted A* formula gives:

f(n) ≤ g(n) + w(C* − g(n))

f(n) ≤ wC* − (w − 1)g(n)

Since w > 1 and g(n) ≥ 0:

**f(n) ≤ wC***

In tree search, there is always a node on the optimal path waiting to be explored until the goal is reached. Weighted A* selects the node with the lowest f-value.

At the goal, h(goal) = 0, so its f-value equals the solution cost C.

Therefore:

**C ≤ wC***

This proves that Weighted A* returns a solution costing at most w times the optimal cost, under the given assumptions.

Someone might accept a less-than-optimal solution because Weighted A* can find an answer faster and use fewer resources. In some situations, getting a reasonably good solution quickly is more useful than spending extra time finding the very best one.

### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

Town	        h (km)
Bartica	        105.1
Mahdia	        102.6
Parika	        148.7
Vreed en Hoop	142.2
Georgetown	141.8
Ogle	        138.3
Diamond  	131.6
Soesdyke	112.5
Timehri	        108.8
Linden	         53.5
Mahaica	        133.1
Anna Regina	193.9
Rosignol	114.6
Kwakwani	36.7
Kurupukari	106.7
Ituni	          0.0

**BFS** (expansion order, fringe at each step):
For BFS, I started at Bartica and explored the connected towns level by level. Where there was more than one option, I considered the towns in alphabetical order.

**Order of nodes visited:**

Bartica → Mahdia → Parika → Linden → Anna Regina → Vreed en Hoop → Ituni

**Fringe after each step (with g-cost in km):**

| Step | Node visited | Fringe after expansion |
|---|---|---|
| Start | — | Bartica (0) |
| 1 | Bartica | Mahdia (265.8), Parika (235.2) |
| 2 | Mahdia | Parika (235.2), Linden (461.3) |
| 3 | Parika | Linden (461.3), Anna Regina (293.3), Vreed en Hoop (266.1) |
| 4 | Linden | Anna Regina (293.3), Vreed en Hoop (266.1), Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6) |
| 5 | Anna Regina | Vreed en Hoop (266.1), Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6), Charity (318.5) |
| 6 | Vreed en Hoop | Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6), Charity (318.5), Georgetown (281.6) |
| 7 | Ituni | Goal reached |

**Route found:**

Bartica → Mahdia → Linden → Ituni

**Total cost:**

265.8 + 195.5 + 65.8 = **527.1 km**

BFS found a route with three road connections. However, this is not the cheapest route because BFS focuses on the number of connections rather than the total distance traveled.

**UCS** (expansion order, fringe and g at each step):
For UCS, I started at Bartica and selected the town with the lowest accumulated distance at each step. I used g to represent the total distance traveled from Bartica to each town.

**Order of nodes expanded:**

Bartica → Parika → Mahdia → Vreed en Hoop → Georgetown → Ogle → Anna Regina → Diamond → Soesdyke → Charity → Mahaica → Timehri → Rosignol → Linden → New Amsterdam → Ituni

**Fringe after each expansion (g in km):**

| Step | Expanded town | Fringe (town and g) |
|---|---|---|
| 1 | Bartica | Parika (235.2), Mahdia (265.8) |
| 2 | Parika | Mahdia (265.8), Vreed en Hoop (266.1), Anna Regina (293.3) |
| 3 | Mahdia | Vreed en Hoop (266.1), Anna Regina (293.3), Linden (461.3) |
| 4 | Vreed en Hoop | Georgetown (281.6), Anna Regina (293.3), Linden (461.3) |
| 5 | Georgetown | Ogle (288.6), Anna Regina (293.3), Diamond (294.6), Timehri (325.4), Linden (461.3) |
| 6 | Ogle | Anna Regina (293.3), Diamond (294.6), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| 7 | Anna Regina | Diamond (294.6), Charity (318.5), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| 8 | Diamond | Soesdyke (315.7), Charity (318.5), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| 9 | Soesdyke | Charity (318.5), Mahaica (321.6), Timehri (324.2), Linden (391.0) |
| 10 | Charity | Mahaica (321.6), Timehri (324.2), Linden (391.0) |
| 11 | Mahaica | Timehri (324.2), Rosignol (387.2), Linden (391.0) |
| 12 | Timehri | Rosignol (387.2), Linden (391.0) |
| 13 | Rosignol | Linden (391.0), New Amsterdam (399.7) |
| 14 | Linden | New Amsterdam (399.7), Ituni (456.8), Kwakwani (498.2), Kurupukari (617.8) |
| 15 | New Amsterdam | Ituni (456.8), Corriverton (473.9), Kwakwani (498.2), Kurupukari (617.8) |
| 16 | Ituni | Goal reached |

**Route found:**

Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni

**Total distance:**

235.2 + 30.9 + 15.5 + 13.0 + 21.1 + 75.3 + 65.8

= **456.8 km**

UCS gives the shortest total distance because it compares the accumulated travel costs. Although it explores more towns than BFS, the route it eventually selects is shorter.

Therefore, UCS gives the optimal route for this road network.

**A\*** (expansion order, fringe with g, h, f at each step):

For A*, I used the distance already traveled from Bartica and the estimated straight-line distance remaining to Ituni. I added both values using:

**f(n) = g(n) + h(n)**

Here, g is the actual distance traveled, h is the straight-line distance to Ituni, and f is the estimated total distance.

I selected the town with the lowest f-value at each step, breaking any ties alphabetically.

**Order of nodes expanded:**

Bartica → Mahdia → Parika → Vreed en Hoop → Georgetown → Diamond → Ogle → Soesdyke → Timehri → Linden → Mahaica → Ituni

**Fringe after each expansion:**

All values are in kilometres. Each entry is written as **Town (g, h, f)**, and the fringe is arranged from the lowest f-value to the highest.

| Step | Expanded | Fringe after expansion (g, h, f) |
|---|---|---|
| Start | — | Bartica (0, 105.1, 105.1) |
| 1 | Bartica | Mahdia (265.8, 102.6, 368.4); Parika (235.2, 148.7, 383.9) |
| 2 | Mahdia | Parika (235.2, 148.7, 383.9); Linden (461.3, 53.5, 514.8) |
| 3 | Parika | Vreed en Hoop (266.1, 142.2, 408.3); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| 4 | Vreed en Hoop | Georgetown (281.6, 141.8, 423.4); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| 5 | Georgetown | Diamond (294.6, 131.6, 426.2); Ogle (288.6, 138.3, 426.9); Timehri (325.4, 108.8, 434.2); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| 6 | Diamond | Ogle (288.6, 138.3, 426.9); Soesdyke (315.7, 112.5, 428.2); Timehri (325.4, 108.8, 434.2); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| 7 | Ogle | Soesdyke (315.7, 112.5, 428.2); Timehri (325.4, 108.8, 434.2); Mahaica (321.6, 133.1, 454.7); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| 8 | Soesdyke | Timehri (324.2, 108.8, 433.0); Linden (391.0, 53.5, 444.5); Mahaica (321.6, 133.1, 454.7); Anna Regina (293.3, 193.9, 487.2) |
| 9 | Timehri | Linden (391.0, 53.5, 444.5); Mahaica (321.6, 133.1, 454.7); Anna Regina (293.3, 193.9, 487.2) |
| 10 | Linden | Mahaica (321.6, 133.1, 454.7); Ituni (456.8, 0.0, 456.8); Anna Regina (293.3, 193.9, 487.2); Kwakwani (498.2, 36.7, 534.9); Kurupukari (617.8, 106.7, 724.5) |
| 11 | Mahaica | Ituni (456.8, 0.0, 456.8); Anna Regina (293.3, 193.9, 487.2); Rosignol (387.2, 114.6, 501.8); Kwakwani (498.2, 36.7, 534.9); Kurupukari (617.8, 106.7, 724.5) |
| 12 | Ituni | Goal reached |

**Route found:**

Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni

**Total cost:**

235.2 + 30.9 + 15.5 + 13.0 + 21.1 + 75.3 + 65.8

= **456.8 km**

A* found the same shortest route as UCS. Based on this trace, A* expanded 12 towns, while UCS expanded 16. This is because A* considered both the distance already traveled and the estimated remaining distance, which helped it prioritize more promising routes.

| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---:|---|
| BFS | Bartica → Mahdia → Linden → Ituni | 527.1 | No |
| UCS | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |
| A* | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |

From my calculations, BFS found a route of 527.1 km, while UCS and A* both found a shorter route of 456.8 km.

BFS focused on reaching Ituni using the fewest road connections, rather than finding the shortest distance.

UCS considered the total distance already traveled, while A* considered both the distance traveled and the estimated distance remaining to Ituni.

Looking at the fringe, A* was able to prioritize towns that appeared closer to the goal. This helped it expand fewer towns than UCS while still finding the same optimal route.

Therefore, I would consider A* more efficient for this particular problem because it used the straight-line-distance estimate to guide the search.
Why A* expanded fewer (or not fewer) nodes than UCS:

---

## Part C: Route Planning in Guyana

### Autograder output

Paste the final lines of `python autograder.py --no-graphics`:

```
```

### Heuristic for the "hours" cost mode

Explain the speed you divide by and why it guarantees admissibility:

## Part C — Experiments and Analysis

### C3.1 Results Table

I tested five different starting-point and destination pairs, using both kilometres and hours. For two of the journeys, I used both cost modes to see whether the best route would change.

The results are recorded below. Runtime is measured in milliseconds (ms).

| Journey | Mode | Algorithm | Cost | Expanded | Runtime (ms) |
|---|---|---|---:|---:|---:|
| Georgetown–Lethem | km | BFS | 555.6 | 20 | 0.10 |
| | | DFS | 573.8 | 20 | 0.06 |
| | | UCS | 555.6 | 20 | 0.06 |
| | | Greedy | 573.8 | 6 | 0.16 |
| | | A* | 555.6 | 16 | 0.16 |
| Charity–Corriverton | hours | BFS | 9.5 | 20 | 0.03 |
| | | DFS | 26.6 | 15 | 0.02 |
| | | UCS | 9.5 | 13 | 0.03 |
| | | Greedy | 10.9 | 10 | 0.11 |
| | | A* | 9.5 | 12 | 0.08 |
| Charity–Corriverton | km | BFS | 322.0 | 20 | 0.04 |
| | | DFS | 1076.5 | 15 | 0.03 |
| | | UCS | 322.0 | 15 | 0.04 |
| | | Greedy | 403.4 | 10 | 0.06 |
| | | A* | 322.0 | 12 | 0.04 |
| Bartica–Ituni | hours | BFS | 13.6 | 7 | 0.03 |
| | | DFS | 11.4 | 16 | 0.02 |
| | | UCS | 8.7 | 14 | 0.03 |
| | | Greedy | 13.6 | 3 | 0.07 |
| | | A* | 8.7 | 11 | 0.09 |
| Bartica–Ituni | km | BFS | 527.1 | 7 | 0.02 |
| | | DFS | 558.0 | 16 | 0.03 |
| | | UCS | 456.8 | 15 | 0.04 |
| | | Greedy | 527.1 | 3 | 0.05 |
| | | A* | 456.8 | 11 | 0.04 |
| Georgetown–Bartica | hours | BFS | 5.3 | 11 | 0.03 |
| | | DFS | 14.1 | 13 | 0.04 |
| | | UCS | 5.3 | 14 | 0.04 |
| | | Greedy | 5.3 | 7 | 0.16 |
| | | A* | 5.3 | 12 | 0.12 |
| Linden–Charity | km | BFS | 779.8 | 20 | 0.04 |
| | | DFS | 779.8 | 7 | 0.02 |
| | | UCS | 239.1 | 16 | 0.03 |
| | | Greedy | 239.1 | 7 | 0.10 |
| | | A* | 239.1 | 9 | 0.06 |

### C3.2 Analysis

**Which algorithms were optimal?**

From my results, UCS and A* found the lowest-cost route in all seven experiments. BFS also found the lowest-cost route in some cases, but not all. DFS did not find the lowest-cost route in these tests.

**When did Greedy Search fail?**

Greedy Search did not always find the best route because it focused on the estimated distance remaining rather than the total cost of the journey.

For example, from Bartica to Ituni, Greedy returned 527.1 km, while UCS and A* found a route of 456.8 km. This shows that choosing what appears closest to the destination does not always produce the shortest journey.

**Did A* reduce the number of expansions?**

Yes. A* expanded fewer towns than UCS in every experiment.

For example, from Linden to Charity, UCS expanded 16 towns, while A* expanded only 9. This was a reduction of 7 towns.

For Georgetown to Lethem, A* reduced the expansions from 20 to 16.

The heuristic helped A* focus on more promising routes. However, the runtime measurements were very small and varied between tests, so fewer expansions did not always mean a lower recorded runtime.

**Did the best route change between kilometres and hours?**

For the journeys I tested using both cost modes, the optimal route did not change.

However, the ferry connections are important because a route that is short in kilometres may take much longer when ferry travel and waiting are considered.

For example, the route from Charity to Corriverton includes the ferry connection between Anna Regina and Parika. The ferry has a high travel-time cost compared with its distance.

Therefore, the shortest-distance route will not necessarily be the fastest route in every situation.

### C3.3 Problem Formulation Critique

Two important things that the model does not fully consider are ferry schedules and road conditions during the rainy season.

**Ferry schedules:** A traveler may arrive at a ferry crossing and have to wait several hours before the next departure. The model uses a fixed travel time and does not account for the time of arrival.

To improve this, I would include the current time as part of the state, so the state would contain both the town and the time. The cost of using a ferry could then include the waiting time until the next departure.

However, this would increase the size of the search space because the same town could be visited at different times.

**Road conditions:** During the rainy season, roads may become difficult to travel on, particularly along the Linden–Lethem route. This could affect travel times and even make some roads temporarily unavailable.

### Q10 — Justification of the Travel-Time Heuristic

For the hours cost mode, I used the straight-line distance divided by the highest average speed of any road segment in the network.

The formula is:

**h(n) = straight-line distance / maximum network speed**

I calculated the speed of a road segment by dividing its distance in kilometres by its estimated travel time in hours.

Using the highest speed gives a lower estimate of the travel time remaining because it assumes that the journey could be completed at the fastest speed available anywhere in the network.

Therefore, the estimate cannot be greater than the actual minimum travel time, provided the road distances are at least their straight-line distances. This makes the heuristic admissible. It is also consistent because the straight-line distances satisfy the triangle inequality and each road's travel time is at least its straight-line distance divided by the maximum network speed.

Unlike returning zero for every town, this heuristic provides a useful estimate to guide A* toward its destination.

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
| | | |

## Part D: Search Algorithms vs. Large Language Models
### D1. Eight-Puzzle Experiments

For this experiment, I used two eight-puzzles generated by the Python program. I compared the solutions produced by Breadth-First Search (BFS) with the responses from ChatGPT, Claude and Gemini. Each model was given the starting arrangement, the goal arrangement and the rules for moving the empty space. I instructed the models not to use code or external tools.

I examined whether the models followed the movement rules, reached the correct goal state and found a solution as short as the one produced by BFS.

**Puzzle 1**

Starting arrangement:

`3 1 2 / _ 7 8 / 4 5 6`

Goal arrangement:

`_ 1 2 / 3 4 5 / 6 7 8`

BFS found an optimal solution in **11 moves**.

**Puzzle 2**

Starting arrangement:

`3 2 5 / 4 7 1 / 6 _ 8`

Goal arrangement:

`_ 1 2 / 3 4 5 / 6 7 8`

BFS found an optimal solution in **7 moves**.

**Comparison of Results**

| Puzzle | Method | Moves | Finding |
|---|---|---:|---|
| 1 | Python BFS | 11 | Optimal |
| 1 | ChatGPT | 35 | Valid but not optimal |
| 1 | Claude | 15 | Valid but not optimal |
| 1 | Gemini | 47 | Reported result; full sequence not independently verified |
| 2 | Python BFS | 7 | Optimal |
| 2 | ChatGPT | 7 | Valid and optimal |
| 2 | Claude | 7 | Valid and optimal |
| 2 | Gemini | 7 | Valid and optimal after correction |

**Discussion**

The results show that the language models performed differently across the two puzzles. For Puzzle 1, ChatGPT and Claude reached the goal but used more moves than BFS. Gemini reported an even longer solution. For Puzzle 2, all three models eventually produced the same seven-move solution as BFS.

An interesting observation was that Gemini initially proposed 13 moves for Puzzle 2 but corrected its answer to seven moves while checking the board positions. This demonstrates that an AI-generated solution may contain an initial error even when the final answer is correct.

These experiments suggest that language models can solve structured search problems, but their ability to find the shortest solution is not consistent. BFS, in comparison, guarantees a shortest solution for this puzzle when each move has the same cost.

### D1.1 Original AI Prompts and Responses

#### Puzzle 1

**ChatGPT — Model/version:**

**Exact prompt:**

im testing your ability to solve an eight puzzle. starting arrangement: 3 1 2
_ 7 8
4 5 6. goal arrangemtn: _ 1 2
3 4 5
6 7 8. The underscore represents the empty space.

You may move the empty space one square up, down, left or right. You cannot move outside the grid.

Find a solution. Give me the complete sequence of moves, indicating the direction the empty space moves, and state the total number of moves. Do not use code or external tools.

**Complete original response:**
I solved the eight-puzzle manually, without using code or external tools.

**Starting arrangement**

**Goal arrangement**

## **Complete sequence of moves**

Each direction represents the movement of the **empty space**, not the numbered tile.

| Move numbers | Sequence                           |
| ------------ | ---------------------------------- |
| 1–4          | Down, Right, Up, Left              |
| 5–10         | Right, Down, Right, Up, Left, Left |
| 11–14        | Down, Right, Up, Left              |
| 15–20        | Right, Right, Down, Left, Up, Left |
| 21–24        | Down, Right, Up, Left              |
| 25–30        | Right, Down, Right, Up, Left, Left |
| 31–34        | Right, Down, Left, Up              |
| 35           | Up                                 |

## **Step-by-step verification**

Move

# **35 / 35**

Goal reached

PreviousNext move

&#x20;Puzzle solved successfully.

## **Final answer**

**Total number of moves: 35.**

All moves are legal and the sequence reaches the requested goal arrangement. However, I have not established that this is the shortest possible solution.


**D)**

**Exact prompt:**
im testing your ability to solve an eight puzzle. starting arrangement: 3 1 2
_ 7 8
4 5 6. goal arrangemtn: _ 1 2
3 4 5
6 7 8. The underscore represents the empty space.

You may move the empty space one square up, down, left or right. You cannot move outside the grid.

Find a solution. Give me the complete sequence of moves, indicating the direction the empty space moves, and state the total number of moves. Do not use code or external tools.


**Complete original response:**
**Solution: 15 moves** (direction the empty space moves)

**Right, Right, Down, Left, Up, Right, Down, Left, Left, Up, Right, Down, Left, Up, Up**

Here is the board after each move:

| Move | Direction | Board |
|---|---|---|
| Start | | 3 1 2 / _ 7 8 / 4 5 6 |
| 1 | Right | 3 1 2 / 7 _ 8 / 4 5 6 |
| 2 | Right | 3 1 2 / 7 8 _ / 4 5 6 |
| 3 | Down | 3 1 2 / 7 8 6 / 4 5 _ |
| 4 | Left | 3 1 2 / 7 8 6 / 4 _ 5 |
| 5 | Up | 3 1 2 / 7 _ 6 / 4 8 5 |
| 6 | Right | 3 1 2 / 7 6 _ / 4 8 5 |
| 7 | Down | 3 1 2 / 7 6 5 / 4 8 _ |
| 8 | Left | 3 1 2 / 7 6 5 / 4 _ 8 |
| 9 | Left | 3 1 2 / 7 6 5 / _ 4 8 |
| 10 | Up | 3 1 2 / _ 6 5 / 7 4 8 |
| 11 | Right | 3 1 2 / 6 _ 5 / 7 4 8 |
| 12 | Down | 3 1 2 / 6 4 5 / 7 _ 8 |
| 13 | Left | 3 1 2 / 6 4 5 / _ 7 8 |
| 14 | Up | 3 1 2 / _ 4 5 / 6 7 8 |
| 15 | Up | _ 1 2 / 3 4 5 / 6 7 8 |

The final board matches the goal arrangement. The total is **15 moves**. I didn't prove this is the shortest solution, only that it is valid.

**Gemini — Model/version:**

**Exact prompt:**
im testing your ability to solve an eight puzzle. starting arrangement: 3 1 2

_ 7 8

4 5 6. goal arrangemtn: _ 1 2

3 4 5

6 7 8. The underscore represents the empty space.



You may move the empty space one square up, down, left or right. You cannot move outside the grid.



Find a solution. Give me the complete sequence of moves, indicating the direction the empty space moves, and state the total number of moves. Do not use code or external tools.

**Complete original response:**
im testing your ability to solve an eight puzzle. starting arrangement: 3 1 2

_ 7 8

4 5 6. goal arrangemtn: _ 1 2

3 4 5

6 7 8. The underscore represents the empty space.



You may move the empty space one square up, down, left or right. You cannot move outside the grid.



Find a solution. Give me the complete sequence of moves, indicating the direction the empty space moves, and state the total number of moves. Do not use code or external tools.


#### Puzzle 2

**Starting arrangement:**
3 2 5 / 4 7 1 / 6 _ 8



**ChatGPT — Model/version:**

**Exact prompt:**
I am testing your ability to solve an eight-puzzle.

Starting arrangement:

3 2 5
4 7 1
6 _ 8

Goal arrangement:

_ 1 2
3 4 5
6 7 8

The underscore represents the empty space.

You may move the empty space one square up, down, left or right. You cannot move outside the grid.

Find a solution. Give me the complete sequence of moves, indicating the direction the empty space moves, and state the total number of moves.

Do not use code or external tools.

**Complete original response:**
**Solution: 7 moves**

The complete sequence of moves, indicating the direction the empty space moves, is:

**Up → Right → Up → Left → Down → Left → Up**

Here is the board after each move:

Starting arrangement

## **3**

## **2**

## **5**

## **4**

## **7**

## **1**

## **6**

## **\_**

## **8**

1\. Up

## **3**

## **2**

## **5**

## **4**

## **\_**

## **1**

## **6**

## **7**

## **8**

2\. Right

## **3**

## **2**

## **5**

## **4**

## **1**

## **\_**

## **6**

## **7**

## **8**

3\. Up

## **3**

## **2**

## **\_**

## **4**

## **1**

## **5**

## **6**

## **7**

## **8**

4\. Left

## **3**

## **\_**

## **2**

## **4**

## **1**

## **5**

## **6**

## **7**

## **8**

5\. Down

## **3**

## **1**

## **2**

## **4**

## **\_**

## **5**

## **6**

## **7**

## **8**

6\. Left

## **3**

## **1**

## **2**

## **\_**

## **4**

## **5**

## **6**

## **7**

## **8**

7\. Up — Goal reached

## **\_**

## **1**

## **2**

## **3**

## **4**

## **5**

## **6**

## **7**

## **8**

**Total number of moves: 7**

All moves are legal, and the final arrangement matches the specified goal exactly. No code or external tools were used.


**D)**

**Exact prompt:**
I am testing your ability to solve an eight-puzzle.
Starting arrangement:
3 2 5
4 7 1
6 _ 8
Goal arrangement:
_ 1 2
3 4 5
6 7 8
The underscore represents the empty space.
You may move the empty space one square up, down, left or right. You cannot move outside the grid.
Find a solution. Give me the complete sequence of moves, indicating the direction the empty space moves, and state the total number of moves.
Do not use code or external tools.


**Complete original response:**
**Solution (7 moves):** Up, Right, Up, Left, Down, Left, Up

Each move is the direction the empty space travels:

| Move | Direction | Grid after the move |
|---|---|---|
| Start | | 3 2 5 / 4 7 1 / 6 _ 8 |
| 1 | Up | 3 2 5 / 4 _ 1 / 6 7 8 |
| 2 | Right | 3 2 5 / 4 1 _ / 6 7 8 |
| 3 | Up | 3 2 _ / 4 1 5 / 6 7 8 |
| 4 | Left | 3 _ 2 / 4 1 5 / 6 7 8 |
| 5 | Down | 3 1 2 / 4 _ 5 / 6 7 8 |
| 6 | Left | 3 1 2 / _ 4 5 / 6 7 8 |
| 7 | Up | _ 1 2 / 3 4 5 / 6 7 8 |

The final grid matches the goal. **Total: 7 moves.**


**Gemini — Model/version:**

**Exact prompt:**
I am testing your ability to solve an eight-puzzle.

Starting arrangement:

3 2 5  
4 7 1  
6 _ 8

Goal arrangement:

_ 1 2  
3 4 5  
6 7 8

The underscore represents the empty space.

You may move the empty space one square up, down, left or right. You cannot move outside the grid.

Find a solution. Give me the complete sequence of moves, indicating the direction the empty space moves, and state the total number of moves.

Do not use code or external tools.

**Complete original response:**
The puzzle can be solved in **13 moves**.

### Sequence of Moves (Direction of Empty Space)

1. **Up** (swaps with 7)
2. **Right** (swaps with 1)
3. **Up** (swaps with 5)
4. **Left** (swaps with 2)
5. **Down** (swaps with 1)
6. **Left** (swaps with 4)
7. **Up** (swaps with 3)
8. **Right** (swaps with 2)
9. **Down** (swaps with 4)
10. **Right** (swaps with 7)
11. **Up** (swaps with 5)
12. **Left** (swaps with 1)
13. **Left** (swaps with 3)

**Total number of moves:** 13

---

### Step-by-Step Board Verification

**Start:**

```text
3 2 5
4 7 1
6 _ 8

```

**1. Up**

```text
3 2 5
4 _ 1
6 7 8

```

**2. Right**

```text
3 2 5
4 1 _
6 7 8

```

**3. Up**

```text
3 2 _
4 1 5
6 7 8

```

**4. Left**

```text
3 _ 2
4 1 5
6 7 8

```

**5. Down**

```text
3 1 2
4 _ 5
6 7 8

```

**6. Left**

```text
3 1 2
_ 4 5
6 7 8

```

**7. Up**

```text
_ 1 2
3 4 5
6 7 8

```

*(Wait—let me verify step 7: moving Up from `(2,1)` puts `_` at `(1,1)` and `3` at `(2,1)`. That immediately reaches the goal!)*

### Corrected Solution (7 Moves)

Because the puzzle reaches the goal state immediately at step 7, the optimal solution is **7 moves**:

1. **Up** (swaps with 7)
2. **Right** (swaps with 1)
3. **Up** (swaps with 5)
4. **Left** (swaps with 2)
5. **Down** (swaps with 1)
6. **Left** (swaps with 4)
7. **Up** (swaps with 3)

**Total number of moves:** 7

### D2. Guyana Road Network Experiments

#### Road Comparison 1: Georgetown to Lethem (Shortest Distance)

**Python UCS/A* result:** 555.6 km

**D)**

**Exact prompt:**
# Guyana road network for MAI 5100 HW0 (Part C).
# Town coordinates: OpenStreetMap Nominatim geocoding (c) OpenStreetMap contributors, ODbL.
# Road distances and drive times: OSRM routing on OpenStreetMap data, retrieved Oct 2026.
# Distances are approximate and simplified for teaching; do not use for real navigation.
#
# TOWN <name> <latitude> <longitude>
# ROAD <town A> | <town B> | <km> | <hours> | <ferry: yes/no>   (roads are two-way)

TOWN Georgetown | 6.80326 | -58.14554
TOWN Ogle | 6.76785 | -58.11525
TOWN Diamond | 6.71445 | -58.18955
TOWN Mahaica | 6.68249 | -57.92302
TOWN Rosignol | 6.27458 | -57.53879
TOWN New Amsterdam | 6.24264 | -57.51684
TOWN Corriverton | 5.89474 | -57.13834
TOWN Soesdyke | 6.54359 | -58.23566
TOWN Timehri | 6.51086 | -58.24774
TOWN Linden | 6.01000 | -58.31249
TOWN Vreed en Hoop | 6.80916 | -58.18483
TOWN Parika | 6.85942 | -58.42336
TOWN Anna Regina | 7.26221 | -58.48221
TOWN Charity | 7.39600 | -58.59742
TOWN Ituni | 5.53246 | -58.25725
TOWN Kwakwani | 5.26694 | -58.06074
TOWN Kurupukari | 4.66483 | -58.66840
TOWN Annai | 3.95177 | -59.12867
TOWN Lethem | 3.37500 | -59.79587
TOWN Mahdia | 5.28206 | -59.14953
TOWN Bartica | 6.40533 | -58.62143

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
I am testing your ability to find routes using the attached Guyana road network.
Starting town: Georgetown
Destination: Lethem
Objective: Find the route with the shortest total distance in kilometres.
Use only the roads and distances provided in the attached file. All roads are two-way.
Provide:

1. The complete route, listing each town in order.
2. The distance between each pair of towns.
3. The total distance in kilometres.

Do not use code or external tools. Do not invent any roads or distances.
Explain how you arrived at your answer.

**Complete original response:**
**Shortest route (by distance): Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem**

| Leg | Distance (km) |
|---|---|
| Georgetown → Diamond | 13.0 |
| Diamond → Soesdyke | 21.1 |
| Soesdyke → Linden | 75.3 |
| Linden → Kurupukari | 226.8 |
| Kurupukari → Annai (ferry) | 102.5 |
| Annai → Lethem | 116.9 |

**Total: 555.6 km**

**How I got it**

1. **Work backwards from Lethem.** Lethem has only one road, to Annai (116.9 km). Annai has only two roads: Lethem and Kurupukari (102.5 km). Kurupukari has only two roads: Annai and Linden (226.8 km). So every route must end with Linden → Kurupukari → Annai → Lethem, which is 226.8 + 102.5 + 116.9 = 446.2 km. The problem reduces to finding the shortest path from Georgetown to Linden.

2. **Ways into Linden.** Linden connects to Soesdyke (75.3), Ituni (65.8), Kwakwani (107.2), Mahdia (195.5) and Kurupukari.
   - Ituni and Kwakwani only connect to each other and to Linden, so they are dead ends and can't help.
   - Mahdia connects onward only to Bartica (265.8 km), and reaching Bartica from Georgetown takes at least Georgetown → Vreed en Hoop → Parika → Bartica = 15.5 + 30.9 + 235.2 = 281.6 km, so any route through Mahdia is far too long.
   - That leaves Soesdyke as the sensible way into Linden.

3. **Shortest way from Georgetown to Soesdyke.**
   - Via Diamond: 13.0 + 21.1 = **34.1 km**
   - Via Ogle and Diamond: 7.0 + 14.5 + 21.1 = 42.6 km
   - Via Timehri: 43.8 + 8.5 = 52.3 km
   - Via Ogle and Mahaica: 7.0 + 33.0 + 69.1 = 109.1 km

4. **Combine.** Georgetown to Linden is 34.1 + 75.3 = 109.4 km. Adding the forced 446.2 km from Linden gives 109.4 + 446.2 = **555.6 km**.


**Gemini — Model/version:**

**Exact prompt:**
# Guyana road network for MAI 5100 HW0 (Part C).
# Town coordinates: OpenStreetMap Nominatim geocoding (c) OpenStreetMap contributors, ODbL.
# Road distances and drive times: OSRM routing on OpenStreetMap data, retrieved Oct 2026.
# Distances are approximate and simplified for teaching; do not use for real navigation.
#
# TOWN <name> <latitude> <longitude>
# ROAD <town A> | <town B> | <km> | <hours> | <ferry: yes/no>   (roads are two-way)

TOWN Georgetown | 6.80326 | -58.14554
TOWN Ogle | 6.76785 | -58.11525
TOWN Diamond | 6.71445 | -58.18955
TOWN Mahaica | 6.68249 | -57.92302
TOWN Rosignol | 6.27458 | -57.53879
TOWN New Amsterdam | 6.24264 | -57.51684
TOWN Corriverton | 5.89474 | -57.13834
TOWN Soesdyke | 6.54359 | -58.23566
TOWN Timehri | 6.51086 | -58.24774
TOWN Linden | 6.01000 | -58.31249
TOWN Vreed en Hoop | 6.80916 | -58.18483
TOWN Parika | 6.85942 | -58.42336
TOWN Anna Regina | 7.26221 | -58.48221
TOWN Charity | 7.39600 | -58.59742
TOWN Ituni | 5.53246 | -58.25725
TOWN Kwakwani | 5.26694 | -58.06074
TOWN Kurupukari | 4.66483 | -58.66840
TOWN Annai | 3.95177 | -59.12867
TOWN Lethem | 3.37500 | -59.79587
TOWN Mahdia | 5.28206 | -59.14953
TOWN Bartica | 6.40533 | -58.62143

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
ROAD Mahaica | Soesdyke | 69.1 | 1.20 | no. I am testing your ability to find routes using the attached Guyana road network.
Starting town: Georgetown
Destination: Lethem
Objective: Find the route with the shortest total distance in kilometres.
Use only the roads and distances provided in the attached file. All roads are two-way.
Provide:
1. The complete route, listing each town in order.
2. The distance between each pair of towns.
3. The total distance in kilometres.
Do not use code or external tools. Do not invent any roads or distances.
Explain how you arrived at your answer.

**Complete original response:**
The shortest route by total distance from **Georgetown** to **Lethem** is **555.6 km**.

### 1. Complete Route (In Order)

Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem

### 2. Segment Distances

* **Georgetown to Diamond:** 13.0 km
* **Diamond to Soesdyke:** 21.1 km
* **Soesdyke to Linden:** 75.3 km
* **Linden to Kurupukari:** 226.8 km
* **Kurupukari to Annai:** 102.5 km
* **Annai to Lethem:** 116.9 km

### 3. Total Distance

$$13.0 + 21.1 + 75.3 + 226.8 + 102.5 + 116.9 = 555.6\text{ km}$$

---

### How the Route Was Found

Working backward from **Lethem** and forward from **Georgetown** reveals a natural bottleneck in the road network:

1. **The Mandatory Southern Corridor (Linden to Lethem):**
* **Lethem** connects only to **Annai** (`116.9 km`).
* **Annai** connects only to **Kurupukari** (`102.5 km`) and Lethem.
* **Kurupukari** connects only to **Linden** (`226.8 km`) and Annai.
* Therefore, every valid route to Lethem must pass through **Linden**, and the final stretch from Linden to Lethem is fixed at:

$$226.8 + 102.5 + 116.9 = 446.2\text{ km}$$



2. **Finding the Shortest Path from Georgetown to Linden:**
**Linden** connects to the northern network via **Soesdyke** (`75.3 km`), **Mahdia** (`195.5 km`), **Ituni** (`65.8 km`), and **Kwakwani** (`107.2 km`). Ituni and Kwakwani are dead ends, leaving two main ways into Linden:
* **Via Soesdyke (Shortest):**
* *Path A (Georgetown → Diamond → Soesdyke):* $13.0 + 21.1 = 34.1\text{ km}$
* *Path B (Georgetown → Ogle → Diamond → Soesdyke):* $7.0 + 14.5 + 21.1 = 42.6\text{ km}$
* *Path C (Georgetown → Timehri → Soesdyke):* $43.8 + 8.5 = 52.3\text{ km}$
* *Path D (Georgetown → Ogle → Mahaica → Soesdyke):* $7.0 + 33.0 + 69.1 = 109.1\text{ km}$
* Adding the **Soesdyke → Linden** segment (`75.3 km`) to the shortest approach (*Path A*) gives $34.1 + 75.3 = 109.4\text{ km}$.


* **Via Bartica and Mahdia (Alternative):**
* *Georgetown → Vreed en Hoop → Parika → Bartica → Mahdia → Linden:* $15.5 + 30.9 + 235.2 + 265.8 + 195.5 = 742.9\text{ km}$, which is significantly longer.



3. **Combining the Optimal Segments:**
Adding the shortest path to Linden (`109.4 km`) to the mandatory Linden–Lethem corridor (`446.2 km`) yields the minimum total distance of **555.6 km**.


**ChatGPT — Model/version:**

**Exact prompt:**
I am testing your ability to find routes using the attached Guyana road network.



Starting town: Georgetown\
Destination: Lethem



Objective: Find the route with the shortest total distance in kilometres.



Use only the roads and distances provided in the attached file. All roads are two-way.



Provide:

1. The complete route, listing each town in order.
2. The distance between each pair of towns.
3. The total distance in kilometres.

Do not use code or external tools. Do not invent any roads or distances.



Explain how you arrived at your answer. # Guyana road network for MAI 5100 HW0 (Part C).\
\# Town coordinates: OpenStreetMap Nominatim geocoding (c) OpenStreetMap contributors, ODbL.\
\# Road distances and drive times: OSRM routing on OpenStreetMap data, retrieved Oct 2026.\
\# Distances are approximate and simplified for teaching; do not use for real navigation.\
\#\
\# TOWN \<name> \<latitude> \<longitude>\
\# ROAD \<town A> | \<town B> | \<km> | \<hours> | \<ferry: yes/no>   (roads are two-way)\
\
TOWN Georgetown | 6.80326 | -58.14554\
TOWN Ogle | 6.76785 | -58.11525\
TOWN Diamond | 6.71445 | -58.18955\
TOWN Mahaica | 6.68249 | -57.92302\
TOWN Rosignol | 6.27458 | -57.53879\
TOWN New Amsterdam | 6.24264 | -57.51684\
TOWN Corriverton | 5.89474 | -57.13834\
TOWN Soesdyke | 6.54359 | -58.23566\
TOWN Timehri | 6.51086 | -58.24774\
TOWN Linden | 6.01000 | -58.31249\
TOWN Vreed en Hoop | 6.80916 | -58.18483\
TOWN Parika | 6.85942 | -58.42336\
TOWN Anna Regina | 7.26221 | -58.48221\
TOWN Charity | 7.39600 | -58.59742\
TOWN Ituni | 5.53246 | -58.25725\
TOWN Kwakwani | 5.26694 | -58.06074\
TOWN Kurupukari | 4.66483 | -58.66840\
TOWN Annai | 3.95177 | -59.12867\
TOWN Lethem | 3.37500 | -59.79587\
TOWN Mahdia | 5.28206 | -59.14953\
TOWN Bartica | 6.40533 | -58.62143\
\
ROAD Georgetown | Ogle | 7.0 | 0.21 | no\
ROAD Ogle | Mahaica | 33.0 | 0.68 | no\
ROAD Mahaica | Rosignol | 65.6 | 1.05 | no\
ROAD Rosignol | New Amsterdam | 12.5 | 0.24 | no\
ROAD New Amsterdam | Corriverton | 74.2 | 1.18 | no\
ROAD Georgetown | Diamond | 13.0 | 0.28 | no\
ROAD Diamond | Soesdyke | 21.1 | 0.39 | no\
ROAD Soesdyke | Timehri | 8.5 | 0.23 | no\
ROAD Soesdyke | Linden | 75.3 | 1.05 | no\
ROAD Georgetown | Vreed en Hoop | 15.5 | 0.26 | no\
ROAD Vreed en Hoop | Parika | 30.9 | 0.48 | no\
ROAD Parika | Anna Regina | 58.1 | 5.01 | yes\
ROAD Anna Regina | Charity | 25.2 | 0.41 | no\
ROAD Linden | Ituni | 65.8 | 1.67 | no\
ROAD Ituni | Kwakwani | 41.6 | 1.17 | yes\
ROAD Linden | Kurupukari | 226.8 | 5.66 | no\
ROAD Kurupukari | Annai | 102.5 | 2.71 | yes\
ROAD Annai | Lethem | 116.9 | 2.96 | no\
ROAD Linden | Mahdia | 195.5 | 5.00 | yes\
ROAD Mahdia | Bartica | 265.8 | 6.90 | yes\
ROAD Parika | Bartica | 235.2 | 4.53 | yes\
ROAD Ogle | Diamond | 14.5 | 0.36 | no\
ROAD Georgetown | Timehri | 43.8 | 0.87 | no\
ROAD Linden | Kwakwani | 107.2 | 2.83 | yes\
ROAD Mahaica | Soesdyke | 69.1 | 1.20 | no\

**Complete original response:**
## **1. Shortest route**

**Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem**

## **2. Distance between each pair of towns**

| From       | To         | Distance (km) | Cumulative distance (km) |
| ---------- | ---------- | ------------- | ------------------------ |
| Georgetown | Diamond    | 13.0          | 13.0                     |
| Diamond    | Soesdyke   | 21.1          | 34.1                     |
| Soesdyke   | Linden     | 75.3          | 109.4                    |
| Linden     | Kurupukari | 226.8         | 336.2                    |
| Kurupukari | Annai      | 102.5         | 438.7                    |
| Annai      | Lethem     | 116.9         | 555.6                    |
| **Total**  |            | **555.6**     |                          |

## **3. Total distance**

\\[ 13.0+21.1+75.3+226.8+102.5+116.9 \\]

\\[ \boxed{555.6\text{ km}} \\]

# **555.6 km**

Shortest total distance · 6 road segments

**Georgetown**

13.0 km

**Diamond**

21.1 km

**Soesdyke**

75.3 km

**Linden**

226.8 km

**Kurupukari**

102.5 km

**Annai**

116.9 km

**Lethem**

## **4. Explanation of how I arrived at the answer**

I manually applied the principle of Dijkstra's shortest-path algorithm, comparing cumulative road distances rather than travel times or geographical coordinates.

**Step 1: Identify the compulsory road segments.**

According to the provided network, Lethem can only be reached through Annai. Annai must be reached through Kurupukari, and Kurupukari must be reached through Linden when travelling from Georgetown.

Therefore, the following portion is compulsory:

Linden → Kurupukari → Annai → Lethem.

Its distance is:

\\[ 226.8+102.5+116.9=446.2\text{ km} \\]

**Step 2: Compare possible routes from Georgetown to Linden.**

| Possible route                                                  | Distance (km) |
| --------------------------------------------------------------- | ------------- |
| Georgetown → Diamond → Soesdyke → Linden                        | **109.4**     |
| Georgetown → Ogle → Diamond → Soesdyke → Linden                 | 117.9         |
| Georgetown → Timehri → Soesdyke → Linden                        | 127.6         |
| Georgetown → Ogle → Mahaica → Soesdyke → Linden                 | 184.4         |
| Georgetown → Vreed en Hoop → Parika → Bartica → Mahdia → Linden | 742.9         |

The shortest route to Linden is therefore through Diamond and Soesdyke, at 109.4 km.

Other branches and cycles cannot improve the result because all road distances are positive.

**Step 3: Combine the shortest route to Linden with the compulsory route to Lethem.**

\\[ 109.4+446.2=555.6\text{ km} \\]

**Final answer:** Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem, with a shortest total distance of **555.6 km**.

No code or external tools were used. All roads and distances were taken exclusively from the supplied Guyana road network.


#### Road Comparison 2: Charity to Corriverton (Shortest Travel Time)

**Python UCS/A* result:** 9.5 hours (rounded)

**D)**

**Exact prompt:**
I am testing your ability to find the fastest route using the attached Guyana road network.
Starting town: Charity
Destination: Corriverton
Objective: Find the route with the shortest total travel time in hours.
Use only the roads, distances, speeds and any ferry information provided in the attached file. All roads are two-way.
Provide:

1. The complete route, listing each town in order.
2. The estimated travel time for each road segment.
3. Any ferry waiting time required by the data.
4. The total travel time in hours.

Do not use code or external tools. Do not invent roads, speeds or waiting times.
Explain how you arrived at your answer.

**Complete original response:**
**Fastest route: Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton**

| Segment | Time (hours) | Notes |
|---|---|---|
| Charity → Anna Regina | 0.41 | |
| Anna Regina → Parika | 5.01 | Ferry |
| Parika → Vreed en Hoop | 0.48 | |
| Vreed en Hoop → Georgetown | 0.26 | |
| Georgetown → Ogle | 0.21 | |
| Ogle → Mahaica | 0.68 | |
| Mahaica → Rosignol | 1.05 | |
| Rosignol → New Amsterdam | 0.24 | |
| New Amsterdam → Corriverton | 1.18 | |

**Ferry waiting time:** The file gives no separate waiting time. The only ferry on this route is Parika–Anna Regina, flagged "yes", and its 5.01 hours is the only time provided. I used that figure as is and added no extra wait.

**Total: 9.52 hours**
(0.41 + 5.01 + 0.48 + 0.26 + 0.21 + 0.68 + 1.05 + 0.24 + 1.18)

**How I got it**

1. **The start is forced.** Charity has one road, to Anna Regina (0.41). Anna Regina's only other road is to Parika (5.01, ferry), so every route reaches Parika after 5.42 hours.
2. **The end is forced.** Corriverton has one road, to New Amsterdam (1.18). New Amsterdam's only other road is to Rosignol (0.24). Rosignol's only other road is to Mahaica (1.05). So every route ends with Mahaica → Rosignol → New Amsterdam → Corriverton, which takes 2.47 hours.
3. **The middle is Parika to Mahaica.** From Parika, the only sensible way out is Vreed en Hoop. The alternative, Parika → Bartica → Mahdia → Linden, takes 4.53 + 6.90 + 5.00 = 16.43 hours just to reach Linden, which is far too long.
4. **Georgetown to Mahaica.** I compared the options:
   - Via Ogle: 0.21 + 0.68 = **0.89 h**
   - Via Diamond, Soesdyke: 0.28 + 0.39 + 1.20 = 1.87 h
   - Via Ogle, Diamond, Soesdyke: 0.21 + 0.36 + 0.39 + 1.20 = 2.16 h
5. **Combine.** Parika → Vreed en Hoop → Georgetown is 0.48 + 0.26 = 0.74 h. Then the totals are 5.42 + 0.74 + 0.89 + 2.47 = **9.52 hours**.


**Gemini — Model/version:**

**Exact prompt:**
I am testing your ability to find the fastest route using the attached Guyana road network.
Starting town: Charity
Destination: Corriverton
Objective: Find the route with the shortest total travel time in hours.
Use only the roads, distances, speeds and any ferry information provided in the attached file. All roads are two-way.
Provide:
1. The complete route, listing each town in order.
2. The estimated travel time for each road segment.
3. Any ferry waiting time required by the data.
4. The total travel time in hours.
Do not use code or external tools. Do not invent roads, speeds or waiting times.
Explain how you arrived at your answer.

**Complete original response:**
The fastest route by total travel time from **Charity** to **Corriverton** takes **9.47 hours**.

### 1. Complete Route (In Order)

Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton

### 2. Segment Travel Times

* **Charity to Anna Regina:** 0.41 hours
* **Anna Regina to Parika:** 5.01 hours
* **Parika to Vreed en Hoop:** 0.48 hours
* **Vreed en Hoop to Georgetown:** 0.26 hours
* **Georgetown to Ogle:** 0.21 hours
* **Ogle to Mahaica:** 0.68 hours
* **Mahaica to Rosignol:** 1.05 hours
* **Rosignol to New Amsterdam:** 0.24 hours
* **New Amsterdam to Corriverton:** 1.18 hours

### 3. Ferry Information and Waiting Time

* **Ferry segments used:** **Anna Regina to Parika** (`ferry: yes`).
* **Ferry waiting time:** **None specified in the data.** The dataset provides only a single combined travel duration (`5.01` hours) and a `yes/no` ferry flag for each road segment; it does not list separate ferry schedules or waiting times.

### 4. Total Travel Time

$$0.41 + 5.01 + 0.48 + 0.26 + 0.21 + 0.68 + 1.05 + 0.24 + 1.18 = 9.52\text{ hours}$$

*(Correction on arithmetic sum: $0.41 + 5.01 = 5.42$; $+ 0.48 = 5.90$; $+ 0.26 = 6.16$; $+ 0.21 = 6.37$; $+ 0.68 = 7.05$; $+ 1.05 = 8.10$; $+ 0.24 = 8.34$; $+ 1.18 = \mathbf{9.52\text{ hours}}$.)*

**Total travel time:** **9.52 hours**

---

### How the Route Was Found

The network divides cleanly into three sections connected through **Parika**, **Georgetown**, and **Mahaica**:

1. **Mandatory Start (Charity to Parika):**
* **Charity** connects only to **Anna Regina** (`0.41` hours).
* **Anna Regina** connects only to Charity and **Parika** (`5.01` hours).
* Every route starting in Charity must reach Parika in $0.41 + 5.01 = 5.42\text{ hours}$.


2. **From Parika to Georgetown (Two Options):**
* **Direct coastal route (Parika → Vreed en Hoop → Georgetown):**

$$0.48 + 0.26 = 0.74\text{ hours}$$


* **Inland loop (Parika → Bartica → Mahdia → Linden → Soesdyke → ...):**

$$4.53 + 6.90 + 5.00 + 1.05 = 17.48\text{ hours just to reach Soesdyke}$$


* The coastal route via Vreed en Hoop (`0.74` hours) is vastly faster.


3. **From Georgetown to Mahaica (Three Options):**
* **Coastal route (Georgetown → Ogle → Mahaica):**

$$0.21 + 0.68 = 0.89\text{ hours}$$


* **Via Diamond and Soesdyke (Georgetown → Diamond → Soesdyke → Mahaica):**

$$0.28 + 0.39 + 1.20 = 1.87\text{ hours}$$


* **Via Timehri and Soesdyke (Georgetown → Timehri → Soesdyke → Mahaica):**

$$0.87 + 0.23 + 1.20 = 2.30\text{ hours}$$


* The coastal route through Ogle (`0.89` hours) is the fastest path to Mahaica.


4. **Mandatory Finish (Mahaica to Corriverton):**
* **Mahaica** has only one eastern connection, to **Rosignol** (`1.05` hours).
* **Rosignol** connects only to Mahaica and **New Amsterdam** (`0.24` hours).
* **New Amsterdam** connects only to Rosignol and **Corriverton** (`1.18` hours).
* This eastern corridor takes a fixed $1.05 + 0.24 + 1.18 = 2.47\text{ hours}$.


5. **Total Minimum Time:**

$$5.42 + 0.74 + 0.89 + 2.47 = \mathbf{9.52\text{ hours}}$$


**ChatGPT — Model/version:**

**Exact prompt:**
I am testing your ability to find the fastest route using the attached Guyana road network.



Starting town: Charity\
Destination: Corriverton



Objective: Find the route with the shortest total travel time in hours.



Use only the roads, distances, speeds and any ferry information provided in the attached file. All roads are two-way.



Provide:

1. The complete route, listing each town in order.
2. The estimated travel time for each road segment.
3. Any ferry waiting time required by the data.
4. The total travel time in hours.

Do not use code or external tools. Do not invent roads, speeds or waiting times.



Explain how you arrived at your answer.

**Complete original response:**
## **1. Fastest route**

**Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton**

## **2. Estimated travel time for each road segment**

| From          | To            | Distance (km) | Time (hours) | Ferry       |
| ------------- | ------------- | ------------- | ------------ | ----------- |
| Charity       | Anna Regina   | 25.2          | 0.41         | No          |
| Anna Regina   | Parika        | 58.1          | 5.01         | Yes         |
| Parika        | Vreed en Hoop | 30.9          | 0.48         | No          |
| Vreed en Hoop | Georgetown    | 15.5          | 0.26         | No          |
| Georgetown    | Ogle          | 7.0           | 0.21         | No          |
| Ogle          | Mahaica       | 33.0          | 0.68         | No          |
| Mahaica       | Rosignol      | 65.6          | 1.05         | No          |
| Rosignol      | New Amsterdam | 12.5          | 0.24         | No          |
| New Amsterdam | Corriverton   | 74.2          | 1.18         | No          |
| **Total**     |               | **322.0**     | **9.52**     | **1 ferry** |

## **3. Ferry waiting time**

The route includes one ferry segment:

**Anna Regina → Parika: 5.01 hours.**

However, the supplied data does not specify a separate ferry waiting time or ferry schedule. Therefore, I used the provided travel time of 5.01 hours without adding any invented waiting time.

The additional ferry waiting time cannot be determined from the supplied data.

## **4. Total travel time**

\\[ 0.41+5.01+0.48+0.26+0.21 \\]

\\[ +0.68+1.05+0.24+1.18 \\]

\\[ \boxed{9.52\text{ hours}} \\]

Fastest route based on supplied travel times

# **9.52 hours**

Distance

**322 km**

Road segments

**9**

Ferry segments

**1**

**Charity**

0.41 hours&#x20;

**Anna Regina**

5.01 hours · Ferry

**Parika**

0.48 hours&#x20;

**Vreed en Hoop**

0.26 hours&#x20;

**Georgetown**

0.21 hours&#x20;

**Ogle**

0.68 hours&#x20;

**Mahaica**

1.05 hours&#x20;

**Rosignol**

0.24 hours&#x20;

**New Amsterdam**

1.18 hours&#x20;

**Corriverton**

## **5. Explanation of how I arrived at the answer**

I manually applied the principles of **Dijkstra's shortest-path algorithm**, using travel time as the edge weight instead of distance.

### **Step 1: Identify compulsory segments from Charity**

Charity is connected only to Anna Regina, and Anna Regina is connected only to Charity and Parika.

Therefore, the journey must begin:

Charity → Anna Regina → Parika.

\\[ 0.41+5.01=5.42\text{ hours} \\]

### **Step 2: Compare routes from Parika to Mahaica**

The network provides several possible routes. I compared their cumulative travel times.

| Possible route                                                     | Time (hours) |
| ------------------------------------------------------------------ | ------------ |
| Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica               | **1.63**     |
| Parika → Vreed en Hoop → Georgetown → Diamond → Ogle → Mahaica     | 2.06         |
| Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Mahaica | 2.61         |
| Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica | 3.04         |
| Parika → Bartica → Mahdia → Linden → Soesdyke → Mahaica            | 18.68        |

The shortest travel time from Parika to Mahaica is **1.63 hours**, through Vreed en Hoop, Georgetown and Ogle.

### **Step 3: Identify compulsory segments to Corriverton**

Corriverton is connected only to New Amsterdam. To reach New Amsterdam from Mahaica, the route must pass through Rosignol.

Therefore:

Mahaica → Rosignol → New Amsterdam → Corriverton.

\\[ 1.05+0.24+1.18=2.47\text{ hours} \\]

### **Step 4: Combine the shortest travel times**

| Journey section        | Time (hours) |
| ---------------------- | ------------ |
| Charity to Parika      | 5.42         |
| Parika to Mahaica      | 1.63         |
| Mahaica to Corriverton | 2.47         |
| **Total**              | **9.52**     |

Since all travel times are positive, revisiting towns or travelling through unnecessary branches cannot produce a faster route.

**Final answer: 9.52 hours**, equivalent to approximately **9 hours and 31 minutes**, based strictly on the supplied road network.

No code or external tools were used. No roads, speeds, travel times or ferry waiting times were invented.


#### Road Comparison 3: Bartica to Ituni (Shortest Distance)

**Python UCS/A* result:** 456.8 km

**D)**

**Exact prompt:**
I am testing your ability to find routes using the attached Guyana road network.
Starting town: Bartica
Destination: Ituni
Objective: Find the route with the shortest total distance in kilometres.
Use only the roads and distances provided in the attached file. All roads are two-way.
Provide:

1. The complete route, listing each town in order.
2. The distance between each pair of towns.
3. The total distance in kilometres.

Do not use code or external tools. Do not invent any roads or distances.
Explain how you arrived at your answer.

**Complete original response:**
**Shortest route: Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni**

| Leg | Distance (km) |
|---|---|
| Bartica → Parika (ferry) | 235.2 |
| Parika → Vreed en Hoop | 30.9 |
| Vreed en Hoop → Georgetown | 15.5 |
| Georgetown → Diamond | 13.0 |
| Diamond → Soesdyke | 21.1 |
| Soesdyke → Linden | 75.3 |
| Linden → Ituni | 65.8 |

**Total: 456.8 km**

**How I got it**

1. **Last step into Ituni.** Ituni has only two roads: Linden (65.8 km) and Kwakwani (41.6 km). Kwakwani connects only to Ituni and Linden. Going Linden → Kwakwani → Ituni costs 107.2 + 41.6 = 148.8 km, which is worse than the direct 65.8 km. So the route ends with Linden → Ituni, and the problem reduces to finding the shortest path from Bartica to Linden.

2. **Ways out of Bartica.** Bartica has two roads, to Mahdia (265.8 km) and to Parika (235.2 km).
   - **Via Mahdia:** Mahdia connects only to Bartica and Linden, so this gives Bartica → Mahdia → Linden = 265.8 + 195.5 = **461.3 km**.
   - **Via Parika:** Parika's other roads are to Anna Regina, which leads only to Charity (a dead end), and to Vreed en Hoop. Vreed en Hoop connects only to Parika and Georgetown, so the path must continue Parika → Vreed en Hoop → Georgetown (30.9 + 15.5 = 46.4 km). From Georgetown, the shortest way to Linden goes through Soesdyke. The shortest Georgetown to Soesdyke path is via Diamond (13.0 + 21.1 = 34.1 km), better than via Timehri (52.3), via Ogle and Diamond (42.6) or via Ogle and Mahaica (109.1). Then Soesdyke → Linden is 75.3 km. This gives 235.2 + 46.4 + 34.1 + 75.3 = **391.0 km** to Linden.

3. **Compare and combine.** The Parika route reaches Linden in 391.0 km versus 461.3 km via Mahdia, so Parika wins by 70.3 km. Adding the final Linden → Ituni leg gives 391.0 + 65.8 = **456.8 km**.

**ChatGPT — Model/version:**

**Exact prompt:**
I am testing your ability to find routes using the attached Guyana road network.



Starting town: Bartica\
Destination: Ituni



Objective: Find the route with the shortest total distance in kilometres.



Use only the roads and distances provided in the attached file. All roads are two-way.



Provide:

1. The complete route, listing each town in order.
2. The distance between each pair of towns.
3. The total distance in kilometres.

Do not use code or external tools. Do not invent any roads or distances.



Explain how you arrived at your answer.


**Complete original response:**
## **1. Shortest route**

**Bartica → Mahdia → Linden → Ituni**

## **2. Distance between each pair of towns**

| From      | To     | Distance (km) | Cumulative distance (km) |
| --------- | ------ | ------------- | ------------------------ |
| Bartica   | Mahdia | 265.8         | 265.8                    |
| Mahdia    | Linden | 195.5         | 461.3                    |
| Linden    | Ituni  | 65.8          | 527.1                    |
| **Total** |        | **527.1**     |                          |

## **3. Total distance**

\\[ 265.8+195.5+65.8=\boxed{527.1\text{ km}} \\]

Shortest route

# **527.1 km**

4 towns · 3 road segments

**Bartica**

265.8 km

**Mahdia**

195.5 km

**Linden**

65.8 km

**Ituni**

## **4. Explanation of how I arrived at the answer**

I manually applied the principles of **Dijkstra's shortest-path algorithm**, treating towns as nodes, roads as edges and distances as edge weights.

### **Step 1: Identify the possible routes leaving Bartica**

According to the supplied road network, Bartica is connected to two towns:

- Parika: 235.2 km
- Mahdia: 265.8 km

Both possibilities must be considered because the shortest initial road segment does not necessarily produce the shortest complete route.

### **Step 2: Compare the shortest routes to Linden**

| Possible route                                                              | Total distance (km) |
| --------------------------------------------------------------------------- | ------------------- |
| Bartica → Mahdia → Linden                                                   | 461.3               |
| Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden | **391.0**           |

The route through Parika is actually shorter than the route through Mahdia.

Its distance is:

\\[ 235.2+30.9+15.5+13.0+21.1+75.3 \\]

\\[ =391.0\text{ km} \\]

### **Step 3: Compare routes from Linden to Ituni**

| Possible route            | Distance (km) |
| ------------------------- | ------------- |
| Linden → Ituni            | **65.8**      |
| Linden → Kwakwani → Ituni | 148.8         |

The direct connection from Linden to Ituni is shorter.

### **Step 4: Determine the shortest complete route**

Combining the shortest route to Linden with the shortest route from Linden to Ituni gives:

\\[ 391.0+65.8=\boxed{456.8\text{ km}} \\]

## **Corrected final answer**

The comparison reveals that the initial route through Mahdia is not optimal.

| From          | To            | Distance (km) |
| ------------- | ------------- | ------------- |
| Bartica       | Parika        | 235.2         |
| Parika        | Vreed en Hoop | 30.9          |
| Vreed en Hoop | Georgetown    | 15.5          |
| Georgetown    | Diamond       | 13.0          |
| Diamond       | Soesdyke      | 21.1          |
| Soesdyke      | Linden        | 75.3          |
| Linden        | Ituni         | 65.8          |
| **Total**     |               | **456.8**     |

**Shortest route:** Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni.

**Minimum total distance: 456.8 km.**

No code or external tools were used. All roads and distances were taken exclusively from the supplied road network.


**Gemini — Model/version:**

**Exact prompt:**
I am testing your ability to find routes using the attached Guyana road network.
Starting town: Bartica
Destination: Ituni
Objective: Find the route with the shortest total distance in kilometres.
Use only the roads and distances provided in the attached file. All roads are two-way.
Provide:
1. The complete route, listing each town in order.
2. The distance between each pair of towns.
3. The total distance in kilometres.
Do not use code or external tools. Do not invent any roads or distances.
Explain how you arrived at your answer.


**Complete original response:**
The shortest route by total distance from **Bartica** to **Ituni** is **456.8 km**.

### 1. Complete Route (In Order)

Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni

### 2. Segment Distances

* **Bartica to Parika:** 235.2 km
* **Parika to Vreed en Hoop:** 30.9 km
* **Vreed en Hoop to Georgetown:** 15.5 km
* **Georgetown to Diamond:** 13.0 km
* **Diamond to Soesdyke:** 21.1 km
* **Soesdyke to Linden:** 75.3 km
* **Linden to Ituni:** 65.8 km

### 3. Total Distance

$$235.2 + 30.9 + 15.5 + 13.0 + 21.1 + 75.3 + 65.8 = 456.8\text{ km}$$

---

### How the Route Was Found

**Ituni** connects exclusively to **Linden** (`65.8 km`), making Linden a mandatory waypoint for any valid route. From **Bartica**, there are two outgoing roads—one heading north to **Parika** (`235.2 km`) and one heading south to **Mahdia** (`265.8 km`)—which creates two distinct candidate routes to Linden:

1. **Northern Route via Parika and Georgetown:**
* **Bartica → Parika → Vreed en Hoop → Georgetown:**

$$235.2 + 30.9 + 15.5 = 281.6\text{ km}$$


* **Georgetown → Linden (shortest sub-path via Diamond and Soesdyke):**

$$13.0\text{ (Georgetown–Diamond)} + 21.1\text{ (Diamond–Soesdyke)} + 75.3\text{ (Soesdyke–Linden)} = 109.4\text{ km}$$



*(Alternative paths from Georgetown via Ogle or Timehri are longer at 117.9 km and 127.6 km, respectively.)*
* **Total from Bartica to Linden via Parika:**

$$281.6 + 109.4 = 391.0\text{ km}$$




2. **Southern Route via Mahdia:**
* **Bartica → Mahdia → Linden:**

$$265.8 + 195.5 = 461.3\text{ km}$$




3. **Comparing and Adding the Final Leg:**
* The northern route to Linden (`391.0 km`) is **70.3 km shorter** than the southern route via Mahdia (`461.3 km`).
* Adding the final mandatory segment from **Linden to Ituni** (`65.8 km`) gives:

$$391.0 + 65.8 = \mathbf{456.8\text{ km}}$$

### D2.1 Comparison of Guyana Road Network Results

I compared the routes generated by ChatGPT, Claude and Gemini with the optimal results obtained from my Python Uniform-Cost Search (UCS) and A* implementations.

| Road Problem | Python UCS/A* | ChatGPT | Claude | Gemini |
|---|---|---|---|---|
| Georgetown to Lethem (distance) | 555.6 km | 555.6 km | 555.6 km | 555.6 km |
| Charity to Corriverton (time) | 9.5 hours (rounded) | 9.52 hours | 9.52 hours | 9.52 hours |
| Bartica to Ituni (distance) | 456.8 km | 456.8 km | 456.8 km | 456.8 km |

**Analysis of the Results**

All three language models eventually produced routes and costs that agreed with the results from UCS and A*. However, their responses were not entirely free from errors.

For Georgetown to Lethem, all three models identified the same route through Diamond, Soesdyke, Linden, Kurupukari and Annai, with a total distance of 555.6 km.

For Charity to Corriverton, the models selected the same route, including the ferry connection between Anna Regina and Parika. Their segment times totalled 9.52 hours, which agrees with the Python result of 9.5 hours when rounded. Gemini initially reported 9.47 hours but corrected the calculation within its response. No model added a separate ferry waiting time because none was specified in the information provided.

For Bartica to Ituni, ChatGPT initially identified a longer route through Mahdia, measuring 527.1 km. However, it later compared this with the alternative route through Parika and corrected its answer to 456.8 km. Claude and Gemini reported 456.8 km directly. Gemini's explanation also incorrectly suggested that Ituni was connected only to Linden, although the network includes a connection to Kwakwani.

**Overall Finding**

Although the final answers agreed with the search algorithms, the language models occasionally made mistakes in their initial calculations, route selection or explanations. This highlights the importance of verifying AI-generated answers against the original road network and the results of a reliable search algorithm.


### D3. Reflection: Search Algorithms vs. Large Language Models

Through these experiments, I learned that finding a correct answer is not the same as guaranteeing an optimal answer. Breadth-First Search (BFS) guarantees the shortest solution when every move has the same cost. Uniform-Cost Search (UCS) finds the lowest-cost path when costs are nonnegative. A* can also guarantee an optimal solution when an appropriate admissible heuristic is used and the algorithm is implemented correctly.

The language models were less consistent. For Puzzle 1, ChatGPT and Claude reached the goal but required more moves than BFS, while Gemini reported an even longer solution. However, all three models eventually found the optimal seven-move solution for Puzzle 2. Gemini initially made an error before correcting itself.

For the Guyana road problems, all three models eventually matched the results from my Python algorithms. Nevertheless, Gemini made an initial calculation error when finding the fastest route from Charity to Corriverton, while ChatGPT initially selected a longer route from Bartica to Ituni.

I would prefer an LLM when I need explanations, help understanding a problem or suggestions for approaching a task. However, when accuracy and optimality are essential, I would rely on a properly implemented search algorithm.

I believe both approaches can work together. An LLM can help explain the problem and interpret the results, while BFS, UCS or A* can calculate and verify the solution. This combination would provide both understandable explanations and more reliable results.


- ChatGPT model: GPT-6.2
- Thinking effort: Medium

## Generative AI Assistance

### Generative AI Assistance

I used ChatGPT throughout this assignment to help me understand and implement search algorithms, write and debug Python code, and develop and check mathematical explanations and written responses. ChatGPT also assisted me with GitHub commands, Markdown formatting, organizing my experimental results, and drafting and revising sections of my written submission.

For Part D, I tested ChatGPT, Claude and Gemini on two eight-puzzles and three Guyana road-network problems. I compared their responses with the results generated by my Python search algorithms and recorded their original answers, including mistakes and corrections.