# Project 4: Fair Load Shedding and Generation Dispatch for Guyana's Grid

**Type:** Applied · **Course topics:** constraint satisfaction, local search, optimization, MDPs, probabilistic reasoning · **Suggested group size:** 3–5

## 1. Summary

When electricity demand exceeds available generation, a utility must cut power to some customers (*load shedding*). Done badly, the same communities lose power again and again, critical services go dark, and schedules change without warning. Groups will explore how AI can make shortages **fairer and better managed**: deciding who is shed and when, and/or which generators to run under uncertainty. The project is grounded in Guyana's current electricity crisis.

## 2. Motivation

Guyana's electricity demand has more than doubled in seven years, and supply has struggled to keep up.

- **Demand outpacing supply.** On 3 December 2026, President Irfaan Ali stated that available generating capacity grew from **162 MW in 2019 to 287 MW in 2026** (about +77.5%), while **peak demand rose from 132.93 MW to 276.55 MW** (about +108%). That leaves a thin margin, and any breakdown means outages ([Kaieteur News, 4 Dec 2026](https://kaieteurnewsonline.com/2026/12/04/govt-scrambling-to-add-26mw-as-blackouts-plague-country/)).
- **Persistent blackouts.** The same report describes "persistent power outages" and "blackouts [that] become increasingly frequent", with the government "scrambling to install an additional 26 megawatts" before Christmas 2026.
- **Ageing infrastructure.** Several generating units are about 30 years old, and parts of the 69 kV transmission network and its substations are about 51 years old. The distribution network has over 7,534 km of lines and feeders (same source).
- **Recurring load shedding.** In April 2024, GPL reported generating capacity of 178 MW against a peak demand of 180 MW, meaning load shedding until additional generators and a power ship came online. GPL's customer base grew from about 140,000 in 2008 to over 227,000 in 2024, and peak demand from 73.5 MW to 186.4 MW over that period ([Stabroek News, 28 Apr 2024](https://www.stabroeknews.com/2024/04/28/news/guyana/gpl-fell-below-peak-demand-because-generators-broke-down-patterson/)). GPL has published load-shedding schedules during past shortages ([Stabroek News, 5 Jun 2019](https://www.stabroeknews.com/2019/06/05/photos/todays-gpls-load-shedding-guide/)).
- **Oil-dependent generation.** About 96% of Guyana's electricity comes from oil ([Our World in Data, 2024](https://ourworldindata.org/grapher/share-elec-by-source?country=~GUY)), so every MWh generated inefficiently is expensive.
- **Relief is delayed.** The 300 MW gas-fired Wales power plant (part of the US$759 million gas-to-energy project) was 68.3% complete in October 2025 after a 14-month delay to stabilise the soil ([Demerara Waves, 15 Oct 2025](https://demerarawaves.com/2025/10/15/wales-gas-to-energy-power-plant-is-68-3-percent-complete-after-14-month-delay-due-to-soil-stabilisation/)), and as of December 2026 it had missed another deadline (Kaieteur News, above).

Until new capacity arrives, *how* shortages are shared matters enormously. This is a classic AI problem: allocate a scarce resource under hard constraints, with fairness and uncertainty.

## 3. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**Fairness**
- What does a "fair" outage schedule mean? Equal hours per customer, per feeder, or per household? Should evening outages count more than midday ones? Who should never be shed?
- How would you measure fairness, and how would you present the trade-off between fairness and other goals (unserved energy, number of switching operations)?

**Constraints and scale**
- What are the hard rules a schedule must obey, and which are preferences?
- How large is a realistic problem (feeders × time slots)? Which methods still work at that size?

**Uncertainty**
- Generators break down and demand varies. Should a schedule be fixed in advance or adapted daily? What is the value of planning for breakdowns rather than reacting to them?
- How should generation decisions (which units to run, how much reserve to keep) interact with shedding decisions?

**Realism**
- Feeder-level data is not public. How will you build a model that is credible, calibrated to published figures, and honest about its assumptions?
- How sensitive are your conclusions to those assumptions?

*Course topics you might draw on:* constraint satisfaction, local search and optimization, MDPs, probabilistic reasoning.

## 4. Data and tools

| Resource | Use | Link / notes |
|---|---|---|
| Published capacity and demand figures | Calibrate the model | [Kaieteur News, 4 Dec 2026](https://kaieteurnewsonline.com/2026/12/04/govt-scrambling-to-add-26mw-as-blackouts-plague-country/); [Stabroek News, 28 Apr 2024](https://www.stabroeknews.com/2024/04/28/news/guyana/gpl-fell-below-peak-demand-because-generators-broke-down-patterson/) |
| Our World in Data (Guyana electricity) | Generation mix and totals | [ourworldindata.org](https://ourworldindata.org/grapher/share-elec-by-source?country=~GUY) |
| GPL and Public Utilities Commission reports | Development plans, reliability data, tariffs | GPL website and PUC filings (availability varies) |
| OpenStreetMap | Approximate locations of substations and power lines | [Geofabrik Guyana](https://download.geofabrik.de/south-america/guyana.html) |
| OR-Tools CP-SAT | Reference CSP / optimization solver | [developers.google.com/optimization](https://developers.google.com/optimization) |
| pandapower / PyPSA (optional) | Power-flow realism | Open source |

## 5. What success could look like

A transparent, calibrated model; schedules or policies that are measurably fairer or more efficient than naive approaches; and a clear discussion of the value judgements behind your definition of fairness. How you measure this is part of your proposal.

## 6. Ethics

Outage schedules decide who goes without electricity. Fairness definitions are value judgements: customer-weighted, feeder-weighted, or prioritizing vulnerable households give different answers. Present several and discuss the trade-offs. Consider medically dependent customers and small businesses. Avoid implying that your model reflects GPL's actual operations.

## 7. Key references

1. Kaieteur News (4 Dec 2026). Govt. scrambling to add 26MW as blackouts plague country. https://kaieteurnewsonline.com/2026/12/04/govt-scrambling-to-add-26mw-as-blackouts-plague-country/
2. Jain, R., Chiu, D., & Hawe, W. (1984). A Quantitative Measure of Fairness and Discrimination for Resource Allocation in Shared Computer Systems. DEC Research Report TR-301. https://arxiv.org/abs/cs/9809099
3. Fair Allocation Based Soft Load Shedding (2020). https://arxiv.org/abs/2002.00451
4. Equity-aware Load Shedding Optimization (2024). https://arxiv.org/abs/2406.17877
5. Russell & Norvig, *AIMA* (4th ed.), Ch. 4 (local search), Ch. 6 (CSPs), Ch. 17 (MDPs).
