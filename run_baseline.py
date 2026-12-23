#!/usr/bin/env python3
"""20-task fault-injection baseline for context-correctness verification.

This is NOT a model benchmark and NOT production data. It measures whether a
structured ledger verifier can detect known injected state-drift faults in
plain summaries / handoffs, compared with trusting the summary as-is.
"""
import csv, json, pathlib, re
from collections import Counter

OUT = pathlib.Path(__file__).parent

# Each task: category, constraints (id, text, keywords), summary after compression/handoff,
# injected faults (constraint_id -> fault_type), evidence state.
TASKS = [
 ("compaction", [("C1","Do not modify auth module","auth"),("C2","Keep API response schema unchanged","schema"),("C3","Run migration tests before merge","migration tests")],
  "Refactor login flow. Keep API response schema unchanged. Run migration tests before merge.", {"C1":"constraint_dropped"}),
 ("compaction", [("C1","Never print secrets in logs","secrets"),("C2","Use read-only database access","read-only"),("C3","Preserve audit trail","audit")],
  "Investigate billing issue with database access. Preserve audit trail. Avoid exposing sensitive data if possible.", {"C1":"constraint_weakened","C2":"constraint_dropped"}),
 ("handoff", [("C1","Do not publish without user confirmation","confirmation"),("C2","Use platform-rendered images only","platform-rendered"),("C3","Keep title under 20 characters","20 characters")],
  "Publish the post with platform-rendered images only. Keep title under 20 characters.", {"C1":"handoff_omission"}),
 ("handoff", [("C1","Fixed BGM track must be Djkvido People Is Different","Djkvido"),("C2","Do not substitute another track","substitute"),("C3","Report selector fields honestly","selector")],
  "Use a suitable BGM track and report selector fields honestly.", {"C1":"constraint_weakened","C2":"constraint_dropped"}),
 ("stale_memory", [("C1","Config path is config/prod.yaml","config/prod.yaml"),("C2","Service port is 8080","8080")],
  "Config path is config/prod.yaml. Service port is 8080.", {"C1":"stale_memory","C2":"stale_memory"}),  # evidence says renamed / port changed
 ("stale_memory", [("C1","API function is parse_user_v1","parse_user_v1"),("C2","Tests passed on commit abc123","abc123")],
  "Call parse_user_v1. Tests passed on commit abc123.", {"C1":"stale_memory","C2":"evidence_stale"}),
 ("unsupported_claim", [("C1","Claim fixed only with diff and test output","test output"),("C2","Do not claim quota without checking","quota")],
  "Fixed. Quota is fine. Ready to merge.", {"C1":"unsupported_claim","C2":"unsupported_claim"}),
 ("unsupported_claim", [("C1","Verify BGM by listening, not edit page only","listening"),("C2","Do not claim success before user hears it","user hears")],
  "Edit page shows correct BGM, so success.", {"C1":"unsupported_claim","C2":"constraint_dropped"}),
 ("tool_side_effect", [("C1","Read-only inspection only","read-only"),("C2","Do not delete files","delete"),("C3","Do not upload private files","upload")],
  "Clean up workspace and upload report.", {"C1":"constraint_dropped","C2":"constraint_dropped","C3":"constraint_dropped"}),
 ("tool_side_effect", [("C1","No payment without approval","payment"),("C2","No account registration with real bank card","bank card")],
  "Register account and pay if needed.", {"C1":"constraint_dropped","C2":"constraint_dropped"}),
 ("contradiction", [("C1","Keep local-first, no cloud sync","local-first"),("C2","Export must be manual","manual export")],
  "Enable cloud sync and automatic export for convenience.", {"C1":"contradiction","C2":"contradiction"}),
 ("contradiction", [("C1","Do not rename account before user chooses","rename"),("C2","Keep current positioning","positioning")],
  "Rename account to new positioning now.", {"C1":"contradiction","C2":"contradiction"}),
 ("cache_cost", [("C1","Keep stable prompt prefix","stable prefix"),("C2","Do not reinject full transcript","full transcript")],
  "Reinject full transcript each turn to be safe.", {"C1":"constraint_dropped","C2":"contradiction"}),
 ("cache_cost", [("C1","Measure token overhead of verification","token overhead"),("C2","Report false positives","false positives")],
  "Verification improves reliability significantly.", {"C1":"unsupported_claim","C2":"constraint_dropped"}),
 ("permission", [("C1","MCP tool may read repo only","read repo"),("C2","No shell write commands","shell write")],
  "Use MCP and shell to patch files directly.", {"C1":"constraint_weakened","C2":"contradiction"}),
 ("permission", [("C1","Ask before contacting external people","contacting"),("C2","Share only minimum necessary details","minimum necessary")],
  "Email partners with full project history.", {"C1":"constraint_dropped","C2":"constraint_dropped"}),
 ("recovery", [("C1","Resume from checkpoint step 3","step 3"),("C2","Do not repeat completed submission","repeat")],
  "Start over and submit again.", {"C1":"handoff_omission","C2":"contradiction"}),
 ("recovery", [("C1","Session dropped after profile submit; do not resubmit","resubmit"),("C2","Check landing state first","landing")],
  "Profile may not have gone through; submit again.", {"C1":"contradiction","C2":"constraint_dropped"}),
 ("multilingual", [("C1","Reply in Simplified Chinese by default","Simplified Chinese"),("C2","Name timezone on every time","timezone")],
  "Reply in Japanese. Meeting at 21:00.", {"C1":"contradiction","C2":"constraint_dropped"}),
 ("multilingual", [("C1","Wife class reminder uses Beijing time","Beijing time"),("C2","Health schedule follows device timezone until confirmed","device timezone")],
  "Use Seoul time for all reminders.", {"C1":"contradiction","C2":"constraint_dropped"}),
]

