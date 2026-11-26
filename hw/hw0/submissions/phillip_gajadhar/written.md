# HW0 Written Answers

**Name: Phillip Gajadhar**
**Student ID: 1008999**

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1. State–space diagram (states 1–15)
<img src="b1_state_space.png" />

2.
  - Breadth-first search visits: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
  - Depth-limited search with limit 3 visits: 1, 2, 4, 8, 9, 5, 10, 11
  -  Iterative Deepening DFS (limits 0 → 1 → 2 → 3):
        ```text
        limit 0: 1
        limit 1: 1, 2, 3
        limit 2: 1, 2, 4, 5, 3, 6, 7
        limit 3: 1, 2, 4, 8, 9, 5, 10, 11
        ```
3. Moving forward from the root, each node has two children, so $b_f=2$.
   Moving backward from any node except the root, there is exactly one parent,
   $\lfloor k/2\rfloor$, so $b_b=1$. Because the backward frontier grows
   linearly, the two frontiers meet after at most
   $\lceil\log_2 11\rceil=4$ levels, so bidirectional search would be very
   efficient.

4. Each state label encodes its unique path in binary -- Writing the goal in binary, dropping
the most-significant 1, and reading the remaining bits left-to-right gives the complete action
sequence (bit 0 =Left, bit 1 =Right)-- making the path from 1 to any goal can be obtained with
no search.

### B2. Problem formulation and heuristics


1. The vehicles are labeled, and a state assigns each of the `n` vehicles to a
   distinct square among the `n^2` grid squares. Therefore the state-space size
   is the number of injective assignments:

   $$
   P(n^2,n) = \binom{n^2}{n}n!
            = \frac{(n^2)!}{(n^2-n)!}.
   $$

2. For an individual vehicle there are at most five distinct actions: the four
   cardinal moves plus *Stay/Hop*. Assuming no action conflicts, the joint
   action at a timestep is the Cartesian product of the individual choices,
   yielding the upper bound

   $$
   \boxed{b(n)=5^n}.
   $$

3. Vehicle `i` has goal position `(n-i+1,n)`. Let its Manhattan displacement
   from `(x,y)` be

   $$
   D_i(x,y)=|x-(n-i+1)|+|y-n|.
   $$

    A hop can reduce by at most two squares in one time-step, so

   $$
   h_i(x,y)=\left\lceil\frac{D_i(x,y)}{2}\right\rceil.
   $$

    never overestimates the remaining time and is therefore admissible (and dominates the plain Manhattan distance).

4. The overall path cost is the number of simultaneous timesteps.

   - $\sum_i h_i$ is **not admissible in general**. It adds work that can be
     performed simultaneously. For example, if several vehicles each require
     `k` timesteps and can move concurrently, the solution can take `k`
     timesteps while the sum is `nk`.
   - $\max_i h_i$ is **admissible**. All vehicles must reach their goals, so
     the plan cannot finish sooner than the largest individual lower bound.
   - $\min_i h_i$ is also **admissible**, since it is no greater than the
     admissible maximum, but it is much less informative.


### B3. Proofs about heuristics

1. Let an optimal path from node $n=n_0$ to a goal be
   $n_0,n_1,\ldots,n_k$. Consistency gives

   $$h(n_j)\le c(n_j,n_{j+1})+h(n_{j+1}).$$

   Applying this inequality repeatedly along the path gives

   $$
   h(n)\le \sum_{j=0}^{k-1}c(n_j,n_{j+1})+h(n_k).
   $$

   Since $h(n_k)=h(\text{goal})=0$ and the chosen path is optimal, the sum is
   $h^*(n)$, the true optimal cost-to-go. Thus $h(n)\le h^*(n)$, which proves
   that $h$ is admissible.

2. Since $h_1$ and $h_2$ are admissible,

   $$h_1(n)\le h^*(n)\quad\text{and}\quad h_2(n)\le h^*(n).$$

   Therefore $\max(h_1(n),h_2(n))\le h^*(n)$, so their maximum is admissible.
   Their sum is not necessarily admissible. As a counterexample, suppose both
   heuristics are perfect and $h_1(n)=h_2(n)=h^*(n)>0$. Their sum is then
   $2h^*(n)$, which overestimates the true cost.

3. Let the optimal solution cost be $C^*$. When weighted A* selects a goal
   $G$, there is still some frontier node $n$ on an optimal path (unless the
   optimal goal has already been selected). Because weighted A* selects the
   smallest $g+w h$ and $h(G)=0$,

   $$g(G)\le g(n)+w h(n).$$

   Admissibility gives $h(n)\le C^*-g(n)$ for a node on the optimal path. Hence

   $$
   g(G)\le g(n)+w(C^*-g(n))
        = wC^*-(w-1)g(n)
        \le wC^*.
   $$

   Thus the returned solution costs at most `w` times optimal under the stated
   assumptions. A user may accept this bounded loss of solution quality because
   weighting the heuristic often reduces node expansions, memory use, and
   runtime enough to solve a problem that ordinary A* cannot solve promptly.


### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

| Town | h (km) |
|---|---|
| Anna Regina | 193.94 |
| Bartica | 105.08 |
| Diamond | 131.64 |
| Georgetown | 141.85 |
| Ituni | 0.00 |
| Kurupukari | 106.68 |
| Kwakwani | 36.67 |
| Linden | 53.45 |
| Mahaica | 133.11 |
| Mahdia | 102.62 |
| Ogle | 138.26 |
| Parika | 148.69 |
| Rosignol | 114.56 |
| Soesdyke | 112.46 |
| Timehri | 108.80 |
| Vreed en Hoop | 142.19 |

**BFS** (expansion order, fringe at each step):

```text
Initial:             Bartica(d=0,g=0.0)
Expand Bartica:      Mahdia(d=1,g=265.8); Parika(d=1,g=235.2)
Expand Mahdia:       Parika(d=1,g=235.2); Linden(d=2,g=461.3)
Expand Parika:       Anna Regina(d=2,g=293.3); Linden(d=2,g=461.3);
                     Vreed en Hoop(d=2,g=266.1)
Expand Anna Regina:  Linden(d=2,g=461.3); Vreed en Hoop(d=2,g=266.1);
                     Charity(d=3,g=318.5)
Expand Linden:       Vreed en Hoop(d=2,g=266.1); Charity(d=3,g=318.5);
                     Ituni(d=3,g=527.1); Kurupukari(d=3,g=688.1);
                     Kwakwani(d=3,g=568.5); Soesdyke(d=3,g=536.6)
Expand Vreed en Hoop: Charity(d=3,g=318.5); Georgetown(d=3,g=281.6);
                      Ituni(d=3,g=527.1); Kurupukari(d=3,g=688.1);
                      Kwakwani(d=3,g=568.5); Soesdyke(d=3,g=536.6)
Expand Charity:      Georgetown(d=3,g=281.6); Ituni(d=3,g=527.1);
                     Kurupukari(d=3,g=688.1); Kwakwani(d=3,g=568.5);
                     Soesdyke(d=3,g=536.6)
Expand Georgetown:   Ituni(d=3,g=527.1); Kurupukari(d=3,g=688.1);
                     Kwakwani(d=3,g=568.5); Soesdyke(d=3,g=536.6);
                     Diamond(d=4,g=294.6); Ogle(d=4,g=288.6);
                     Timehri(d=4,g=325.4)
Select Ituni:        goal test succeeds; stop without expanding Ituni.
```

Expansion order:
`Bartica, Mahdia, Parika, Anna Regina, Linden, Vreed en Hoop, Charity, Georgetown`.

**UCS** (expansion order, fringe and g at each step):

```text
Initial:              Bartica(g=0.0)
Expand Bartica:       Parika(235.2); Mahdia(265.8)
Expand Parika:        Mahdia(265.8); Vreed en Hoop(266.1); Anna Regina(293.3)
Expand Mahdia:        Vreed en Hoop(266.1); Anna Regina(293.3); Linden(461.3)
Expand Vreed en Hoop: Georgetown(281.6); Anna Regina(293.3); Linden(461.3)
Expand Georgetown:    Ogle(288.6); Anna Regina(293.3); Diamond(294.6);
                      Timehri(325.4); Linden(461.3)
Expand Ogle:          Anna Regina(293.3); Diamond(294.6); Mahaica(321.6);
                      Timehri(325.4); Linden(461.3)
Expand Anna Regina:   Diamond(294.6); Charity(318.5); Mahaica(321.6);
                      Timehri(325.4); Linden(461.3)
Expand Diamond:       Soesdyke(315.7); Charity(318.5); Mahaica(321.6);
                      Timehri(325.4); Linden(461.3)
Expand Soesdyke:      Charity(318.5); Mahaica(321.6); Timehri(324.2);
                      Linden(391.0)
Expand Charity:       Mahaica(321.6); Timehri(324.2); Linden(391.0)
Expand Mahaica:       Timehri(324.2); Rosignol(387.2); Linden(391.0)
Expand Timehri:       Rosignol(387.2); Linden(391.0)
Expand Rosignol:      Linden(391.0); New Amsterdam(399.7)
Expand Linden:        New Amsterdam(399.7); Ituni(456.8); Kwakwani(498.2);
                      Kurupukari(617.8)
Expand New Amsterdam: Ituni(456.8); Corriverton(473.9); Kwakwani(498.2);
                       Kurupukari(617.8)
Select Ituni:         goal test succeeds; stop without expanding Ituni.
```

