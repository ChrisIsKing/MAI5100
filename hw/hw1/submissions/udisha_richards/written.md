# HW1 Written Answers

**Name: Udisha Richards**
**Student ID: 1013469**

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
| ug_tiny | plain backtracking | True | 8 | 109 | 0.1 | 9 |
| ug_tiny | MRV | True | 8 | 120 | 0.1 | 5 |
| ug_tiny | MRV + LCV | True | 8 | 7032 | 1.5 | 5 |
| ug_tiny | MRV + forward checking | True | 8 | 374 | 0.5 | 6 |
| ug_tiny | MRV + MAC | True | 8 | 1929 | 0.7 | 6 |
| ug_tiny | min-conflicts | True | 11 | 924 | 0.3 | 5 |
| ug_small | plain backtracking | gave up| 50001 | 12089035 | 2280.0 | - |
| ug_small | MRV  | gave up | 50001| 13705208 | 2377.0| - |
| ug_small | MRV + LCV | gave up | 50001 | 309669686 | 40570.9 | - |
| ug_small | MRV + forward checking | True | 24 | 4398 | 1.0 | 38 |
| ug_small | MRV + MAC | True | 22 | 57899 | 12.6 | 38 |
| ug_small | min-conflicts | True | 57 | 65284 | 10.0 | 78 |
| ug_medium | plain backtracking | gave up | 50001 | 17139881 | 3014.7 |-|
| ug_medium | MRV  | gave up | 50001 | 26951140 | 4560.7 | - |
| ug_medium | MRV + LCV | True | 4702 | 141278945 | 18185.6 | 59 |
| ug_medium | MRV + forward checking | True | 161 | 15902 | 3.6 | 65 |
| ug_medium | MRV + MAC | True | 33 | 218068 | 44.1 | 63 |
| ug_medium | min-conflicts | True | 67 | 136944 | 20.6 | 110 |

### C2.2 Analysis

**What made the biggest difference.** On `ug_small`, the solvers that returned 'true' which are MRV + forward checking, MRV + MAC and min-conflicts all avoided committing to dead ends. Forward checking and MAC clean the other courses' domains right after each assignment so they noticed dead ends immediately as an empty domain instead of many assignments later. Min-conflicts never builds a partial timetable so it cannot get stuck in a doomed branch. Plain backtracking, MRV and MRV + LCV only discover a problem when they reach a course with no legal value and they gave up at 50,001 assignments.

**The constraint graph.** The graph is complete: H2 (no two courses in the same room in the same slot) can rule out any pair of courses so every pair must be neighbours. As a result, forward checking examines every unassigned course's domain after each assignment and not just a few. The degree tie-break in MRV never separates anything, because every unassigned course has the same number of unassigned neighbours so ties fall back to the order of `csp.variables`.

**Assignments versus checks (MAC vs forward checking).** MAC reduced assignments but increased the work per step:

| Instance | Assignments (FC → MAC) | Checks (FC → MAC) | Time (FC → MAC) |
|---|---|---|---|
| ug_small | 24 → 22 | 4,398 → 57,899 | 1.0 → 12.6 ms |
| ug_medium | 161 → 33 | 15,902 → 218,068 | 3.6 → 44.1 ms |

I judged the worth by checks and time, since both solvers finish in milliseconds and by that measure MAC was not worth it on either instance. A drop in assignments on `ug_medium` could matter on larger instances but at this size forward checking is cheaper overall.

**Min-conflicts.** Min-conflicts works well here because many feasible timetables exist, so a random complete assignment is usually close to one and fixing one conflict at a time merges quickly. Its weaknesses are that a `None` result only means it ran out of steps, not that no timetable exists and that its timetables had the most back-to-back exams (78 on `ug_small`, 110 on `ug_medium`). Backtracking is exhaustive so if it returns `None` without hitting the assignment limit, it has shown that no solution exists.

