# HW0 Written Answers

**Name: Udisha Richards**
**Student ID: 1013469**

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1.
2.
3.
4.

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
| MetaAI |Asked it to explain the graph-search Depth First Search for question 1 in search.py and asked it to explain the visited aspect and how it prevents looping. | I used the explanation to understand the different parts of the code then typed it. |

| MetaAI |Asked it to explain the graph-search Breadth First Search for question 2 in search.py and asked it to explain the visited aspect and how it prevents looping. | I used the explanation to understand the different parts of the code then typed it. I also asked it to help debug a TypeError and it pointed out I had written actions + [actions] instead of actions + [action], which I then fixed.|

| MetaAI | Asked it to debug syntax errors for me in search.py and to explain the concept of UCS| Used it to debug the syntax errors in search.py (missing comma, typo) and also to help run pacman.py/autograder on mac with python3. I typed the code that i understand.|


| MetaAI | Asked it to explain the A* search for question 4 step by step, Explain the maths aspect with a small example | I then wrote my version of the code in search.py and used worked out f = g + h by hand with manhattan distance. 

| MetaAI | Asked it to debug syntax errors for me in searchAgent.py and to explain the concept of the CornersProblem| Used it to debug the syntax and logic errors in searchAgent.py (misspelt word and addition of brackets that had to be taken out). 

| MetaAI | Asked it to explain the design for cornersHeuristic in Q6, asked it to debug why A* was expanding 1,592,396 nodes on mediumCorners | I then wrote the code myself in searchAgents.py, change the code after debugging and got the final expansion count dropped to 692 |

| MetaAI | Asked it to explain the design for foodHeuristic in Q7, asked it t0 debug why A* was expanding 9342 nodes on trickySearch | I then wrote the code myself in searchAgents.py, change the code after debugging and got the final expansion count dropped to 8600 |

