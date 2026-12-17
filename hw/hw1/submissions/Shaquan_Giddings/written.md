# HW1 Written Answers

**Name: Shaquan Giddings**
**Student ID: 1037224**

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

```
Provisional grades
==================
Question q1: 2/4
Question q2: 5/5
Question q3: 5/5
Question q4: 5/5
Question q5: 0/6
Question q6: 6/6
Question q7: 5/5
Question q8: 4/4
Question q9: 8/8
------------------
Total: 40/48
```

---

## Part C: UG Exam Timetabling

### C2.1 Results table

| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |
|---|---|---|---|---|---|---|
| ug_tiny | plain backtracking | True | 8 | 109 | 0.1 | 9 |
| ug_tiny | MRV | True | 8 | 120 | 0.1 | 5 |
| ug_tiny | MRV + LCV | True | 8 | 7032 | 0.6 | 5 |
| ug_tiny | MRV + forward checking | True | 8 | 374 | 0.1 | 6 |
| ug_tiny | MRV + MAC | True | 8 | 2107 | 0.5 | 6 |
| ug_tiny | min-conflicts | True | 11 | 602 | 0.1 | 5 |
| ug_small | plain backtracking | gave up | 50001 | 12194741 | 1146.2 | - |
| ug_small | MRV | gave up | 50001 | 14431820 | 1457.1 | - |
| ug_small | MRV + LCV | gave up | 50001 | 361941525 | 28313.1 | - |
| ug_small | MRV + forward checking | True | 24 | 4398 | 0.7 | 38 |
| ug_small | MRV + MAC | True | 22 | 62884 | 13.8 | 38 |
| ug_small | min-conflicts | True | 98 | 84550 | 8.0 | 36 |
| ug_medium | plain backtracking | gave up | 50001 | 15671282 | 1478.4 | - |
| ug_medium | MRV | gave up | 50001 | 27130363 | 2477.7 | - |
| ug_medium | MRV + LCV | True | 551 | 4242253 | 306.8 | 53 |
| ug_medium | MRV + forward checking | True | 161 | 15738 | 2.0 | 67 |
| ug_medium | MRV + MAC | True | 33 | 238482 | 48.3 | 66 |
| ug_medium | min-conflicts | True | 79 | 109728 | 10.3 | 62 |
### C2.2 Analysis


The techniques that made the biggest difference seem to be MRV + FC and MRV + MAC. These two turned the "gave up" output into "solved" for the ug_small instance, and cuts the assignment count by orders of magnitude (hundreds or thousands of times fewer) on ug_medium. Similar results were observed when running with a maximum of 100,000 and 500,000 assignments. Plain backtracking would only check a value against courses that already have an assignment, if a choice left a course with no valid value 15 levels above then it must backtrack all the way back to it undoing unrelated choices. Hence the 50,000 assignments. Forward checking would now prune the unassigned neighbors of a course, so if any course runs out of values the search will find out immediately. This gives MRV real information, since every node has the same degree so the degree tie-breaker is useless. MAC goes even further by propagating between unassigned courses, cutting the assignments from 161 to 33 on the ug_medium instance. Min-conflicts work so well because solutions are abundant, with more places to put an exam than there are exams. Committing to an early bad choice is not a problem siince it begins  with a completely incorrect timetable, repairing whichever course conflicting.

### C2.3 Formulation critique

Students studying MGT1056 can only use Education Lecture Theatre or George Walcott Lecture Theatre
- I would use the unary function to check the constraint, like this:
```
   
   allowedRooms = {"MGT1056": {"Education Lecture Theatre", "George Walcott Lecture Theatre"}}
        
        if C in allowedRooms and room not in allowedRooms[C]:
            return False
```
This would count as a hard constraint

- A limit of one exam per student per day

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:

<img src="hw/hw1/submissions/Shaquan_Giddings/src/Constraint_graph.png">
<br>
2. AC-3 trace (queue and domain reductions, in order):

Queue = 1,2 1,7 2,1 2,3 2,7 3,2 3,4 3,7 3,10 4,3 4,5 4,10 5,4 5,6 5,10 6,5 6,8 6,9 6,10 7,1 7,2 7,3 7,8 7,10 8,6 8,7 8,9 8,10 9,6 9,8 10,3 10,4 10,5 10,6 10,7 10,8

Domain: <br>
1	2	3	4	5	6	7	8	9	10<br>
B	G	B	R	B	R	R	B	G	G
3. What AC-3 alone tells you:

Every domain ends with one value exactly, and this assignment satisfies all 18 constraints. This was only possible due to the fixed colours, as both 4 and 10 border region 3 and 5, which forces 3 and 5 to blue. A single value from here propogates outward around the ring.

- 6 becomes R and 7 becomes R
- 8 becomes B, then 9 becomes G
- 2 becomes G, then 1 becomes B

If we were to remove the fixe borders AC-3 would remove nothing, because every arc is consistent when both sides have three colours.
We can then conclude that AC-3  only solves a problem like this one its own where every domain ends with a single value.

AC-3 solves this problem completely
4. Why two colours are impossible:

Because the graph has a triangle, with 3, 4 and 10 all bordering each other, and a graph can't be two colouredif it has an odd cycle.

