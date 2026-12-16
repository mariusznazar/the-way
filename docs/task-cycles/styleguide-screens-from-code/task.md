---
title: "the way: przewodnik stylu trzyma reguły ogólne, a ekran już zbudowany wskazuje swój kod jako wzorzec"
status: draft
created: 2026-12-12T12:10
updated: 2026-12-13
tags: [zadanie]
related: "the note of the task's project in the author's notes"
---

# the way: przewodnik stylu trzyma reguły ogólne, a ekran już zbudowany wskazuje swój kod jako wzorzec; decyzja ogólnego znaczenia nie trzyma zastosowań na ekranach

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Przewodnik stylu produktu rośnie z każdym zbudowanym ekranem: zasady startowe każą opisać każdy zapowiedziany ekran — co widać, z czego jest zbudowany, jego stany i komunikaty — a nic w the way nie mówi, co dzieje się z tym opisem, gdy ekran już stoi w kodzie.
- W loop2 przewodnik `guidelines/styleguide-browser-view.md` ma 3113 linii i 325 174 B; część ogólna to ok. 47 tys. tokenów, 14 sekcji ekranów ok. 75 tys. tokenów.
- the way każe dać plik wytycznych agentowi w całości, a zarazem nie dać kawałkowi planu więcej lektury, niż zdoła przeczytać; przy zmianach ekranów loop2 obu reguł nie da się już spełnić, więc planista sam wybiera fragmenty, a w jednym cyklu wykonawcy zabrakło przez to reguł poziomów przycisku i kart.
- Mariusz złamaną zasadę wyglądu spoza fragmentu zobaczy dopiero w końcowym przeglądzie albo wcale, bo przegląd całej zmiany też przestaje się mieścić.
- To samo dzieje się w dzienniku decyzji produktu: decyzja, która nadaje znaczenie roli koloru, zbiera opisy, jak rola stoi na każdym ekranie, aż dobija do limitu 600 słów zdań wiążących; wtedy agent radzi sobie sam — ściska inne zdania, zakłada doraźne decyzje albo przenosi zdania wiążące do przykładów, które nie wiążą.
- Jeśli nic: każda zmiana ekranów loop2 łamie jedną z dwóch reguł the way, problem rośnie z każdym nowym ekranem, a drobna poprawka po uwagach Mariusza dalej wymaga czytania całego przewodnika.
- Jedna zasada dla obu miejsc: reguła ogólna osobno, konkretne ekrany osobno.

### To do

1. `product-guidelines/styleguide/starting_rules.md`, punkt, który zaczyna się od „Add the product's own meanings” (ok. linii 18): opis ekranu — co widać, z czego jest zbudowany, stany z komunikatami — dotyczy ekranu zapowiedzianego, którego nie ma jeszcze w kodzie.
2. `product-guidelines/styleguide/template.md`, sekcja „What each section carries”: sekcja ekranu ma dwie postacie — przed zbudowaniem ekranu opis z punktu 1, po zbudowaniu postać z odpowiedzi na pytania „Jaką postać ma sekcja ekranu już zbudowanego”, „Czy każda reguła z listy… podaje swój powód” i „Od ilu ekranów reguła ekranu przechodzi do reguł ogólnych”; zmiana, która kończy ekran, zamienia jego opis na tę postać w tej samej zmianie.
3. `elements/decisions/template.md`, sekcja „Binding sentences”: reguła o decyzji, która odpowiada na pytanie całego produktu albo całej jego części, w znaczeniu z odpowiedzi na pytanie „Jak brzmi reguła o decyzji…”.
4. `elements/decisions/template.md`, sekcja „Binding sentences”, i `task-cycle/skill/foundation_step.md`, akapit, który zaczyna się od „The foundation step writes the entries the task carries”, zdanie „A question for the human arises only where”: postępowanie agenta, gdy zdanie nie mieści się w decyzji, z odpowiedzi na pytanie „Co robi agent, gdy zdanie nie mieści się w decyzji”, także dla wiersza tabeli ustaleń zadania, z wyjątkiem w WAY-134 z odpowiedzi na pytanie „Czy ta odpowiedź obejmuje też wiersz tabeli ustaleń…”.

## Context