**Value order.** My results depend on the order of values in `buildCSP`. With slots listed first, MRV + forward checking needed 16,343 assignments on `ug_small`. Listing rooms first (smallest capacity first) brought it down to 24 in my final run.

### C2.3 Formulation critique

Two constraints the model leaves out are special accommodations and a limit of one exam per student per day.

**Special accommodations (how I would add it).** I would add a field to the data marking which students need an accessible room and a flag on each room saying whether it is accessible. For each course, if any enrolled student needs an accessible room, `unary(course, (slot, room))` returns `False` for every room that is not accessible. This is a unary constraint, so it only shrinks each course's domain and does not change the neighbours. It is a hard constraint, because a student who cannot enter the room cannot sit the exam.

**One exam per student per day.** This is similar to H1, but compares days instead of slots: two courses that share a student must be on different days, using `data.days[slot]`. It would be a binary constraint, and I would treat it as soft because an instance may not have enough days to guarantee it for every student. It could be scored like `backToBack`.

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:
**Setup.** Domains start as D4 = {R}, D10 = {G}, and {R, G, B} for every other region. The constraint graph (from `GUYANA_REGIONS`) has 18 edges: 1-2, 1-7, 2-3, 2-7, 3-4, 3-7, 3-10, 4-5, 4-10, 5-6, 5-10, 6-8, 6-9, 6-10, 7-8, 7-10, 8-9, 8-10. [constraint graph is inserted as a pdf in the submissions folder.]

2. AC-3 trace (queue and domain reductions, in order):
**Queue.** I start with every arc (Xi, Xj), sorted by Xi then Xj. When a revision shrinks Xi, I add (W, Xi) for each neighbour W of Xi except Xj. Arcs that were already revised and re-added later are marked "(again)". Rows marked * remove nothing and were added for completeness.

| # | Arc revised | Values removed | New domain | Arcs added to queue |
|---|---|---|---|---|
| 1 | (1,2) | none | D1 = {R,G,B} | none |
| 2 | (1,7) | none | D1 = {R,G,B} | none |
| 3 | (2,1) | none | D2 = {R,G,B} | none |
| 4 | (2,3) | none | D2 = {R,G,B} | none |
| 5 | (2,7) | none | D2 = {R,G,B} | none |
| 6 | (3,2)* | none | D3 = {R,G,B} | none |
| 7 | (3,4) | Red | D3 = {G,B} | (2,3), (7,3), (10,3) |
| 8 | (3,7) | none | D3 = {G,B} | none |
| 9 | (3,10) | Green | D3 = {B} | (2,3), (4,3), (7,3) |
| 10 | (4,3) | none | D4 = {R} | none |
| 11 | (4,5) | none | D4 = {R} | none |
| 12 | (4,10) | none | D4 = {R} | none |
| 13 | (5,4) | Red | D5 = {G,B} | (6,5), (10,5) |
| 14 | (5,6) | none | D5 = {G,B} | none |
| 15 | (5,10) | Green | D5 = {B} | (4,5), (6,5) |
| 16 | (6,5) | Blue | D6 = {R,G} | (8,6), (9,6), (10,6) |
| 17 | (6,8) | none | D6 = {R,G} | none |
| 18 | (6,9) | none | D6 = {R,G} | none |
| 19 | (6,10) | Green | D6 = {R} | (5,6), (8,6), (9,6) |
| 20 | (7,1) | none | D7 = {R,G,B} | none |
| 21 | (7,2) | none | D7 = {R,G,B} | none |
| 22 | (7,3) | Blue | D7 = {R,G} | (1,7), (2,7), (8,7), (10,7) |
| 23 | (7,8) | none | D7 = {R,G} | none |
| 24 | (7,10) | Green | D7 = {R} | (1,7), (2,7), (3,7), (8,7) |
| 25 | (8,6) | Red | D8 = {G,B} | (7,8), (9,8), (10,8) |
| 26 | (8,7) | none | D8 = {G,B} | none |
| 27 | (8,9)* | none | D8 = {G,B} | none |
| 28 | (8,10)* | Green | D8 = {B} | (6,8), (7,8), (9,8) |
| 29 | (9,6) | Red | D9 = {G,B} | (8,9) |
| 30 | (9,8) | Blue | D9 = {G} | (6,9) |
| 31 | (10,3) | none | D10 = {G} | none |
| 32 | (10,4) | none | D10 = {G} | none |
| 33 | (10,5) | none | D10 = {G} | none |
| 34 | (10,6) | none | D10 = {G} | none |
| 35 | (10,7) | none | D10 = {G} | none |
| 36 | (10,8) | none | D10 = {G} | none |
| 37 | (1,7) (again) | Red | D1 = {G,B} | (2,1) |
| 38 | (2,1) (again) | none | D2 = {R,G,B} | none |
| 39 | (2,3) (again) | Blue | D2 = {R,G} | (1,2), (7,2) |
| 40 | (2,7) (again) | Red | D2 = {G} | (1,2), (3,2) |
| 41 | (1,2) (again) | Green | D1 = {B} | (7,1) |
| 42 | all remaining arcs | none | no change | none |

