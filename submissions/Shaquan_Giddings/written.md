# HW0 Written Answers

**Name: Shaquan Antone Giddings**
**Student ID: 1037224**

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1.![state_diagram.jpeg](../../../../Downloads/state_diagram.jpeg)

<br>
<br>

2. <br>BFS: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 11<br>
    DFS limit = 3: 1 -> 2 -> 4 -> 5 -> 3 -> 6 -> 7 <br>
    Iterative Deepening: 1 -> 1 -> 2 -> 3 -> 1 -> 2 -> 4 -> 5 -> 3 -> 6 -> 7 -> 1 -> 2 -> 4 -> 8 -> 9 -> 5 -> 10 -> 11<br>

3. <br>Bidirectional search would solve this problem rather quickly, as the nodes expadning from the start state would join the ones coming from the gol state at around two levels. Whether or not this path is the best path is of no concern to the joining function, but that of a terminating function.<br>The branching factors moving forward are the two child nodes, and each node has one parent node making that the branching factor going backwards.<br><br>
4. <br>1. writing the goal (g) in binary<br> 2. Remove the leading 1<br>3. Read the remaining bits as actions<br><br>Regarding the value of a good problem formulation, we can see that in trimming unnecessary data the actions needed for an agent to reach its goal becomes much clearer.

### B2. Problem formulation and heuristics

1. <br> number of squares: n * n = n<sup>2</sup><br>
   vehicle 2 and one can't occupy same space, and their squares are alredy occupied by them so we have: n<sup>2</sup> - 2 choices<br>
   multiply for each vehicle:n<sup>2</sup> ( n<sup>2</sup> - 1 ) ( n<sup>2</sup> - 2 ) ... (n<sup>2</sup> - n + 1 )<br>
   state space: ( n<sup>2</sup> )! / ( n<sup>2</sup> - n ) !<br><br>
2. Each vehicle has five options (up, down, left, right, still). The branching factor is therefore 5<sup>n</sup><br><br>
3.  h<sub>i</sub> = |(n - i  1) - x | + |n - y|<br><br>
4. (a): this is not admissible because the vehicles move in parllel nd n vehicles can cut their distance by 1 in one step.<br><br> (b): this is also not admissible because hopping lets a vehicle cover 2 squares in one step<br><br> (c): this is admissible because when a vehicle moves normally its h<sub>i</sub> is reduced by at most 1, if a vehicle hops it's reduced by at most 2, and each hop needs its own vehicle staying put because at most 1 vehicle can hop over a given vehicle. That staying vehicle reduces its hᵢ by 0.


### B3. Proofs about heuristics

