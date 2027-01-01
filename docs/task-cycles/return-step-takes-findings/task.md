---
title: "the-way: drobiazg po poprawce nie zatrzymuje gotowej zmiany"
status: draft
created: 2027-01-01
updated: 2027-01-01
tags: [zadanie]
related: "the project note of the task"
---

## Po co to

- **Jak jest dziś:** poprawka po przeglądzie usuwa wytknięte błędy, ale dorzuca nowe zdanie decyzji bez testu albo zostawia nieaktualny opis. Gotowa, działająca zmiana staje wtedy jako zablokowana i czeka na człowieka.
- **Kto to odczuwa:** Mariusz, który ma rozstrzygać drobiazg w testach, i zadania czekające na tę zmianę. 2027-01-01 zdarzyło się to w trzech zmianach loop2.
- **Co jeśli nic:** każdy taki przypadek dalej rozstrzyga doradca dnia wyjątkiem od zasady, a gdy go nie ma, Mariusz.

# the-way: drobiazg po poprawce nie zatrzymuje gotowej zmiany

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Poprawka po przeglądzie całej zmiany usuwa wytknięte błędy, ale czasem sama wnosi drobiazg: zdanie decyzji bez testu albo nieaktualny opis.
- Kod jest wtedy poprawny, a cykl i tak staje i otwiera zablokowaną prośbę o scalenie. Mariusz rozstrzyga drobiazg, a następne zadania czekają.
- Krok porządków (return step), który biegnie zaraz potem, ma już w obowiązkach poprawianie opisów i sprawdzanie, czy każda część zdania decyzji ma test.

### To do

1. Agent każdej poprawki po przeglądzie, także poprawki kawałka, sprawdza każdą część wiążącego zdania decyzji, którą pisze albo zmienia (`task-cycle/change/fix.md`, z odwołaniem do WAY-419).
   - Dla każdej części podaje w raporcie test albo niezmiennik, który ją trzyma.
   - Brakujący test dopisuje. Gdy testu nie da się napisać w zakresie poprawki albo byłby większy niż sama poprawka, wpisuje część w *Verification* decyzji jako niesprawdzoną i podaje powód w raporcie.
   - Części, która miała już test albo parę przykładów, nie wolno zostawić jako niesprawdzonej.
2. Recenzent poprawki całej zmiany rozstrzyga przy każdej uwadze blokującej, która zostaje albo jest nowa w poprawce, czy przejmuje ją krok porządków (`task-cycle/review/fix.md`, sekcja „Review of a fix”).
   - Może ją przejąć, gdy działający kod jest poprawny i się nie zmienia, a wystarczy test, niezmiennik, decyzja, opis albo komentarz.
   - Zdanie instrukcji, skilla albo szablonu, które tylko nieaktualnie powtarza regułę zapisaną gdzie indziej, jest opisem. Zmiana tego, co agent ma robić, liczy się jak zmiana kodu.
   - Recenzent oznacza uwagę stałą linią i podaje wymagany wynik, na przykład test na konkretny przypadek. Pisze też, czy zamiast testu wystarczy wpis „niesprawdzone”.
3. Cykl idzie dalej do kroku porządków, gdy stała linia stoi przy każdej pozostałej uwadze blokującej. Jedna uwaga bez niej zatrzymuje cykl jak dziś. Sesja prowadząca niczego tu nie ocenia (`task-cycle/skill/SKILL.md`, wstęp z listą powodów postoju i sekcja „The end of a code review”; `task-cycle/skill/blocked_stop.md`, punkt „A blocking finding that remains after the review of its fix”). Poprawki zrobionej tylko dla uwag Minor to nie obejmuje: gdy wniesie uwagę blokującą, cykl ją cofa jak dziś (WAY-162).
4. Uwagi przejęte idą do kroku porządków dosłownie, słowami recenzenta (`task-cycle/skill/SKILL.md`, krok „Take the return step”; `task-cycle/skill/return_step.md`).
   - Krok porządków daje wynik, którego zażądał recenzent. „Niesprawdzone” zamiast testu wpisuje tylko wtedy, gdy recenzent to dopuścił.
   - Recenzent kroku porządków podaje przy każdej uwadze przejętej, czy zniknęła. Uwaga, która nie zniknęła, blokuje.
   - Gdy krok porządków niczego przy uwadze nie zmienił, uwaga zostaje.
