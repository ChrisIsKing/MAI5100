# HW1 Written Answers

**Name: Steve Samuels**

**Student ID: 1036804**

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

```
Provisional grades
==================
Question q1: 0/4
Question q2: 0/5
Question q3: 0/5
Question q4: 0/5
Question q5: 0/6
Question q6: 0/6
Question q7: 0/5
Question q8: 0/4
Question q9: 0/8
------------------
Total: 0/48
```

---

## Part C: UG Exam Timetabling

### C2.1 Results table

| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |
|---|---|---|---:|---:|---:|---:|
| ug_tiny | plain backtracking | Yes | 8 | 109 | 0.1 | 9 |
| ug_tiny | MRV | Yes | 8 | 120 | 0.1 | 5 |
| ug_tiny | MRV + LCV | Yes | 8 | 7032 | 0.6 | 5 |
| ug_tiny | MRV + forward checking | Yes | 8 | 374 | 0.1 | 6 |
| ug_tiny | MRV + MAC | Yes | 8 | 1929 | 0.6 | 6 |
| ug_tiny | min-conflicts | Yes | 11 | 620 | 0.1 | 5 |
| ug_small | plain backtracking | Gave up | 50001 | 12194741 | 1864.0 | - |
| ug_small | MRV | Gave up | 50001 | 14431820 | 2305.3 | - |
| ug_small | MRV + LCV | Gave up | 50001 | 361941525 | 31634.6 | - |
| ug_small | MRV + forward checking | Yes | 64 | 5422 | 1.1 | 38 |
| ug_small | MRV + MAC | Yes | 22 | 59049 | 14.4 | 38 |
| ug_small | min-conflicts | Yes | 98 | 85160 | 11.3 | 36 |
| ug_medium | plain backtracking | Gave up | 50001 | 15671282 | 2585.0 | - |
| ug_medium | MRV | Gave up | 50001 | 27130363 | 4015.4 | - |
| ug_medium | MRV + LCV | Yes | 551 | 4242253 | 384.2 | 53 |
| ug_medium | MRV + forward checking | Yes | 203 | 17118 | 3.4 | 66 |
| ug_medium | MRV + MAC | Yes | 33 | 225431 | 52.3 | 66 |
| ug_medium | min-conflicts | Yes | 79 | 116980 | 14.3 | 62 |

### C2.2 Analysis

The constraint graph here is really dense. Because of H2, any two courses could
end up fighting over the same room in the same slot, so basically every pair of
courses is neighbors. On top of that, H1 (shared students) and H5 (shared
lecturers) force certain pairs into different slots. Capacity and lecturer
availability (H3 and H4) are unary, so I used them to shrink each course's
domain before search even starts. Since the graph is so dense, the degree
heuristic doesn't help much. Most variables look about the same to it.

Plain backtracking and MRV alone both hit the 50,000-assignment cap on
`ug_small` and `ug_medium`. I think MRV struggles because the domains are all
similar in size and so many courses constrain each other. Forward checking made
the biggest difference. It brought `ug_small` down to 64 assignments and
`ug_medium` down to 203, because it prunes values that become impossible after
each assignment. MAC cut it down even more, to 22 and 33.

But those savings cost something. On `ug_medium`, MAC used 225,431 constraint
checks compared to 17,118 for forward checking, and took 52.3 ms versus 3.4 ms.
On `ug_small` it was 59,049 checks versus 5,422, and 14.4 ms versus 1.1 ms. So
even though MAC needed fewer assignments, it wasn't worth the extra work on
these instances. It might pay off on harder problems, though. LCV had a similar
problem. It solved `ug_medium` in 551 assignments, but it used 4,242,253 checks
because scoring every value is expensive. That's way more than forward checking
or MAC.

Min-conflicts found a feasible schedule in 11, 98, and 79 assignments for
`ug_tiny`, `ug_small`, and `ug_medium`. It works well because it starts with a
full schedule and keeps fixing a variable that's in conflict, instead of
building a search tree. The catch is that it's not complete. If it fails to find
a schedule, that doesn't prove one doesn't exist. It also doesn't guarantee an
optimal answer or minimize the soft back-to-back count. It just stops as soon as
it finds something feasible.

### C2.3 Formulation critique

There are two constraints I left out.

1. **At most one exam per day for a student.** I would add this as a hard binary
   constraint on every pair of courses in `data.clashes`. If
   `data.days[slotA] == data.days[slotB]`, I reject that pair of assignments.
   No new neighbor edges are needed. The student-clash edges already connect
   the pairs I need to check.
