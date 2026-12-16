# HW1 Written Answers

**Name: Omesh Ramlagan**
**Student ID: 1030001**

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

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

---

## Part C: UG Exam Timetabling

### C2.1 Results table

| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |
|---|---|---|---|---|---|---|
| ug_tiny | plain backtracking | True | 8 | 109 | 0.2 | 9 |
| ug_tiny | MRV | True | 8 | 120 | 0.1 | 5 |
| ug_tiny | MRV + LCV | True | 8 | 7032 | 1.0 | 5 |
| ug_tiny | MRV + forward checking | True | 8 | 374 | 0.1 | 6 |
| ug_tiny | MRV + MAC | True | 8 | 1929 | 0.8 | 6 |
| ug_tiny | min-conflicts | True | 11 | 602 | 0.1 | 5 |
| ug_small | plain backtracking | gave up | 50001 | 12194741 | 1847.5 | - |
| ug_small | MRV | gave up | 50001 | 14431820 | 2447.0 | - |
| ug_small | MRV + LCV | gave up | 50001 | 361941525 | 46239.3 | - |
| ug_small | MRV + forward checking | True | 24 | 4398 | 1.1 | 38 |
| ug_small | MRV + MAC | True | 22 | 59049 | 22.5 | 38 |
| ug_small | min-conflicts | True | 98 | 84550 | 14.1 | 36 |
| ug_medium | plain backtracking | gave up | 50001 | 15671282 | 2317.1 | - |
| ug_medium | MRV | gave up | 50001 | 27130363 | 4080.1 | - |
| ug_medium | MRV + LCV | True | 551 | 4242253 | 547.7 | 53 |
| ug_medium | MRV + forward checking | True | 161 | 15738 | 3.6 | 67 |
| ug_medium | MRV + MAC | True | 33 | 225431 | 78.0 | 66 |
| ug_medium | min-conflicts | True | 79 | 109728 | 15.3 | 62 |

### C2.2 Analysis

From the table we can see that **forward checking** made the biggest difference. This was because assigning a course to a slot removes it from most of the other courses.

The H1 constraint helps with this because most of the course pairs share students and forward checking can remove all from slot s

**MRV** helps with inference and forward checking domain size shows how constrained each course is. MRV schedules the most constrained course first

**LCV & MAC** have fewer assignments but way more checks

**Min-conflicts** works well because it can move any course at any time instead of rewinding early choices. However, it uses more checks than forward checking because finding conflicting courses costs n(n-1) checks per step.

Min-conflicts won't be able to complete because if it fails the instance might not be feasible or the search could be stuck. Backtracking is complete because if it finishes without a solution and not hitting it's limit we will know that no timetable exists.

### C2.3 Formulation critique

Two constraints I can identify are:
1. Large exams go early: Courses like MTH1100 or ENG1100 usually are given early because of the amount of students that write them. This would be a soft constraint.
2. Exam duration: A 2 hour paper cannot go in a 1 hour slot. This would be a hard constraint.

- How to add: Adding exam duration would involve adding a `courses[c]["duration]` to check the slot hours.

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph: ![Constraint Graph of the Regions of Guyana](../omesh_ramlagan/src/images/ConstraintGraphofGuyanaRegionsDrawn.jpg)

2. AC-3 trace (queue and domain reductions, in order):

- Variables: `R1, R2, R3, R4, R5, R6, R7, R8, R9, R10`
- Domains: `D4 = {RED}`, `D10 = {GREEN}`, `Every other domain = {RED, GREEN, BLUE}`
- Constraints: Neighboring regions differ and cannot share a color

