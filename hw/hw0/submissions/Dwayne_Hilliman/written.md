# HW0 Written Answers

Name:Dwayne Hilliman
Student ID: 1032774

---

# Part B: Written Problems


# B1. State spaces and uninformed search

1. See image in submissions folder named Qestion 8 B1 - Part1 - State Space Graph.png
2. Order nodes visited if goal state is 11 for: 
    a. breadth-first search:  1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11(Goal), 12, 13, 14, 15 
    b. depth-limited search [limit 3]:1, 2, 4, 8, 9, 5, 10, 11 (Goal), 6, 12, 13, 7, 14, 15
    c. iterative deepening search [0,1....3]: 
        iteration 0: 1
        iteration 1: 1, 2, 3
        iteration 2: 1, 2, 4, 5, 3, 6, 7
        iteration 3: 1, 2, 4, 8, 9, 5, 10, 11(Goal), 6, 12, 13, 7, 14, 15
3. Question: How well would bidirectional search work on this problem? 
Answer: 
This would work very well on this problem almost like 'one parent may have many children but a child will have one parent. So in one direction the state creates 2 successors and the other direction is just the reverse of that where the state has 1 predecessor.
Question: What is the branching factor in each direction? 
Answer: 
Branching Factors
• Forward direction of state k: 2 successors of 2k and 2k+1 are generated
• Backward direction of state K>1: 1 predecessor of k/2 where the integer of division used

4. Question: Call the action going from k to 2k Left and the action going to 2k+1 Right. Give an algorithm that outputs the solution for any goal g without any search. 

Answer: 
Algorithm (find any goal g excluding performing a search but following a backward direction from goal)

function anyGOAL(g):
# Creates an empty list of type list 
    actions = empty list 
# check to see if starting state 1 is goal state with no left or right moves and return that value without going deeper. 
    if g = 1 
        actions.insert (0, "No left")
        actions.insert (0, "No right")
        return actions
# all values >1 will be searched backwards until it reaches 1 and exits the loop and return the moves taken from 1 to the goal g
    while g > 1:
        if g is even:
            append "Left" to actions
            g = g / 2
        else (g is odd):
            append "Right" to actions
            g = (g - 1) / 2
    return actions

Question: What does this tell you about the value of a good problem formulation?
Answer: 
a. Time complexity would be less since the solution is direct by aid of a formula rather than a search.
b. Can have more definitive routes to solutions and avoid searching blindly. 
C. Moving backwards from goal to start state can give more ways to approach such problems since every state have ONLY one predecesor. 
               

### B2. Problem formulation and heuristics
n vehicles occupy squares (1,1) through (n, 1) (the bottom row) of an n x n grid. The vehicles must be moved to the rop row in reverse order: vehicle i that starts i (i, 1) must end up in (n-i+1, n). On each time step every vehicle can move one square up, down, left or right or stay put; but if a vehicle stays put, one adjacent vehicle (but not more than one) can hop over it. Two vehicles cannot occupy the same square. 

1. Calculate the size of the stae space as a function of n
    Answer: 
    Based on the problem Each vehicle i is unique and assined to a specific grid on the bottom row from (1,1) to (n,1) where n is the total number of vehicles. This means that the order matters and if changed will affect the outcomes making it a permutation kind of problem. 
    General form of a permuatation problem: P(n,r) = n!/(n-r)! where n is the total number of items and r is the number of items arranged in a particular order. 
   
    Permutation considering present problem: P(n², n) = n!/(n² - n)! where n² (n x n) is the total size of Grid that vehicles can move and n is total number of vehicles arrranged in an order (1 to n) that can move within the grid. 
    Therfore: the size of the state space as a fucntion of n will be: f(n) =  n!/(n² - n)!

