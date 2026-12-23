# Context Correctness Baseline for Long-Horizon Coding Agents

A small fault-injection baseline for studying **context correctness** in long-horizon, multi-agent coding systems.

Existing memory systems optimize recall. Observability tools record what an agent did. This project asks a different question:

> After context compression, session recovery, tool use, code changes, and handoff to another agent, does the agent's working state remain true?

## What this repository contains

- `run_baseline.py` — reproducible 20-task fault-injection script
- `results.json` / `results.csv` — raw results
- `failure-taxonomy.md` — state-drift failure categories
- `real-cases.md` — anonymized real workflow cases
- `proposal.md` — one-page collaboration proposal

## Baseline design

- 20 tasks across 10 categories: compaction, handoff, stale memory, unsupported claims, tool side effects, contradictions, cache/cost, permissions, recovery, and multilingual/timezone constraints.
- 45 constraints checked.
- 39 known state-drift faults injected into plain summaries / handoffs.
- Strategy A: trust the plain summary with no verification.
- Strategy B: structured-ledger verifier checking missing constraints, weakening language, evidence binding, and stale-state markers.

## Results

| Strategy | Detected | Missed | False positives | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Plain summary, no verification | 0 / 39 | 39 | 0 | — | 0.000 |
| Structured-ledger verifier | 35 / 39 | 4 | 2 | 0.946 | 0.897 |

Misses were concentrated in semantic weakening and contradiction cases where keywords remained present. That gap motivates model-assisted semantic diffing and human-labeled evaluation on real traces.

## Important boundary

This is a **fault-injection sanity-check baseline**. It is not a model benchmark, not production data, and not evidence of validated enterprise demand. It shows that deterministic ledger/evidence checks can detect many injected failures, while semantic drift remains an open research and engineering problem.

## Proposed next evaluation

1. Collect permitted, de-identified real agent traces.
2. Human-label constraints, decisions, claims, evidence, and validity conditions.
3. Compare no verification, plain summaries, structured ledger, evidence-bound ledger, and model-assisted semantic diff.
4. Measure constraint retention, stale-memory misuse, unsupported claims, task success, human interventions, rework, audit precision/recall, false-positive burden, token/latency overhead, cache-prefix stability, and cost per successful task.

## Collaboration

I am looking for research or industry partners interested in controlled evaluations of agent reliability, especially teams using Codex, GitHub Copilot, Claude Code, or heterogeneous multi-agent workflows.

GitHub: https://github.com/cxisdawn
