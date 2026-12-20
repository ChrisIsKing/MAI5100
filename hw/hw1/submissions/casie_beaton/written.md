# HW1 Written Answers

**Name:**
**Student ID:**

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

```
Starting on 12-19 at 20:10:16

Question q1
===========

Pacman emerges victorious! Score: 1238
Pacman emerges victorious! Score: 1244
Pacman emerges victorious! Score: 1239
Pacman emerges victorious! Score: 1235
Pacman emerges victorious! Score: 1233
Pacman emerges victorious! Score: 1241
Pacman emerges victorious! Score: 1246
Pacman emerges victorious! Score: 1242
Pacman emerges victorious! Score: 1239
Pacman emerges victorious! Score: 1242
Average Score: 1239.9
Scores:        1238.0, 1244.0, 1239.0, 1235.0, 1233.0, 1241.0, 1246.0, 1242.0, 1239.0, 1242.0
Win Rate:      10/10 (1.00)
Record:        Win, Win, Win, Win, Win, Win, Win, Win, Win, Win
*** PASS: test_cases\q1\grade-agent.test (4 of 4 points)
***     1239.9 average score (2 of 2 points)
***         Grading scheme:
***          < 500:  0 points
***         >= 500:  1 points
***         >= 1000:  2 points
***     10 games not timed out (0 of 0 points)
***         Grading scheme:
***          < 10:  fail
***         >= 10:  0 points
***     10 wins (2 of 2 points)
***         Grading scheme:
***          < 1:  fail
***         >= 1:  0 points
***         >= 5:  1 points
***         >= 10:  2 points

### Question q1: 4/4 ###


Question q2
===========

*** PASS: test_cases\q2\0-eval-function-lose-states-1.test
*** PASS: test_cases\q2\0-eval-function-lose-states-2.test
*** PASS: test_cases\q2\0-eval-function-win-states-1.test
*** PASS: test_cases\q2\0-eval-function-win-states-2.test
*** PASS: test_cases\q2\0-lecture-6-tree.test
*** PASS: test_cases\q2\0-small-tree.test
*** PASS: test_cases\q2\1-1-minmax.test
*** PASS: test_cases\q2\1-2-minmax.test
*** PASS: test_cases\q2\1-3-minmax.test
*** PASS: test_cases\q2\1-4-minmax.test
*** PASS: test_cases\q2\1-5-minmax.test
*** PASS: test_cases\q2\1-6-minmax.test
*** PASS: test_cases\q2\1-7-minmax.test
*** PASS: test_cases\q2\1-8-minmax.test
*** PASS: test_cases\q2\2-1a-vary-depth.test
*** PASS: test_cases\q2\2-1b-vary-depth.test
*** PASS: test_cases\q2\2-2a-vary-depth.test
*** PASS: test_cases\q2\2-2b-vary-depth.test
*** PASS: test_cases\q2\2-3a-vary-depth.test
*** PASS: test_cases\q2\2-3b-vary-depth.test
*** PASS: test_cases\q2\2-4a-vary-depth.test
*** PASS: test_cases\q2\2-4b-vary-depth.test
*** PASS: test_cases\q2\2-one-ghost-3level.test
*** PASS: test_cases\q2\3-one-ghost-4level.test
*** PASS: test_cases\q2\4-two-ghosts-3level.test
*** PASS: test_cases\q2\5-two-ghosts-4level.test
*** PASS: test_cases\q2\6-tied-root.test
*** PASS: test_cases\q2\7-1a-check-depth-one-ghost.test
*** PASS: test_cases\q2\7-1b-check-depth-one-ghost.test
*** PASS: test_cases\q2\7-1c-check-depth-one-ghost.test
*** PASS: test_cases\q2\7-2a-check-depth-two-ghosts.test
*** PASS: test_cases\q2\7-2b-check-depth-two-ghosts.test
*** PASS: test_cases\q2\7-2c-check-depth-two-ghosts.test
*** Running MinimaxAgent on smallClassic 1 time(s).
Pacman died! Score: 84
Average Score: 84.0
Scores:        84.0
Win Rate:      0/1 (0.00)
Record:        Loss
*** Finished running MinimaxAgent on smallClassic after 1 seconds.
*** Won 0 out of 1 games. Average score: 84.000000 ***
*** PASS: test_cases\q2\8-pacman-game.test

### Question q2: 5/5 ###


Question q3
===========

*** PASS: test_cases\q3\0-eval-function-lose-states-1.test
*** PASS: test_cases\q3\0-eval-function-lose-states-2.test
*** PASS: test_cases\q3\0-eval-function-win-states-1.test
*** PASS: test_cases\q3\0-eval-function-win-states-2.test
*** PASS: test_cases\q3\0-lecture-6-tree.test
*** PASS: test_cases\q3\0-small-tree.test
*** PASS: test_cases\q3\1-1-minmax.test
*** PASS: test_cases\q3\1-2-minmax.test
*** PASS: test_cases\q3\1-3-minmax.test
*** PASS: test_cases\q3\1-4-minmax.test
*** PASS: test_cases\q3\1-5-minmax.test
*** PASS: test_cases\q3\1-6-minmax.test
*** PASS: test_cases\q3\1-7-minmax.test
*** PASS: test_cases\q3\1-8-minmax.test
*** PASS: test_cases\q3\2-1a-vary-depth.test
*** PASS: test_cases\q3\2-1b-vary-depth.test
*** PASS: test_cases\q3\2-2a-vary-depth.test
*** PASS: test_cases\q3\2-2b-vary-depth.test
*** PASS: test_cases\q3\2-3a-vary-depth.test
*** PASS: test_cases\q3\2-3b-vary-depth.test
*** PASS: test_cases\q3\2-4a-vary-depth.test
*** PASS: test_cases\q3\2-4b-vary-depth.test
*** PASS: test_cases\q3\2-one-ghost-3level.test
*** PASS: test_cases\q3\3-one-ghost-4level.test
*** PASS: test_cases\q3\4-two-ghosts-3level.test
*** PASS: test_cases\q3\5-two-ghosts-4level.test
*** PASS: test_cases\q3\6-tied-root.test
*** PASS: test_cases\q3\7-1a-check-depth-one-ghost.test
*** PASS: test_cases\q3\7-1b-check-depth-one-ghost.test
*** PASS: test_cases\q3\7-1c-check-depth-one-ghost.test
*** PASS: test_cases\q3\7-2a-check-depth-two-ghosts.test
*** PASS: test_cases\q3\7-2b-check-depth-two-ghosts.test
*** PASS: test_cases\q3\7-2c-check-depth-two-ghosts.test
*** Running AlphaBetaAgent on smallClassic 1 time(s).
Pacman died! Score: 84
Average Score: 84.0
Scores:        84.0
Win Rate:      0/1 (0.00)
Record:        Loss
*** Finished running AlphaBetaAgent on smallClassic after 1 seconds.
*** Won 0 out of 1 games. Average score: 84.000000 ***
*** PASS: test_cases\q3\8-pacman-game.test

### Question q3: 5/5 ###


Question q4
===========

*** PASS: test_cases\q4\0-eval-function-lose-states-1.test
*** PASS: test_cases\q4\0-eval-function-lose-states-2.test
*** PASS: test_cases\q4\0-eval-function-win-states-1.test
*** PASS: test_cases\q4\0-eval-function-win-states-2.test
*** PASS: test_cases\q4\0-expectimax1.test
*** PASS: test_cases\q4\1-expectimax2.test
*** PASS: test_cases\q4\2-one-ghost-3level.test
*** PASS: test_cases\q4\3-one-ghost-4level.test
*** PASS: test_cases\q4\4-two-ghosts-3level.test
*** PASS: test_cases\q4\5-two-ghosts-4level.test
*** PASS: test_cases\q4\6-1a-check-depth-one-ghost.test
*** PASS: test_cases\q4\6-1b-check-depth-one-ghost.test
*** PASS: test_cases\q4\6-1c-check-depth-one-ghost.test
*** PASS: test_cases\q4\6-2a-check-depth-two-ghosts.test
*** PASS: test_cases\q4\6-2b-check-depth-two-ghosts.test
*** PASS: test_cases\q4\6-2c-check-depth-two-ghosts.test
*** Running ExpectimaxAgent on smallClassic 1 time(s).
Pacman died! Score: 84
Average Score: 84.0
Scores:        84.0
Win Rate:      0/1 (0.00)
Record:        Loss
*** Finished running ExpectimaxAgent on smallClassic after 1 seconds.
*** Won 0 out of 1 games. Average score: 84.000000 ***
*** PASS: test_cases\q4\7-pacman-game.test

### Question q4: 5/5 ###


Question q5
===========

Pacman emerges victorious! Score: 1266
Pacman emerges victorious! Score: 1365
Pacman emerges victorious! Score: 1168
Pacman emerges victorious! Score: 1367
Pacman emerges victorious! Score: 1363
Pacman emerges victorious! Score: 1357
Pacman emerges victorious! Score: 1349
Pacman emerges victorious! Score: 1357
Pacman emerges victorious! Score: 1355
Pacman emerges victorious! Score: 1343
Average Score: 1329.0
Scores:        1266.0, 1365.0, 1168.0, 1367.0, 1363.0, 1357.0, 1349.0, 1357.0, 1355.0, 1343.0
Win Rate:      10/10 (1.00)
Record:        Win, Win, Win, Win, Win, Win, Win, Win, Win, Win
*** PASS: test_cases\q5\grade-agent.test (6 of 6 points)
***     1329.0 average score (2 of 2 points)
***         Grading scheme:
***          < 500:  0 points
***         >= 500:  1 points
***         >= 1000:  2 points
***     10 games not timed out (1 of 1 points)
***         Grading scheme:
***          < 0:  fail
***         >= 0:  0 points
***         >= 10:  1 points
***     10 wins (3 of 3 points)
***         Grading scheme:
***          < 1:  fail
***         >= 1:  1 points
***         >= 5:  2 points
***         >= 10:  3 points

### Question q5: 6/6 ###


Question q6
===========

*** PASS: test_cases\q6\1_consistency.test
*** PASS: test_cases\q6\2_backtrack_map.test (10 assignments, limit 20)
*** PASS: test_cases\q6\3_backtrack_queens.test (113 assignments, limit 174)
*** PASS: test_cases\q6\4_unsolvable.test (correctly reports no solution, 12 assignments)
*** PASS: test_cases\q6\5_mrv.test
*** PASS: test_cases\q6\6_lcv.test
*** PASS: test_cases\q6\7_forward.test
*** PASS: test_cases\q6\8_fc_queens.test (153 assignments, limit 185)
*** PASS: test_cases\q6\9_fc_sudoku.test (81 assignments, limit 126)

### Question q6: 6/6 ###


Question q7
===========

*** PASS: test_cases\q7\1_revise.test
*** PASS: test_cases\q7\2_ac3.test
*** PASS: test_cases\q7\3_mac_sudoku_hard.test (1096 assignments, limit 1101)
*** PASS: test_cases\q7\4_mac_queens.test (128 assignments, limit 197)

### Question q7: 5/5 ###


Question q8
===========

*** PASS: test_cases\q8\1_mc_queens50.test (133 assignments, limit 404)
*** PASS: test_cases\q8\2_mc_queens200.test (395 assignments, limit 1190)
*** PASS: test_cases\q8\3_mc_map.test (66 assignments, limit 335)

### Question q8: 4/4 ###


Question q9
===========

*** PASS: test_cases\q9\1_structure_small.test
*** PASS: test_cases\q9\2_structure_medium.test
*** PASS: test_cases\q9\3_tiny.test (feasible timetable, 5 back-to-back exams, 8 assignments)
*** PASS: test_cases\q9\4_small_fc.test (feasible timetable, 37 back-to-back exams, 20 assignments)
*** PASS: test_cases\q9\5_medium_mac.test (feasible timetable, 82 back-to-back exams, 28 assignments)
*** PASS: test_cases\q9\6_medium_minconflicts.test (feasible timetable, 66 back-to-back exams, 344 assignments)

### Question q9: 8/8 ###


Finished at 20:10:38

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

Your grades are NOT yet registered.  To register your grades, make sure
to follow your instructor's guidelines to receive credit on your project.
```

