# D1.2 worked example for hand tracing

Start with D4 = R (Red), D10 = G (Green) and RGB (Red, Green, Blue) everywhere else. For arc (i,j), revise region i. Neighbours must differ, so only a single remaining colour at j can rule out a colour at i.

## Initial FIFO queue

Read left to right, then down. Each row starts with its first queue position.

```
 1  (1,2) (1,7) (2,1) (2,3) (2,7) (3,2)
 7  (3,4) (3,7) (3,10) (4,3) (4,5) (4,10)
13  (5,4) (5,6) (5,10) (6,5) (6,8) (6,9)
19  (6,10) (7,1) (7,2) (7,3) (7,8) (7,10)
25  (8,6) (8,7) (8,9) (8,10) (9,6) (9,8)
31  (10,3) (10,4) (10,5) (10,6) (10,7) (10,8)
```

## Queue changes

Cross off each arc as you pop it. When i loses a colour, append (k,i) for each neighbour k except j, keeping duplicates. The first six pops change nothing. At pop 7, region 4 can only be red, so region 3 loses red. Its other neighbours 2, 7 and 10 must now be checked against it.

Each row shows one pop. A dash means no arcs were appended.

| Pop | Arc | Domain change | Arcs appended in order |
|---:|---|---|---|
| 1 | (1,2) | No change | — |
| 2 | (1,7) | No change | — |
| 3 | (2,1) | No change | — |
| 4 | (2,3) | No change | — |
| 5 | (2,7) | No change | — |
| 6 | (3,2) | No change | — |
| 7 | (3,4) | D3 = RGB → GB | (2,3) (7,3) (10,3) |
| 8 | (3,7) | No change | — |
| 9 | (3,10) | D3 = GB → B | (2,3) (4,3) (7,3) |
| 10 | (4,3) | No change | — |
| 11 | (4,5) | No change | — |
| 12 | (4,10) | No change | — |
| 13 | (5,4) | D5 = RGB → GB | (6,5) (10,5) |
| 14 | (5,6) | No change | — |
| 15 | (5,10) | D5 = GB → B | (4,5) (6,5) |
| 16 | (6,5) | D6 = RGB → RG | (8,6) (9,6) (10,6) |
| 17 | (6,8) | No change | — |
| 18 | (6,9) | No change | — |
| 19 | (6,10) | D6 = RG → R | (5,6) (8,6) (9,6) |
| 20 | (7,1) | No change | — |
| 21 | (7,2) | No change | — |
| 22 | (7,3) | D7 = RGB → RG | (1,7) (2,7) (8,7) (10,7) |
| 23 | (7,8) | No change | — |
| 24 | (7,10) | D7 = RG → R | (1,7) (2,7) (3,7) (8,7) |
| 25 | (8,6) | D8 = RGB → GB | (7,8) (9,8) (10,8) |
| 26 | (8,7) | No change | — |
| 27 | (8,9) | No change | — |
| 28 | (8,10) | D8 = GB → B | (6,8) (7,8) (9,8) |
| 29 | (9,6) | D9 = RGB → GB | (8,9) |
| 30 | (9,8) | D9 = GB → G | (6,9) |
| 31 | (10,3) | No change | — |
| 32 | (10,4) | No change | — |
| 33 | (10,5) | No change | — |
| 34 | (10,6) | No change | — |
| 35 | (10,7) | No change | — |
| 36 | (10,8) | No change | — |
| 37 | (2,3) | D2 = RGB → RG | (1,2) (7,2) |
| 38 | (7,3) | No change | — |
| 39 | (10,3) | No change | — |
| 40 | (2,3) | No change | — |
| 41 | (4,3) | No change | — |
| 42 | (7,3) | No change | — |
| 43 | (6,5) | No change | — |
| 44 | (10,5) | No change | — |
| 45 | (4,5) | No change | — |
| 46 | (6,5) | No change | — |
| 47 | (8,6) | No change | — |
| 48 | (9,6) | No change | — |
| 49 | (10,6) | No change | — |
| 50 | (5,6) | No change | — |
| 51 | (8,6) | No change | — |
| 52 | (9,6) | No change | — |
| 53 | (1,7) | D1 = RGB → GB | (2,1) |
| 54 | (2,7) | D2 = RG → G | (1,2) (3,2) |
| 55 | (8,7) | No change | — |
| 56 | (10,7) | No change | — |
| 57 | (1,7) | No change | — |
| 58 | (2,7) | No change | — |
| 59 | (3,7) | No change | — |
| 60 | (8,7) | No change | — |
| 61 | (7,8) | No change | — |
| 62 | (9,8) | No change | — |
| 63 | (10,8) | No change | — |
| 64 | (6,8) | No change | — |
| 65 | (7,8) | No change | — |
| 66 | (9,8) | No change | — |
| 67 | (8,9) | No change | — |
| 68 | (6,9) | No change | — |
| 69 | (1,2) | D1 = GB → B | (7,1) |
| 70 | (7,2) | No change | — |
| 71 | (2,1) | No change | — |
| 72 | (1,2) | No change | — |
| 73 | (3,2) | No change | — |
| 74 | (7,1) | No change | — |

After pop 74, the queue is empty. In region order 1 through 10, the remaining colours are **B G B R B R R B G G**.
