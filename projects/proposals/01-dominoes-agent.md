# Project 1: An AI Agent for Guyanese Three-Hand Dominoes

**Type:** Applied / research · **Course topics:** adversarial and multi-player search, expectimax, imperfect-information games, Bayesian inference, Monte Carlo methods · **Suggested group size:** 3–5

## 1. Summary

Build an AI player for **three-hand dominoes**, the form of the game most played in Guyana and the format in which Guyana has won world titles. Dominoes looks simple, but it is a hard AI problem. Each player sees only their own tiles, a quarter of the set is never seen at all, every player is out for themselves, and good play depends on inferring what others hold from the tiles they play and the turns they pass. How you model the game, reason about hidden tiles, and choose moves is up to your group.

## 2. Motivation

Dominoes is woven into Guyanese life. A former president of the Georgetown Dominoes Association wrote in 2023 that "playing of dominoes is the most widely played game in Guyana," played "by the entire strata of our population and perhaps at one time or another in every household in Guyana" ([Kaieteur News, 21 Jan 2023](https://kaieteurnewsonline.com/2023/01/21/letter-to-the-sports-editor-the-government-of-guyana-gave-recognition-to-dominoes-in-2022/)). The game is also competitive at the international level:

- Guyana hosted the 18th World Council of Dominoes Federation championships at the Carifesta Sports Complex in October 2018, against teams from Anguilla, Antigua and Barbuda, Barbados, St. Lucia, and the USA. Guyana entered as the defending men's three-hand champion ([Kaieteur News, 4 Oct 2018](https://kaieteurnewsonline.com/2018/10/04/guyana-to-host-world-dominoes-c-ships-from-october-5/)).
- Guyana's men's team won the three-hand title at the 16th World Council of Dominoes Federation championships in 2014 ([Kaieteur News, 3 Sep 2014](https://kaieteurnewsonline.com/2014/09/03/16th-world-council-dominoes-federation-cships-guyanas-men-team-cop-3-hand-title-females-take-third/)).
- Club tournaments run year-round under Guyana National Dominoes Association (GNDA) rules, for example the "Sunday in the Country" tournament at Pouderoyen in 2024, with teams such as Spartans, Gold is Money, and Vikings ([Kaieteur News, 11 Sep 2024](https://kaieteurnewsonline.com/2024/09/11/teams-gearing-up-for-wiltshire-hunte-dominoes-tourney/)).

Despite its popularity, Caribbean three-hand dominoes has received almost no attention from AI researchers, compared with poker, bridge, or Hanabi. A strong, explainable dominoes agent would be a genuine contribution, and the cultural connection makes for an outstanding final demo.

## 3. The game

We use the three-hand game as played in Guyana. Groups should confirm the details of GNDA tournament rules (scoring, who starts each hand, tie-breaks) with a local club. [pagat.com](https://www.pagat.com/domino/line/caribbean.html) documents related Caribbean variants that are useful background, but note that its three-player version differs from the Guyanese game.

- **Equipment:** a double-six set of 28 tiles ("bones"), every pair of numbers from 0 to 6, including the double blank [0:0].
- **Players:** three, each playing for themselves ("cut-throat").
- **Deal:** each player receives 7 tiles. The remaining **7 tiles are set aside face down and stay out of play** for the whole hand; no one sees them and no one draws from them.
- **Play:** who poses (plays first) is set by local rules; because 7 tiles are out of play, the double six is not guaranteed to be in anyone's hand. Play proceeds in turn; each player must extend one of the two open ends with a matching tile, or pass if they cannot.
- **Information:** players may not reveal their tiles. Everything a player knows about the others comes from what was played and who passed.
- **End of a hand:** a player goes out by playing their last tile, or the game *blocks* (no one can play). In a blocked game, the player with the lowest pip count wins the hand.
- **Scoring:** follow GNDA / local club scoring. For this project, the main metric can simply be hands won, with match scoring as an extension.

## 4. Why this is a hard AI problem

**It is partially observable.** At the start of a hand, a player knows their own 7 tiles. The other 21 are split three ways: 7 for each opponent and 7 out of play, which no one ever sees. The number of possible ways to divide the 28 tiles into three hands of 7 plus the 7 set aside is

$$\frac{28!}{(7!)^4} = 472{,}518{,}347{,}558{,}400 \approx 4.7 \times 10^{14},$$

and from one player's point of view, there are 21!/(7!)³ = 399,072,960 ≈ 4 × 10⁸ ways the unseen tiles could be divided among the two opponents and the out-of-play pile. That is far too many to consider one by one on every move.

**The out-of-play tiles make inference subtle.** If a tile has not been played and is not in your hand, it may be with an opponent *or* sitting unused in the set-aside pile. A pass tells you an opponent holds none of a number, but not where those tiles are. Good players reason about this constantly, for example judging whether a number is "dead" because its remaining tiles are probably out of play.

**It is multi-agent and not zero-sum between pairs.** With three independent players, the game is not a simple two-player zero-sum game. Minimax, as taught for two players, does not directly apply. A move that hurts one opponent may help the other, and temporary "alliances" against the leader emerge naturally.

**Information leaks constantly.** When a player passes on an open end showing 4, they hold no tile containing a 4. When a player chooses a particular tile, it hints at what they are keeping.

## 5. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**Modelling the game**
- What exactly is the state, and what does each player observe? How do you represent what a player *believes* about the unseen tiles?
- Three players, each for themselves: which of the game-playing ideas from the course still apply, and which break? What is a sensible notion of an "opponent" when there are two?

**Reasoning about hidden tiles**
- What can you conclude for certain from a pass or a play, and what can you only conclude probabilistically?
- How do you account for the 7 tiles that are never played? When is a number "dead"?
- Should your agent assume opponents play randomly, greedily, or like strong humans? How much does that assumption matter?

**Choosing moves**
- Search over a belief is expensive. How will you trade off the quality of a decision against thinking time?
- What do strong Guyanese players do that a naive agent would miss? Can you capture that knowledge, or learn it?

**Knowing whether you are good**
- Luck dominates individual hands. How will you design experiments so that differences in win rate are real?
- What baselines would convince a sceptical reader, and a sceptical domino player?

*Course topics you might draw on:* adversarial and multi-player search, expectimax, constraint satisfaction, Bayesian inference, sampling and Monte Carlo methods, reinforcement learning.

## 6. Data and tools

| Resource | Use | Link |
|---|---|---|
| OpenSpiel (Apache 2.0) | Game framework with reference dominoes games, MCTS, RL algorithms | [openspiel.readthedocs.io](https://openspiel.readthedocs.io/en/latest/games.html) |
| Caribbean variants | Background on related rule sets (not the Guyanese three-hand game) | [pagat.com: Caribbean Dominoes](https://www.pagat.com/domino/line/caribbean.html) |
| Your own simulator | Self-play data: millions of hands are cheap to generate | — |
| Human games (optional) | Record games with local players or a club for evaluation | Contact a dominoes club; obtain consent |

No external dataset is required: the simulator generates all the data you need.

## 7. What success could look like

An agent that beats sensible baselines by a statistically clear margin, an honest analysis of *why* it wins or loses, and ideally a credible showing against experienced human players. How you measure this is part of your proposal.

## 8. Ethics

This project has low risk. If you record human games, obtain informed consent and anonymize players. Avoid any gambling application.

## 9. Key references

1. Cowling, P. I., Powley, E. J., & Whitehouse, D. (2012). Information Set Monte Carlo Tree Search. *IEEE Transactions on Computational Intelligence and AI in Games*, 4(2). https://doi.org/10.1109/tciaig.2012.2200894
2. Long, J., Sturtevant, N., Buro, M., & Furtak, T. (2010). Understanding the Success of Perfect Information Monte Carlo Sampling in Game Tree Search. *AAAI 2010*. https://doi.org/10.1609/aaai.v24i1.7562
3. Whitehouse, D., Powley, E., & Cowling, P. (2011). Determinization and information set Monte Carlo Tree Search for the card game Dou Di Zhu. *IEEE CIG 2011*. https://doi.org/10.1109/cig.2011.6031993
4. Korf, R. E. (1991). Multi-player alpha-beta pruning. *Artificial Intelligence*, 48(1), 99–111. https://doi.org/10.1016/0004-3702(91)90082-U
5. Lanctot, M., et al. OpenSpiel: A Framework for Reinforcement Learning in Games. https://github.com/google-deepmind/open_spiel
6. Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach* (4th ed.), Ch. 5 (games, including multi-player games) and Ch. 13–14 (probabilistic reasoning).
