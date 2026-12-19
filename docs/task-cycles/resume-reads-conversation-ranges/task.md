---
title: "the way: sesja prowadzenia projektu przy wznowieniu czyta z rozmowy doprecyzowania zakresy, a nie wszystkie tury"
status: draft
created: 2026-12-18T20:05
updated: 2026-12-18
tags: [zadanie]
related: "the project note in the author's notes"
---

## Po co to

- **Jak jest dziś:** sesja, która prowadzi projekt w the way (rozmawia z refinerami zadań, zbiera pytania do Mariusza, pilnuje planu), przy każdym wznowieniu ma według instrukcji przeczytać wszystkie tury rozmowy doprecyzowania zadania. Taka rozmowa rośnie z każdą rundą — rozmowa zadania 6 projektu 4 loop2 (samouczek) waży 446 KB, ok. 140 tys. tokenów, więcej niż połowa okna sesji.
- **Kto to odczuwa:** Mariusz w rachunku za tokeny i w limicie tygodniowym. 18.12 sesja prowadzenia projektu 4 loop2 wymieniała się na świeżą siedem razy, ostatnia urosła do 250 tys. tokenów w 40 minut; każda wymiana zapisuje cały kontekst od nowa. Nowa sesja, która posłucha instrukcji dosłownie, przepełni okno, zanim zacznie pracę.
- **Co jeśli nic:** każdy projekt z długim doprecyzowaniem zadania zjada kontekst tak samo, a sesje prowadzenia ratują się lokalnymi obejściami spisanymi w notatkach przekazania (różnymi w każdym projekcie), wbrew instrukcji, którą ich proces każe wykonać.

# the way: sesja prowadzenia projektu przy wznowieniu czyta z rozmowy doprecyzowania zakresy, a nie wszystkie tury

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Każdy agent, który wznawia pracę nad rozmową doprecyzowania zadania projektu (`.runs/project-refinement/<task-name>.md`), ma dziś według instrukcji the way przeczytać wszystkie jej tury: sesja prowadzenia projektu na starcie, agent odpowiadający rundy, refiner zadania i agent zmiany planu.
- Rozmowa rośnie z każdą rundą, bo tura refinera pisze od nowa pełną treść pytań, także tych, w których od poprzedniej tury nic się nie zmieniło poza materiałem już zapisanym; poprzednie wersje pytań zostają w pliku, choć żaden czytelnik już z nich nie korzysta.
- Rozmowa zadania 6 projektu 4 loop2 (`samouczek.md`) ma 18.12 wieczorem 592 KB w 27 turach; 349 KB z tego to sekcje pytań, a cztery tury refinera mają po 70–93 KB.
- Odbiorcą jest Mariusz: każdy agent, który czyta taką rozmowę w całości, kosztuje ok. 150–190 tys. tokenów, a sesja prowadzenia projektu, która czyta ją przy każdej wymianie na świeżą, przepełnia okno, zanim zacznie pracę.
- Zadanie usuwa obie strony: wznowienie czyta tylko te części rozmowy, z których wynika dalsza praca, a tura refinera nie powtarza pytań, które się nie zmieniły.
- Żadna z gwarancji, dla których wznowienie czyta dziś tury, nie słabnie: wykrycie niedokończonego zapisu, oczekującej odpowiedzi człowieka, odpowiedzi zmienionej albo opartej na źródle, które przestało obowiązywać, i cytatu skreślonego przez człowieka; paczka dla człowieka dalej niesie pełny materiał każdego otwartego pytania.

### To do

1. Akapit o wznowieniu w `project-level/lead/conversation_template.md` (akapit, który zaczyna się od „On resumption, read the header and all turns”, około linii 48) mówi, co czyta agent, który wznawia pracę nad rozmową, zamiast „all turns”:
   - nagłówek pliku;
   - całe tury od ostatniej tury refinera do końca pliku, a gdy żadnej tury refinera jeszcze nie ma — cały plik;
   - wszystkie sekcje `### Human answers` pliku;
   - dla każdego pytania, którego ostatnia tura refinera nie zapisuje w całości: jego najnowszą wersję i każdą sekcję `### Answers` w turach po tej wersji (rozmowy zapisane przed zmianą trzymają tam odpowiedzi agenta odpowiadającego);
   - wcześniejszy fragment tylko wtedy, gdy przeczytany tekst go wskazuje (numerem tury, identyfikatorem pytania albo linią).
   Starszych wersji pytania, które nowsza wersja zastąpiła, agent nie czyta. Akapit zachowuje zdania o gwarancjach, które ma dziś („An unfinished write, missing source/capability, changed answer or conflicting source is visible unfinished work, never inferred approval. Reopen an affected question when its source no longer holds. A human-struck quotation cannot be reused as a settled answer.”), i mówi, gdzie w czytanym zakresie każdą widać: niedokończony zapis — w ostatniej turze; oczekującą i skreśloną odpowiedź — w najnowszych wersjach pytań i w sekcjach `### Human answers`; źródło odpowiedzi — w polu *Source* najnowszej wersji pytania.
