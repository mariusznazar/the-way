---
title: "the way: poprawić sprzeczne i nieprecyzyjne zdania, które mogą zmylić agenta"
status: draft
created: 2026-12-22
updated: 2026-12-22
tags: [zadanie]
related: "notatka projektu w prywatnym backlogu autora"
---

# the way: poprawić sprzeczne i nieprecyzyjne zdania, które mogą zmylić agenta

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Część instrukcji i decyzji the way mówi dwie różne rzeczy o tej samej sprawie albo każe zrobić coś, czego nie da się zrobić dosłownie.
- Odczuwają to agenci cyklu, recenzenci i agenci, którzy doprecyzowują zadania.
- Bez zmiany agent może zatrzymać cykl bez potrzeby, pominąć krok albo złamać regułę, choć postępuje rozsądnie. W większości pozycji szkody jeszcze nie znaleziono.

### To do

1. Recenzent całej zmiany uruchamia test rozmiaru funkcji i plików na stanie po zmianie, a na stanie sprzed zmiany tylko wtedy, gdy ten pierwszy coś wymienił.
   - Gdy zmiana nie dotyka żadnego pliku objętego regułą rozmiaru, recenzent testu nie uruchamia. Pisze wtedy w raporcie jedno zdanie, które wymienia zmienione pliki albo ich rodzaj.
   - Miejsca: WAY-361, zdanie wiążące, przykład `complies:` i *Rationale* („costs the reviewer two runs”); `task-cycle/review/whole_change.md`, „The structure of the code the change leaves”, zdanie „Take your numbers from two runs of your own” i punkt „the functions and files over a threshold”.
   - Rozmiary plików z `task-cycle/change_file_sizes.py` i zdejmowanie znaku oczekiwanej porażki zostają.
2. Agent cyklu, który uzna, że cel zadania nie jest wart kosztu, pyta o to w prośbie o scalenie. Zablokowany szkic otwiera tylko wtedy, gdy kod nie może powstać bez zmiany celu.
   - Pytanie jest nowym rodzajem pozycji w grupie „Fix or let through”; scalenie bez odpowiedzi znaczy, że cel zostaje.
   - Brzmienie: „or, in its cycle, in the request, through a blocked draft request where the code cannot proceed without the change (WAY-227)”.
   - Miejsca: WAY-113, koniec trzeciego akapitu; `elements/common/way_of_working.md`, „How a skill asks”, punkt „A question of decision”; `task-cycle/skill/request_template.md`, lista rodzajów pozycji grupy *Fix or let through*. WAY-113 nazywa tę grupę (WAY-287).
3. Recenzent porównuje z wytycznymi każdą zmianę, której one dotyczą, także zmianę samego tekstu.
   - Procedura czytania wytycznych obejmuje też tekst, dla którego produkt ma wytyczne. Brak wytycznych dla tekstu nie jest brakiem do zgłoszenia.
   - Liczy się każda reguła przeczytanego pliku wytycznych, która dotyczy zmienionego tekstu, a nie tylko osobny plik o pisaniu.
   - Miejsca: `task-cycle/review/SKILL.md`, „2. Review”, „compare a change of code with each rule”; `product-guidelines/reading.md`, pierwsze zdanie i „Name the affected work”, zdanie „For each part, settle whether the work changes a user interface”.
4. Przewodnik pracy nad the way odsyła po wybór decyzji do „Reading the foundation” w `elements/common/way_of_working.md`, zamiast kazać czytać każdą decyzję, której *Scope* nazywa dotkniętą część.
   - Miejsce: `agent-instructions/README.md`, „Start a change”, „Before editing, use `foundations/part_map.md`”.
5. Instrukcje mówią, że cykl nie dodaje do backlogu żadnej linii i zmienia w nim tylko linię własnego zadania.
   - Miejsca: WAY-300, koniec drugiego akapitu, koniec przykładu `violates:` i *Rationale* („the cycle only reads it”); `task-cycle/skill/SKILL.md`, krok 13, i `task-cycle/skill/long_checks.md`, „An open task that speeds the check up”, zdanie „The cycle adds and changes no line of the backlog”.
