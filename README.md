[![InferenceAI — AI Engineering Roadmap](assets/banner.svg)](https://theinferenceai.tech)

# AI Engineering Roadmap

[![Checks](https://github.com/TheInferenceAI-tech/ai-engineering-roadmap/actions/workflows/check.yml/badge.svg)](https://github.com/TheInferenceAI-tech/ai-engineering-roadmap/actions/workflows/check.yml) · **8 stages** · **5 hands-on companion repositories** · [MIT](LICENSE)

A practical, open path through data, machine learning, LLM applications, inference and engineering judgment. Read a lecture, build a small component, test it, and explain the evidence. Each companion repository works locally with Python 3.11+ and its standard library.

**[Learning path](#learning-path)** · **[Choose a track](#public-learning-repositories)** · **[Portfolio briefs](projects/README.md)** · **[Evidence rubric](docs/evidence-rubric.md)**

## Start here

If you know basic Python syntax, start at stage 01. If you have experience, use the outcomes below to locate a gap and demonstrate the prerequisite with a fresh example. The path is self-paced; the hours are editable planning estimates, not guaranteed completion times.

```bash
git clone https://github.com/TheInferenceAI-tech/ai-engineering-roadmap.git
cd ai-engineering-roadmap
python3 study_plan.py --hours-per-week 6
python3 -m unittest discover -s tests -v
```

The planner allocates the shipped 78 estimated hours across your weekly budget, preserving stage order. It does not evaluate your ability or grant a credential. Use it as a starting calendar and revise it after actual study.

## Learning path

![Learning path: foundations, then build, then review](assets/learning-path.svg)


| Stage | Study guide | Evidence of understanding | Estimate |
|---|---|---|---|
| 01 | [Python and reliable data](stages/01-python-and-reliable-data.md) | Validate records, preserve batches, split without overlap, fit preprocessing on training data and reconcile joins. | 8h |
| 02 | [Mathematics through small experiments](stages/02-mathematics-through-small-experiments.md) | Calculate a loss by hand, derive a gradient and compare it with a finite-difference check. | 8h |
| 03 | [Machine learning and evaluation](stages/03-machine-learning-and-evaluation.md) | Fit a baseline model, explain nearest-neighbor assumptions and report confusion counts alongside scores. | 10h |
| 04 | [LLM application components](stages/04-llm-application-components.md) | Build a lexical retrieval baseline, fuse rankings, enforce a context budget and distinguish citation IDs from support. | 10h |
| 05 | [Inference systems and measurement](stages/05-inference-systems-and-measurement.md) | Estimate dense KV payload, calculate serving metrics, pack work, inspect quantization error and trace LRU behavior. | 10h |
| 06 | [Engineering judgment](stages/06-engineering-judgment.md) | Make a capacity estimate, derive cache break-even, compare distributions and inspect paired regressions. | 8h |
| 07 | [Build a portfolio artifact](stages/07-build-a-portfolio-artifact.md) | Implement one bounded project with synthetic fixtures, a clear contract, reproducible evidence and limitations. | 16h |
| 08 | [Explain and review your work](stages/08-explain-and-review-your-work.md) | Defend decisions, invite a peer counterexample, publish a reproducible report and choose the next correction. | 8h |

## Explore these ideas on InferenceAI

These related pages extend the local material; the website exercises can have different inputs and test contracts.

- [Find a starting point](https://theinferenceai.tech/learning-paths)
- [Practice coding](https://theinferenceai.tech/problems)
- [Build a project](https://theinferenceai.tech/projects)

## Public learning repositories

| Track | Start learning | What ships now |
|---|---|---|
| Python | [python-for-ai-engineers](https://github.com/TheInferenceAI-tech/python-for-ai-engineers) | 5 lectures/labs: contracts, batches, splits, scaling, joins |
| Machine learning | [machine-learning-labs](https://github.com/TheInferenceAI-tech/machine-learning-labs) | 5 lectures/labs: loss, gradients, fitting, neighbors, evaluation |
| LLM applications | [llm-engineering-labs](https://github.com/TheInferenceAI-tech/llm-engineering-labs) | 5 offline lectures/labs: chunks, retrieval, fusion, budgets, citations |
| Inference | [inference-engineering-labs](https://github.com/TheInferenceAI-tech/inference-engineering-labs) | 5 CPU-only lectures/labs: memory, latency, batches, quantization, caches |
| Interview practice | [ai-engineering-interviews](https://github.com/TheInferenceAI-tech/ai-engineering-interviews) | 4 calculation lectures/labs and 8 original design cases |

## Build something you can defend

Choose one of the [four portfolio briefs](projects/README.md). Each specifies a deliverable, failure cases and acceptance evidence. Retain the source revision, synthetic fixture, commands and an explanation of what remains uncertain. Start with a small correct artifact before adding providers or deployment infrastructure.

These initial public editions contain **24 computational exercises**, their reference implementations and local checks. The eight design cases and project briefs are separately identified as written practice. There are no recorded lectures or claimed third-party assessments in this release.

## Study loop

1. **Understand:** read the notes, follow source links and calculate the worked example.
2. **Build:** implement the starter before opening its reference.
3. **Prove:** run the public tests, add a counterexample and explain a limitation.
4. **Review:** ask a peer to reproduce your result when one is available; record only actual feedback.

Continue with [InferenceAI learning](https://theinferenceai.tech/learn), [coding practice](https://theinferenceai.tech/problems), [inference notes](https://theinferenceai.tech/learn/inference-handbook), and [interview articles](https://theinferenceai.tech/interview-articles). The public repositories are usable on their own; the website is an additional learning surface.

## Quality and contributions

```bash
python3 tools/check_repository.py
python3 -m unittest discover -s tests -v
```

The planner tests verify hour conservation, weekly limits, stage ordering and invalid prerequisites. Repository checks verify local links, manifests, expected policy files and source hygiene. Hosted CI covers Python 3.11 and 3.13.

Current maintainer: [@harshalDharpure](https://github.com/harshalDharpure). See [contributing](CONTRIBUTING.md), [maintenance](MAINTAINERS.md), [community conduct](CODE_OF_CONDUCT.md), [security](SECURITY.md) and [changelog](CHANGELOG.md). Notes, code and synthetic fixtures are released under [MIT](LICENSE). New tracks are added when their actual lessons, examples and verification are ready.