2. **Accessible rooms for students who need them.** To do this, the instance
   would have to record which students have accessibility needs and which rooms
   are accessible. Then it becomes a unary constraint. For any course that one
   of those students takes, I remove the inaccessible rooms from its domain.

### Bonus: improveTimetable (optional)

For `improveTimetable`, I used seeded simulated annealing. The idea is simple:
make small changes, keep the good ones, and sometimes accept a bad one so the
search does not get stuck.

At each step, it picks a course and looks at every feasible slot-room
assignment for it. It then moves toward the one with the lowest back-to-back
count. If a move is better, I accept it. If it is worse, I may still accept it
with probability `exp(-increase / temperature)`. The temperature starts at 8.0
and cools geometrically to 0.1 over 2,000 steps. Early on it explores more.
Later it settles down.

The candidates come from the unary-filtered domains and are checked against the
other courses. So every schedule I accept stays feasible. At the end, it returns
the best schedule it saw, not the one where the annealing happened to stop.

On `ug_medium`, I started from the feasible min-conflicts schedule with seed 0.
The back-to-back count dropped from **62 to 57**, which is 5 fewer, about an 8%
reduction. Both schedules had zero hard-constraint violations.

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:

Variables are the 10 regions. Region 4 (Demerara-Mahaica) starts with domain {Red} and Region 10 (Upper Demerara-Berbice) starts with domain {Green}. Every other region starts with {Red, Green, Blue}. The constraint on every edge is that the two regions must have different colours.

| # | Region | Borders |
|---|---|---|
| 1 | Barima-Waini | 2, 7 |
| 2 | Pomeroon-Supenaam | 1, 3, 7 |
| 3 | Essequibo Islands-West Demerara | 2, 4, 7, 10 |
| 4 | Demerara-Mahaica | 3, 5, 10 |
| 5 | Mahaica-Berbice | 4, 6, 10 |
| 6 | East Berbice-Corentyne | 5, 8, 9, 10 |
| 7 | Cuyuni-Mazaruni | 1, 2, 3, 8, 10 |
| 8 | Potaro-Siparuni | 6, 7, 9, 10 |
| 9 | Upper Takutu-Upper Essequibo | 6, 8 |
| 10 | Upper Demerara-Berbice | 3, 4, 5, 6, 7, 8 |

There are 18 edges: 1-2, 1-7, 2-3, 2-7, 3-4, 3-7, 3-10, 4-5, 4-10, 5-6, 5-10, 6-8, 6-9, 6-10, 7-8, 7-10, 8-9, 8-10.

Each edge gives two arcs, so there are 36 arcs in total.
![alt text](guyana_regions_constraint_graph.png)

2. AC-3 trace (queue and domain reductions, in order):

**Initial queue (36 arcs):**
(1,7) (1,2) (2,1) (2,7) (2,3) (3,7) (3,4) (3,2) (3,10) (4,3) (4,5) (4,10) (5,4) (5,6) (5,10) (6,5) (6,8) (6,10) (6,9) (7,1) (7,3) (7,2) (7,8) (7,10) (8,7) (8,6) (8,10) (8,9) (9,6) (9,8) (10,7) (10,4) (10,6) (10,3) (10,5) (10,8)

**How REVISE works with "different colour" constraints:** a colour is removed from Xi only when Xj has been reduced to exactly that one colour. If Xj still has two or more colours, Xi can always pick a different one. So nothing is removed until a neighbour becomes a singleton. This happens first at the fixed regions 4 and 10.

Every arc not listed below was popped and removed nothing. The arcs it added to the queue were also popped and removed nothing, except where listed.

