# HW1 Written Answers

**Name: Shaquan Giddings**
**Student ID: 1037224**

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
