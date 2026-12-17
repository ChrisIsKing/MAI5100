# HW1 Written Answers

**Name:**  Dwayne_Hilliman                 **Student ID:**  1032774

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

| Instance  |       Solver           | Solved | Assignments | Checks     | ms        | Back-to-back |
|-----------|------------------------|--------|-------------|------------|-----------|--------------|
| ug_tiny   | plain backtracking     |  True  |        8    |      194   |      0.5  |          5   |
| ug_tiny   | MRV                    |  True  |        8    |      194   |      0.5  |          5   |
| ug_tiny   | MRV + LCV              |  True  |        8    |     7106   |      5.2  |          5   |
| ug_tiny   | MRV + forward checking |  True  |        8    |      375   |      0.5  |          5   |
| ug_tiny   | MRV + MAC              |  True  |        8    |     2246   |      3.0  |          5   |
| ug_tiny   | min-conflicts          |  True  |       14    |     1106   |      0.8  |          7   |
| ug_small  | plain backtracking     |  True  |    32393    | 11082148   |   4412.9  |         79   |
| ug_small  | MRV                    |  True  |    11027    |  3544743   |   1369.7  |         67   |
| ug_small  | MRV + LCV              |gave up |    50001    |272061948   |  88109.8  |         -    |
| ug_small  | MRV + forward checking |  True  |       20    |     4357   |      2.4  |         68   |
| ug_small  | MRV + MAC              |  True  |       20    |    64390   |     42.7  |         68   |
| ug_small  | min-conflicts          |  True  |       50    |    33212   |     12.2  |         78   |
| ug_medium | plain backtracking     |  True  |       28    |    4238    |      5.9  |         56   |
| ug_medium | MRV                    |  True  |      468    |   274580   |    136.1  |        126   |
| ug_medium | MRV + LCV              |gave up |    50001    |656371285   | 326998.6  |         -    |
| ug_medium | MRV + forward checking |  True  |       28    |    11438   |     14.9  |        100   |
| ug_medium | MRV + MAC              |  True  |       28    |   246719   |    461.7  |        100   |
| ug_medium | min-conflicts          |  True  |       74    |    98010   |    100.2  |         54   |


### C2.2 Analysis 
The techniques that made the biggest difference were MRV+Forward Checking and MRV + MAC mainly because they both proved to be most effective as it relates to the depth reached for a solution. For Tiny, small and medium data sets from  /data they both came out with the same assignments of 8, 20 and 28 respectively. Plain backtracking did better than this in some instances it was not in all three data sets and also made over a million checks whereas for the values mentioned for MRV+Forward Checking and MRV + MAC they didn’t go that deep but had way less than a million checks making it most impactful.

How Identified Technique Works on the Constraint Graph? 
MRV (Minimum Remaining Values): Takes a course with the least valid slots and rooms and then chooses the one with the least edges. This will help to detect rooms not valid to be considered early rather than deeper. 
Forward Checking (FC): Whenever you assign valid slots and rooms to a variable, FC moves forward and checks all neighbors of that assigned room and slots and removes any conflicts. 
MAC (Maintaining Arc Consistency [AC-3]): it will check all courses one pair at a time course1 course2 and if based on arc course1 effected a change to course2 then it will then go ahead and check neighbor of course2. Doing this kind of deep advanced checks of the constraint graph will be more efficient in the bigger timetable such as medium. 



Why does min-conflicts work so well here, and what can it not tell you that backtracking can?
Providing that courses are already assigned to slots and rooms based on conflicts then min-conflicts will fix edges outside of constraint in just 14 steps for tiny csp domain, 50 steps for small and 74 for medium. However with systematic backtracking while much slower it goes through every course content (slots and rooms) and undoes any violation of the constraint graph which means it can detect entirely if there is a solution and min-conflicts only finds a solution up to maxsteps and not a complete one.



### C2.3 Formulation critique

