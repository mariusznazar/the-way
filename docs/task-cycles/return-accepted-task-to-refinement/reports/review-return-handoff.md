# Handoff: review of the return step's commit

- Delegation: the person who requested this cycle has delegated intermediate choices to the orchestrator.
- Worktree: the task's worktree (work from its root).
- Stage and method: `task-cycle/review/SKILL.md`, for the review of the return step's commits.
- Range: base 8c797a677faeca41bfd3c7082ce7361358a62192, head e39cb55dc4754a87d30b8324e187f6a6ab57d11c.
- Review it against the task and the foundation entries below. The return step wrote and corrected no entry.
- Foundation entries, each whole: decisions WAY-293, WAY-425, WAY-107.
- Guidelines: none; the range changes no code and no test.
- The report of the return step: `.runs/task-cycles/return-accepted-task-to-refinement/reports/return-report.md`.
- Boundary: read-only review of this range. Do not push, do not run the whole gate.
- Your directory for working copies: `.runs/review-return/`.
- Report path: `.runs/task-cycles/return-accepted-task-to-refinement/reports/review-return-report.md`. This report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
- Do not read `cycle.md` or other files of the record directory that this handoff does not name.

## Passages of the task, word for word (address: `.runs/task-cycles/return-accepted-task-to-refinement/task.md`, section "To do")

1. `project-level/plan/template.md`, akapit pod tabelą stanów, który brzmi „A row goes back to `to refine` from `in cycle` or `ready for cycle` only as `lead-project` gives, on the human's word (WAY-269).” (ok. linii 108): druga droga — wiersz `ready for cycle`, którego przyjęty dokument stoi na źródle, które się zmieniło, wraca do `to refine`, dopóki cykl zadania nie ruszył, na słowo człowieka, bez zamkniętego zgłoszenia i bez śladu cyklu do usunięcia; słowo może paść z góry, z warunkiem (np. „po scaleniu zadania 8 zadanie 4 wraca”), i wtedy ruch następuje, gdy warunek się spełni; szablon podaje stałe słowo kluczowe `return on condition` linii dziennika zmian planu, która zapisuje takie słowo (zadanie, warunek, słowa człowieka), i linii, która je wykonuje, wskazując pierwszą po jej dacie.
5. `project-level/task_line.md`, nowa sekcja obok „Move to ready”, która tej sekcji ani jej zdania „A change of the line that follows from the task's later states in the plan (`in cycle`, `done`) is not made here.” nie zmienia: gdy dokument zadania wraca do `refining` drogą akapitu `project-level/task/skill/draft.md`, który zaczyna się od „A task document written before and not yet in its cycle, an accepted one included, is refined from its text”, jego linia w miejscu zadań wraca tym samym ruchem do statusu, który reguły miejsca zadań dają zadaniu w doprecyzowaniu — dla każdego zadania, z planu i spoza niego; w zadaniu z planu robi to orkiestrator projektu w zapisach z punktu 3, w innym agent, który doprecyzowuje dokument; gdzie reguły milczą, agent pyta raz, jak ten plik już każe. Akapit otwierający plik, który mówi, kto go czyta i kiedy, wymienia ten ruch przy `refine-task` i `lead-project`.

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