Final colouring:  D1 = {B}, D2 = {G}, D3 = {B}, D4 = {R}, D5 = {B}, D6 = {R}, D7 = {R}, D8 = {B}, D9 = {G}, D10 = {G}.

3. What AC-3 alone tells you:
AC-3 indicates that every domain ends in a single value so AC-3 found the unique colouring with no search needed. Since region 4 and region 10 were given a value initially, this forced a reduction across the map. 

4. Why two colours are impossible:
Guyana cannot be coloured with two colours because when 3 regions link, e.g. 3, 4 and 10 or 6, 8 and 9, they form a triangle which all border each other. A graph with a triangle needs at least three different colours since they all touch. With only two colours, two of the regions' colours would have to match. Therefore, two colours can never work  for Guyana. 

### D2. Backtracking with forward checking (R&N 6.8, adapted)

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = R | A1:R, A2:GB, A3:RGB, A4:RGB, H:GB, T:RGB, F1:RGB, F2:RGB | no |
| 2 | H = G | A1:R, A2:B, A3:RB, A4:RB, H:G, T:RB, F1:RGB, F2:RGB | no |
| 3 | A4 = R | A1:R, A2:B, A3:B, A4:R, H:G, T:RB, F1:RGB, F2:RGB | no |
| 4 | F1 = R | A1:R, A2:B, A3:B, A4:R, H:G, T:B, F1:R, F2:RGB | no |
| 5 | A2 = B | A1:R, A2:B, A3:{}, A4:R, H:G, T:B, F1:R, F2:RGB | yes (A3 empty) |
| 6 | F1 = G (undo 4-5) | A1:R, A2:B, A3:B, A4:R, H:G, T:RB, F1:G, F2:RGB | no |
| 7 | A2 = B | A1:R, A2:B, A3:{}, A4:R, H:G, T:RB, F1:G, F2:RGB | yes (A3 empty) |
| 8 | F1 = B (undo 6-7) | A1:R, A2:B, A3:B, A4:R, H:G, T:R, F1:B, F2:RGB | no |
| 9 | A2 = B | A1:R, A2:B, A3:{}, A4:R, H:G, T:R, F1:B, F2:RGB | yes (A3 empty) |
| 10 | A4 = B (F1 has no values left, so back up to A4 and undo 3-9) | A1:R, A2:B, A3:R, A4:B, H:G, T:RB, F1:RGB, F2:RGB | no |
| 11 | F1 = R | A1:R, A2:B, A3:R, A4:B, H:G, T:B, F1:R, F2:RGB | no |
| 12 | A2 = B | A1:R, A2:B, A3:R, A4:B, H:G, T:B, F1:R, F2:RGB | no |
| 13 | F2 = R | A1:R, A2:B, A3:R, A4:B, H:G, T:B, F1:R, F2:R | no |
| 14 | A3 = R | A1:R, A2:B, A3:R, A4:B, H:G, T:B, F1:R, F2:R | no |
| 15 | T = B | A1:R, A2:B, A3:R, A4:B, H:G, T:B, F1:R, F2:R | no |

