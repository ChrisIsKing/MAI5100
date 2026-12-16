# HW1 Written Answers

**Name: Omesh Ramlagan**
**Student ID: 1030001**

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

```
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

Adding exam duration would involve adding a `courses[c]["duration]` to check the slot hours.

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph: ![Constraint Graph of the Regions of Guyana](../omesh_ramlagan/src/images/ConstraintGraphofGuyanaRegionsDrawn.jpg)

2. AC-3 trace (queue and domain reductions, in order):

- Variables: R1, R2, R3, R4, R5, R6, R7, R8, R9, R10
- Domains: R4 = {RED}, R10 = {GREEN}, Every other region = {RED, GREEN, BLUE}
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

Final: R1={B}, R2={G}, R3={B}, R4={R}, R5={B}, R6={R}, R7={R}, R8={B}, R9={G}, R10={G}

3. What AC-3 alone tells you: AC-3 found no contradictions and every domain was assigned a single value. It was able to solve the problem without the need for a search. 

4. Why two colours are impossible: Two colors would be impossible because we have regions that share a border with 3 other regions.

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
