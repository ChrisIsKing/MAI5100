# Project 8: AI-Assisted Rice Disease and Pest Diagnosis for Guyanese Farmers

**Type:** Applied · **Course topics:** Bayesian networks, probabilistic inference, decision theory (value of information), machine learning (Naive Bayes, logistic regression, neural networks / transfer learning) · **Suggested group size:** 3–5

## 1. Summary

Rice is one of Guyana's most important crops and a major export. Diseases and pests can destroy a large share of a farmer's yield, so quick, accurate diagnosis matters. Groups will explore how AI can **help farmers and extension officers diagnose crop problems**, combining what can be seen in a photo with what is known about the field and weather. How you model diagnosis and what you build are up to your group.

## 2. Motivation

- **Scale of the industry.** Guyana targeted **820,000 tonnes** of rice in 2026, up from a target of 710,000 t in 2024 and a forecast of 750,000 t in 2025 ([Demerara Waves, 6 Aug 2024](https://demerarawaves.com/2024/08/06/rice-industry-gets-drone-technology-to-improve-efficiency/); [Demerara Waves, 7 Jul 2026](https://demerarawaves.com/2026/07/07/guyana-searching-aggressively-for-new-rice-markets/)).
- **Squeezed margins.** In 2026, low world prices meant millers were paying farmers about **GY$2,500 per bag** of paddy, down from GY$4,000 in 2023, and the government provided GY$2.763 billion in price support ([Demerara Waves, 7 Jul 2026](https://demerarawaves.com/2026/07/07/guyana-searching-aggressively-for-new-rice-markets/)). With prices this low, avoiding crop losses matters even more.
- **Technology adoption is already under way.** In 2024, the Guyana Rice Development Board (GRDB), with FAO and China, launched a US$165,000 project to use **drones and GIS** to map rice plots and assess fields' susceptibility to **paddy bugs**, training 350 farmers across Regions 2, 3, 5, and 6 (Demerara Waves, 6 Aug 2024). A phone-based diagnostic tool fits naturally alongside this.
- **AI works well on rice leaves, in the lab.** The Paddy Doctor dataset contains **16,225 annotated images** across 13 classes (12 diseases and pests plus healthy leaves), and a ResNet34 model reached an **F1 score of 97.5%** ([Petchiammal et al., 2022](https://arxiv.org/abs/2205.11108)). Such results often drop sharply on photos taken in different fields, lighting, and rice varieties. Testing that *generalization gap* on Guyanese photos is a real research question.
- **Why add a Bayes net?** Many problems (pest damage, nutrient deficiency, water stress) are hard to tell apart from one photo. Extension officers reason from the *context*: weather, crop stage, recent fertilizer use, what neighbours are seeing. A Bayes net captures that expert reasoning explicitly, handles missing information, and can explain *why* it reached a diagnosis.

## 3. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**Understanding diagnosis**
- How do extension officers actually diagnose rice problems? Which symptoms, field conditions, and weather patterns matter, and which problems are easily confused?
- What can a photo tell you, and what can it not? When is context (crop stage, recent rain, fertilizer use) essential?

**Combining knowledge and data**
- How could expert knowledge and learned models be combined into a single diagnosis? How should uncertainty be represented and shown to the user?
- If the system could ask the farmer one more question, which one should it ask?

**Generalization**
- Public datasets come from other countries, varieties, and lighting conditions. How well would a model trained on them work in a Guyanese field, and how could you find out?
- What local data could you realistically collect, and how would you label it reliably?

**Use in the field**
- Many rice-growing areas have limited connectivity. What constraints does that place on your design?
- What would make a farmer trust, or distrust, the tool's advice?

*Course topics you might draw on:* Bayesian networks and inference, decision theory and value of information, Naive Bayes and logistic regression, neural networks and transfer learning.

## 4. Data and tools

| Resource | Use | Link / license |
|---|---|---|
| Paddy Doctor | 16,225 labelled rice leaf images, 13 classes | [arXiv 2205.11108](https://arxiv.org/abs/2205.11108); [Kaggle competition](https://www.kaggle.com/competitions/paddy-disease-classification) · see Kaggle terms |
| UCI Rice Leaf Diseases | Small dataset for cross-dataset testing | [UCI ML Repository #486](https://archive.ics.uci.edu/dataset/486/rice+leaf+diseases) |
| IRRI Rice Knowledge Bank | Symptoms and conditions favouring each disease | [knowledgebank.irri.org](http://www.knowledgebank.irri.org/) |
| pgmpy | Bayesian network modelling and inference | [pgmpy.org](https://pgmpy.org/) · MIT |
| PyTorch / torchvision, timm | CNNs and pretrained models | Open source |
| NASA POWER / CHIRPS | Weather (humidity, rainfall) for context variables | [power.larc.nasa.gov](https://power.larc.nasa.gov/) |
| GRDB extension services | Local expertise and field access (if partnership is established) | Contact via GRDB |

## 5. What success could look like

A diagnostic approach evaluated honestly, including on data unlike its training data; clear evidence of whether combining context with images helps; and a design that respects the realities of farming in Guyana. How you measure this is part of your proposal.

## 6. Ethics

A wrong diagnosis can lead to unnecessary pesticide use (cost, health, environment) or to missed treatment (crop loss). Show uncertainty, recommend confirmation by extension officers for serious cases, and never present the tool as a replacement for expert advice. Get informed consent for field photos and farmer interviews, and respect farmers' data.

## 7. Key references

1. Petchiammal, A., Kiruba, B. S., Murugan, D., & Pandarasamy, A. (2022). Paddy Doctor: A Visual Image Dataset for Automated Paddy Disease Classification and Benchmarking. https://arxiv.org/abs/2205.11108
2. Demerara Waves (6 Aug 2024). Rice industry gets drone technology to improve efficiency. https://demerarawaves.com/2024/08/06/rice-industry-gets-drone-technology-to-improve-efficiency/
3. Demerara Waves (7 Jul 2026). Guyana searching "aggressively" for new rice markets. https://demerarawaves.com/2026/07/07/guyana-searching-aggressively-for-new-rice-markets/
4. Koller, D. & Friedman, N. (2009). *Probabilistic Graphical Models: Principles and Techniques*. MIT Press.
5. Russell & Norvig, *AIMA* (4th ed.), Ch. 12–13 (probability, Bayes nets), Ch. 16 (decisions, value of information), Ch. 21 (deep learning).
