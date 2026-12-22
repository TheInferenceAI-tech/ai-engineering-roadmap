# A trustworthy evaluation dataset

[Portfolio projects](README.md) · [Roadmap](../README.md)

## Brief

Build a small ingestion and evaluation-preparation tool over synthetic records. This is an open project assignment: the implementation is yours to build. The repository supplies the brief and acceptance criteria, not a finished hosted service.

## Deliverables

- Schema validation and a rejected-record report
- Stable group-disjoint or time-based split IDs
- A training-only fitted transform
- Join count/total reconciliation and replay handling

## Acceptance criteria

Duplicate user IDs, missing labels, nonfinite scores, a repeated event and an unknown join reference must have deliberate outcomes. Changing held-out feature values must not change fitted training parameters.

## Artifact to publish

A README with the data contract, synthetic fixture, split manifest, exact test command and a short leakage investigation.

## Review

Use the [evidence rubric](../docs/evidence-rubric.md). Record the actual reviewer and evidence only if review occurred. Keep the fixture synthetic and the scope small enough that another learner can run it on a laptop. A prototype should describe its production gaps in its own README.
