# Project 6: Can LLMs Plan? Benchmarking LLMs Against Classical AI Planners and Solvers

**Type:** Research · **Course topics:** search (uninformed, A*), heuristics, CSPs, classical planning, logic, LLM evaluation · **Suggested group size:** 3–5

## 1. Summary

Large language models are increasingly marketed as "agents" that can plan trips, schedule meetings, and solve puzzles. Classical AI algorithms (search, CSP solvers, planners) have solved many of these problems for decades, with guarantees. Groups will design a **rigorous study** of when LLMs can and cannot plan, how they compare with classical methods, and whether combining the two gives the best of both. The problems, models, and hypotheses you test are up to your group.

## 2. Motivation

The research literature gives a mixed and fast-changing picture:

- **Early LLMs could not plan.** On PlanBench, a benchmark built from International Planning Competition domains, earlier LLMs solved only a small fraction of Blocksworld problems. On "Mystery Blocksworld", the same problems with object and action names disguised, they solved about 0–4% ([Valmeekam et al., 2023](https://arxiv.org/abs/2206.10498); [2024](https://arxiv.org/abs/2409.13373)).
- **Reasoning models improved a lot, at a cost.** OpenAI's o1-preview solved **97.8%** of zero-shot Blocksworld problems (587/600) but only **52.8%** of Mystery Blocksworld and **23.6%** of longer problems needing 20–40-step plans. The classical planner Fast Downward solved **100%** with an average time of **0.265 s per instance**, versus about **40 s** for o1-preview, at a tiny fraction of the cost ([Valmeekam et al., 2024](https://arxiv.org/abs/2409.13373)).
- **Real-world planning is still hard.** On TravelPlanner, GPT-4 reached a final success rate of only **0.6%** at multi-constraint travel planning ([Xie et al., 2024](https://arxiv.org/abs/2402.01622)). On NATURAL PLAN, the best models solved about 31–35% of trip-planning tasks, and accuracy fell below 5% with 10 cities ([Zheng et al., 2024](https://arxiv.org/abs/2406.04520)).
- **Logic puzzles show a "curse of complexity".** ZebraLogic, a benchmark of logic-grid puzzles (CSPs), finds that LLM accuracy drops sharply as the search space grows, even for reasoning models ([Lin et al., 2025](https://arxiv.org/abs/2502.01100)).
- **Hybrids look promising.** LLM+P has the LLM translate a problem into PDDL and lets a classical planner solve it, producing optimal plans on most benchmark problems where LLMs alone fail ([Liu et al., 2023](https://arxiv.org/abs/2304.11477)). The "LLM-Modulo" framework argues that LLMs should generate candidate plans while external verifiers check them ([Kambhampati et al., 2024](https://arxiv.org/abs/2402.01817)).
- **Benchmark design matters.** Claims about reasoning models "collapsing" on Tower of Hanoi and River Crossing were partly disputed: some River Crossing instances were mathematically unsolvable, and output-length limits mattered ([arXiv 2507.01231](https://arxiv.org/abs/2507.01231)). Careful, verified evaluation is itself a contribution.

In HW0, you already compared search against an LLM on a small problem. This project scales that into a proper study.

## 3. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**What to test**
- Which problem families give the most insight? You need problems with a known correct answer, an automatic way to check solutions, and a way to dial difficulty up and down.
- Are LLMs reasoning, or recognizing familiar problems? How could you tell the difference?

**How to compare fairly**
- What does "better" mean: valid, optimal, fast, cheap, robust to rewording? How will you weigh these?
- How do you make sure LLMs and classical solvers receive the same information? How do you separate formatting failures from reasoning failures?
- How many instances, seeds, and prompts do you need before a difference is meaningful?

**Hybrids**
- Where could an LLM genuinely help a classical system (for example, by turning a natural-language request into a formal problem) and where could a classical system help an LLM (for example, by checking its answers)?
- What does a hybrid gain, and what does it cost?

**Practicalities**
- API costs and rate limits are real. How will you design experiments within a budget?
- Model versions change quickly. How will you make your conclusions durable rather than a snapshot of a leaderboard?

*Course topics you might draw on:* uninformed and informed search, heuristics, constraint satisfaction, classical planning, logic.

## 4. Data and tools

| Resource | Use | Link / license |
|---|---|---|
| PlanBench | Blocksworld and Mystery Blocksworld instances and evaluation code | [GitHub](https://github.com/karthikv792/LLMs-Planning) · see repo |
| Fast Downward | State-of-the-art classical planner | [fast-downward.org](https://www.fast-downward.org/) · GPL |
| pyperplan | Lightweight Python planner (good for teaching) | [GitHub](https://github.com/aibasel/pyperplan) · GPL |
| VAL | PDDL plan validator | [GitHub](https://github.com/KCL-Planning/VAL) |
| OR-Tools | CP-SAT and routing solvers | [developers.google.com/optimization](https://developers.google.com/optimization) · Apache 2.0 |
| ZebraLogic | Logic-grid puzzle benchmark | [arXiv 2502.01100](https://arxiv.org/abs/2502.01100) |
| OpenStreetMap | Real road network for route problems | [Geofabrik Guyana](https://download.geofabrik.de/south-america/guyana.html) · ODbL |
| Open-weight LLMs (via Ollama or Hugging Face) | Local, free LLM baselines | Various licenses |

> **Budget note:** API costs can add up. Estimate token usage early, use small instance sets for expensive models, and prefer open-weight models for large sweeps.

## 5. What success could look like

A reproducible benchmark with automatic verification; clear, statistically careful findings about how performance changes as problems get harder; and an evidence-based view on where LLMs, classical methods, or hybrids should be used. How you measure this is part of your proposal.

## 6. Ethics

Be honest and careful in claims, since public discussion of "AI reasoning" is often exaggerated in both directions. Report negative results. Respect API terms of service and the licences of benchmarks. Discuss the energy and cost implications of using a large model where a 0.3-second classical algorithm would do.

## 7. Key references

1. Valmeekam, K. et al. (2023). PlanBench: An Extensible Benchmark for Evaluating LLMs on Planning and Reasoning about Change. https://arxiv.org/abs/2206.10498
2. Valmeekam, K., Stechly, K., & Kambhampati, S. (2024). LLMs Still Can't Plan; Can LRMs? A Preliminary Evaluation of OpenAI's o1 on PlanBench. https://arxiv.org/abs/2409.13373
3. Kambhampati, S. et al. (2024). LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks. https://arxiv.org/abs/2402.01817
4. Liu, B. et al. (2023). LLM+P: Empowering Large Language Models with Optimal Planning Proficiency. https://arxiv.org/abs/2304.11477
5. Xie, J. et al. (2024). TravelPlanner: A Benchmark for Real-World Planning with Language Agents. https://arxiv.org/abs/2402.01622
6. Zheng, H. S. et al. (2024). NATURAL PLAN: Benchmarking LLMs on Natural Language Planning. https://arxiv.org/abs/2406.04520
7. Lin, B. Y. et al. (2025). ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning. https://arxiv.org/abs/2502.01100
8. Russell & Norvig, *AIMA* (4th ed.), Ch. 3 (search), Ch. 6 (CSPs), Ch. 11 (planning).