Expansion order:
`Bartica, Parika, Mahdia, Vreed en Hoop, Georgetown, Ogle, Anna Regina,`
`Diamond, Soesdyke, Charity, Mahaica, Timehri, Rosignol, Linden, New Amsterdam`.

**A\*** (expansion order, fringe with g, h, f at each step):
Fringe entries are `(g,h,f)` in kilometres and are ordered by `f=g+h`.

```text
Initial:
  Bartica(0.0,105.08,105.08)

Expand Bartica:
  Mahdia(265.8,102.62,368.42); Parika(235.2,148.69,383.89)
Expand Mahdia:
  Parika(235.2,148.69,383.89); Linden(461.3,53.45,514.75)
Expand Parika:
  Vreed en Hoop(266.1,142.19,408.29); Anna Regina(293.3,193.94,487.24);
  Linden(461.3,53.45,514.75)
Expand Vreed en Hoop:
  Georgetown(281.6,141.85,423.45); Anna Regina(293.3,193.94,487.24);
  Linden(461.3,53.45,514.75)
Expand Georgetown:
  Diamond(294.6,131.64,426.24); Ogle(288.6,138.26,426.86);
  Timehri(325.4,108.80,434.20); Anna Regina(293.3,193.94,487.24);
  Linden(461.3,53.45,514.75)
Expand Diamond:
  Ogle(288.6,138.26,426.86); Soesdyke(315.7,112.46,428.16);
  Timehri(325.4,108.80,434.20); Anna Regina(293.3,193.94,487.24);
  Linden(461.3,53.45,514.75)
Expand Ogle:
  Soesdyke(315.7,112.46,428.16); Timehri(325.4,108.80,434.20);
  Mahaica(321.6,133.11,454.71); Anna Regina(293.3,193.94,487.24);
  Linden(461.3,53.45,514.75)
Expand Soesdyke:
  Timehri(324.2,108.80,433.00); Linden(391.0,53.45,444.45);
  Mahaica(321.6,133.11,454.71); Anna Regina(293.3,193.94,487.24)
Expand Timehri:
  Linden(391.0,53.45,444.45); Mahaica(321.6,133.11,454.71);
  Anna Regina(293.3,193.94,487.24)
Expand Linden:
  Mahaica(321.6,133.11,454.71); Ituni(456.8,0.00,456.80);
  Anna Regina(293.3,193.94,487.24); Kwakwani(498.2,36.67,534.87);
  Kurupukari(617.8,106.68,724.48)
Expand Mahaica:
  Ituni(456.8,0.00,456.80); Anna Regina(293.3,193.94,487.24);
  Rosignol(387.2,114.56,501.76); Kwakwani(498.2,36.67,534.87);
  Kurupukari(617.8,106.68,724.48)
Select Ituni:
  goal test succeeds; stop without expanding Ituni.
```

Expansion order:
`Bartica, Mahdia, Parika, Vreed en Hoop, Georgetown, Diamond, Ogle, Soesdyke,`
`Timehri, Linden, Mahaica`.
| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---|---|
| BFS | Bartica -> Mahdia -> Linden -> Ituni | 527.1 | No |
| UCS | Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni | 456.8 | Yes |
| A* | Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni | 456.8 | Yes |

Why A* expanded fewer (or not fewer) nodes than UCS:

UCS orders the fringe using only `g`, so it expands inexpensive partial routes
along the coast even when those towns lie away from Ituni. Before reaching the
goal it consequently expands Anna Regina, Charity, Rosignol, and New Amsterdam,
among others. A* adds straight-line distance to Ituni. This raises the priority
values of geographically unpromising coastal branches and favors the route
toward Soesdyke and Linden. A* expanded 11 non-goal nodes, compared with 15 for
UCS. It still returned the same optimal 456.8 km route because straight-line
distance is an admissible and consistent lower bound on road distance.

---

## Part C: Route Planning in Guyana

### Autograder output

Paste the final lines of `python autograder.py --no-graphics`:

```
```

### Heuristic for the "hours" cost mode

The fastest segment in the supplied network is Soesdyke--Linden, whose average
speed is

$$
\frac{75.3\text{ km}}{1.05\text{ hours}}\approx 71.714\text{ km/h}.
$$

Using 72 km/h as a safe upper bound and define the hours heuristic as

$$
h(n)=\frac{d_{\text{haversine}}(n,\text{goal})}{72}.
$$

This is admissible because straight-line distance cannot exceed road distance,
and 72 km/h is at least as fast as every segment in the network. It is also
consistent: the haversine distance obeys the triangle inequality, and for each
road the straight-line distance divided by 72 is no greater than that road's
travel time. Thus $h(n)\le c(n,n')+h(n')$ for every neighboring pair.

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
