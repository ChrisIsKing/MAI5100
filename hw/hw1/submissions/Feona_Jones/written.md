# HW1 Written Answers

**Name:** Feona .A. Jones
**Student ID:** 1008964

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

```
```

---

## Part C: UG Exam Timetabling

### C2.1 Results table

### C2.1 Results table

| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |
|---|---|---|---:|---:|---:|---:|
| ug_tiny | Plain backtracking | Yes | 8 | 184 | 0.1 | 5 |
| ug_tiny | MRV | Yes | 8 | 181 | 0.1 | 5 |
| ug_tiny | MRV + LCV | Yes | 8 | 7093 | 0.6 | 5 |
| ug_tiny | MRV + forward checking | Yes | 8 | 375 | 0.1 | 5 |
| ug_tiny | MRV + MAC | Yes | 8 | 2292 | 0.4 | 5 |
| ug_tiny | Min-conflicts | Yes | 13 | 840 | 0.1 | 9 |
| ug_small | Plain backtracking | Yes | 20 | 1770 | 0.7 | 39 |
| ug_small | MRV | Yes | 10187 | 3116200 | 401.6 | 67 |
| ug_small | MRV + LCV | Gave up | 50001 | 432960698 | 74583.3 | — |
| ug_small | MRV + forward checking | Yes | 20 | 4305 | 1.1 | 44 |
| ug_small | MRV + MAC | Yes | 20 | 65496 | 14.1 | 44 |
| ug_small | Min-conflicts | Yes | 125 | 111454 | 19.3 | 41 |
| ug_medium | Plain backtracking | Yes | 28 | 4426 | 1.2 | 116 |
| ug_medium | MRV | Yes | 3844 | 2070618 | 415.3 | 56 |
| ug_medium | MRV + LCV | Yes | 38276 | 495138075 | 83586.1 | 120 |
| ug_medium | MRV + forward checking | Yes | 28 | 11639 | 2.4 | 61 |
| ug_medium | MRV + MAC | Yes | 28 | 252686 | 48.8 | 61 |
| ug_medium | Min-conflicts | Yes | 322 | 607068 | 111.6 | 66 |

### C2.2 Analysis

After examining the results, I noticed that using a more advanced algorithm did not necessarily mean that the problem would be solved faster. Plain backtracking performed very well across all three timetables. For example, it completed the medium timetable using only 28 assignments and 4,426 constraint checks.

I believe one reason for this was how the courses were arranged. The courses with more student clashes were considered first, which helped the computer deal with possible conflicts earlier.

MRV did not perform as well as I expected. For the small timetable, it required 10,187 assignments compared with only 20 for plain backtracking. This showed me that the order in which variables are selected can affect the performance of an algorithm.

Forward checking also performed well because it removed choices that would cause conflicts before continuing with the other assignments. However, although it completed the medium timetable using 28 assignments, it required 11,639 checks, compared with 4,426 for plain backtracking.

MAC also used 28 assignments but required 252,686 checks. Therefore, additional checking was not always worthwhile, especially when it did not reduce the number of assignments.

LCV was particularly expensive. It required over 495 million constraint checks for the medium timetable. I believe this was because many courses were connected through student clashes and competition for rooms, meaning that checking the effect of each possible assignment involved considerable work.

Min-conflicts solved all three problems by adjusting assignments until the conflicts were removed. However, it cannot guarantee a solution within a limited number of steps or prove that no solution exists. Backtracking can establish this if it is allowed to search all possibilities.

Overall, these experiments helped me understand that the performance of an algorithm depends on the structure of the problem, the order of assignments and the number of checks required.


### C2.3 Formulation critique

Although the timetable considered student clashes, room sizes and lecturer availability, I believe other factors should also be included.

Firstly, I would consider students having more than one examination on the same day. Even if the examinations are at different times, this can place additional pressure on students. I would introduce a hard constraint requiring examinations for courses with shared students to be scheduled on different days. This could be checked using 'data.days' to ensure that the examination slots do not fall on the same day.

Secondly, I would consider students who require special accommodations, such as wheelchair-accessible rooms or additional examination time. These requirements should be considered when assigning examination rooms and times.

Including these factors would make the timetable more practical and responsive to students' needs.


### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand


**1. Constraint graph**

I represented Guyana's ten administrative regions as nodes numbered 1 to 10. Two nodes are connected whenever the regions share a border. The rule is that neighboring regions cannot have the same color.

The graph has the following connections:

