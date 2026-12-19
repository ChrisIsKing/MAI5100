# HW0 Written Answers

**Name: Cassie Beaton**
**Student ID: 1031329**

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1. Please find picture of drawing at (images/b1_state_space.jpeg)

2. BFS: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 
   Depth-limited, limit 3: 1, 2, 4, 8, 9, 5, 10, 11 
   Iterative deepening:
        when limit is 0: 1 
        when limit is 1: 1, 2, 3 
        when limit is 2: 1, 2, 4, 5, 3, 6, 7 
        when limit is 3: 1, 2, 4, 8, 9, 5, 10, 11 
3. Bidirectional search would work very well for this problem because every node has exactly one parent. so a forward search starts at 1 and branches into two children while a backward search starts at 11 and follows its parent up at each step. The branching factor for forward would then be 2 and for backward the branching factor is 1. 

4. Steps to solution without a search:
    a. convert goal state value (g) to binary, dropping the first 1
    b. next let every remaining bit represent a direcion (0 for left and 1 for right)
    c. this resulting sequence gives the directions for the solution path
    E.g. where goal(g) = 11
         11 = 1011 (in binary) 
            = 011  (dropping the leading 1)
        011 = left, right, right

   In algirithm form: 
    ```
    SOLVE(g):
        bits ← BINARY(g)                # e.g. 11 → "1011"
        bits ← bits without first bit   # "011"
        path ← empty list
        for each bit b in bits:
            if b = 0: append Left to path
            else:     append Right to path
        return path
    ```
    This demonstrates that a good problem formulation can eliminate the need for searching since we can use the mathematical structure of the problem to calculate the solution  

### B2. Problem formulation and heuristics

1. A state says which square each of the n (distinguishable) vehicles occupies, and no two may share a square. SO placing vehicles one at a time gives: 
                n² * (n²−1) * (n²−2) ··· (n²−n+1) = (n²)! / (n²−n)!  approx. n2n for large n  
E.g.
    n = 3 gives 9 * 8 * 7 = 504 states 

2. Each vehicle has five possible actions: up, down, left, right or stay in place. Since all n vehicles can act simultaneously, the maximum branching factor is b(n) = 5^n

3.The Manhattan distance measures the number of horizontal and vertical squares a vehicle must travel to reach its destination. It starts at (x, y) and its target is (n − i + 1, n). a single vehicle moves at most one square per step, so each step reduces the Manhattan distance by at most 1. That means it needs at least:
                                            hi(x, y) = |x − (n−i+1)| + |y − n|

4. Which heuristics are admissible for moving all vehicles:
   a. SUM: Not Admissible. the cost is counted in time steps, and all vehicles move together in one step. E.g. if each vehicle is one square below its goal, all of them can move up in a single step, so the true cost is still 1. The sum heuristic adds up work done at the same time as if it were done one after another, so it overestimates the number of moves required. 

   b. MAX: Not Admissible: max is essentially saying the slowest vehicle needs at least h_max steps. But that only works if every vehicle moves at most 1 square per step. But a hop moves a vehicle 2 squares in one step, so a vehicle can beat its own Manhattan distance also makign this inadmissible.

   c. MIN: Admissible. To show how:
                    
      Let the work (W) be the total number of squares moved by all vehicles over the whole solution. Every vehicle must cover at least its own Manhattan distance, so 
                        
                        W ≥ Σ hi ≥ n * min hi
      
      In one step, the total squares moved across all vehicles is at most n. An ordinary move covers 1 square and a stay covers 0. A hop covers 2, but it needs a vehicle that stays (0), and each staying vehicle can be hopped over by at most one vehicle. So every 2 is paired with a 0, and the average stays ≤ 1 per vehicle. Therefore the number of steps is 
                        
                        ≥ W / n ≥ min hi

### B3. Proofs about heuristics