1.<br>heuristic is consistent for every node n and successor n': h(n)<= c (n, n') + h(n')<br> apply consistency rule: h(n<sub>0</sub>) <= c(n<sub>0</sub>, <sub>1</sub>) + h(n<sub>1</sub>)     h(n<sub>1</sub>) <= c(n<sub>1</sub>, n<sub>2</sub>) + h(n<sub>2</sub>) 
<br> h(n<sub>0</sub>) <= c(n<sub>0</sub>, n<sub>1</sub>)  + c(n<sub>1</sub>, n<sub>2</sub>) + ...  c(n<sub>k-1</sub>, n<sub>k</sub>) + h(n<sub>k</sub>)<br>
heuristic gol is 0: h(n<sub>k</sub>) = 0<br>
therefore: h(n<sub>0</sub>) <= <sup>k-1</sup>∑<sub>i = 0</sub> c(n<sub>i</sub>, n<sub>i+1</sub>)<br>
thus: h(n) <= h<sup>*</sup>(n)   proving that h is admissible<br><br>
2.<br>
   h<sub>1</sub> and h<sub>2</sub> are admissible: h<sub>1</sub>(n) <= h<sup>*</sup>(n) and h<sub>2</sub>(n) <= h<sup>*</sup>(n) for every n<br>
   h(n) = max(h<sub>1</sub>(n), h<sub>2</sub>(n)) is always equal to either h<sub>1</sub>(n) or h<sub>2</sub>(n), and both are <= h<sup>*</sup>(n)<br>
   therefore: h(n) <= h<sup>*</sup>(n) for every n, proving that max(h<sub>1</sub>, h<sub>2</sub>) is admissible<br><br>
   h<sub>1</sub>(n) + h<sub>2</sub>(n) is not admissible in general, counterexample:<br>
   two nodes S and G (goal), one edge S → G with cost 1, so h<sup>*</sup>(S) = 1<br>
   let h<sub>1</sub>(S) = h<sub>2</sub>(S) = 1 and h<sub>1</sub>(G) = h<sub>2</sub>(G) = 0, both are admissible since they equal the true cost<br>
   h<sub>1</sub>(S) + h<sub>2</sub>(S) = 1 + 1 = 2 > 1 = h<sup>*</sup>(S)<br>
   the sum overestimates the true cost, so h<sub>1</sub> + h<sub>2</sub> is not admissible<br><br>
3.<br>
   weighted A*: f(n) = g(n) + w · h(n), with w > 1 and h admissible: h(n) <= h<sup>*</sup>(n) and h(goal) = 0<br>
   let C<sup>*</sup> be the optimal cost and n<sub>0</sub>, n<sub>1</sub>, ..., n<sub>m</sub> be an optimal path from start to goal<br>
   until a goal is expanded, some node n<sub>i</sub> on the optimal path is always in the frontier (n<sub>0</sub> starts there, and expanding n<sub>i</sub> adds n<sub>i+1</sub>)<br>
   n<sub>i</sub> was reached along the optimal path, so: g(n<sub>i</sub>) + h<sup>*</sup>(n<sub>i</sub>) = C<sup>*</sup><br>
   f(n<sub>i</sub>) = g(n<sub>i</sub>) + w · h(n<sub>i</sub>) <= g(n<sub>i</sub>) + w · h<sup>*</sup>(n<sub>i</sub>) (h is admissible)<br>
   g(n<sub>i</sub>) + w · h<sup>*</sup>(n<sub>i</sub>) <= w · g(n<sub>i</sub>) + w · h<sup>*</sup>(n<sub>i</sub>) = w · C<sup>*</sup> (w > 1 and g >= 0)<br>
   so: f(n<sub>i</sub>) <= w · C<sup>*</sup><br>
   when the search picks a goal G to expand, n<sub>i</sub> is still in the frontier, so: f(G) <= f(n<sub>i</sub>)<br>
   h(G) = 0, so: cost(G) = g(G) = f(G) <= f(n<sub>i</sub>) <= w · C<sup>*</sup><br>
   thus: the solution returned costs at most w times the optimal cost<br><br>
   why accept a suboptimal answer: <br> 1. Faster execution: weighted A<sup>*</sup> can find solutions more quickly.<br>2. Less computation: may explore fewer nodes<br>3. Practical requirements: a good solution may be more useful than waiting a long time for the perfect solution <br><br>

### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

| Town | h (km) |
|---|---|
| Annai | 200.5 |
| Anna Regina | 193.9 |
| Bartica | 105.1 |
| Charity | 210.6 |
| Corriverton | 130.2 |
| Diamond | 131.6 |
| Georgetown | 141.8 |
| Ituni | 0.0 |
| Kurupukari | 106.7 |
| Kwakwani | 36.7 |
| Lethem | 294.4 |
| Linden | 53.5 |
| Mahaica | 133.1 |
| Mahdia | 102.6 |
| New Amsterdam | 113.8 |
| Ogle | 138.3 |
| Parika | 148.7 |
| Rosignol | 114.6 |
| Soesdyke | 112.5 |
| Timehri | 108.8 |
| Vreed en Hoop | 142.2 |


**BFS** (expansion order, fringe at each step):
<br><br>

**Expansion order:**

Bartica → Mahdia → Parika → Linden → Anna Regina → Vreed en Hoop → Ituni

**Fringe after each expansion:**

| Expanded node | g (km) | Fringe after expansion |
|---|---|---|
| Bartica | 0.0 | Mahdia (265.8), Parika (235.2) |
| Mahdia | 265.8 | Parika (235.2), Linden (461.3) |
| Parika | 235.2 | Linden (461.3), Anna Regina (293.3), Vreed en Hoop (266.1) |
| Linden | 461.3 | Anna Regina (293.3), Vreed en Hoop (266.1), Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6) |
| Anna Regina | 293.3 | Vreed en Hoop (266.1), Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6), Charity (318.5) |
| Vreed en Hoop | 266.1 | Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6), Charity (318.5), Georgetown (281.6) |
| Ituni | 527.1 | Goal reached |


**UCS** (expansion order, fringe and g at each step):
<br><br>

**Expansion order:**

Bartica → Parika → Mahdia → Vreed en Hoop → Georgetown → Ogle → Anna Regina → Diamond → Soesdyke → Charity → Mahaica → Timehri → Rosignol → Linden → New Amsterdam → Ituni

The fringe is ordered by increasing g(n).

| Expanded node | g (km) | Fringe after expansion |
|---|---|---|
| Bartica | 0.0 | Parika (235.2), Mahdia (265.8) |
| Parika | 235.2 | Mahdia (265.8), Vreed en Hoop (266.1), Anna Regina (293.3) |
| Mahdia | 265.8 | Vreed en Hoop (266.1), Anna Regina (293.3), Linden (461.3) |
| Vreed en Hoop | 266.1 | Georgetown (281.6), Anna Regina (293.3), Linden (461.3) |
| Georgetown | 281.6 | Ogle (288.6), Anna Regina (293.3), Diamond (294.6), Timehri (325.4), Linden (461.3) |
| Ogle | 288.6 | Anna Regina (293.3), Diamond (294.6), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| Anna Regina | 293.3 | Diamond (294.6), Charity (318.5), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| Diamond | 294.6 | Soesdyke (315.7), Charity (318.5), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| Soesdyke | 315.7 | Charity (318.5), Mahaica (321.6), Timehri (324.2), Linden (391.0) |
| Charity | 318.5 | Mahaica (321.6), Timehri (324.2), Linden (391.0) |
| Mahaica | 321.6 | Timehri (324.2), Rosignol (387.2), Linden (391.0) |
| Timehri | 324.2 | Rosignol (387.2), Linden (391.0) |
| Rosignol | 387.2 | Linden (391.0), New Amsterdam (399.7) |
| Linden | 391.0 | New Amsterdam (399.7), Ituni (456.8), Kwakwani (498.2), Kurupukari (617.8) |
| New Amsterdam | 399.7 | Ituni (456.8), Corriverton (473.9), Kwakwani (498.2), Kurupukari (617.8) |
| Ituni | 456.8 | Goal reached |