| Step | Arc popped | D(Xj) | Removed | D(Xj) | Arcs added | Queue size after |
|---|---|---|---|---|---|---|
| 1 | (1,7) | D7 = {R,G,B} | none |	D1 = {R,G,B} | — | 35 |
| 2 | (1,2) | D2 = {R,G,B} | none |	D1 = {R,G,B} | — | 34 |
| 3 | (2,1) | D1 = {R,G,B} | none |	D2 = {R,G,B} | — | 33 |
| 4 | (2,7) | D7 = {R,G,B} | none |	D2 = {R,G,B} | — | 32 |
| 5 | (2,3) | D3 = {R,G,B} | none |	D2 = {R,G,B} | — | 31 |
| 6 | (3,7) | D7 = {R,G,B} | none |	D3 = {R,G,B} | — | 30 |
| 7 | (3,4) | D4 = {R} | R | D3 = {G,B} | (2,3) | 30 |
| 8 | (3,2) | D2 = {R,G,B} | none |	D3 = {G,B} | — | 29  |
| 9 | (3,10) | D10 = {G} | G | D3 = {B} | — | 28  |
| 10 | (4,3) | D3 = {B} | none | D4 = {R} |	— |	27 |
| 11 | (4,5) | D5 = {R,G,B} | none | D4 = {R} |	— |	26 |
| 12 | (4,10) | D10 = {G} |	none | D4 = {R} | — | 25 |
| 13 | (5,4) | D4 = {R} | R | D5 = {G,B} | — | 24 |
| 14 | (5,6) | D6 = {R,G,B} | none | D5 = {G,B} | — | 23 |
| 15 | (5,10) |	D10 = {G} |	G |	D5 = {B} | (4,5) | 23 |
| 16 | (6,5) | D5 = {B} | B | D6 = {R,G} | — | 22 |
| 17 | (6,8) | D8 = {R,G,B} | none | D6 = {R,G} | — | 21 |
| 18 | (6,10) | D10 = {G} |	G |	D6 = {R} | (5,6) | 21  |
| 19 | (6,9) | D9 = {R,G,B} | none | D6 = {R} |	— |	20  |
| 20 | (7,1) | D1 = {R,G,B} | none | D7 = {R,G,B} |	— |	19 |
| 21 | (7,3) | D3 = {B} | B | D7 = {R,G} |	(1,7), (2,7) | 20 |
| 22 | (7,2) | D2 = {R,G,B} | none | D7 = {R,G} | — | 19 |
| 23 | (7,8) | D8 = {R,G,B} | none | D7 = {R,G} | — | 18 |
| 24 | (7,10) |	D10 = {G} |	G | D7 = {R} | (3,7) | 18  |
| 25 | (8,7) | D7 = {R} | R | D8 = {G,B} |	(6,8) |	18
| 26 | (8,6) | D6 = {R} | none | D8 = {G,B} | — | 17 |
| 27 | (8,10) | D10 = {G} |	G | D8 = {B} | (7,8) | 17 |
| 28 | (8,9) | D9 = {R,G,B} | none | D8 = {B} |	— |	16
| 29 | (9,6) | D6 = {R} | R | D9 = {G,B} | (8,9) | 16  |
| 30 | (9,8) | D8 = {B} | B | D9 = {G} | (6,9) | 16  |
| 31 | (10,7) |	D7 = {R} | none | D10 = {G} | — | 15 |
| 32 | (10,4) |	D4 = {R} | none | D10 = {G} | — | 14 |
| 33 | (10,6) |	D6 = {R} | none | D10 = {G} | — | 13 |
| 34 | (10,3) |	D3 = {B} | none | D10 = {G} | — | 12 |
| 35 | (10,5) |	D5 = {B} | none | D10 = {G} | — | 11 |
| 36 | (10,8) |	D8 = {B} | none | D10 = {G} | — | 10 |
| 37 | (2,3) | D3 = {B} | B | D2 = {R,G} | (1,2), (7,2) | 11 |
| 38 | (4,5) | D5 = {B} | none | D4 = {R} |	— | 10 |
| 39 | (5,6) | D6 = {R} | none | D5 = {B} |	— | 9 |
| 40 | (1,7) | D7 = {R} | R | D1 = {G,B} | (2,1) | 9 |
| 41 | (2,7) | D7 = {R} | R | D2 = {G} | (3,2) | 9 |
| 42 | (3,7) | D7 = {R} | none | D3 = {B} |	— | 8 |
| 43 | (6,8) | D8 = {B} | none | D6 = {R} |	— |	7 |
| 44 | (7,8) | D8 = {B} | none | D7 = {R} |	— |	6 |
| 45 | (8,9) | D9 = {G} | none | D8 = {B} |	— |	5 |
| 46 | (6,9) | D9 = {G} | none | D6 = {R} |	— |	4 |
| 47 | (1,2) | D2 = {G} | G | D1 = {B} | (7,1) | 4 |
| 48 | (7,2) | D2 = {G} | none | D7 = {R} |	— |	3 |
| 49 | (2,1) | D1 = {B} | none | D2 = {G} |	— |	2 |
| 50 | (3,2) | D2 = {G} | none | D3 = {B} |	— |	1 |
| 51 | (7,1) | D1 = {B} | none | D7 = {R} |	— |	0 |