| Pop # | Arc | Reduction | Arcs added to queue |
|---|---|---|---|
| 7 | (3,4) | D3: {R,G,B} → {G,B} | (7,3) (2,3) (10,3) |
| 9 | (3,10) | D3: {G,B} → {B} | (7,3) (4,3) (2,3) |
| 13 | (5,4) | D5: {R,G,B} → {G,B} | (6,5) (10,5) |
| 15 | (5,10) | D5: {G,B} → {B} | (4,5) (6,5) |
| 16 | (6,5) | D6: {R,G,B} → {R,G} | (8,6) (10,6) (9,6) |
| 18 | (6,10) | D6: {R,G} → {R} | (5,6) (8,6) (9,6) |
| 21 | (7,3) | D7: {R,G,B} → {R,G} | (1,7) (2,7) (8,7) (10,7) |
| 24 | (7,10) | D7: {R,G} → {R} | (1,7) (3,7) (2,7) (8,7) |
| 25 | (8,7) | D8: {R,G,B} → {G,B} | (6,8) (10,8) (9,8) |
| 27 | (8,10) | D8: {G,B} → {B} | (7,8) (6,8) (9,8) |
| 29 | (9,6) | D9: {R,G,B} → {G,B} | (8,9) |
| 30 | (9,8) | D9: {G,B} → {G} | (6,9) |
| 38 | (2,3) | D2: {R,G,B} → {R,G} | (1,2) (7,2) |
| 53 | (1,7) | D1: {R,G,B} → {G,B} | (2,1) |
| 54 | (2,7) | D2: {R,G} → {G} | (1,2) (3,2) |
| 69 | (1,2) | D1: {G,B} → {B} | (7,1) |

The queue is empty after pop 74, and no domain ever became empty.

**Final domains:**

| Region | Final domain |
|---|---|
| 1 Barima-Waini | {Blue} |
| 2 Pomeroon-Supenaam | {Green} |
| 3 Essequibo Islands-West Demerara | {Blue} |
| 4 Demerara-Mahaica | {Red} |
| 5 Mahaica-Berbice | {Blue} |
| 6 East Berbice-Corentyne | {Red} |
| 7 Cuyuni-Mazaruni | {Red} |
| 8 Potaro-Siparuni | {Blue} |
| 9 Upper Takutu-Upper Essequibo | {Green} |
| 10 Upper Demerara-Berbice | {Green} |

**How the chain of reductions works:**
- Regions 3 and 5 touch both Region 4 (Red) and Region 10 (Green), so both are forced to Blue.
- Region 6 touches 5 (Blue) and 10 (Green), so it is forced to Red.
- Region 7 touches 3 (Blue) and 10 (Green), so it is forced to Red.
- Region 8 touches 7 (Red) and 10 (Green), so it is forced to Blue.
- Region 9 touches 6 (Red) and 8 (Blue), so it is forced to Green.
- Region 2 touches 3 (Blue) and 7 (Red), so it is forced to Green.
- Region 1 touches 7 (Red) and 2 (Green), so it is forced to Blue.

3. What AC-3 alone tells you:

AC-3 solved this problem completely. Every domain ended with exactly one value and none were empty. I checked all 18 edges against the final colours and no two neighbours match, so the singleton values are a valid colouring and no search is needed.

This is not necessarily normal for AC-3. In general, arc consistency only shrinks domains and does not guarantee a solution. It worked here because the two fixed regions (4 and 10) border many other regions. That started a chain of forced colours that spread across the whole graph. With fewer fixed regions, some domains would likely keep two or more values, and backtracking would be needed to finish.

4. Why two colours are impossible:

The graph contains triangles, which are three regions that all border each other. One example is Barima-Waini (1), Pomeroon-Supenaam (2) and Cuyuni-Mazaruni (7), with borders 1-2, 1-7 and 2-7.

With two colours, let's say Red and Green, if Region 1 is Red then Region 2 must be Green. Region 7 touches both, so it can't be Red or Green, and there is no colour left. A triangle is an odd cycle, and a graph with an odd cycle can't be 2-coloured. Other triangles in the graph are 3-4-10, 3-7-10, 7-8-10, 6-8-10 and 6-8-9.

***Result***
![alt text](Guyana_Coloured.png)


### D2. Backtracking with forward checking (R&N 6.8, adapted)