**A\*** (expansion order, fringe with g, h, f at each step):
<br><br>
**Expansion order:**

Bartica → Mahdia → Parika → Vreed en Hoop → Georgetown → Diamond → Ogle → Soesdyke → Timehri → Linden → Mahaica → Ituni

Each fringe entry is represented as:

Town(g, h, f)

The fringe is ordered by increasing f.

| Expanded node | Fringe after expansion |
|---|---|
| Bartica | Mahdia (265.8, 102.6, 368.4); Parika (235.2, 148.7, 383.9) |
| Mahdia | Parika (235.2, 148.7, 383.9); Linden (461.3, 53.5, 514.8) |
| Parika | Vreed en Hoop (266.1, 142.2, 408.3); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| Vreed en Hoop | Georgetown (281.6, 141.8, 423.4); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| Georgetown | Diamond (294.6, 131.6, 426.2); Ogle (288.6, 138.3, 426.9); Timehri (325.4, 108.8, 434.2); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| Diamond | Ogle (288.6, 138.3, 426.9); Soesdyke (315.7, 112.5, 428.2); Timehri (325.4, 108.8, 434.2); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| Ogle | Soesdyke (315.7, 112.5, 428.2); Timehri (325.4, 108.8, 434.2); Mahaica (321.6, 133.1, 454.7); Anna Regina (293.3, 193.9, 487.2); Linden (461.3, 53.5, 514.8) |
| Soesdyke | Timehri (324.2, 108.8, 433.0); Linden (391.0, 53.5, 444.5); Mahaica (321.6, 133.1, 454.7); Anna Regina (293.3, 193.9, 487.2) |
| Timehri | Linden (391.0, 53.5, 444.5); Mahaica (321.6, 133.1, 454.7); Anna Regina (293.3, 193.9, 487.2) |
| Linden | Mahaica (321.6, 133.1, 454.7); Ituni (456.8, 0.0, 456.8); Anna Regina (293.3, 193.9, 487.2); Kwakwani (498.2, 36.7, 534.9); Kurupukari (617.8, 106.7, 724.5) |
| Mahaica | Ituni (456.8, 0.0, 456.8); Anna Regina (293.3, 193.9, 487.2); Rosignol (387.2, 114.6, 501.8); Kwakwani (498.2, 36.7, 534.9); Kurupukari (617.8, 106.7, 724.5) |
| Ituni | Goal reached |


| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---|---|
| BFS | Bartica → Mahdia → Linden → Ituni | 527.1 | No |
| UCS | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |
| A* | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |

Why A* expanded fewer (or not fewer) nodes than UCS:<br>
UCS only uses the accumulated path cost g(n) to decide which node to expand while A<sup>*</sup> uses both the cost and estimated remaining distance to the goal.
---

## Part C: Route Planning in Guyana

### Autograder output

Paste the final lines of `python autograder.py --no-graphics`:

Provisional grades
==================
Question q1: 3/3<br>
Question q2: 3/3<br>
Question q3: 3/3<br>
Question q4: 3/3<br>
Question q5: 3/3<br>
Question q6: 3/3<br>
Question q7: 3/4<br>
Question q8: 3/3<br>
Question q9: 4/4<br>
Question q10: 4/4
------------------
Total: 32/33


### Heuristic for the "hours" cost mode

Explain the speed you divide by and why it guarantees admissibility:

### C3.1 Results table