2. Calculate the branching factor as a function of n. 
    Answer: Any vehicle n within the given problem can perform 5 basic actions in trying to reach the top row, that is, 'up', 'down', 'left', 'right' or 'stay put'
    so the branching factor as a functoin of n on the basic moves will be
    b = 5^n. 
    Additionally considering the fact that Only 1 adjacent vehicle can hop (up, down, left or right) over another that remained in place then we can write another branching factor as a function of n for this addtional action that has 4 options
    b = (5^n + 4)
    b = 9^n

3. Write a nontrivial admissible heuristic h sub i for vehicle i at (x,y), assuming no other vehicles are on the grid.
    Answer: Because there is no other vehicle on the grid in this case it means that vehicle i can move from its present postion(x, y) directly to goal state (n-i+1,n) with no obstacles. In this case manhattan distance would be the most suited heuristics considering the that vehicle i woll move upwards.
    General Heuristic for manhattan distance: |(x1 - x2)| + |(y1 - y2)| being the difference of the lower and upper x coordinates + the differnce of the lower and upper y coordinates. 
    manhattan distance with present problem where start state is (x,y) and goal state (n-i+1, n)
        h sub i = |x - (n-i+1)| + |y-n|

4. Which of these heuristics are admissible for moving all n vehicles? Explain each: 
    a. ∑ h sub i = h1+h2+h3.......hn - NOT admissible : The heurisitic of each vehicle is considered and then summed up but the statement describes that ALL vehicles will be moving simultaineusly which is contrary to this heuristic. 
    
    b. max sub i h sub i - Admissible : This estimate is based on the maximum value of vehicle coordinates or position which means the vehicle furthest away and will be the same for all vehicles as the move simultaineously. There is almost no possibility of this heuristic overshooting. 

    c. min sub i h sub i - Admissible: The only difference with this heuristic and the one above is that this one considers the vehicle closest so while will giving an acceptable estimate without overshooting it is still not that strong and will cause more deeper search by expanding more states. 

### B3. Proofs about heuristics

1. Consistency implies admissibility. Prove that if h is consistent and h(goal) = 0, then h
is admissible.


2. Combining heuristics
3. Inflated heuristics

### B4. Hand trace: Bartica to Ituni

Straight-line distances to Ituni (km) used for A*:
A* combines UCS g(n) and Greedy Search using Heuristics h(n) or estimated cost. 
A* = g(n) + h(n)

Basic information given for problem 
start node(state): Bartica 
Goal node (state): Ituni 
Cost g(n): This is the given distance in Km between start and goal node. 
Heuristic h(n): This is the estimated cost from start to goal using straight line distance ( Euclidean distance) which is always less than the actual distance making it admissible. 

Answer: 
Using haversineKm from guyanaRoutes.py to compute the straight line distances from Bartica to Ituni.
Table below shows the values used in A* search to compute these distances while highlighting the start and goal distances.

|   Town      | A* (km)|
|-------------|--------|
|Barica(start)|105.08  |
|Parika       |383.89  |
|Vreed en Hoop|408.29  |
|Georgetown   |423.45  |
|Diamond      |426.24  | 
|Soesdyke     |428.16  |  
|Linden       |444.45  |
|Ituni(goal)  |456.80  |


**BFS** (expansion order, fringe at each step):
 expansion order to destination:   Bartica -> Mahdia -> Linden -> Ituni 
   Fringe at each step : FIFO order will be used to pop items off the queue
    
    step 1 (Bartica g=0) ----fringe (Mahdia - 265.8, Parika - 235.2); First expanion started
    step 2 (Mahdia g= 265.8) -----fringe (Parika - 235.2, Linden - 461.3)
    step 3 (Parika g = 235.2) -----fringe (Linden - 461.3, Anna Regina - 293.2, Vreed en Hoop - 266.1)
    step 4 (Linden 461.3) -----fringe (Anna Regina 293.3, Vreen en Hoop - 266.1, ituni - 527.1, kurupukari - 688.1, kwakwani - 568.1, soesdyke - 536.6)
    step 5 (Anna Regina - 293.3)--fringe (vreed en hoop - 266.1, ituni - 527.1, kurupukari - 688.1, kwakwani - 568.1, soesdyke - 536.6, charity - 318.5)
    step 6 (vreed en hoop - 266.1)---fringe (ituni - 527.1, kurupukari - 688.1, kwakwani - 568.1, soesdyke - 536.6, charity - 318.5, Georgetown - 281.6)
    step 7 (ituni 527.1)-----Destinaton reached at a cost of 527.1 ; search ends

 