```mermaid
graph LR
    R1["1"] --- R2["2"]
    R1 --- R7["7"]
    R2 --- R3["3"]
    R2 --- R7
    R3 --- R4["4"]
    R3 --- R7
    R3 --- R10["10"]
    R4 --- R5["5"]
    R4 --- R10
    R5 --- R6["6"]
    R5 --- R10
    R6 --- R8["8"]
    R6 --- R9["9"]
    R6 --- R10
    R7 --- R8
    R7 --- R10
    R8 --- R9
    R8 --- R10
    classDef red fill:#ffcccc,stroke:#bb2222,color:#222222,stroke-width:2px
classDef green fill:#c7f2cc,stroke:#228844,color:#222222,stroke-width:2px
classDef blue fill:#cce3ff,stroke:#2266bb,color:#222222,stroke-width:2px

class R4,R6,R7 red
class R2,R9,R10 green
class R1,R3,R5,R8 blue
```

**2. AC-3 trace**

The three available colors are Red (R), Green (G), and Blue (B). Region 4 is already Red and Region 10 is already Green. All other regions initially have the domain {R, G, B}.

I started with a queue containing all 36 directed arcs in the constraint graph. Each time a domain was reduced, I added the arcs from its other neighbors back to the queue.

The table shows the arcs that caused a domain reduction, in the order they occurred. The other arcs were checked but did not remove any colors.

| Step | Arc checked | Region | Domain change |
|---|---|---|---|
| 1 | (3, 4) | 3 | {R,G,B} → {G,B} |
| 2 | (3, 10) | 3 | {G,B} → {B} |
| 3 | (5, 4) | 5 | {R,G,B} → {G,B} |
| 4 | (5, 10) | 5 | {G,B} → {B} |
| 5 | (6, 5) | 6 | {R,G,B} → {R,G} |
| 6 | (6, 10) | 6 | {R,G} → {R} |
| 7 | (7, 3) | 7 | {R,G,B} → {R,G} |
| 8 | (7, 10) | 7 | {R,G} → {R} |
| 9 | (8, 7) | 8 | {R,G,B} → {G,B} |
| 10 | (8, 10) | 8 | {G,B} → {B} |
| 11 | (9, 6) | 9 | {R,G,B} → {G,B} |
| 12 | (9, 8) | 9 | {G,B} → {G} |
| 13 | (2, 3) | 2 | {R,G,B} → {R,G} |
| 14 | (1, 7) | 1 | {R,G,B} → {G,B} |
| 15 | (2, 7) | 2 | {R,G} → {G} |
| 16 | (1, 2) | 1 | {G,B} → {B} |

The final colors are:

| Region | Color |
|---|---|
| 1 — Barima-Waini | Blue |
| 2 — Pomeroon-Supenaam | Green |
| 3 — Essequibo Islands-West Demerara | Blue |
| 4 — Demerara-Mahaica | Red |
| 5 — Mahaica-Berbice | Blue |
| 6 — East Berbice-Corentyne | Red |
| 7 — Cuyuni-Mazaruni | Red |
| 8 — Potaro-Siparuni | Blue |
| 9 — Upper Takutu-Upper Essequibo | Green |
| 10 — Upper Demerara-Berbice | Green |

**3. What does AC-3 tell me?**

After applying AC-3, every region was left with only one possible color. I also checked that neighboring regions had different colors.

Therefore, AC-3 was able to solve this particular problem without needing backtracking. However, I understand that AC-3 does not always find a complete solution for every CSP.

**4. Why are two colors not enough?**

I noticed that Regions 4, 5, and 10 are all connected to one another, forming a triangle.

If Region 4 is Red, Region 5 must have a different color. Region 10 must also have a different color from both Regions 4 and 5.

Therefore, these three regions require three different colors. This shows why two colors would not be enough.

### D2. Backtracking with forward checking (R&N 6.8, adapted)

I used the three colors Red (R), Green (G), and Blue (B), following the variable order A1, H, A4, F1, A2, F2, A3, T and the value order R, G, B.

The connections are A1–A2, A2–A3, A3–A4, each A node connected to H, H connected to T, and T connected to F1 and F2.

Initially, all variables have the domain {R, G, B}. After each assignment, I removed the selected color from the domains of unassigned neighboring variables.

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = R | H: GB; A2: GB; all others: RGB | No |
| 2 | H = G | A4: RB; A2: B; A3: RB; T: RB; F1, F2: RGB | No |
| 3 | A4 = R | A3: B; A2: B; T: RB; F1, F2: RGB | No |
| 4 | F1 = R | A2: B; A3: B; T: B; F2: RGB | No |
| 5 | A2 = B | A3: empty domain | Yes |
| 6 | F1 = G | A2: B; A3: B; T: RB; F2: RGB | No |
| 7 | A2 = B | A3: empty domain | Yes |
| 8 | F1 = B | A2: B; A3: B; T: R; F2: RGB | No |
| 9 | A2 = B | A3: empty domain | Yes |
| 10 | A4 = B | A2: B; A3: R; T: RB; F1, F2: RGB | No |
| 11 | F1 = R | A2: B; A3: R; T: B; F2: RGB | No |
| 12 | A2 = B | A3: R; T: B; F2: RGB | No |
| 13 | F2 = R | A3: R; T: B | No |
| 14 | A3 = R | T: B | No |
| 15 | T = B | All variables assigned | No |

