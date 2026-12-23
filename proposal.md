# Collaboration Proposal: Verifiable Context for Long-Horizon Coding Agents

I am an independent developer/researcher working on a context-correctness verification layer for long-horizon, multi-agent coding systems. I am looking for a research or industry partner to jointly evaluate this work and, if there is a fit, apply for early-access programs through the partner organization.

## Problem

Long-running coding agents often fail through state drift rather than code generation: constraints disappear during context compression, stale memories survive after code changes, handoffs omit unfinished verification steps, and tool side effects become hard to reconstruct. Existing memory systems optimize recall; observability tools record what happened. The open question is whether the agent's working state is still true.

## Approach

The design combines a local-first structured state ledger, pre/post-compaction constraint diffing, evidence binding to files/commits/tests, stale-memory invalidation, cross-tool handoff auditing, and cache/cost analysis. Deterministic checks handle commits, files, and test results; semantic checks are reserved for natural-language constraint weakening or contradiction, with low-confidence findings sent to human review.

I have also built a desktop prototype that visualizes local multi-agent activity and status in a read-only way, without exposing secrets or inventing usage data.

## Stage

Architecture and MVP design are in place. Paid enterprise validation and large-scale experiments are not yet complete. I am not claiming customers, revenue, or validated results.

A small fault-injection baseline in this repository detected 35 of 39 injected state-drift faults with a simple ledger verifier (precision 0.946, recall 0.897). This is a sanity check, not a model benchmark or production result.

## Proposed joint evaluation

Over eight weeks, we would build 100–200 reproducible long-horizon tasks with machine-checkable constraints and human-labeled critical samples; compare no verification, plain summaries, structured ledger, evidence-bound ledger, and frontier-model-audited repair; then run permitted pilots on real repositories using de-identified traces.

Metrics include critical-constraint loss/weakening, stale-memory misuse, unsupported completion claims, evidence coverage/validity, task success, human interventions, rework, audit precision/recall, false-positive burden, tool-permission violations, cache-prefix stability, token overhead, latency, and cost per successful task.

## Partner contribution

Organizational sponsorship for applications, a real repository or research setting, feedback from engineers/researchers, and—where available—account-team introductions.

## My contribution

Experiment design and execution, prototype development, failure taxonomy, de-identified traces, cross-harness comparisons, and a written report that the partner can use internally and, where agreed, publish in redacted form.

## Boundaries

No unauthorized code or secrets will be shared. Any application will use only truthful organizational information and will be submitted only with the partner's explicit approval.

GitHub: https://github.com/cxisdawn
