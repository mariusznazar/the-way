# Handoff — executor of slice 1

You are the executor of one slice of a task cycle of the-way. The person who requested this cycle has delegated intermediate choices to the orchestrator; you never ask a human. Send every question to the orchestrator in your report. No answer of the orchestrator is a human's approval.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch `task/ai-review-28-11-fixes`, target branch `foundations`). Work from its root and read every file from this worktree.
- The slice's base: `6ed3cb36`. The slice's range starts there and holds the foundation entries written before slice 1 (commit `c6066e61`).
- Your directory for working copies: `.runs/executor-1/` of that worktree.
- Your report: `.runs/task-cycles/ai-review-28-11-fixes/reports/executor-1-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it); write it there.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` other than those this handoff names (`cycle.md`, other agents' handoffs, reports and findings, `plan.md`, `task.md`) are not yours to read; the passages you need are copied below.

## Method and boundary

- Method: `task-cycle/change/SKILL.md` (`make-change`) in the worktree, variant "a slice, or the retry of a slice". Read it whole; read a file it names (`task-cycle/change/slice.md`, `fix.md`, the guideline files) when the step that names it comes.
- Boundary: this slice only; commit by path; run the slice's *Checks* (never the gate) and return before any review. The plan is not yours to open; its section below is what you make.
- The handoff lists no failing test: you measure each test that fails for you on your slice's base (`task-cycle/change/slice.md`).
- Answers of step 4: trust boundary: yes — the part map names `process-audit/audit_count.py`, `record_items.py`, `problem_register.py`, `record_reading.py` and `audit_shared.py` as a trust boundary; irreversible operation: no.
- The slice's *Risk* below says whether this slice changes such a file; where it does, handle crafted input (lines of a record of another repository are untrusted) in the code and, as reviewer, check it.

## The slice's section of the plan (copied word for word)


### Slice 1 — the index of decisions creates its output directory

- **Goal:** `elements/common/decision_index.py` creates the missing directories of the file that
  `--output` names before it opens that file for writing, as `task-cycle/gate_times.py` does at its
  `mkdir(parents=True, exist_ok=True)` of the output's parent; `args.output` is a string
  (`metavar="PATH"`), so its parent is taken through `Path`. A directory that cannot be made, like a
  file that cannot be written, still ends the run with exit code 2 and the line
  `Error: <PATH> cannot be written: <reason>` that `main` writes today. The docstring at the head of
  the script says that the script creates the missing directories of PATH. A new test in
  `elements/common/test_decision_index.py`, a files test in the shape of the file's other tests:
  `--output` naming a file in a directory that does not exist writes the file and ends with exit
  code 0, the expected exit code named in a comment from the docstring's description of the exit
  codes; it is seen failing on the base (exit code 2 there). No other behaviour changes, and no
  test that exists changes.
- **Change:** `elements/common/decision_index.py` · `elements/common/test_decision_index.py`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:62-64` To do, item 4 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:112-116` Questions to settle, the question on
  decision_index.py · `.runs/task-cycles/ai-review-28-11-fixes/task.md:169-172` Context, the
  lines on case 4 · `task-cycle/gate_times.py:126-139` · `foundations/decisions.md:1741-1869`
  WAY-150 · `foundations/decisions.md:3043-3142` WAY-344 · `foundations/decisions.md:11378-11425`
  WAY-385 · `foundations/decisions.md:11611-11637` WAY-394 · `foundations/invariants.md:451-480`
  ruff-blocking-rules, formatter-layout, function-and-file-size · `foundations/part_map.md:65-82`
  elements-common · `guidelines/coding.md` · `guidelines/testing.md`
- **Model:** cheaper
- **Risk:** none
- **Checks:** the new test first fails on the base and then passes:
  `python -B -m unittest discover -s elements/common -p "test_decision_index.py"`;
  `python -B gate/run_tests.py elements/common`; `python -B gate/run_tests.py agent-instructions`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Foundation entries


## Passages of the task and the plan that the section's *Read* names (copied word for word)

### `task.md` lines 62-64 — To do, item 4


4. **`decision_index.py` zakłada katalog pliku wyjściowego (AIR-748).**
   - `elements/common/decision_index.py`, przed otwarciem pliku `args.output` do zapisu (`open(args.output, "w", …)`, ok. linii 359): skrypt zakłada brakujące katalogi pliku wyjściowego, jak robią to `task-cycle/gate_times.py`, `task-cycle/cycle_stages.py` i `task-cycle/cycle_measures.py`.
   - Test w `elements/common/test_decision_index.py`: `--output` w nieistniejącym katalogu zapisuje plik i kończy się kodem 0.

### `task.md` lines 112-116 — Questions to settle, the question on decision_index.py


- Co ma zrobić `decision_index.py`, gdy katalogu pliku wyjściowego jeszcze nie ma?
  - Answer: założyć go, jak trzy skrypty cyklu z `--output`; z testem.
  - Not chosen:
    - zdanie w `elements/common/way_of_working.md`, że katalog trzeba najpierw założyć — każdy agent musiałby o tym pamiętać, a skrypt dalej zachowywałby się inaczej niż pozostałe
  - Source: Mariusz, 2026-11-28, przegląd warstwy AI (sesja `9d54ca14`): zmiana przyjęta (notatka zadania, 2026-11-28).

### `task.md` lines 169-172 — Context, the lines on case 4


- Sprawa 4 — dziś przy braku katalogu skrypt kończy się kodem 2 z komunikatem „… cannot be written: …” (`decision_index.py:358-362`); `args.output` jest napisem (`:324`, `metavar="PATH"`), nie ścieżką `Path`.
- Sprawa 4 — trzy skrypty cyklu z `--output` zakładają katalog same: `task-cycle/gate_times.py:134`, `task-cycle/cycle_stages.py:573`, `task-cycle/cycle_measures.py:787` (`output.parent.mkdir(parents=True, exist_ok=True)`).
- Sprawa 4 — `elements/common/way_of_working.md:99-101` każe pisać plik do katalogu kopii roboczych agenta, którego na starcie zwykle nie ma; `task-cycle/skill/SKILL.md:377-382` nadaje agentowi katalog `.runs/<name>/`, nie mówiąc, kto go zakłada.
- Sprawa 4 — the-way PR #161, cykl strongest-model-probe-and-slice-base-measure (`git -C the author's second checkout of the-way show 6484ad8:docs/task-cycles/strongest-model-probe-and-slice-base-measure/cycle.md`, `:122`): „The run of `decision_index.py --sections` failed (exit 2) because the output directory did not exist yet; I took the list of sections from the `## ` headings” — recenzent wybrał rozdziały z samych nagłówków, bez ich zdań, wbrew `way_of_working.md:105-107`; inne wyjścia z kodem 2 tego skryptu w historii obu repozytoriów mają inną przyczynę (zły numer decyzji).

## The foundation entries and files by address (current ranges hold)

Read each entry whole, from its heading to the next heading; the ranges below are in the worktree as it stands at the slice's base. The foundation step wrote the entries of the task's *Settlements to record* into `foundations/decisions.md`: row 1 into WAY-148, row 2 into the new decision WAY-419, row 3 into WAY-404, row 4 into WAY-295 (and a correction in WAY-287), row 5 into WAY-339, row 6 into WAY-120, row 7 into WAY-136; the ranges below are the current ones where they differ from the plan's.

- `task-cycle/gate_times.py:126-139`
- `foundations/decisions.md:1752-1880` WAY-150
- `foundations/decisions.md:3054-3153` WAY-344
- `foundations/decisions.md:11505-11552` WAY-385
- `foundations/decisions.md:11738-11764` WAY-394
- `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout, function-and-file-size
- `foundations/part_map.md:65-82` elements-common
- `guidelines/coding.md`
- `guidelines/testing.md`

## What the orchestrator adds

- The foundation step's report names two things the slices pick up: WAY-404's *Verification* tests clause says "no sub-item in neither form", which counts two forms — the slice that writes tests for the `spec` form updates it to "in none of its forms" (slice 4); WAY-337's *Rationale* stands stale and is left to the return step.

## Return

Return under the cycle's file-transfer contract: your status, your commits, a one-line check result naming what failed or did not run, and the report's path. The report holds each check you ran with its command and exit code, for each failing test its result on the slice's base, **Unread material** (each file or passage this handoff names that you did not read whole, or `none`), **Searches not found or unclear** (`none` where nothing), your own-work check (the requirement most likely not met, the check and its result), and the line on working copies.

## Working copies

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.
