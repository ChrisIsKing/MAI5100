# HW0 Written Answers

**Name:Mowavia Williams**
**Student ID:1044810**

---

## Part B: Written Problems

### B1. State spaces and uninformed search

1. ```

                                 1
                            /        \
                           2          3
                         /   \      /   \
                        4     5    6     7
                       / \   / \  / \   / \
                      8  9 10 11 12 13 14 15 
    ```

2.  BFS visiting order
    1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 11

    DLS visiting order 
    1 -> 2 -> 4 -> 8 -> 9 -> 5 -> 10 -> 11

    IDS Iterations 

    Depth Limit     Visiting Order 
    0                   1
    1                   1 -> 2 -> 3
    2                   1 -> 2 -> 4 -> 5 -> 3 -> 6 -> 7
    3                   1 -> 2 -> 4 -> 8 -> 9 -> 5 -> 10 -> 11
 

3. Bidirectional search would work well because it is more efficient since we know what is the goal we are working from. The backward search has a branching factor of 1, while the forward search has a branching factor of 2. The backward search follows a single path towards node 1 rather than checking all the child nodes.

4. Algorithm 
    
    1. Start with the goal number g.
    2. While g>1, check whether the number is even or odd.
    3. If it is even, record Left. If it is odd, record Right.
    4. Find the parent using integer division: g = g // 2.
    5. Repeat until reaching node 1. 
    6. Reverse the recorded actions to obtain the solution from node 1 to goal. 

        if the goal is already 1, no actions are required. 

        A good problem formulation allows us to find the solution directly without searching all nodes. This is faster and more efficient because it saves time by avoiding the need to check every node and its children.

### B2. Problem formulation and heuristics

1. 
    $S=n^2(n^2-1)(n^2-2)....(n^2-n+1)$
   
    Each vehicle must occupy a different square. Therefore, the number of available squares decreases by one for each additional vehicle, and we multiply the choices to calculate the total number of arrangements. 

2.  

    b ≤ $(9^n)$

    Since n vehicle has 5 basicmoves up, down, right, left and stay. It gives $(5^n)$ combinations. Hopping gives 4 more possible moves. Hence b ≤ $(9^n)$. This is the maximum estimate because some moves are not allowed due to grid boundaries, other vehicles and hopping rules. 

    
    

    
3.  

    $h_i = |x-(n-i+1)| + |y-n|$

    This heuristic is admissiable since no other vehicle is present and hopping is not possible. The vehicle must travel this route to get to the goal. 

4. 
    (a) and (b) are not admissible since (a) can overestimate when multiple vehicle move simultaneously. For (b) hopping can reduce the number of steps required. (c) on the other hand is admissible since every hop requires another vehicle to remain stationary. Therefore, the minimum Manthattan distance cannot exceed the actual number of steps required. 

### B3. Proofs about heuristics

1.  
    Consistency implies admissibility 

    Consistency rule states:

        $h(n)≤c(n,n')+h(n')$

    Applying this rule repeatedly along the shortest path:

        h(n)≤h*(n)+h(goal)

    Since h(goal) =0:
                    h(n)≤h*(n)

    By starting at the goal where the estimate is 0 and working backwards along the shortest path, applying the consistency rule at each step leaves no room for overstimation, making the heuristic admissible.

2. 
    Maximum Heuristic - Admissible 

    Since both heuristics are admissible 

            h₁(n)≤h*(n)
            h₂(n)≤h*(n)

    Therefore 
            max(h₁(n),h₂(n))≤h*(n)

    This combined maximum heuristic does not caused overestimation making the heuristics admissible.  

    Sum of heuristics - Not always admissible 

    Counter Example 

                h*(n)=10
            h₁(n)=8, h₂(n)=9
            h₁(n)+h₂(n)=17>10

    In this example, the combined estimate excceeds the actual shortest path  cost, making the heuristic inadmissible. 
            
3.  
    Proof 

    Since the heuristic is admissible, for a node n on the optimal path:

            g(n)+h(n)≤C*

    Since w > 1 and the travelled cost is non-negative:

            f(n)=g(n)+wh(n)
           ≤w(g(n)+h(n))≤wC*

    When a goal G is sellected, its heuristic is zero:

            h(G)=0

    Therefore, its actual solution cost is:

            f(G)=g(G)=C

    Weighted A* selects the node with the lowest f value. In tree search, a node on the optimal path remains in the fringe when the goal is selected. 

    Therefore: 

           C=f(G)≤f(n)≤wC*

    Hence proved:

            C≤wC*

