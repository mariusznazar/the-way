**State: ready** — the change is made and reviewed; one item below asks whether to make a task of a small mismatch the review found outside this task, and merging lets it through.

## What you will see

Two instructions for agents change.

- When an agent changes a rule or a principle — not a count, a name, a list or a path — it now looks for the other places that state the same rule in other words. It searches by each of the rule's distinctive words one at a time, in each language the repository is written in, and reads the hits, instead of searching by phrases it guesses. A list of such places that the task, the spec or the plan gives is where the search starts, not the whole answer.
- The reviewer of a change no longer takes on trust the author's search for other places, or a list of such places from the task, the spec or the plan. It repeats the search before relying on it: by the old value alone where a count, a name, a list or a path changed, by the rule's distinctive words where a rule or a principle changed.

### Underneath

Only instruction text changes, in two files: one passage in each. No script and no test changes.

## For you to decide

### Needed from you

none

### Fix or let through

1. A decision about how an author searches the foundation says that the search "is not repeated before the merge". The new instruction has the reviewer repeat the author's search for other places that state what changed, which, where the changed rule stands in the foundation, covers the same entries. The reviewer judged this no contradiction: that decision is about the author's own search when it writes an entry, and the reviewer's repeat is the check of a claim. Still, an agent that later reads only that decision could take it as forbidding the repeat, and you would meet it the first time that happens. Fixing it in this request costs a change to an approved decision, which the task left out of its scope, and a round of review; undoing it, one more change. Making a task of it costs a small later task, one reworded sentence such as "The author does not repeat the search before the merge"; undoing it, nothing. Letting it through costs nothing today and leaves the wording as it is; undoing it later is the same small task. I recommend making a task of it, since it is one sentence of a decision that this task was not allowed to touch. Its weak point: until that task is done, an agent reading the decision alone may hesitate over the reviewer's repeat. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The two passages are worded by the cycle, since the task gave only drafts that you accepted in meaning. The passage for the reviewer points to the instruction for the author for how to search, and does not repeat the command, so the way of searching stays in one place; the price is that the reviewer reads one more section of another instruction. Repeating the command in both places was not taken, since a later change to the command would then need two edits and could leave them apart. (Technical changes)

## Cost

About 12 minutes of work of the leading agent and the other agents, without the wait for the full tests. The change was written by Claude Sonnet 5.5 (one class below the strongest, chosen because the sentences are binding instructions where the wording is the whole value), reviewed by Claude Opus 5.5 and led by Claude Sonnet 5.5, with 11.2 million tokens, of which 10.8 million were read from a cache. One round of fix and review of the fix, for two Minor findings. The table of stages is in the record of the cycle, linked at the end.

## How to merge

Merge with a merge commit, not a squash and not a rebase: the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — zmiana jest zrobiona i sprawdzona przez recenzenta; jeden punkt poniżej pyta, czy zrobić zadanie z drobnej rozbieżności, którą recenzent znalazł poza tym zadaniem, a scalenie ją przepuszcza.

## Co zobaczysz

Zmieniają się dwie instrukcje dla agentów.

- Gdy agent zmienia zasadę albo regułę — nie liczbę, nazwę, listę ani ścieżkę — szuka teraz innych miejsc, które mówią tę samą zasadę innymi słowami. Szuka po każdym słowie wyróżniającym zasady z osobna, w każdym języku, w którym pisze repozytorium, i czyta trafienia, zamiast szukać po zgadniętych frazach. Lista takich miejsc podana przez zadanie, spec albo plan jest początkiem szukania, a nie pełną odpowiedzią.
- Recenzent zmiany nie bierze już na wiarę wyszukiwania innych miejsc zgłoszonego przez autora ani listy takich miejsc z zadania, specu albo planu. Powtarza wyszukiwanie, zanim się na nim oprze: po samej starej wartości, gdy zmieniła się liczba, nazwa, lista albo ścieżka, po słowach wyróżniających zasady, gdy zmieniła się zasada albo reguła.

### Pod spodem

Zmienia się wyłącznie tekst instrukcji, w dwóch plikach: po jednym fragmencie w każdym. Żaden skrypt ani test się nie zmienia.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Naprawić czy przepuścić