Room Availability [hard] : A maximum of two sessions per day for each room. Rooms MUST be cleaned and maintained daily so this limit helps take care of that. This is a hard constraint because it can affect the readiness of the timetable (solution).
Enrollment Threshold [soft]: courses with enrollment over 50 students should be scheduled early to give enough time for grading. This is a soft constraint as it doesn't really affect whether the timetable will be valid  or not.

Erollment Threshold implementataion description (Algorithm)

Step1 Create/Define  a function for this constraint def enrollment_threshold that takes (assignment, courses, value=1) as arguments. 
Step 2: Define early_day to filter those early day(s) in the week :  early_day = course[‘Mon AM’, ‘Mon PM’]
Step 3: initialize penalty for satisfying constraint  penalty = 0 
Step 4: check through all courses already assigned a slot and room  incrementing penalty once constraint is satisfied and return value    
   if courses["enrolment"] > 50 and slot not in early_day:
      		penalty += value
return penalty


### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

## 1. Constraint graph: Guyana Administrative Regions
![Guyana Constraint Graph](Dwayne_Hilliman_contraint_graph1.png)


2. AC-3 trace (queue and domain reductions, in order):
```
Definition of abbreviations as per csp.py and assingment of domain colors based on question 
R---Red    G---Green           B---Blue

R1: Barima-Waini >>>{R, G, B}
R2: Poomeroon-Supenaam >>> {R, G, B} 
R3: Essquibo Islands-West Demerara >>> {R, G, B}
R4: Demerara-Mahaica >>> {R}
R5: Mahaica-Berbice >>> (R, G, B)
R6: East Berbie-Corentyne >>> {R, G, B}
R7: Cuyuni-Mazaruni >>> {R, G, B}
R8: Potaro-Siparuni >>> {R, G, B}
R9: Upper Takutu-Upper Essequibo >>> {R, G, B} 
R10: Upper Demerara-Berbice >>> {G}

Populate queue by identifying all arcs using regions that have a edge or connect to eachother

- Evrery value v in Region X there must be a correponding value v in Region Y(x) otherwise prune

Queue(Agenda): 36 arcs from 18 connections amongst the 10 regions based on layout and design of contraint of graph
1.  (R1, R7)          
2.  (R1, R2)
3.  (R2, R1)
4.  (R2, R7)
5.  (R2, R3)
6.  (R3, R7)
7.  (R3, R4)
8.  (R3, R2)
9.  (R3, R10)
10. (R4, R3)
11. (R4, R5)
12. (R4, R10)
13. (R5, R4)
14. (R5, R6)
15. (R5, R10)
16. (R6, R5)
17. (R6, R8)
18. (R6, R10)
19. (R6, R9)
20. (R7, R1)
21. (R7, R3)
22. (R7, R2)
23. (R7, R8)
24. (R7, R10)
25. (R8, R7)
26. (R8, R6)
27. (R8, R10)
28. (R8, R9)
29. (R9, R6)
30. (R9, R8)
31. (R10, R7)
32. (R10, R4)
33. (R10, R6)
34. (R10, R3)
35. (R10, R5)
36. (R10, R8)
Added arcs to the queue (enqueue)
37. (R2, R3)
38. (R4, R5)
39. (R5, R6)
40. (R1, R7)
41. (R2, R7)
42. (R3, R7)
43. (R6, R8)
44. (R7, R8)
45. (R8, R9)
46. (R6, R9)
47. (R1, R2)
48. (R7, R2)
49. (R2, R1)
50. (R3, R2)
51. (R7, R1)

Description of Steps of AC-3 being executed

At every step an arc (Xi, Xj) will be poped from the queue(FIFO) and there domains will be checked  for consistency based on contraints pruning Xi in the process. After pruning all neighbors of Xi in the form [Xj Xi] NOT in the queue will be pushed at the bottom of the queue [enqueue] avoidng duplicates. 

Step 1: Pop (R1{R, G, B}, R7{R, G, B}) -----no domian changes [queue = 35]     [Algorithm_Starts]
Step 2: Pop (R1{R, G, B}, R2{R, G, B}) -----no domain changes [queue = 34]
Step 3: Pop (R2{R, G, B}, R1{R, G, B}) -----no domain changes [queue = 33]
Step 4: Pop (R2{R, G, B}, R7{R, G, B}) -----no domain changes [queue = 32]
Step 5: Pop (R2{R, G, B}, R3{R, G, B}) -----no domain changes [queue = 31]
Step 6: Pop (R3{R, G, B}, R7{R, G, B}) -----no domain changes [queue = 30]
Step 7: Pop (R3{R, G, B}, R4{R}) ----Remove 'Red' from R3 since R4={R} ; queue = 30 [30-1+1] ; R3 = {G, B} enqueue = 1 (R2, R3) [other neighbors of R3 in queue]
Step 8: Pop (R3{G, B}, R2{R, G, B}) -----no domain changes [queue = 29]
Step 9: Pop (R3{G, B}, R10{G}) -----Remove 'Green' from R3 since R10={G} ; queue = 28 ; R3 = {B} enqueue = 0 [all neighbors of R3 already in the queue ]
Step 10: Pop (R4{R}, R3{B}) ----no domain changes [queue = 27]
Step 11: Pop (R4{R}, R5{R, G, B}) ----no domain changes [queue = 26]
Step 12: Pop (R4{R}, R10{G}) ---no domain changes [queue = 25]
Step 13: Pop (R5{R, G, B}, R4{R}) ----Remove 'Red' from R5 since R4 = {R}; queue = 24 ; R5 = {G,B} enqueue = 0 [all neighbors of R5 already in the queue ]
Step 14: Pop (R5{G, B}, R6{R, G, B}) ----no domain changes [queue = 23]
Step 15: Pop (R5{G, B}, R10{G}) ---Remove 'Green' from R5 sicne R10 = {G} ; queue = 23 [23-1+1] ; R5 = {B} enqueue = 1 (R4, R5) [other neighbors of R5 already in queue]
Step 16: Pop (R6{R, G, B}, R5{B}) ----Remove 'Blue' from R6 since R5 = {B} ; queue = 22 ; R6 = {R, G} enqueue = 0 [all neighbors of R6 already in the queue ]
Step 17: Pop (R6{R, G}, R8{R, G, B}) ----no domain changes [queue = 21]
Step 18: Pop (R6{R, G}, R10{G})----Remove 'Green' from R6 since R10 = {G} ; queue = 21 [21-1+1] ; R6 = {R} enqueue = 1 (R5, R6) [other neighbors of R6 already in queue]
Step 19: Pop (R6{R}, R9)-----no domain changes [queue = 20]
Step 20: Pop (R7{R, G,B}, R1{R, G, B})-----no domain changes [queue = 19]
Step 21: Pop (R7{R, G, B}, R3{B})----Remove 'Blue' from R7 since R3 = {B}; queue = 21[19-1+3]; R7 = {R, G} enqueue = 3 (R1, R7), (R2, R7) (R3, R7) [All neighbors of R7]
Step 22: Pop (R7{R,G}, R2{R, G, B})-----no domain changes [queue = 20]
Step 23: Pop (R7{R, G}, R8{R, G, B})-----no domain changes [queue = 19]
Step 24: Pop (R7{R, G}, R10{G})----Remove 'Green' from R7 since R10 = {G}; queue = 18; R7 = {R} enqueue = 0 [all neighbors of R7 already in the queue from step 21 ]
Step 25: Pop (R8{R, G, B}, R7{R})----Remove 'Red' from R8 since R7 = {R}; queue = 18 [18-1+1]; R8 = {G, B} enqueue = 1 (R6, R8) [other neighbors of R8 already in queue]
Step 26: Pop (R8{G, B}, R6{R})-----no domain changes [queue = 17]
Step 27: Pop (R8{G, B}, R10{G})----Remove 'Green' from R8 since R10 = {G}; queue = [17-1+1]; R8 = {B} enqueue = 1 (R7, R8) [other neighbors of R8 already in queue]
Step 28: Pop (R8{B}, R9{R, G, B})-----No domain changes [queue = 16]
Step 29: Pop (R9{R, G, B}, R6{R})----Remove 'Red' from R9 since R6 = {R}; queue = 16 [16-1+1]; R9 = {G, B} enqueue = 1 (R8, R9) [other neighbors of R9 already in queue]
Step 30: Pop (R9{G, B}, R8{B})-----Remove 'Blue'from R9 since R8 = {Blue}; queue = 16 [16-1+1]; R9 = {G} enqueue = 1 (R6, R9) [other neighbors of R9 already in queue]
Step 31: Pop (R10{G}, R7{R})----no domain changes [queue = 15]
Step 32: Pop (R10{G}, R4{R})----No domain changes [queue = 14]
Step 33: Pop (R10{G}, R6{R})----no domain changes [queue = 13]
Step 34: Pop (R10{G}, R3{B})----no domain changes [queue = 12]
Step 35: Pop (R10{G}, R5{B})----no domain changes [queue = 11]
Step 36: Pop (R10{G}, R8{B})----no domain changes [queue = 10]
Step 37: Pop (R2{R, G, B}, R3{B})-----Remove 'Blue' from R2 since R3 = {B}; queue = 11 [10-1+2]; R2 = {R, G} enqueue = 2 (R1, R2), (R7, R2)
Step 38: Pop (R4{R}, R5{B})-----no domain changes [queue = 10]
Step 39: Pop (R5{B}, R6{R})-----no domain changes [queue = 9]
Step 40: Pop (R1{R, G, B}, R7{R})-----Remove 'Red' from R1 since R7 = {R} ; queue = 9 [9-1+1] ; R1 = {G, B} enqueue = 1 (R2, R1)
Step 41: Pop (R2{R, G}, R7{R})-----Remove 'Red' from R2 since R7= {R} ; queue = 9 [9-1+1]; R2 = {G} enqueue = 1 (R3, R2) [other neighbors of R2 already in queue]
Step 42: Pop (R3{B}, R7{R})-----no domain changes [queue = 8]
Step 43: Pop (R6{R}, R8{B})-----no domain changes [queue = 7]
Step 44: Pop (R7{R}, R8{B})-----no domain changes [queue = 6]
Step 45: Pop (R8{B}, R9{G})-----no domain changes [queue = 5]
Step 46: Pop (R6{R}, R9{G})-----no domain changes [queue = 4]
Step 47: Pop (R1{G, B}, R2{G})-----Remove 'Green' from R1 since R2 = {G}; queue = 4 [4-1+1]; R1 = {B} enqueue = 1 (R7, R1)
Step 48: Pop (R7{R}, R2{G})-----no domain changes [queue = 3]
Step 49: Pop (R2{G}, R1{B})-----no domain changes [queue = 2]
Step 50: Pop (R3{B}, R2{G})-----no domain changes [queue = 1]
Step 51: Pop (R7{R}, R1{B})-----no domain changes [queue = 0]      [queue_Empty_Algrorithm_terminates]

After 51 Steps (Pop) the queue was completed with the following solutions for the given Regions. 
R1 = 'B' 
R2 = 'G'
R3 = 'B'
R4 = 'R' - fixed
R5 = 'B'
R6 = 'R'
R7 = 'R'
R8 = 'B'
R9 = 'G'
R10 = 'G' - fixed 
```
# Guyana Map colored following AC-3 algorithm
![Guyana Constraint Graph](Dwayne_Hilliman_contraint_graph_AC-3_Coloring.png)

