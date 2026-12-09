---
title: "the way: poprawki z przeglądu warstwy AI 9.12 — szukanie innych miejsc po słowach, które niosą zasadę, gdy zmiana dotyczy zasady, a nie liczby czy nazwy"
status: accepted
created: 2026-12-09T11:10
updated: 2026-12-09
tags: [zadanie]
related: "the author's project note on the work process on a product"
---

# the way: poprawki z przeglądu warstwy AI 9.12 — szukanie innych miejsc po słowach, które niosą zasadę, gdy zmiana dotyczy zasady, a nie liczby czy nazwy

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Gdy zadanie zmienia albo wycofuje zasadę zapisaną zwykłymi słowami, agent cyklu szuka innych miejsc, które ją powtarzają, po kilku zgadniętych sformułowaniach, a listę takich miejsc z zadania bierze za pełną.
- Miejsce, które mówi to samo innymi słowami, przepada, a recenzent sprawdza tylko to, co autor już znalazł.
- Odczuwa to Mariusz: po scaleniu wycofana zasada zostaje w części decyzji produktu i następny agent czyta ją jako obowiązującą.
- Odczuwa to też prowadzący cykl, który płaci dodatkowym czytaniem recenzenta i rundą poprawek.
- Bez zmiany każda zmiana zasady zależy od tego, czy ktoś trafi w jej brzmienie; w przypadku źródłowym przeoczenie wyłapało dopiero wznowione czytanie recenzenta.

### To do

1. W `task-cycle/change/SKILL.md`, sekcja „1. Read”, w akapicie o szukaniu innych miejsc (WAY-420), po zdaniu kończącym się „…a phrase broken across two lines is otherwise passed over.” (ok. linii 46–47), staje zdanie: gdy zmienia się zasada, a nie nazwa czy liczba, inne miejsca mówią ją innymi słowami, więc szuka się po każdym z jej słów wyróżniających z osobna — tych, które niosą zasadę, a nie tych, których używa każdy wpis — w każdym języku, w którym repozytorium pisze, i czyta trafienia; lista takich miejsc podana przez zadanie, spec albo plan jest początkiem szukania, nie jego wynikiem. Szkic przyjęty co do sensu:
   ```
   Where what changed is a rule or a principle and not a name or a count, other places state it in other words: search by each of its distinctive words alone — the words that carry the rule, not those every entry uses — in each language the repository writes, and read the hits, rather than by the phrases you guess it takes. A list of such places that the task, the spec or the plan gives is where the search starts, not its result.
   ```
2. W `task-cycle/review/SKILL.md`, sekcja „1. Read”, w punkcie „The author's report.”, po zdaniu „…never lowers a finding's grade.” (ok. linii 41–42), staje zdanie, że każde wyszukiwanie innych miejsc zgłoszone przez autora i lista takich miejsc z zadania, specu albo planu też są twierdzeniami do sprawdzenia: recenzent powtarza wyszukiwanie, zanim na nim oprze — przy nazwie, liczbie, liście czy ścieżce po samej starej wartości, przy zasadzie po jej słowach wyróżniających (pytania 3 i 4). Szkic przyjęty co do sensu, który cykl rozszerza według tych odpowiedzi:
   ```
   So are the author's search for the other places that state what changed and a list of those places in the task: repeat the search by the distinctive words before you rely on it.
   ```

### Questions to settle

- Po czym agent szuka innych miejsc, gdy zmiana dotyczy zasady?
  - Answer: po każdym słowie wyróżniającym zasady z osobna — po słowach, które ją niosą, a nie po słowach, których używa każdy wpis (punkt 1 *To do*).
  - Not chosen:
    - po **każdym** słowie zasady („each of its key words”, pierwsza wersja szkicu) — przy słowach pospolitych za drogie: „screens” trafia w dzienniku decyzji loop2 116 linii.
  - Source: Mariusz, przegląd warstwy AI 2026-12-09, sprawa AIR-834, zapisana w tej notatce 2026-12-09 (sekcja „Rozważone i odrzucone”): „Szukanie po każdym słowie zasady […] przy słowach pospolitych za drogie […] stąd „distinctive words”.”
