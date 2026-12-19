# HW1 Written Answers

**Name: MOWAVIA WILLIAMS**
**Student ID: 1044810**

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
| ug_tiny | plain backtracking | Yes | 8 | 109 | 0.1 | 9 |
| ug_tiny | MRV | Yes | 8 | 120 | 0.1 | 5 |
| ug_tiny | MRV + LCV | Yes | 8 | 7032 | 1.3 | 5 |
| ug_tiny | MRV + forward checking | Yes | 8 | 374 | 0.2 | 6 |
| ug_tiny | MRV + MAC | Yes | 8 | 1929 | 1.0 | 6 |
| ug_tiny | min-conflicts | Yes | 11 | 602 | 0.2 | 5 |
| ug_small | plain backtracking | Gave up | 50001 | 12089035 | 3261.4 | - |
| ug_small | MRV | Gave up | 50001 | 13705208 | 3544.6 | - |
| ug_small | MRV + LCV | Gave up | 50001 | 309669686 | 46335.7 | - |
| ug_small | MRV + forward checking | Yes | 64 | 5422 | 1.7 | 38 |
| ug_small | MRV + MAC | Yes | 22 | 57899 | 14.9 | 38 |
| ug_small | min-conflicts | Yes | 57 | 40052 | 8.1 | 78 |
| ug_medium | plain backtracking | Gave up | 50001 | 17139881 | 3537.5 | - |
| ug_medium | MRV | Gave up | 50001 | 26951140 | 5222.5 | - |
| ug_medium | MRV + LCV | Yes | 4702 | 141278945 | 18887.9 | 59 |
| ug_medium | MRV + forward checking | Yes | 203 | 17282 | 6.8 | 63 |
| ug_medium | MRV + MAC | Yes | 33 | 218068 | 62.3 | 63 |
| ug_medium | min-conflicts | Yes | 67 | 83970 | 24.3 | 110 |


### C2.2 Analysis

MAC made fewer assignments because it performed additional constraint checks to determine how an assignment would affect the remaining unassigned variables. However, these additional checks increased the processing time. 

Based on my experimental results, I would recommend MRV+ Forward Checking because it consumed less time and completed the task faster. For the medium instance, Forward Checking took 6.8 ms compared to MAC's 62.3 ms. While MAC goes the extra mile to check the remaining unassigned variables, it cannot guarantee that future assignments will be conflict-free. 

Min-conflicts is useful for large problems because it assigns values to all variables and then changes individual assignments to reduce conflicts. It does not systematically explore every possible combination. In my experiment, Min-conflicts successfully solved all three instances. However, unlike exhaustive Backtracking, Min-conflicts cannot prove that no solution exists if it fails to find one.

LCV required additional constraint checks to determine which value would eliminate the fewest options for the remaining unassigned variables. Based on my experimental results, these additional checks were not worth the processing time. For the medium instance, MRV + Forward Checking produced a valid timetable in 6.8 ms compared to MRV + LCV, which took 18,887.9 ms. Therefore, MRV + Forward Checking was more efficient in this experiment.

MRV prioritises exams with the fewest available options. However, MRV alone failed to solve the small and medium instances within the assignment limit. Combining MRV with Forward Checking produced better results because Forward Checking removes conflicting values from the remaining domains and identifies conflicts early, reducing unnecessary assignments and processing time.

The constraint graph is highly connected because exams may share students, lecturers or compete for the same rooms. This increases the number of constraint checks performed by LCV. Forward Checking was more efficient in my experiment because it removed conflicting values after each assignment rather than evaluating the impact of every possible value before making an assignment.

### C2.3 Formulation critique

1. Student availability, particularly for students who are employed.
2. Limiting students to one examination per day to allow adequate preparation time.
To incorporate student availability into the model, I would introduce a list of unavailable time slots for each student. Before scheduling an examination, the system would check the availability of all students enrolled in that course and remove conflicting time slots from its domain. I would classify this as a hard constraint to prevent students from missing examinations due to work commitments.

Potential limitation - If students have different working hours, there may be no common available time slot, making the timetable impossible to solve.

### Bonus: improveTimetable (optional)

