# A release decision with an honest rollback

[Portfolio projects](README.md) · [Roadmap](../README.md)

## Brief

Package one of your other projects as a reviewable educational release. This is an open project assignment: the implementation is yours to build. The repository supplies the brief and acceptance criteria, not a finished hosted service.

## Deliverables

- A versioned artifact and changelog
- Deterministic commands and input fixtures
- Paired baseline/candidate results with failure slices
- A staged acceptance and rollback procedure that preserves data

## Acceptance criteria

A deliberately failing regression must block release. A code rollback must not be described as a database rollback. No real credentials, customer data or deployment service are required.

## Artifact to publish

A source tag, test transcript, decision record, limitations and a peer reproduction report if a peer actually performed it.

## Review

Use the [evidence rubric](../docs/evidence-rubric.md). Record the actual reviewer and evidence only if review occurred. Keep the fixture synthetic and the scope small enough that another learner can run it on a laptop. A prototype should describe its production gaps in its own README.