### D2. Backtracking with forward checking (R&N 6.8, adapted)

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = R | H{G,B}, A4{R,G,B}, F1{R,G,B}, A2{G,B}, F2{R,G,B}, A3{R,G,B}, T{R,G,B} | No |
| 2 | H = G | A4{R,B}, F1{R,G,B}, A2{B}, F2{R,G,B}, A3{R,B}, T{R,B} | No |
| 3 | A4 = R | F1{R,G,B}, A2{B}, F2{R,G,B}, A3{B}, T{R,B} | No |
| 4 | F1 = R | A2{B}, F2{R,G,B}, A3{B}, T{B} | No |
| 5 | A2 = B | F2{R,G,B}, A3{} (wipe-out) | Yes: A2 has no other values, back up to F1 |
| 6 | F1 = G | A2{B}, F2{R,G,B}, A3{B}, T{R,B} | No |
| 7 | A2 = B | F2{R,G,B}, A3{} (wipe-out) | Yes: A2 has no other values, back up to F1 |
| 8 | F1 = B | A2{B}, F2{R,G,B}, A3{B}, T{R} | No |
| 9 | A2 = B | F2{R,G,B}, A3{} (wipe-out) | Yes: A2 has no other values, back up to F1; F1 has none left, back up to A4 |
| 10 | A4 = B | F1{R,G,B}, A2{B}, F2{R,G,B}, A3{R}, T{R,B} | No |
| 11 | F1 = R | A2{B}, F2{R,G,B}, A3{R}, T{B} | No |
| 12 | A2 = B | F2{R,G,B}, A3{R}, T{B} | No |
| 13 | F2 = R | A3{R}, T{B} | No |
| 14 | A3 = R | T{B} | No |
| 15 | T = B | (all assigned) | No |


Final colouring: A1 = R, A2 = B, A3 = R, A4 = B, H = G, T = B, F1 = R, F2 = R

### D3. Local search

1.

| T | ΔE / T | P = e^(−ΔE/T) |
|---|---|---|
| 10 | 0.2 | ≈ 0.819 |
| 1 | 2 | ≈ 0.135 |
| 0.1 | 20 | ≈ 2.06 × 10⁻⁹ |

Temperature determines how frequently non-improving moves are accepted. Initially, when T is large, around 82% (for example) of non-improving moves are accepted, and the search performs similarly to a random walk allowing it to escape from local optima. As temperature is reduced, fewer non-improving moves are accepted (around 14% for T=1). Larger non-improving moves are rejected more quickly than smaller ones. Towards the end of a search, when T is near zero, virtually no bad moves are accepted. The search then acts like normal hill climbing and finds one of the best minima. Provided that temperature is reduced sufficiently slowly, the probability of locating the true global optimum tends to 1.

2.
N-queens

Place a queen in each column below

(4, 6, 8, 2, 5, 3, 1, 7)

The value of h represents how many pairs of queens attack each other. Here h equals 1, and there is just one such pair. Namely those in column 2 (row 6) and column 7 (row 1). These queens are separated by 5 columns and 5 rows. However, every one of the 56 possible single queen moves causes h to increase to 2 or more. Whenever a move is made to resolve the diagonal problem, at least two further conflicts are always generated. Hill climbing only allows moves which reduce h. Thus it gets stuck without having solved the board.

### D4. Game trees

1. Root value, action, and leaves not evaluated:

- Minimax value of root: 8
- MAX's action: Left (the left MIN node, value 8)
- Leaves not evaluated: 16, 5 (node d) and 7, 9 (node f)


2. Expectimax root value and action; why Pacman might prefer expectimax:

New root value: 11. Action: Middle. Minimax chose Left instead.

Why Pacman may like expectimax: unlike ghosts, real ones often just wander around. Minimax always assumes the most unfavourable scenario, and therefore plays too conservatively. It avoids taking risky actions (which tend to prove good choices) and will even willingly accept a bad outcome if it believes it cannot avoid it. Expectimax optimises for the average outcome against actual ghost behaviour, and so performs better on average than minimax. 
3. Non-zero-sum games:

Generally not. Alpha-beta uses the idea that something bad for MAX is good for MIN, and so MIN will attempt to select such options. When the bound on a branch is no worse for MAX than α then this branch can be pruned. However, if players do not share the same utility function then something which is bad for MAX does not necessarily benefit the other player, and they may never select such an option. Thus, information about bounds on MAX’s utility does not tell us anything about what options the other player will select.


---

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| Claude code | Why was my csp exceeding the search limit | highlighted in timetable.py on line 94 that i was using a slot first order of values, insisted that list the rooms on the outide so the first values tried to spred courses across slots, fixed my timeout  |
| Claude code | Review my isConsistentWith function | insisted that i use the consistent function, previously I was trying to remake the consistent function not realizing one was already made|
| Claude code | Review my ac3 function | proposed the deque method |
| Claude | Provide pseudocode for a typical Minimax function |  Set the base for implementing minimax, alphabeta and expectimax.|
| Claude code | Insert {data} into my table in C2.1 (similar for D2 and D3)| Saved time populating my tables|