3. What AC-3 alone tells you:
Answer 
-  It tells you whether there is a solution or not to the algorithm 
- Being Arc consistent guaratees that the solution is conistent ensuring every edge doesn't violates the contraints. 
- Without the need for bactracking we can take the results of the AC-3 as a solution for the CSP and go ahead and use it to color the regions of Guyana and avoiding ajacent regions being in the same color. 

4. Why two colours are impossible: 
Answer
Two colours are impossible because all regions have a minimum of two ajacent regions which would mean 3 regions at minimum will be ajacent to each other. This means that you will need to have a minimum of 3 colours to achieve the contraint of 'different color for ajacent regions.

### D2. Backtracking with forward checking (R&N 6.8, adapted)
```
Solving a 3-coloring search problem using backtracking with forward checking 
Nodes(8): A1, A2, A3, A4, H, T, F1, F2 
Variable order: A1, H, A4, F1, A2, F2, A3, T 
Value or order [domains]:{'Red','Green','Blue'}
Abbreviations: R-'Red'   G-'Green'    B-'Blue'

Connections(19): 
A1 -> A2,H
A2 -> A1, A3, H
A3 -> A2, A4, H
A4 -> A3, H
H -> A1, A2, A3, A4, T
T -> F1, F2
F1 -> T
F2 -> T
contraints: 3 coloring - 
1. R != G   
2. G != B 
3. R != B   

| Step       | Assignment |        Domains after forward checking                              | Backtrack? |
|------------|------------|--------------------------------------------------------------------|------------|
| 0          |(initial)   |(A1, H, A4, F1, A2, F2, A3, T) = {R,G,B}                            |    No      |      
| 1          | A1 = R     |A1={R}, (A2, H)={G,B}, (A4, F1, F2, A3, T) = {R,G,B}                |    No      |
| 2          | H =  G     |A1={R}, H={G}, A2={B}, (A3,A4,T)={R,B}, (F1, F2) = {R,G,B}          |    No      |
| 3          | A4 = R     |A1={R}, H={G}, A4{=R}, A3={B}, T={R,B}, (F1, F2) = {R,G,B}          |    NO      |
| 4          | F1 = R     |A1={R}, H={G}, A4={R}, A3={B}, T={B}, F1={R}, F2={R,G,B}            |    No      |
| 5          | A2 = B     |A1={R}, H={G}, A4={R}, A3={null}, T={B}, F2={R,G,B}                 |    YES     |
| Back       |Undo F1 = R |A1={R}, H={G}, A4={R}, A3={B}, T={B}, (F1,F2)= {R,G,B}              |    YES     |
| 6          |try F1 = G  |A1={R}, H={G}, A4={R}, A3={B}, T={B}, F1={G}, F2={R,G,B}            |    NO      |
| 8          | A2 = B     |                                |            |
| 9          | F2 =       |                                |            |
| 10         | A3 =       |                                |            |
| 11         | T  =       |                                |            |
|


Final colouring:
```
### D3. Local search

1. 
2. 

### D4. Game trees

1. Root value, action, and leaves not evaluated:
2. Expectimax root value and action; why Pacman might prefer expectimax:
3. Non-zero-sum games:

---

## Generative AI Log

| Tool  |         What I asked                            |           How I used the answer                                                   |
|-------|-------------------------------------------------|-----------------------------------------------------------------------------------|
| Gemini|  How to fix the revise function to pass autograder| had to change iteration in revise function for x in domains[Xi][:]:             |
| Gemini|  Why 3_mac_sudoku_hard.test Fails               | Help to remove duplicate arcs in queues                                           |
| Gemini|  backtracking and MCV objects cause 1201 instead of 1101 solutions to sudoku | how to create exact domain snapshot in backtrackingSearch preserving original domain order on backtrack|
| Gemini| failing text 4 on error ‘Search limit reached ‘| Adjust the initial sorting  of the variable values used in buildCSP |
| Gemini|  mimimax function failing and highligted error  | Init had one indentation causing it or minimax agent not to inherit from multiagentSearch   |