1. A heuristic is consistent when the estimated cost of reaching the goal from a node is no greater than the cost of moving to the next node plus the estimated cost from that next node to the goal. We are also told that the heuristic value at the goal is zero because we have already reached our destination. To prove that a heuristic is admissible, we need to show that it never overestimates the actual cheapest cost of reaching the goal. Imagine travelling from a starting node to the goal through several other nodes. Because the heuristic is consistent, its estimated cost at each node cannot be greater than the cost of moving to the next node plus the estimated cost from there. We can apply this rule repeatedly along the entire path until we reach the goal. Since the heuristic value at the goal is zero, what remains is that the heuristic estimate at the starting node cannot be greater than the total actual cost of travelling along that path. This is true for every possible path to the goal, including the cheapest path. Therefore the heuristic can never overestimate the actual optimal cost. Hence, a consistent heuristic with a value of zero at the goal is admissible.

   **Proof in equations form (from GPT):**

   Consider a path from n to the goal:
                        n=n_0,n_1,\ldots,n_k=goal
   By consistency:
                        h(n_0)\leq c(n_0,n_1)+h(n_1)

   Applying consistency repeatedly:
                        
                        h(n_0)\leq c(n_0,n_1)+c(n_1,n_2)+\cdots+c(n_{k-1},n_k)+h(n_k)

  Since the heuristic at the goal is zero:
                        
                        h(n)\leq\sum_{i=0}^{k-1}c(n_i,n_{i+1})

  This applies to every path to the goal, including the optimal path. Therefore:

                        h(n)\leq h^*(n)

Hence, a consistent heuristic with \(h(goal)=0\) is admissible.
   
2. Max is admissible because for any n: h1(n) ≤ h*(n) and h2(n) ≤ h*(n) 
   Max(h1(n), h2(n)) equals one of those two values so it is also ≤ h*(n)

   Sum is not admissible because the two heuristics may account for the same cost and end up counting it twice. Counter example for this:
   E.g. The optimal cost from the start to the goal is 5
            
            h_1(n)=5
            h_2(n)=5

   Both heuristics are individually admissible because neither exceeds the actual optimal cost. However:

            h(n)=5+5=10
   Since:
            10>5

   The combined heuristic overestimates the actual cost

3. Lets imagine that there is a node on the cheapest possible path to the goal that has not yet been explored and call this node n. Because our heuristic h is admissible it never overestimates the remaining cost. Therefore the estimated cost from this node to the goal cannot be greater than the actual cheapest remaining cost. If we add the cost already travelled to the estimated remaining cost, the result cannot be greater than the total cost of the optimal solution.

                                    h(n^*)\leq h^*(n^*) and g(n^*)+h(n^*)\leq C^*


Weighted A* multiplies the heuristic estimate by a weight greater than 1. This makes the estimated remaining cost larger, but we can still show that the weighted evaluation value cannot exceed the weight multiplied by the optimal solution cost.

                                    f(n^*)=g(n^*)+wh(n^*)
                                    f(n^*)\leq w[g(n^*)+h(n^*)]

Weighted A* always selects the node with the lowest evaluation value from the available nodes.

                                    f(n^*)\leq wC^*

Eventually, it selects the goal. At the goal, the heuristic is zero because there is no remaining distance to travel. So the evaluation value at the goal is simply the actual cost of the solution found = C

                                    f(goal)=g(goal)=C

Since the goal was selected before any other available node with a lower evaluation value its cost cannot be greater than the evaluation value of the node on the optimal path
                                    C\leq f(n^*)\leq wC^*

                                    C\leq wC^*

Why would someone accept a suboptimal answer: a user may prefer a faster solution over spending additional computational resources searching for the optimal solution. E.g. in real-time navigation or emergency response, finding a reasonably good route quickly may be more valuable than spending additional time finding the absolute shortest route.

### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

| Town | h (km) |
|---|---|
| | |

**BFS** (expansion order, fringe at each step):

**UCS** (expansion order, fringe and g at each step):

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
Finished at 23:05:04

Provisional grades
==================
Question q1: 3/3 
Question q2: 3/3 
Question q3: 3/3 
Question q4: 3/3 
Question q5: 3/3 
Question q6: 2/3 
Question q7: 5/4 
Question q8: 0/3 
Question q9: 4/4 
Question q10: 4/4 
------------------
Total: 30/33