Final colouring: A1 = R, A2 = B, A3 = R, A4 = B, H = G, T = B, F1 = R, F2 = R. 

### D3. Local search

1. 
| Temperature T | ΔE / T | P(accept) = e^(−ΔE/T) |
|---|---|---|
| 10 | 0.2 | e^(−0.2) ≈ 0.819 (about 82%) |
| 1 | 2 | e^(−2) ≈ 0.135 (about 13.5%) |
| 0.1 | 20 | e^(−20) ≈ 2 × 10⁻⁹ (essentially 0) |

At high temperature worse moves are accepted often, so the search explores freely like a random walk. As T falls they are accepted less and less, until at low T it behaves like hill climbing. The schedule starts hot to avoid committing to a poor region early, then cools so the search settles. If it started cold, it would get stuck in the first local minimum.

2.  
In N-queens (one queen per column, cost = attacking pairs), a local minimum is a board that still has conflicts but where every single-queen move within its column leaves the cost the same or higher. Hill climbing stops there even though the board is not a solution. A random restart escapes by starting over from a new random board. Simulated annealing escapes by sometimes accepting a move that increases conflicts which lets it climb out of the dip and head toward a better region.

### D4. Game trees

1. Root value, action and leaves not evaluated:
Minimax values (bottom-up): 
 - MAX nodes are 12, 8 | 6, 16 | 2, 9. 
 - MIN nodes are 8, 6, 2. 
 - The root is max(8, 6, 2) = 8.

Root value = 8. MAX should take the left action.

Alpha-beta, left to right:

| Node | alpha, beta on entry | Value | Pruned? |
|---|---|---|---|
| Root | (−∞, +∞) | 8 | |
| Left MIN | (−∞, +∞) | 8 | no |
| Left-left MAX (3, 12) | (−∞, +∞) | 12 | no |
| Left-right MAX (8, 2) | (−∞, 12) | 8 | no |
| Middle MIN | (8, +∞) | ≤ 6 | yes, after its first child |
| Middle-left MAX (4, 6) | (8, +∞) | 6 | no |
| Middle-right MAX (16, 5) | not visited | | pruned |
| Right MIN | (8, +∞) | ≤ 2 | yes, after its first child |
| Right-left MAX (2, 1) | (8, +∞) | 2 | no |
| Right-right MAX (7, 9) | not visited | | pruned |

After the left MIN returns 8, the root has alpha = 8. In the middle branch the first MAX child returns 6, which is ≤ 8, so MIN can only be 6 or lower and MAX will never choose it. The right branch is pruned the same way after its first child returns 2.

Leaves not evaluated: 16, 5, 7, 9.

2. Expectimax root value and action; why Pacman might prefer expectimax:

Replace each MIN node with the average of its two children:
- left: (12 + 8) / 2 = 10
- middle: (6 + 16) / 2 = 11
- right: (2 + 9) / 2 = 5.5

New root value = 11 and the action is the middle branch.

Pacman might prefer expectimax because real ghosts do not always play the move that is worst for Pacman. Some move randomly or sub-optimally. Minimax assumes the worst case and can make Pacman too cautious, rejecting a move that is good on average. Expectimax models that uncertainty.

3. Non-zero-sum games:
Alpha-beta pruning relies on the game being zero-sum so what is bad for one player is good for the other player. That is what lets a bound on the opponent's best reply rule out a whole branch. If the players have different utility functions, the opponent chooses what is best for its own utility, not what is worst for the other. A branch that looks bad for one player may still be what the opponent picks, so the bounds no longer justify pruning and in general alpha-beta cannot prune safely.

