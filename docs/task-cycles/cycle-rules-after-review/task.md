---
title: "the way: cztery zmiany reguł po przeglądzie fundamentu — obejrzenie poprawek, próby skryptów, agent odpowiadający, wersja w produkcie"
status: draft
created: 2026-12-22
updated: 2026-12-22
tags: [zadanie]
related: "the author's project note of the process"
---

# the way: cztery zmiany reguł po przeglądzie fundamentu

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Gdy poprawka po uwagach człowieka zmienia ekran w grze, jedna instrukcja każe autorowi obejrzeć zmianę, a druga zwalnia każdą poprawkę z przejścia przez działający produkt.
- Trzy inne reguły mówią co innego, niż robimy: każą rozważać ręczne próby skryptów the way, uruchamiać agenta szukającego odpowiedzi także przy jednym zadaniu i nie podnosić wersji the way w produkcie po jednej zmianie.
- Odczuwa to Mariusz: dostaje pytania, na które zawsze odpowiada „przepuść”, płaci za osobnego agenta także przy jednym zadaniu i może sam trafić na błąd w zachowaniu gry.
- Bez zmiany pytania wracają, a o tym, czy poprawka zmieniająca zachowanie gry zostanie sprawdzona w działającej grze, decyduje to, której instrukcji posłucha autor.

### To do