This proof assumes non-negative path costs and that the goal is tested when selected from the fringe. 

Why someone might accept a suboptimal solution

One would accept a slightly longer route to potentially save time, use fewer computational resources and reduce the number of nodes explored. 



### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:

| Town | h (km) |
|---|---:|
| Anna Regina | 193.9 |
| Annai | 200.5 |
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
| Mahdia | 102.6 |
| Mahaica | 133.1 |
| New Amsterdam | 113.8 |
| Ogle | 138.3 |
| Parika | 148.7 |
| Rosignol | 114.6 |
| Soesdyke | 112.5 |
| Timehri | 108.8 |
| Vreed en Hoop | 142.2 |

**BFS** (expansion order, fringe at each step):

| Step | Node expanded | Fringe (g in km) |
|---|---|---|
| 0 | None | Bartica (0) |
| 1 | Bartica | Mahdia (265.8), Parika (235.2) |
| 2 | Mahdia | Parika (235.2), Linden (461.3) |
| 3 | Parika | Linden (461.3), Anna Regina (293.3), Vreed en Hoop (266.1) |
| 4 | Linden | Anna Regina (293.3), Vreed en Hoop (266.1), Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6) |
| 5 | Anna Regina | Vreed en Hoop (266.1), Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6), Charity (318.5) |
| 6 | Vreed en Hoop | Ituni (527.1), Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6), Charity (318.5), Georgetown (281.6) |
| 7 | Ituni (Goal) | Kurupukari (688.1), Kwakwani (568.5), Soesdyke (536.6), Charity (318.5), Georgetown (281.6) |

**UCS** (expansion order, fringe and g at each step):

| Step | Node expanded | Fringe (g in km) |
|---|---|---|
| 0 | None | Bartica (0) |
| 1 | Bartica | Parika (235.2), Mahdia (265.8) |
| 2 | Parika | Mahdia (265.8), Vreed en Hoop (266.1), Anna Regina (293.3) |
| 3 | Mahdia | Vreed en Hoop (266.1), Anna Regina (293.3), Linden (461.3) |
| 4 | Vreed en Hoop | Georgetown (281.6), Anna Regina (293.3), Linden (461.3) |
| 5 | Georgetown | Ogle (288.6), Anna Regina (293.3), Diamond (294.6), Timehri (325.4), Linden (461.3) |
| 6 | Ogle | Anna Regina (293.3), Diamond (294.6), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| 7 | Anna Regina | Diamond (294.6), Charity (318.5), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| 8 | Diamond | Soesdyke (315.7), Charity (318.5), Mahaica (321.6), Timehri (325.4), Linden (461.3) |
| 9 | Soesdyke | Charity (318.5), Mahaica (321.6), Timehri (324.2), Linden (391.0) |
| 10 | Charity | Mahaica (321.6), Timehri (324.2), Linden (391.0) |
| 11 | Mahaica | Timehri (324.2), Rosignol (387.2), Linden (391.0) |
| 12 | Timehri | Rosignol (387.2), Linden (391.0) |
| 13 | Rosignol | Linden (391.0), New Amsterdam (399.7) |
| 14 | Linden | New Amsterdam (399.7), Ituni (456.8), Kwakwani (498.2), Kurupukari (617.8) |
| 15 | New Amsterdam | Ituni (456.8), Corriverton (473.9), Kwakwani (498.2), Kurupukari (617.8) |
| 16 | Ituni (Goal) | Corriverton (473.9), Kwakwani (498.2), Kurupukari (617.8) |


**A\*** (expansion order, fringe with g, h, f at each step):

