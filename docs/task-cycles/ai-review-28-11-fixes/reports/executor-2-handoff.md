# Handoff — executor of slice 2

You are the executor of one slice of a task cycle of the-way. The person who requested this cycle has delegated intermediate choices to the orchestrator; you never ask a human. Send every question to the orchestrator in your report. No answer of the orchestrator is a human's approval.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch `task/ai-review-28-11-fixes`, target branch `foundations`). Work from its root and read every file from this worktree.
- The slice's base: `0bc5863f`. The slice's range starts there.
- Your directory for working copies: `.runs/executor-2/` of that worktree.
- Your report: `.runs/task-cycles/ai-review-28-11-fixes/reports/executor-2-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it); write it there.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` other than those this handoff names (`cycle.md`, other agents' handoffs, reports and findings, `plan.md`, `task.md`) are not yours to read; the passages you need are copied below.

## Method and boundary

- Method: `task-cycle/change/SKILL.md` (`make-change`) in the worktree, variant "a slice, or the retry of a slice". Read it whole; read a file it names (`task-cycle/change/slice.md`, `fix.md`, the guideline files) when the step that names it comes.
- Boundary: this slice only; commit by path; run the slice's *Checks* (never the gate) and return before any review. The plan is not yours to open; its section below is what you make.
- The handoff lists no failing test: you measure each test that fails for you on your slice's base (`task-cycle/change/slice.md`).
- Answers of step 4: trust boundary: yes — the part map names `process-audit/audit_count.py`, `record_items.py`, `problem_register.py`, `record_reading.py` and `audit_shared.py` as a trust boundary; irreversible operation: no.
- The slice's *Risk* below says whether this slice changes such a file; where it does, handle crafted input (lines of a record of another repository are untrusted) in the code and, as reviewer, check it.

## The slice's section of the plan (copied word for word)


### Slice 2 — the sentences the task gives for four skill files

- **Goal:** the four passages the task gives word for word stand in the places it names, each as the
  task writes it, and no other text of the four files changes:
  - `task-cycle/change/SKILL.md`, section 2, in the bullet on the line `decision:`: the passage of
    the task's *To do* 1, first bullet, right after the sentence that ends "…holds nothing of it."
    (about line 81), as the end of that bullet;
  - `task-cycle/plan/SKILL.md`, section 3, in the bullet on *Checks*: the passage of *To do* 1,
    second bullet, right before the sentence that begins "A slice that writes an invariant whose
    *Method* reads `test`…" (about line 183);
  - `task-cycle/review/SKILL.md`: the passage of *To do* 3, first bullet, right after the line that
    ends "(WAY-364)." (about line 160), before the blank line that follows it, so that it stands
    with the other grading rules of that run of lines, followed by the identifier of the decision
    that the foundation step wrote for *Settlements to record* row 2, in parentheses, as each
    grading rule there ends with its decision;
  - `process-audit/SKILL.md`, step 3: the passage of *To do* 7, right after the sentence that ends
    "…as "How a skill asks" gives it (WAY-113)." (about line 169).

  No frontmatter `description:` or `name:` changes, so the entry points of the skills stay as they
  are and no generator is run.
- **Change:** `task-cycle/change/SKILL.md` · `task-cycle/plan/SKILL.md` ·
  `task-cycle/review/SKILL.md` · `process-audit/SKILL.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:32-45` To do, item 1 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:54-61` To do, item 3 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:79-82` To do, item 7 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:86-91` Questions to settle, the question on the
  foundation check · `.runs/task-cycles/ai-review-28-11-fixes/task.md:106-111` Questions to settle,
  the question on grading a part of a sentence with no test and no pair ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:132-137` Questions to settle, the question on the
  critique of the audit's recommendations · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231`
  Settlements to record · `task-cycle/change/slice.md` · `elements/common/critique/SKILL.md` ·
  `elements/decisions/template.md:270-295` · `foundations/decisions.md:766-837` WAY-12 ·
  `foundations/decisions.md:2151-2187` WAY-321 · `foundations/decisions.md:6373-6514` WAY-136 ·
  `foundations/decisions.md:7679-7705` WAY-263 · `foundations/decisions.md:7794-7835` WAY-364 ·
  `foundations/decisions.md:1713-1740` WAY-120 · *Settlements to record* row 2, the decision the
  foundation step wrote for it
- **Model:** cheaper
- **Risk:** none
- **Checks:** each passage present, searched over the files git tracks with any whitespace between
  its words:
  `rg -U 'After\s+you\s+write\s+or\s+change\s+such\s+a\s+line,\s+or\s+a\s+sentence\s+of\s+a\s+decision\s+that\s+a\s+test\s+quotes,\s+run\s+the\s+foundation\s+check' $(git ls-files task-cycle/change/SKILL.md)`;
  `rg -U 'A\s+slice\s+that\s+writes\s+or\s+changes\s+a\s+test\s+carrying\s+a\s+line\s+\Wdecision:\W,\s+or\s+a\s+sentence\s+of\s+a\s+decision\s+a\s+test\s+quotes,\s+names\s+the\s+foundation\s+check' $(git ls-files task-cycle/plan/SKILL.md)`;
  `rg -U 'A\s+finding\s+that\s+a\s+change\s+leaves\s+a\s+part\s+of\s+a\s+binding\s+sentence\s+with\s+neither\s+a\s+test\s+nor\s+a\s+pair\s+of\s+examples' $(git ls-files task-cycle/review/SKILL.md)`;
  `rg -U 'send\s+them\s+all\s+to\s+one\s+fresh\s+critic\s+in\s+the\s+background' $(git ls-files process-audit/SKILL.md)`;
  `git diff --stat <the slice's base> -- task-cycle process-audit` names only the four files;
  `python -B gate/run_tests.py product-guidelines`; `python -B elements/common/foundation_check.py`
- **Depends on:** Foundation entries


## Passages of the task and the plan that the section's *Read* names (copied word for word)

### `task.md` lines 32-45 — To do, item 1


1. **Sprawdzenie fundamentu po zmianie linii `decision:` (AIR-754).**
   - `task-cycle/change/SKILL.md`, po zdaniu kończącym się „…holds nothing of it.” (ok. linii 81), dopisać:
     ```
     After you write or change such a line, or a sentence of a decision that a test quotes, run the
     foundation check (`elements/common/foundation_check.py`, in a product
     `.the-way/elements/common/foundation_check.py`), as your slice's *Checks* name it where they do;
     an error it shows on your slice's base too is not your slice's, as `slice.md` gives for a
     failing test.
     ```
   - `task-cycle/plan/SKILL.md`, przed zdaniem „A slice that writes an invariant whose *Method* reads `test`…” (ok. linii 183), dopisać:
     ```
     A slice that writes or changes a test carrying a line `decision:`, or a sentence of a decision a
     test quotes, names the foundation check among its *Checks*.
     ```

### `task.md` lines 54-61 — To do, item 3


3. **Część zdania decyzji bez testu i bez pary przykładów — ocena w przeglądzie (AIR-747).**
   - `task-cycle/review/SKILL.md`, po akapicie kończącym się „…(WAY-364).” (ok. linii 160), dopisać:
     ```
     A finding that a change leaves a part of a binding sentence with neither a test nor a pair of
     examples, where the base or the foundation step gave that part one, is Important whatever form
     the entry takes: no later review can see that part broken.
     ```
   - Zapis w fundamencie: nowa decyzja, która zawęża WAY-364 (*Settlements to record*, wiersz 2).

### `task.md` lines 79-82 — To do, item 7


7. **Krytyka rekomendacji audytu jednym krytykiem na komplet (AIR-757).**
   - `process-audit/SKILL.md`, krok 3, po zdaniu kończącym się „…as "How a skill asks" gives it (WAY-113).” (ok. linii 169), dopisać:
     > When every matter that will carry a recommendation is prepared, and before you show the first, send them all to one fresh critic in the background, as `critique` gives it for a set: each recommended step with the rows it rests on, and this skill's rules on what a recommendation rests on — not the task a step may join. Check at the source each claim of the critic that would change a recommendation, give each recommendation as it stands after that, and say beside it in one sentence what the critique changed. A recommendation takes no reason from the critic that this skill forbids it to rest on.
   - WAY-120: zdanie, że rekomendacje audytu procesu są kompletem, który przed pokazaniem pierwszej przechodzi przez jednego krytyka, i `process-audit` w jej *Scope* (*Settlements to record*, wiersz 6).

### `task.md` lines 86-91 — Questions to settle, the question on the foundation check


- Jak wykonawca kawałka i autor zmiany bez planu dowiadują się, że po zmianie linii `decision:` albo zdania decyzji cytowanego w teście trzeba puścić sprawdzenie fundamentu?
  - Answer: zdanie w `task-cycle/change/SKILL.md` dla każdego, kto zmienia kod, i zdanie w `task-cycle/plan/SKILL.md`, że taki kawałek ma sprawdzenie fundamentu w *Checks*; błąd widoczny także na bazie kawałka nie jest błędem kawałka, jak przy padającym teście (`task-cycle/change/slice.md`).
  - Not chosen:
    - wymóg „run the foundation check without the switch `--skip-test-citations`” (pierwsze brzmienie sprawy) — przełącznik nie dotyczy linii `decision:`, wymóg zderzał się z `task-cycle/plan/SKILL.md:183-188` dla kawałka, który pisze niezmiennik z testem w późniejszym kawałku, a bez przełącznika wykonawca dostawałby też błędy cudzych kawałków
    - tylko zdanie w planie — pokrywa kawałki z planu (wykonawca na Haiku trzyma się listy *Checks*), ale nie autora zmiany bez planu kawałków
  - Source: Mariusz, 2026-11-28, przegląd warstwy AI (sesja `9d54ca14`): brzmienie obu zdań przyjęte, jak stoi w *To do* 1 (notatka zadania, 2026-11-28).

### `task.md` lines 106-111 — Questions to settle, the question on grading a part of a sentence with no test and no pair


- Jak przegląd ocenia zmianę, która zostawia część zdania decyzji bez testu i bez pary przykładów?
  - Answer: jako uwagę Important bez względu na formę wpisu, gdy baza albo krok fundamentu dawały tej części test albo parę — zdanie w `task-cycle/review/SKILL.md` jak w *To do* 3; zdanie nie przywraca niczego, co wycięło odchudzanie dziennika decyzji, tylko chroni klauzulę, którą tamta analiza zostawiała parze.
  - Not chosen:
    - obowiązek zachowania pary w kroku powrotu i w szablonie (pierwsze brzmienie sprawy) — w szablonie stałoby obok siebie „optional” i „keeps a pair”, a pary „na razie” stawałyby się trwałe bez akceptacji człowieka, wbrew `elements/decisions/skill/SKILL.md:36-38`; uwaga blokująca i tak prowadzi do poprawki, która sama wybiera test albo parę
    - sprawdzenie skryptem — `elements/common/foundation_check.py:86-94` uznaje decyzję za pilnowaną już przy jednej linii `decision:`, a która część zdania jest pilnowana, to ocena treści
  - Source: Mariusz, 2026-11-28, przegląd warstwy AI (sesja `9d54ca14`): brzmienie zdania przyjęte, forma wpisu w fundamencie do doprecyzowania (notatka zadania, 2026-11-28).

### `task.md` lines 132-137 — Questions to settle, the question on the critique of the audit's recommendations


- Jak rekomendacje audytu procesu mają przechodzić przez krytykę?
  - Answer: jeden świeży krytyk w tle na komplet spraw z rekomendacją, przed pokazaniem pierwszej, z zasadami audytu o tym, na czym stoi rekomendacja, bez zadania, do którego krok może trafić — zdanie w `process-audit/SKILL.md` jak w *To do* 7.
  - Not chosen:
    - krytyk na każdą rekomendację osobno, bez pozostałych spraw (propozycja nocnego skanu) — narusza WAY-120 („one critic is run per row of a set” jako naruszenie) i odbiega od wzoru przeglądu warstwy AI; bez zasad audytu krytyk wnosi do rekomendacji częstość
    - bez zmiany, krytyka na prośbę Mariusza jednym zdaniem — 28.11 prośba padła już po dopisaniu zmiany do zadania
  - Source: Mariusz, 2026-11-29, po krytyce świeżym agentem: brzmienie przyjęte (notatka zadania, 2026-11-29); ograniczenie do audytu wynika z jego słów z 24.10: „nie chcę każdej jednej propozycji przepuszczać przez krytykę - a kiedy chcę wystarczy jedno zdanie, więc działa to ok”.

### `task.md` lines 219-231 — Settlements to record


## Settlements to record

Candidates: 11 shown, 7 accepted — 2026-11-29

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Gdy skopiowana sekcja planu nazywa wiersz *Settlements to record* numerem, zlecenie niesie pod nią linię z numerem i słowami tego wiersza (z identyfikatorem wpisu, gdzie wpis stoi), a skrypt sprawdza to przed wysłaniem i z `--fix` sam dopisuje brakujące linie. | sentence of WAY-148 | *Questions to settle*, pytania o wiersz nazwany numerem i o rozpoznawanie numeru (ich *Not chosen*) | czy wykonawca dostaje słowa wiersza, czy sam identyfikator, i czy dopisek trzyma skrypt, czy pamięć prowadzącego |
| 2 | Uwaga, że zmiana zostawia część zdania wiążącego bez testu i bez pary przykładów, gdy baza albo krok fundamentu dawały tej części jedno z nich, jest Important bez względu na formę wpisu. | decision (nowa, zawęża WAY-364) | *Questions to settle*, pytanie o ocenę części zdania bez testu i bez pary (jego *Not chosen*); miejsce: Mariusz przez doradcę dnia, 2026-11-29: „przy 2 nowa decyzja (inne pytanie niż forma wpisu WAY-364 i niż rozjazd z fundamentem WAY-263; niesie realne ograniczenie — Important — więc zasługuje na wpis)”; nie wybrane: zdanie dopisane do WAY-364 — inne pytanie niż forma wpisu; zdanie dopisane do WAY-263 — rozciąga pytanie o rozjazd z fundamentem na coś, co rozjazdem nie jest | czy zdjęcie pary, której żaden test nie zastąpił, jest odstępstwem od formy, które WAY-364 każe ocenić jako Minor, jak ocenił recenzent w loop2 PR #179 |
| 3 | Runda przeglądu specu stoi w *Review rounds* jako runda rodzaju `spec`, bez pola sprzeczności z ustaleniami, a audyt bierze do Q1 tylko rundy po kodzie. | sentence of WAY-404 | *Questions to settle*, pytanie o zapis rund (jego *Not chosen*); Mariusz, 2026-11-29 | czy runda specu niesie znak sprzeczności i czy liczy się w Q1 |
| 4 | Listę skryptu formy zapisu (`task-cycle/record_form_check.py`), którą prowadzący uważa za błąd skryptu, obejmuje ta sama furtka co listę sprawdzenia uwag procesu. | sentence of WAY-295 | *To do* 5, trzeci punkt (brzmienie przyjęte 2026-11-28) | czy taka lista zatrzymuje archiwizację zapisu i czy cykl poprawia skrypt w tym samym cyklu |
| 5 | Mediany kosztu i łącznego czasu bramki nie łączą cykli różnych produktów: obraz serii, porównanie przed i po poprawce i wiersze wersji stoją dla nich osobno dla każdego repozytorium, a serie liczby uwag i pomiary mechanizmu zostają wspólne. | sentence of WAY-339 | *Questions to settle*, pytanie o koszt dwóch produktów (jego *Not chosen*) | czy rozbić wszystkie serie, czy tylko koszt i „Total time of the run” |
| 6 | Rekomendacje cotygodniowego audytu procesu są kompletem, który przed pokazaniem pierwszej przechodzi przez jednego krytyka, a `process-audit` wchodzi do *Scope* WAY-120. | sentence of WAY-120 | *Questions to settle*, pytanie o krytykę rekomendacji audytu (jego *Not chosen*) | czy rekomendacje audytu, pokazywane po jednej, są „a completed set for collective human review”, i czy krytyk idzie na komplet, czy na każdą osobno |
| 7 | Błąd sprawdzenia fundamentu widoczny także na bazie kawałka nie jest błędem kawałka, tak jak padający test. | sentence of WAY-136 | *To do* 1, pierwsze zdanie (brzmienie przyjęte 2026-11-28) | czy błąd cytatu po wcześniejszym kawałku liczy się jako nieudane sprawdzenie bieżącego kawałka i daje mu powtórkę na mocniejszym modelu |

## The foundation entries and files by address (current ranges hold)

Read each entry whole, from its heading to the next heading; the ranges below are in the worktree as it stands at the slice's base. The foundation step wrote the entries of the task's *Settlements to record* into `foundations/decisions.md`: row 1 into WAY-148, row 2 into the new decision WAY-419, row 3 into WAY-404, row 4 into WAY-295 (and a correction in WAY-287), row 5 into WAY-339, row 6 into WAY-120, row 7 into WAY-136; the ranges below are the current ones where they differ from the plan's.

- `task-cycle/change/slice.md`
- `elements/common/critique/SKILL.md`
- `elements/decisions/template.md:270-295`
- `foundations/decisions.md:766-837` WAY-12
- `foundations/decisions.md:2162-2198` WAY-321
- `foundations/decisions.md:6384-6530` WAY-136
- `foundations/decisions.md:7726-7752` WAY-263
- `foundations/decisions.md:7841-7882` WAY-364
- `foundations/decisions.md:1713-1751` WAY-120

## What the orchestrator adds

- The foundation step's report names two things the slices pick up: WAY-404's *Verification* tests clause says "no sub-item in neither form", which counts two forms — the slice that writes tests for the `spec` form updates it to "in none of its forms" (slice 4); WAY-337's *Rationale* stands stale and is left to the return step.
- The decision the foundation step wrote for row 2 of the task's *Settlements to record* is **WAY-419**
  (`foundations/decisions.md`, section "Review of a change"); the passage of `task-cycle/review/SKILL.md` ends
  with `(WAY-419)` in the parentheses the plan's section gives, in the form of the other grading rules
  there. Row 6's sentence is in WAY-120, row 7's in WAY-136.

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