Final: `R1={B}, R2={G}, R3={B}, R4={R}, R5={B}, R6={R}, R7={R}, R8={B}, R9={G}, R10={G}`

3. What AC-3 alone tells you: AC-3 found no contradictions and every domain was assigned a single value. It was able to solve the problem without the need for a search. 

4. Why two colours are impossible: Two colors would be impossible because we have regions that share a border with 3 other regions. This is visible in one example with R3, R4, R10 which forms a triangle.

### D2. Backtracking with forward checking (R&N 6.8, adapted)

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = R | H={G,B}, A2={G,B}, A3={R,G,B}, A4={R,G,B}, T={R,G,B}, F1={R,G,B}, F2={R,G,B} | No |
| 2 | H = G | A2={B}, A3={R,B}, A4={R,B}, T={R,B}, F1={R,G,B}, F2={R,G,B} | No |
| 3 | A4 = R | A2={B}, A3={B}, T={R,B}, F1={R,G,B}, F2={R,G,B} | No |
| 4 | F1 = R | A2={B}, A3={B}, T={B}, F2={R,G,B} | No |
| 5 | A2 = B | A3={} (wipeout) | **Yes.** A2 has no other value. Back to F1. |
| 6 | F1 = G | A2={B}, A3={B}, T={R,B}, F2={R,G,B} | No |
| 7 | A2 = B | A3={} (wipeout) | **Yes.** Back to F1. |
| 8 | F1 = B | A2={B}, A3={B}, T={R}, F2={R,G,B} | No |
| 9 | A2 = B | A3={} (wipeout) | **Yes.** F1 has no values left. Back to A4. |
| 10 | A4 = B | A2={B}, A3={R}, T={R,B}, F1={R,G,B}, F2={R,G,B} | No |
| 11 | F1 = R | A2={B}, A3={R}, T={B}, F2={R,G,B} | No |
| 12 | A2 = B | A3={R}, T={B}, F2={R,G,B} | No |
| 13 | F2 = R | A3={R}, T={B} | No |
| 14 | A3 = R | T={B} | No |
| 15 | T = B | (all assigned) | No |

Final colouring: ![Final Coloring of D2 Graph](../omesh_ramlagan/src/images/D2FinalColouring.jpg)

### D3. Local search

**1. Simulated annealing acceptance probability, ΔE = 2**

| T | ΔE / T | P = e^(−ΔE/T) |
|---|---|---|
| 10 | 0.2 | e^(−0.2) ≈ 0.819 (about 82%) |
| 1 | 2 | e^(−2) ≈ 0.135 (about 14%) |
| 0.1 | 20 | e^(−20) ≈ 2.1 × 10⁻⁹ (practically never) |

The same bad move goes from usually accepted to almost never accepted as T falls.
Early in a run T is high, so the search accepts many worse moves and explores
the whole state space instead of getting trapped near its starting point. The
schedule then lowers T step by step, so worse moves become rarer and the search
settles into a good region. At the end, when T is near 0, it behaves like pure
hill climbing and only accepts improvements. If T is lowered slowly enough,
simulated annealing finds a global optimum with probability approaching 1.
Cooling too fast turns it into hill climbing, which can get stuck.

**2. A local minimum in N-queens**

