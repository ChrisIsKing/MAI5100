# HW1 Written Answers

**Name:** kevin Edwards
**Student ID:**1009024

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
| ug_tiny | plain backtracking | | | | | |
| ug_tiny | MRV | | | | | |
| ug_tiny | MRV + LCV | | | | | |
| ug_tiny | MRV + forward checking | | | | | |
| ug_tiny | MRV + MAC | | | | | |
| ug_tiny | min-conflicts | | | | | |
| ug_small | ... | | | | | |
| ug_medium | ... | | | | | |

### C2.2 Analysis

### C2.3 Formulation critique

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:
2. AC-3 trace (queue and domain reductions, in order):
 1 | (1,2) | No change | — |
| 2 | (1,7) | No change | — |
| 3 | (2,1) | No change | — |
| 4 | (2,3) | No change | — |
| 5 | (2,7) | No change | — |
| 6 | (3,2) | No change | — |
| 7 | (3,4) | D3 = RGB → GB | (2,3) (7,3) (10,3) |
| 8 | (3,7) | No change | — |
| 9 | (3,10) | D3 = GB → B | (2,3) (4,3) (7,3) |
| 10 | (4,3) | No change | — |
| 11 | (4,5) | No change | — |
| 12 | (4,10) | No change | — |
| 13 | (5,4) | D5 = RGB → GB | (6,5) (10,5) |
| 14 | (5,6) | No change | — |
| 15 | (5,10) | D5 = GB → B | (4,5) (6,5) |
| 16 | (6,5) | D6 = RGB → RG | (8,6) (9,6) (10,6) |
| 17 | (6,8) | No change | — |
| 18 | (6,9) | No change | — |
| 19 | (6,10) | D6 = RG → R | (5,6) (8,6) (9,6) |
| 20 | (7,1) | No change | — |
| 21 | (7,2) | No change | — |
| 22 | (7,3) | D7 = RGB → RG | (1,7) (2,7) (8,7) (10,7) |
| 23 | (7,8) | No change | — |
| 24 | (7,10) | D7 = RG → R | (1,7) (2,7) (3,7) (8,7) |
| 25 | (8,6) | D8 = RGB → GB | (7,8) (9,8) (10,8) |
| 26 | (8,7) | No change | — |
| 27 | (8,9) | No change | — |
| 28 | (8,10) | D8 = GB → B | (6,8) (7,8) (9,8) |
| 29 | (9,6) | D9 = RGB → GB | (8,9) |
| 30 | (9,8) | D9 = GB → G | (6,9) |
| 31 | (10,3) | No change | — |
| 32 | (10,4) | No change | — |
| 33 | (10,5) | No change | — |
| 34 | (10,6) | No change | — |
| 35 | (10,7) | No change | — |
| 36 | (10,8) | No change | — |
| 37 | (2,3) | D2 = RGB → RG | (1,2) (7,2) |
| 38 | (7,3) | No change | — |
| 39 | (10,3) | No change | — |
| 40 | (2,3) | No change | — |
| 41 | (4,3) | No change | — |
| 42 | (7,3) | No change | — |
| 43 | (6,5) | No change | — |
| 44 | (10,5) | No change | — |
| 45 | (4,5) | No change | — |
| 46 | (6,5) | No change | — |
| 47 | (8,6) | No change | — |
| 48 | (9,6) | No change | — |
| 49 | (10,6) | No change | — |
| 50 | (5,6) | No change | — |
| 51 | (8,6) | No change | — |
| 52 | (9,6) | No change | — |
| 53 | (1,7) | D1 = RGB → GB | (2,1) |
| 54 | (2,7) | D2 = RG → G | (1,2) (3,2) |
| 55 | (8,7) | No change | — |
| 56 | (10,7) | No change | — |
| 57 | (1,7) | No change | — |
| 58 | (2,7) | No change | — |
| 59 | (3,7) | No change | — |
| 60 | (8,7) | No change | — |
| 61 | (7,8) | No change | — |
| 62 | (9,8) | No change | — |
| 63 | (10,8) | No change | — |
| 64 | (6,8) | No change | — |
| 65 | (7,8) | No change | — |
| 66 | (9,8) | No change | — |
| 67 | (8,9) | No change | — |
| 68 | (6,9) | No change | — |
| 69 | (1,2) | D1 = GB → B | (7,1) |
| 70 | (7,2) | No change | — |
| 71 | (2,1) | No change | — |
| 72 | (1,2) | No change | — |
| 73 | (3,2) | No change | — |
| 74 | (7,1) | No change | — |