Variable order: A1, H, A4, F1, A2, F2, A3, T. Value order: R, G, B. All domains start as {R,G,B}. Domains shown are for the unassigned variables only. `{}` is a wipeout.

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = R | A2 {G,B}, A3 {R,G,B}, A4 {R,G,B}, H {G,B}, T {R,G,B}, F1 {R,G,B}, F2 {R,G,B} | No |
| 2 | H = G | A2 {B}, A3 {R,B}, A4 {R,B}, T {R,B}, F1 {R,G,B}, F2 {R,G,B} | No |
| 3 | A4 = R | A2 {B}, A3 {B}, T {R,B}, F1 {R,G,B}, F2 {R,G,B} | No |
| 4 | F1 = R | A2 {B}, A3 {B}, T {B}, F2 {R,G,B} | No |
| 5 | A2 = B | A3 **{}**, T {B}, F2 {R,G,B} | **Yes (1):** A3 wiped out. A2 has no other value, so undo F1 = R and try F1's next value. |
| 6 | F1 = G | A2 {B}, A3 {B}, T {R,B}, F2 {R,G,B} | No |
| 7 | A2 = B | A3 **{}**, T {R,B}, F2 {R,G,B} | **Yes (2):** A3 wiped out. Undo F1 = G and try F1's next value. |
| 8 | F1 = B | A2 {B}, A3 {B}, T {R}, F2 {R,G,B} | No |
| 9 | A2 = B | A3 **{}**, T {R}, F2 {R,G,B} | **Yes (3):** A3 wiped out. F1 has now tried R, G and B. |
| 10 | (F1 exhausted) | Undo A4 = R. Domains restored to the state after step 2. | **Yes (4):** back to A4, which tries its next value. |
| 11 | A4 = B | A2 {B}, A3 {R}, T {R,B}, F1 {R,G,B}, F2 {R,G,B} | No |
| 12 | F1 = R | A2 {B}, A3 {R}, T {B}, F2 {R,G,B} | No |
| 13 | A2 = B | A3 {R}, T {B}, F2 {R,G,B} | No |
| 14 | F2 = R | A3 {R}, T {B} | No |
| 15 | A3 = R | T {B} | No |
| 16 | T = B | none left | No |

Final colouring: A1 = R, A2 = B, A3 = R, A4 = B, H = G, T = B, F1 = R, F2 = R.

### D3. Local search

#### 1. Acceptance probability

A worse move is accepted with probability e^(−ΔE/T). For ΔE = 2:

| T | Calculation | Probability |
|---|---|---|
| 10 | e^(−0.2) | about 0.82 |
| 1 | e^(−2) | about 0.14 |
| 0.1 | e^(−20) | about 2 × 10⁻⁹ (essentially 0) |

The temperature starts high and cools slowly. At first, almost any move is accepted, so the search explores freely. As T drops, bad moves are accepted less often, and the search starts to settle. At the end it acts like hill climbing and refines the best area it found. Exploring first and refining later is what stops it from getting stuck too early.

#### 2. Local minimum example

In 4-queens, I use one queen per column, and the value is the row. The cost h is the number of attacking pairs. Take the state (0, 2, 1, 3).

- Columns 0 and 3 attack each other on a diagonal, and columns 1 and 2 attack each other on a diagonal, so h = 2.
- I checked every single-queen move. The best any of them gives is h = 2, so none improves on it.
- Hill climbing only takes better moves, so it stops here, even though h = 2 is not a solution. A real solution, such as (1, 3, 0, 2), has h = 0, and reaching it means changing several queens at once.

**Random restarts** start the search again from a new random state. Each run ends somewhere different, so with enough restarts one of them should reach h = 0.

**Simulated annealing** can accept a worse move, such as one that raises h from 2 to 3. That lets it step out of the local minimum and keep looking. As T cools, it stops doing this and settles.

Timetabling is the same. A schedule can be left with one clash where moving any single exam creates a new clash. Hill climbing is stuck there, but a restart or an uphill move can get out.

### D4. Game trees

#### 1. Alpha-beta by hand

The leaves from left to right are 3, 12 | 8, 2 | 4, 6 | 16, 5 | 2, 1 | 7, 9. Each pair sits under one MAX node.

| Step | Node | Window (α, β) | What happens |
|---|---|---|---|
| 1 | Left MIN, first MAX (3, 12) | −∞, +∞ | I evaluate 3 and 12. The value is 12, so the left MIN now has β = 12. |
| 2 | Left MIN, second MAX (8, 2) | −∞, 12 | I evaluate 8 and 2. The value is 8, which is less than 12, so there is no cutoff. The left MIN returns 8, and the root gets α = 8. |
| 3 | Middle MIN, first MAX (4, 6) | 8, +∞ | I evaluate 4 and 6. The value is 6. This is already ≤ α = 8, so I prune the second MAX (16, 5). The middle MIN returns 6. |
| 4 | Right MIN, first MAX (2, 1) | 8, +∞ | I evaluate 2 and 1. The value is 2, which is ≤ 8, so I prune the second MAX (7, 9). The right MIN returns 2. |
| 5 | Root | | max(8, 6, 2) = 8 |

**Minimax value of the root: 8.**

**Action for MAX:** take the left branch (the first move).

**Leaves not evaluated:** 16, 5, 7 and 9.