Objective: h = number of pairs of queens attacking each other (minimise).
A move takes one queen to a different row in its own column. Consider this
4-queens state:

                       column:   1 2 3 4
                       row 1:    Q . . .
                       row 2:    . . . Q
                       row 3:    . Q . .
                       row 4:    . . Q .

h = 1: the queens in columns 2 and 3 attack each other on a diagonal.
Every other pair is safe. There are 12 possible moves (4 queens × 3 other
rows). None of them lowers h: 11 make it worse and 1 leaves it at 1. So hill
climbing stops here with h = 1, even though 4-queens has a solution with h = 0
(rows 2, 4, 1, 3). Getting to that solution means first making some moves that
don't improve h, and hill climbing never does that.

- **Random restarts** start hill climbing again from a new random state. Each
  run has some probability p of reaching a solution, so after about 1/p
  restarts one run is expected to succeed. For 8-queens, steepest-ascent hill
  climbing succeeds about 14% of the time, so roughly 7 restarts are needed.
  The stuck state above is simply thrown away.
- **Simulated annealing** can step out of the local minimum. From h = 1 it may
  take a move to h = 2 (ΔE = 1) with probability e^(−1/T), which is high
  when T is high. From there it can reach states that lead down to h = 0.
  Hill climbing can never reach those states, because the first step is uphill.

### D4. Game trees

### D4. Game trees

Labelling: the root MAX has three MIN children, M1, M2, M3 (left to right).
Their MAX children are a, b (under M1), c, d (under M2) and e, f (under M3).
Leaves: a = (3, 12), b = (8, 2), c = (4, 6), d = (16, 5), e = (2, 1), f = (7, 9).

**1. Alpha-beta by hand**

| Node | α, β passed in | Leaves seen | Value | Note |
|---|---|---|---|---|
| a (MAX) | −∞, +∞ | 3, 12 | 12 | M1 sets β = 12 |
| b (MAX) | −∞, 12 | 8, 2 | 8 | 8 < 12, so no prune. M1 sets β = 8 |
| M1 (MIN) | −∞, +∞ | | **8** | Root sets α = 8 |
| c (MAX) | 8, +∞ | 4, 6 | 6 | |
| M2 (MIN) | 8, +∞ | | ≤ 6 | 6 ≤ α = 8: **prune d**. MAX already has 8, so it won't pick M2 |
| e (MAX) | 8, +∞ | 2, 1 | 2 | |
| M3 (MIN) | 8, +∞ | | ≤ 2 | 2 ≤ α = 8: **prune f** |

- Minimax value of the root: **8**
- MAX should take the **left** action, to M1.
- Leaves not evaluated: **16, 5** (under d) and **7, 9** (under f).

Check against full minimax: M1 = min(12, 8) = 8, M2 = min(6, 16) = 6,
M3 = min(2, 9) = 2, so the root is max(8, 6, 2) = 8. Pruning did not change the answer.

**2. Expectimax vs. minimax**

Each MIN becomes a CHANCE node that averages its children:
- C1 = (12 + 8) / 2 = 10
- C2 = (6 + 16) / 2 = 11
- C3 = (2 + 9) / 2 = 5.5

Root value = **11**. Action = **middle**.

Minimax assumes the worst case, so it avoids the middle branch because of the 6.
Expectimax sees that the 16 makes the middle branch better on average.

Why Pacman might prefer expectimax against real ghosts: the ghosts in the game
don't play optimally (the default ghosts move randomly). Minimax plans for a
perfect opponent, so it is too pessimistic. It gives up on moves that are
risky in the worst case but very good on average, and when it is trapped it
may even run into a ghost on purpose, because it assumes it will lose anyway.
Expectimax models the ghosts as random, so it takes reasonable risks and
scores higher on average against them.

**3. Non-zero-sum games**

In general, no. Alpha-beta relies on the game being zero-sum: a value that is
bad for MAX is good for MIN, so one number with bounds α and β describes both
players. When the players have different utility functions, each node holds a
pair of utilities, and the opponent is no longer trying to minimise MAX's
utility. A branch that looks bad for MAX might still be chosen by the other
player, so no branch can be safely skipped. Pruning is possible only in special
cases, for example when utilities have known bounds and a player has already
reached its maximum possible value.