3. What AC-3 alone tells you:
Every domain was reduced to one colour that follows the constraint rules. Yes, AC-3 solved the problem
4. Why two colours are impossible:
Two colours are not enough to colour this graph because each domain has atleast two neigbours and two colours won't be able to split between three domains without one colour repeating itself, thus violating the constraints 

### D2. Backtracking with forward checking (R&N 6.8, adapted)

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = RED |H:(G,B), A2:(G,B)| No |
| 2 | H= GREEN |A2:(G,B),A3:(R,B), A4:(R,B),T:(R,B)| No |
| 3 | A4=RED   |A3:(B)| No |
| 4 | F1=RED   |T:(B)| No |
| 5 | A2=BLUE  |A3:EMPTY | YES |
| 6 | F1=GREEN |T:(R,B)| No |
| 7 | A2=BLUE  |A3:EMPTY| YES| 
| 8 | F1=BLUE  |T:(R)| No |
| 9 | A2=BLUE  |A3:EMPTY| YES|
| 10| A4=BLUE  |A3:(R)| No |
| 11| F1=RED   |T:(B)| No |
| 12| A2=BLUE  |A3:(R)| No |
| 13| F2=RED   |NO CHANGE| No |
| 14| A3=RED   |NO CHANGE| No |
| 15| T=BLUE   |NO CHANGE| No |

Final colouring:

### D3. Local search

1.Formula used :P=e^(-\Delta E/T)
Given Delta(E)=$2
when T=10 
P=e^(-2/10)=0.8187
P= 0.81873*100= 81.87%

When T=1
P=e^(-2/1)=0.1353
P=0.1353*100=13.53%

When T=0.1
P=e^(-2/0.1)=0.000000002061
P=0.000000002061*100 = 0.0000002061%

The temperature schedule gradually reduces the temperature throughout the search. The higher temperature allows the algorithm to accept worse moves early on in the search allowing it to escape local optima and explore different areas of the search space. As the temperature decreases, the algorithm becomes more selective and only accepts worse moves if they are a small improvement over the current state.



2.If we have 6 states in a hill climbing minimization problem, A(8),B(5),C(3),D(6),E(2) and F(1). F(1) being the global minimum and the best case. If we start at A, we can go B(5) since its an improvemnet, then from B(5) to C(3), another improvement. At C(3), we get stuck because the two closest states are both worse than the current. If we restart we miht get a more idle starting point like E(2) which would get use to F(1), or we can implement simulated annealing  which would allow us to temporarily make a worse choice to help us get out of C(3).

### D4. Game trees

1. Root value, action, and leaves not evaluated:
Root value= 8
Action= From root level1 8->left level2 8->right level3 8->left level4 8
16, 5,7,9  all pruned 

2. Expectimax root value and action; why Pacman might prefer expectimax:
Root value= 11
Action= From root level1 11->middle level2 11->50% chance of chosing either child node
Pacman might prefer expectimax because it takes into account the probabilistic nature of the game, unlike minimax which assumes worse case scenarios only. 

3. Non-zero-sum games:
Alpha-Beta pruning is used in zero-sum games to reduce the number of nodes evaluated in the game tree. It assumes one players gain is the other players loss. This is not applicable to non-zero-sum games because the gain of one player is not necessarily the loss of the other player. 

---

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| Codex | Work through the AC-3 trace in D1.2. | Codex generated a separate study example showing the queue and domain reductions. |
| Codex | Explain and implement the Q1 reflex agent. | Codex wrote the evaluation function and tested it with the Pacman framework. |
| Codex | Implement Q2 minimax. | Codex wrote and tested the recursive search for Pacman and multiple ghosts. |
| Codex | Implement Q3 alpha-beta pruning. | Codex implemented and tested the search with multiple ghosts and strict pruning conditions. |
| Codex | Implement Q4 expectimax. | Codex wrote and tested the search that averages the scores of each ghost’s legal moves. |
| Codex | Implement Q5. | Codex wrote and tested a state evaluation function using maze distances, food, capsules and ghost timers. |
| Codex | Implement Q6 backtracking and forward checking. | Codex wrote and tested consistency checks, recursive search, MRV, LCV and forward checking. |
| Codex | Implement and test Q7 arc consistency. | Codex wrote and tested revise, AC-3 and MAC for backtracking. |
| Codex | Implement Q8 min-conflicts local search. | Codex implemented seeded random assignments and conflict repairs, then tested the solver. |
| Codex | Implement Q9 exam timetabling. | Codex modelled all five hard constraints and tested the model with the autograder and ug_small. |