| Start → Goal | Mode | Algorithm | Cost | Expanded | ms | Route |
|---|---|---|---|---|---|---|
| Georgetown → Lethem | km | BFS | 555.6 | 20 | 0.024 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | DFS | 573.8 | 20 | 0.023 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | UCS | **555.6** | 20 | 0.110 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | Greedy | 573.8 | 6 | 0.019 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | A* | **555.6** | 16 | 0.120 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | BFS | 13.05 | 20 | 0.015 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | DFS | 13.48 | 20 | 0.015 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | UCS | **13.05** | 20 | 0.080 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | Greedy | 13.48 | 6 | 0.019 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | A* | **13.05** | 20 | 0.131 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Charity → Corriverton | km | BFS | 322.0 | 20 | 0.015 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | DFS | 1076.5 | 15 | 0.011 | Charity → Anna Regina → Parika → Bartica → Mahdia → Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | UCS | **322.0** | 15 | 0.085 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | Greedy | 403.4 | 10 | 0.022 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | A* | **322.0** | 12 | 0.090 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | BFS | 9.52 | 20 | 0.016 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | DFS | 26.57 | 15 | 0.011 | Charity → Anna Regina → Parika → Bartica → Mahdia → Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | UCS | **9.52** | 13 | 0.075 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | Greedy | 10.93 | 10 | 0.023 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | A* | **9.52** | 12 | 0.094 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Bartica → Kwakwani | km | BFS | 568.5 | 9 | 0.008 | Bartica → Mahdia → Linden → Kwakwani |
| Bartica → Kwakwani | km | DFS | 516.4 | 15 | 0.012 | Bartica → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Linden → Kwakwani |
| Bartica → Kwakwani | km | UCS | **498.2** | 17 | 0.085 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kwakwani |
| Bartica → Kwakwani | km | Greedy | 568.5 | 3 | 0.009 | Bartica → Mahdia → Linden → Kwakwani |
| Bartica → Kwakwani | km | A* | **498.2** | 12 | 0.100 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kwakwani |
| Corriverton → Bartica | hours | BFS | 16.62 | 17 | 0.014 | Corriverton → New Amsterdam → Rosignol → Mahaica → Soesdyke → Linden → Mahdia → Bartica |
| Corriverton → Bartica | hours | DFS | 16.62 | 9 | 0.008 | Corriverton → New Amsterdam → Rosignol → Mahaica → Soesdyke → Linden → Mahdia → Bartica |
| Corriverton → Bartica | hours | UCS | **8.63** | 14 | 0.074 | Corriverton → New Amsterdam → Rosignol → Mahaica → Ogle → Georgetown → Vreed en Hoop → Parika → Bartica |
| Corriverton → Bartica | hours | Greedy | 10.04 | 11 | 0.028 | Corriverton → New Amsterdam → Rosignol → Mahaica → Soesdyke → Timehri → Georgetown → Vreed en Hoop → Parika → Bartica |
| Corriverton → Bartica | hours | A* | **8.63** | 13 | 0.107 | Corriverton → New Amsterdam → Rosignol → Mahaica → Ogle → Georgetown → Vreed en Hoop → Parika → Bartica |
| Mahaica → Linden | km | BFS | 144.4 | 8 | 0.007 | Mahaica → Soesdyke → Linden |
| Mahaica → Linden | km | DFS | 144.4 | 2 | 0.003 | Mahaica → Soesdyke → Linden |
| Mahaica → Linden | km | UCS | **143.9** | 10 | 0.042 | Mahaica → Ogle → Diamond → Soesdyke → Linden |
| Mahaica → Linden | km | Greedy | 144.4 | 2 | 0.008 | Mahaica → Soesdyke → Linden |
| Mahaica → Linden | km | A* | **143.9** | 6 | 0.043 | Mahaica → Ogle → Diamond → Soesdyke → Linden |
| Mahaica → Linden | hours | BFS | 2.25 | 8 | 0.007 | Mahaica → Soesdyke → Linden |
| Mahaica → Linden | hours | DFS | 2.25 | 2 | 0.003 | Mahaica → Soesdyke → Linden |
| Mahaica → Linden | hours | UCS | **2.25** | 10 | 0.040 | Mahaica → Soesdyke → Linden |
| Mahaica → Linden | hours | Greedy | 2.25 | 2 | 0.008 | Mahaica → Soesdyke → Linden |
| Mahaica → Linden | hours | A* | **2.25** | 6 | 0.043 | Mahaica → Soesdyke → Linden |

### C3.2 Analysis
UCS and A<sup>*</sup> both successfully find the minimum cost path. BFS can only do this if it so happens that the path containing the least number of roads is also of minimum cost. Unfortunately, DFS can only find the correct solution by chance. In the worst case it found a solution of 1076.5km for Charity to Corriverton, which could have been solved optimally in 322.0km.

Greedy performed badly with 175/420 and 93/420 errors in km and hour modes respectively. As Guyana’s roads tend to follow the coast and rivers, the algorithm heads for the town that is most directly (in a straight line) towards the destination. It is therefore bound to be led astray.

A in general explored 32% fewer nodes in km mode and 18% fewer in hours mode. However, the hours heuristic is less effective as it uses a value of 71.7km/h for the conversion factor; this is the highest speed of any one road (Soesdyke-Linden). Most roads are slower still and the average speed for Parika-Anna Regina is about 11.6km/h. On such a small graph, A would in fact be marginally quicker in milliseconds. Therefore, it cannot be concluded that one node expansion figure is superior to the other.


### C3.3 Formulation critique

Optimal search