6. Gdy wiersz ustaleń przejmuje praktykę spoza produktu, człowiek widzi pomijane części praktyki także wtedy, gdy wiersz wyprowadził agent.
   - Pytanie, które rozstrzyga taki wiersz, pokazuje te części wśród dróg, zanim zamknie się tabela. Odpowiedź rozstrzyga sam wiersz, więc nie ma drugiego pytania o jego przyjęcie. Odrzucone części trafiają do *Source* wiersza.
   - Gdy z praktyki nic nie odpada, osobnego pytania nie ma i wiersz czeka na przyjęcie w tabeli, jak każdy wiersz wyprowadzony przez agenta.
   - Miejsca: `project-level/task/skill/find_settlements.md`, akapit „A row that adopts a practice from outside the product”; `elements/common/skill/task_variant.md`, „Step 2 — build the table”, punkt „A candidate that adopts a practice”.
   - Słowa „the parts the practice leaves out” zmieniają się na „the parts of the practice the decision leaves out” wszędzie, gdzie chodzi o to, co pomija decyzja: WAY-100 (trzeci akapit), WAY-134 (trzeci akapit, oba przykłady, *Rationale*, *Rejected*), `elements/decisions/template.md` (punkt o *Rejected* decyzji pisanej z wiersza) i `task_variant.md`.
7. Niezmiennik `return-step-record` wymaga zapisu kroku powrotu tylko od zmiany prowadzonej cyklem zadania.
   - Miejsca: `foundations/invariants.md`, `return-step-record`; opis tego wpisu w `elements/invariants/examples.md`, jeśli przestanie się zgadzać.
8. `task-cycle/skill/SKILL.md` mówi jednym zdaniem, z odwołaniem do WAY-229, kto nie pracuje na modelu tańszym niż prowadzący cykl: projektant i recenzent specyfikacji, planista, autor wpisów z planu, krok powrotu zmiany z planem i każdy inny recenzent.
   - WAY-229 się nie zmienia.
9. Pole *Scope* w WAY-27, WAY-100 i WAY-102 wymienia wszystkie części, jak w WAY-09.
   - WAY-34 zostaje bez zmian.
10. Szablon mapy części mówi, że pliki w korzeniu repozytorium mapa wymienia po jednym.
    - Miejsce: `elements/part-map/template.md`, „Assigning files”, punkt „A pattern names a directory”.
11. Z opisu mutowania kodu w głowie znika zdanie „Nothing here binds”. Reszta opisu, z odwołaniem do WAY-402, zostaje.
    - Miejsce: `guidelines/testing.md`, „Mutating the code in the head”. Takie samo zdanie pod „Tests without value” zostaje.
12. Skill wytycznych kodu nie pyta o pojedyncze reguły z zestawu lintera, czyli programu, który szuka w kodzie typowych błędów. O inne reguły, na przykład rozmiaru albo komentarzy, może pytać.
    - Chodzi o dwie reguły szablonu wytycznych kodu, „Size of a function and a file” i „Comments”. Nie należą do zestawu lintera także wtedy, gdy rozmiar mierzy linter.
    - Brzmienie: „never for the single rules of a linter's set”.
    - Miejsca: WAY-174; `product-guidelines/coding/SKILL.md`, „How to show”.
13. Przewodniki wyboru nowych narzędzi nie każą dawać rekomendacji, gdy żadna opcja nie osiąga celu. Pytanie mówi wtedy, że nie rekomenduje żadnej (WAY-113). Tak samo narzędzie, które woli człowiek, nie jest rekomendacją, gdy nie osiąga celu.
    - Miejsca: `new_tools.md` w `product-guidelines/coding/`, `product-guidelines/styleguide/` i `product-guidelines/testing/`. Pliki pozostają identyczne.
14. Czytelnik starego numeru decyzji zaczyna od pierwszego wiersza przeliczeń dodanego po zapisaniu tego numeru, a dopiero potem idzie po kolei.
    - Miejsca: `task-cycle/skill/SKILL.md`, „a reader follows the rows one after the other”; WAY-403, *Rationale*, „the rows are read one after the other”.
