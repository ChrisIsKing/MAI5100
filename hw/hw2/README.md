# MAI 5100 Homework 2: MDPs and Reinforcement Learning

**Released:** Saturday, December 19, 2026
**Due:** **Wednesday, January 13, 2027 at 11:59 PM (Guyana time)**

![Gridworld value iteration](https://inst.eecs.berkeley.edu/~cs188/sp25/assets/projects/value_iter_diagram.png)

This homework covers Week 6 and the first half of Week 8: Markov decision processes (value iteration, policy evaluation and improvement), and reinforcement learning (temporal-difference learning, Q-learning, exploration, and approximate Q-learning). You will write value iteration and Q-learning agents for Gridworld, a crawling robot and Pac-Man. You will then use them to manage the water level of the East Demerara Water Conservancy, and work through the theory by hand.

**Suggested order:** Q1–Q3, Part B and Part C (C1, C2) use the [Week 6 slides](../../lectures/week06/) (MDPs and reinforcement learning). Exploration (Q4, C4) and approximate Q-learning (Q6, C3) are in the first half of the [Week 8 slides](../../lectures/week08/), which are **posted now** so you can finish everything over the break. Russell & Norvig 22.3–22.4 covers the same material.

| Part | What you do | Points |
|---|---|---|
| [A. Reinforcement Learning in Gridworld and Pac-Man](#part-a-reinforcement-learning-in-gridworld-and-pac-man-35-pts) | Value iteration, policy analysis, Q-learning, epsilon-greedy, approximate Q-learning (autograded, q1–q6) | 35 |
| [B. Managing the East Demerara Water Conservancy](#part-b-managing-the-east-demerara-water-conservancy-30-pts) | Model a real water-management problem as an MDP, solve it, learn it, and run experiments (autograded q7, plus analysis) | 30 |
| [C. Written Problems](#part-c-written-problems-30-pts) | Value and policy iteration, TD and Q-learning, and approximate Q-learning by hand | 30 |
| [Submission quality](#grading) | Git history, PR description, GenAI log | 5 |
| **Total** | | **100** |

## Table of Contents

- [Getting Started](#getting-started)
- [Part A: Reinforcement Learning in Gridworld and Pac-Man (35 pts)](#part-a-reinforcement-learning-in-gridworld-and-pac-man-35-pts)
- [Part B: Managing the East Demerara Water Conservancy (30 pts)](#part-b-managing-the-east-demerara-water-conservancy-30-pts)
- [Part C: Written Problems (30 pts)](#part-c-written-problems-30-pts)
- [Grading](#grading)
- [Submission](#submission)
- [Academic Integrity and Generative AI](#academic-integrity-and-generative-ai)

## Getting Started

You need **Python 3.10+** and **Git**. No external packages are required. The graphical displays use `tkinter`, which comes with most Python installations. If yours does not have it, use the text options shown below (`-t` for Gridworld, `-q` or `--no-graphics` elsewhere).

1. **Sync your fork** with the course repository, so you have `hw/hw2`.
2. **Create your submission folder** (use `firstname_lastname`):
   ```bash
   cd hw/hw2
   mkdir -p submissions/firstname_lastname
   cp -R src submissions/firstname_lastname/src
   cp written_template.md submissions/firstname_lastname/written.md
   cd submissions/firstname_lastname/src
   ```
3. **Check that everything runs** (you should see 0 points):
   ```bash
   python autograder.py --no-graphics
   ```

Work **only** inside your submission folder. Run a single question with `python autograder.py -q q1`, or a single test with `python autograder.py -t test_cases/q7/1_transitions_dry`.

**Files you will edit:**

| File | Part | What goes in it |
|---|---|---|
| `src/valueIterationAgents.py` | A, B | Value iteration agent |
| `src/qlearningAgents.py` | A, B | Q-learning agents for Gridworld, the crawler, Pac-Man, and the conservancy |
| `src/analysis.py` | A | Answers to the Q2 policy questions |
| `src/edwc.py` | B | Transition and reward model for the East Demerara Water Conservancy |
| `written.md` | B, C | Experiments, analysis, written answers, GenAI log |

**Files you might want to look at:** `mdp.py` (the MDP interface), `learningAgents.py` (the base classes for your agents), `util.py` (`Counter`, `flipCoin`), `gridworld.py`, and `featureExtractors.py`.

---

## Part A: Reinforcement Learning in Gridworld and Pac-Man (35 pts)

*Autograded: q1–q6 (21 points, rescaled to 35).*

### MDPs in Gridworld

To get started, run Gridworld in manual control mode, which uses the arrow keys:

```bash
python gridworld.py -m
```

You will see the two-exit layout from class. The blue dot is the agent. When you press up, the agent only actually moves north 80% of the time. Run `python gridworld.py -h` for all options. The default agent moves randomly (`python gridworld.py -g MazeGrid`), and `-t` gives a text-only display.

You first enter a pre-terminal state (the double boxes in the display) and then take the special `exit` action before the episode actually ends, in the true terminal state `TERMINAL_STATE`, which is not shown. Positions are `(x, y)` Cartesian coordinates, and `'north'` is the direction of increasing `y`. By default most transitions have a reward of zero; change this with the living reward option (`-r`).

### Q1 (5 pts): Value Iteration

Recall the value iteration update:

$$V_{k+1}(s) \leftarrow \max_a \sum_{s'} T(s,a,s')\left[R(s,a,s') + \gamma V_k(s')\right]$$

Complete `ValueIterationAgent` in `valueIterationAgents.py`. It is an offline planner, not a reinforcement learning agent: it takes an MDP on construction and runs value iteration for the given number of iterations (option `-i`) before the constructor returns. Implement:

- `runValueIteration()`, which runs the iterations;
- `computeQValueFromValues(state, action)`, which returns the Q-value of the pair according to `self.values`;
- `computeActionFromValues(state)`, which returns the best action according to `self.values` (or `None` if there are no legal actions).

**Use the batch version of value iteration**: each $V_k$ is computed from a fixed $V_{k-1}$. Do not update one set of values in place. A policy extracted from $V_k$ actually reflects the next $k+1$ rewards, so you return $\pi_{k+1}$. Handle states with no legal actions. `util.Counter` is a dictionary with a default value of zero, but be careful with its `argMax`: the action you want may not be a key in the counter.

```bash
python autograder.py -q q1
python gridworld.py -a value -i 100 -k 10
```

The second command computes a policy and runs it 10 times. The value of the start state should be close to the average reward printed at the end. After `python gridworld.py -a value -i 5`, your values should match the picture at the top of this page.

### Q2 (5 pts): Policies

The `DiscountGrid` layout has a close exit (+1), a distant exit (+10), and a "cliff" along the bottom row (−10 in every square). The start state is the yellow square. Paths that **risk the cliff** travel along the bottom and are shorter. Paths that **avoid the cliff** travel along the top and are longer.

![DiscountGrid](https://inst.eecs.berkeley.edu/~cs188/sp25/assets/projects/value_2_paths.png)

Choose the discount, noise and living reward so that the optimal policy does each of the following. **If the agent followed its optimal policy with no noise, it should show the given behaviour.** If a behaviour is impossible, return the string `'NOT POSSIBLE'`.

1. Prefer the close exit (+1), risking the cliff (−10)
2. Prefer the close exit (+1), but avoiding the cliff (−10)
3. Prefer the distant exit (+10), risking the cliff (−10)
4. Prefer the distant exit (+10), avoiding the cliff (−10)
5. Avoid both exits and the cliff (so an episode never ends)

`question2a()` to `question2e()` in `analysis.py` each return a tuple `(discount, noise, livingReward)`.

```bash
python gridworld.py -g DiscountGrid -a value --discount 0.9 --noise 0.2 --livingReward 0.0
python autograder.py -q q2
```

### Q3 (5 pts): Q-Learning

Your value iteration agent does not learn from experience: it plans with a known model. A Q-learning agent does very little on construction and learns by trial and error through its `update(state, action, nextState, reward)` method. Complete `update`, `computeValueFromQValues`, `getQValue` and `computeActionFromQValues` in `QLearningAgent` (`qlearningAgents.py`).

- Break ties in `computeActionFromQValues` randomly (`random.choice`).
- Unseen actions have a Q-value of zero. If every action you **have** seen has a negative Q-value, an unseen action may be the best one.
- Always read Q-values through `getQValue`, never directly from your dictionary. Q6 depends on this.

```bash
python gridworld.py -a q -k 5 -m
python autograder.py -q q3
```

The first command lets you steer the agent for 5 episodes. Watch how it learns about the state it just left, not the one it moves to.

### Q4 (2 pts): Epsilon-Greedy

*See the Week 8 slides (exploration), or R&N 22.3.*

Complete `getAction` so that the agent picks a random legal action with probability `epsilon`, and its best action otherwise. The random action may turn out to be the best one; pick from **all** legal actions. Use `util.flipCoin(p)` and `random.choice`.

```bash
python gridworld.py -a q -k 100
python gridworld.py -a q -k 100 --noise 0.0 -e 0.1
python gridworld.py -a q -k 100 --noise 0.0 -e 0.9
python autograder.py -q q4
```

Does the agent behave as you expect at each epsilon? With no extra code, your Q-learner should now also drive the crawling robot from class (`python crawler.py`). If it doesn't, your code is too specific to Gridworld.

### Q5 (1 pt): Q-Learning and Pac-Man

Pac-Man plays in two phases. In **training**, he learns Q-values without a display. In **testing**, `epsilon` and `alpha` are set to 0, so he exploits what he learned. With no code changes:

```bash
python pacman.py -p PacmanQAgent -x 2000 -n 2010 -l smallGrid
python autograder.py -q q5
```

You get full credit if this runs without errors and Pac-Man wins at least 80% of the 100 test games after 2000 training games. Then try `mediumGrid`: tabular Q-learning fails there, because each board configuration is a separate state and Pac-Man cannot generalise that running into a ghost is bad everywhere.

### Q6 (3 pts): Approximate Q-Learning

*See the Week 8 slides (approximate Q-learning), or R&N 22.4.*

Complete `getQValue` and `update` in `ApproximateQAgent`. The Q-function is a weighted sum of features, and each weight moves in proportion to the TD error:

$$Q(s,a) = \sum_i w_i f_i(s,a) \qquad w_i \leftarrow w_i + \alpha \cdot \text{difference} \cdot f_i(s,a)$$

$$\text{difference} = \left(r + \gamma \max_{a'} Q(s',a')\right) - Q(s,a)$$

Feature vectors from `featureExtractors.py` are `util.Counter` objects mapping feature names to values. With the default `IdentityExtractor`, your agent should behave exactly like `PacmanQAgent`. With `SimpleExtractor`, it should win almost every game after only 50 training games:

```bash
python pacman.py -p ApproximateQAgent -x 2000 -n 2010 -l smallGrid
python pacman.py -p ApproximateQAgent -a extractor=SimpleExtractor -x 50 -n 60 -l mediumGrid
python pacman.py -p ApproximateQAgent -a extractor=SimpleExtractor -x 50 -n 60 -l mediumClassic
python autograder.py -q q6
```

---

## Part B: Managing the East Demerara Water Conservancy (30 pts)

*Autograded: q7 (6 points, rescaled to 15). Experiments and analysis in `written.md` (15 pts).*

The East Demerara Water Conservancy (EDWC) is a large shallow reservoir behind an earthen dam, south of the coastal plain between the Demerara and Mahaica rivers. It stores water for irrigation and Georgetown's water supply. In heavy rains, its operators must release water before the level threatens the dam. Normal sluices release a little water cheaply. The relief channels release a lot quickly, but they send the water into rivers and onto farms and villages downstream. In the January 2005 floods, water stood on the coast for weeks, and the dam's safety was a national concern.

Every week the operator faces the same trade-off. If they release too little, they risk a breach. If they release too much, they flood farmers downstream or run short of water in the dry season. And the rains are uncertain. That makes it an MDP.

> This is a **simplified teaching model**. The levels, probabilities and rewards are made up to make the trade-offs clear; they are not real EDWC operating data.

### The model

| | |
|---|---|
| **States** | `(season, level)`, with `season` in `'dry'`, `'wet'` and `level` in 0–5, plus the terminal state `'BREACH'` |
| **Actions** | `'hold'` (release nothing), `'sluice'` (normal sluices), `'relief'` (open the relief channels) |
| **Discount** | 0.9 per week |

Each week, in this order:

1. **Release.** The operator chooses an action, and the water released is drawn from `params['drain'][action]`: `hold` releases 0; `sluice` releases 1 with probability 0.6, and 0 otherwise; `relief` releases 2 with probability 0.8, and 3 otherwise. The level cannot fall below 0.
2. **Inflow.** Rain and runoff flow in, drawn from `params['inflow'][season]` for the season at the **start** of the week. Dry: 0, 1, 2 units with probabilities 0.6, 0.3, 0.1. Wet: 0, 1, 2 with 0.2, 0.5, 0.3.
3. **Breach or carry on.** If the new level is above `maxLevel` (5), the dam breaches and the next state is `'BREACH'`. Otherwise, the season next week stays the same with probability 0.8, and switches with probability `params['switchProb']` (0.2).

**Rewards.** The reward for a transition is the action's cost (`hold` 0, `sluice` −1, `relief` −6), plus the reward for the level at the end of the week:

| New level | 0 | 1 | 2 | 3 | 4 | 5 | BREACH |
|---|---|---|---|---|---|---|---|
| Reward | −4 (too low for irrigation) | 0 | +2 | +2 | 0 | −3 (dangerous) | −100 (instead of a level reward) |

**Worked example.** From `('dry', 2)` with `hold`: nothing is released, and the inflow is 0, 1 or 2. So the level becomes 2, 3 or 4 with probabilities 0.6, 0.3, 0.1. Each of these then splits 0.8 / 0.2 between dry and wet. The successors are `('dry', 2)` with probability 0.48, `('wet', 2)` 0.12, `('dry', 3)` 0.24, `('wet', 3)` 0.06, `('dry', 4)` 0.08 and `('wet', 4)` 0.02. The reward for reaching `('dry', 3)` is 0 + 2 = 2.

### Q7 (6 pts): Model the problem

Complete `getTransitionStatesAndProbs` and `getReward` in `EDWCMDP` (`edwc.py`). Read all numbers from `self.params`, never hard-code them: the tests also use different parameters. Each next state must appear **once** in the list, so add up the probabilities of different ways of reaching the same state. Leave out states with probability 0. `'BREACH'` is terminal, with no actions and no successors.

```bash
python autograder.py -q q7
python edwc.py
```

Once Q1 and Q7 pass, `python edwc.py` prints the value iteration policy for the conservancy.

### B2. Experiments and analysis (15 pts)

`edwc.py` has a few options. `--discount` changes γ. `--learn N` trains your Q-learning agent for N simulated years (episodes of 52 weeks, with ε = 0.3 and α = 0.1). `--simulate` runs each policy for 2,000 simulated 26-week seasons and reports the average reward and the breach rate.

In `written.md`:

1. **The optimal policy (4 pts).** Report the policy and values from `python edwc.py`. In plain language, as you would explain it to the EDWC's operators, describe the policy. Why does it release water at a **lower** level in the wet season than in the dry season? Why is `relief` worth its high cost at the top levels, but not lower down?
2. **Discount (3 pts).** Run with `--discount 0.5` and `--discount 0.99`. Which states change action, and why? Which discount best matches how a government agency responsible for a dam should think?
3. **Simulation (3 pts).** Run `python edwc.py --simulate`. Compare value iteration with the threshold rule (which ignores the season), "always hold" and "always relief". Explain the differences.
4. **Learning (3 pts).** Run `python edwc.py --learn N --simulate` for N = 200, 2,000 and 20,000. Report how many states agree with value iteration and how the learned policy performs. Which states does Q-learning get wrong, and why those? Real operators cannot let the dam breach to learn: what does that mean for using model-free RL here, compared with value iteration on a model?
5. **Model critique (2 pts).** Name two things this model leaves out (for example, tides at the outfall, rainfall forecasts, the capacity of the Mahaica River, or water demand from farms). For one of them, say exactly how you would change the states, transitions or rewards to include it.

---

## Part C: Written Problems (30 pts)

*Write all answers in `written.md`. Show your work. Use fractions or at least three decimal places. Clear photos of handwritten work are fine.*

### C1. A rice farmer's MDP (10 pts)

A farmer in the Mahaicony rice belt manages one field through a cycle of states: **F** (fallow), **G** (growing) and **R** (ready to harvest). The discount is γ = 0.9.

| State | Action | Outcome | Reward |
|---|---|---|---|
| F | plant | → G with probability 1 | −2 |
| F | wait | → F with probability 1 | 0 |
| G | tend | → R with probability 0.8, stays G with probability 0.2 | −1 |
| G | neglect | → R with probability 0.5, stays G with probability 0.3, → F with probability 0.2 (crop lost) | 0 |
| R | harvest | → F with probability 1 | +10 |

1. **(4 pts)** Starting from $V_0 = 0$, run three iterations of value iteration. Give $V_1$, $V_2$ and $V_3$ for all three states.
2. **(1 pt)** Extract the policy from $V_3$, showing the Q-values you compare.
3. **(3 pts)** Evaluate the policy $\pi_0$ = {F: plant, G: neglect, R: harvest} **exactly**, by solving the linear equations for $V^{\pi_0}$.
4. **(2 pts)** Perform one step of policy improvement from $V^{\pi_0}$. What is $\pi_1$? Is it optimal? Justify your answer without running value iteration to convergence.

### C2. Learning to fish off the Essequibo coast (10 pts)

A fishing boat from Charity does not know the MDP it is in. It records four episodes (γ = 1). In each, it leaves **Shore**, reaches the **Bank**, and either fishes there or goes on to the **Deep** water and fishes there. Fishing ends the episode in the terminal state **Done**.

| Episode | Transitions (state, action, next state, reward) |
|---|---|
| 1 | (Shore, go, Bank, −1), (Bank, fish, Done, +6) |
| 2 | (Shore, go, Bank, −1), (Bank, go, Deep, −1), (Deep, fish, Done, +12) |
| 3 | (Shore, go, Bank, −1), (Bank, go, Deep, −1), (Deep, fish, Done, −10) (nets torn in a storm) |
| 4 | (Shore, go, Bank, −1), (Bank, fish, Done, +4) |

The legal actions are: Shore {go}; Bank {go, fish}; Deep {fish, return}. Done has no actions and a value of 0.

1. **(2 pts)** Use **direct evaluation** to estimate the value of Shore, Bank and Deep under the policy the boat followed.
2. **(3 pts)** Run **TD learning** with α = 1/2, starting with all values at 0. Process the transitions in order and give V(Shore), V(Bank), V(Deep) after each episode.
3. **(3 pts)** Run **Q-learning** with α = 1/2, starting with all Q-values at 0, on the same transitions. Give every Q-value after episode 4, and the greedy action at Bank and at Deep.
4. **(2 pts)** The greedy action at Deep after episode 4 should surprise you. Explain why it happened, and what the boat should do about it.

### C3. Approximate Q-learning (5 pts)

*See the Week 8 slides (approximate Q-learning).*

An approximate Q-learning agent for Pac-Man uses three features:

- $f_1(s,a) = 1$ if action $a$ moves Pac-Man closer to the nearest food, and 0 otherwise;
- $f_2(s,a) = 1$ if action $a$ moves Pac-Man away from the nearest ghost, and 0 otherwise;
- $f_3(s,a)$ = the number of food pellets remaining in state $s$.

The weights are $w_1 = 2$, $w_2 = 3$, $w_3 = -0.5$.

1. **(1 pt)** In state $s$, action $a$ moves Pac-Man closer to food and away from a ghost, with 4 pellets left. Compute $Q(s,a)$.
2. **(2 pts)** Pac-Man takes $a$, receives reward $r = 1$, and lands in $s'$ with 3 pellets left. In $s'$ there are two legal actions: $a_1$ moves closer to food but not away from the ghost, and $a_2$ moves away from the ghost but not closer to food. With γ = 0.9, compute the TD error (the difference).
3. **(1 pt)** With α = 0.2, compute the updated weights.
4. **(1 pt)** Why is "number of pellets remaining" a poor feature here? Suggest a better one.

### C4. Exploration (5 pts)

*See the Week 8 slides (exploration functions and regret).*

1. **(2 pts)** What goes wrong with ε-greedy Q-learning if ε is too high? If it is too low? Why do many implementations decrease ε over time?
2. **(2 pts)** Describe an **exploration function**, such as $f(u, n) = u + k/n$, and explain how it fixes a weakness of ε-greedy. Relate your answer to the boat in C2.
3. **(1 pt)** What is **regret**, and why do two agents that both eventually learn the optimal policy differ in regret?

---

## Grading

| Component | Points | How it is graded |
|---|---|---|
| Part A (q1–q6) | 35 | Autograder (21 points, rescaled to 35), plus hidden tests |
| Part B: q7 | 15 | Autograder (6 points, rescaled to 15), plus hidden tests with other parameters |
| Part B: B2 | 15 | Written, by rubric |
| Part C | 30 | Written, by rubric |
| Submission quality | 5 | Meaningful commit history, complete PR description, honest GenAI log |
| **Total** | **100** | |

The autograder in this repository is a **self-check**. Final grades also use hidden test cases, and code may be reviewed by hand. The correctness of your implementation, not the autograder's judgement, determines your score.

**Late policy:** Late days apply. You have **4 late days** for the semester. After they are used up, you lose 10% per day late, and submissions more than 3 days late are not accepted. Lateness is measured by your last push. Write the number of late days you are using in your pull request. See the [course late policy](../../README.md#late-policy).

---

## Submission

Submit by opening a **pull request** from your fork to `ChrisIsKing/MAI5100` before the deadline.

1. Commit as you go with descriptive messages. Your commit history is part of your grade.
2. Your submission folder must contain:
   ```
   hw/hw2/submissions/firstname_lastname/
   ├── src/            # your full copy of the starter code, with your solutions
   └── written.md      # Parts B2 and C, plus your GenAI log
   ```
3. Do **not** modify anything outside your own submission folder.
4. Open a pull request titled `HW2: Firstname Lastname` and fill in the pull request template.

---

## Academic Integrity and Generative AI

- You may discuss ideas with classmates, but **all code and written answers must be your own**.
- Generative AI may be used as a **collaborator**, for example to explain a concept or help debug, but you must **log every use** in the GenAI section of `written.md`.
- You must understand everything you submit. You may be asked to explain your code or answers.
- Solutions to the original CS 188 project exist online. Copying them, or submitting AI-generated code you cannot explain, is an academic violation.

---

*Part A and the Gridworld, crawler and Pac-Man framework are adapted from the [UC Berkeley CS 188 Pac-Man Projects](https://inst.eecs.berkeley.edu/~cs188/sp25/projects/) by John DeNero, Dan Klein, Pieter Abbeel, and others, used for educational purposes. The EDWC model in Part B is a simplified teaching model, not real operating data.*