Both UCS and A found the optimal solution in all 840 (of 420 pairs) searches. Only if the least number of roads is also the lowest cost will a solution be found using BFS. DFS can only find optimal solutions by chance – in one case it gave a sub-optimal result of 1076.5 km for the Charity to Corriverton path, compared with the optimal 322.0 km.

Greedy

For 175/420 (km) and 93/420 (hours) town-pairs, this search was not optimal. It works by moving to the town nearest to the target in a straight line without taking into account how far it has already travelled. As Guyana’s roads mostly run along the coast and rivers, this leads to erroneous decisions. For instance, the search goes from Georgetown to Timehri en route to Lethem adding an extra 18.2km. Despite this, it still searches the smallest number of nodes. Moreover, the same path is selected in both km and hours searches as the hours function is simply the km function with a constant factor applied.

A<sup>*</sup> vs. UCS

A always searched equal or fewer nodes to UCS. Overall, it reduced the number of nodes by 32% (km) and 18% (hours). However, the hours function is less effective as it divides by 71.7km/h – the highest speed of any individual road (Soesdyke-Linden). Most roads are slower and the average speed of the Parika-Anna Regina ferry is a modest 11.6km/h. Given the small size of the graph,

slightly more milliseconds are used by A so again node-searching is the more accurate performance indicator.

Km vs. hours

Optimal paths differ for 42/210 town-pairs. Alterations always occur along the highways around Georgetown. For example, the direct Mahaica-Soesdyke highway is 0.5km longer but quicker than the alternative, indirect, Ogle-Diamond route. Furthermore, the number of ferries in optimal paths remains unchanged. This is as each ferry is either essential (for reaching the Essequibo coast or Lethem) or is the sole rival to another ferry (for reaching Bartica or Kwakwani). Although ferries affect the cost, they have no impact on the selection of path. For instance, on the Charity-Corriverton path, although the ferry accounts for 18% of the distance, it represents 53% of the time.


---

## Part D: Search vs. LLMs

### D1. Transcripts

For each instance: model and version, exact prompt, full response.

#### Instance 1
Below is a road network for Guyana. Each ROAD line is: town A | town B | distance in km | travel time in hours | ferry (yes/no). Roads are two-way. You may ONLY use the roads listed; do not assume any other roads exist.

"this is reused for instances 2 and 3"<br>
TOWN Georgetown | 6.80326 | -58.14554
TOWN Ogle | 6.76785 | -58.11525
TOWN Diamond | 6.71445 | -58.18955
TOWN Mahaica | 6.68249 | -57.92302
TOWN Rosignol | 6.27458 | -57.53879
TOWN New Amsterdam | 6.24264 | -57.51684
TOWN Corriverton | 5.89474 | -57.13834
TOWN Soesdyke | 6.54359 | -58.23566
TOWN Timehri | 6.51086 | -58.24774
TOWN Linden | 6.01000 | -58.31249
TOWN Vreed en Hoop | 6.80916 | -58.18483
TOWN Parika | 6.85942 | -58.42336
TOWN Anna Regina | 7.26221 | -58.48221
TOWN Charity | 7.39600 | -58.59742
TOWN Ituni | 5.53246 | -58.25725
TOWN Kwakwani | 5.26694 | -58.06074
TOWN Kurupukari | 4.66483 | -58.66840
TOWN Annai | 3.95177 | -59.12867
TOWN Lethem | 3.37500 | -59.79587
TOWN Mahdia | 5.28206 | -59.14953
TOWN Bartica | 6.40533 | -58.62143

ROAD Georgetown | Ogle | 7.0 | 0.21 | no
ROAD Ogle | Mahaica | 33.0 | 0.68 | no
ROAD Mahaica | Rosignol | 65.6 | 1.05 | no
ROAD Rosignol | New Amsterdam | 12.5 | 0.24 | no
ROAD New Amsterdam | Corriverton | 74.2 | 1.18 | no
ROAD Georgetown | Diamond | 13.0 | 0.28 | no
ROAD Diamond | Soesdyke | 21.1 | 0.39 | no
ROAD Soesdyke | Timehri | 8.5 | 0.23 | no
ROAD Soesdyke | Linden | 75.3 | 1.05 | no
ROAD Georgetown | Vreed en Hoop | 15.5 | 0.26 | no
ROAD Vreed en Hoop | Parika | 30.9 | 0.48 | no
ROAD Parika | Anna Regina | 58.1 | 5.01 | yes
ROAD Anna Regina | Charity | 25.2 | 0.41 | no
ROAD Linden | Ituni | 65.8 | 1.67 | no
ROAD Ituni | Kwakwani | 41.6 | 1.17 | yes
ROAD Linden | Kurupukari | 226.8 | 5.66 | no
ROAD Kurupukari | Annai | 102.5 | 2.71 | yes
ROAD Annai | Lethem | 116.9 | 2.96 | no
ROAD Linden | Mahdia | 195.5 | 5.00 | yes
ROAD Mahdia | Bartica | 265.8 | 6.90 | yes
ROAD Parika | Bartica | 235.2 | 4.53 | yes
ROAD Ogle | Diamond | 14.5 | 0.36 | no
ROAD Georgetown | Timehri | 43.8 | 0.87 | no
ROAD Linden | Kwakwani | 107.2 | 2.83 | yes
ROAD Mahaica | Soesdyke | 69.1 | 1.20 | no