1. Poprawka po uwagach człowieka, która zmienia zachowanie widoczne dla użytkownika działającego produktu, przechodzi przez ten produkt w tej części, którą zmieniła.
   - Przechodzi agent, który robi poprawkę: po kodzie, przed jej przeglądem, tą samą metodą i z tym samym raportem co autor zmiany. Przypadki bierze z uwag człowieka i z tych wymagań zadania, których dotyka zmieniony kod. Sprawdza to, czego nie sprawdzają testy.
   - Poprawka samego wyglądu nie ma przejścia z przypadkami: autor sprawdza ją według `task-cycle/change/ui_check.md`, czyli ogląda stany zmienionych elementów i zrzut ekranu.
   - Poprawka bez zmiany zachowania mówi to w raporcie jednym zdaniem. Poprawka, która tylko dołącza zmiany z gałęzi docelowej, przejścia nie ma.
   - Scalenie z gałęzią docelową nie wymaga przejścia ani w zwykłym cyklu, ani w poprawce, także gdy rozwiązanie konfliktu zmieniło to, co widzi użytkownik, w tym sam wygląd. Opis prośby mówi wtedy wprost, że nikt tego nie obejrzał w działającym produkcie, i nazywa miejsce, na które trzeba spojrzeć. Nie mówi tego o części, którą sprawdził przypadek z przejścia poprawki zrobionego po scaleniu. To jedna reguła dla obu przypadków. To sama informacja, bez pytania: stoi w grupie „You accept by merging” i nazywa ekran oraz miejsce na nim. Reguła stoi w jednym miejscu, w punkcie 4 szablonu prośby („Skipped steps and unrun checks”), który odsyła tę pozycję do tamtej grupy, a krok 12 `task-cycle/skill/SKILL.md` i `correction.md` najwyżej do niej odsyłają. Objęcie zwykłego cyklu to rozszerzenie doradcy dnia, spoza wyboru Mariusza. Samego the way reguła nie dotyczy (punkt 2).
   - Błąd znaleziony przy przejściu poprawia ten sam agent, jak autor zmiany. Gdy produkt nie ma ustalonej drogi do działającej wersji, obowiązuje to samo co przy zwykłej zmianie.
   - Poprawka po uwagach recenzenta dalej nie powtarza przejścia, także po przeglądzie poprawki dla człowieka.
   - Recenzent poprawki sprawdza przejście w jej raporcie, a prośba o scalenie mówi o nim tak jak o przejściu autora i podaje stan po poprawce.
   - Z wiążących zdań WAY-406 znika warunek, że po błędzie wykrytym przez audyt procesu przejście staje się osobnym etapem z nowym agentem. Trafia do *Rationale* jako powód, dla którego przejście jest dziś częścią pracy autora. Audyt takich błędów nie liczy, więc warunek nie mógł się spełnić. Zdanie, że poprawka po uwagach recenzenta nie powtarza przejścia, zostaje.
   - Miejsca: WAY-406; `task-cycle/change/ui_check.md`; `task-cycle/change/SKILL.md` (wiersz „a correction for the human's remarks” w tabeli sekcji 1, w sekcji 3 „The one author and the executor of a slice read it”, w sekcji 6 „the fix and a correction report no walk”); `task-cycle/change/walkthrough.md`, wstęp; `task-cycle/skill/correction.md`, akapit od „Take a link to the request”; `task-cycle/review/SKILL.md`, „The walk of the author, or of the executor of a slice”; `task-cycle/skill/request_template.md`, zdania, które mówią o przejściu autora albo wykonawcy kawałka.
2. W samym the way nie ma żadnego przejścia, w tym przez skrypty i ich wydruki: wystarczą testy, a przy skryptach czytających zapisy także jedno uruchomienie na prawdziwym zapisie.
   - Zapisuje to osobna decyzja, która wiąże tylko the way. Produktów nie dotyczy. Zawęża WAY-406 i mówi, że w the way ma przed nią pierwszeństwo.
   - Skrypt, który czyta zapisy cykli, zapisy sesji albo rejestr problemów, autor zmiany tego skryptu uruchamia raz na prawdziwym zapisie i podaje wynik w raporcie. To sprawdzenie autora: bez tabeli przypadków i bez pytania w prośbie o scalenie. Poprawka po uwagach recenzenta go nie powtarza. Gdy prawdziwego zapisu nie ma, raport mówi, że skryptu nie uruchomiono i dlaczego, a prośba podaje to jednym zdaniem w *Checks*, bez pytania.
   - Autor zmiany w the way nie układa przypadków i niczego nie oznacza jako niesprawdzone. W raporcie wystarcza zdanie, że w the way przejścia nie ma. Prośba o scalenie o braku przejścia nie wspomina.
   - Wszystko to dotyczy też poprawek z punktu 1.
   - Miejsca: nowa decyzja w `foundations/decisions.md`; `task-cycle/change/walkthrough.md`, wstęp (przed „Judge first whether the change alters such behaviour”); `task-cycle/change/SKILL.md`, sekcja 3, punkt o `walkthrough.md`; `task-cycle/review/SKILL.md`, ten sam punkt co wyżej; `task-cycle/skill/request_template.md`, punkt 4, „a walk through the running product not performed”, i „Checks”; `task-cycle/plan/SKILL.md`, „A slice that changes what a user sees in the running product”, i `task-cycle/skill/planning.md`, „Where the slice's *Change* alters what a user sees in the running product”, bo oba każą planować przejście kawałka.
3. Agent, który w rundzie doprecyzowania szuka w dokumentach odpowiedzi na pytania, biegnie tylko w rundzie z więcej niż jednym zadaniem.
   - Agent biegnie od chwili, w której runda ma więcej niż jedno zadanie, i zostaje do jej końca, także gdy pytania zostały już tylko w jednym. Gdy człowiek dołoży drugie zadanie w trakcie rundy, agent rusza od następnej tury.
   - W rundzie z jednym zadaniem agent, który je doprecyzowuje, sam pisze każde pytanie do człowieka w pełnej postaci: możliwości, koszty, rekomendacja i jej słaby punkt. Przy każdym pytaniu podaje też, gdzie szukał odpowiedzi. Czyta to sesja prowadząca projekt i krytyk; człowiekowi się tego nie pokazuje.
   - Ten sam agent sprawdza wtedy w źródle każde twierdzenie o produkcie i każdy cytat, które stoją w pytaniu, i zapisuje sprzeczności między źródłami. O tym, jak produkt ma działać, rozstrzyga i wtedy tylko dokument, a nie kod ani wniosek agenta.
   - Sesja prowadząca projekt sprawdza wtedy, czy pytania są kompletne i czy nie pominięto źródła, a potem pokazuje je człowiekowi. Sama odpowiedzi nie szuka. Pytanie niepełne albo z pominiętym źródłem wraca do agenta doprecyzowującego.
   - Pytanie, które agent doprecyzowujący postawił w rozmowie i sam zamknął cytatem z dokumentu, sesja prowadząca pokazuje człowiekowi jako pytanie, cytat i źródło, jak dziś. To, co znalazł w źródłach, zanim postawił pytanie, trafia do dokumentu zadania ze źródłem, też jak dziś.
   - Cytat z dokumentu, który człowiek odrzucił, w rundzie z jednym zadaniem także wraca do człowieka jako pytanie; pisze je agent doprecyzowujący.
   - Niezależna krytyka całego zestawu przed pokazaniem go człowiekowi zostaje w obu rodzajach rund. W rundzie z jednym zadaniem krytyk weryfikuje także te twierdzenia, cytaty i sprzeczności.
   - *Rationale* WAY-155 podaje powód, żeby wrócić do sprawy: w kilku kolejnych rundach z jednym zadaniem do człowieka dotarło pytanie z fałszywym twierdzeniem. Mówi też wprost, że agent szukający odpowiedzi nie wraca wtedy samoczynnie, tylko osobną zmianą. Nikt tych rund nie liczy.
   - Miejsca: WAY-155 i WAY-154; `project-level/lead/skill/SKILL.md`, krok 3, punkty 2, 3, 4 i 6, oraz wzmianki w krokach 0 i „Read each refiner's exact result”; `project-level/lead/answering.md`, wstęp; `project-level/lead/conversation_template.md`, „Ownership and turns”, pola pytania w „Questions”, pole `Next actor` i wiersz `questions` tabeli wyników; `project-level/task/skill/orchestrated_mode.md`, pierwszy punkt „Every question or presentation” i ostatni punkt od „`questions` routes remaining”.
4. Produkt może podnieść wersję the way osobnym krokiem także po jednej zmianie, gdy człowiek tak chce.
   - Osobny krok, który bierze kilka zmian naraz, zostaje jak dziś, bez tego warunku.
   - Pozostałe zasady zostają: jeden commit, a w zadaniu, które potrzebuje nowszej wersji, pierwszy commit jego gałęzi.
   - Decyzja nazywa koszt: osobna prośba i osobny przebieg testów produktu za prawie każdą zmianę the way. Zysk: produkt nie zostaje w tyle.
   - Miejsca: WAY-34 (zdanie wiążące, przykład „a product moves its pin after every change of the-way”, *Rationale* i *Rejected*); `installation/README.md`, „Moving the pin”, „not after every change of the-way”; `README.md`, „or in a step of its own that takes several changes at once”.

### Acceptance criteria

- Po zmianie żadna instrukcja the way nie zwalnia produktu z przejścia poprawki po uwagach człowieka, która zmienia widoczne zachowanie, poza wyjątkiem dla scalenia z gałęzią docelową, i żadna nie każe uruchomić agenta szukającego odpowiedzi w rundzie z jednym zadaniem.
- Produkt, który bierze the way, nie znajduje w instrukcjach zwolnienia z przejścia, które mógłby odnieść do siebie.
- Przed startem cyklu porównano dokument ze scalonym stanem, jak podaje *Context*.

### Questions to settle

- Kto w rundzie z jednym zadaniem układa pytania dla człowieka, gdy nie ma agenta szukającego odpowiedzi?
  - Answer: agent, który doprecyzowuje zadanie, w pełnej postaci i z podaniem, gdzie szukał odpowiedzi; sesja prowadząca projekt sprawdza kompletność i pokazuje pytania.
  - Not chosen:
    - sesja prowadząca sama szuka odpowiedzi i układa pytania — praca zostaje, tylko w najdłużej żyjącej i najdroższej sesji.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „agent doprecyzowujący przy każdym pytaniu podaje też, gdzie szukał odpowiedzi. Dzięki temu sesja prowadząca może wyłapać pominięte źródło bez ponownego szukania.”
- Czy runda ma „więcej niż jedno zadanie”, gdy potwierdzono kilka, ale pytania zostały już tylko w jednym?
  - Answer: tak, agent biegnie wtedy do końca rundy.
  - Not chosen:
    - liczą się zadania, które w tej chwili mają pytania bez odpowiedzi — sesja prowadząca liczy je przed każdą turą, a pytania jednej rundy idą raz jedną, raz drugą drogą.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”.
- Co się dzieje, gdy człowiek w trakcie rundy z jednym zadaniem dołoży drugie?
  - Answer: agent szukający odpowiedzi biegnie od chwili, w której runda ma więcej niż jedno zadanie, i zostaje do jej końca.
  - Not chosen:
    - agent nie rusza do końca rundy — to samo pytanie może trafić do człowieka osobno z każdego zadania, czego zabrania WAY-155.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „agent biegnie od chwili, w której runda ma więcej niż jedno zadanie, i zostaje do jej końca.”
- Czy scalenie z gałęzią docelową wymaga przejścia, gdy rozwiązanie konfliktu zmieniło widoczne zachowanie?
  - Answer: nie, ale opis prośby mówi wprost, że nikt tej zmiany nie obejrzał w działającym produkcie.
  - Not chosen:
    - agent poprawki ogląda także część zmienioną przy konflikcie — nowa reguła i czasem dodatkowy agent, a w zwykłym cyklu dalej nikt by jej nie oglądał.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „gdy rozwiązanie konfliktu zmienia to, co widać na ekranie, opis prośby mówi wprost, że nikt tego nie obejrzał w działającym produkcie. Mariusz wie wtedy, na co spojrzeć.” Rozszerzenie na zwykły cykl, doradca dnia, 2026-12-22: „niech prośba mówi to także w zwykłym cyklu. Zapisz to jako jedną regułę dla obu przypadków, w jednym miejscu”.
- Czy w the way autor układa choć przypadki do ręcznej próby skryptu, a prośba o scalenie wspomina o jej braku?
  - Answer: nie.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „Oba założenia przyjęte.”
- Czy podniesienie wersji the way w produkcie po każdej zmianie jest obowiązkiem?
  - Answer: nie; jest dozwolone, gdy człowiek tak chce.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „Oba założenia przyjęte.”
- Czy agent szukający odpowiedzi sam wraca do rund z jednym zadaniem, gdy do człowieka docierają pytania z fałszywym twierdzeniem?
  - Answer: nie. Uzasadnienie WAY-155 mówi wprost, że powrót nie jest samoczynny i że powodem, żeby wrócić do sprawy, są pytania z fałszywym twierdzeniem w kilku kolejnych rundach z jednym zadaniem.
  - Not chosen:
    - sesja prowadząca projekt zapisuje każdy taki przypadek i po trzech rundach z rzędu sama włącza agenta — stały zapis i dodatkowy krok w każdej rundzie.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „uzasadnienie decyzji ma mówić wprost, że powrót nie jest samoczynny i że powodem są pytania z fałszywym twierdzeniem w kilku kolejnych rundach z jednym zadaniem.”
- Czy zmiana ekranu z rozwiązanego konfliktu, której nikt nie obejrzał, jest w prośbie o scalenie pytaniem do człowieka?
  - Answer: nie, samą informacją w grupie „You accept by merging”; pozycja nazywa ekran i miejsce, na które trzeba spojrzeć.
  - Not chosen:
    - zwykła pozycja z pytaniem — kolejne pytanie, na które człowiek pewnie odpowie „przepuść”, i runda poprawki, gdy odpowie „zrób”.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „pozycja nazywa ekran i miejsce, na które trzeba spojrzeć, żeby nie zginęła wśród innych.”
- Co się dzieje, gdy nie ma prawdziwego zapisu, na którym autor mógłby uruchomić skrypt the way?
  - Answer: raport mówi, że skryptu nie uruchomiono i dlaczego, a prośba o scalenie podaje to jednym zdaniem w *Checks*, bez pytania.
  - Not chosen:
    - mówi to tylko raport autora — człowiek nie wie, że próby nie było.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „3 b”.
- Czy człowiek widzi przy pytaniu, gdzie agent doprecyzowujący szukał odpowiedzi?
  - Answer: nie, czyta to sesja prowadząca projekt i krytyk.
  - Not chosen:
    - tak, jednym wierszem pod pytaniem — dłuższe pytania.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „4 a”.

## Context

- Zakres wybrał Mariusz 2026-12-22. Dowody: the report of the review of the foundation (a private note of the author), pozycje N21 i N20 (punkt 1), N2, N9 i N10 (punkty 2–4).
- Przyjęte słabe strony: przy punkcie 2 mylący wydruk skryptu może przejść; przy punkcie 3 człowiek czasem dostanie pytanie, na które już odpowiedział.
- Poprawka po uwagach człowieka to praca po otwarciu prośby o scalenie (`task-cycle/skill/correction.md`). Należy do niej także odpowiedź „zrób to w tej prośbie”.
- Dowód do punktu 3: na 69 pytań i punktów siedmiu zachowanych rozmów agent znalazł cytat do czterech, każdy tylko do części pytania. Refiner, czyli agent doprecyzowujący zadanie, szuka w tych samych dokumentach wcześniej.
- Dowód do punktu 4: z 20 podniesień wersji w loop2 od 2026-11-15 17 wzięło dokładnie jedną zmianę.
- Po niezależnej krytyce Mariusz przyjął 2026-12-22 poprawki do tego zadania („tak jak rekomendujesz po krytyce”). Stoją w the note of the critique of the decisions (plik w tym samym `_zadania`), w sekcji „Poprawki do dokumentów zadań w doprecyzowaniu”, i są wniesione do tego dokumentu.
- Numery i cytaty dotyczą commita `6f52d5af`, ze scalonym odchudzeniem instrukcji cyklu (the task that slimmed the instructions of the cycle).
- Zadanie idzie po the task on what a decision names as unchecked. Przed startem cyklu trzeba porównać ze scalonym stanem:
  - `task-cycle/review/SKILL.md`: tamto zadanie dopisuje tam sprawdzanie części zdań decyzji;
  - pole *Verification* w WAY-34, WAY-154, WAY-155, WAY-406 i nowej decyzji: pisać w formie z tamtego zadania, bez opisu testów i z krótko nazwaną częścią niesprawdzoną; istniejących par przykładów nie usuwać, tylko poprawić te, które ta zmiana czyni nieprawdziwymi;
  - brzmienie cytatów w *Decisions in play*.
- the task on contradicting sentences może zmienić *Scope* WAY-34. Te dwa zadania nie powinny iść równolegle.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Wpisy, które zadanie zmienia, stoją z pełnym brzmieniem wiążącym, a pozostałe ze zdaniem, którego dotyka.

Zadanie zmienia:

- **WAY-406** — zmiana: dochodzi przejście w poprawce po uwagach człowieka, która zmienia widoczne zachowanie (sam wygląd sprawdza się według `ui_check.md`), warunek „Where the audit of the process shows an error” przechodzi z wiążących zdań do *Rationale*, i dochodzi zdanie w opisie prośby o nieobejrzanej zmianie z rozwiązanego konfliktu, w zwykłym cyklu i w poprawce; reszta zostaje.

  > The author of a change walks through the running product, after the code and before the review, the behaviour a user sees there that the change's tests do not cover, and states the walk in the report the review reads; in a change made from a plan, the executor of each slice that alters such behaviour walks through its slice, read against the passages of the task its handoff gives, save what its slice leaves to a later slice. The walk is required for every change of behaviour that the user sees in the running product — a screen, an answer of an API, a command in a terminal, data the product shows — and the author or the executor judges whether its change is one and says so in its report. The walk follows the method that the author's skill names, which takes its steps and the rules of the walk from the practices this decision's rationale names.
  >
  > A slice of a plan leaves the walk of requirements of the task to a later slice only where the running product does not show its change before that later slice is made; its *Goal* then names the slice that takes the walk over and the requirements it leaves to it, and the executor of that slice draws the cases from them and walks through them with the cases of its own slice. A slice whose change the running product already shows walks through it itself. The review of the whole change checks that each slice that took a walk over walked through the requirements left to it.
  >
  > Where the audit of the process shows an error that the author or the executor let through at the walk, the walk moves to a stage of its own with a new agent; the fix of a review's findings does not repeat the walk.
  >
  > Where the foundation of the product settles no way to the running product, the walk is not performed, with that reason in the report and in the description of the request, and the cycle does not stop; the author or the executor still draws up the cases from the requirements of the task and marks each as unchecked with that reason. A screenshot left unchecked for the same reason stands in the description with the walk as one item, not two.

- **WAY-155** — zmiana: agent szukający odpowiedzi biegnie od chwili, w której runda ma więcej niż jedno zadanie, do jej końca; przy jednym zadaniu pytania pisze agent doprecyzowujący, podaje, gdzie szukał odpowiedzi, i sprawdza twierdzenia o produkcie oraz cytaty, a krytyk to weryfikuje. Zasada, że o tym, jak ma być, rozstrzyga dokument, a nie kod ani wniosek agenta, obowiązuje w obu rodzajach rund.

  > The answering agent answers a refinement question only with a quotation and source from the definition, plan, foundation or other task documents, or with a factual code observation naming file and line; a question about how the product is to be is answered only from a document, never from code or the agent's inference. It reads the round's conversations, makes an unanswered choice a question of decision to the human, as WAY-113 gives it, and brings the same question to the human once while preserving its affected tasks; in the area of the choices a refinement round leaves unanswered, this decision prevails over WAY-114, under which a question goes to the human only where the agent has no recommendation. The project orchestrator presents one round package of these questions, candidate settlements, placement of Human actions and complete wording, together with every quotation answer as question, quotation and source; a quotation answer the human strikes becomes a question to the human, whose answers return to the conversations before fresh refiner turns.

- **WAY-154** — zmiana tylko w pierwszym akapicie: agent szukający odpowiedzi bierze udział w wymianie wtedy, gdy runda go ma.

  > Project refinement resumes from the plan, task documents and one ignored conversation file per task at `.runs/project-refinement/<task-name>.md`, through which fresh parallel refiners, the answering agent and the project orchestrator take serialized turns on each file; the project orchestrator hands agents only its path and routing, never relays its contents, and each refiner ends its turn as `questions`, `waits for task <n>`, `ready for approval`, `plan change` or `obstacle`.
  >
  > Only a refiner changes the task document's body and transfers settled answers with their sources and the ways the human did not choose (WAY-134) into Questions to settle, and it writes besides what the project orchestrator's order asks of it: in the turn in which it first creates the task document, or in the first later turn that can where that turn could not, the line of its task in the backlog the product names (WAY-107), where none stands, with the dependencies the plan gives the task, and, as the rules of the task place give, brings the lines of the tasks tied to its task into agreement with the plan's dependencies, at the same time as the other refiners of the round and with no queue between their writes; the plan, the definition and the foundation stay outside a refiner, and no agent other than the project orchestrator, after the human's word, takes a step that belongs to acceptance, which is moving the line to ready and `ready for cycle`; the project orchestrator records human answers in conversations, owns ordinary plan updates and their log, brings the dependencies in the task lines in step with the plan when the plan's dependencies change, and after the human has accepted a complete task document, one document at a time, changes that document's Status line and moves the task's line to ready, making it already ready where none stands.
  >
  > Agent turns, questions and explicit waits keep the plan task to refine, a presented human package or ready for approval makes it waiting for human, and final acceptance makes both document and plan ready for cycle and removes only that conversation after all settled answers, their sources and the ways not chosen survive in the task document; an explicit wait is logged and its task is proposed again when the named prerequisite is done.

- **WAY-34** — zmiana: osobny krok może wziąć także jedną zmianę the way, gdy człowiek tak chce; krok z kilkoma zmianami zostaje bez warunku.

  > A product uses the-way at a commit pinned in its own repository: its templates, skills and scripts, and the decisions of the-way that bind its work, all come from that commit. A newer version of the process enters a product only in one commit of the product that moves the pin, made when a task of the product needs a change of the process, as the first commit of that task's branch, under which the task's whole cycle works, or in a step of its own that takes several changes of the-way at once.

Zadanie dotyka, a nie zmienia:

- **WAY-113:** „An agent asks in plain conversation text, with no separate question panel: a question of assessment stays open, and a decision question gives the available ways, the cost of each, a recommendation and the weak point of the way recommended.”
- **WAY-164:** „Before its work goes to review, the author of a one-author change names the requirement of the task”
- **WAY-407:** „No one approves the cases of the walk before it is made, and the cycle does not stop for them.”
- **WAY-408:** „The author of a change or the executor of a slice corrects each case that fell wrong before the review, and the correction gets a test at the lowest level that catches the error (WAY-239); each disagreement with the task is an error to correct, not a remark in the margin, and a case that fell wrong does not break off the walk.”
- **WAY-426:** „An agent that takes up work on a project refinement conversation reads its header;”
- **WAY-427:** „The round package for the human carries the full material of every open question all the same:”
- **WAY-430:** „These rules bind the-way alone and no product.” To wzór decyzji, która wiąże tylko the way.

## Settlements to record

Candidates: 9 shown, 9 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Poprawka po uwagach człowieka, która zmienia widoczne zachowanie, przechodzi przez działający produkt w tej części, którą zmieniła; poprawkę samego wyglądu sprawdza się bez przejścia, według `ui_check.md`. | sentence of WAY-406 | *To do* 1; wybór Mariusza z 2026-12-22, pozycja N21 przeglądu i poprawka 2 po krytyce | czy poprawka jest zwolniona z przejścia jak poprawka po recenzencie |
| 2 | W samym the way nie ma żadnego przejścia, w tym przez skrypty i ich wydruki, bo wystarczą testy; skrypt, który czyta zapisy cykli, sesji albo rejestr, autor uruchamia raz na prawdziwym zapisie i podaje wynik w raporcie, a brak zapisu prośba podaje w *Checks* bez pytania; produktów to nie dotyczy. | decision | *To do* 2; wybór Mariusza z 2026-12-22, pozycja N2 przeglądu i poprawka 3 po krytyce; odrzucone: uznać skrypty the way za działający produkt i przechodzić przez nie poleceniem w terminalu — testy często sprawdzają już ten sam wydruk, więc zysk bywa mały | czy oznaczać próbę jako niewykonaną i pytać o nią człowieka |
| 3 | Agent szukający odpowiedzi biegnie od chwili, w której runda doprecyzowania ma więcej niż jedno zadanie, i zostaje do jej końca. | sentence of WAY-155 | *To do* 3; wybór Mariusza z 2026-12-22, pozycja N9 przeglądu; odrzucone: najpierw policzyć w następnych rundach — do wyniku każda runda płaci za agenta; pytanie „Czy runda ma »więcej niż jedno zadanie«, gdy potwierdzono kilka, ale pytania zostały już tylko w jednym?”; pytanie „Co się dzieje, gdy człowiek w trakcie rundy z jednym zadaniem dołoży drugie?” | czy liczyć zadania na początku rundy, czy przed każdą turą |
| 4 | W rundzie z jednym zadaniem pytania do człowieka pisze agent doprecyzowujący i podaje przy każdym, gdzie szukał odpowiedzi. | sentence of WAY-155 | pytanie „Kto w rundzie z jednym zadaniem układa pytania dla człowieka, gdy nie ma agenta szukającego odpowiedzi?” | czy odpowiedzi szuka wtedy sesja prowadząca |
| 5 | Produkt może podnieść wersję the way osobnym krokiem po jednej zmianie, gdy człowiek tak chce. | sentence of WAY-34 | *To do* 4; wybór Mariusza z 2026-12-22, wariant a pozycji N10 przeglądu; odrzucone: zostawić zapis i zmienić praktykę, czyli podnosić wersję dopiero dla zadania, które jej potrzebuje, albo zbiorczo — produkt zostaje w tyle | czy zostawić zakaz podnoszenia po każdej zmianie |
| 6 | Gdy w cyklu albo w poprawce rozwiązanie konfliktu z gałęzią docelową zmienia to, co widać na ekranie, nikt nie musi tego oglądać w działającym produkcie, a opis prośby mówi to wprost, bez pytania, i nazywa miejsce, na które trzeba spojrzeć. | sentence of WAY-406 | pytanie „Czy scalenie z gałęzią docelową wymaga przejścia, gdy rozwiązanie konfliktu zmieniło widoczne zachowanie?”; pytanie „Czy zmiana ekranu z rozwiązanego konfliktu, której nikt nie obejrzał, jest w prośbie o scalenie pytaniem do człowieka?” | czy oglądać tę część i czy powiedzieć o braku obejrzenia |
| 7 | Przejście jest częścią pracy autora i żadne wiążące zdanie nie przenosi go do osobnego etapu po błędzie wykrytym przez audyt. | sentence of WAY-406 | *To do* 1; wybór Mariusza z 2026-12-22, wariant b pozycji N20 przeglądu i poprawka 5 po krytyce; odrzucone: dopisać do audytu procesu pytanie o takie błędy — audyt i tak rośnie | czy zostawić warunek, którego nikt nie sprawdza |
| 8 | W rundzie z jednym zadaniem agent doprecyzowujący sprawdza każde twierdzenie o produkcie i każdy cytat w pytaniu oraz zapisuje sprzeczności źródeł, a krytyk to weryfikuje. | sentence of WAY-155 | *To do* 3; wybór Mariusza z 2026-12-22, poprawka 4 po krytyce | kto sprawdza twierdzenia w pytaniach, gdy nie ma agenta szukającego odpowiedzi |
| 9 | Powodem, żeby wrócić do agenta szukającego odpowiedzi w rundach z jednym zadaniem, są pytania z fałszywym twierdzeniem w kilku kolejnych takich rundach; powrót nie jest samoczynny. Zdanie stoi w *Rationale*, nie wśród wiążących. | sentence of WAY-155 | poprawka 4 po krytyce; pytanie „Czy agent szukający odpowiedzi sam wraca do rund z jednym zadaniem, gdy do człowieka docierają pytania z fałszywym twierdzeniem?” | czy powrót jest regułą, którą ktoś liczy |

## Out of scope

- Klasa modelu autora (N5) zostaje bez zmian.
- Podniesienie wersji the way w loop2.
