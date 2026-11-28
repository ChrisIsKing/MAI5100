# HW0 Written Answers

**Name:** Kevin Edwards
**Student ID:** 1009024

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1.
2.BFS: 1->2->3->4->5->6->7->8->9->10->11 , DFS limit3: 1->2->4->8->9->5->10->11,  
  iterative deepening search:limit 0: 1
  limit 1: 1->2->3
  limit 2: 1->2->4->5->3->6->7
  limit 3: 1->2->4->8->9->5->10->11
3.Bi-directional search would work well wince each state has max 2 successors and a max depth limit of 3 from both start points(1 and 11). The branching factor from 1 would be 2  since each state splits off 2 other states, and a branching factor of 1 from 11 since the reverse is half the states of the forward branching factor.
4.For any state left(2k) with a dept limit =1 , search from left to right with the right state being (2k+1) , if no goal , increase depth limit by 1 and repeat until goal(g) is found. The value of a good problem formulation makes it easier to find a goal state and an optimal solution.

### B2. Problem formulation and heuristics

1. if n=3, the grid will be n^2 = 9. one vehicle will have 9 states available , while the seconds vehicle will have 8 states available since one will be occupied by the first vehicle. and the third will have 7 states since two will be occupied by the first two vehicles. Because each vehicle can be in any of the cells and only one cell can have one vehicle at a time, the total states is given by the permutation formula: P(9,3) = (n^2)!/(n^2-n)! = 504 states. Given n is 3
2.since each vehicle has 5 actions (up, down, left, right, wait), and they are 3 vehicles in this case, we will have 5^3 = 125 possible actions, using function 5^n where n is the number of vehicles.
3.An admissible heuristic is basically the manhattan distance of each vehicle to its goal.WE can write this as D=|x1-x2|+|y1-y2|, which would give us 4. Example car 1 at 1,1 goals is 3,3. Thus |1-3|+|1-3| = 2+2 = 4. 
4. The $\max_i h_i$ is admissible. It takes the maximum heuristic value of all the vehicles which is 4. 4 works for each vehicle.  $\min_i h_i$ is also admissible even though it optimistically underestimates the remaining distance for 2 of the vehicles, given the min hueristic is 2. $\sum_i h_i$ is not admissible because it overestimates the remaining distance for the vehicles. The sum total would be 10 at the very least, which is 6 more than the optimal solution. 

### B3. Proofs about heuristics

1.See drawing attached
2.See drawing attached
3. Will come back to this

### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

| Town | h (km) |
|---|---|
| Ituni |0|
|kwakwani|36.67|
Linden|	53.45|
Mahdia  |102.62|
Bartica	|105.08|
Kurupukari| 106.68|
Timehri	|108.80|
Soesdyke |112.46|
New Amsterdam| 113.77|
Rosignol |114.56|
Corriverton	| 130.19|
Diamond	|131.64|
Mahaica	|133.11|
Ogle	|138.26|
Georgetown	|141.85|
Vreed en Hoop	|142.19|
Parika	|148.69|
Anna Regina	|193.94|
Annai	|200.54|
Charity	|210.60|
Lethem	|294.35|


**BFS** (expansion order, fringe at each step):
Bartica- Mahdia, Parika
Mahdia- parika, linden
Parika- linden, Anna regina, Vreed en hoop
Linden- Anna Regina, Vreed en hoop, Ituni, Kurupukari,kwakwani,soesdyke
Anna Regina-Vreed en hoop, Ituni, Kurupukari,kwakwani,soesdyke, charity
Vreed en hoop-Ituni, Kurupukari,kwakwani,soesdyke, charity,georgetown
Ituni -	Kurupukari, Kwakwani, Soesdyke, Charity, Georgetown

**UCS** (expansion order, fringe and g at each step):
Bartica-     parika(235.2), mahdia(265.8)
Parika-      Mahdia(265.8), Vreed en Hoop(266.1), Anna Regina(293.3)
Mahdia-      Vreed en Hoop(266.1), Anna Regina(293.3), Linden(461.3)
Vreed en Hoop-    Georgetown(281.6), Anna Regina(293.3), Linden(461.3)
Georgetown-    Ogle(288.6), Anna Regina(293.3), Diamond(294.6), Timehri(325.4), Linden(461.3)
Ogle-         Anna Regina(293.3), Diamond(294.6), Mahaica(321.6), Timehri(325.4), Linden(461.3)
Anna Regina-  Diamond(294.6), Charity(318.5), Mahaica(321.6), Timehri(325.4), Linden(461.3)
Diamond-     Soesdyke(315.7), Charity(318.5), Mahaica(321.6), Timehri(325.4), Linden(461.3)
Soesdyke-    Charity(318.5), Mahaica(321.6), Timehri(324.2), Linden(391.0)
Charity-     Mahaica(321.6), Timehri(324.2), Linden(391.0)
Mahaica-     Timehri(324.2), Rosignol(387.2), Linden(391.0)
Timehri-     Rosignol(387.2), Linden(391.0)
Rosignol-    Linden(391.0), New Amsterdam(399.7)
Linden-     New Amsterdam(399.7), Ituni(456.8), Kwakwani(498.2), Kurupukari(617.8)
New Amsterdam-  Ituni(456.8), Corriverton(473.9), Kwakwani(498.2), Kurupukari(617.8)
Ituni-	  Corriverton(473.9), Kwakwani(498.2), Kurupukari(617.8)

