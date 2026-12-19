# MAI5100: Fundamentals of Artificial Intelligence @ UG

Graduate-level introduction to AI: intelligent agents, search, constraint satisfaction, adversarial search, decision making under uncertainty, reinforcement learning, probabilistic reasoning, and machine learning.

| **Info** | **Details** |
|---|---|
| **Course Code** | MAI5100 |
| **Iteration** | 2 (2026/2027) |
| **Modality** | Online (Zoom) |
| **Live sessions** | Saturdays, 10:00 AM - 2:00 PM Guyana time (UTC-4), from Nov 21. Earlier sessions ran 9:00 AM - 1:00 PM |
| **Dates** | Sat 24-Oct-2026 to Sat 20-Feb-2027 (no class Nov 7, Nov 14, Dec 26, Jan 2) |
| **Course Instructor** | [Dr. Christopher Clarke](https://csclarke.com/) |
| **Pre-requisites** | Basic to intermediate math, Python programming |
| **Textbook** | *Artificial Intelligence: A Modern Approach* (4th ed.), Russell & Norvig |

## Repository layout

| Path | Contents |
|---|---|
| [lectures/](lectures/) | Slides for this iteration, one folder per week  |
| [archive/2025/](archive/2025/) | Frozen material from the first iteration (slides, homeworks, midterm, old syllabus) |
| [hw/](hw/) | Homeworks for this iteration (added as released) |

## Midterm: Saturday 19 December 2026

> **The midterm is on Moodle: [MAI 5100 Midterm](https://moodle.uog.edu.gy/course/view.php?id=4752)**

- **Opens:** Saturday 19 December, **9:00 AM** Guyana time. **Due:** Saturday 19 December, **2:00 PM** Guyana time.
- You may start any time after 9:00 AM. Allow about **2.5 hours**, and make sure your submission is uploaded by **2:00 PM at the latest**. Late submissions are not accepted.
- **Coverage:** weeks 1–6 (search, heuristics, CSPs, local search, games, expectimax, utilities, and MDPs). Reinforcement learning is not examined.
- **Answers must be handwritten** (on paper, or handwritten on a tablet). Put your name and USI on every page, scan or photograph all pages into **one PDF**, and upload it to Moodle.
- **Open notes:** your own notes and the course materials are allowed. Other people, websites, and AI tools are not.
- **Questions during the exam:** Dr. Clarke will be on the usual class Zoom from **9:00 to 11:00 AM** Guyana time to answer questions.
- If you have trouble uploading, email your PDF to christopher.clarke@uog.edu.gy before 2:00 PM.

## Homeworks

| Homework | Topics | Released | Due |
|---|---|---|---|
| [HW0: Search](hw/hw0/) | Uninformed and informed search, heuristics, route planning in Guyana, search vs. LLMs | Oct 31 | Nov 28 |
| [HW1: CSPs and Adversarial Search](hw/hw1/) | Multi-agent Pac-Man, a CSP solver built from scratch, UG exam timetabling, written problems | Nov 28 | Wed Dec 16 |
| [HW2: MDPs and Reinforcement Learning](hw/hw2/) | Value iteration and Q-learning for Gridworld and Pac-Man, managing the East Demerara Water Conservancy as an MDP, written problems | Dec 19 | Wed Jan 13 |

## Schedule

The schedule may be adjusted as the course proceeds; changes will be announced by email and Slack.

| Week | Date | Topic | Materials |
|---:|---|---|---|
| 1 | Oct 24 | Introduction, history, intelligent agents | [Slides](lectures/week01/) |
| 2 | Oct 31 | Intelligent agents; problem solving by search: uninformed search | [Slides](lectures/week02/) |
| | Nov 7 | *No class* | |
| | Nov 14 | *Class cancelled (instructor illness).* Week 3 slides posted for self-study | |
| 3 | Nov 21 | Informed search: heuristics, A* | [Slides](lectures/week03/) |
| 4 | Nov 28 | Constraint satisfaction problems; local search | [Slides](lectures/week04/) |
| 5 | Dec 5 | Adversarial search; expectimax and utilities | [Slides](lectures/week05/) |
| 6 | Dec 12 | Course project; MDPs; reinforcement learning | [Slides](lectures/week06/) |
| 7 | Dec 19 | **Midterm** (on Moodle, 9:00 AM – 2:00 PM) | [Midterm on Moodle](https://moodle.uog.edu.gy/course/view.php?id=4752) |
| | Dec 26 | *No class (holiday)* | |
| | Jan 2 | *No class (holiday)* | |
| 8 | Jan 9 | Reinforcement learning II: exploration and approximate Q-learning; probability and Bayes' rule; project proposal pitches | [Slides](lectures/week08/) (posted early for HW2) |
| 9 | Jan 16 | Bayes nets: representation and independence | |
| 10 | Jan 23 | Bayes nets: inference | |
| 11 | Jan 30 | Markov models and HMMs | |
| 12 | Feb 6 | Decision networks; machine learning basics | |
| 13 | Feb 13 | Machine learning: classification | |
| 14 | Feb 20 | Project presentations | |

## Assessment

| **Component** | **Weight** |
|---|---|
| Homeworks | 30% |
| Participation | 5% |
| Mid-term exam | 20% |
| Project | 40% |

Grades: A 80-100, B 70-79, C 60-69, F below 60. Assignments are submitted as pull requests to this repository by 11:59 PM Guyana time on the due date.

## Late policy

- Each student has **4 late days** for the whole semester, starting with HW1. Use them on any homework without asking, for example 1 day on one homework and 3 on another.
- A late day is any part of a 24-hour period after the deadline. Submitting at 12:30 AM the next morning uses 1 late day.
- Lateness is measured by your **last push to the pull request**, as recorded by GitHub. Pushing after the deadline uses late days, even if you opened the pull request on time.
- Once your late days are used up, you lose **10% of that homework's points for each day late**. Homeworks more than **3 days** past the deadline (counting any late days used) are not accepted.
- Write the number of late days you are using in your pull request description.
- Late days apply to **homeworks only**. Project deadlines, presentations, and the midterm are firm.
- HW0 is exempt: no late days are counted for it.
- For illness or emergencies, email the instructor as soon as you can. Extensions for documented circumstances do not use late days.

## Course project

The project is done in groups and is worth 40% of the grade. See [projects/](projects/README.md) for the format, milestones, and rubric, as well as eight suggested project proposals. Groups may also propose their own project for approval by **Thursday 31 December 2026**.

## Generative AI policy

Generative AI may be used as a collaborator and must be acknowledged. You are responsible for everything you submit; copying output you do not understand is an academic violation.

## Acknowledgements

Course content and the Pacman-based homeworks are adapted from the UC Berkeley [CS 188](https://inst.eecs.berkeley.edu/~cs188/) materials (DeNero, Klein, Abbeel, and others).