---

## Generative AI Log

*Context: I used only Claude Code by setting up an environment and adding my project to give claude access to the code base. This will explain why my prompts are brief. However, I used GenAI as a collaboarator as instructed by only prompting and copying my written code for review by GenAI.*

| Tool | What I asked | How I used the answer |
|---|---|---|
| Claude | MAI5100\hw\hw1\submissions\omesh_ramlagan\src\csp.py I need to implement isConsistentWith Provide the algorithm | I used the answer to understand the algorithm to implement it in python code |
| Claude | Review my code: isConsistentWith | I used this to review and debug my code |
| Claude | now provide the algorithm for nConflicts | I used the answer to understand the algorithm to implement it in python code |
| Claude | Review my code: nConflicts | I used this to review and debug my code |
| Claude | now provide the algorithm for backtrackingSearch | I used the answer to understand the algorithm to implement it in python code |
| Claude | Review my code: backtrackingSearch | I used this to review and debug my code |
| Claude | now provide the algorithm for mrv | I used the answer to understand the algorithm to implement it in python code |
| Claude | Review my code: mrv | I used this to review and debug my code |
| Claude | now provide the algorithm for lcv | I used the answer to understand the algorithm to implement it in python code  |
| Claude | Review my code: lcv | I used this to review and debug my code |
| Claude | now provide the algorithm for forwardChecking | I used the answer to understand the algorithm to implement it in python code |
| Claude | Review my code: forwardChecking | I used this to review and debug my code |
| Claude | now provide the algorithm for revise | I used the answer to understand the algorithm to implement it in python code |
| Claude | Review my code: revise | I used this to review and debug my code |
| Claude | now provide the algorithm for ac3 | I used the answer to understand the algorithm to implement it in python code |
| Claude | I get deque is not defined | I used this to debug my code - I realised I just needed to do an import `from collections import deque` |
| Claude | Review my code: ac3 | I used this to review and debug my code |
| Claude | now provide the algorithm for minConflicts | I used the answer to understand the algorithm to implement it in python code |
| Claude | Review my code: minConflicts | I used this to review and debug my code |
| Claude | I need to understand how to complete timetable.py buildCSP in line 83 | I used the answer to understand the algorithm to implement it in python code |
| Claude | I am getting an warning on line 215 with maxAssigns | I was getting an warning because I had vscode python type inference settings on and the warning was just alerting me because of that |
| Claude | Review my code: Exception csp.SearchLimitReached | |
| Claude | I need help understanding why minConflicts work well | I did not quite understand this concept and used the explanation to try and understand what was going on |
| Claude | What are some other constraints | I pasted my constraints I typed in written.md to see if I could identify more or to see if I was thinking on the right track |
| Claude | How to add exam length | I needed help to understand how to add this to the timetabling problem. |
| Claude | I need help on how to improve the ReflexAgent in multiAgents.py | I used this to understand the code and how I was going to extend and improve this function |
| Claude | I need the algorithm to implement the minimax agent | I used the answer to understand the algorithm to implement it in python code |
| Claude | show me code for minimax agent | I ended up asking for the code because I realised I wasn't going to get this |
| Claude | I need to implement alpha-beta pruning | I used the answer to understand the algorithm to implement it in python code |
| Claude | show me code version for alpha-beta pruning | I used this to see the code to determine if I was going on the right track |
| Claude | I need to implement the expectimax agent: show me the code | I decided to ask for the code and I typed it myself in an effort to understand what was going on |
| Claude | *pasted my constraint map for the Guyana Region Problem* Please review this constraint map for csp.py GUYANA REGIONS | |
| Claude | Create a AC-3 tracing tool | I used this to create a little visual to help me understand how to do the step by step traching for Part D1.2 |
| Claude | now help me with D2 forward checking | I needed help to understand how to approach this problem |
| Claude | now help me with D3 local search | I needed help to understand the local search and I ended up copying the output because time is/was running out |
| Claude | now help me with D4 game trees | I needed help to understand the local search and I ended up copying the output because time is/was running out |
