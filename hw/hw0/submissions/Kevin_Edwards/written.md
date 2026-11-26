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

1.
2.
3.

### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

| Town | h (km) |
|---|---|
| | |

**BFS** (expansion order, fringe at each step):

**UCS** (expansion order, fringe and g at each step):

**A\*** (expansion order, fringe with g, h, f at each step):

| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---|---|
| BFS | | | |
| UCS | | | |
| A* | | | |

Why A* expanded fewer (or not fewer) nodes than UCS:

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