**UCS** (expansion order, fringe and g at each step):
expansion order to destination : Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni
Fringe at each step : FIFO order will be used but after the queue is sorted at ever step by lowest path cost g to pop items off the priority queue in that order. 


step 1	Bartica ( g = 0.0) ----	fringe and g [Parika (235.2), Mahdia (265.8)]
step 2	Parika (235.2) ---- fringe and g [Mahdia(265.8), Vreed en Hoop(266.1), Anna Regina(293.3)]
step 3	Mahdia (265.8) ----fringe and g [Vreed en Hoop(266.1), Anna Regina(293.3), Linden(461.3)]
step 4	Vreed en Hoop (266.1) ----fringe and g [Georgetown(281.6), Anna Regina(293.3), Linden(461.3)]
step 5	Georgetown (281.6) ----	fringe and g [Ogle(288.6), Anna Regina(293.3), Diamond(294.6), Timehri(325.4), Linden(461.3)]
step 6	Ogle(288.6) ---- fringe and g [Anna Regina(293.3), Diamond(294.6), Mahaica(321.6), Timehri(325.4), Linden(461.3)] 
step 7	Anna Regina (293.3) ---- fringe and g [Diamond(294.6), Charity(318.5), Mahaica(321.6), Timehri(325.4), Linden(461.3)]
step 8	Diamond (294.6) ---- fringe and g [Soesdyke(315.7), Charity(318.5), Mahaica(321.6), Timehri(325.4), Linden(461.3)]
step 9	Soesdyke(315.7) ---- fringe and g [Charity(318.5), Mahaica(321.6), Timehri(324.2), Linden(391.0)] (updated from 461.3)
step 10	Charity(318.5) ----	fringe and g [Mahaica(321.6), Timehri(324.2), Linden(391.0)]
step 11	Mahaica(321.6) ----	fringe and g [Timehri(324.2), Rosignol(387.2), Linden(391.0)]
step 12	Timehri(324.2) ----	fringe and g [Rosignol(387.2), Linden(391.0)]
step 13	Rosignol(387.2) ---- fringe and g [Linden(391.0), New Amsterdam(399.7)]
step 14	Linden(391.0) ---- fringe and g [New Amsterdam(399.7), Ituni(456.8), Kwakwani(498.2), Kurupukari(617.8)]
step 15	New Amsterdam(399.7) ----fringe and g [Ituni(456.8), Corriverton(473.9), Kwakwani(498.2), Kurupukari(617.8)]
step 16	Ituni(456.8) ----fringe and g (Destination reached at a cost of 456.8; search ends)


**A** (expansion order, fringe with g, h, f at each step):
expansion order to destination : Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni
Fringe with g, h,f at each step: This fringe will combine the fringe used by UCS and a heuristic cost using the euclidean distance between two points in effort to find the optimal cost to destination.  f= g + h