- Gdzie staje zdanie, że lista innych miejsc podana z góry nie jest pełna?
  - Answer: w skillu zmiany (`task-cycle/change/SKILL.md`) i w skillu przeglądu (`task-cycle/review/SKILL.md`) — tam, gdzie się szuka, i tam, gdzie się sprawdza wyszukiwanie autora (punkty 1 i 2 *To do*).
  - Not chosen:
    - to samo zdanie w skillu doprecyzowania zadania (`project-level/task/skill/`), żeby *Context* oznaczał listę jako znalezioną konkretnym wyszukiwaniem — trafia w źródło listy, ale nie pomaga, gdy listę poda plan albo spec, a szukać i tak musi autor (WAY-420).
    - uznanie, że wystarcza WAY-33 (`elements/common/way_of_working.md`, sekcja „2. Search the foundation”) — reguła mówi, co znaleźć, a nie jak szukać, i obowiązuje przy pisaniu wpisu fundamentu, nie w kroku zmiany cyklu; przeoczenie zaszło przy obu regułach.
  - Source: Mariusz, przegląd warstwy AI 2026-12-09, sprawa AIR-834, zapisana w tej notatce 2026-12-09 (sekcja „Rozważone i odrzucone”).
- Które wyszukiwania autora recenzent powtarza?
  - Answer: a — każde wyszukiwanie innych miejsc, które autor zgłasza: przy nazwie, liczbie, liście czy ścieżce po samej starej wartości, przy zasadzie po jej słowach wyróżniających (punkt 2 *To do*).
  - Not chosen:
    - b) tylko wtedy, gdy zmiana dotyczy zasady — przy nazwie i liczbie recenzent dalej ufa raportowi autora, więc przegląd całej zmiany nie złapie nazwy ani liczby, którą autor przeoczył.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-09: „1 a […] powtórka łapie całą klasę przeoczeń, nie tylko zasadę (AIR-818 był przeoczeniem przy liczbie)”.
- Czyją listę innych miejsc recenzent sprawdza, zanim na niej oprze?
  - Answer: a — listę z zadania, specu i planu, tak samo jak autor w punkcie 1 *To do* (punkt 2 *To do*).
  - Not chosen:
    - b) tylko listę z zadania, jak w szkicu — listę z planu albo specu recenzent bierze bez sprawdzenia, a dwa skille mówią o liście różnie.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-09: „2 a […] dwa skille mają mówić o liście tak samo.”

## Context