---

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| Claude | What `isConsistentWith` should check, then a simpler explanation when I didn't follow. | Claude gave me the loop skeleton and a map-colouring (crayon) analogy. I answered the analogy by hand, typed the function into `csp.py` myself and tested it. I can explain that it only checks assigned neighbours and returns False on the first clash. |

| Claude | How to adapt `isConsistentWith` to count clashes for `nConflicts`. | Claude gave hints and a fill-in-the-blank template after my first attempt, and corrected a missing `count = 0`, a stray `return False`, a typo, and where `count = count + 1` goes. I wrote the final version myself and tested it. | 

| Claude | How to write `forwardChecking`: what it should do after assigning a variable, how to record removed values so they can be undone and how to handle a dead end. | Claude explained it with the map-colouring example and gave me a skeleton with blanks. I answered the "what's left on Mahaica-Berbice's list" question by hand, filled in the blanks, and fixed the wiggly lines (using `var` and `value`, and `csp` instead of `self`). Claude gave me the dead-end code that restores removed values and returns `None`. I tested it on the Guyana map and can explain each step. |

| Claude | How to write `mrv`: how to pick the next variable and break ties. | Claude gave me a skeleton with blanks and the `(len(domains[v]), -count)` trick. I filled the blanks, Claude corrected `B not assignment` to `B not in assignment` and the undefined name to `count`, and I tested it on the Guyana map. |