| Step | Node expanded | Fringe (g, h, f) |
|---|---|---|
| 0 | None | Bartica (0, 105.1, 105.1) |
| 1 | Bartica | Mahdia (265.8, 102.6, 368.4), Parika (235.2, 148.7, 383.9) |
| 2 | Mahdia | Parika (235.2, 148.7, 383.9), Linden (461.3, 53.5, 514.8) |
| 3 | Parika | Vreed en Hoop (266.1, 142.2, 408.3), Anna Regina (293.3, 193.9, 487.2), Linden (461.3, 53.5, 514.8) |
| 4 | Vreed en Hoop | Georgetown (281.6, 141.8, 423.4), Anna Regina (293.3, 193.9, 487.2), Linden (461.3, 53.5, 514.8) |
| 5 | Georgetown | Diamond (294.6, 131.6, 426.2), Ogle (288.6, 138.3, 426.9), Timehri (325.4, 108.8, 434.2), Anna Regina (293.3, 193.9, 487.2), Linden (461.3, 53.5, 514.8) |
| 6 | Diamond | Ogle (288.6, 138.3, 426.9), Soesdyke (315.7, 112.5, 428.2), Timehri (325.4, 108.8, 434.2), Anna Regina (293.3, 193.9, 487.2), Linden (461.3, 53.5, 514.8) |
| 7 | Ogle | Soesdyke (315.7, 112.5, 428.2), Timehri (325.4, 108.8, 434.2), Mahaica (321.6, 133.1, 454.7), Anna Regina (293.3, 193.9, 487.2), Linden (461.3, 53.5, 514.8) |
| 8 | Soesdyke | Timehri (324.2, 108.8, 433.0), Linden (391.0, 53.5, 444.5), Mahaica (321.6, 133.1, 454.7), Anna Regina (293.3, 193.9, 487.2) |
| 9 | Timehri | Linden (391.0, 53.5, 444.5), Mahaica (321.6, 133.1, 454.7), Anna Regina (293.3, 193.9, 487.2) |
| 10 | Linden | Mahaica (321.6, 133.1, 454.7), Ituni (456.8, 0, 456.8), Anna Regina (293.3, 193.9, 487.2), Kwakwani (498.2, 36.7, 534.9), Kurupukari (617.8, 106.7, 724.5) |
| 11 | Mahaica | Ituni (456.8, 0, 456.8), Anna Regina (293.3, 193.9, 487.2), Rosignol (387.2, 114.6, 501.8), Kwakwani (498.2, 36.7, 534.9), Kurupukari (617.8, 106.7, 724.5) |
| 12 | Ituni (Goal) | Anna Regina (293.3, 193.9, 487.2), Rosignol (387.2, 114.6, 501.8), Kwakwani (498.2, 36.7, 534.9), Kurupukari (617.8, 106.7, 724.5) |

| Algorithm | Route | Cost (km) | Optimal? |
|---|---|---:|---|
| BFS | Bartica → Mahdia → Linden → Ituni | 527.1 | No |
| UCS | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |
| A* | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Ituni | 456.8 | Yes |

Why A* expanded fewer (or not fewer) nodes than UCS:

A* expanded 11 nodes compared to UCS, which expanded 15 nodes. This is because A* uses both the cumulative cost and the estimated distance to the goal to prioritise nodes in the fringe, while UCS uses only the cumulative cost. Therefore, A* reached the goal without expanding Anna Regina, Charity, Rosignol and New Amsterdam. Both algorithms found the optimal route of 456.8 km.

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
Question q9: 4/4 
Question q10: 4/4 
------------------
Total: 34/33
```

### Heuristic for the "hours" cost mode

The hours heuristic is calculated by finding the straight line distance to the destination and dividing it by the maximum speed in the road network. The maximum speed is calculated using km/hours for each connection. This gives an estimated minimum travel time and ensures that the heuristic is admissible because it does not overestimate the actual shortest travel time in model. 

The maximum speed calculated from the road network is approximately 71.71km/h based on the Soesdyke-Linden connection (75.3 km/1.05 hours).

### C3.1 Results table

| Start → Goal | Mode | Algorithm | Cost | Expanded | ms | Route |
|---|---|---|---|---|---|---|
| Georgetown → Lethem | km | BFS | 555.6 | 20 | 0.11 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | DFS | 573.8 | 20 | 0.12 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | UCS | 555.6 | 20 | 0.16 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | Greedy | 573.8 | 6 | 0.17 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | km | A* | 555.6 | 16 | 0.16 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | BFS | 13.1 | 20 | 0.04 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | DFS | 13.5 | 20 | 0.03 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | UCS | 13.1 | 20 | 0.05 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | Greedy | 13.5 | 6 | 0.19 | Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → Lethem | hours | A* | 13.1 | 20 | 0.52 | Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Charity → Corriverton | km | BFS | 322.0 | 20 | 0.05 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | DFS | 1076.5 | 15 | 0.04 | Charity → Anna Regina → Parika → Bartica → Mahdia → Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | UCS | 322.0 | 15 | 0.12 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | Greedy | 403.4 | 10 | 0.11 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | km | A* | 322.0 | 12 | 0.10 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | BFS | 9.5 | 20 | 0.07 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | DFS | 26.6 | 15 | 0.04 | Charity → Anna Regina → Parika → Bartica → Mahdia → Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | UCS | 9.5 | 13 | 0.08 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | Greedy | 10.9 | 10 | 0.22 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Charity → Corriverton | hours | A* | 9.5 | 12 | 0.15 | Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Bartica → Lethem | km | BFS | 907.5 | 18 | 0.07 | Bartica → Mahdia → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | km | DFS | 855.4 | 20 | 0.06 | Bartica → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | km | UCS | 837.2 | 20 | 0.09 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | km | Greedy | 907.5 | 5 | 0.06 | Bartica → Mahdia → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | km | A* | 837.2 | 19 | 0.08 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | hours | BFS | 23.2 | 18 | 0.22 | Bartica → Mahdia → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | hours | DFS | 18.8 | 20 | 0.12 | Bartica → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | hours | UCS | 18.3 | 20 | 0.20 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | hours | Greedy | 23.2 | 5 | 0.26 | Bartica → Mahdia → Linden → Kurupukari → Annai → Lethem |
| Bartica → Lethem | hours | A* | 18.3 | 20 | 0.51 | Bartica → Parika → Vreed en Hoop → Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem |
| Georgetown → New Amsterdam | km | BFS | 118.1 | 12 | 0.11 | Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | km | DFS | 199.5 | 5 | 0.09 | Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | km | UCS | 118.1 | 11 | 0.07 | Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | km | Greedy | 199.5 | 5 | 0.16 | Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | km | A* | 118.1 | 6 | 0.14 | Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | hours | BFS | 2.2 | 12 | 0.03 | Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | hours | DFS | 3.6 | 5 | 0.16 | Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | hours | UCS | 2.2 | 10 | 0.12 | Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | hours | Greedy | 3.6 | 5 | 0.26 | Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam |
| Georgetown → New Amsterdam | hours | A* | 2.2 | 8 | 0.36 | Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam |
| Linden → Corriverton | km | BFS | 296.7 | 19 | 0.05 | Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | km | DFS | 1016.6 | 15 | 0.24 | Linden → Mahdia → Bartica → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | km | UCS | 296.2 | 17 | 0.16 | Linden → Soesdyke → Diamond → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | km | Greedy | 296.7 | 7 | 0.25 | Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | km | A* | 296.2 | 12 | 0.08 | Linden → Soesdyke → Diamond → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | hours | BFS | 4.7 | 19 | 0.07 | Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | hours | DFS | 21.9 | 15 | 0.04 | Linden → Mahdia → Bartica → Parika → Vreed en Hoop → Georgetown → Timehri → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | hours | UCS | 4.7 | 13 | 0.06 | Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | hours | Greedy | 4.7 | 7 | 0.16 | Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |
| Linden → Corriverton | hours | A* | 4.7 | 12 | 0.23 | Linden → Soesdyke → Mahaica → Rosignol → New Amsterdam → Corriverton |

### C3.2 Analysis

When reviewing the Charity to Corriverton experiment, I noticed that DFS showed a route of 1,076.5 km, while UCS, on the other hand, showed a shorter route of 322 km. This clearly shows that DFS does not consider the total travel cost when choosing which path to explore. UCS, however, takes into consideration paths with lower accumulated costs. 

Again, in the Bartica to Lethem experiment, BFS showed a route of 907.5 km. BFS prioritised the fewest road connections, while UCS showed a shorter router of 837.2 km because it focused on the lowest total travel cost.

For the Georgetown to New Amsterdam experiment, A* expanded 6 states, while UCS expanded 11 states. Both, however, found the same shortest route of 118.1 km. This shows that A* used a heuristic (estimated distance to the destination) to guide its search more efficiently. 

Now, in the Charity to Corriverton (km) experiment, Greedy showed 403.4km and expanded 10 states, while A* showed 322 km and expanded 12 states. I noticed that Greedy explored fewer states but still found a longer route because it focused on the estimated distance to the goal rather than the cost already travelled. 

As for the runtime, it cannot be confidently stated that one algorithm is always faster based on these tests, since the experiments took only fractions of a millisecond and the times varied between algorithms. 

In Bartica to Lethem experiment, the optimal route passed through Parika and Vreed en Hoop in Both cost modes, with a distance of 837.2 km and an estimared travel time of 18.3 hours. Although the route remained the same, the distance mode measured the journey in kilometres, while the hours mode considered the estimated travel time, including ferry crossing times. 

In the Linden to Corriverton experiment, however, the optimal route changed between the two cost modes. The shortest-distance route passed through Diamond and Ogle, whereas the fastest time route went directly from Soesdyke to Mahaica. This shows that the shortest route in kilometres is not necessarily the fastest route in terms of travel time.

### C3.3 Formulation critique
Limitations

1. Road Conditions 

This model uses fixed  distances and estimated travel times. However, factors such as poor road conditions, traffic, and weather can ultimately affect actual travel times. 

2. Ferry Schedules 

The route-planning model caters for ferry connections, but actual ferry services operate on schedules. Therefore, a ferry route may appear shorter, but in reality, it could take longer because passengers may experience delays while waiting for the ferry.

3. Road Closures 

The model assumes that all roads are available for travel. However, unforeseen circumstances such as flooding, accidents, or maintenance could cause road closures, making some recommended routes unavailable.

To address the limitation of ferry schedules, I would modify the state to include the current town and the arrival time. The cost would also include the waiting time before the next ferry departure. This modification would increase the size of the search space because the same town could be visited at different times, creating additional states. 
 
---

## Part D: Search vs. LLMs

### D1. Transcripts

For each instance: model and version, exact prompt, full response.

#### Instance 1

Model and Version 
Chatgpt - GPT-6 (default setting)

Exact Prompt
Using only the Guyana road network provided below, find a route from Georgetown to New Amsterdam with the shortest total distance in kilometres.

List the towns in order, show the total distance, and briefly explain your choice. Do not invent roads or distances.

Road network:

# Guyana road network for MAI 5100 HW0 (Part C).
# Town coordinates: OpenStreetMap Nominatim geocoding (c) OpenStreetMap contributors, ODbL.
# Road distances and drive times: OSRM routing on OpenStreetMap data, retrieved Oct 2026.
# Distances are approximate and simplified for teaching; do not use for real navigation.
#
# TOWN <name> <latitude> <longitude>
# ROAD <town A> | <town B> | <km> | <hours> | <ferry: yes/no>   (roads are two-way)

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

Full Response 

**Shortest route:** Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam

Total distance

# **118.1 km**

| Road segment             | Distance     |
| ------------------------ | ------------ |
| Georgetown → Ogle        | 7.0 km       |
| Ogle → Mahaica           | 33.0 km      |
| Mahaica → Rosignol       | 65.6 km      |
| Rosignol → New Amsterdam | 12.5 km      |
| **Total**                | **118.1 km** |

**Explanation:** This is the shortest route because it follows the available road connections directly towards New Amsterdam. Alternative routes through Diamond or Soesdyke add extra distance. The route uses only the roads and distances provided in the network.

No additional roads or distances were assumed.



#### Instance 2

Model and Version 
Chatgpt - GPT-6 (default setting)

Exact Prompt 

Using only the Guyana road network provided below, find the shortest route from Charity to Corriverton based on total distance in kilometres.
List the towns in order, calculate the total distance, and briefly explain your choice.
Do not invent roads or distances.
Road network:
# Guyana road network for MAI 5100 HW0 (Part C).
# Town coordinates: OpenStreetMap Nominatim geocoding (c) OpenStreetMap contributors, ODbL.
# Road distances and drive times: OSRM routing on OpenStreetMap data, retrieved Oct 2026.
# Distances are approximate and simplified for teaching; do not use for real navigation.
#
# TOWN <name> <latitude> <longitude>
# ROAD <town A> | <town B> | <km> | <hours> | <ferry: yes/no>   (roads are two-way)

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

Full Response 

## **Shortest route: Charity to Corriverton**

**Route:**

Charity → Anna Regina → Parika → Vreed en Hoop → Georgetown → Ogle → Mahaica → Rosignol → New Amsterdam → Corriverton

### **Distance calculation**

| Road segment                | Distance (km) |
| --------------------------- | ------------- |
| Charity → Anna Regina       | 25.2          |
| Anna Regina → Parika        | 58.1          |
| Parika → Vreed en Hoop      | 30.9          |
| Vreed en Hoop → Georgetown  | 15.5          |
| Georgetown → Ogle           | 7.0           |
| Ogle → Mahaica              | 33.0          |
| Mahaica → Rosignol          | 65.6          |
| Rosignol → New Amsterdam    | 12.5          |
| New Amsterdam → Corriverton | 74.2          |
| **Total**                   | **322.0 km**  |

SHORTEST TOTAL DISTANCE

# **322.0 km**

### **Explanation**

This route has the shortest total distance using the roads provided. It passes through Georgetown and Ogle before continuing towards Corriverton. Alternative routes through Diamond or Soesdyke would increase the total distance.

The route includes a ferry connection between Anna Regina and Parika.

**Conclusion:** The shortest route from Charity to Corriverton is **322.0 km**, based strictly on the supplied road network.

#### Instance 3

Model and Version 
Chatgpt - GPT-6 (default setting)

Exact Prompt 

Using only the Guyana road network provided below, find the shortest route from Georgetown to Lethem based on total distance in kilometres.
List the towns in order, calculate the total distance, and briefly explain your choice.
Do not invent roads or distances.
Road network:
# Guyana road network for MAI 5100 HW0 (Part C).
# Town coordinates: OpenStreetMap Nominatim geocoding (c) OpenStreetMap contributors, ODbL.
# Road distances and drive times: OSRM routing on OpenStreetMap data, retrieved Oct 2026.
# Distances are approximate and simplified for teaching; do not use for real navigation.
#
# TOWN <name> <latitude> <longitude>
# ROAD <town A> | <town B> | <km> | <hours> | <ferry: yes/no>   (roads are two-way)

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

Full response 

## **Shortest Route: Georgetown to Lethem**

**Route:**

Georgetown → Diamond → Soesdyke → Linden → Kurupukari → Annai → Lethem

### **Distance calculation**

| Road segment         | Distance (km) |
| -------------------- | ------------- |
| Georgetown → Diamond | 13.0          |
| Diamond → Soesdyke   | 21.1          |
| Soesdyke → Linden    | 75.3          |
| Linden → Kurupukari  | 226.8         |
| Kurupukari → Annai   | 102.5         |
| Annai → Lethem       | 116.9         |
| **Total**            | **555.6**     |

TOTAL SHORTEST DISTANCE

# **555.6 km**

### **Explanation**

This is the shortest route because it has the lowest total distance among the available paths in the provided road network.

The alternative route through Georgetown → Timehri → Soesdyke → Linden → Kurupukari → Annai → Lethem totals **573.8 km**, which is 18.2 km longer.

Therefore, **555.6 km** is the shortest distance from Georgetown to Lethem using only the supplied roads.



#### Instance 4 (8-puzzle)

Model and Version 
Chatgpt - GPT-6 (default setting)

Exact Prompt 

Solve this 8-puzzle using the fewest legal moves.

Starting state:
1 _ 2
3 4 5
6 7 8

Goal state:
_ 1 2
3 4 5
6 7 8

The underscore (_) represents the empty space. A legal move slides the empty space one position up, down, left, or right.

List the moves in order and show the final state.

Full response 

**Minimum moves required: 1**

**Move 1:** Slide the empty space (\_) one position to the **left**.

**Starting state**

```
1 _ 2
3 4 5
6 7 8
```

**Goal State**

```
_ 1 2
3 4 5
6 7 8
```

**Move sequence:** `['left']`

**Explanation:** The empty space moves left, swapping positions with tile 1. This reaches the goal state in exactly one legal move, so the solution is optimal.


#### Instance 5 (8-puzzle)

Model and Version 
Chatgpt - GPT-6 (default setting)

Exact Prompt 

Solve this 8-puzzle using the fewest legal moves.

Starting state:
1 4 2
3 5 _
6 7 8

Goal state:
_ 1 2
3 4 5
6 7 8

The underscore (_) represents the empty space. A legal move slides the empty space one position up, down, left, or right.

List the moves in order and show the final state.

Full Response 

The 8-puzzle can be solved in **3 legal moves** (moving the empty space `_`).

**Moves in order:** Left → Up → Left

**Starting state**

``` 
1 4 2 
3 5 _
6 7 8