5. Krok porządków zachowuje jedną poprawkę i jeden jej przegląd. Gdy uwaga blokująca dalej zostaje, prośba otwiera się jako zablokowana.
6. Gdy przy uwadze przejętej okaże się, że kod jest jednak błędny, krok porządków go nie zmienia. Cykl od razu otwiera zablokowaną prośbę z opisem błędu, bez rundy poprawki.
7. Dolna część opisu prośby o scalenie pokazuje dwie rzeczy, bez pytania do człowieka (`task-cycle/skill/request_template.md`, sekcja „The lower part”).
   - Przy każdej decyzji stoją jej niesprawdzone części, które zmiana napisała albo zmieniła, oraz te, którym zabrała niezmiennik.
   - Każda uwaga przejęta i naprawiona ma jedną linię. Etykieta **Blocking findings left** nie obejmuje takich uwag.
8. WAY-162 zapisuje przejmowanie uwag przez krok porządków, razem z przykładami w *Verification*, uzasadnieniem i odrzuconą drugą rundą poprawek.

### Questions to settle

- 1. Co robi cykl z uwagą o teście albo opisie, która zostaje po poprawce całej zmiany?
  - Answer: Przejmuje ją krok porządków, gdy recenzent napisał, że kod jest poprawny i się nie zmienia. Uwagi o działaniu kodu i uwagi z przeglądu pojedynczego kawałka zatrzymują cykl jak dziś.
  - Not chosen:
    - Druga runda poprawek — leczy objaw, a spór o to, co jest drobiazgiem, rodzi kolejne wyjątki.
    - Zostawić jak jest — każdy przypadek rozstrzyga doradca dnia wyjątkiem od zasady albo Mariusz.
  - Source: Mariusz, 2027-01-01, o kierunku po krytyce: „ok, jeśli wyszło, że to dobry pomysł to a”.
- 2. Czy błąd w instrukcji dla agentów, w samym the-way, może przejąć krok porządków?
  - Answer: Może, gdy zdanie tylko nieaktualnie powtarza regułę zapisaną gdzie indziej. Zmiana tego, co agent ma robić, liczy się jak kod i zatrzymuje cykl.
  - Not chosen:
    - Każda zmiana instrukcji liczy się jak kod — w the-way reguła prawie by nie działała.
    - Każdy plik Markdown to opis — zmiana zachowania agentów przechodzi jako drobiazg.
  - Source: doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „1 a”.
- 3. Czy agent poprawki musi dopisać test do nowego zdania decyzji?
  - Answer: Tak, gdy da się go napisać w zakresie poprawki. „Niesprawdzone” wolno wpisać z powodem w raporcie, także wtedy, gdy test byłby większy niż sama poprawka.
  - Not chosen:
    - Wolny wybór między testem a „niesprawdzone” — łatwo go nadużyć.
  - Source: doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „2 a”, „„niesprawdzone” wolno też wtedy, gdy test byłby większy niż sama poprawka; powód w raporcie”.
- 4. Kto określa, co ma powstać dla uwagi przejętej?
  - Answer: Recenzent podaje wymagany wynik. Krok porządków wpisuje „niesprawdzone” zamiast testu tylko wtedy, gdy recenzent to dopuścił.
  - Not chosen:
    - Krok porządków sam wybiera — prawdziwa luka może zniknąć samym wpisem.
  - Source: doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „3 a”.