I used Hill Climbing to reduce the number of back-to-back examinations. The algorithm starts with a valid timetable and randomly selects an examination to change its room and time slot. If the change violates a hard constraint, it is rejected. If the change reduces the number of back-to-back examinations without violating any hard constraints, it is accepted. This process is repeated for up to 2,000 iterations.

For the ug_medium instance, the number of back-to-back examinations decreased from 63 to 60, representing an improvement of approximately 4.76%. No hard constraints were violated.

The method improves the timetable but does not guarantee the best possible timetable.

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:

![Guyana Constraint Graph](constraint_graph.jpeg)

2. AC-3 trace (queue and domain reductions, in order):

Initial domains:

R = Red, G = Green, B = Blue.

Regions 4 and 10 have fixed colours.

D(4) = {R}
D(10) = {G}

All other regions have the initial domain {R, G, B}.

Initial queue (36 directed arcs):

(1,7), (1,2),
(2,1), (2,7), (2,3),
(3,7), (3,4), (3,2), (3,10),
(4,3), (4,5), (4,10),
(5,4), (5,6), (5,10),
(6,5), (6,8), (6,10), (6,9),
(7,1), (7,3), (7,2), (7,8), (7,10),
(8,7), (8,6), (8,10), (8,9),
(9,6), (9,8),
(10,7), (10,4), (10,6), (10,3), (10,5), (10,8).

**Domain reductions:**

| Step | Arc checked | Removed | Remaining domain | Arcs added to queue |
|---|---|---|---|---|
| 7 | (3,4) | R | G,B | (7,3), (2,3), (10,3) |
| 9 | (3,10) | G | B | (7,3), (4,3), (2,3) |
| 13 | (5,4) | R | G,B | (6,5), (10,5) |
| 15 | (5,10) | G | B | (4,5), (6,5) |
| 16 | (6,5) | B | R,G | (8,6), (10,6), (9,6) |
| 18 | (6,10) | G | R | (5,6), (8,6), (9,6) |
| 21 | (7,3) | B | R,G | (1,7), (2,7), (8,7), (10,7) |
| 24 | (7,10) | G | R | (1,7), (3,7), (2,7), (8,7) |
| 25 | (8,7) | R | G,B | (6,8), (10,8), (9,8) |
| 27 | (8,10) | G | B | (7,8), (6,8), (9,8) |
| 29 | (9,6) | R | G,B | (8,9) |
| 30 | (9,8) | B | G | (6,9) |
| 38 | (2,3) | B | R,G | (1,2), (7,2) |
| 53 | (1,7) | R | G,B | (2,1) |
| 54 | (2,7) | R | G | (1,2), (3,2) |
| 69 | (1,2) | G | B | (7,1) |

All other arc checks resulted in no domain reductions. The queue became empty after 74 arc checks.

**Final domains:**

D(1) = {B}, D(2) = {G}, D(3) = {B},
D(4) = {R}, D(5) = {B}, D(6) = {R},
D(7) = {R}, D(8) = {B}, D(9) = {G},
D(10) = {G}.

3. What AC-3 alone tells you:

AC-3 successfully solved this particular problem without requiring Backtracking because it reduced each region's domain to a single colour, with no conflicts between neighbouring regions. However, AC-3 alone does not guarantee a complete solution for every CSP.


4. Why two colours are impossible:

Regions 3, 4 and 10 form a triangle in the constraint graph. Since Region 4 is Red and Region 10 is Green, Region 3 cannot use either colour without violating a constraint. Therefore, a third colour, Blue, is required. This demonstrates why Guyana cannot be coloured using only two colours.

### D2. Backtracking with forward checking (R&N 6.8, adapted)

R = Red, G = Green, B = Blue.

Each cell shows the remaining domain. Assignments and backtracking are indicated in the first column.