Fringe sorted by f, Alphabetical 
Step 1	Bartica (g=0.0, h=105.08, f=105.08)---Fringe[g, h, f]- Mahdia (g=265.8, h=102.62, f=368.42), Parika (g=235.2, h=148.69, f=383.89)
Step 2	Mahdia (g=265.8, h=102.62, f=368.42)--Fringe[g, h, f] - Parika (g=235.2, h=148.69, f=383.89) Linden(g=461.3, h=53.45, f=514.75)
Step 3	Parika (g=235.2, h=148.69, f=383.89)--Fringe[g, h, f]-	Vreed en Hoop (g=266.1, h=142.19, f=408.29), Anna Regina (g=293.3, h=193.94, f=487.24), Linden (g=461.3, h=53.45, f=514.75)
Step 4	Vreed en Hoop (g=266.1, h=142.19, f=408.29)---Fringe[g, h, f]-Georgetown (g=281.6, h=141.85, f=423.45), Anna Regina (g=293.3, h=193.94, f=487.24), Linden (g=461.3, h=53.45, f=514.75)
Step 5	Georgetown (g=281.6, h=141.85, f=423.45)---Fringe[g, h, f]-Diamond (g=294.6, h=131.64, f=426.24), Ogle (g=288.6, h=138.26, f=426.86), Timehri (g=325.4, h=108.80, f=434.20), Anna Regina (g=293.3, h=193.94, f=487.24), Linden (g=461.3, h=53.45, f=514.75)
Step 6	Diamond (g=294.6, h=131.64, f=426.24)---Fringe[g, h, f]- Ogle (g=288.6, h=138.26, f=426.86), Soesdyke (g=315.7, h=112.46, f=428.16), Timehri (g=325.4, h=108.80, f=434.20), Anna Regina (g=293.3, h=193.94, f=487.24), Linden (g=461.3, h=53.45, f=514.75)
Step 7	Ogle (g=288.6, h=138.26, f=426.86)---Fringe[g, h, f]- Soesdyke (g=315.7, h=112.46, f=428.16), Timehri (g=325.4, h=108.80, f=434.20), Mahaica (g=321.6, h=133.11, f=454.71), Anna Regina (g=293.3, h=193.94, f=487.24), Linden (g=461.3, h=53.45, f=514.75), 
Step 8	Soesdyke (g=315.7, h=112.46, f=428.16)---Fringe[g, h, f]-Timehri (g=324.2, h=108.80, f=433.00) [updated from 325.4], Linden (g=391.0, h=53.45, f=444.45) [updated from 461.3], Mahaica (g=321.6, h=133.11, f=454.71), Anna Regina (g=293.3, h=193.94, f=487.24)
Step 9	Timehri (g=324.2, h=108.80, f=433.00)---Fringe[g, h, f]-Linden (g=391.0, h=53.45, f=444.45), Mahaica (g=321.6, h=133.11, f=454.71)
Anna Regina (g=293.3, h=193.94, f=487.24)
Step 10	Linden (g=391.0, h=53.45, f=444.45)---Fringe[g, h, f]- Mahaica (g=321.6, h=133.11, f=454.71), Ituni (g=456.8, h=0.00, f=456.80), Anna Regina (g=293.3, h=193.94, f=487.24), Kwakwani (g=498.2, h=36.67, f=534.87), Kurupukari (g=617.8, h=106.68, f=724.48)
Step 11	Mahaica (g=321.6, h=133.11, f=454.71)---Fringe[g, h, f]-Ituni (g=456.8, h=0.00, f=456.80) Anna Regina (g=293.3, h=193.94, f=487.24)
Rosignol (g=387.2, h=114.56, f=501.76), Kwakwani (g=498.2, h=36.67, f=534.87), Kurupukari (g=617.8, h=106.68, f=724.48)
Step 12	Ituni (g=456.8, h=0.00, f=456.80)---Fringe[g, h, f]- (Destination reached in 12 steps and at a cost of 456.8 ; search ends)



| Algorithm |                                   Route                                                     | Cost (km) | Optimal? |
|-----------|---------------------------------------------------------------------------------------------|-----------|----------|
| BFS       | Bartica -> Mahdia -> Linden -> Ituni                                                        |  527.1    |   No     |
| UCS       | Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni  |  456.8    |   Yes    |
| A*        | Bartica -> Parika -> Vreed en Hoop -> Georgetown -> Diamond -> Soesdyke -> Linden -> Ituni  |  456.8    |   Yes    |

Why A* expanded fewer (or not fewer) nodes than UCS:
In this case even though USC and A* reached the destination at exact same cost the latter used fewer steps of 12 comparitive to 16 because the euclidean distance used in the heuristic would exclude routes that may be moving in a direction away from the destination (even dead end) whereas UCS will exlpore every node within its path to destination regardless of the directoin and further having more steps. 
Also note at destination h = 0 which means that f = g. 