- 5. Co, gdy przy uwadze przejętej okaże się, że kod jest jednak błędny?
  - Answer: Krok porządków nie zmienia kodu. Cykl od razu otwiera zablokowaną prośbę z opisem błędu.
  - Not chosen:
    - Jedna poprawka kroku porządków naprawia kod — kod zmienia się po przeglądzie całej zmiany i ocenia go tylko wąski przegląd.
  - Source: doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „4 a”.
- 6. Co z uwagą blokującą, którą wnosi poprawka zrobiona tylko dla uwag drobnych (Minor)?
  - Answer: Cykl cofa całą taką poprawkę jak dziś. Nowa reguła jej nie obejmuje.
  - Not chosen:
    - Krok porządków przejmuje uwagę — gdy zawiedzie, zablokuje prośbę, która była gotowa.
  - Source: doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „5 a”.
- 7. Co z tego widać w opisie prośby o scalenie?
  - Answer: W dolnej części niesprawdzone części zdań z tej zmiany i jedna linia na każdą uwagę przejętą i naprawioną, bez pytania do człowieka.
  - Not chosen:
    - Pozycja do decyzji człowieka na górze — wraca drobiazg, który zadanie ma zdjąć.
    - Tylko niesprawdzone części z samej poprawki — nie widać, że uwaga blokująca przeszła tą drogą.
  - Source: doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „6 a”.
- 8. Gdzie reguły zostają na stałe?
  - Answer: Przejmowanie uwag w WAY-162. Obowiązek agenta poprawki w `task-cycle/change/fix.md`, z odwołaniem do WAY-419. Zawartość opisu prośby w szablonie.
  - Not chosen:
    - Wszystko w dzienniku decyzji — kolejne wpisy do czytania.
  - Source: doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „7 a”, „przy obowiązku agenta poprawki w fix.md dopisz odwołanie do WAY-419”.

## Context

- Cytaty i miejsca w the-way odczytane na `origin/foundations` @ 05c7b272.

### Trzy przebiegi loop2 z 2027-01-01, sprawdzone w ich zapisach

- PR 336 (commit `1a76d7e2b`, `review-whole-fix-report.md`): poprawka usunęła znacznik, a decyzja D-128 dalej go wymagała. Recenzent napisał „The code is right; the entry has to follow it”.
- PR 339 (commit `36eb8f4d7`, `review-fix-1.md`): jedna część nowego zdania D-1352 nie miała testu. Recenzent napisał „the code is right today”.
- Podróż w tle (commit `1484500e5`, `review-fix-report.md`): dwie części nowej decyzji D-1551 nie miały testu. Recenzent napisał „The code may stay as it is”. Zaznaczył jednak, że przy jednej z nich skutek jest prawdziwy: bez tej reguły przyciski kroku samouczka mogą wyjść poza okno.
- W każdym z nich pierwsza poprawka usunęła uwagi blokujące i sama wniosła nową. Doradca dnia dopuścił drugą rundę, a ta przeszła.

### Skala

- Od 2026-12-17 co najmniej 12 zadań loop2 miało nieudany przegląd poprawki. Policzone niezależnie od krytyka, po pierwszych wierszach raportów.
- Liczba obejmuje też przeglądy kawałków i kroku porządków, których nowa reguła nie przepuszcza. W `funkcje-w-programach` (commit `ab18c3b87`) nie przeszła poprawka samego kroku porządków, więc prośba dalej otworzyłaby się jako zablokowana.
- Podział podany przez krytyka (10 razy dodatkowa poprawka, 1 postój, 1 cofnięcie) i czasy drugich rund nie są sprawdzone.

### Skąd się biorą te drobiazgi