| Assignment | A1 | H | A4 | F1 | A2 | F2 | A3 | T |
|---|---|---|---|---|---|---|---|---|
| Initial | RGB | RGB | RGB | RGB | RGB | RGB | RGB | RGB |
| A1=R | R | GB | RGB | RGB | GB | RGB | RGB | RGB |
| H=G | R | G | RB | RGB | B | RGB | RB | RB |
| A4=R | R | G | R | RGB | B | RGB | B | RB |
| F1=R | R | G | R | R | B | RGB | B | B |
| A2=B | R | G | R | R | B | RGB | Empty | B |
| Backtrack A2, F1 | R | G | R | RGB | B | RGB | B | RB |
| F1=G | R | G | R | G | B | RGB | B | RB |
| A2=B | R | G | R | G | B | RGB | Empty | RB |
| Backtrack A2, F1 | R | G | R | RGB | B | RGB | B | RB |
| F1=B | R | G | R | B | B | RGB | B | R |
| A2=B | R | G | R | B | B | RGB | Empty | R |
| Backtrack A2, F1, A4 | R | G | RB | RGB | B | RGB | RB | RB |
| A4=B | R | G | B | RGB | B | RGB | R | RB |
| F1=R | R | G | B | R | B | RGB | R | B |
| A2=B | R | G | B | R | B | RGB | R | B |
| F2=R | R | G | B | R | B | R | R | B |
| A3=R | R | G | B | R | B | R | R | B |
| T=B | R | G | B | R | B | R | R | B |

Final solution:
A1=R, H=G, A4=B, F1=R, A2=B, F2=R, A3=R, T=B.

All constraints are satisfied.

### D3. Local search

1.

| Temperature (T) | Calculation | Probability |
|---|---|---|
| 10 | e^(-2/10) = e^(-0.2) | 0.8187 |
| 1 | e^(-2/1) = e^(-2) | 0.1353 |
| 0.1 | e^(-2/0.1) = e^(-20) | 2.0611 × 10⁻⁹ |

As the temperature decreases, the probability of accepting a worse move also decreases and approaches zero. A higher temperature allows the algorithm to explore more solutions and escape local minima, while a lower temperature encourages it to settle on a good solution.

2.

Suppose an exam timetable has 60 back-to-back exams and no single-exam move reduces this number. Hill climbing would get stuck at this local minimum because it only accepts improvements.

Simulated annealing may temporarily accept a worse solution, such as 61 back-to-back exams, allowing it to explore other possibilities and potentially find a solution with fewer than 60. However, finding the optimal solution is not guaranteed.


### D4. Game trees

1. Root value, action, and leaves not evaluated:

Left branch:
MAX(3,12) = 12
MAX(8,2) = 8
MIN(12,8) = 8
Root alpha = 8

Middle branch:
MAX(4,6) = 6
Since 6 < 8, prune leaves 16 and 5.

Right branch:
MAX(2,1) = 2
Since 2 < 8, prune leaves 7 and 9.

Root minimax value: 8
Best action: Left branch
Pruned leaves: 16, 5, 7 and 9.


2. Expectimax root value and action; why Pacman might prefer expectimax:

Left branch = (12 + 8)/2 = 10

Middle branch = (6 + 16)/2 = 11

Right branch = (2 + 9)/2 = 5.5

Root value = MAX(10, 11, 5.5) = 11

Best action: Middle branch.

Pacman may prefer Expectimax because real ghosts may not always make the worst possible move for Pacman. Expectimax considers the expected outcome rather than assuming that the ghosts always act optimally against Pacman.


3. Non-zero-sum games:

Standard alpha-beta pruning cannot generally be applied to non-zero-sum games because the players have different utility functions. One player's best outcome is not necessarily the other player's worst outcome. Therefore, the assumptions used to prune branches may no longer hold.


---

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| ChatGPT | Explain search algorithms, game trees, CSPs and local search concepts. | Used simplified explanations and worked examples to improve my understanding of the concepts. |
| ChatGPT | Assist with implementing the algorithms and examination timetabling system. | Used code suggestions and generated implementations, which I incorporated and tested using the autograder. |
| ChatGPT | Assist with debugging and failed autograder tests. | Used feedback to identify and correct errors, rerunning tests to verify the corrections. |
| ChatGPT | Assist with interpreting the experimental results. | Discussed my observations and recommendations and used AI to refine my explanations. |
| ChatGPT | Guide me through the written problems and bonus task. | Used step-by-step explanations, generated code, worked solutions, calculations and tables to complete these sections. |
| ChatGPT | Review my written answers. | Used feedback to improve grammar, clarity, accuracy and formatting. |
