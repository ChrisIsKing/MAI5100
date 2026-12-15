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
| | | |