2. Ten sam akapit mówi, jak agent znajduje zakres z punktu 1: wypisuje same wiersze nagłówków pliku z ich numerami linii i czyta wybrane zakresy linii; plik nie jest przeszukiwany po treści, bo jego wiersze mają po kilka tysięcy znaków. Najnowsza wersja pytania to ostatni nagłówek tego pytania w pliku. Bez skryptu i bez spisu tur w nagłówku rozmowy.
3. Tura refinera zapisuje w całości tylko pytania nowe i te, w których zmienia się którekolwiek pole, `Answer review` też; każde inne pytanie rozmowy, otwarte i rozstrzygnięte, wymienia jednym wierszem z identyfikatorem i numerem tury, w której stoi jego najnowsza wersja w całości (np. „Q10 — unchanged, newest version in Turn 5”), bez własnego nagłówka pytania. Zasada stoi w `project-level/lead/conversation_template.md`, w akapicie, który zaczyna się od „Append numbered turns; never erase an unanswered question” (około linii 39), a `project-level/task/skill/orchestrated_mode.md` (pierwszy punkt listy, który zaczyna się od „Every question or presentation this skill or a borrowed skill would otherwise address to the human goes into your conversation turn”, około linii 11) do niej odsyła.
4. Agent odpowiadający wpisuje odpowiedź w pola najnowszej wersji pytania, gdziekolwiek ona stoi, jak `project-level/lead/answering.md` mówi już dziś („Edit only answer fields and human-question material in the round's conversations, under each stable question ID”, około linii 13); zdanie mówi wprost „w najnowszej wersji pytania”, bo po punkcie 3 może ona stać w turze starszej niż ostatnia.
5. Paczka rundy dla człowieka niesie pełny materiał każdego otwartego pytania, a pytanie, którego ostatnia tura refinera nie zapisuje w całości, agent składający paczkę bierze z jego najnowszej wersji, znalezionej zasadą z punktów 1 i 2. Mówią to: `project-level/lead/skill/SKILL.md`, krok „3. Run turns and bring the human material”, punkt 3 („Read the files to assemble one round package”, około linii 152), i `project-level/lead/answering.md`, akapit, który zaczyna się od „Prepare the project orchestrator's single round package in the files” (około linii 54).
6. Zasada czytania stoi tylko w akapicie z punktu 1; pozostałe miejsca, które dziś każą czytać wszystkie tury, odsyłają do niej zamiast powtarzać „all turns”:
   - `project-level/lead/skill/SKILL.md`, krok „0. Read and recover”, punkt, który zaczyna się od „Inspect existing `.runs/project-refinement/<task-name>.md` files”: „Read all turns and source identities, pending human answers, final acceptance and next actor.” (około linii 56);
   - `project-level/lead/answering.md`, pierwszy akapit: „its header, all turns and every round conversation it names before answering” (około linii 5) — zasada obowiązuje dla każdej rozmowy rundy, którą nagłówek wymienia;
   - `project-level/task/skill/orchestrated_mode.md`, pierwszy akapit: „Resume from its recorded next actor and all turns, checking sources again.” (około linii 6);
   - `project-level/plan/skill/delegated_mode.md`, pierwszy akapit: „read all turns and the requested change” (około linii 5).
7. Sprawdzenie przed usunięciem rozmowy, że rozstrzygnięte odpowiedzi, ich źródła i drogi niewybrane przeszły do dokumentu zadania, czyta więcej niż zasada z punktu 1: najnowszą wersję każdego pytania rozmowy, każdą sekcję `### Answers` i każdą sekcję `### Human answers`, znalezione po liście nagłówków — usunięcie jest nieodwracalne, a w rozmowie zapisanej przed zmianą odpowiedź może stać tylko w starszej sekcji `### Answers`. Mówią to: `project-level/lead/skill/SKILL.md`, krok „4. Accept one complete document”, punkt, który zaczyna się od „Before deleting the exact conversation file”, i `project-level/lead/conversation_template.md`, sekcja „Acceptance and cleanup”, akapit, który zaczyna się od „Before removing this exact file”.

### Acceptance criteria

- Z samej listy nagłówków z numerami linii da się wskazać dla każdego pytania rozmowy zakres jego najnowszej wersji i sekcje `### Answers`, w których po niej zapisano odpowiedzi.
- Rozmowy zapisane przed zmianą, w tym `samouczek.md`, czyta się tą samą zasadą, bez przepisywania ich.

### Questions to settle

- Pytanie 1: jaki zakres rozmowy czyta agent, który wznawia nad nią pracę?
  - Answer: nagłówek; całe tury od ostatniej tury refinera do końca pliku; wszystkie sekcje `### Human answers`; dla każdego pytania, którego ostatni refiner nie przepisał, tylko jego najnowsza wersja i tury z odpowiedziami po niej; wcześniejszy fragment tylko wtedy, gdy przeczytany tekst go wskazuje. Zachowuje wszystkie cztery gwarancje; słaby punkt — pytanie nieprzepisane od kilku tur — obsługuje w tekście zasady jeden krok: po nagłówkach widać najnowszą wersję każdego pytania.
  - Not chosen:
    - nagłówek, ostatnia tura, oczekujące odpowiedzi i tury, do których one odsyłają (kierunek z notatki zadania) — brakuje mu otwartych pytań i ich źródeł, gdy ostatnia tura do nich nie odsyła, więc przepada gwarancja „źródło przestało obowiązywać”.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-18, „1 b: zachowuje wszystkie cztery gwarancje (jakość to dolna granica), a czyta i tak ułamek pliku. Słaby punkt, czyli pytanie nieprzepisane od kilku tur, obsłuż w tekście reguły jednym jasnym krokiem: po nagłówkach widać najnowszą wersję każdego pytania.”
- Pytanie 2: jak agent znajduje ten zakres bez czytania całego pliku?
  - Answer: wypisuje same nagłówki pliku z numerami linii i czyta wybrane zakresy; sama zmiana tekstu instrukcji. Skrypt dopiero wtedy, gdy w prawdziwych wznowieniach ten sposób zawiedzie.
  - Not chosen:
    - skrypt w the way (na wzór `elements/common/decision_index.py`), który wypisuje zakresy do przeczytania i sygnalizuje niedokończoną ostatnią turę — skrypt, testy i wytyczne kodu, cykl wyraźnie większy, cofnięcie umiarkowane.
    - spis tur z numerami linii w nagłówku rozmowy, dopisywany przez autora każdej tury — przerwany zapis zostawia spis nieaktualny, więc i tak trzeba by sprawdzać go z plikiem.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-18, „2 a: sama zmiana tekstu, tania do cofnięcia. Skrypt dopiero wtedy, gdy w prawdziwych wznowieniach a zawiedzie.”
- Pytanie 3: czy przyczyna puchnięcia rozmowy — refiner przepisuje w każdej turze wszystkie pytania — wchodzi do tego zadania?
  - Answer: tak. Refiner zapisuje w swojej turze tylko pytania nowe i zmienione, a niezmienione wskazuje odsyłaczem do tury z ich najnowszą wersją; paczka dla człowieka dalej niesie pełny materiał każdego otwartego pytania, a składający ją agent bierze niezmienione pytania z ich najnowszej wersji, nie z ostatniej tury. Istniejących rozmów się nie przepisuje.
  - Not chosen:
    - osobne zadanie zapisane przez `/park` — kosztuje jedną notatkę teraz i drugi cykl później.
    - zostawić — koszt pisania tur zostaje.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-18, „3 c: przyczyna puchnięcia wchodzi do TEGO zadania, bez /park i bez osobnego zadania. Refiner zapisuje w swojej turze tylko pytania nowe i zmienione, a niezmienione wskazuje odsyłaczem do tury z ich najnowszą wersją. Uzasadnienie: zasada Mariusza „przyczyna u źródła”. […] Krótsze czytanie bez tej zmiany leczy tylko objaw. […] Warunek (zasada the way: lepiej, taniej, szybciej i nic gorzej): sprawdź i zapisz w dokumencie, że paczka dla człowieka dalej niesie pełny materiał każdego otwartego pytania. Składający ją agent bierze wtedy niezmienione pytania z ich najnowszej wersji, nie z ostatniej tury. […] Istniejących rozmów (np. samouczek.md) nie przepisuj — wystarczy, że czytanie zakresami je obejmie.”

## Context

- Źródło: meldunek sesji prowadzenia projektu 4 loop2 do doradcy dnia, 2026-12-18 ok. 20:00 (przytoczony w notatce zadania przed doprecyzowaniem): stały start ok. 30 tys. tokenów, fragmenty `samouczek.md` ok. 15 tys., materiały zmiany definicji ok. 20 tys., reszta do 251 tys. — rozumowanie sesji; sesja wymieniała się na świeżą siedem razy.
- Pomiar rozmowy `.runs/project-refinement/samouczek.md of the loop2 product`, 2026-12-18 ok. 21:20: 592 658 bajtów, 2452 linie, 27 tur; nagłówek 934 B; sekcje `### Questions` razem 349 227 B; `### Human material` 91 638 B; wszystkie `### Human answers` razem 8356 B; tury refinera 5, 8, 11, 14 — 71 578, 93 089, 90 424, 85 654 B; ostatnia tura refinera (26) 9104 B i tura po niej (27) 2516 B.
- Zasada z punktu 1 czyta w `samouczek.md` po przyjęciu zadania ok. 21 KB zamiast 592 KB; w środku rundy, tuż po dużej turze refinera, ok. 110 KB zamiast 270 KB — tę różnicę zmniejsza dopiero punkt 3.
- Refinerzy w loop2 już dziś pomijają pytania niezmienione, ale tylko część: tura 8 `samouczek.md` zaczyna sekcję pytań od „Every question below replaces the one of the same number in Turn 5 (with Turn 6's changes); Q16 and Q17 are new. Q10 and Q11 stand as Turn 5 gives them, unchanged.”, a ostatni nagłówek `#### Q10` stoi w turze 5 (linia 518).
- Agent odpowiadający w `samouczek.md` zapisuje odpowiedzi we własnej turze, pod nagłówkiem `### Answers`, jako punkty z identyfikatorami pytań (tura 6, linie 657–705), choć `project-level/lead/answering.md` mówi „Edit only answer fields and human-question material in the round's conversations, under each stable question ID”.
- Obejście, które działa dziś lokalnie w loop2 i nie jest częścią the way: akapit „OSZCZĘDNOŚĆ KONTEKSTU” w sekcji przekazania `.runs/project-refinement/prowadzenie-projektu-4-uwagi.md of the loop2 product` każe czytać `samouczek.md` i rozmowę zmiany definicji tylko w podanych zakresach linii.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-154 — How do agents exchange a project task refinement and keep its result? Zadanie zmienia, które części pliku rozmowy agent czyta i co pisze w turze, a nie to, kto i w jakiej kolejności wymienia się turami; decyzji nie zmienia, a wiersze 1 i 2 *Settlements to record* idą do nowych decyzji, nie do zdań WAY-154, bo mogą się zmienić bez niej. Pierwszy akapit: „Project refinement resumes from the plan, task documents and one ignored conversation file per task at `.runs/project-refinement/<task-name>.md`, through which fresh parallel refiners, the answering agent and the project orchestrator take serialized turns on each file; the project orchestrator hands agents only its path and routing, never relays its contents, and each refiner ends its turn as `questions`, `waits for task <n>`, `ready for approval`, `plan change` or `obstacle`.” Trzeci akapit: „Agent turns, questions and explicit waits keep the plan task to refine, a presented human package or ready for approval makes it waiting for human, and final acceptance makes both document and plan ready for cycle and removes only that conversation after all settled answers, their sources and the ways not chosen survive in the task document; an explicit wait is logged and its task is proposed again when the named prerequisite is done.”
- WAY-155 — What may the answering agent settle during a refinement round? Zadanie zmienia, które części rozmów rundy agent odpowiadający czyta, i każe mu składać paczkę z najnowszych wersji pytań; decyzji nie zmienia. Fragment: „It reads the round's conversations, makes an unanswered choice a question of decision to the human, as WAY-113 gives it, and brings the same question to the human once while preserving its affected tasks; […] The project orchestrator presents one round package of these questions, candidate settlements, placement of Human actions and complete wording, together with every quotation answer as question, quotation and source; a quotation answer the human strikes becomes a question to the human, whose answers return to the conversations before fresh refiner turns.”

## Settlements to record

Candidates: 4 shown, 2 accepted — 2026-12-18

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Agent wznawiający pracę nad rozmową doprecyzowania czyta nagłówek, całe tury od ostatniej tury refinera, wszystkie sekcje `### Human answers` i najnowszą wersję każdego innego pytania z odpowiedziami po niej, a zakres znajduje po liście nagłówków z numerami linii — bez skryptu i bez spisu tur, dopóki ten sposób nie zawiedzie w prawdziwych wznowieniach. (Wybór człowieka.) | decision | Pytanie 1 i Pytanie 2 w *Questions to settle* | czy przywrócić czytanie wszystkich tur albo dopisać skrypt na wzór `decision_index.py` lub spis tur w nagłówku rozmowy, nie wiedząc, że te drogi zważono i odłożono |
| 2 | Tura refinera zapisuje w całości tylko pytania nowe i zmienione, a każde inne wskazuje odsyłaczem do tury z jego najnowszą wersją; paczka dla człowieka bierze takie pytanie z jego najnowszej wersji, z pełnym materiałem. (Wybór człowieka.) | decision | Pytanie 3 w *Questions to settle* | czy tura refinera ma być samowystarczalna i przepisywać wszystkie pytania, jak tury 5–14 `samouczek.md` |

## Out of scope

- Przepisywanie istniejących rozmów w `.runs/project-refinement/` loop2 i innych produktów.
