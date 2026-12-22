# An inference capacity and measurement notebook

[Portfolio projects](README.md) · [Roadmap](../README.md)

## Brief

Create a reproducible worksheet/CLI for memory estimates and synthetic serving traces. This is an open project assignment: the implementation is yours to build. The repository supplies the brief and acceptance criteria, not a finished hosted service.

## Deliverables

- Dense KV payload with documented dimensions
- Separate weights/workspace/headroom fields
- TTFT/TPOT/throughput definitions with units
- A bounded batching policy and cancellation/admission design

## Acceptance criteria

Verify hand calculations, zero/invalid inputs, single-token requests and percentile conventions. Clearly label synthetic traces and estimates; never turn them into a hardware performance claim.

## Artifact to publish

A capacity worksheet, trace fixtures, invariants and a future measurement plan naming runtime, hardware and quality constraints.

## Review

Use the [evidence rubric](../docs/evidence-rubric.md). Record the actual reviewer and evidence only if review occurred. Keep the fixture synthetic and the scope small enough that another learner can run it on a laptop. A prototype should describe its production gaps in its own README.