- Źródło: sprawa AIR-834 z przeglądu warstwy AI 2026-12-09 (zeszyt przeglądów `Notes/Areas/(A) Claude code/ai_review_ledger.md` w notatkach Mariusza; po 14 dniach spływa do `ai_review_ledger_archive.md`); Mariusz przyjął sens obu szkiców z *To do*, a ostateczne brzmienie ustala cykl według zasad pisania the-way.
- Miejsca w plikach cytowane są z the-way na `origin/foundations` @ `1c4e3df4`.
- WAY-420 każe szukać innych miejsc, ale wylicza tylko rzeczy o jednym brzmieniu — „a count, a name, a list, a path”; zasada opisana prozą stoi w różnych miejscach różnymi słowami.
- Recenzent traktuje raport autora jako twierdzenia do sprawdzenia, ale skill przeglądu nie wymienia wyszukiwania autora ani listy z zadania; w przypadku źródłowym recenzent oparł się na nich.
- Przypadek źródłowy to cykl loop2 `trzy-bledy-ekranow` (PR #204), czytany przez `git -C <loop2> show e863504:docs/task-cycles/trzy-bledy-ekranow/<plik>`; zadanie wycofywało zasadę „ekrany starej gry są minimum, od którego odchodzi się tylko na lepsze”.
- *Context* tego zadania wymienił poza D-327 cztery decyzje znalezione po gotowych sformułowaniach zasady (`task.md`, ok. linii 71).
- Autor szukał wzorcami całych fraz (`the\s+floor`, `minimum\s+that\s+the\s+screens`, `nie\s+gorzej` i inne) i dołożył D-325 (`reports/author-report.md`, ok. linii 182–186).
- Recenzent całej zmiany przy pierwszym czytaniu dał PASS; dopiero wznowiony znalazł D-416 („whose screens are the minimum this game takes”), a poprawka objęła jeszcze D-338 — lista zadania miała 4 z 7 decyzji (`cycle.md`, ok. linii 29, 47–48, 64 i 119).
- Recenzent zapisał w uwagach procesowych: „the task's grep (*Context*: four decisions besides D-327) and the author's patterns did not find D-416 […]; my first reading relied on the author's search and missed it too. A search by the words „minimum” and „floor” in their English forms finds it.” (`cycle.md`, ok. linii 119).
- W dzienniku decyzji loop2 tuż przed poprawką (`0ce8230e~1:foundations/decisions.md`) słowo „minimum” trafia 12 linii, „floor” 10, „screens” 116.
- Zdanie z punktu 1 *To do* dociera do wszystkich, którzy robią szukanie z WAY-420: poprawka (`task-cycle/change/fix.md`, ok. linii 14–16) i krok powrotu (`task-cycle/skill/return_step.md`, ok. linii 10–15) odsyłają do sekcji „1. Read” skillu zmiany.
- Znana granica: wyszukiwanie po słowie nie złapie miejsca, które mówi to samo zupełnie innymi słowami; w przypadku źródłowym przeoczone miejsce dzieliło z zasadą słowo „minimum”.
- Zmiana nie dotyka kodu ani testów the-way; żaden test nie cytuje zdań, przy których stają nowe zdania.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- **WAY-420** — bez zmiany; punkt 1 *To do* mówi, jak prowadzić szukanie, które ta decyzja nakłada, gdy zmienia się zasada: „An agent that alters what a file states — a count, a name, a list, a path — as the one author of a change, the executor of a slice, the agent of a plan's *Foundation entries* or of a planned change's return step, or the agent of a fix of a review's findings or of a correction, searches the whole repository for the other places that state it as what holds today, an example of a rule of today among them, and leaves as they are the records of earlier cycles, the *Rationale* and *Rejected* of decisions and quotations of the old text.”

## Settlements to record

Candidates: 3 shown, 2 accepted — 2026-12-09

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Gdy zmienia się zasada, a nie nazwa czy liczba, agent szuka innych miejsc po każdym słowie wyróżniającym zasady z osobna — nie po każdym jej słowie ani po zgadniętych frazach — w każdym języku repozytorium, a lista takich miejsc z zadania, specu albo planu jest początkiem szukania, nie wynikiem. | skill or instruction file: `task-cycle/change/SKILL.md` | *Questions to settle*, pytania 1 i 2 (z *Not chosen*) | czy szukać po każdym słowie zasady, i czy postawić zdanie o liście w skillu doprecyzowania zadania zamiast w skillu zmiany |
| 2 | Recenzent nie opiera się na wyszukiwaniu autora ani na liście innych miejsc z zadania, specu albo planu, dopóki go nie powtórzy: przy nazwie, liczbie, liście czy ścieżce po starej wartości, przy zasadzie po jej słowach wyróżniających. | skill or instruction file: `task-cycle/review/SKILL.md` | *Questions to settle*, pytania 3 i 4 (z *Not chosen*) | czy powtarzać tylko wyszukiwanie zasady, i czy sprawdzać tylko listę z zadania |

## Out of scope

- Zmiana reguły szukania innych miejsc (WAY-420) i zdania o szukaniu z dowolnym odstępem między słowami (`rg -U` z `\s+`, PR #167) — nowe zdanie je uzupełnia, nie zastępuje.
- Druga uwaga recenzenta przypadku źródłowego: zadanie nie mówiło, czy „a departure from loop” jako jedyny powód odrzucenia to ta sama zasada w słabszej formie (`reports/review-whole-report.md`, ok. linii 119–131) — bez osobnej zmiany w tym zadaniu.