Your grades are NOT yet registered.  To register your grades, make sure
to follow your instructor's guidelines to receive credit on your project.
```

### Heuristic for the "hours" cost mode

Explain the speed you divide by and why it guarantees admissibility: 

### C3.1 Results table

| Start → Goal | Mode | Algorithm | Cost | Expanded | ms | Route |
|---|---|---|---|---|---|---|
| Georgetown → Lethem | km | BFS | 555.6 | 20 | 0.10 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | DFS | 573.8 | 20 | 0.07 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | UCS | 555.6 | 20 | 0.10 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | Greedy | 573.8 | 6 | 0.13 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | A* | 555.6 | 16 | 0.16 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Charity → Corriverton | hours | BFS | 9.5 | 20 | 0.09 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | DFS | 26.6 | 15 | 0.07 | Charity → Anna Regina → Parika → Bartica → Mahdia → Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | UCS | 9.5 | 13 | 0.08 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | Greedy | 10.9 | 10 | 0.18 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | A* | 9.5 | 12 | 0.15 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Georgetown → Lethem | hours | BFS | 13.1 | 20 | 0.09 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | DFS | 13.5 | 20 | 0.10 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | UCS | 13.1 | 20 | 0.22 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | Greedy | 13.5 | 6 | 0.26 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | A* | 13.1 | 20 | 0.21 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Parika → Bartica | hours | BFS | 4.5 | 3 | 0.05 | Parika → Bartica |
| Parika → Bartica | hours | DFS | 4.5 | 1 | 0.02 | Parika → Bartica |
| Parika → Bartica | hours | UCS | 4.5 | 13 | 0.08 | Parika → Bartica |
| Parika → Bartica | hours | Greedy | 4.5 | 1 | 0.09 | Parika → Bartica |
| Parika → Bartica | hours | A* | 4.5 | 10 | 0.18 | Parika → Bartica |

### C3.2 Analysis


### C3.3 Formulation critique
Things real travel in Guyana depends on that this model ignores:
a. Ferry schedules: ferry boats run on schedules in Guyana, so the actual time to cross depends on when you arrive and whether to miss or have to wait on the next boat. The model treats every crossing as a fixed 4–5 hours whenever you turn up which would not work realistically.

b. Rainy weather road conditions: the Linden – Lethem road in guyana is made of dirt so in the rainy season traversing it becomes very slow or sometimes completely impassable for some vehicles so the same road can take twice as long or be closed altogether.
---

## Part D: Search vs. LLMs

### D1. Transcripts

For each instance: model and version, exact prompt, full response.

#### Instance 1
| Model and Version | Exact Prompt | Full Response |
| ChatGPT-6 | Here is a road network in Guyana. Every road is two-way. Each line gives a road, its length in km, its 
travel time in hours, and whether it includes a ferry crossing.
Georgetown - Ogle: 7.0 km, 0.21 hours
Ogle - Mahaica: 33.0 km, 0.68 hours
Mahaica - Rosignol: 65.6 km, 1.05 hours
Rosignol - New Amsterdam: 12.5 km, 0.24 hours
New Amsterdam - Corriverton: 74.2 km, 1.18 hours
Georgetown - Diamond: 13.0 km, 0.28 hours
Diamond - Soesdyke: 21.1 km, 0.39 hours
Soesdyke - Timehri: 8.5 km, 0.23 hours
Soesdyke - Linden: 75.3 km, 1.05 hours
Georgetown - Vreed en Hoop: 15.5 km, 0.26 hours
Vreed en Hoop - Parika: 30.9 km, 0.48 hours
Parika - Anna Regina: 58.1 km, 5.01 hours (ferry)
Anna Regina - Charity: 25.2 km, 0.41 hours
Linden - Ituni: 65.8 km, 1.67 hours
Ituni - Kwakwani: 41.6 km, 1.17 hours (ferry)
Linden - Kurupukari: 226.8 km, 5.66 hours
Kurupukari - Annai: 102.5 km, 2.71 hours (ferry)
Annai - Lethem: 116.9 km, 2.96 hours
Linden - Mahdia: 195.5 km, 5.00 hours (ferry)
Mahdia - Bartica: 265.8 km, 6.90 hours (ferry)
Parika - Bartica: 235.2 km, 4.53 hours (ferry)
Ogle - Diamond: 14.5 km, 0.36 hours
Georgetown - Timehri: 43.8 km, 0.87 hours
Linden - Kwakwani: 107.2 km, 2.83 hours (ferry)
Mahaica - Soesdyke: 69.1 km, 1.20 hours
Using ONLY these roads, find the route from Georgetown → Lethem 
with the smallest total distance in km. List every town on the route in order, and give the total km.| The shortest-distance route from Georgetown to Lethem is:
1. Georgetown → Diamond: 13.0 km
2. Diamond → Soesdyke: 21.1 km
3. Soesdyke → Linden: 75.3 km
4. Linden → Kurupukari: 226.8 km
5. Kurupukari → Annai: 102.5 km
6. Annai → Lethem: 116.9 km
Total distance:
\[
13.0+21.1+75.3+226.8+102.5+116.9
=\boxed{555.6\text{ km}}
\]
Shortest route: Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem.

This route uses only the roads provided and accounts for distance, not travel time.|

#### Instance 2
| Model and Version | Exact Prompt | Full Response |
|ChatGPT-6  |Here is a road network in Guyana. Every road is two-way. Each line gives a road, its length in km, its 
travel time in hours, and whether it includes a ferry crossing.
Georgetown - Ogle: 7.0 km, 0.21 hours
Ogle - Mahaica: 33.0 km, 0.68 hours
Mahaica - Rosignol: 65.6 km, 1.05 hours
Rosignol - New Amsterdam: 12.5 km, 0.24 hours
New Amsterdam - Corriverton: 74.2 km, 1.18 hours
Georgetown - Diamond: 13.0 km, 0.28 hours
Diamond - Soesdyke: 21.1 km, 0.39 hours
Soesdyke - Timehri: 8.5 km, 0.23 hours
Soesdyke - Linden: 75.3 km, 1.05 hours
Georgetown - Vreed en Hoop: 15.5 km, 0.26 hours
Vreed en Hoop - Parika: 30.9 km, 0.48 hours
Parika - Anna Regina: 58.1 km, 5.01 hours (ferry)
Anna Regina - Charity: 25.2 km, 0.41 hours
Linden - Ituni: 65.8 km, 1.67 hours
Ituni - Kwakwani: 41.6 km, 1.17 hours (ferry)
Linden - Kurupukari: 226.8 km, 5.66 hours
Kurupukari - Annai: 102.5 km, 2.71 hours (ferry)
Annai - Lethem: 116.9 km, 2.96 hours
Linden - Mahdia: 195.5 km, 5.00 hours (ferry)
Mahdia - Bartica: 265.8 km, 6.90 hours (ferry)
Parika - Bartica: 235.2 km, 4.53 hours (ferry)
Ogle - Diamond: 14.5 km, 0.36 hours
Georgetown - Timehri: 43.8 km, 0.87 hours
Linden - Kwakwani: 107.2 km, 2.83 hours (ferry)
Mahaica - Soesdyke: 69.1 km, 1.20 hours
Using ONLY these roads, find the route from Charity → Corriverton 
with the smallest total distance in km. List every town on the route in order and give the total hours.  |The shortest-distance route from Charity to Corriverton is:

Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton
Road	Distance (km)	Time (hours)
Charity – Anna Regina	25.2	0.41
Anna Regina – Parika	58.1	5.01
Parika – Vreed en Hoop	30.9	0.48
Vreed en Hoop – Georgetown	15.5	0.26
Georgetown – Ogle	7.0	0.21
Ogle – Mahaica	33.0	0.68
Mahaica – Rosignol	65.6	1.05
Rosignol – New Amsterdam	12.5	0.24
New Amsterdam – Corriverton	74.2	1.18
TOTAL	322.0 km	9.52 hours

Final Answer
322.0 km
Shortest total distance

9.52 hrs
Total travel time

Important: The Anna Regina–Parika road includes a ferry crossing, and its 5.01 hours is included in the total travel time.  |

#### Instance 3
| Model and Version | Exact Prompt | Full Response |
|ChatGPT-6 |Here is a road network in Guyana. Every road is two-way. Each line gives a road, its length in km, its 
travel time in hours, and whether it includes a ferry crossing.
Georgetown - Ogle: 7.0 km, 0.21 hours
Ogle - Mahaica: 33.0 km, 0.68 hours
Mahaica - Rosignol: 65.6 km, 1.05 hours
Rosignol - New Amsterdam: 12.5 km, 0.24 hours
New Amsterdam - Corriverton: 74.2 km, 1.18 hours
Georgetown - Diamond: 13.0 km, 0.28 hours
Diamond - Soesdyke: 21.1 km, 0.39 hours
Soesdyke - Timehri: 8.5 km, 0.23 hours
Soesdyke - Linden: 75.3 km, 1.05 hours
Georgetown - Vreed en Hoop: 15.5 km, 0.26 hours
Vreed en Hoop - Parika: 30.9 km, 0.48 hours
Parika - Anna Regina: 58.1 km, 5.01 hours (ferry)
Anna Regina - Charity: 25.2 km, 0.41 hours
Linden - Ituni: 65.8 km, 1.67 hours
Ituni - Kwakwani: 41.6 km, 1.17 hours (ferry)
Linden - Kurupukari: 226.8 km, 5.66 hours
Kurupukari - Annai: 102.5 km, 2.71 hours (ferry)
Annai - Lethem: 116.9 km, 2.96 hours
Linden - Mahdia: 195.5 km, 5.00 hours (ferry)
Mahdia - Bartica: 265.8 km, 6.90 hours (ferry)
Parika - Bartica: 235.2 km, 4.53 hours (ferry)
Ogle - Diamond: 14.5 km, 0.36 hours
Georgetown - Timehri: 43.8 km, 0.87 hours
Linden - Kwakwani: 107.2 km, 2.83 hours (ferry)
Mahaica - Soesdyke: 69.1 km, 1.20 hours
Using ONLY these roads, find the route from Parika → Bartica 
with the smallest total distance in km. List every town on the route in order and give the total hours.  |The shortest route is the direct road from Parika to Bartica.
Shortest route
1. Parika
2. Bartica
Total distance: 235.2 km

Total travel time: 4.53 hours (approximately 4 hours, 32 minutes).

Since the direct Parika–Bartica road is shorter than any alternative route through the other listed towns, it is the minimum-distance solution.  |

#### Instance 4 (8-puzzle)



#### Instance 5 (8-puzzle)

### D2. Evaluation

| Instance | LLM answer valid? | LLM cost | Optimal cost (A*/BFS) | Hallucinations? |
|---|---|---|---|---|
| 1. Georgetown → Lethem (km) | Yes. Every step is a road in the list, and the total of 555.6 km is correct. | 555.6 km | 555.6 km (A*), so optimal | None |
| 2. Charity → Corriverton (km, with total hours) | Yes. Every step is a road in the list, and both totals are correct (322.0 km, 9.52 h). | 322.0 km (9.52 h) | 322.0 km (A*, km mode), so optimal. Also matches the hours-optimal 9.5 h from C3.1. | None |
| 3. Parika → Bartica (km, with total hours) | Yes. The direct ferry road is in the list. | 235.2 km (4.53 h) | 235.2 km (A*, km mode), so optimal. Also matches the hours-optimal 4.5 h from C3.1. | None |

### D3. Reflection (200–300 words)

A* search guarantees a few things that an LLM cant. Because with a correct problem formulation and an
good heuristic, A* is complete (it finds a route whenever one exists), sound (every road it returns
exists because it can only follow edges that getSuccessors), and it is optimal because no cheaper route
exists. It is also deterministic and auditable because the same input always gives the same outputyou can trace the fringe to show exactly why. on the other hand an LLM produces text that is likely to look like a solution but it has no
built-in check that a road exists, that the moves are legal, or that a cheaper answer was ruled out. It can
be wrong and not be able to tell when it is. I would still prefer an LLM when the problem isn't technical or important such as plan  weekend trip from Georgetown to Lethem that avoids night driving and passes through x town as they are at explaining a route, at handling
messy input, and at giving a quick, rough answer when optimality doesn't matter. But when precision is necessary such as rout planning in evacuations of emergency services, a search algorithm is the better choice. 
---

## Generative AI Log

List every use of generative AI for this homework, excluding the Part D experiments above.

| Tool | What I asked | How I used the answer |
|---|---|---|
| Claude Code (Claude Opus 5.5) | 2026-11-09: Ran `/init` so Claude would read the repository and the HW0 instructions, and asked it to keep this Generative AI log for the homework. | Claude keeps this log of its actions and contributions.|
| Claude Code (Claude Opus 5.5) | 2026-11-09: Asked for help setting up my HW0 workspace and how to approach Q1 (DFS). | **WorkSpace Setup** Claude checked my submission folder against the README, committed the unmodified starter code, summarised the HW0 requirements and set up the development environment. |
| Claude Code (Claude Opus 5.5) | 2026-11-09: Asked why BFS run gave an error. | **Debugging** Claude ran the Q1 and Q2 autograder and explained that `breadthFirstSearch` still had the `util.raiseNotDefined()` placeholder. It also found a bug in `depthFirstSearch`: `actions.append(action)` returns `None` and modifies the shared list. Code should instead build a new list for each successor. It also pointed out that DFS should return an empty list when no goal is found so I made these fixes.|
| Claude Code (Claude Opus 5.5) | 2026-11-09: Asked Claude to check my DFS and BFS. | **Code review** Claude ran the Q1 and Q2 autograder (both 3/3) and the 8-puzzle with my BFS, then read through `depthFirstSearch` and `breadthFirstSearch`. It pointed out that neither function returns an empty list when the frontier runs out. Added return lines after loop in both functions.|
| Claude Code (Claude Opus 5.5) | 2026-11-09: Asked why Pacman didn't move when running UCS. | **Debugging** Claude ran the Q3 autograder, which showed `uniformCostSearch` returning an empty solution with no states expanded. It explained that an extra `frontier.pop()` before the `while` loop removes the start state, so the loop never runs and the function returns `[]`, leaving Pacman with no actions to take.|
| Claude Code (Claude Opus 5.5) | 2026-11-09: Asked why D is expanded in the `astar_1_graph_heuristic` test solution when G looked cheaper from C. | **Conceptual explanation** Claude traced the test step by step and explained that A* pops the lowest f = g + h from the whole frontier, not only among the current node's children. D was added from S (g = 5, f = 6.0625) and expanded before C (f = 6.125). The D reached through C (f = 7.0625) was never expanded because G (f = 7) was popped first. It also explained why B is never expanded and why G does not appear in `expanded_states`.|
| Claude Code (Claude Opus 5.5) | 2026-11-09: Asked Claude to check my A*. | **Code review** Claude ran the Q3 and Q4 autograder (both 3/3) and `bigMaze` with `manhattanHeuristic` (Pacman won), then read through `aStarSearch`. It confirmed that the priority uses g + h while the stored cost stays the real g, and found no issues.|
| Claude Code (Claude Opus 5.5) | 2026-11-12: Asked why `currentPosition` throws 'is not defined' error in the `CornersProblem.getSuccessors` snippet. | **Debugging and conceptual explanation** Claude explained that `currentPosition` in the provided snippet is a placeholder for the current position, which `x, y = state` already unpacks, so the snippet's line can be removed instead of duplicated.|
| Claude Code (Claude Opus 5.5) | 2026-11-12: Asked why Pacman only goes to the bottom-right corner and stays there on `tinyCorners`. | **Debugging** Claude explained that BFS reaches the four corners on different branches, and the shared `self.visitedCorners` set reaches 4 when the last corner is popped. `isGoalState` then returns the path to that one corner. It explained that which corners have been visited needs to be part of the state.|
| Claude Code (Claude Opus 5.5) | 2026-11-12: Asked Claude to confirm my `CornersProblem` passes. | **Code review** Claude ran the Q5 autograder (3/3) and `mediumCorners` with BFS (cost 106, 2448 nodes expanded, Pacman won), then read through `getStartState`, `isGoalState` and `getSuccessors`. It pointed out that algorithm ran with more nodes expanded than necessary. I didnt adjust this since pacman won and the autograder scored me 3/3 with the code as is |
| Claude Code (Claude Opus 5.5) | 2026-11-12: Asked why Pacman gets stuck in the bottom-right corner for Q6 and why `cornersHeuristic` only scores 2/3. | **Debugging and conceptual explanation** Claude ran the Q6 autograder and `AStarCornersAgent` on `tinyCorners`, `mediumCorners` and `bigCorners`. Pacman won on all three, so the stuck run could not be reproduced. It explained that the lost point is because the heuristic expands 1357 nodes on `mediumCorners`, above the 1200-node threshold for full credit, and that the max Manhattan distance to one remaining corner ignores the cost of reaching the other remaining corners.|
| Claude Code (Claude Opus 5.5) | 2026-11-12: Shared the command I ran for Q6 (no `-l` layout). | **Debugging** Claude reran the command and explained that without `-l`, `pacman.py` uses the default `mediumClassic` layout, which has ghosts and food outside the corners. Pacman follows the corners path, then stops with food left, and the game only ends when a ghost catches him. It suggested adding `-l mediumCorners` which I did and got a sucessful run |
| Claude Code (Claude Opus 5.5) | 2026-11-14: Asked Claude to convert my written steps for B1.4 into simple pseudocode. | **Assistance** Claude rewrote my three steps (convert g to binary, drop the leading 1, map 0 to Left and 1 to Right) as the `SOLVE(g)` pseudocode block under B1.4. Claude changed it from wprds into pseudocode |
| Claude Code (Claude Opus 5.5) | 2026-11-14: Asked Claude to explain B2.2, B2.3 and B2.4. | **Explanation** Claude explained why 5^n is an upper bound on the branching factor (walls, collisions and hops change the exact count), what makes a single-vehicle heuristic admissible when a lone vehicle moves one square per step, and how to reason about sum, max and min for all n vehicles: vehicles move simultaneously, and a hop lets a vehicle cover 2 squares in one step while another stays put.|
| Chat GPT | 2026-11-29: Asked GPT to write the equations for my B3.1 proof below my explanation because I dont understand the mathematical sybols and equations but I understand and wrote the logic. | **Writing equations for proof** GPT wrote the "Proof in equations" block under B3.1, following my written argument.|
| Chat GPT | 2026-11-29: Asked GPT to write the mathematical equations for all word proofs for question B3 2 and B3 3 | **Writing equations for proof** GPT wrote the mathematical equations that accompany the written proofs for question B3 2 and B3 3 |
| Claude Code (Claude Opus 5.5) | 2026-11-29: Asked why Q9 scores 0/4. | **Debugging** Claude ran the Q9 tests individually and explained that Q9 is all-or-nothing (4 points only if every test passes) and that the greedy tests call `straightLineHeuristic`, which still had `util.raiseNotDefined()`. It pointed out four bugs: `getSuccessors` puts the current `state` as the successor instead of the neighbor, and uses km for both cost modes; the `if road is None` check and the cost update in `getCostOfActions` are indented inside the inner loop, so it returns 999999; and `greedySearch` uses the step cost as the priority instead of the heuristic, with no set of expanded states.|
| Claude Code (Claude Opus 5.5) | 2026-11-29: Asked Claude to fix the bugs it found in `GuyanaRouteProblem` and `greedySearch`. | **Code (Claude modified my code)** In `guyanaRoutes.py`, Claude changed `GuyanaRouteProblem.getSuccessors` to return `(neighbor, neighbor, stepCost)` instead of `(state, neighbor, stepCost)` and to use `hours` as the step cost in hours mode. It dedented the `if road is None` check and the cost/town update in `getCostOfActions` out of the inner loop. In `greedySearch` it changed the priority from `stepCost` to `heuristic(nextState, problem)` and added a set of expanded states (skip a state that was already expanded and don't push expanded successors). The greedy tests still need `straightLineHeuristic` which is not yet implemented.|
| Claude Code (Claude Opus 5.5) | 2026-11-29: Asked Claude to implement `straightLineHeuristic` | **Code (Claude wrote code)** claude implemented the full `straightLineHeuristic` used in guyanaroutes.py|
| Claude Code (Claude Opus 5.5) | 2026-11-30: Asked Claude to put my C3 experiment output into the C3.1 results table. | **Writing (formatting)** Claude copied the terminal output of my two `guyanaRoutes.py` runs (Georgetown → Lethem in km, Charity → Corriverton in hours) into the C3.1 table, one row per algorithm per query, and explained which column each value goes in. All numbers come from my runs.|
| Claude Code (Claude Opus 5.5) | 2026-11-30: Asked Claude to add more C3 experiment output to the C3.1 results table. | **Writing (formatting)** Claude added my Georgetown → Lethem (hours) and Parika → Bartica (hours) runs to the C3.1 table, one row per algorithm. It left out my repeat Georgetown → Lethem (km) run because those rows were already in the table, and the "Bartika" run that failed on the misspelled town name. All numbers come from my runs.|
| Claude Code (Claude Opus 5.5) | 2026-11-30: Asked Claude to explain what Part D requires. | **Conceptual explanation** Claude broke Part D into steps: choosing three Part C queries and two 8-puzzles from `eightpuzzle.py`, giving each to an LLM with the same information the algorithm had, recording the model, prompt and full response, checking each answer for validity and optimality against my A*/BFS results, and writing the 200–300 word reflection. It also suggested a prompt structure.|
| Claude Code (Claude Opus 5.5) | 2026-11-30: Asked Claude to fill in the D2 evaluation table from my LLM transcripts for instances 1–3. | **Writing (evaluation)** Claude checked each ChatGPT answer against the road data (every step is a real road, and it recalculated the km and hours totals) and ran `guyanaRoutes.py` in km mode for Charity → Corriverton and Parika → Bartica to get the optimal km costs, because those prompts asked for shortest distance. It then filled in the D2 table: all three answers were valid and optimal with no hallucinations.|
