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
| | | |