**A\*** (expansion order, fringe with g, h, f at each step):
Bartica - Mahdia (265.80, 102.62, 368.42); Parika (235.20, 148.69, 383.89)
Mahdia. - Parika (235.20, 148.69, 383.89); Linden (461.30, 53.45, 514.75)
Parika - Vreed en Hoop (266.10, 142.19, 408.29); Anna Regina (293.30, 193.94, 487.24); Linden (461.30, 53.45, 514.75)
Vreed en Hoop - Georgetown (281.60, 141.85, 423.45); Anna Regina (293.30, 193.94, 487.24); Linden (461.30, 53.45, 514.75)
Georgetown - Diamond (294.60, 131.64, 426.24); Ogle (288.60, 138.26, 426.86); Timehri (325.40, 108.80, 434.20); Anna Regina (293.30, 193.94, 487.24); Linden (461.30, 53.45, 514.75)

Diamond -Ogle (288.60, 138.26, 426.86); Soesdyke (315.70, 112.46, 428.16); Timehri (325.40, 108.80, 434.20); Anna Regina (293.30, 193.94, 487.24); Linden (461.30, 53.45, 514.75)

Ogle-Soesdyke (315.70, 112.46, 428.16); Timehri (325.40, 108.80, 434.20); Mahaica (321.60, 133.11, 454.71); Anna Regina (293.30, 193.94, 487.24); Linden (461.30, 53.45, 514.75)

Soesdyke- Timehri (324.20, 108.80, 433.00); Linden (391.00, 53.45, 444.45); Mahaica (321.60, 133.11, 454.71); Anna Regina (293.30, 193.94, 487.24)

Timehri-Linden (391.00, 53.45, 444.45); Mahaica (321.60, 133.11, 454.71); Anna Regina (293.30, 193.94, 487.24)

Linden- Mahaica (321.60, 133.11, 454.71); Ituni (456.80, 0.00, 456.80); Anna Regina (293.30, 193.94, 487.24); Kwakwani (498.20, 36.67, 534.87); Kurupukari (617.80, 106.68, 724.48)

Mahaica- Ituni (456.80, 0.00, 456.80); Anna Regina (293.30, 193.94, 487.24); Rosignol (387.20, 114.56, 501.76); Kwakwani (498.20, 36.67, 534.87); Kurupukari (617.80, 106.68, 724.48)

Ituni-Anna Regina (293.30, 193.94, 487.24); Rosignol (387.20, 114.56, 501.76); Kwakwani (498.20, 36.67, 534.87); Kurupukari (617.80, 106.68, 724.48)


| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---|---|
| BFS | Bartica → Mahdia → Linden → Ituni| 521.7km| no|
| UCS | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni| 456.8km|yes |
| A* | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni|456.8km |yes|

Why A* expanded fewer (or not fewer) nodes than UCS:
A* search exanped fewer nodes because  it always prioritise the nodes with the lowest f(n) value , therefore it is possible to reach the goal before expanding lesser priority nodes that would have been expanded by UCS
---

## Part C: Route Planning in Guyana

### Autograder output

Paste the final lines of `python autograder.py --no-graphics`:

```
```

### Heuristic for the "hours" cost mode

Explain the speed you divide by and why it guarantees admissibility:

### C3.1 Results table

| Start → Goal | Mode | Algorithm | Cost | Expanded | ms | Route |
|---|---|---|---|---|---|---|
| | | BFS | | | | |
| | | DFS | | | | |
| | | UCS | | | | |
| | | Greedy | | | | |
| | | A* | | | | |

### C3.2 Analysis

### C3.3 Formulation critique

---

## Part D: Search vs. LLMs

### D1. Transcripts

For each instance: model and version, exact prompt, full response.

#### Instance 1

#### Instance 2

#### Instance 3

#### Instance 4 (8-puzzle)

#### Instance 5 (8-puzzle)

### D2. Evaluation

| Instance | LLM answer valid? | LLM cost | Optimal cost (A*/BFS) | Hallucinations? |
|---|---|---|---|---|
| | | | | |

### D3. Reflection (200–300 words)

---

## Generative AI Log

List every use of generative AI for this homework, excluding the Part D experiments above.

| Tool | What I asked | How I used the answer |
|---|---|---|
| | | |