```

**Final state:**

```
_ 1 2
3 4 5
6 7 8
```

**Explanation:** Each move slides the empty space into an adjacent position. Three moves reach the goal, and no solution with fewer moves exists. This is the shortest solution, as found by Breadth-First Search (BFS).


### D2. Evaluation

| Instance | LLM answer valid? | LLM cost | Optimal cost (A*/BFS) | Hallucinations? |
|---|---|---|---|---|
| 1 - Georgetown to New Amsterdam | Yes | 118.1 km |118.1 km | No |
| 2 - Charity to Corriverton | Yes | 322.0 km | 322.0 km | No |
| 3 - Georgetown to Lethem | Yes | 555.6 km | 555.6 km | No |
| 4 - 8 | Yes | 1 Move | 1 Move | No |
| 5 - 8 | Yes | 3 Moves | 3 Moves | No invented moves; unsupported BFS claim |

Note: Instance 5 correctly solved the puzzle but claimed BFS found the solution without showing evidence that it ran BFS.


### D3. Reflection (200–300 words)

While conducting the experiments for this assignment, I found it fascinating to see how accurate the information provided by the LLM was. However, unlike an LLm, the A* algorithm can guarantee an optimal solution under the appropriate heuristic and search conditions. For example, in the second 8-puzzle experiment, the LLm found the solution in three legal moves. Comparing this answer with the BFS solution allowed me to confirm that it was indeed optimal rather than simply accepting the answer provided. 

For me, I would prefer to use an LLM to explain complex concepts and help formulate problems, as I did during this assignment. After not doing much coding for some time, I needed to brush up on my knowledge, and some of the concepts were also new to me. The LLm helped me  along the way by breaking down these concepts, making the assignment easier to work through. However, I would always say that when using an LLm, one should have an idea of what they are asking and not depend entirely on the LLm. Mistakes can be made, so it is important to double-check the information provided. 

I believe that combining an LLM with A* would be beneficial, especially for someone who does not have a technical background. The LLM can interpret the user's request and formulate the search problem, while A* can solve it. The LLm can then explain the results in a way that the user can easily understand. However, the problem formulated by the LLM would still need to be checked, since incorrect information or constraints could affect the final solution. 

---

## Generative AI Log

List every use of generative AI for this homework, excluding the Part D experiments above.

| Tool | What I asked | How I used the answer |
|---|---|---|
| ChatGPT | Explain fundamental AI concepts using simple, everyday examples. | Used examples such as travelling from home to work to understand states, actions, goals, paths and search algorithms. |
| ChatGPT | Provide practical scenarios and questions to assess my understanding. | Answered questions, explained concepts in my own words and used feedback to improve my understanding. |
| ChatGPT | Recommend beginner-friendly learning resources. | Used recommendations to refresh my knowledge and support my learning. |
| ChatGPT | Explain Python programming concepts and search algorithm implementations. | Used step-by-step explanations and suggested code to refresh my programming skills and implement the algorithms. |
| ChatGPT | Assist with identifying and correcting programming errors. | Used debugging guidance and autograder results to identify errors, make corrections and test the programs. |
| ChatGPT | Break down mathematical formulas, heuristics and proofs. | Used explanations of individual symbols, worked solutions and proofs to understand the mathematical concepts and complete the written exercises. |
| ChatGPT | Explain search tracing and route planning using practical examples. | Used step-by-step guidance, calculated distances and completed search tables to understand how the algorithms explore and select paths. |
| ChatGPT | Assist with expressing my understanding and personal reflections. | Provided my understanding and personal experiences and used feedback to ensure my understandings were correct in keeping with the requirements. |
| ChatGPT |Review my answers, calculations and assignment requirements. | Used feedback to identify inaccuracies, correct errors, improve formatting. |