- Recenzent blokuje za część zdania bez testu i bez wpisu, że jest niesprawdzona (`task-cycle/review/SKILL.md`, akapit „A finding that a part of a binding sentence”).
- Agentowi poprawki nikt tego sprawdzenia nie każe. Każe je dopiero `task-cycle/skill/return_step.md`, akapit „It checks each part of each binding sentence”.
- Punkt 1 celuje w PR 339 i podróż w tle. W PR 336 nie pomógłby: szukanie innych miejsc było już nakazane, ale nie trafiło. Ten przypadek łapie punkt 2.
- Nowego przebiegu nikt jeszcze nie wypróbował.

### Przyjęte bez osobnego pytania

- Doradca dnia za Mariusza, 2027-01-01, niepotwierdzone przez Mariusza: „pięć rzeczy bez pytania przyjęte”. Są to: stała linia recenzenta, postój przy jednej uwadze bez niej, obowiązek z punktu 1 przy każdej poprawce po przeglądzie, uwaga bez zmiany zostaje nieusunięta, dwa przeglądy z następnego punktu bez zmian.
- Przegląd scalenia z gałęzią docelową i przegląd korekty po uwagach człowieka kończą się jak dziś.

### Akceptacja

- Całość przyjął z góry doradca dnia za Mariusza, 2027-01-01: „Przyjmuję całość z góry, jeśli opis nie wychodzi poza te odpowiedzi”. Mariusz sam potwierdził tylko kierunek.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-162, zmieniana: „Where a blocking finding remains after that review of the fix, no third round runs, the orchestrator does not rule on it, no further slice is made, and the cycle opens a draft request marked `blocked`”. Zmiana: po przeglądzie poprawki całej zmiany cykl idzie dalej do kroku porządków, gdy recenzent przy każdej pozostałej uwadze blokującej napisał, że kod jest poprawny i się nie zmienia. Cofanie poprawki zrobionej tylko dla uwag Minor, zakaz trzeciej rundy i zakaz oceniania przez prowadzącego zostają.
- WAY-161, bez zmiany: „The orchestrator moves no finding from one of these kinds to another.”
- WAY-419, bez zmiany: „A reviewer grades as Important a finding that a part of a binding sentence that a change writes or alters has no invariant, no test and no mention in the decision's *Verification* that it is unchecked”.
- WAY-420, bez zmiany: „A place of that kind that a fix leaves unchanged is for the review of the fix a finding in the fix, graded as any other and so able to block, also where it lies outside the fix's diff.”
- WAY-263, bez zmiany: „A reviewer grades as Important a finding that a change departs from a foundation entry it writes or changes”.
- WAY-11, bez zmiany: krok porządków „corrects in the same change whatever no longer matches”.

## Settlements to record

Candidates: 3 shown, 3 accepted — 2027-01-01

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Uwaga blokująca, która zostaje po przeglądzie poprawki całej zmiany, idzie do kroku porządków zamiast zatrzymać cykl, gdy recenzent oznaczył ją jako niewymagającą zmiany kodu i podał wymagany wynik; gdy kod okaże się błędny albo uwaga zostanie po jednej poprawce tego kroku, prośba otwiera się jako zablokowana. | sentence of WAY-162 | pytania 1, 2, 4, 5, 6 i 8 | Kto ocenia, że uwaga nie dotyczy kodu, i czy krok porządków może zmienić kod. |
| 2 | Agent poprawki dopisuje test do każdej części zdania decyzji, którą pisze albo zmienia, a „niesprawdzone” wpisuje tylko z powodem w raporcie. | skill or instruction file: `task-cycle/change/fix.md` | pytania 3 i 8 | Czy wpis „niesprawdzone” wystarcza zamiast testu. |
| 3 | Dolna część opisu prośby pokazuje niesprawdzone części zdań z tej zmiany i uwagi przejęte przez krok porządków, bez pytania do człowieka. | skill or instruction file: `task-cycle/skill/request_template.md` | pytania 7 i 8 | Czy pokazać to na górze, jako pozycję do decyzji. |

## Out of scope

- Skill doradcy dnia i jego zasady: leżą poza repozytorium the-way.