Question:  What is the Fastest route (in km) from Charity to Corriverton? Give the names of the towns in order connected by arrows (->) and state the total travel time in hours. Do not write or produce any code.


<h3>Claude (Opus 5.5):</h3>

The fastest route takes 9.52 hours:

Charity -> Anna Regina -> Parika -> Vreed en Hoop -> Georgetown -> Ogle -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton

Leg	Hours	Running total
Charity → Anna Regina	0.41	0.41
Anna Regina → Parika (ferry)	5.01	5.42
Parika → Vreed en Hoop	0.48	5.90
Vreed en Hoop → Georgetown	0.26	6.16
Georgetown → Ogle	0.21	6.37
Ogle → Mahaica	0.68	7.05
Mahaica → Rosignol	1.05	8.10
Rosignol → New Amsterdam	0.24	8.34
New Amsterdam → Corriverton	1.18	9.52


The route uses one ferry, between Anna Regina and Parika.

<h3>Gemini 4:</h3>

Route:
Charity -> Anna Regina -> Parika -> Vreed en Hoop -> Georgetown -> Ogle -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton

Total Travel Time:
9.52 hours

Segment Breakdown:

Charity to Anna Regina: 0.41 hours (25.2 km, ferry: no)

Anna Regina to Parika: 5.01 hours (58.1 km, ferry: yes)

Parika to Vreed en Hoop: 0.48 hours (30.9 km, ferry: no)

Vreed en Hoop to Georgetown: 0.26 hours (15.5 km, ferry: no)

Georgetown to Ogle: 0.21 hours (7.0 km, ferry: no)

Ogle to Mahaica: 0.68 hours (33.0 km, ferry: no)

Mahaica to Rosignol: 1.05 hours (65.6 km, ferry: no)

Rosignol to New Amsterdam: 0.24 hours (12.5 km, ferry: no)

New Amsterdam to Corriverton: 1.18 hours (74.2 km, ferry: no)



<h3>Chat GPT  (GPT-6)</h3>
Fastest route:

Charity -> Anna Regina -> Parika -> Vreed en Hoop -> Georgetown -> Ogle -> Mahaica -> Rosignol -> New Amsterdam -> Corriverton

Total travel time: 9.52 hours (including ferry travel).

#### Instance 2

Question:  What is the shortest route (in km) from Bartica to Kwakwani? Give the names of the towns in order connected by arrows (->) and state the total distance in km. Do not write or produce any code.


<h3>Claude (Opus 5.5):</h3>

The shortest route is 498.2 km:

Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Kwakwani

Leg	km	Running total
Bartica → Parika (ferry)	235.2	235.2
Parika → Vreed en Hoop	30.9	266.1
Vreed en Hoop → Georgetown	15.5	281.6
Georgetown → Diamond	13.0	294.6
Diamond → Soesdyke	21.1	315.7
Soesdyke → Linden	75.3	391.0
Linden → Kwakwani (ferry)	107.2	498.2

Why this route wins:

Bartica to Linden: Going east through Parika and the coast reaches Linden at 391.0 km. Going south through Mahdia reaches Linden at 461.3 km.
Georgetown to Soesdyke: Going through Diamond takes 34.1 km. Going through Timehri takes 52.3 km.
Linden to Kwakwani: The direct road is 107.2 km. Going through Ituni is 107.4 km, so that route totals 498.4 km. The direct road wins by only 0.2 km.

This route uses two ferries, Bartica → Parika and Linden → Kwakwani.


<h3>Gemini 4</h3>

Route:
Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Kwakwani

Total Distance:
498.2 km

Segment Breakdown:

Bartica to Parika: 235.2 km

Parika to Vreed en Hoop: 30.9 km

Vreed en Hoop to Georgetown: 15.5 km

Georgetown to Diamond: 13.0 km

Diamond to Soesdyke: 21.1 km

Soesdyke to Linden: 75.3 km

Linden to Kwakwani: 107.2 km

<h3>Chat GPT  (GPT-6)</h3>

Shortest route:

Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Kwakwani

Total distance: 498.2 km



#### Instance 3

Question: What is the shortest route (in km) from Mahaica to Linden? Give the names of the towns in order connected by arrows (->) and state the total distance in km. Do not write or produce any code.


<h3>Claude (Opus 5.5):</h3>
The shortest route is 143.9 km:

Mahaica -> Ogle -> Diamond -> Soesdyke -> Linden

Leg	km	Running total
Mahaica → Ogle	33.0	33.0
Ogle → Diamond	14.5	47.5
Diamond → Soesdyke	21.1	68.6
Soesdyke → Linden	75.3	143.9

