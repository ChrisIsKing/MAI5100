# Project 5: Language Technology for Guyanese Creolese

**Type:** Research / applied · **Course topics:** probabilistic reasoning, Naive Bayes, hidden Markov models, noisy-channel models, machine learning, LLM evaluation · **Suggested group size:** 3–5

## 1. Summary

Guyanese Creolese (Creolese) is the everyday language of most Guyanese, yet it has almost no language technology support. Groups will explore which **core language tools** Creolese needs most and how far the probabilistic models from this course can go with very little data, compared with modern pretrained models and LLMs. Which tasks you tackle and how you approach them are up to your group.

## 2. Motivation

- **Many speakers, few tools.** Creolese is the mother tongue of most of Guyana's population of over 700,000 people, yet it is a low-resource language with very little digital data or NLP tooling ([Clarke et al., 2024](https://arxiv.org/abs/2405.03832)).
- **No consistent spelling.** Creolese has a phonemic writing system, the Cave/GLU orthography developed by linguists, but most people write it informally and inconsistently online (for example, *dem / dehm / them*, *pickney / pikni*). The GuyLingo authors note that web sources use inconsistent spelling, which makes data collection and modelling hard (same source).
- **Current models struggle.** In the GuyLingo benchmark, the best English→Creolese system reached a BLEU score of only 12.11 (BART-large), and the best Creolese→English system 30.24 (GPT-4, few-shot). BLEU measures overlap with a reference translation on a 0–100 scale, so these scores are far below what high-resource language pairs achieve (same source).
- **A wider Caribbean problem.** CreoleVal ([Lent et al., 2023](https://arxiv.org/abs/2310.19567)) gathers benchmarks for up to 28 creole languages across 8 tasks and finds that creoles are badly under-served. For speech, current recognition systems "perform poorly" on Jamaican Patois music; researchers had to hand-transcribe more than 40 hours of audio to fine-tune Whisper ([Madden et al., 2025](https://arxiv.org/abs/2507.16834)).
- **Real uses.** Government health messaging, education materials, chatbots for public services, and social-media monitoring during emergencies all need tools that understand how Guyanese actually write.

Basic building blocks such as language ID and spelling normalization come first in any NLP pipeline. They are also small enough to build with the probabilistic tools from this course.

## 3. Questions to explore

These questions are meant to guide your thinking, not to define your project. A strong proposal will take a position on several of them, justify its choices, and probably raise questions of its own.

**Choosing the problem**
- Which basic tools would unlock the most for Creolese: telling Creolese from English (including code-switched text), normalizing informal spellings, tagging parts of speech, translation, or something else?
- Who would use the tool, and for what (public messaging, education, social-media analysis)?

**Data**
- What data exists (GuyLingo and related corpora), and what would you need to collect or annotate yourselves? How will you ensure annotation quality when annotators disagree?
- What counts as a "correct" spelling when there is no single agreed standard in everyday use?

**Methods**
- What can simple probabilistic models learn from a few thousand sentences? Where do they fail?
- When are large pretrained models or LLMs worth their cost, and what kinds of errors do they make on Creolese grammar (for example, verb markers such as *a*, *bin*, *go*, *doz*)?
- Does improving one tool (say, spelling normalization) help another (say, translation)?

*Course topics you might draw on:* probability and Bayes' rule, Naive Bayes, n-gram language models, hidden Markov models and Viterbi decoding, noisy-channel models, machine learning, LLM evaluation.

## 4. Data and tools

| Resource | Use | Link / license |
|---|---|---|
| GuyLingo corpus (Caribbean-Creole-Languages-Translation) | Parallel Creolese–English sentences (2,210 train / 301 test lines in JSONL) | [GitHub](https://github.com/ChrisIsKing/Caribbean-Creole-Languages-Translation) · MIT |
| GuyLingo translation models | Downstream translation baselines | [Hugging Face: daynauth](https://huggingface.co/daynauth) |
| CreoleVal | Related creole benchmarks and data | [GitHub](https://github.com/hclent/CreoleVal) |
| JamPatoisNLI | Jamaican Patois NLI; a related Caribbean creole | [arXiv 2212.03419](https://arxiv.org/abs/2212.03419) |
| NLTK / scikit-learn / Hugging Face | Tokenization, baselines, fine-tuning | Open source |

> The Guyanese Languages Unit at the University of Guyana works on Creolese and its orthography. Groups are encouraged to consult it on annotation guidelines.

## 5. What success could look like

Clean, documented data; a fair comparison of classical and modern methods with honest error analysis; and evidence about how well each approach performs as data grows. How you measure this is part of your proposal.

## 6. Ethics

Creolese has long been stigmatized as "broken English". Present it as a full language with its own grammar. Get consent before using personal text, anonymize social-media data, and do not redistribute scraped content. Be careful that tools do not become instruments for "correcting" speakers. Credit linguists and community sources.

## 7. Key references

1. Clarke, C., Daynauth, R., Wilkinson, C., Devonish, H., & Mars, J. (2024). GuyLingo: The Republic of Guyana Creole Corpora. *NAACL 2024*. https://arxiv.org/abs/2405.03832
2. Lent, H. et al. (2023). CreoleVal: Multilingual Multitask Benchmarks for Creoles. https://arxiv.org/abs/2310.19567
3. Armstrong, R., Hewitt, J., & Manning, C. (2022). JamPatoisNLI: A Jamaican Patois Natural Language Inference Dataset. https://arxiv.org/abs/2212.03419
4. Jurafsky, D. & Martin, J. H. *Speech and Language Processing* (3rd ed. draft), chapters on n-gram LMs, Naive Bayes, HMMs/POS tagging, and spelling correction. https://web.stanford.edu/~jurafsky/slp3/
5. Russell & Norvig, *AIMA* (4th ed.), Ch. 12–14 (probability, Bayes nets, temporal models/HMMs).