1. Jedna decyzja o tym, jak autor przeszukuje fundament, mówi, że to wyszukiwanie „nie jest powtarzane przed scaleniem”. Nowa instrukcja każe recenzentowi powtórzyć wyszukiwanie autora innych miejsc, które mówią to, co się zmieniło, a tam, gdzie zmieniona zasada stoi w fundamencie, obejmuje to te same wpisy. Recenzent uznał, że to nie sprzeczność: decyzja dotyczy własnego wyszukiwania autora przy pisaniu wpisu, a powtórka recenzenta jest sprawdzeniem twierdzenia. Mimo to agent, który później przeczyta tylko tę decyzję, mógłby wziąć ją za zakaz powtórki i Ty zetkniesz się z tym przy pierwszym takim przypadku. Naprawa w tym PR kosztuje zmianę zatwierdzonej decyzji, którą zadanie wyłączyło ze swojego zakresu, i rundę recenzji; cofnięcie — jeszcze jedną zmianę. Zrobienie z tego zadania kosztuje małe późniejsze zadanie, jedno przeredagowane zdanie, na przykład „Autor nie powtarza wyszukiwania przed scaleniem”; cofnięcie — nic. Przepuszczenie nic dziś nie kosztuje i zostawia brzmienie bez zmian; cofnięcie później to to samo małe zadanie. Rekomenduję zrobić z tego zadanie, bo to jedno zdanie decyzji, której to zadanie nie mogło ruszać. Słaby punkt: dopóki to zadanie nie zostanie zrobione, agent czytający samą decyzję może się wahać nad powtórką recenzenta. Naprawić w tym PR, zrobić z tego zadanie, czy przepuścić? (Findings outside the task's scope, 1)

### Akceptujesz przez scalenie

Scalenie akceptuje te punkty; jeśli któryś Ci nie pasuje, napisz który.

2. Brzmienie obu fragmentów ustaliła pętla, bo zadanie dało tylko szkice, które przyjąłeś co do sensu. Fragment dla recenzenta odsyła do instrukcji dla autora po sposób szukania i nie powtarza polecenia, więc sposób szukania stoi w jednym miejscu; cena to dodatkowa sekcja innej instrukcji do przeczytania przez recenzenta. Powtórzenia polecenia w obu miejscach nie wybrano, bo późniejsza zmiana polecenia wymagałaby dwóch poprawek i mogłaby je rozjechać. (Technical changes)

## Koszt

Około 12 minut pracy agenta prowadzącego i pozostałych agentów, bez czekania na pełne testy. Zmianę napisał Claude Sonnet 5.5 (klasa niżej niż najsilniejsza, wybrana, bo zdania są wiążącymi instrukcjami, w których brzmienie jest całą wartością), sprawdził Claude Opus 5.5, prowadził Claude Sonnet 5.5; razem 11,2 mln tokenów, z czego 10,8 mln odczytane z pamięci podręcznej. Jedna runda poprawki i recenzji poprawki, dla dwóch drobnych uwag. Tabela etapów jest w dzienniku cyklu, do którego link stoi na końcu.

## Jak scalić

Scal commitem scalającym, bez squasha i bez rebase'u: tylko wtedy przetrwa link do dziennika cyklu.

</details>

## Technical changes

Agents get a search by the distinctive words of a changed rule, and the reviewer repeats the author's search before relying on it.

- `b347b850`: `task-cycle/change/SKILL.md` (section 1, in the paragraph of WAY-420, after the sentence on searching with any whitespace) gives the search by each distinctive word of a changed rule, alone, in each language the repository writes, and says that a list of places from the task, the spec or the plan is where the search starts; `task-cycle/review/SKILL.md` (section 1, item *The author's report*) has the reviewer repeat the author's search and such a list before relying on them. The script and its tests are unchanged.
- `233eaec5`: the fix of the two Minor findings of the review of the whole change. The change instruction names the four kinds of change that are no rule as the review instruction does (a count, a name, a list or a path), and the review instruction attaches its pointer to section 1 of the change instruction to "repeat the search" alone, so that "by the old value alone" stands as its own words (the task's answer to its third question). The second finding, a missing sentence in the author's report, was answered in the report of the fix: the change alters no behaviour a user sees in a running product.

## Checks

The full tests were green before the change; the final run on this request is the one of CI.

- Final gate: the CI run on the last head of this request. Its result is added here when it ends.
- Base `1c4e3df4`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #167 (the merged cycle of the base), whose final CI run on its last head `8fad647f` was green: `tests` (Linux) and `tests-windows` both success. The list is empty.
- Foundation check `python -B elements/common/foundation_check.py`: exit 0, 0 errors, no listed line.
- Own-work check of the author: `rg -U` over both files for the terms the two passages share ("distinctive words", "other places that state"); both stand in both, and the review passage points to section 1 of the change instruction for the way of searching. Own-work check of the fix: the search by the new and the old wording finds the four lines of the two passages only. The reviewer repeated the author's search by the words of the rule, in English and in Polish, and found no other file to change.
- Reviewer's checks on the head (exit 0 each): `python -B instruction-files/check_instructions.py .` (0 errors, 0 warnings), `python -B task-cycle/change_file_sizes.py`, the size invariant's test on the base and the head, the tests of skill entry points, instruction files, private paths and skill references, and the check of private paths on both changed files.
- No user interface changes, so there is no screenshot.
- Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

none

## Minor findings

none

## Findings outside the task's scope

The reviewer's one finding outside the task's scope: a small mismatch between the new reviewer instruction and the wording of an approved decision, which the task did not allow to change. It is put to you as item 1 above.

1. In the reviewer's words, from the review of the whole change:

   > **O1 — `foundations/decisions.md`, WAY-33 (the line "The search is not repeated before the merge and
   > leaves no record.") beside the new sentence of `task-cycle/review/SKILL.md:42-46`.** Minor, outside
   > the task's scope: the task changes no foundation entry, and its *Out of scope* leaves the search
   > rules of the foundation as they are.
   >
   > - What: WAY-33 has the author of a foundation change search the whole foundation once and says the
   >   search "is not repeated before the merge"; its *Rejected* turns down "a second search against the
   >   main branch before the merge, with the record of both". The new review sentence has the reviewer
   >   repeat "the author's search for the other places that state what changed", the search of WAY-420,
   >   over the whole repository. Where the rule that changed stands in the foundation — the source case
   >   of the task, where the missed places were decisions D-416 and D-338 of the product — the two
   >   searches cover the same entries, so the reviewer now repeats, for those entries, a search that
   >   WAY-33's sentence read alone says is not repeated.
   > - Why I do not grade it as a contradiction: WAY-33's subject is the author's own search of the
   >   foundation when it writes an entry, and its *Rejected* is a second run by the process against
   >   the main branch with a record; the review sentence ties the reviewer's repetition to the search of
   >   WAY-420, a separate decision, and the task (*Questions to settle*, question 2, *Not chosen*) treats
   >   WAY-33 as a rule of what to find when writing an entry, not of the cycle's change step. A
   >   reviewer's check of a claim is not the author's search run twice.
   > - Why it is worth a human's look: a later agent that reads WAY-33 alone could take "not repeated
   >   before the merge" as forbidding the reviewer's repetition, or the reverse. A wording such as
   >   "The author does not repeat the search before the merge" would remove the reading. This is a
   >   change to a decision, for a task of its own if the human wants it.

## Course of the cycle

- **Task and sources:** independent task "the way: poprawki z przeglądu warstwy AI 9.12 — szukanie innych miejsc po słowach, które niosą zasadę", accepted 2026-12-09; goal: the search for other places of a changed rule goes by its distinctive words, and the reviewer repeats the author's search. Sources: the-way at `1c4e3df4`.
- **Process pin:** none: this is the-way itself.
- **Spec:** none: the task leaves no open design choice; its settlements and answers fix both sentences, and only their final wording was left to the cycle.
- **Route:** one author without a plan, on a class as strong as the leading agent's: two sentences of binding instruction text in two files.
- **Plan:** none
- **Choices:** one beyond the task's content, item 2 above; the other two are in the questions table of the record.
- **Blocking findings left:** none
- **Record:** added after the request opens.