- Źródło: sprawy AIR-853 (przewodnik), AIR-858 (decyzje) i AIR-845 z przeglądu warstwy AI, zeszyt przeglądu warstwy AI w prywatnych notatkach autora (po 14 dniach `ai_review_ledger_archive.md`); kierunek ustalony z Mariuszem w sesjach `/ai-review` 2026-12-12 i 2026-12-13.
- Liczby z loop2 `origin/main` dd0cc826, sprawdzone 2026-12-13: przewodnik jak w *Need* (2,5 znaku na token, jak liczy `task-cycle/slice_size.py`; część ogólna to linie 1–1401, sekcje ekranów od „The screen Mapy” do „The list of accounts”); D-39, D-40 i D-44 mają 594, 599 i 597 słów zdań wiążących; cały dziennik `foundations/decisions.md` 336 643 słów.
- Reguła „wytyczne w całości”: `product-guidelines/reading.md`, zdanie „A guideline file goes to an agent whole: guidelines are short and hold together only as a whole”; limit lektury kawałka: 150 000 tokenów, `task-cycle/slice_size.py`.
- Przebieg w loop2: w cyklach PR #212 (`specjalizacja-w-drzewach`) i #213 (`wyglad-wspolny`) planista dał kawałkom przewodnik po fragmentach; w #213 fragmenty kawałka 11 nie objęły reguł poziomów przycisku i kart, wykonawca szukał ich sam i otworzył plan (`reports/executor-11-report.md:185-192` w zapisie cyklu).
- Decyzje loop2 na limicie: w `siedziba-i-postac` (PR #214) lista ok. 99 słów D-40 trafiła do przykładu `complies`; w `mapy` (PR #215, `reports/foundation-d-report.md:115` zapisu cyklu) ramka wybranego kafelka; w `mapy` powstały też D-504, D-505 i D-506.
- Z plików przewodnika stylu w the way tylko `starting_rules.md` mówi o opisach ekranów; `SKILL.md`, `audit.md`, `settle.md`, `task_document.md`, `recognize.md` i `hand_back.md` ich nie wymieniają (sprawdzone na `foundations` 1bc75435).
- W the way jest już wzorzec w kodzie dla zasad pisania kodu: decyzja produktu wskazuje plik-wzorzec rodzaju kodu, to, co sprawdza skrypt, jest regułą, a reszta wzorca jest przykładem i nie wiąże (WAY-198, WAY-199); przykład „Mockups” szablonu przewodnika mówi, że makieta jest wzorcem, z którym ekran się porównuje, a nie jego specyfikacją.
- Research 2026-12-13 (raporty w katalogu roboczym sesji, nietrwałe; tu źródła, na których stoją pytania):
  - Cursor, https://docs.grok.com/build/agents-window/rules (przekierowanie z cursor.com/docs/context/rules), bez daty: „Point to canonical examples instead of copying code”; „Reference files instead of copying their contents. This keeps rules short and prevents them from becoming stale as code changes.”; „Agent reads a referenced file when it needs it, so tell it what to look for there”.
  - Claude Code, https://code.claude.com/docs/en/best-practices, bez daty: plik instrukcji wymienia „Places where the code is misleading: an old pattern that's everywhere but that new code must not copy”.
  - Augment Code, https://augmentcode.com/blog/how-to-write-good-agents-dot-md-files, 2026-04-22, akt. 2026-06-18 (pomiar dostawcy na własnym benchmarku): „Warning-only documentation consistently underperformed documentation that paired prohibitions with a concrete alternative.”
  - Snyk Labs, https://labs.snyk.io/resources/copilot-amplifies-insecure-codebases-by-replicating-vulnerabilities/, 2024-02-22: Copilot powielił lukę z sąsiedniego pliku — „We've just gone from one SQL injection in our project to two.”
  - Carbon, https://carbondesignsystem.com/elements/color/tokens/, akt. 2026-09-25: tokeny komponentu „are not global tokens like the core tokens and should never be used for anything other than their own component.”
  - Brad Frost, https://bradfrost.com/blog/post/the-design-system-ecosystem/, 2023-09-21: o kompozycjach na poziomie produktu — „It's important to provide guidelines, rationale, and examples for recipes.” i „The gotchas?”
  - Azure Well-Architected, https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record, akt. 2026-04-13: „Avoid making decision records design guides.”
  - Duncan Davidson, O'Reilly Radar, https://www.oreilly.com/radar/coding-agents-love-decision-records/, 2026-10-02: „Small implementation details become rules”; „State each rule once in the ADR that owns it and cross-reference it from other ADRs instead of restating it.”
  - arc42 §9, https://docs.arc42.org/section-9/: zespoły znają decyzję, „as it visible e.g. in source code, but miss the motivation behind that decision”.
  - Czego research nie znalazł: pomiaru, czy oznaczenie pliku jako wzorca albo „nie kopiuj” działa, ani pomiaru, czy lista zakazów pomaga obok kodu.
- Pomiar niezależnej krytyki 2026-12-13 w zapisach 32 cykli loop2 z 2026-11-22…2026-12-12 (od pierwszego przypięcia the way z limitem 600 słów; limit wszedł do the way 2026-11-20, `fa5d349e`): w 15 cyklach agent trafił na limit 600 słów, w 11 z nich w decyzjach, których reguła o decyzji ogólnej nie dotyczy (np. D-379, D-337, D-441, D-329); agent ściął słowa innych zdań wiążących w 10 cyklach (w jednym recenzja znalazła dwa zdania o zmienionym sensie, w innym zginęła lista), założył albo wydzielił decyzję w 4, przeniósł zdania wiążące tam, gdzie nie wiążą, w 4; przewodnik we fragmentach dostali agenci w 6 cyklach, od 2026-12-04.
- Ogólna część przewodnika loop2 też rośnie: ok. 70 KB 2026-11-22, ok. 118 KB dziś; po przycięciu sekcji ekranów kawałek czyta z wytycznymi testów i kodu ok. 112 tys. ze 150 tys. tokenów przed kodem — to zadanie nie zatrzymuje wzrostu reguł ogólnych.
- Dla zadania przygotowawczego w loop2: testy loop2 cytują liniami `decision:` zdania D-40 (34 linie), D-44 (69) i D-39 (9); gdy zdania o zastosowaniach wyjdą z tych decyzji, `foundation_check.py` wskaże te cytaty do przepięcia (WAY-02).
- AIR-845 (zlecenia kroku powrotu i korekt nie wymieniają plików wytycznych) nie dodaje tu pracy: dołączona z ustaleniem, że po scaleniu tej zmiany sprawdza się, czy późniejsze zlecenia wymieniają wytyczne.
- Kolejność względem projektu 4 loop2 („nowy wygląd i samouczek”, plan tego projektu w prywatnych notatkach autora), ustalona z Mariuszem 2026-12-13: (1) doprecyzowanie tego zadania 2026-12-13; (2) cykl tego zadania 2026-12-17; (3) przepięcie `.the-way` w loop2 na głowę `foundations` po scaleniu; (4) zadanie przygotowawcze w planie projektu 4 przed `ekran-wyprawy` (*Preparatory* `yes`), od którego `ekran-wyprawy` zależy: przycięcie sekcji ekranów przewodnika loop2 i podział D-40, D-44, D-39 według reguły o decyzjach, bez żadnego innego cyklu loop2 równolegle; (5) ponowne doprecyzowanie zadania 4 po scaleniu zadania przygotowawczego, stan zadania 4 w planie wraca do `to refine`; (6) po scaleniu zadania przygotowawczego, a przed ponownym doprecyzowaniem zadania 4, jedna zmiana definicji projektu 4 poprawia rzutowane brzmienia D-40 i D-44 według reguły o decyzjach, dla zadań 4–6 naraz (Mariusz 2026-12-13, „1a” na pytanie Q2 w plik przebiegu doprecyzowania w repozytorium produktu, poza tym repozytorium); czy obejmie też rzutowaną D-42, rozstrzyga zatwierdzenie gotowości tej zmiany.
- Odrzucone terminy tej kolejności: przed zadaniem 4 bez zadania przygotowawczego (zadanie 4 i tak do ponownego doprecyzowania, a przewodnik niedocięty); po zadaniu 4 (zadanie 4 powtarza problem limitu D-40 na największym ekranie projektu); po całym projekcie 4 (cztery cykle z przerośniętym przewodnikiem, zadanie 6 pisze D-40 po staremu i trzeba je przebudować drugi raz).
- Świadome ryzyko kierunku: kod pokazuje, jak jest, nie jak ma być — błąd ekranu staje się wzorcem, który agent skopiuje; łapie go recenzja zmiany wobec decyzji fundamentu i reguł ogólnych.

## Questions to settle

- Czy przewodnik stylu trzyma reguły ogólne, a ekran już zbudowany wskazuje swój kod jako wzorzec?
  - Answer: tak — przewodnik trzyma reguły ogólne (role, stany kontrolek, układy, dotyk, przyciski, karty); sekcja konkretnego ekranu istnieje jako opis, dopóki ekranu nie ma w kodzie, a po zbudowaniu wskazuje komponent w kodzie jako wzorzec i numery decyzji fundamentu, które ekran realizuje.
  - Not chosen:
    - wyjątek w `task-cycle/plan/SKILL.md`: plik wytycznych, który sam przekracza limit, kawałek czyta sekcjami — sam przewodnik limitu nie przekracza (dopiero z resztą lektury), więc warunek „by itself” nie zadziała; przewodnik nie ma sekcji „dotyczy każdej zmiany”, na które wyjątek się powoływał; problem przechodzi na recenzenta całej zmiany, który czyta przewodnik, testy i kod razem (ok. 175 tys. tokenów przed diffem)
    - podział przewodnika na pliki według części produktu, każdy z własnym *Applies to* — dzieli rosnący plik zamiast usunąć źródło wzrostu
  - Source: Mariusz, sesja `/ai-review` 2026-12-12: „w przewodniku stylów nie moglibyśmy mieć po prostu ogólnych wytycznych, a w przypadku konkretnych zastosowań to linkować po prostu kod aplikacji jako wzorzec?” i „to jest dobry kierunek”
- Jaką postać ma sekcja ekranu już zbudowanego — co w niej zostaje?
  - Answer: sekcja kurczy się do kilku linii: numery decyzji, które ekran realizuje; jedna linia z plikiem ekranu i tym, czego w nim szukać (np. `src/browser/view/knowledge-screen.tsx` — układ dwóch obszarów, karty, linia stopni); krótka lista reguł tego ekranu, których nie mówi żadna decyzja ani reguła ogólna — zakazy w formie „nie X, tylko Y” i nakazy (np. najmniejsza szerokość kolumny 12em, więc najwęższy obszar mieści dwie kolumny). Reguła, która dotyczy kilku ekranów (np. liczba i jej jednostka złączone twardą spacją), przechodzi do reguł ogólnych. Kod jest wzorcem do porównania, nie specyfikacją, jak makieta: czyta go agent, który zmienia ten ekran albo buduje podobny, i recenzent; wiążą decyzje, reguły ogólne i lista reguł ekranu.
  - Not chosen:
    - same zakazy w jednej linii, bez nakazów — nakazy tego ekranu, których nie mówi żadna decyzja (np. 12em, twarda spacja w sekcji Wiedzy), trzeba przepisać na zakazy albo przepadają
    - nakazy ekranu w decyzji ekranu — D-416 (Wiedza) ma 538 słów, D-329 i D-311 po 599; problem limitu przechodzi do decyzji ekranów
    - sekcja znika: ścieżka do listy plików na końcu przewodnika, zakazy do decyzji ekranu — decyzje ekranów zaczynają rosnąć jak dziś D-40, problem przechodzi do dziennika decyzji
    - sekcja zostaje jako przykład pod `## Examples`, który nic nie wiąże, jak reszta wzorca przy zasadach pisania kodu — zakazy, które żyją dziś tylko w linii „Bad” przewodnika, przestają obowiązywać; daje mniej, niż wymaga cel zadania
  - Source: Mariusz, 2026-12-13, w tej sesji doprecyzowania: „a” na pytanie o postać sekcji, potem po krytyce „1a” na pytanie kontrolne o nakazy ekranu, których nie mówi żadna decyzja
- Jak brzmi reguła o decyzji, która odpowiada na pytanie całego produktu albo całej jego części?
  - Answer: znaczenie reguły w brzmieniu: „A decision whose question holds for the whole product or for a whole part of it — what a role means, which controls the screens build on — answers it without naming how one screen, one endpoint or one other place applies the answer. A use that keeps the answer needs no sentence: the review of each change compares the use with it. A use that departs from it is a question of its own (WAY-19), answered by a decision — the decision of that place or a new one — that names the first as `narrows` (WAY-25).”
  - Not chosen:
    - szkic z sesji `/ai-review` 2026-12-13, tylko o znaczeniach na ekranach, z poprawką „trzymają testy” → „recenzja” — nie obejmuje decyzji typu D-44 (kontrolki), którą następny krok w loop2 ma dzielić; daje mniej, niż wymaga ten krok
    - jak wybrane, a każde zgodne użycie dostaje test — test cytuje zdanie decyzji, więc każde użycie wymaga zdania i wzrost wraca
  - Source: Mariusz, 2026-12-13, w tej sesji doprecyzowania: „2a”, po krytyce; zmiany względem szkicu: bez „since the tests hold it” (w loop2 użycia roli nie sprawdza test, reguła przewodnika „Each role in its meaning” ma *Invariant* `none`), obejmuje decyzje typu D-44, odstępstwo zawsze nosi `narrows` (WAY-25), bez „a term” (znaczenia terminów trzyma słownik)
- Co robi agent, gdy zdanie nie mieści się w decyzji w limitach WAY-05?
  - Answer: agent wydziela część, która może zmieniać się sama, do nowej decyzji (WAY-19), oznaczonej `the cycle's`, więc człowiek widzi ją przy scaleniu (jak D-504 i D-505 w `mapy`); nigdy nie ścina sensu innych zdań i nigdy nie przenosi zdań wiążących do *Verification*, *Rationale*, pary przykładów ani do przewodnika; zatrzymuje cykl pytaniem z statusem `blocked` tylko tam, gdzie żadnej części nie da się wydzielić.
  - Not chosen:
    - każde przekroczenie zatrzymuje cykl pytaniem do człowieka — w 32 cyklach loop2 z 2026-11-22…2026-12-12 stanęłoby 15, co najmniej 11 także po podziale D-39, D-40 i D-44
    - podział ustala doprecyzowanie zadania przed cyklem, gdy wiersz trafia do decyzji bliskiej limitu — nie łapie wykonawców i agentów poprawek, którzy trafili na limit w 5 cyklach; brzmienie pisze cykl, więc doprecyzowanie długość tylko szacuje
    - nic — ścinanie sensu innych zdań, jak w 10 z 15 przypadków, trwa dalej
  - Source: Mariusz, 2026-12-13, w tej sesji doprecyzowania: „3a”, po krytyce i pomiarze cykli loop2
- Czy ta odpowiedź obejmuje też wiersz tabeli ustaleń z dokumentu zadania, którego miejsce (zdanie istniejącej decyzji) nie mieści go w limitach?
  - Answer: tak — cykl zapisuje taki wiersz jako nową decyzję wydzieloną według WAY-19, oznaczoną `the cycle's`, a człowiek widzi ją przy scaleniu; WAY-134 dostaje ten wyjątek od zatrzymania cyklu pytaniem.
  - Not chosen:
    - wiersze z dokumentu zadania zostają przy WAY-134: taki wiersz zatrzymuje cykl pytaniem, a wydzielenie bez pytania dotyczy tylko zdań, których nie niesie żaden wiersz — runda z człowiekiem za każdy taki wiersz; sam cykl `mapy` miał trzy (wiersze 7, 11 i 16, które stały się D-504 i D-505)
  - Source: Mariusz, 2026-12-13, w tej sesji doprecyzowania: „1a”
- Czy każda reguła z listy reguł zbudowanego ekranu podaje swój powód?
  - Answer: tak — każda linia ma krótki powód (np. „najmniejsza szerokość kolumny 12em — żeby najwęższy obszar mieścił dwie kolumny”), jak szablon wytycznych każe regule z *Decision* `none` („A rule with *Decision* `none` carries its reason in one sentence instead”, `product-guidelines/template.md`).
  - Not chosen:
    - linie bez powodu i wyjątek w szablonie dla listy ekranu — sekcja krótsza, ale agent nie wie, po co reguła, i w przypadku granicznym zgaduje
  - Source: Mariusz, 2026-12-13, w tej sesji doprecyzowania: „tak jak rekomendujesz” (pytania z kroku listy decyzji zostawionych wykonawcy)
- Kiedy ekran jest zbudowany, czyli kiedy jego sekcja zmienia postać?
  - Answer: w zmianie, która kończy ekran; dopóki ekran powstaje w kilku zmianach, jego opis zostaje cały.
  - Not chosen:
    - w pierwszej zmianie, która stawia ekran w kodzie — części jeszcze niezbudowane tracą opis i nie mają wzorca
  - Source: Mariusz, 2026-12-13, w tej sesji doprecyzowania: „tak jak rekomendujesz”
- Od ilu ekranów reguła ekranu przechodzi do reguł ogólnych?
  - Answer: od dwóch — przenosi ją zmiana, która dodaje drugi ekran z tą regułą, więc każda reguła ma jedno miejsce.
  - Not chosen:
    - od trzech, jak promocja lokalnego tokenu w systemach projektowych (Curtis, „3 or more”, https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676) — ta sama reguła stoi przez jakiś czas w dwóch sekcjach ekranów
    - bez liczby, ocenia autor i recenzent — za każdym razem ktoś zgaduje
  - Source: Mariusz, 2026-12-13, w tej sesji doprecyzowania: „tak jak rekomendujesz”

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Brzmienia z `foundations/decisions.md` the way na `foundations` 1bc75435; „(fragment)” przy decyzji cytowanej w części, której zadanie dotyka.

- WAY-05 (fragment) — „A decision entry opens with one to three binding sentences that answer its question — in the present tense, describing a state that is to be true, concrete enough to check — and one paragraph of one to three binding sentences for each part of another question that it answers, and may carry a further such paragraph for each part of its own question that it sets apart, no paragraph of binding sentences running past 300 words and the binding sentences of one decision together not running past 600 […]. A field stays in the template only while someone or something reads it, and what a decision forces on later work stands in a binding sentence or a field, never in prose.” — zadanie nie zmienia limitów; dopisuje, co robi agent, gdy zdanie się w nich nie mieści (punkt 4 *To do*).
- WAY-12 (fragment) — „A decision may also carry a pair of examples — a change that complies and one that violates — only for the part of its sentences that no invariant and no test checks, with which an agent compares a change with that part […].” — punkt 4 zakazuje przenoszenia zdań wiążących do pary przykładów.
- WAY-19 — „A number stands for the question a decision answers, carries the product's prefix and is given in the order entries are written; a new question gets the next free number, a question independent of every existing entry included, while a part of another question that an existing entry answers, or a part of its own question that it sets apart, is a sentence of that entry where it cannot change without changing that entry. A new answer to a question the log holds rewrites that question's entry. When a new decision answers a question that an older one answered in passing, the sentence moves to the new decision, and the older one loses it in the same change.” — reguły z punktów 3 i 4 stoją na zdaniu o części, która zmienia się sama.
- WAY-25 (fragment) — „Where two decisions both apply and collide, the one that prevails names the other in *Relations* as `narrows`, and its binding sentences state the area where it prevails; nothing follows along a chain, and two decisions that narrow each other are an error.” — odstępstwo od decyzji ogólnej (punkt 3) zawsze nosi `narrows`.
- WAY-134 (fragment) — „The task's cycle writes each kept row whole in the place its column gives, in the same change as the code […]; where that meaning cannot hold, or the entry needs any other value neither the row nor the cycle's work gives, the cycle asks the human through a blocked draft request rather than write another entry […].” — zadanie zmienia tę decyzję: wiersz, którego miejsce (zdanie istniejącej decyzji) nie mieści go w limitach WAY-05, cykl zapisuje jako nową decyzję wydzieloną według WAY-19, oznaczoną `the cycle's`, zamiast zatrzymać się pytaniem (odpowiedź na pytanie „Czy ta odpowiedź obejmuje też wiersz tabeli ustaleń…”); WAY-134 ma 583 z 600 słów zdań wiążących, więc wyjątek, którego nie zmieści, stoi według tej samej reguły w zdaniu albo decyzji, która nazywa WAY-134 `narrows` (WAY-25).
- WAY-114 (fragment) — „[…] that of every other entry at the merge of the change that holds it […].” — decyzja wydzielona przez agenta (punkt 4) jest oznaczona `the cycle's`, a człowiek przyjmuje jej znaczenie przy scaleniu.
- WAY-168 — „A binding rule of a product's guidelines says what to do and how, and may give a use that follows it and one that breaks it, each in one line; what the guidelines hold that states no rule is an example. A rule that executes a choice of the product with a real cost names by identifier the decision of the product's log that carries the choice, while its reasons and rejected options stand in that decision alone, and a rule that only says how to write code, tests or the look of the product reads `none` in *Decision* and gives its reason in one sentence. A rule names an invariant only where a cheap test of the product's suite checks the rule on a convention of the product's code; a rule no such test can check names none, and the review of each change the rule reaches compares the change with it.” — sekcja zbudowanego ekranu (punkt 2) trzyma się pól reguły.
- WAY-312 (fragment) — „A product's own task cleans its existing guidelines of the sentences that the shared template of a product's guidelines rules out — a rule lists no state of the product's code or of the product and repeats neither a decision of the product's log nor a value taken from a configuration file — and the skills of guidelines carry no step that searches for them.” — opis zbudowanego ekranu jest takim stanem; punkty 1 i 2 usuwają sprzeczność między nim a przepisem zasad startowych.
- WAY-173 (fragment) — „The rules a template of a discipline of the-way carries and what the-way's skill of that discipline proposes bind a product only through a decision of the product's log adopting them […].” — loop2 przejmie zmieniony szablon przez swoją decyzję przyjmującą szablon, po przepięciu `.the-way`.
- WAY-198 (fragment) — „[…] The rest of the exemplar stands there as an example and binds no later code.” — wzorzec rodzaju kodu wskazuje decyzja; kod ekranu wskazany w sekcji (punkt 2) nie jest takim wzorcem i nie wiąże.
- WAY-213 (fragment) — „[…] the agent reads each file named whole, never excerpts of it or a review checklist in its place […].” — zadanie nie zmienia tej reguły; przywraca warunek, w którym da się ją spełnić.
- WAY-293 (fragment) — „In the log of the-way, a rule that stands in one skill or template of the-way stands there with one sentence of its reason. It is an entry of the log only where it carries a choice with a real cost, one for which someone could reasonably propose the rejected way, and the skill or template then names that decision.” — wyznacza *Goes to* wierszy tabeli ustaleń.

## Settlements to record

Candidates: 3 shown, 3 accepted — 2026-12-13

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Sekcja ekranu w przewodniku stylu jest opisem, dopóki ekranu nie ma w kodzie; zmiana, która go kończy, zamienia ją na numery decyzji ekranu, plik ekranu z tym, czego w nim szukać, i krótką listę reguł tego ekranu z powodem każdej, których nie mówi żadna decyzja ani reguła ogólna, a reguła drugiego ekranu idzie do reguł ogólnych; kod jest wzorcem do porównania, nie specyfikacją. | decision | odpowiedzi na pytania „Czy przewodnik stylu trzyma reguły ogólne…”, „Jaką postać ma sekcja ekranu już zbudowanego”, „Czy każda reguła z listy… podaje swój powód”, „Kiedy ekran jest zbudowany…” i „Od ilu ekranów…” | zapisze zmianę tylko jako akapit szablonu bez decyzji, choć ktoś mógłby rozsądnie zaproponować pełny opis ekranu albo czytanie przewodnika sekcjami |
| 2 | Decyzja, która odpowiada na pytanie całego produktu albo całej jego części, nie mówi, jak stosuje odpowiedź jeden ekran czy inne miejsce; użycie zgodne nie dostaje zdania, a odstępstwo jest osobną decyzją, która nazywa pierwszą `narrows`. | sentence of WAY-19 | odpowiedź na pytanie „Jak brzmi reguła o decyzji…” | dopuści zdania o zastosowaniach w decyzji ogólnej albo odstępstwo w decyzji ekranu bez `narrows` |
| 3 | Gdy zdanie nie mieści się w decyzji w limitach, agent wydziela część, która zmienia się sama, do nowej decyzji oznaczonej `the cycle's`, nie ścina sensu innych zdań i nie przenosi zdań wiążących tam, gdzie nie wiążą; pyta tylko, gdy żadnej części nie da się wydzielić. | sentence of WAY-05; zmienia WAY-134, jak *Decisions in play* podaje | odpowiedź na pytanie „Co robi agent, gdy zdanie nie mieści się w decyzji” | zetnie inne zdania albo przeniesie zdania wiążące do przykładów, jak w 10 z 15 cykli loop2 |

## Out of scope

- Przycięcie sekcji ekranów w `guidelines/styleguide-browser-view.md` loop2 i podział D-40, D-44, D-39 — zadanie przygotowawcze w planie projektu 4 loop2 po scaleniu tej zmiany, przez skill przewodnika stylu, własnym cyklem loop2.