The left branch already guarantees MAX a score of 8. A MIN node that finds a value of 8 or less can only go lower, so MAX would never choose that branch. There is no need to look at the rest of it.

**Visualised result for my understanding**

![alt text](image.png)


#### 2. Expectimax vs. minimax

Each MIN node becomes a CHANCE node that averages its two children. The MAX values below them stay the same: 12, 8 | 6, 16 | 2, 9.

- Left: (12 + 8) / 2 = 10
- Middle: (6 + 16) / 2 = 11
- Right: (2 + 9) / 2 = 5.5

**New root value: 11. New action: the middle branch.** Under minimax, the value was 8 and the action was left.

Pacman might prefer expectimax because real ghosts do not always play the best move. Many are random or only partly smart. Minimax assumes the worst case every time, so Pacman can become too cautious and avoid a move that is good on average. Expectimax plans for what the ghosts will probably do.

#### 3. Non-zero-sum games

In general, no. Alpha-beta works because the game is zero-sum, so there is one value per node, and what is good for MAX is bad for MIN. A bound on that one number tells us a branch cannot matter. When the two players have different utility functions, each node has two values, and a branch that is bad for one player can still be good for the other. One player's bound can't safely rule out a subtree, so pruning only works if there is extra structure, such as a known limit on the sum of the two utilities.

---

## Autograder output
```
Provisional grades
==================
Question q1: 4/4
Question q2: 5/5
Question q3: 5/5
Question q4: 5/5
Question q5: 6/6
Question q6: 6/6
Question q7: 5/5
Question q8: 4/4
Question q9: 8/8
------------------
Total: 48/48
```

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| Copilot | Improve the ReflexAgent so it considers food, capsules, and ghost locations. | Used the maze-distance and ghost-safety guidance in the agent; verified it with the q1 autograder and testClassic games. |
| Copilot | Assist me in implementing depth-limited minimax for any number of ghosts, explain its behavior on trappedClassic, and add comments to the changed code. | Used the implementation and explanation to complete and understand the agent; verified the q2 autograder and Python compilation. |
| Copilot | Assist me in implementing AlphaBetaAgent for multiple ghosts, following the required strict pruning rules, and check it against the lecture slide. | Used the implementation and comparison to confirm the bounds and pruning behavior; verified it with the q3 autograder. |
| Copilot | Assist me in implementing ExpectimaxAgent with uniformly random ghost actions. | Used the chance-node and depth-handling guidance; verified it with the q4 autograder. |
| Copilot | Improve the state evaluation function for Pacman. | Used the suggested food-distance, ghost-danger, scared-ghost, and capsule factors; verified it with the q5 autograder and its smallClassic benchmark. |
| Copilot | Assist me in implementing the general CSP solver, including ordering heuristics, forward checking, arc consistency, MAC, and min-conflicts. | Used the implementation guidance across the solver; verified it with q6–q8 and the provided CSP problems. |
| Copilot | Assist me in implementing the exam-timetabling CSP and help resolve q9 search-limit failures. | Used the constraint-modeling and course-ordering changes; verified the q9 autograder and its q6/q7 prerequisite tests. |
| Copilot | Generate the C2.1 timetable-results table in Markdown from a helper script. | Used the exporter to populate the results table for all three instances. |
| Copilot | Help with the C2.2/C2.3 written analysis and optional timetable improvement, then check for missing imports. | Used the analysis and simulated-annealing changes; checked the reported q9 results and ran a focused runtime/import check. |
| Copilot | Consolidate the AI-use log across the earlier sessions associated with this HW1 workspace. | Used the available session history to summarize the requests and how the responses were applied in this table. |
| Claude | Explain the Part C Q9 task in plain terms: what buildCSP has to model and why neighbor pairs matter. | Used the explanation to understand the variables, the unary and binary constraints, and which course pairs must be neighbors. |
| Claude | Reword my C2.2 experiment analysis, C2.3 critique, and bonus write-up to match my writing style. | Used for phrasing only; the results and numbers come from my own runs. |
| Claude | Walk through D1 (AC-3 by hand on the Guyana map), including the constraint graph and the trace. | Used to learn the AC-3 method; the borders and final domains were checked against GUYANA_REGIONS in csp.py. |
| Claude | Work through D2 (backtracking with forward checking), D3 (simulated annealing and local minima), and D4 (alpha-beta, expectimax, non-zero-sum games), with explanations and diagrams. | Used the step-by-step explanations to understand each method, and used the worked solutions as the basis for my written answers. |