15. Gdy pytanie o technologię nie ma rekomendacji, agent od razu mówi, że odpowiedź „wybierz Ty” albo „nie wiem” tu nie wystarcza: człowiek wskazuje opcję albo zmienia cel.
    - Przed odpowiedzią agent nie sprawdza ryzyk żadnej opcji takiego wyboru i mówi to wprost.
    - Gdy człowiek wskaże opcję, agent mówi, że jej ryzyk nie sprawdził, i proponuje, że je sprawdzi, zanim zapisze wybór. Człowiek może odmówić i decyzja nie dostaje wtedy żadnego dodatkowego zapisu.
    - Gdy po zobaczeniu ryzyk człowiek wskaże inną opcję, agent proponuje sprawdzenie także dla niej.
    - Pozostałe wybory tej samej tury idą jak dziś.
    - Miejsca: `project-level/technology/settle.md`, „5. Show” („the option recommended for every choice of the wave”) i „6. Choose” („takes the recommendation”); WAY-138, bo dziś każe sprawdzać tylko opcję rekomendowaną, a pokazanie ryzyk po wyborze podaje jako naruszenie. W WAY-138 zawęzić do wyborów z rekomendacją także przykład `violates:` „the risks are shown only after the human has chosen”, zdanie z *Rationale* „Shown before the choice, a risk can still change it” i odrzuconą drogę „the risks shown after the choice”.
16. Zmiana pola *Verification*, która usuwa stary opis testów albo nazywa część niesprawdzoną i nie zmienia zdań wiążących, nie wymaga zgody człowieka przed kodem.
    - Człowiek przyjmuje ją przy scaleniu, jak dziś zmianę identyfikatora niezmiennika.
    - Zwolnienie nie obejmuje zmiany, po której część zdania wiążącego traci jedyne sprawdzenie, ani dodania lub usunięcia pary przykładów. Tam obowiązuje to, co dziś (WAY-419).
    - Miejsce: WAY-30, drugi akapit wiążący.
17. WAY-114 mówi, że wpis, który zmienia się tylko przez nazwanie części niesprawdzonej, nie trafia do pozycji przyjmowanych przez człowieka, tak jak mówi `task-cycle/skill/foundation_step.md`.
    - Dziś WAY-114 każe przedstawić człowiekowi każdy inny zapisany wpis, więc agent, który czyta tylko ją, pokaże mu takie wpisy znowu.
    - Miejsce: WAY-114, zdanie o każdym innym wpisie.
    - Źródło: PR the-way#183, „Fix or let through”, pozycja 2; dopisał doradca dnia w imieniu Mariusza, 2026-12-23. Decyzję o braku oznaczenia przyjęto w zadaniu z tego PR-a.

### Acceptance criteria

- Zmiana nie usuwa ani nie dodaje żadnej innej reguły niż wymienione w *To do*.
- Przed startem cyklu porównano dokument ze scalonym stanem, jak podaje *Context*.

### Questions to settle

- Co robi krok wyboru technologii, gdy nie ma rekomendacji, a człowiek odpowiada „wybierz Ty”?
  - Answer: agent od razu mówi, że to nie wystarczy, i człowiek wskazuje opcję albo zmienia cel. Po wskazaniu agent mówi, że ryzyk nie sprawdził, i proponuje sprawdzenie przed zapisem.
  - Not chosen:
    - zostawić, jak jest — w rzadkim przypadku jedna wymiana więcej i zgadywanie, dla której opcji sprawdzać ryzyka.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „gdy człowiek wskaże opcję, agent mówi, że jej ryzyk nie sprawdził, i proponuje, że je sprawdzi, zanim zapisze wybór.”
- Czy dopisanie części niesprawdzonej albo usunięcie starego opisu testów w polu *Verification* wymaga zgody człowieka przed kodem?
  - Answer: nie, o ile żadna część zdania wiążącego nie traci jedynego sprawdzenia.
  - Not chosen:
    - zostawić wymóg zgody — agent łamie WAY-30 przy zwykłej poprawce albo zatrzymuje cykl i pyta.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „zwolnienie obejmuje tylko opis testów i nazwanie części niesprawdzonej. Zmiana, po której zdanie wiążące traci jedyne sprawdzenie, dalej wymaga tego co dziś.”
