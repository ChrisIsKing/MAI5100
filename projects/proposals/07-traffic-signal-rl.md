# Project 7: Reinforcement Learning for Adaptive Traffic Signal Control in Georgetown

**Type:** Applied · **Course topics:** MDPs, reinforcement learning (Q-learning, approximate/deep RL), multi-agent systems, search/optimization baselines · **Suggested group size:** 3–5

## 1. Summary

Traffic congestion in and around Georgetown has grown rapidly along with Guyana's economy, and many signalized intersections run fixed timing plans that ignore how many vehicles are actually waiting. Groups will explore whether **AI-controlled traffic signals** could do better, using simulation of real Georgetown roads. Which intersections, what data, and which control methods are up to your group.

## 2. Motivation

- **Rapid growth in vehicles.** The Guyana Revenue Authority's "AH" licence-plate series of 9,999 numbers was used up between 14 June and mid-October 2024, so GRA began the "AJ" series. That is roughly **2,500 new vehicle registrations per month** ([Kaieteur News, 25 Oct 2024](https://kaieteurnewsonline.com/2024/10/25/gra-begins-registration-of-motor-vehicles-in-aj-series/)).
- **Roads alone won't fix it.** In June 2026, a Caribbean Development Bank official warned that road expansion alone will not ease congestion in the Caribbean, and pointed to smarter traffic management such as **adaptive traffic signals** and real-time data ([Demerara Waves, 5 Jun 2026](https://demerarawaves.com/2026/06/05/road-expansion-alone-will-not-ease-traffic-congestion-in-caribbean-cdb-official/)).
- **Safety.** PAHO reports slow progress in reducing road deaths in the Americas, with about 145,000 deaths in 2021 and a rising mortality rate in the Caribbean ([Kaieteur News, 7 Feb 2025](https://kaieteurnewsonline.com/2025/02/07/new-paho-report-on-road-safety-highlights-slow-progress-in-reducing-traffic-deaths/)). Smoother, more predictable signal timing can reduce risky behaviour such as red-light running.
- **AI already does this in practice.** Google's Project Green Light uses AI to recommend signal-timing changes and reports **up to 30% fewer stops and up to 10% lower emissions** at intersections, across cities on several continents ([Google Research](https://sites.research.google/gr/greenlight/)).
- **Well studied, still open.** RL for traffic signal control is a large research area ([Wei et al., 2019 survey](https://arxiv.org/abs/1904.08117)), but transferring results from simulation to real intersections, especially in mixed traffic with minibuses, pedestrians, and informal stops, remains open.

## 3. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**Framing the problem**
- Which corridor or intersections would make a meaningful case study? What do you need to observe on the ground to model them properly?
- What should a signal controller optimize: total delay, queue length, throughput, emissions, fairness to side streets, pedestrian safety? These goals conflict; how will you balance them?

**Building a credible simulation**
- Where will demand data come from? How much field counting is enough?
- How will you check that the simulation behaves like the real road network, and what features of local traffic (minibuses stopping anywhere, pedestrians, informal parking) matter?

**Control**
- What should the controller observe, and what can it decide? How often?
- How do learned controllers compare with simpler adaptive rules? What would make a learned controller trustworthy?
- Does coordinating multiple intersections help, or is controlling each one independently enough?

**From simulation to reality**
- What would it take for results like yours to be piloted on a real road?

*Course topics you might draw on:* MDPs, reinforcement learning (tabular and approximate), multi-agent systems, search and optimization baselines.

## 4. Data and tools

| Resource | Use | Link / license |
|---|---|---|
| SUMO (Simulation of Urban MObility) | Microscopic traffic simulator | [sumo.dlr.de](https://sumo.dlr.de/docs/) · EPL-2.0 |
| sumo-rl | Gymnasium / PettingZoo environments for traffic signal RL | [GitHub](https://github.com/LucasAlegre/sumo-rl) · MIT |
| OpenStreetMap (Geofabrik Guyana extract) | Georgetown road network | [Geofabrik](https://download.geofabrik.de/south-america/guyana.html) · ODbL |
| Stable-Baselines3 | DQN / PPO implementations | [GitHub](https://github.com/DLR-RM/stable-baselines3) · MIT |
| Field counts (collected by the group) | Realistic demand | Phone video + manual counting |
| Ministry of Public Works / Traffic Department | Signal plans, traffic counts (if obtainable) | Request formally |

## 5. What success could look like

A calibrated simulation of real Georgetown roads, controllers compared fairly against strong non-learning baselines across varied traffic conditions, and an honest assessment of what would carry over to the real world. How you measure this is part of your proposal.

## 6. Ethics

Signal timing decides who waits: drivers vs. pedestrians, main roads vs. side streets, private cars vs. minibuses. Include pedestrian crossing time constraints. When counting traffic, do not record identifiable people or licence plates. Do not imply that results are ready for deployment without safety review by traffic engineers.

## 7. Key references

1. Lopez, P. A. et al. (2018). Microscopic Traffic Simulation using SUMO. *IEEE ITSC 2018*. https://sumo.dlr.de/docs/
2. Alegre, L. N. (2019). SUMO-RL. https://github.com/LucasAlegre/sumo-rl
3. Wei, H., Zheng, G., Gayah, V., & Li, Z. (2019). A Survey on Traffic Signal Control Methods. https://arxiv.org/abs/1904.08117
4. Varaiya, P. (2013). Max pressure control of a network of signalized intersections. *Transportation Research Part C*, 36, 177–195. https://doi.org/10.1016/j.trc.2013.08.014
5. Google Research. Project Green Light. https://sites.research.google/gr/greenlight/
6. Russell & Norvig, *AIMA* (4th ed.), Ch. 17 (MDPs), Ch. 22 (reinforcement learning).