---

## Part C: UG Exam Timetabling

### C2.1 Results table

| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |
|---|---|---|---|---|---|---|
| ug_tiny | plain backtracking |True|8 |183 |0.1 |5 |
| ug_tiny | MRV |True |8 |180 |0.2 |5 |
| ug_tiny | MRV + LCV |True |8 |7092 |3.3 |5 |
| ug_tiny | MRV + forward checking |True |8 |375 |0.9 |5 |
| ug_tiny | MRV + MAC |True |8 |2292 |4.7 |5 |
| ug_tiny | min-conflicts |True |13 |840 |5.3 |9 |
| ug_small |plain backtracking |True |20 |1833 |0.5 |45 |
| ug_small |MRV | True |806 |223420 |122.5 |69 |
| ug_small |MRV + LCV |gave up |50001 |394454828 |167618.0 |- |
| ug_small |MRV + forward checking |True |20 |4350 |2.6 |37 |
| ug_small |MRV + MAC |True |20 |65496 |84.7 |37 |
| ug_small |min-conflicts |True |35 |16492 |13.5 |80 |
| ug_medium |plain backtracking |True |28 |3983 |1.0 |98 |
| ug_medium |MRV  |True |28 |4965 |3.0 |55 |
| ug_medium |MRV + LCV |True |303 |5540340 |2665.2 |119 |
| ug_medium |MRV + forward checking |True |28 |11465 |7.1 |82 |
| ug_medium |MRV + MAC  |True |28 |252791 |247.8 |82 |
| ug_medium |min-conflicts   |True |344 |650052 |293.6 |66 |



