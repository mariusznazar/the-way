---
title: "the way: zasady pisania prozy - konkret zamiast ogólnika, czasownik zamiast rzeczownika, dywiz zamiast pauzy"
status: draft
created: 2026-12-06T16:00
updated: 2026-12-22
tags: [zadanie]
related: "the project note in the author's backlog"
---

## Po co to

- **Jak jest dziś:** agenci, którzy piszą po polsku do Jiry i Confluence, mają zasady pisania w zespołowym repo skilli (`a team repository's rules for agents that write Polish text`). the way pisze po angielsku i takich zasad nie ma, a jego pliki `.md` mają ok. 3300 pauz.
- **Kto to odczuwa:** Mariusz przy czytaniu decyzji, skilli i próśb o scalenie w the way, które piszą agenci.
- **Co jeśli nic:** teksty the way dalej mają pauzy, ogólniki i długie zdania z identyfikatorem przy każdym członie, a agenci produktów na the way przenoszą ten styl do komentarzy w kodzie: w loop2 ok. 10 700 linii komentarzy na 53 372 linie kodu i 2 555 odwołań do decyzji; sama reguła o komentarzach w wytycznych kodowania tego źródła nie zamyka.


# the way: zasady pisania prozy

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Teksty the way piszą agenci, a czyta je Mariusz i czytają je agenci produktów; the way nie ma jednego miejsca z zasadami pisania takiego tekstu.
- Teksty mają pauzy, ogólniki i długie zdania z identyfikatorem przy każdym członie, a agenci produktów na the way przenoszą ten styl do komentarzy w kodzie.

### To do

1. Nowy plik `guidelines/prose.md` w formie, którą daje `product-guidelines/template.md`: *Discipline* `prose`, *Applies to* nazywa wszystkie części mapy the way, a `## When to read` mówi: zanim agent napisze albo zmieni tekst the way.
2. Pod `## When to read` plik mówi, których tekstów dotyczy: plików `.md`, wpisów fundamentu, komentarzy, opisów skryptów i komunikatów, które skrypty wypisują, opisu prośby o scalenie z tytułem i wiadomości commitów w repozytorium the way. Nie dotyczy cytatów, zapisów cyklu ani form, które czyta skrypt albo narzuca szablon.
3. Plik mówi, że zasady obowiązują zdanie, które zmiana pisze albo zmienia; reszta akapitu zostaje bez zmian. Zdanie tylko przełamane na nowo w liniach nie jest zmienione.
4. Pod `## Rules` stoi siedem zasad, każda pod własnym nagłówkiem, krótko i z najwyżej jednym przykładem, czyli jedną parą *Good* i *Bad* o tym samym przypadku. *Decision* każdej z nich nazywa decyzję zapisaną z wiersza 4 *Settlements to record*, więc powody stoją w decyzji, a nie w pliku:
   - konkret zamiast ogólnika, wzięty ze źródła; gdy źródło go nie daje, agent go nie wymyśla;
   - nazwa nadana w tekście (werdykt, kategoria, nagłówek grupy) nie służy w sąsiednich zdaniach za zwykły opis; nazwy statusów i pól z narzędzi cytuje się dosłownie;
   - czasownik zamiast rzeczownika w zdaniach („check”, nie „perform a verification”); tytuły i nagłówki mogą być rzeczownikowe;
   - bez efektów retorycznych: kontrastu jako puenty i wyliczania po trzy dla rytmu;
   - jedno zdanie niesie jedną myśl, a wyjątek albo warunek dostaje własne zdanie; bez progu liczby słów. Limity zdań wpisów fundamentu (WAY-05 dla decyzji, jedno zdanie dla niezmiennika, faktu i definicji słownika) mają przed tą zasadą pierwszeństwo;
   - identyfikator decyzji pada raz, na końcu fragmentu, który ta decyzja niesie, a nie przy każdym członie;
   - dywiz zamiast pauzy i półpauzy: ze spacjami jako myślnik, bez spacji w zakresie liczb. Pauza zostaje tam, gdzie należy do formy albo cytatu. Dywiz ze spacją nie zaczyna linii, bo Markdown zrobiłby z niej punkt listy.