| Claude | How to write `lcv`: how to order values so the least constraining one comes first. | Claude gave me a skeleton with three blanks and the `sorted(key=...)` idea. I filled in the blanks (Claude fixed an indentation bug that made it return `None`, and tested it on the Guyana map. |

| Claude | How to write `backtrackingSearch` and what has to be undone when a value fails. | Claude explained the idea step by step and gave me an outline and a skeleton with blanks. I filled the blanks, read through the undo steps, and tested it with the q6 autograder. |

| Claude | How to write `revise` for arc consistency. | Claude explained it with the map example and gave me a skeleton with blanks. I filled them in, Claude corrected my explanation of `found`/`break` (found means a matching value exists), and I tested it on the Guyana map. |

| Claude | How AC-3 works and how to write `ac3`: which pairs go back on the queue after a removal. | Claude explained it with the map example. I then write the code and  Claude corrected `== []` to `== 0` and `!= Xi` to `!= Xj`, and I tested it on the Guyana map. |

| Claude | How `mac` maintains arc consistency and how to undo its removals. | Claude explained it and gave me a skeleton with four blanks. I filled them in, Claude corrected `saved` to `saved[v]` and the empty slot in the pair, and I tested it with the q7 autograder. |

| Claude | How min-conflicts works and how to write `minConflicts`. | Claude explained it with the map example and gave me a skeleton with three blanks. I filled them in, Claude corrected `=` to `==` and `rng.choice(best)` to `rng.choice(ties)`, and I tested it with the q8 autograder. |

| Claude | How to model UG exam timetabling as a CSP: variables, values, neighbours, unary vs binary constraints. | Claude explained the modelling and gave me a skeleton with blank spaces to fill out. I filled them in and Claude corrected `B in A` to `B in data.clashes[A]`, and I tested it. |
| Claude | Why `MRV + forward checking` used 16,343 assignments on `ug_small` (limit 1000). | Claude's first two guesses (restoring domain order) did not help. Claude then suggested an experiment reordering the domain values, I ran it, and found rooms-outer ordering gave 64 assignments. I changed `buildCSP` to order by room size. |

| Claude | To give me a feedback on my draft. | Claude explained the structure gave me guiding questions and sentence frames and pointed out gaps in my drafts (for example, I had left out why the graph is complete and what min-conflicts cannot prove). I wrote the reasoning and chose my own conclusion on MAC. Claude then tidied the wording of my final draft and I checked every number against my results table. |

| Claude | To explain how a formulation critique is written. | I chose the two constraints (special accommodations and one exam per student per day) and my idea of a unary check. Claude pointed out that I needed to say which rooms are accessible and that the constraint is hard and I wrote the critique and claude tidied it. |

| Claude | How to do AC-3 by hand for the Guyana colouring (D1): how to set up the queue, what to write in each row, and which arcs to add after a removal. | Claude explained the method and the rule for adding arcs. I drew the constraint graph and worked out the trace myself, row by row. |

| Claude | Checking my AC-3 trace as I sent it page by page. | Claude pointed out errors (the domain for region 4 in the (4,x) rows, the (8,7) row removing Green when it removes nothing, the misaligned New Domain column, the D10 typo, and missing rows such as (3,2)). I corrected my working each time. |

| Claude | Formatting my trace as a markdown table for `written.md`. | Claude turned my handwritten rows into one table and added the missing rows (3,2), (8,9) and (8,10), marked with *. I checked it against my notebook. |

| Claude | Feedback on my answers to D1 parts 3 and 4 (what AC-3 alone tells us, and why two colours are impossible). | I wrote both answers myself. Claude confirmed the reasoning and pointed out typos and wording to tighten which I fixed. |

| Claude | How to do backtracking with forward checking by hand (D2), and why my first attempt used the wrong variable order. | Claude explained the method, caught the wrong order and the merged row 8, and filled in rows 13 to 15 and the table format. I did rows 1 to 12 myself and checked the rest against my own working. |

| Claude | D3 local search: the simulated annealing probabilities and the N-queens local minimum. | Claude explained the formula and I computed the exponents myself. | 

| Claude | How to do alpha-beta pruning and expectimax by hand on the D4 game tree and what the non-zero-sum question is asking. | Claude explained the method (alpha and beta, when a branch is pruned, how to average chance nodes) and asked me to compute the minimax values first. I used that to check my own understanding of the tree. |

| Claude | Filling in the D4 answers in the `written.md` template. | Claude worked the tree and drafted the answers: root value 8 via the left action, unevaluated leaves 16, 5, 7 and 9, expectimax root value 11 via the middle action, and the non-zero-sum explanation. I checked the pruning and values against my own working and reworded the explanations. |

| Claude | Asking Claude to explain the alpha-beta table. | Claude explained what alpha, beta, value and pruned mean and walked through each row. I used it to check that I could redo the pruning myself. |

| Claude | How to write the reflex agent's evaluation function (q1): which features to use. | Claude explained the idea (food distance as a reciprocal, penalty for nearby non-scared ghosts) and gave a skeleton with blanks. I filled them in, fixed what was failing at first, and tested with the q1 autograder. |

| Claude | How to write multi-agent minimax (q2): how agent turns and depth work with several ghosts. | Claude explained the structure and gave a skeleton with three blanks. I answered the agent-order and depth questions myself Claude supplied the blank answers (0, max, min) after my first attempts and I tested it with the q2 autograder. |

| Claude | How to extend my minimax (q2) to alpha-beta pruning (q3) and why pruning must not use equality. | My answers to the pruning questions were wrong, so Claude explained the equality rule and how alpha updates at the root, then provided a code template for me to fill up different parts and I did. |

| Claude | How to turn minimax into expectimax (q4): what ghost nodes should return. | Claude explained that random ghosts return the average of their children instead of the minimum. I copied my q2 getAction function into ExpectimaxAgent and changed the ghost line to the average and tested it with the q4 autograder. |

| Claude | How to design the q5 evaluation function: which features of a state matter (food distance, pellets left, capsules, ghosts). | Claude explained the idea and gave a skeleton with three blanks (`nearestFood + 1`, `capsules`, and the ghost penalty of 500). I filled them in, ran the q5 autograder, and got 10 wins out of 10 with an average score of 1044.5. |
| Claude | Explaining each line of the q5 function and the reasoning behind the weights. | My first explanations were wrong (I thought the function scares the ghosts), so Claude corrected them. The function only scores states: the pellet penalty rewards eating food, and the large ghost penalty makes the search avoid being caught. I can now explain this in my own words. | 










