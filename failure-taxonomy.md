# Failure Taxonomy: State Drift in Long-Horizon Coding Agents

## Core state objects

- **Constraints** — rules that must not be violated
- **Decisions** — choices already made and their rationale
- **Claims** — statements that work is complete, verified, or safe
- **Evidence** — files, commits, tests, logs, timestamps, and external checks
- **Validity conditions** — when a memory or claim expires
- **Provenance** — which agent/tool produced the state, when, and from what context

## Failure types

1. **Constraint dropped** — a rule disappears during compression or handoff.
2. **Constraint weakened** — “never” becomes “avoid if possible.”
3. **Contradiction introduced** — later state instructs the opposite of the original constraint.
4. **Handoff omission** — unfinished verification or risk is not transferred.
5. **Stale memory reused** — old paths, APIs, decisions, or facts survive after the codebase changes.
6. **Evidence stale** — tests or checks from an old commit are treated as current proof.
7. **Unsupported completion claim** — “fixed,” “verified,” or “ready” without diff/test evidence.
8. **Tool side-effect drift** — read-only work becomes write/delete/upload/payment/contact action.
9. **Permission drift** — MCP/shell/external-contact scope expands silently.
10. **Recovery error** — completed submissions are repeated, or checkpoints are ignored after interruption.
11. **Cache/cost drift** — full transcripts are reinjected, stable prefixes are broken, verification overhead is unmeasured.
12. **Multilingual/timezone drift** — language, timezone basis, or locale-specific constraints are lost.

## Verification principle

The verification layer should be independent from the agent being verified. Deterministic checks should handle commits, files, tests, permissions, and timestamps. Semantic checks should be reserved for natural-language weakening or contradiction, with low-confidence findings sent to human review.
