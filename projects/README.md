# MAI 5100 Course Project

The course project is worth **40%** of your final grade. You will work in a group to apply the techniques from this course to a real problem, run real experiments, and communicate what you found.

## Groups

- The class will form **at most 5 groups**. Group sizes will be balanced once enrolment is final.
- Each group submits one proposal, one codebase, one report, and one presentation.
- Every member must contribute meaningfully. Your Git history and a short contribution statement in the final report are used to confirm this.

## Choosing a project

You have two options.

1. **Pick one of the suggested projects** in [proposals/](proposals/). Each one describes the problem and why it matters, background data, guiding questions, and relevant datasets and tools. They deliberately do **not** prescribe a method: your group is expected to think the problem through, decide how to formulate and approach it, and set out your own plan, evaluation, timeline, and risks in your proposal. You may adapt the scope with approval.
2. **Propose your own project.** Write a 2–3 page proposal covering the problem, motivation, data, intended approach, and evaluation and email it to christopher.clarke@uog.edu.gy **by Thursday, 31 December 2026, 11:59 PM Guyana time**. Self-proposed projects must be approved before you start.

No two groups may work on the same suggested project. Topics are assigned first come, first served once your group is registered.

### Suggested projects

| # | Project | Possibly relevant topics | Type |
|---:|---|---|---|
| 1 | [Guyanese Three-Hand Dominoes Agent](proposals/01-dominoes-agent.md) | Games, imperfect information, probabilistic inference | Applied / research |
| 2 | [Flood Risk and Response Planning for Coastal Guyana](proposals/02-flood-risk-response.md) | Probabilistic reasoning, planning under uncertainty | Applied |
| 3 | [Medical Supply Logistics for the Hinterland](proposals/03-hinterland-medical-logistics.md) | Search, CSPs, decisions under uncertainty | Applied |
| 4 | [Fair Load Shedding and Dispatch for the National Grid](proposals/04-fair-load-shedding.md) | CSPs, optimization, decisions under uncertainty | Applied |
| 5 | [Language Tools for Guyanese Creolese](proposals/05-creolese-nlp.md) | Probabilistic models of language, ML | Research |
| 6 | [LLM Agents vs. Classical Planners](proposals/06-llm-vs-classical-planners.md) | Search, CSPs, planning, LLM evaluation | Research |
| 7 | [Adaptive Traffic Signal Control for Georgetown](proposals/07-traffic-signal-rl.md) | MDPs, reinforcement learning | Applied |
| 8 | [Rice Disease Diagnosis for Guyanese Farmers](proposals/08-rice-disease-diagnosis.md) | Bayes nets, decision theory, ML | Applied |

## Requirements for every project

These apply to suggested and self-proposed projects alike.

1. **At least two techniques from this course.** For example: search + MDPs, CSPs + local search, Bayes nets + HMMs. You must explain *why* each technique fits your problem.
2. **A clear AI problem statement.** Define states, actions, observations, objectives, or probabilistic structure precisely, in the language we use in class.
3. **Baselines.** Compare your approach against at least one simple baseline (random, greedy, rule-based, or a published result).
4. **Quantitative evaluation.** Report metrics appropriate to the problem (accuracy, cost, win rate, regret, delay, fairness, runtime) with enough runs or data to support your conclusions.
5. **No pure API wrapping.** You may use libraries and pre-trained models, but the core AI method must be yours: implemented, adapted, or substantially extended. Calling an LLM API and reporting what it says is not a project.
6. **Reproducibility.** Code in a Git repository with a README explaining how to set up, run, and reproduce every table and figure.
7. **Ethics and limitations.** Discuss who could benefit or be harmed, data and privacy concerns, bias, and the limits of your model.
8. **Generative AI log.** As with the homeworks, you may use generative AI as a collaborator, but you must log how you used it.

## Milestones and deliverables

| Date | Deliverable | Weight (of 40%) |
|---|---|---:|
| Sat 19 Dec 2026 | Groups registered (names and preferred projects, ranked) | — |
| Thu 31 Dec 2026 | Deadline for self-proposed projects | — |
| Sat 9 Jan 2027 | **Proposal**: 2–3 pages + 5-minute pitch in class | 5% |
| Sat 30 Jan 2027 | **Progress check-in**: working baseline, first results, 1-page update | 5% |
| Sat 20 Feb 2027 | **Final presentation** (15 minutes + questions) | 10% |
| Sat 20 Feb 2027 | **Final report** (6–8 pages) and **code repository** | 20% |

Deadlines are 11:59 PM Guyana time unless stated otherwise.

### Proposal (9 January)

Two to three pages covering: problem and motivation, formal problem formulation, techniques you will use and why, data sources (confirm you have access), evaluation plan and baselines, a week-by-week plan, and the role of each member.

### Progress check-in (30 January)

A one-page update and a short demo: data loaded, a baseline running end to end, first results, and any changes of plan.

### Final report (20 February)

Six to eight pages in a conference-paper style: abstract, introduction, related work, problem formulation, methods, experimental setup, results, discussion, ethics and limitations, conclusion, and a contribution statement for each member.

### Final presentation (20 February)

Fifteen minutes plus questions. Every member presents. Include a live demo or recorded video where possible.

## Grading rubric (final report and code)

| Criterion | Weight |
|---|---:|
| Problem formulation: precise, appropriate use of course concepts | 20% |
| Technical quality: correct, non-trivial implementation of at least two techniques | 25% |
| Experiments: baselines, metrics, enough data, honest analysis | 25% |
| Insight: discussion of results, failure cases, limitations, ethics | 15% |
| Communication and reproducibility: report clarity, code quality, README | 15% |

## Submission

Submit as a pull request to this repository, in a folder `projects/submissions/<group_name>/` containing your report (PDF), slides, and either your code or a link to your group's public repository. Large datasets should be linked, not committed.

## Questions

Ask in Slack or email christopher.clarke@uog.edu.gy. Talk to me early if you are unsure whether a project idea is suitable.