Why this route wins:

Mahaica to Soesdyke: There's a direct road of 69.1 km, but going through Ogle and Diamond is 68.6 km, so the longer-looking route is 0.5 km shorter. Going through Ogle, Georgetown and Diamond is 74.1 km.
Soesdyke to Linden: Every route from the coast enters Linden on the Soesdyke road. The only other roads into Linden come from Ituni, Kwakwani, Kurupukari and Mahdia, which are all much farther away.

The obvious answer, the direct road Mahaica → Soesdyke → Linden, comes to 144.4 km, so this is another case where the totals are very close. There are no ferries on this route.


<h3>Gemini 4</h3>

Route:
Mahaica -> Ogle -> Diamond -> Soesdyke -> Linden

Total Distance:
143.9 km

Segment Breakdown:

Mahaica to Ogle: 33.0 km

Ogle to Diamond: 14.5 km

Diamond to Soesdyke: 21.1 km

Soesdyke to Linden: 75.3 km

(Note: This is 0.5 km shorter than the direct Mahaica -> Soesdyke -> Linden route, which totals 144.4 km.)

<h3>Chat GPT  (GPT-6)</h3>

Route:
Mahaica -> Ogle -> Diamond -> Soesdyke -> Linden

Total Distance:
143.9 km

Segment Breakdown:

Mahaica to Ogle: 33.0 km

Ogle to Diamond: 14.5 km

Diamond to Soesdyke: 21.1 km

Soesdyke to Linden: 75.3 km

(Note: This is 0.5 km shorter than the direct Mahaica -> Soesdyke -> Linden route, which totals 144.4 km.)



#### Instance 4 (8-puzzle)

Solve this 8-puzzle in the fewest move possible

START
-------------
| 3 | 1 | 2 |
-------------
|   | 6 | 5 |
-------------
| 7 | 4 | 8 |
-------------

GOAL
-------------
|   | 1 | 2 |
-------------
| 3 | 4 | 5 |
-------------
| 6 | 7 | 8 |
-------------

Give your answer as a comma-separated list of blank moves, like "left, up, right", and return how many moves it is. Do not write or run code.

<h3>Opus 5.5</h3>

Claude solved it correctly. This is your Instance 4 (8-puzzle), not Instance 3, since Instance 3 was the Mahaica → Linden route.

The checker confirms all 5 moves are legal and the board ends at the goal. BFS's optimal solution is also 5 moves, the exact same sequence: right, down, left, up, up.

I also checked its reasoning by hand:

Every board in its table is correct.
Its "5 is the fewest" argument holds. The distances it gives are right: 3, 4 and 7 are each one square from their goal, and 6 is two squares away, so 5 in total. Each move slides one tile one square, so no solution can take fewer than 5 moves. That's the Manhattan-distance heuristic, which is admissible. So Claude didn't just claim the answer was optimal, it proved it.


<h3>Gemini 4</h3>

Moves:
right, down, left, up, up

Total Moves:
5

Step-by-Step Verification:

START:3 1 2_ 6 57 4 8

right (6 moves left):3 1 26 _ 57 4 8

down (4 moves up):3 1 26 4 57 _ 8

left (7 moves right):3 1 26 4 5_ 7 8

up (6 moves down):3 1 2_ 4 56 7 8

up (3 moves down — GOAL):_ 1 23 4 56 7 8


<h3>Chat GPT  (GPT-6)</h3>

Blank moves: up, down, right, down, left, up, up

Total moves: 7 

#### Instance 5 (8-puzzle)

Solve this 8-puzzle in the fewest move possible

START
-------------
| 3 |   | 2 |
-------------
| 4 | 1 | 5 |
-------------
| 6 | 7 | 8 |
-------------

GOAL
-------------
|   | 1 | 2 |
-------------
| 3 | 4 | 5 |
-------------
| 6 | 7 | 8 |
-------------

Give your answer as a comma-separated list of blank moves, like "left, up, right", and return how many moves it is. Do not write or run code.


<h3>Opus 5.5</h3>

down, left, up solves it in 3 moves.

Move	Board after the move
start	3 _ 2 / 4 1 5 / 6 7 8
down	3 1 2 / 4 _ 5 / 6 7 8
left	3 1 2 / _ 4 5 / 6 7 8
up	_ 1 2 / 3 4 5 / 6 7 8

Three is the fewest possible. Tiles 1, 3 and 4 are each one square from their goal, so the puzzle can't be solved in fewer than 3 moves. The blank moves around the top-left 2×2 square, and each move puts one of those tiles in place.

<h3>Gemini 4</h3>

Moves:
down, left, up

Total Moves:
3

Step-by-Step Verification:

START:3 _ 24 1 56 7 8

down (1 moves up):3 1 24 _ 56 7 8

left (4 moves right):3 1 2_ 4 56 7 8

up (3 moves down — GOAL):_ 1 23 4 56 7 8



<h3>Chat GPT </h3>

