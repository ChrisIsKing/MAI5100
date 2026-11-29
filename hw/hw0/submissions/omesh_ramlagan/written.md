# HW0 Written Answers

**Name: Omesh Ramlagan**
**Student ID: 1030001**

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1. Diagram of the state space for 1 to 15 using successors $2k$ and $2k+1$

```text
                        1
                 ┌──────┴──────┐
                 2             3
              ┌──┴──┐       ┌──┴──┐
              4     5       6     7
            ┌─┴─┐ ┌─┴─┐   ┌─┴─┐ ┌─┴─┐
            8   9 10 11  12  13 14  15
```

2. **GOAL = 11**
- Breath-first search searches wide (level by level): Order of traversal 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, **11**
- Depth-limited search *(limit 3)*: searches vertical: Order of traversal 1, 2, 4, 8, 9, 5, 10, **11**
- Iterative deeping *(limit 3)* :
    - Limit 0: 1
    - Limit 1: 1, 2, 3
    - Limit 2: 1, 2, 4, 5, 3, 6, 7
    - Limit 3: 1, 2, 4, 8, 9, 5, 10, **11**

3. Bidirectional Search:
    - Forward branching factor: 2 because each k has two successors
    - Backward branching factor: 1 because each k has one predecessor

    Therefore bidriectional search can work well. The forward branch has a time complexity of O(2^(d/2)) and the backward O(d/2).

4. *Unfinished*

### B2. Problem formulation and heuristics

1.
2.
3.
4.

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
Provisional grades
==================
Question q1: 3/3
Question q2: 3/3
Question q3: 3/3
Question q4: 3/3
Question q5: 3/3
Question q6: 3/3
Question q7: 5/4
Question q8: 3/3
Question q9: 0/4
Question q10: 0/4
------------------
Total: 26/33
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

I will start off by saying I had a late start to the assignment and I will do better for HW1.
The portion of the homework I covered helped me to understand more in depth about the search algoritms. The pacman game was an applicable way to see first hand a real usecase and application for these algorthms. It was interesting the see the different paths of pacman based on the algorithm and/or heuristic selected.

## Generative AI Log

List every use of generative AI for this homework, excluding the Part D experiments above.

| Tool | What I asked | How I used the answer |
|---|---|---|
| Claude | I need to understand the codebase to figure out how to implement the graph version of the depth first search | I used the project feature of claude to understand the codebase a little faster |
| Claude | Can you give me an example code for this algorithm: depthFirstSearch | I used the example to give myself a start |
| Claude | Is this correct. I am assuming it is not because I need to pass in item and priority for the priorityqueue | I asked this question after I wrote my code for UCS and I gave it to the GenAI to review.|
| Claude | Can you give me an algorithm for A* search. No code just the algorithm | I asked for the pseudocode and wrote the code |
| Claude | Review my code | I gave the GenAI my written code for A* search and asked it to review |
| Claude | I need to implement the CornersProblem in searchAgents.py. Give me pseudocode of what needs to be done | I asked for the pseudocode and wrote the code |
| Claude | I need to implement the cornersHeuristic in searchAgents.py. Can you give me the pseudocode of how to do this using the manhattan distance approach | I asked for the pseudocode and wrote the code |
| Claude | I have to implement the foodHeuristic in searchAgents.py - provide the pseudocode | I asked for the pseudocode and wrote the code |