---

## Part C: Route Planning in Guyana

### Autograder output


Paste the final lines of `python autograder.py --no-graphics`:

```

Finished at 18:45:19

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

Explain the speed you divide by and why it guarantees admissibility:
Answer
For this problem I basically manually examined the dataset make note of the segment with the longest road distance and its corresponding time in hours to calculate the maximum speed using the formula 
max_speed = max_distance /time 
    
Based on data set for Guyana road netwok Soesdyke – Linden is the longest at a distance of 75.3km with speed of 1.o5 hours. 
using formula 
max_speed = max_distance /time 
max_speed = 75.3 Km / 1.05 hours 
max_speed = 71.71 Km/hour 
Note : this value can rounded and will still be admissible but its safer to use the true value to keep things more accurate. 

Why it guarantees admissiblity ?
This will be guaratneed admissiblity because all other road segment will be either equal or below the maximum speed found. Additionally even if we consider the Straight line heuristic which will never overshoot or produce values above the maximum road distance. 



### C3.1 Results table

| Start → Goal | Mode | Algorithm | Cost | Expanded | ms | Route |
|--------------|------|-----------|------|----------|----|-------|

|              |      |    BFS    |      |          |    |       |
|              |      |    DFS    |      |          |    |       |
|              |      |    UCS    |      |          |    |       |
|              |      |   Greedy  |      |          |    |       |
|              |      |     A*    |      |          |    |       |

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
|----------|-------------------|----------|-----------------------|-----------------|
|          |                   |          |                       |                 |

### D3. Reflection (200–300 words)
This assignment was a very progressive one for me and I am very thankful for the opportunity to not only review certain algorithmic concepts but also to look at AI and algorithms from a different perspective. Unfortunately I was unable to complete all the tasks within this assignment but I am very appreciative of the concepts that were covered within this assignment. When I think about search problems I sometimes have a basic thought of just moving through some items to find a solution but this project has evolved such thinking. It has proven through concepts and practices that all search problems can be related to real world problems within our society and in fact when a system is built its primary goal is to ensure it can achieve a particular task in the most efficient and accurate manner and this was demonstrated well within this project. 
I took several approaches to these questions and tried my utmost to not just complete the questions but also to have a clear understanding of the concept that was used to achieve a particular algorithmic task. 


I must express thanks and appreciation for the opportunity to be a part of this course and plan to review this project just to ensure I am fully clear with all the fundamental concepts conveyed which I am sure will be used in the future sessions as we move closer to designing AI models. 


Thank you. 


---

## Generative AI Log

List every use of generative AI for this homework, excluding the Part D experiments above.

| Tool  |         What I asked                            |           How I used the answer                                                   |
|-------|-------------------------------------------------|-----------------------------------------------------------------------------------|
| Gemini|  How to fork a respository and clone the fork   | It guided me in creating my submission folder                                     |
| Gemini|  Why Reverse Ordering Matters in Pacman for DFS | To support by testing that reverse DFS is not always best                         |
| Gemini|  error fix of continuous 1653 nodes for pacman  | fix a line of code with a zip commannd for question that kept failing autograder  |
| Gemini|  pacman pass autograder ;freez with astar search| was able to be guided to fix a few bugs within the foodHeurisitc object
| Gemini|  review of branching factor as a function of n  | combine my understanding of branching factor to complete the formula for q8       |
| Gemini|  DFS with limit 3                               | As a form of verification or proof for my expanion of nodes using this search     |
| Gemini|  breakdown of haversineKm distance formula      | Guide in calculating the Euclidean distance for the Guyana road network problem   |
| Gemini|  Question 9 FAIL: test_cases\q9\model_hours.test| fix error by making costMode="km" the 4th parameter in GuyanaRouteProblem class   |
| Gemini|  finding maximum speed limit for a path         | For question 10 I wanted to verify my calcuation and formula for maximum speed    |

