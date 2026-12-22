# A retrieval evaluation workbench

[Portfolio projects](README.md) · [Roadmap](../README.md)

## Brief

Compare a transparent lexical baseline with one alternative over documents you write yourself. This is an open project assignment: the implementation is yours to build. The repository supplies the brief and acceptance criteria, not a finished hosted service.

## Deliverables

- Versioned document IDs and synthetic queries
- A labeled relevant-document set
- Fixed-k retrieval metrics and a context budget
- Identifier/citation reporting separated from semantic support

## Acceptance criteria

Include an unanswerable query, an outdated passage, a boundary-crossing answer and a tied ranking. Preserve regression cases when the alternative performs worse.

## Artifact to publish

A paired retrieval report, example traces, corpus/query revisions and a clear statement about what no-model tests can and cannot establish.

## Review

Use the [evidence rubric](../docs/evidence-rubric.md). Record the actual reviewer and evidence only if review occurred. Keep the fixture synthetic and the scope small enough that another learner can run it on a laptop. A prototype should describe its production gaps in its own README.