- Czy recenzent może pominąć test rozmiaru, gdy zmiana nie dotyka żadnego pliku objętego regułą?
  - Answer: tak, z jednym zdaniem w raporcie, które wymienia zmienione pliki albo ich rodzaj.
  - Not chosen:
    - test po zmianie zawsze — krótki przebieg przy każdej zmianie tekstów i dalsze odstępstwa od litery.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „3 a”; „zdanie w raporcie wymienia zmienione pliki albo ich rodzaj, żeby pomyłkę dało się zauważyć.”
- Czy *Scope* WAY-34 też się rozszerza?
  - Answer: nie.
  - Not chosen:
    - rozszerzyć na wszystkie części — jedna decyzja więcej do czytania przy każdej zmianie w kilku częściach.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „4 a”.
- Jak człowiek dowiaduje się, co pomijamy z praktyki, której przejęcie proponuje agent?
  - Answer: jedno pytanie rozstrzyga przejęcie praktyki i to, co z niej pomijamy; drugiego pytania o przyjęcie wiersza nie ma.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „Trzy doprecyzowania (N16, N12, #160-4) wchodzą, jak są.”
- Czy brak wytycznych dla tekstu jest w produkcie uwagą do zgłoszenia?
  - Answer: nie.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „Trzy doprecyzowania (N16, N12, #160-4) wchodzą, jak są.”
- Czy narzędzie, które woli człowiek, jest rekomendacją, gdy nie osiąga celu?
  - Answer: nie, wynika to z WAY-113.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „Trzy doprecyzowania (N16, N12, #160-4) wchodzą, jak są.”
- Gdzie w prośbie o scalenie stoi pytanie o cel, który nie jest wart kosztu?
  - Answer: w grupie „Fix or let through”, jako nowy rodzaj pozycji; scalenie bez odpowiedzi znaczy, że cel zostaje.
  - Not chosen:
    - samo „w prośbie”, bez miejsca — agent nie wie, gdzie pytanie wpisać, więc może je pominąć albo dalej otwierać zablokowany szkic.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a, 2 tak. Przyjmuję cały dokument […] z tym dopiskiem do punktu 2, dziesięcioma ustaleniami i trzema rzeczami, które wymieniasz, w tym zmianą WAY-138.”

## Context

- Zakres wybrał Mariusz 2026-12-22 i przyjął go po niezależnej krytyce: niezależna krytyka przeglądu w prywatnych notatkach autora, punkt 19. Dowody i koszty: przegląd fundamentu w prywatnych notatkach autora, pozycje N4, N11–N14, N16, N17, N26, N38, N42, N51, N56, N58 oraz uwagi the-way#160-3, #160-4 i #142-3. Oba pliki leżą wśród prywatnych notatek autora.
- Wszystkie te zdania stoją na commicie `6f52d5af`, ze scalonym odchudzeniem instrukcji cyklu. Odchudzenie żadnego nie usunęło, przesunęło tylko miejsca.
- Do punktu 1: z 33 recenzentów całej zmiany 19 uruchomiło test na obu stanach i ani razu pierwszy pomiar nie zmienił wniosku. 9 nie uruchomiło testu wcale i podało powód.
- Do punktu 6: WAY-134 miała 596 z 600 dozwolonych słów wiążących, więc autor liczy je po podmianie.
- Do punktu 7: z 55 scaleń #127–#181 jedno, #166, poszło bez cyklu i bez zapisu.
- Do punktu 14: numer 502 może stać po lewej stronie dwóch wierszy, 502 → 504 i 502 → 505, i czytany od pierwszego prowadzi do złej decyzji.
- Zadanie idzie po zadaniu o polu z opisem sprawdzeń decyzji i po zadaniu o regułach cyklu po przeglądzie. Przed startem cyklu trzeba porównać ze scalonym stanem:
  - wpisy, które to zadanie zmienia, piszą pole *Verification* w nowej formie, bez opisu testów; dotyczy to przede wszystkim WAY-300, która ma dziś człon `tests:`;
  - `task-cycle/review/SKILL.md`, `task-cycle/review/whole_change.md` i `task-cycle/skill/SKILL.md`, bo tamte zadania też je zmieniają;
  - brzmienie punktu 16 z regułami, które tamto pierwsze zadanie wpisało do `elements/decisions/template.md`, `task-cycle/skill/return_step.md` i WAY-419;
  - WAY-30 i WAY-113 w całości, z oboma scalonymi zadaniami;
  - brzmienie cytatów w *Decisions in play*.
- Cytat „The reminder blocks nothing…” i „At the end of every task cycle…” w liniach `decision:` testów WAY-300 dotyczy pierwszego akapitu, którego zadanie nie zmienia.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Przy wpisach, które zadanie zmienia, stoi zmieniany akapit wiążący, a przy pozostałych zdanie, którego zadanie dotyka.

Zadanie zmienia:

- **WAY-361** — zmiana: stan sprzed zmiany tylko wtedy, gdy test po zmianie coś wymienił.

  > The test of a product's rule of size, when it fails, names every function and file over a threshold with its size, and the reviewer of the whole change runs it as an ordinary test of the product's suite on the state before the change and on the state after it. A product has no command of its own that gives the sizes of functions: the one command that runs all of its tests stays the only one (WAY-16).

- **WAY-113** — zmiana: w cyklu pytanie o cel stoi w prośbie, w grupie *Fix or let through*, a szkic zablokowany tylko wtedy, gdy kod nie może iść dalej.

  > The way recommended gives no less than the goal the material sets to the work — a task's goal in a plan, the need in a task document, the goal and the measure of success of a project definition — and where the goal compares the result with a model, no less than the model gives, feature by feature. A way that gives less stands among the ways, with what it lacks of the goal on its own line, and is never recommended; where no way reaches the goal, the question recommends none and says so. An agent that holds the goal not worth its cost asks that as a question of decision of its own — whether to change the goal, also where no way reaches it — settled where the goal stands: a plan with its owner, a project definition by the approval of its readiness (WAY-118), the goal of an independent task with the human in the same refinement, or in its cycle through a blocked draft request (WAY-227).

- **WAY-300** — zmiana: cykl zmienia w backlogu tylko linię własnego zadania.

  > From the threshold on, the orchestrator reads the product's backlog for an open line of the review of this repository — a line whose name holds the name of the skill `review-foundation` and the name of the repository, which is the same in every cycle, open as the rules of the task place say (WAY-107). Where no such line stands, or the backlog cannot be read, the sentence asks the human to add the task of the review and gives what its name holds, the number of merges, the tag of the last review and the skill that starts the review; where the line stands, the description says nothing of a review. The cycle adds and changes no line of the backlog (WAY-140).

- **WAY-134** — zmiana samych słów „the parts the practice leaves out”; znaczenie zostaje.

  > Where a row adopts a practice from outside the product, the refinement shows the human, among the ways of the question that settles it, the parts the practice leaves out, so that the row's source keeps them as ways not chosen and the decision's rejected options take them; where the source keeps none, the decision names what it takes from the practice in its binding sentences or its *Rationale* as WAY-100 gives and puts no left-out part in its rejected options. In this area this decision prevails over WAY-100, which asks a decision that adopts a practice to put what it leaves out in *Rejected*.

- **WAY-100** — zmiana tych samych słów w trzecim akapicie i pola *Scope*.

  > A decision written from a row of a task's *Settlements to record* takes the ways in its *Rejected* from the row's source, which keeps the parts the practice leaves out where the human weighed them, as WAY-134 gives; there WAY-134 prevails over the paragraph above.

- **WAY-174** — zmiana: „never for the single rules of a linter's set”.

  > The-way's skills `maintain-styleguide`, `maintain-coding-guidelines` and `maintain-testing-guidelines` put to the human every choice they settle for a product's guidelines, a choice they recommend included, and show each in plain words — a styleguide's by what someone using the product sees on the screen, never by the names or values of design tokens, coding guidelines' by their effect on the product, never by the names of a linter's rules or the values of a tool's configuration, and testing guidelines' by their effect on the product, never by the name of a technique or a tool — saying in plain words what a term of the field means before they first use it. The coding-guidelines skill asks for decisions, never for single rules, so that the human adopts a linter's set of rules whole. In the area of the questions these skills ask this decision prevails over WAY-114, under which a question goes to the human only where the agent has no recommendation.

- **WAY-30** — zmiana: zwolnienie ze zgody przed kodem obejmuje też usunięcie starego opisu testów i nazwanie części niesprawdzonej.

  > A change to a decision's *Verification* that adds, removes or renames the identifier of an invariant derived from it, and alters none of its binding sentences, needs no approval before the code. The human who accepts decisions accepts it at the merge, with the list of the request's entries (WAY-114), and the agent making it asks that human no question about it.

- **WAY-138** — zmiana: gdy pytanie nie ma rekomendacji, ryzyka sprawdza się dopiero dla opcji wskazanej przez człowieka, za jego zgodą i przed zapisem wyboru.

  > The step that settles technology, at a project definition or at a task (WAY-267), tests the option it recommends for each choice it settles, one a constraint of the definition or of the task document settles included, with a devil's advocate, a pre-mortem and a search for unknown unknowns; it tests no choice a decision of the foundation holds, a choice the step opened being held by no decision, and no other decision already written is tested afterwards. The risks these tests give are hypotheses with no source, not differences claimed between options, so the critique of the comparison does not strike them, and they stand in the message beside the option recommended before the human chooses. The human who chooses that option takes its risks, and each risk taken reaches the decision of that choice in its *Rationale*, beside the lacks of the option chosen, marked as a hypothesis, through the task document where the step ran at a task.

- **WAY-403** — zmiana tylko w *Rationale*, zdania wiążące zostają: „the rows are read one after the other”.
- **WAY-27** i **WAY-102** — zmiana tylko w polu *Scope*.

Zadanie dotyka, a nie zmienia:

- **WAY-419:** „A reviewer grades as Important a finding that a change leaves a part of a binding sentence with neither a test nor a pair of examples”
- **WAY-34:** *Scope* zostaje bez zmian.
- **WAY-287:** „Another decision may add a kind of item to one of the three groups, naming the group, and the template of a request's description lists every kind.”
- **WAY-227:** szkic zablokowany otwiera się, „when required code cannot proceed without one”.
- **WAY-140:** „the cycle's record of the request and of the task's state in the task's line in the backlog the product names (WAY-107) is no effect of the task”
- **WAY-150:** „In a decision log divided into topical sections, whoever selects picks from the list of sections, by each one's heading and sentence, the sections of the work's topics”
- **WAY-229:** „the spec's designer and reviewer, the planner, the writer of the plan's foundation entries, the return step of a planned change and every other reviewer work on no class cheaper than the orchestrator's”
- **WAY-434:** „The review of each change compares its new and altered sentences with the rules of writing.”
- **WAY-168:** „a rule no such test can check names none, and the review of each change the rule reaches compares the change with it.”
- **WAY-44:** „except the files at the root of the repository, which is the directory of no part and whose files the map names one by one”
- **WAY-402:** „the author of a change checks its tests in every part by mutating the code in their head (WAY-253).”
- **WAY-11:** „A task ends with its return step before its branch is merged”
- **WAY-123:** „where no difference with a consequence remains, the step recommends the simplest and cheapest option.”

## Settlements to record

Candidates: 10 shown, 10 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Test rozmiaru biegnie na stanie sprzed zmiany tylko wtedy, gdy ten po zmianie coś wymienił; zmiana bez pliku objętego regułą testu nie wymaga, a raport wymienia wtedy zmienione pliki albo ich rodzaj. | sentence of WAY-361 | *To do* 1; pytanie „Czy recenzent może pominąć test rozmiaru, gdy zmiana nie dotyka żadnego pliku objętego regułą?” | czy mierzyć zawsze oba stany |
| 2 | Agent cyklu pyta o cel niewart kosztu w prośbie, w grupie *Fix or let through*, gdzie scalenie bez odpowiedzi zostawia cel, a szkic zablokowany otwiera tylko wtedy, gdy kod nie może powstać bez zmiany celu. | sentence of WAY-113 | *To do* 2; wybór Mariusza z 2026-12-22, pozycja N11 przeglądu; pytanie „Gdzie w prośbie o scalenie stoi pytanie o cel, który nie jest wart kosztu?” | czy zatrzymać cykl na podstawie własnej opinii |
| 3 | Cykl nie dodaje linii do backlogu i zmienia w nim tylko linię własnego zadania. | sentence of WAY-300 | *To do* 5; wybór Mariusza z 2026-12-22, pozycja N14 przeglądu | czy dopisać link prośby do linii zadania |
| 4 | Gdy wiersz przejmuje praktykę spoza produktu, także wyprowadzony przez agenta, jedno pytanie rozstrzyga jej przejęcie i to, co z niej pomijamy. | skill or instruction file: `project-level/task/skill/find_settlements.md`, `elements/common/skill/task_variant.md` | *To do* 6; pytanie „Jak człowiek dowiaduje się, co pomijamy z praktyki, której przejęcie proponuje agent?” | czy pytać osobno o przyjęcie wiersza |
| 5 | Zapisu kroku powrotu wymaga się tylko od zmiany prowadzonej cyklem zadania. | invariant | *To do* 7; wybór Mariusza z 2026-12-22, pozycja N17 (a) przeglądu | czy kazać zostawiać ślad także bez cyklu |
| 6 | Skill wytycznych kodu nie pyta o pojedyncze reguły z zestawu lintera, a o inne reguły może. | sentence of WAY-174 | *To do* 12; wybór Mariusza z 2026-12-22, pozycja N58 przeglądu | czy pominąć pytanie o rozmiar i komentarze |
| 7 | Gdy pytanie o technologię nie ma rekomendacji, ryzyka sprawdza się dopiero dla opcji wskazanej przez człowieka, za jego zgodą, zanim wybór zostanie zapisany; „wybierz Ty” nie rozstrzyga takiego pytania. | sentence of WAY-138 | *To do* 15; pytanie „Co robi krok wyboru technologii, gdy nie ma rekomendacji, a człowiek odpowiada »wybierz Ty«?” | dla której opcji sprawdzać ryzyka |
| 8 | Usunięcie starego opisu testów i nazwanie części niesprawdzonej nie wymagają zgody przed kodem, o ile żadna część zdania nie traci jedynego sprawdzenia. | sentence of WAY-30 | *To do* 16; pytanie „Czy dopisanie części niesprawdzonej albo usunięcie starego opisu testów w polu *Verification* wymaga zgody człowieka przed kodem?” | czy zatrzymać cykl i pytać |
| 9 | Przegląd porównuje z wytycznymi także zmianę samego tekstu, a brak wytycznych dla tekstu nie jest brakiem do zgłoszenia. | skill or instruction file: `task-cycle/review/SKILL.md`, `product-guidelines/reading.md` | *To do* 3; pytanie „Czy brak wytycznych dla tekstu jest w produkcie uwagą do zgłoszenia?” | czy zgłaszać brak wytycznych pisania w każdym produkcie |
| 10 | Przewodniki wyboru narzędzi nie rekomendują opcji, która nie osiąga celu, także tej, którą woli człowiek. | skill or instruction file: `product-guidelines/*/new_tools.md` | *To do* 13; pytanie „Czy narzędzie, które woli człowiek, jest rekomendacją, gdy nie osiąga celu?” | czy ulubione narzędzie zostaje rekomendacją |

## Out of scope

- Pozostałe propozycje przeglądu fundamentu, także N1 (a), N15, N24, N25, N39, N43, N49 i N57, które krytyka skreśliła, oraz N22 i N23.
- N20, czyli warunek w WAY-406: niesie go zadaniu o regułach cyklu po przeglądzie.
