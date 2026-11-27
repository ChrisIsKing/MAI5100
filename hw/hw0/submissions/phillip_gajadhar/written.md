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

The runtimes below are single-run wall-clock measurements on my machine. Since
the graph contains only 21 towns, the sub-millisecond values should be treated
as approximate.

| Start → Goal | Mode | Algorithm | Cost | Expanded | ms | Route |
|---|---|---|---|---|---|---|
| Georgetown → Lethem | km | BFS | 555.6 | 20 | 0.04 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | DFS | 573.8 | 20 | 0.03 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | UCS | 555.6 | 20 | 0.06 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | Greedy | 573.8 | 6 | 0.06 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | A* | 555.6 | 16 | 0.06 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Charity → Corriverton | hours | BFS | 9.5 | 20 | 0.05 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | DFS | 26.6 | 15 | 0.03 | Charity → Anna Regina → Parika → Bartica → Mahdia → Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | UCS | 9.5 | 13 | 0.05 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | Greedy | 10.9 | 10 | 0.07 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | A* | 9.5 | 12 | 0.08 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Bartica → Kwakwani | km | BFS | 568.5 | 9 | 0.03 | Bartica → Mahdia → Linden → Kwakwani |
| Bartica → Kwakwani | km | DFS | 516.4 | 15 | 0.02 | Bartica → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Linden → Kwakwani |
| Bartica → Kwakwani | km | UCS | 498.2 | 17 | 0.04 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kwakwani |
| Bartica → Kwakwani | km | Greedy | 568.5 | 3 | 0.04 | Bartica → Mahdia → Linden → Kwakwani |
| Bartica → Kwakwani | km | A* | 498.2 | 12 | 0.05 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kwakwani |
| Parika → Anna Regina | hours | BFS | 5.0 | 2 | 0.01 | Parika → Anna Regina |
| Parika → Anna Regina | hours | DFS | 5.0 | 19 | 0.03 | Parika → Anna Regina |
| Parika → Anna Regina | hours | UCS | 5.0 | 14 | 0.03 | Parika → Anna Regina |
| Parika → Anna Regina | hours | Greedy | 5.0 | 1 | 0.03 | Parika → Anna Regina |
| Parika → Anna Regina | hours | A* | 5.0 | 10 | 0.05 | Parika → Anna Regina |
| Georgetown → Timehri | km | BFS | 43.8 | 4 | 0.01 | Georgetown → Timehri |
| Georgetown → Timehri | km | DFS | 43.8 | 1 | 0.01 | Georgetown → Timehri |
| Georgetown → Timehri | km | UCS | 42.6 | 6 | 0.02 | Georgetown → Diamond → Soesdyke → Timehri |
| Georgetown → Timehri | km | Greedy | 43.8 | 1 | 0.02 | Georgetown → Timehri |
| Georgetown → Timehri | km | A* | 42.6 | 4 | 0.02 | Georgetown → Diamond → Soesdyke → Timehri |
| Georgetown → Timehri | hours | BFS | 0.9 | 4 | 0.01 | Georgetown → Timehri |
| Georgetown → Timehri | hours | DFS | 0.9 | 1 | 0.01 | Georgetown → Timehri |
| Georgetown → Timehri | hours | UCS | 0.9 | 6 | 0.02 | Georgetown → Timehri |
| Georgetown → Timehri | hours | Greedy | 0.9 | 1 | 0.02 | Georgetown → Timehri |
| Georgetown → Timehri | hours | A* | 0.9 | 5 | 0.02 | Georgetown → Timehri |

The Georgetown–Lethem route crosses the Kurupukari–Annai ferry. The
Charity–Corriverton and Parika–Anna Regina routes use the Parika–Anna Regina
ferry, and every route out of Bartica begins on one of its ferry connections.

### C3.2 Analysis

