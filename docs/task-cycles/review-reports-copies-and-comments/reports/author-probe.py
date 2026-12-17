import subprocess, sys
from pathlib import Path

head = Path(__file__).resolve().parents[2]
base = Path(__file__).resolve().parent / "base"
scripts = [
    "task-cycle/image_files_check.py", "task-cycle/private_paths_check.py",
    "task-cycle/remarks_check.py", "task-cycle/request_check.py",
    "task-cycle/review_reminder.py", "task-cycle/gate_times.py",
    "task-cycle/remove_merged_worktrees.py", "task-cycle/record_form_check.py",
    "task-cycle/tracked_private_paths_check.py", "process-audit/audit_count.py",
    "elements/common/compare_log_entries.py", "elements/common/decision_index.py",
    "project-level/plan_state.py",
]
cases = [[], ["--no\nsuch\x1b[31m"], ["no\nsuch\x1b[31m", "b", "c"]]
differ = 0
for script in scripts:
    for case in cases:
        # With no argument these two do real work: a count of private repositories, a fetch.
        if not case and ("audit_count" in script or "remove_merged" in script):
            continue
        results = []
        for root in (base, head):
            run = subprocess.run(
                [sys.executable, "-B", str(root / script), *case],
                cwd=Path(__file__).resolve().parent, capture_output=True,
            )
            out = (run.stdout + run.stderr).replace(str(root).encode(), b"ROOT")
            results.append((run.returncode, out))
        same = results[0] == results[1]
        differ += not same
        print(script, len(case), results[1][0], "same" if same else f"DIFFER {results}")
print("differences:", differ)