5. Zasada o dywizie podaje w bloku kodu gotowe polecenie: `git diff` od `git merge-base HEAD origin/HEAD` do katalogu roboczego, z filtrem `grep`, które wypisuje linie dodane przez zmianę z pauzą albo półpauzą, razem z nazwami plików. Obok stoi zdanie, że nowy plik trzeba najpierw dodać do gita (`git add`), bo inaczej polecenie go pominie. Autor uruchamia je przed oddaniem zmiany i przy każdej linii decyduje, czy znak należy do formy, do cytatu albo do zdania, którego zmiana nie rusza. Nie powstaje nowy skrypt, test ani lista wyjątków.
6. Plik mówi, że przegląd każdej zmiany porównuje jej nowe i zmienione zdania z tymi zasadami, a *Invariant* każdej zasady to `none`.
7. `AGENTS.md`, sekcja `## Guidelines`: trzecia linia, która każe przeczytać `guidelines/prose.md`, zanim agent napisze albo zmieni tekst the way, i nazywa wprost także komentarz, opis prośby o scalenie i wiadomość commita.
8. Decyzja WAY-09, mapa części (`foundations/part_map.md`, wpis `agent-instructions`, słowa „for the guidelines of the-way's own code that those instructions point to”) i `README.md` (punkt „`guidelines/` — the coding and testing guidelines of the-way's own code”) mówią, że katalog trzyma także wytyczne pisania tekstu the way. W WAY-09 zmienia się zdanie wiążące i przykład w *Verification* („so do the guidelines of the-way's own code and tests”). We wpisie mapy nową treść niesie osobne, dodane zdanie, a stare długie zdanie zostaje. W zmienionym punkcie `README.md` pauza staje się dywizem, choć sąsiednie punkty ją zachowują (pytanie 3).

### Acceptance criteria

- `guidelines/prose.md` i pozostałe zdania napisane w tej zmianie trzymają się siedmiu zasad.
- Polecenie z punktu 5 uruchomione na gałęzi tej zmiany wypisuje tylko linie, w których znak należy do formy, cytatu, niezmienionego zdania albo samego polecenia.

### Questions to settle

- Czy zamieniać istniejące pauzy w całym repozytorium, czy zasady obowiązują tylko w nowym tekście?
  - Answer: zasady obowiązują tylko w nowych i zmienianych tekstach; starych pauz w repozytorium nie zamieniamy.
  - Source: Mariusz, 2026-12-22, polecenie startu doprecyzowania: „zasady obowiązują tylko w nowych i zmienianych tekstach, starych pauz w repozytorium nie zamieniamy”
- 1. Gdzie są zasady i kogo wiążą: samo the way czy także teksty pisane w produktach?
  - Answer: w nowym pliku `guidelines/prose.md`, do którego odsyła jedna linia `AGENTS.md`; wiążą tylko the way. Słaby punkt przyjęty: komentarze w produktach poprawią się dopiero pośrednio.
  - Not chosen:
    - zasady we wspólnej części procesu, wiążące też teksty produktów - zmiana kilku skilli; produkt może pisać w innym języku i dostaje regułę, o którą nie prosił
    - całe zasady wprost w `AGENTS.md` - ładują się w każdej sesji, także gdy nikt nie pisze tekstu, wbrew WAY-128
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1a”, „zostaje przy the way; produktów nie wiążemy, komentarze w nich ma już WAY-423”
- 2. Których tekstów the way dotyczą?
  - Answer: wszystkich, które agent pisze do repozytorium the way, z komentarzami, opisami skryptów i ich komunikatami, oraz opisu prośby o scalenie i wiadomości commitów; bez cytatów, zapisów cyklu i form, które czyta skrypt albo narzuca szablon.
  - Not chosen:
    - tylko pliki `.md` - taniej w przeglądzie, ale omija prośby o scalenie, które czyta Mariusz, i komentarze
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2a”
- 3. Co znaczy „zmieniany tekst”: zdanie czy cały akapit, którego dotyka zmiana?
  - Answer: zdanie, które zmiana pisze albo zmienia. Słaby punkt przyjęty: w jednym akapicie będą obok siebie pauzy i dywizy, a stare teksty czyszczą się wolno.
  - Not chosen:
    - cały akapit albo punkt listy - większe diffy i ryzyko zmiany znaczenia tekstu, którego zadanie nie dotyczyło
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „3a”, „zdanie, którego zmiana nie rusza, zostaje”
- 4. Które zasady wchodzą?
  - Answer: pięć z pierwotnej notatki i dwie nowe: jedno zdanie niesie jedną myśl, a identyfikator decyzji pada raz, na końcu fragmentu. Zasady w pliku są krótkie: zasada i najwyżej jeden przykład. Sam plik trzyma się własnych zasad.
  - Not chosen:
    - tylko pięć zasad z notatki - nie usuwa długich zdań z identyfikatorem przy każdym członie, które audyt loop2 wskazał jako wzór
    - zasada źródła o kalkach z polskimi czasownikami położenia i ruchu - dotyczy polszczyzny
    - zasada źródła „czynność człowieka wykonuje człowiek” - w the way czynności naprawdę wykonują skill, cykl i skrypt
    - zakaz źródła na „warto zauważyć”, „kluczowy” i „zarówno…, jak i” - „worth noting” i „crucial” nie ma w repozytorium ani razu
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „4a”, „siedem zasad w pliku ma zostać krótkie: zasada i najwyżej jeden przykład. Pominięcie trzech zasad źródła przyjęte. Sam plik ma się trzymać własnych zasad.”
- 5. Czy pauz pilnuje skrypt, czy przegląd zmiany?
  - Answer: przegląd zmiany, a plik podaje autorowi gotowe polecenie, które wypisuje dodane linie z pauzą albo półpauzą.
  - Not chosen:
    - test w bramce - wymaga utrzymywania listy form i cytatów, a fałszywy alarm blokuje scalenie
    - sam przegląd bez polecenia - agenci stawiają pauzy odruchowo, więc przegląd dostaje uwagi, których autor mógł tanio uniknąć
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „5a z jednym dodatkiem”, „samo `git diff` z filtrem, bez nowego skryptu, testu i listy wyjątków”, „Bramki (b) nie robimy”

## Context

- Źródło zasad: `polish_text.md` w zespołowym repozytorium skilli (rewizja 4a52128) i notatka Mariusza o stylu komunikacji, sekcje „Tekst publiczny” i „Różnica wobec domyślnego głosu modelu”. Repozytorium the way nie może na nie wskazywać, bo jego czytelnicy ich nie otworzą (WAY-27); decyzja opisuje w *Rationale*, co w nich jest.
- Raport pochodzenia słabości z audytu kodu loop2 z 2026-12-13 („W1”) wskazuje tekst the way jako wzór stylu komentarzy loop2: „the-way's own text, which a loop2 agent reads by the thousand lines in every cycle, uses exactly this register. It is made of long run-on sentences with an id behind every clause, and the-way's own scripts write docstrings the same way.” Raport oznacza to jako wniosek z odczytu, nie pomiar przyczyny.
- W `src/` loop2 było wtedy ok. 10 700 linii komentarzy na 53 372 linie kodu i 2 555 odwołań `D-nnn`.
- Agent produktu nie czyta kodu skryptów the way, tylko je uruchamia; styl niesie przede wszystkim proza skilli, czytana w każdym cyklu (pomiar 2026-12-16). Komentarze w kodzie the way ma już objęte regułą `### Comments` w `guidelines/coding.md` (WAY-424).
- Stan przy rewizji 52807c1d: 3404 pauzy w plikach `.md`, 889 w plikach `.py`. Przybliżony pomiar własnym skryptem: w plikach `.md` katalogu `task-cycle/` mediana zdania to 28 słów, a 383 z 1404 zdań ma ponad 40 słów; w `foundations/decisions.md` mediana to 34 słowa, a 1540 z 3639 zdań ma ponad 40.
- Część pauz jest elementem formy, którą czytają skrypty: nagłówek decyzji `### WAY-NN — pytanie` (`elements/common/foundation_check.py`), linia stanu prośby o scalenie `**State: ready** — …` (`task-cycle/request_check.py`), `dropped — approved by human` (`project-level/plan_check.py`).
- Równolegle idzie cykl, który zmienia `task-cycle/skill/planning.md`, `task-cycle/skill/foundation_step.md` i `task-cycle/change/SKILL.md`; to zadanie ich nie zmienia.
- Prowadzący cykl i recenzent całej zmiany wybierają już dziś każdy plik z `guidelines/`, którego *Applies to* nazywa dotkniętą część (WAY-213), więc skille cyklu zostają bez zmian.
- Pilnowanie przez przegląd nie potrzebuje mechanizmu z WAY-133: żadna z tych zasad nie musi zachodzić za każdym razem.
- Polecenie sprawdzone 2026-12-22 w Git Bash: `git diff --no-color -U0 $(git merge-base HEAD origin/HEAD) | grep -E '^\+\+\+ |^\+.*(—|–)'` wypisuje dodane linie z tymi znakami i nagłówki plików. Nieśledzonego pliku `git diff` nie pokazuje, dopóki nie zostanie dodany do gita.
- `instruction-files/check_instructions.py` czyta tekst w odwróconych apostrofach z ukośnikiem jako ścieżkę, więc polecenie stoi w bloku kodu.
- Zmiana idzie procedurą `agent-instructions/README.md` repozytorium the way.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- Zadanie zmienia: katalog `guidelines/` trzyma także wytyczne pisania tekstu the way, nie tylko kodu i testów. Zmianę obejmuje wybór w pytaniu 1.

  > **WAY-09** What may enter the process repository?
  >
  > On the main branch, this repository holds `foundations/` with the entries of the-way itself, a directory for each part of the process other than `repository`, which the part map of the-way names with its files, the files that configure the whole repository, which its part map gives to the `repository` part (WAY-44), the root agent instruction files, the project skill entry points under `.claude/skills/` and `.agents/skills/`, the copies of the cycle's agent type definitions under `.claude/agents/`, the CI configuration under `.github/workflows/` and the directory `guidelines/` with the guidelines of the-way's own code and tests, which the map gives to `agent-instructions` (WAY-44, WAY-167), a `README.md` that describes the repository and a `LICENSE` that gives the terms on which others may use the-way. A directory reaches the main branch only once it holds what its part requires: an element its template and rules, examples or a pointer to entries of the-way that serve as its examples, and a skill that writes its entries; any other directory what the sentence of its part in the part map names. The entries in `foundations/` are checked by `elements/common/foundation_check.py`.

- Bez zmiany: plik dyscypliny `prose` nazywa się `guidelines/prose.md`.

  > **WAY-167** Where do a product's guidelines stand, and what are their files named?
  >
  > A product's guidelines are written by hand and stand outside its foundation, in the directory `guidelines/` at the root of its repository: a file `guidelines/<discipline>.md` for each discipline of work on the product it keeps guidelines of, save the styleguide and coding disciplines. The guidelines of the styleguide discipline stand in a file `guidelines/styleguide-<part>.md` for each user interface of the product, `<part>` being the identifier of the part of the product's map whose files draw that user interface; those of the coding discipline stand in a file `guidelines/coding.md`, which holds the product's standing checks, the rules of the whole of its code and a table naming each other file of the discipline with when to read it, and in a file `guidelines/coding-<kind>.md` for each kind of code that has an exemplar, which holds that exemplar and its rules, `<kind>` being the identifier of the kind that the decision designating that exemplar gives. The directory `guidelines/` belongs to the part of the product's map whose files direct whoever carries out its tasks, as its instruction files and skills do.

- Bez zmiany: z niej wynika forma zasady.

  > **WAY-168** What does a rule of a product's guidelines hold beside the foundation entries that carry it?
  >
  > A binding rule of a product's guidelines says what to do and how, and may give a use that follows it and one that breaks it, each in one line; what the guidelines hold that states no rule is an example. A rule that executes a choice of the product with a real cost names by identifier the decision of the product's log that carries the choice, while its reasons and rejected options stand in that decision alone, and a rule that only says how to write code, tests or the look of the product reads `none` in *Decision* and gives its reason in one sentence. A rule names an invariant only where a cheap test of the product's suite checks the rule on a convention of the product's code; a rule no such test can check names none, and the review of each change the rule reaches compares the change with it.
  >
  > A change writes a reason of its own for a rule that reads `none` in *Decision* only where the agent set the rule itself. For a rule the change does not set, or one set by a human's settlement that gives no reason, and for which no source gives the reason, the reason reads `reason unknown`, and the reason the agent would give goes to the human as a question, never into the rule.

- Bez zmiany: przez nią plik trafia do zleceń cyklu.

  > **WAY-213** How do the agents of a task's cycle read the product's guidelines?
  >
  > In the task cycle the orchestrator selects by `product-guidelines/reading.md` the product's guidelines of the parts each agent's work touches — every file whose *Applies to* names such a part, a file of a kind of code only where its row's *When to read* in `guidelines/coding.md` also matches the work — and names those files in the handoff of every other agent that writes or reviews the spec, plans, makes the change or reviews a part of it, for a slice through the *Read* of its plan, which the planner proposes and the orchestrator checks; the agent reads each file named whole, never excerpts of it or a review checklist in its place, while the reviewer of the whole change selects the guidelines of its own review. The orchestrator reads the guidelines of the task's parts once, and those of a part the spec or plan adds when it adds it, and names in each handoff the files of the parts that agent's work touches, with no record of its reasons, no check of the selection by the agent that receives it and no step of its own revisiting the selection at each handoff; an agent whose work reaches a part the selection did not cover reads that part's guidelines itself and names the reach in its report. With the styleguide, the planner and the author working without a plan read the order of work the template gives, never as a rule — the environment and the library first, then the values in their source, then one screen, then its states — and follow it or explain departing from it.

- Bez zmiany: linia w `AGENTS.md` odsyła, a zasady są w pliku.

  > **WAY-128** What may a line of an instruction file that a tool loads into every session hold, and where does any other rule stand?
  >
  > A line for a file that an agent's tool loads into every session — one the skill of `instruction-files` proposes, or one a change to the-way's repository instruction files adds or rewords — is one that every session needs or that points to work an agent would not otherwise find, that an agent could not read from the repository or from general knowledge, and without which an agent would go wrong; where an agent may not recognise the moment such a pointer is for, its condition is worded as an agent meets that moment, and the rule it points to stands whole in that file only once records of agents' work show they missed the reworded pointer. Any other rule the skill proposes or such a change adds stands where what calls for it reaches the agent: a rule for some files in a file the tools load with those files, a rule for an activity in the steps of the skill that carries out that activity or in the file that leads it, and knowledge needed now and then in a file such a step or line points to. Lines that stand unchanged are not bound by it, and the lines of process skills and their entry points answer to WAY-35, WAY-127 and WAY-256, and to the text the installer writes in an entry point, instead.

- Bez zmiany: linia w `AGENTS.md` niesie zapisaną decyzję.

  > **WAY-130** When does a rule enter an instruction file, and when does it leave?
  >
  > The skill of `instruction-files` proposes a rule, and a change to the-way's repository instruction files adds one, only to remove a mistake agents made more than once, found in records of their work, and names that mistake where it proposes or adds the rule, unless the rule carries a decision the repository records or a step of an activity in the file that leads that activity. The skill proposes to take out a rule added for a mistake once that mistake can no longer be named, or once agents working without it show that it is not needed.

- Bez zmiany: zasady są wzięte spoza repozytorium, więc decyzja nazywa, co z nich bierze, a w *Rejected* podaje, co pomija.

  > **WAY-100** When does a method or practice borrowed from elsewhere bind a product?
  >
  > A method or practice borrowed from outside a product binds its way of working only through a decision that names what is adopted, where it applies, and why. When an agent recognizes a likeness to a method or practice no decision has adopted, it asks a human before treating it as a rule.
  >
  > A decision that adopts a method or practice from outside names the practice and what it takes from it, in its binding sentences or its *Rationale*, and puts what it leaves out of the practice in *Rejected*. Its source is the place the practice was in fact taken from, found by following the trace of that taking, never a document that only describes the practice: the decision names that source in *Based on*, or, for a source a reader of the repository cannot open, describes in *Rationale* what was seen there and says that the source is not open to that reader (WAY-27). A list of what is taken from one source is no decision: each rule taken stands in the decision that carries it (WAY-19).
  >
  > A decision written from a row of a task's *Settlements to record* takes the ways in its *Rejected* from the row's source, which keeps the parts the practice leaves out where the human weighed them, as WAY-134 gives; there WAY-134 prevails over the paragraph above.

- Bez zmiany: źródła zasad są prywatne, więc wpis je opisuje i na nie nie wskazuje.

  > **WAY-27** Where may this repository point for its reasoning?
  >
  > Nothing in this repository points to a source outside it that its readers cannot reach: every entry carries its whole reasoning, and what is seen only in such a source is described in the entry instead of being pointed to. The one exception is the places where the work of the-way lies — the place of its tasks and the rules of that place, the register of problems and the results of the audit — which are no source of reasoning, and a file that needs one names it by a key of the locations file of WAY-320, never by a path.

- Bez zmiany: jej limity zdań mają pierwszeństwo przed zasadą jednej myśli w zdaniu.

  > **WAY-05** How is a decision entry written?
  >
  > A decision entry opens with one to three binding sentences that answer its question — in the present tense, describing a state that is to be true, concrete enough to check — and one paragraph of one to three binding sentences for each part of another question that it answers, and may carry a further such paragraph for each part of its own question that it sets apart, no paragraph of binding sentences running past 300 words and the binding sentences of one decision together not running past 600, followed by fields a script or an agent reads, then rationale and rejected options in prose, which, where the entry's author writes it rather than quotes a source, names no file, script or count — a count being how many files, tests or entries of its foundation the product holds; a measurement the choice rests on may stand, with what was measured and under which conditions, never as a general bound — nor what the process's own tools do or lack today, and does not tell how the decision was reached. A field stays in the template only while someone or something reads it, and what a decision forces on later work stands in a binding sentence or a field, never in prose. An example in `elements/decisions/` names a decision of the log by its number instead of copying it.
  >
  > The check of the foundation reports as an error a paragraph of binding sentences that runs past three sentences or past 300 words, or binding sentences that together run past 600 words, in a decision that a change adds or whose binding sentences it alters, a different division of them into paragraphs included; any other decision over a limit stands in a list the check prints, and the list stops no change.
  >
  > Where a sentence does not fit a decision within these limits, the agent writing the entry moves a part that can change on its own (WAY-19) into a new decision, which a task's cycle marks `the cycle's` so that the human sees it at the merge (WAY-114), and neither drops a meaning of the other sentences nor moves a binding sentence into *Verification*, *Rationale*, a pair of examples or a file of guidelines. It stops to ask the human, in a task's cycle at a blocked draft request, only where no part can be split off. A kept row of a task's *Settlements to record* that the decision its column names cannot hold within these limits is written as such a new decision, and in this area this decision prevails over WAY-134 and over WAY-114, so that the human sees that decision at the merge although the row was accepted with the task document.

- Bez zmiany: treść komentarzy i to, których komentarzy sięga reguła `### Comments`, zostaje; nowe zasady dotyczą zdań, które zmiana w komentarzu pisze albo zmienia.

  > **WAY-424** Which comments of the-way's code does its rule of comments reach?
  >
  > The rule `### Comments` of the-way's coding guidelines reaches the comments a change writes and, with a function a change alters, the docstring and every comment of that function, and the description at the head of a file where the change alters what it says. What agents copy or are told to read stands in the form of the rule also where no change touches it: the exemplar of each kind of the-way's code and the description at the head of `elements/common/decision_index.py`.

- Bez zmiany: polecenie autora niczego nie testuje i nie rozstrzyga, wypisuje linie do oceny.

  > **WAY-16** How are the checks of invariants run?
  >
  > One command runs all of a product's tests, the tests of its invariants among them — the same command for an agent, for a human and for whatever runs it when a change is merged — and no list of checks written by hand stands beside it. In CI that command runs on every merge request and on every system the product runs on, with `.the-way` at the commit the product pins (WAY-34), from a file of CI configuration that the product writes itself by the description the-way gives, and the installer writes none. The result of each such run is a check the repository requires before a merge, and the owner of the repository may bypass it.

## Settlements to record

Candidates: 5 shown, 5 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Teksty the way pisze się według zasad z `guidelines/prose.md`, które wiążą tylko the way, a nie produkty. | decision | pytanie 1 | czy zasady wchodzą do skilli i szablonów, które bierze produkt |
| 2 | Zasady dotyczą każdego tekstu, który agent pisze do repozytorium the way, opisu prośby o scalenie i wiadomości commitów, a nie dotyczą cytatów, zapisów cyklu ani form, które czyta skrypt albo narzuca szablon. | decision | pytanie 2 | czy zamienić pauzę w nagłówku nowej decyzji i czy zasady obejmują komentarze |
| 3 | Zasady obowiązują zdanie, które zmiana pisze albo zmienia; reszta akapitu i stare teksty zostają. | decision | pytanie 3 i pierwsze pytanie o istniejące pauzy | ile tekstu wokół zmienianego zdania przepisać |
| 4 | Tekst the way trzyma się siedmiu zasad: konkret zamiast ogólnika; nazwa nadana w tekście nie służy za opis; czasownik zamiast rzeczownika; bez efektów retorycznych; dywiz zamiast pauzy i półpauzy; jedno zdanie niesie jedną myśl; identyfikator decyzji pada raz, na końcu fragmentu, który ta decyzja niesie. Pięć pierwszych jest wziętych z prywatnych zasad autora the way, dwie ostatnie są własne, a limity zdań wpisów fundamentu mają pierwszeństwo przed zasadą jednej myśli. | decision | pytanie 4 | które zasady przenieść, czy zapisać ich przejęcie i czy dzielić zdania wiążące decyzji ponad limit WAY-05 |
| 5 | Zasad pilnuje przegląd zmiany, a autor przed oddaniem sam przegląda dodane linie z pauzą albo półpauzą, które wypisuje gotowe polecenie; nie ma testu ani skryptu. | decision | pytanie 5 | czy dodać test w bramce |

## Out of scope

- Zamiana pauz i przepisywanie tekstów, których zmiana nie dotyka.
- Zasady pisania w produktach i zmiana skilli cyklu.
