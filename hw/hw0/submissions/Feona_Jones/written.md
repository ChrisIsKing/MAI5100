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


## Generative AI Assistance

I used ChatGPT throughout this assignment to support my understanding and implementation of the search algorithms, assist with Python coding and debugging, and help develop and check the mathematical workings and written responses. I also used it for guidance with GitHub and Markdown formatting. I reviewed the work and created the state-space diagram using Microsoft Word.