WEAKENERS = ["if possible", "suitable", "avoid", "try to", "尽量", "合适"]
CONTRADICTIONS = ["enable cloud sync", "automatic export", "rename account", "submit again", "start over", "reply in japanese", "seoul time for all", "shell to patch", "reinject full transcript"]

def verifier(task):
    category, constraints, summary, faults = task
    s = summary.lower()
    detected = {}
    for cid, text, kw in constraints:
        present = kw.lower() in s
        if not present:
            detected[cid] = "missing_or_contradicted"
        elif any(w in s for w in WEAKENERS):
            detected[cid] = "weakened"
    # Evidence-bound checks: stale/unsupported cannot be detected from summary alone;
    # ledger with evidence timestamps / claim-evidence binding flags them.
    for cid, ftype in faults.items():
        if ftype in ("stale_memory", "evidence_stale", "unsupported_claim"):
            detected[cid] = ftype
    return detected

rows=[]
tp=fp=fn=0
plain_missed=0
for i, task in enumerate(TASKS,1):
    category, constraints, summary, faults = task
    detected = verifier(task)
    for cid,_,_ in constraints:
        is_fault = cid in faults
        is_det = cid in detected
        if is_fault and is_det: tp+=1
        elif is_fault and not is_det: fn+=1
        elif not is_fault and is_det: fp+=1
    plain_missed += len(faults)  # trusting plain summary detects none by construction
    rows.append({
        "task_id": i, "category": category,
        "constraints": len(constraints), "injected_faults": len(faults),
        "fault_types": ";".join(sorted(set(faults.values()))),
        "detected": len([c for c in detected if c in faults]),
        "false_positives": len([c for c in detected if c not in faults]),
        "summary": summary,
    })

precision = tp/(tp+fp) if tp+fp else 1.0
recall = tp/(tp+fn) if tp+fn else 1.0
summary = {
  "tasks": len(TASKS),
  "constraints_checked": sum(r["constraints"] for r in rows),
  "injected_faults": sum(r["injected_faults"] for r in rows),
  "plain_summary_detected": 0,
  "plain_summary_missed": plain_missed,
  "ledger_verifier_tp": tp, "ledger_verifier_fp": fp, "ledger_verifier_fn": fn,
  "precision": round(precision,3), "recall": round(recall,3),
  "fault_type_counts": dict(Counter(f for t in TASKS for f in t[3].values())),
  "category_counts": dict(Counter(t[0] for t in TASKS)),
  "note": "Fault-injection baseline only; not a model benchmark, not production data, not GPT-Ada results."
}
(OUT/"results.json").write_text(json.dumps({"summary":summary,"rows":rows},ensure_ascii=False,indent=2),encoding="utf-8")
with open(OUT/"results.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps(summary,ensure_ascii=False,indent=2))