### C2.2 Analysis
Biggest difference: forward checking made the biggest difference. Any two courses can clash over a room so the constraint graph is complete and MRV degree tie break is always tied. Ordering the courses by their real clashes such as a shared student or lecturer fixed this, cutting MRV + forward checking on ug_small assignments to 20. Forward checking works well because each assignment removes values from many neighbours (MRV alone needed 806)

LCV: not worth it because it checks every value of every unassigned neighbour (5.5 million checks on ug_medium, against 4965 for MRV) but removes nothing from the domains so it still gave up on ug_small.

Fewer assignments but more checks: on the hard Sudoku MAC used fewer assignments than forward checking (1,096 against 2,107) but four times the checks. So it was not worth it. On the timetables it only matched forward checking assignments and used 15-22 times the checks on ug_small and ug_medium.

Min-conflicts: works well because it starts with a full timetable and repairs one clash at a time, so an early bad choice can't trap it. But if it fails it can't tell you whether a solution exists. Backtracking can because it searches every possibility.


### C2.3 Formulation critique
1- Combined exams across campuses (hard constraint): one course examined in the same slot at Turkeyen and Berbice campuses needs a room on each campus
2- At most one exam per student per day (soft constraint): as a hard constraint courses that share a student would need different days. But ug_medium has 12 courses that all share students with each other and only 6 days, so no timetable would exist if it were a hard constraint.

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:
   ![Hand-drawn constraint graph of Guyana's ten regions](images/Arc_consistency_graph.jpeg)

2. AC-3 trace (queue and domain reductions, in order):
   ![Hand-written AC-3 trace](images/AC_3_hand_trace.jpeg)

3. What AC-3 alone tells you: it never empties a domain, so the problem is not ruled out. Every domain ends as a single value and that set of values satisfies every edge. So AC-3 alone solves the problem and no search is needed. Beacuse each step leaves some region next to two regions of different colours which forces its third colour and this chain reaches the whole map. 

4. Why two colours are impossible: the Guyana graph contains triangles for example R4–R5–R10 (Demerara-Mahaica, Mahaica-Berbice and Upper Demerara-Berbice all border each other). Since the three regions of a triangle must all be different colours, at least 3 colours are needed.

### D2. Backtracking with forward checking (R&N 6.8, adapted)

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = | | |

Final colouring:

### D3. Local search

1.
2.

### D4. Game trees

1. Root value, action, and leaves not evaluated:
   ![Hand-drawn constraint graph of Guyana's ten regions](images/Alpha_beta_hand_draw.jpeg)

2. Expectimax root value and action; 
   ![Hand-drawn constraint graph of Guyana's ten regions](images/expectimax_vs_minimax.jpeg)


    Why Pacman might prefer expectimax: pacman might prefer expectimax because the real ghosts move randomly, while minimax always assumes the worst.

3. Non-zero-sum games:
Alpha-beta cannot prune because it relies on one player's gain being the other's loss, so a limit on one
score also limits the other. With separate utility functions that link is gone so a skipped branch might be good for
both players.
---

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| Claude Code (Claude Opus 5.5), 2026-12-14 | Asked it to analyze the homework repository and create a `CLAUDE.md` guide (setup; no homework question was asked). | It read the handout, starter code and test files, ran the autograder on the unmodified starter code (0/48), and wrote a guide to the commands, code structure and course rules. The guide is kept outside the repository. It also pointed out the deadline, the missing fork and commits, and that the autograder loads `csp.py` twice. No solution code or written answers were produced. |
| Claude Code (Claude Opus 5.5), 2026-12-14 | Asked it to keep this Generative AI log, recording how it is used and in what contexts. | It wrote the entries in this table. |
| Claude Code (Claude Opus 5.5), 2026-12-14 | Asked it to check and vet my Part B code (q6, q7, q8 in `csp.py`), which was already implemented. | It reviewed the code, ran the autograder (q6 6/6, q7 5/5, q8 4/4) and compared the solver with brute force on 4,000 random CSPs, finding no mismatches. It suggested handling empty domains in `ac3` and `minConflicts`, speeding up `minConflicts`, and fixing comment typos.|
| Claude Code (Claude Opus 5.5), 2026-12-15 | Part C, q9: my `buildCSP` in `timetable.py` was getting 0 from the autograder, and MRV gave up while other solvers succeeded. Asked for help finding out why. | It found that the model was correct, but the order of values in the domains made the search exceed the autograder's assignment limit. It suggested the fix (list the `(slot, room)` values room by room instead of slot by slot), gave me the exact replacement line for `domains`, and tested it on a separate copy and on shuffled instances. It also explained why MRV without inference gives up and why min-conflicts gets stuck on `ug_medium`. I replaced line 87 in timetable.py but this still scored zero for question 9|
| GPT 6, 2026-12-15 | Part C, q9: my `buildCSP` in `timetable.py` was getting 0 from the autograder, and MRV gave up while other solvers succeeded. Asked for help finding out why. | Said the fix was to list the courses in buildCSP by how many others they really clash with (shared student or lecturer), most first, instead of in file order. I did this and it worked because the room rule links every course to every other, so MRV's degree tie-break is always tied and falls back to list order, which now places the hardest courses first while there are still slots free for them. |
| Claude Code (Claude Opus 5.5), 2026-12-15 | Asked it to check and vet my updated `buildCSP` in `timetable.py` (the GPT 6 suggestion above) and `written.md`. | It reviewed the code, ran the autograder (q9 8/8) and the three Part C experiments, and tested the course ordering on 40 shuffled versions each of `ug_small` and `ug_medium`, where it did better than Claude's earlier room-by-room suggestion. It confirmed the explanation of the tied degree heuristic, pointed out that min-conflicts can still get stuck on `ug_medium`, and listed what is unfinished in `written.md`. |
| Claude Code (Claude Opus 5.5), 2026-12-17 | Part C: asked why MRV + LCV gives up on `ug_small` but solves `ug_tiny` and `ug_medium`, while q9 still gets full marks from autograder. | It traced the search and explained the cause: without inference the domains never shrink, so LCV scores ignore which slots are already used; on `ug_small` the 9th assignment makes the problem unsolvable and the search never gets back to it within 50,000 assignments. It also noted that q9 has no LCV test.|
| Claude Code (Claude Opus 5.5), 2026-12-17 | Submission: I had cloned the course repository instead of forking it. Asked how to get my work into a repository on my own GitHub account. | It checked the state of my local repository and gave me the steps and git commands for forking, changing the remotes, committing and pushing. I followed these steps connect to my existing repo form from HW0|
| Claude Code (Claude Opus 5.5), 2026-12-17 | Part A, q1: asked for a simple explanation of what `ReflexAgent` in `multiAgents.py` does and which parts could be improved. | It explained `getAction` and `evaluationFunction`, ran q1 on the starter code (0/4, 1 win in 10), and suggested features to consider: distance to food, distance to ghosts, scared ghosts and stopping. |
| Claude Code (Claude Opus 5.5), 2026-12-17 | Part A, q1: asked it to check the closest-food bonus I added to `evaluationFunction` in `multiAgents.py`. | It reviewed the code, ran the autograder (q1 4/4) and played extra games on other layouts and random seeds. It confirmed the food bonus is correct, and suggested adding a ghost penalty and removing the debug print. No code was written. |
| Claude Code (Claude Opus 5.5), 2026-12-17 | Part A, q1: asked what was going wrong in the closest-ghost penalty I wrote in `evaluationFunction` (`multiAgents.py`). | It found the bug (`closestGhost` starts as `None`, which cannot be compared with a number), suggested starting it at `float('inf')`, and pointed out that scared ghosts are still penalised. I applied this change and it worked |
| Claude Code (Claude Opus 5.5), 2026-12-19 | Part D, D1: asked how to insert photos of my hand-drawn constraint graph and AC-3 trace into `written.md`. | It explained where to save the images and the Markdown syntax for showing them. Formatting help only. |
