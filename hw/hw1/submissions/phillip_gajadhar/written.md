# HW1 Written Answers

**Name:**
**Student ID:**

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

```
```

---

## Part C: UG Exam Timetabling

### C2.1 Results table

| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |
|---|---|---|---:|---:|---:|---:|
| ug_tiny | plain backtracking | Yes | 8 | 147 | 0.0 | 7 |
| ug_tiny | MRV | Yes | 8 | 138 | 0.1 | 7 |
| ug_tiny | MRV + LCV | Yes | 8 | 7,050 | 0.6 | 7 |
| ug_tiny | MRV + forward checking | Yes | 8 | 385 | 0.1 | 5 |
| ug_tiny | MRV + MAC | Yes | 8 | 2,358 | 0.7 | 5 |
| ug_tiny | min-conflicts | Yes | 16 | 1,205 | 0.2 | 8 |
| ug_small | plain backtracking | Gave up | 50,001 | 14,437,648 | 1,344.7 | — |
| ug_small | MRV | Gave up | 50,001 | 17,815,073 | 1,748.0 | — |
| ug_small | MRV + LCV | Gave up | 50,001 | 85,305,410 | 7,214.7 | — |
| ug_small | MRV + forward checking | Yes | 20 | 4,538 | 0.7 | 45 |
| ug_small | MRV + MAC | Yes | 20 | 66,418 | 15.2 | 45 |
| ug_small | min-conflicts | Yes | 154 | 141,540 | 13.3 | 100 |
| ug_medium | plain backtracking | Gave up | 50,001 | 17,080,278 | 1,637.9 | — |
| ug_medium | MRV | Yes | 28 | 5,584 | 1.1 | 77 |
| ug_medium | MRV + LCV | Yes | 28 | 1,101,224 | 81.0 | 87 |
| ug_medium | MRV + forward checking | Yes | 28 | 11,463 | 2.2 | 63 |
| ug_medium | MRV + MAC | Yes | 28 | 254,124 | 56.5 | 63 |
| ug_medium | min-conflicts | Yes | 338 | 628,277 | 58.3 | 112 |

Each row reports one run with the default settings. Times are rounded to 0.1 ms. “Gave up” means the solver stopped when its assignment counter exceeded 50,000. A dash indicates that no timetable was available to score.

### C2.2 Analysis

MRV with forward checking solved all three instances without backtracking. On `ug_small`, it needed only 20 assignments, while plain backtracking, MRV alone and MRV with LCV exceeded 50,000. Every course can compete with every other course for a room, so all unassigned courses tie on degree. Forward checking updates MRV's choices by removing unavailable rooms and conflicting slots. The complete graph also makes LCV expensive because it scores values against every unassigned neighbour. On `ug_medium`, adding LCV to MRV increased checks from 5,584 to 1,101,224 without saving any assignments. On `ug_tiny`, MAC's extra propagation used fewer assignments than min-conflicts (8 versus 16) but more checks (2,358 versus 1,205) and took longer (0.7 versus 0.2 ms). Min-conflicts solved all three instances because moving one exam can resolve several clashes at once. Only exhaustive backtracking can prove infeasibility among these methods. Reaching a search limit leaves the question open.

### C2.3 Formulation critique

The model overlooks room accessibility and daily exam limits. Accessibility can be enforced as a unary hard constraint by extending unary() to reject inaccessible rooms for courses with students requiring accessible facilities. Limiting students to one examination per day could be a soft constraint.

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:
2. AC-3 trace (queue and domain reductions, in order):
3. What AC-3 alone tells you:
4. Why two colours are impossible:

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
2. Expectimax root value and action; why Pacman might prefer expectimax:
3. Non-zero-sum games:

---

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| Codex | Q6–Q8 — Explain constraint satisfaction, recursive backtracking, variable and value ordering, forward checking, arc consistency and min-conflicts. Suggest approaches for applying these techniques. | Used walkthroughs and reviewed suggested code (vetted through autograder tests) for backtracking, MRV, LCV, forward checking, AC-3, MAC and min-conflicts. |
| Codex | Q9 — Explain how to formulate examination scheduling as a CSP, represent unary and binary constraints, and determine appropriate course neighbours and ordering. | Reviewed suggested code for scheduling constraints and test results to refine course ordering. |
| Codex | C2.1 — Runn solver experiments across the three datasets and organizing the performance metrics into a results table. | Codex ran six solvers on three datasets and filled in the results table. |
| Codex | Q1–Q5 — Explain heuristic evaluation, weight selection, recursive game-tree search, alpha-beta pruning and probabilistic ghost behaviour. Suggest suitable coding approaches | Used walkthroughs and reviewed suggested code (vetted through autograder tests) for heuristics, minimax, alpha-beta pruning and expectimax. |
| Codex | General debugging and documentation — I used Codex to effeciently debug errors, validate solutions and refine documentation. | Used debugging help, autograder runs, extra tests and suggested wording for documentation. |