**Optimality.** UCS was optimal in every experiment because all edge costs are
nonnegative. A* returned the same optimal costs as UCS because its heuristic is
admissible and consistent in both modes. BFS and DFS have no weighted-cost
optimality guarantee. BFS minimizes the number of roads, not kilometres or
hours; for example, it chose the direct Georgetown–Timehri road at 43.8 km,
while UCS and A* found the 42.6 km route through Diamond and Soesdyke. On the
Bartica–Kwakwani query, BFS returned 568.5 km and DFS returned 516.4 km, both
worse than the 498.2 km optimum. They were optimal on some other runs only by
coincidence or because the useful route was structurally unavoidable.

**Greedy search.** Greedy search often expanded very few nodes, but it failed
whenever choosing the town that looked closest to the goal led to an expensive
route. It returned 573.8 km instead of 555.6 km from Georgetown to Lethem,
568.5 km instead of 498.2 km from Bartica to Kwakwani, and 10.9 hours instead
of 9.5 hours from Charity to Corriverton. Greedy uses only $h(n)$ and ignores
both the cost already paid and the actual road or ferry cost needed to reach a
promising-looking town.

**A* versus UCS.** Across the six runs, UCS expanded 76 nodes and A* expanded
59, a reduction of about 22%. The individual reductions were 20% for
Georgetown–Lethem, 8% for Charity–Corriverton, 29% for Bartica–Kwakwani, 29%
for Parika–Anna Regina, 33% for Georgetown–Timehri in kilometre mode, and 17%
for the same pair in hours mode. The hours heuristic is deliberately
conservative because it assumes travel at 72 km/h everywhere, so on some
queries it provides less separation between alternatives; this explains why
A* sometimes expanded almost as many nodes as UCS.

**Distance versus time.** The optimal route changed between the two modes for
Georgetown–Timehri. In kilometre mode, the three-road route through Diamond
and Soesdyke costs 42.6 km, slightly less than the 43.8 km direct road. In hours
mode, the direct road takes 0.87 hours, compared with 0.90 hours through
Diamond and Soesdyke, so the direct route becomes optimal. Ferries make this
distinction even more important: Parika–Anna Regina is only 58.1 km but takes
5.01 hours. In the selected ferry queries that crossing is a bridge to the
Essequibo coast, so the route cannot avoid it; changing cost modes changes its
penalty rather than its inclusion. The same issue occurs on the
Kurupukari–Annai connection toward Lethem.

### C3.3 Formulation critique

The model ignores at least two important features of real travel:

1. **Ferry schedules and waiting times.** A ferry may operate only at certain
   times, and a traveler may wait before boarding. To model this, I would change
   a state from just `town` to `(town, time_slot)`, add an explicit wait action,
   and allow a ferry action only at its scheduled departure. Road and ferry
   costs would advance the time component. With $T$ time slots, the state space
   would grow from $|V|$ town states to as many as $|V|T$ time-dependent states.
2. **Seasonal road conditions.** Rain can substantially change speeds or make
   roads such as the Linden–Lethem corridor temporarily impassable. A realistic
   model would make edge availability and cost depend on season, weather, and
   possibly vehicle type rather than treating each road cost as fixed.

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
| OpenAI Codex | Explain Q5 and review my `CornersProblem` state representation. | I used the explanation to implement and check the position/outstanding-corners state. |
| OpenAI Codex | Advise on Q6 and review my `cornersHeuristic`. | I used the admissibility guidance and test results to validate the heuristic. |
| OpenAI Codex | Advise on Q7, review `foodHeuristic`, and add distance caching. | I used the explanation to understand the heuristic and accepted the tested cache refactor. |
| OpenAI Codex | Advise on Q8. | I used the explanation of `AnyFoodSearchProblem` and BFS to understand the implementation. |
| OpenAI Codex | Explain and complete Part B, create its state-space diagram, and revise selected answers. | I reviewed the derivations, diagram, and Guyana hand traces against the supplied data. |
| OpenAI Codex | Advise on and implement Q9. | I reviewed the route-problem model and greedy search implementation after its tests passed. |
| OpenAI Codex | Advise on and implement Q10. | I reviewed the 72 km/h heuristic argument and its admissibility and consistency tests. |
| OpenAI Codex | Complete C3 using measured route experiments. | I reviewed the results table, comparison of algorithms, ferry analysis, and formulation critique. |