Blank moves: left, down, right, up, left, down, right, up, left

Total moves: 9

### D2. Evaluation

| Instance | LLM answer valid? | LLM cost | Optimal cost (A*/BFS) | Hallucinations? |
|---|---|---|---|---|
| 1. Charity → Corriverton (hours), Claude | Yes | 9.52 h | 9.52 h | None |
| 1. Charity → Corriverton (hours), Gemini | Yes | 9.52 h | 9.52 h | None |
| 1. Charity → Corriverton (hours), ChatGPT | Yes | 9.52 h | 9.52 h | None |
| 2. Bartica → Kwakwani (km), Claude | Yes | 498.2 km | 498.2 km | None|
| 2. Bartica → Kwakwani (km), Gemini | Yes | 498.2 km | 498.2 km | None |
| 2. Bartica → Kwakwani (km), ChatGPT | Yes | 498.2 km | 498.2 km | None |
| 3. Mahaica → Linden (km), Claude | Yes | 143.9 km | 143.9 km | None  |
| 3. Mahaica → Linden (km), Gemini | Yes | 143.9 km | 143.9 km | None |
| 3. Mahaica → Linden (km), ChatGPT | Yes | 143.9 km | 143.9 km | None |
| 4. 8-puzzle (3 1 2 / _ 6 5 / 7 4 8), Claude | Yes | 5 moves | 5 moves | None |
| 4. 8-puzzle (3 1 2 / _ 6 5 / 7 4 8), Gemini | Yes | 5 moves | 5 moves | None |
| 4. 8-puzzle (3 1 2 / _ 6 5 / 7 4 8), ChatGPT | Yes (legal, reaches goal) | 7 moves | 5 moves | Falsely claimed the answer it gave was optimal, gave an unnecessary and repetitive action ("move up then down") |
| 5. 8-puzzle (3 _ 2 / 4 1 5 / 6 7 8), Claude | Yes | 3 moves | 3 moves | None |
| 5. 8-puzzle (3 _ 2 / 4 1 5 / 6 7 8), Gemini | Yes | 3 moves | 3 moves | None |
| 5. 8-puzzle (3 _ 2 / 4 1 5 / 6 7 8), ChatGPT | Yes (legal, reaches goal) | 9 moves | 3 moves | Nothing falsely claimed, however, the cost is three times that of the optimal cost |
### D3. Reflection (200–300 words)


Although the A algorithm cannot guarantee the solution will ‘sound’ optimal, it can guarantee its construction. An A<sup>*</sup> search will always find a solution for problems with non-negative weights and a consistent heuristic. Furthermore, each stage of the algorithm produces a valid road/operation and this solution can be shown to be optimal.
Clearly during my investigation I could see that LLMs are similarly unable to make such a guarantee. All models were able to identify an optimal solution to all road-based problems. Including a seemingly obvious, although 0.5km longer, road from Mahaica to Linden. This is also the pitfall that BFS, DFS and Greedy all fall into.
It was the 8-puzzles which highlighted this issue. ChatGPT provided an invalidly optimal solution both times (requiring 7 operations rather than 5, beginning with an unnecessary ‘up’, ‘down’ and 9 rather than 3) . It even labelled the 7 operation version as optimal. Despite this, graph searches are unlikely to produce a solution that returns to a state.
Nevertheless I would still favour using an LLM when there are vaguely defined goals and/or absent information, or if I need to relay the solution to somebody.

For a possible combination, I would allow an LLM to define the states, operations, costs and restrictions. It would then validate these against the information before passing the problem to A for solving. The LLM could then analyse and describe the solution. In this method we benefit from both the flexibility of LLMs and the guarantee of graph searches.


---

## Generative AI Log

List every use of generative AI for this homework, excluding the Part D experiments above.



| Tool | What I asked | How I used the answer |
|---|---|---|
| Claude | Give me Pseudocode for {search algortihm} | Implementing the serch algorithms in Part A Q1 to Q8|
| Claude Code | My implementation for Q9 doesn't seem to pass any test case, can you identify the problem?  |  Pointed me to a flaw in my greedy function that i fixed promptl |
| Claude | Format {text} to according to {example}, ensure to resolve any possible spealing or gramatical inconsistencies  |  This prompt was heaviliy used in parts b and c to <br/> have special charcters and line breaks repreented without repition.<br/> I was experiencing much difficulty in editing this document to seem more pleasing to the eye.<br/>This also goes for populating every table with large amounts of data|
| Claude Code  | Explain why strightLineHeuristic is dmissble for the hours mode  |  Used its proof as a basis for my written justification. It also recommended an aoptional hardening of maxSpeedKm |
| Learn Harness  | Teach me the concepts of B2 AND B3  |  This gave a more in depth undertanding of state spaces and heuristics by specifically trgeting my edge cases as it relates to these two, giving me the ability to answer them confidently, not giving me the answers<br/>without giving me the answers. It's not necessarily GenAi however it did contribute alot to my understanding |
