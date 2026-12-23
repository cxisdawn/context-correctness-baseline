# Anonymized Real Workflow Cases

These cases are anonymized and contain no secrets, account identifiers, or unauthorized code.

## 1. Fixed resource substituted

A user specified a fixed media track and prohibited substitution. During execution, a backup track was selected. Later, an edit page appeared to show the correct title, but the user reported that the actual audio still sounded wrong.

Lesson: constraints need evidence binding, and interface fields are not always sufficient proof of user-visible correctness.

## 2. Generated-content boundary

A publishing workflow had a hard rule: only platform-rendered images could be published; self-generated images were for preview only. The boundary had to be defended repeatedly across sessions.

Lesson: side-effectful publishing needs a hard constraint ledger and pre-submit verification.

## 3. Unconfirmed decision treated as settled

Account renaming and positioning changes required explicit user choice. If a summary turns “pending confirmation” into “decided,” a later agent may act immediately.

Lesson: state must distinguish proposed, confirmed, rejected, and superseded decisions.

## 4. Capability claim ahead of verification

A generation quota was judged sufficient before checking the relevant limit. Production later hit the limit and forced a route change.

Lesson: availability and completion claims need fresh evidence and timestamps.

## 5. Cross-session state drift

Work confirmed in one conversation was not visible in another, forcing the user to relay status manually.

Lesson: cross-agent and cross-session handoff needs structured state, not only natural-language recall.