**Explanation**

When I first assigned A4 = R, I encountered a problem because A3 was left with only Blue. However, when A2 was assigned Blue, A3 had no available color. This caused the computer to backtrack.

I tried the remaining colors for F1, but the same problem occurred. Therefore, I had to return to A4 and change its color from Red to Blue.

After making this change, the remaining assignments could be completed without further backtracking.

**Final coloring**

| Variable | Color |
|---|---|
| A1 | Red |
| H | Green |
| A4 | Blue |
| F1 | Red |
| A2 | Blue |
| F2 | Red |
| A3 | Red |
| T | Blue |

This final assignment satisfies all the constraints because no two connected variables have the same color.

### D3. Local search

**1. Simulated Annealing**

In simulated annealing, a move that makes the solution worse can still be accepted based on the temperature. The formula is:

P = e^(-ΔE/T)

Given that ΔE = 2:

| Temperature (T) | Calculation | Probability |
|---|---|---|
| 10 | e^(-2/10) | 0.8187 or 81.87% |
| 1 | e^(-2/1) | 0.1353 or 13.53% |
| 0.1 | e^(-2/0.1) | 0.00000000206 or approximately 0% |

From these calculations, I noticed that when the temperature is high, the computer is more likely to accept a move even if it makes the solution worse. However, as the temperature decreases, the probability becomes smaller.

This means that at the beginning, the algorithm explores more possibilities. As the temperature decreases, it becomes more selective and focuses on improving the solution.

**2. Local Minimum**

An example of a local minimum can be seen in the N-Queens problem. The computer may arrange the queens on the chessboard in a way where some queens are still attacking each other, but moving any one queen does not reduce the number of conflicts.

In this situation, hill climbing can become stuck because it normally looks for a move that improves the current solution.

Random restarts can help by allowing the computer to start again with a different arrangement of queens.

Simulated annealing can also help because it sometimes accepts a worse move. This may allow the computer to move away from the local minimum and eventually find a better solution.

### D4. Game trees

**1. Alpha-Beta Pruning**

I evaluated the tree from left to right, starting at the MAX nodes and moving upwards to the MIN nodes.

For the first branch:

- MAX(3, 12) = 12
- MAX(8, 2) = 8
- MIN(12, 8) = 8

The root MAX therefore has a value of at least 8.

For the middle branch, the first MAX node gives MAX(4, 6) = 6. Since the root already has a better value of 8, the remaining branch does not need to be evaluated. Therefore, the leaves 16 and 5 are pruned.

For the right branch, the first MAX node gives MAX(2, 1) = 2. Again, this is lower than the root's current best value of 8, so the leaves 7 and 9 are pruned.

**The minimax value of the root is 8, and MAX should select the left branch.**

The leaves that were not evaluated are **16, 5, 7 and 9**.

**2. Expectimax versus Minimax**

For expectimax, I replaced the MIN nodes with CHANCE nodes, where each child has an equal probability of being selected.

The expected values are:

- Left branch = (12 + 8) / 2 = 10
- Middle branch = (6 + 16) / 2 = 11
- Right branch = (2 + 9) / 2 = 5.5

Therefore, the expectimax value at the root is **11**, and MAX should select the **middle branch**.

I believe Pacman may prefer expectimax when the ghosts are not always making the best possible moves against him. Unlike minimax, which assumes that the opponent will always choose the worst outcome for Pacman, expectimax considers the probability of different outcomes. This may allow Pacman to make better decisions when the ghosts move unpredictably.

**3. Non-Zero-Sum Games**

In a non-zero-sum game, players may have different goals and utility functions. Therefore, the usual alpha-beta pruning method cannot always be applied because one player's gain does not necessarily mean the other player's loss. We would need to consider the different utility functions before determining whether pruning is possible.

---

## Generative AI Log

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| ChatGPT | I requested assistance understanding the different algorithms, implementing some of the Python functions and explaining the written questions. | I used the suggested code and explanations to help complete the assignment. I also ran the Python programs and autograder to check the results. |
| ChatGPT | While working on the assignment, I encountered several errors. In some cases, the autograder was showing 0/6, 0/5 and 0/8, and I was having difficulty identifying where the problems were. I uploaded screenshots of the errors and requested assistance. | ChatGPT helped me interpret the error messages, identify mistakes such as code being placed in the wrong section, and provided step-by-step instructions on what to check and correct. I followed the instructions and reran the tests to determine whether the problems were resolved. |
| ChatGPT | I also requested assistance interpreting the results from my timetabling experiments so that I can properly organise my written explanations. | I ran the experiments and used the assistance to organize the findings. |