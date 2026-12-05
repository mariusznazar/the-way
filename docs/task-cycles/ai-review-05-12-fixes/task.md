---
title: "the way: poprawki z przeglądu warstwy AI 5.12 — obejrzenie gry w zleceniu kawałka mimo limitu pamięci, zrzut ekranu mimo zakazu wypychania, krok powrotu poprawia każde miejsce mówiące starą rzecz, skrypt numerów wierszy rozróżnia tabele planu"
status: accepted
created: 2026-12-05T13:40
updated: 2026-12-05
tags: [zadanie]
related: "the project's note in the author's second brain"
---

# the way: poprawki z przeglądu warstwy AI 5.12 — obejrzenie gry w zleceniu kawałka mimo limitu pamięci, zrzut ekranu mimo zakazu wypychania, krok powrotu poprawia każde miejsce mówiące starą rzecz, skrypt numerów wierszy rozróżnia tabele planu

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- W dużych zmianach loop2 prowadzący cyklu dzieli pracę na kawałki i pisze każdemu agentowi zlecenie; trzy ostatnie cykle loop2 pokazały w tej maszynerii trzy usterki.
- Wykonawca kawałka na najtańszym modelu rzadko obchodzi zmienioną grę w przeglądarce, bo zakaz pełnej bramki testów „z powodu pamięci”, który prowadzący dopisał do zlecenia, rozciąga też na przeglądarkę.
- Zakaz „niczego nie wypychaj” w zleceniu blokuje zrzut ekranu, który metoda każe położyć w repozytorium zrzutów, a krok powrotu, któremu zlecenie mówi „nie zmieniasz kodu ani testów”, nie poprawia miejsc w kodzie i testach, które mówią starą rzecz.
- Skrypt, który dopisuje do zlecenia kawałka brzmienie ustaleń zadania, bierze odesłania do innych tabel planu („Choices, row 7”, „Foundation entries, row 9”) za numery ustaleń: wkleja niezwiązane ustalenia, a właściwych nie daje.
- Odczuwa to prowadzący cyklu, który przerzuca obejście gry na kolejne kawałki, wznawia agentów po zrzuty i dopisuje ręczne sprostowania; agenci, którzy dostają sprzeczne polecenia i wybierają jedno z nich; Mariusz, bo w PR-ze brakuje zrzutów albo stoi „niesprawdzone”, a błąd widoczny tylko na ekranie wychodzi później.
- Bez zmiany w każdej dużej zmianie ekranów kilka kawałków nie zostanie obejrzanych w grze, zrzuty zależą od tego, którą instrukcję agent uzna za ważniejszą, a zlecenia dalej dostają fałszywe ustalenia (w jednym cyklu 28 z 31 dopisanych) — wykonawca na najtańszym modelu może przez to zrobić ustalenie spoza swojego kawałka.

### To do

1. Obejrzenie gry mimo ograniczenia w zleceniu (AIR-802): w `task-cycle/skill/planning.md`, sekcja „A slice's handoff”, po zdaniu kończącym się „…in the plan's review (step 8).” (ok. linii 35), staje reguła dla prowadzącego, który pisze zlecenie kawałka: gdy *Change* kawałka zmienia to, co użytkownik widzi w działającym produkcie, a wykonawca przechodzi przez działający produkt choć część tej zmiany (WAY-406), zlecenie mówi, że przejście uruchamia produkt tak, jak daje `task-cycle/change/walkthrough.md`; ograniczenie, które zlecenie stawia uruchamianiu sprawdzeń — na przykład pełna bramka wstrzymana z powodu pamięci albo do sygnału startu — nazywa sprawdzenia, które wstrzymuje, i nie wstrzymuje przejścia (pytanie 1). Brzmienie przyjęte w przeglądzie, które cykl dostosowuje do kawałka odkładającego tylko część przejścia (zob. *Context*):
   ```
   Where the slice's *Change* alters what a user sees in the running product and its *Goal* leaves
   the walk to no later slice, its handoff says that the walk runs the product as `walkthrough.md`
   gives; a limit the handoff sets on running checks, such as the full gate held back for memory or
   for a start signal, names the checks it holds back and does not hold back the walk.
   ```
2. Zrzut ekranu mimo zakazu wypychania (AIR-803): w `task-cycle/change/ui_check.md`, drugi punkt, po „…so that the request can embed it as an image (WAY-316).”, staje zdanie, że zlecenie zabraniające wypychania zabrania wypychania gałęzi zadania i nie zatrzymuje zrzutu w miejscu zrzutów (pytanie 2). Brzmienie przyjęte w przeglądzie:
   ```
   A handoff that forbids a push forbids the push of the task's branch; it does not keep the
   screenshot from that place.
   ```
3. Krok powrotu poprawia każde miejsce mówiące starą rzecz (AIR-803): w `task-cycle/skill/return_step.md`, pierwszy akapit, po „…and corrects in the same change whatever no longer matches (WAY-11).”, staje zdanie, że krok powrotu poprawia też — jak sekcja 1 `task-cycle/change/SKILL.md` daje krokowi powrotu zmiany z planem — każde inne miejsce, które podaje to, co zmiana zmieniła (komentarz, nazwę przypadku testu, wytyczną), w jakimkolwiek pliku stoi (pytanie 2). Brzmienie przyjęte w przeglądzie:
   ```
   That includes, as section 1 of `task-cycle/change/SKILL.md` gives the return step of a planned
   change, every other place that states what the change altered — a comment, the name of a test
   case, a guideline — in whatever file it stands.
   ```
4. Skrypt numerów wierszy rozróżnia tabele planu (AIR-804): `task-cycle/handoff_rows_check.py` dostaje trzeci argument PLAN, plan z zapisu cyklu (`HANDOFF TASK PLAN [--fix]`). Liczba po `row` albo `rows`, która idzie zaraz po nazwie innej tabeli planu, z przecinkiem między nimi albo bez, nazywa wiersz tamtej tabeli: po `Choices` i `Coverage` nie liczy się jako wiersz *Settlements to record*; po `Foundation entries` liczy się jako wiersze *Settlements to record*, które nazywa komórka *From* tego wiersza tabeli pod `## Foundation entries` planu, a jako żaden wiersz, gdy komórka żadnego nie nazywa (pytanie 3). Wiersz N tej tabeli to jej N-ty wiersz pod nagłówkiem tabeli, bo tabela nie ma kolumny numeru. Komórkę *From* skrypt czyta tą samą regułą co skopiowaną sekcję kawałka: każda liczba po `row` albo `rows`, z liczbami dołączonymi przecinkiem, `and`, `or` albo `·` i z zakresami, a liczba po nazwie innej tabeli planu się nie liczy (pytanie 4). Odesłanie do wiersza N, którego tabela pod `## Foundation entries` nie ma, nie daje żadnego wiersza i nie zmienia kodu wyjścia, ale skrypt wypisuje ostrzeżenie z plikiem planu i numerem brakującego wiersza tam, gdzie prowadzący już czyta jego wynik przy wysyłce zlecenia (pytanie 6). Pola planu — nagłówek `## Foundation entries`, tabelę pod nim i kolumnę *From* — skrypt sprawdza przy każdym uruchomieniu, tak jak pola zadania, także gdy zlecenie nie odsyła do żadnego wpisu (pytanie 7). Opis na początku skryptu mówi to w akapicie po akapicie o numerach wierszy; brzmienie przyjęte w przeglądzie, które cykl dostosowuje do odpowiedzi na pytanie 4 (zamiast form `Settlements row <n>` i `Settlements rows <n>, <m>` — każda liczba, którą komórka nazywa po `row` albo `rows`, jak w akapicie o numerach wierszy):
   ```
   A number after `row` or `rows` that follows the name of another table of the plan, with or without
   a comma between, names a row of that table. After `Choices` it does not count. After
   `Foundation entries` it counts as the rows of *Settlements to record* that the cell *From* of that
   row of the plan's table under `## Foundation entries` names as `Settlements row <n>` or
   `Settlements rows <n>, <m>`, and as no row where the cell names none.
   ```
5. `task-cycle/test_handoff_rows_check.py` dostaje przypadki: „Choices, row 7” → żaden wiersz; „Foundation entries, row 9” przy *From* tego wiersza „Settlements row 6” → wiersz 6; „Foundation entries row 2” przy *From*, które nie nazywa ustalenia → żaden wiersz; „(Choices, row 9; rows 1, 2)” → wiersze 1 i 2; odesłanie „Foundation entries, row N” przy każdej z trzech form *From* z planów loop2 — „Settlements row 2; Choice C11” → wiersz 2, „*Settlements to record*, rows 17 and 18” → wiersze 17 i 18, „To do 6 (what row 5 makes of D-337's sentence on the health cell)” → wiersz 5 (pytanie 4); „Foundation entries, row 40” przy tabeli krótszej niż 40 wierszy → żaden wiersz, kod wyjścia bez zmiany i ostrzeżenie z planem i numerem 40 (pytanie 6); oraz, jak każe WAY-344, plan bez pola, którego skrypt potrzebuje (nagłówka `## Foundation entries`, tabeli pod nim albo kolumny *From*), przy zleceniu, które nie odsyła do żadnego wpisu, z kodem wyjścia 2 i komunikatem, który nazywa plik i pole (pytanie 7).
6. W `task-cycle/skill/planning.md`, akapit „Where the copied section names a row of the task's *Settlements to record*…” (ok. linii 42–50), wywołanie skryptu z trzecim argumentem: „…`HANDOFF TASK PLAN` on it, with HANDOFF the handoff, TASK the frozen task of the record and PLAN the record's plan…”; ten sam akapit mówi, że ostrzeżenie skryptu o odesłaniu do wiersza *Foundation entries*, którego plan nie ma, prowadzący widzi przy wysyłce zlecenia (pytanie 6).
7. W `guidelines/coding-check.md`, tabela pod „## Files of this kind”, stają wiersze `task-cycle/handoff_rows_check.py` i `task-cycle/record_form_check.py`, każdy ze statusem `copy` albo `do not copy` ocenionym tak, jak daje `product-guidelines/coding/kinds.md` (pytanie 5).

### Questions to settle

- Jak sprawić, żeby wykonawca kawałka zmieniającego ekran przeszedł przez działający produkt, gdy zlecenie ogranicza uruchamianie sprawdzeń?
  - Answer: zdanie w zasadach zlecenia kawałka w `task-cycle/skill/planning.md` — zlecenie mówi, że przejście uruchamia produkt, a ograniczenie sprawdzeń nazywa, co wstrzymuje, i nie wstrzymuje przejścia (punkt 1 *To do*).
  - Not chosen:
    - obejście gry na liście mechanicznego sprawdzenia raportu kawałka (`task-cycle/skill/SKILL.md`, ok. linii 500–510) — w żadnym z 10 przypadków by nie zadziałało: raporty mają sekcję „Walk” z wpisem „not performed”, a sprawdzenie odsyła tylko raport bez tej sekcji; przy szerszym czytaniu każde odesłanie kończy się ponowieniem z WAY-229 (reset kawałka, mocniejszy model);
    - klasa `same` zamiast `cheaper` dla kawałków zmieniających ekran — odwraca decyzję Mariusza z AIR-625 (najtańszy model na kawałkach to celowy test kosztu i jakości).
  - Source: Mariusz, przegląd warstwy AI 2026-12-05, sprawa AIR-802, zapisana w tej notatce 2026-12-05: „Przyjęty jest sens i podane niżej brzmienie; ostateczne brzmienie ustala cykl.”
- Jak sprawić, żeby zakaz w zleceniu nie blokował zrzutu ekranu ani poprawienia przez krok powrotu miejsc mówiących starą rzecz?
  - Answer: dwa zdania w miejscach, które agent czyta przy tej czynności — w `task-cycle/change/ui_check.md` o zakazie wypychania i w `task-cycle/skill/return_step.md` o każdym miejscu, które podaje to, co zmiana zmieniła (punkty 2 i 3 *To do*).
  - Not chosen:
    - ogólne zdanie „the handoff adds no rule against the method” z listą czterech zakazów — zlecenie przenosi też polecenia Mariusza i doradcy dnia, które celowo odbiegają od metody (start wypychania po sygnale doradcy, katalog-przedmiotow `cycle.md:194`), a dwa z czterech zakazów były uzasadnioną reakcją prowadzącego: „uruchamiaj na pierwszym planie” po kawałku 4, który wrócił, czekając na testy w tle (`cycle.md:100-102`), i obejście w zleceniu poprawki jako łatanie obejść pominiętych przez najtańszy model (`reports/fix-whole-handoff.md:20`);
    - „code, tests and guidelines included” w zdaniu o kroku powrotu — zachęcałoby do zmian zachowania kodu po przeglądzie całej zmiany; zostaje wąskie „miejsce, które mówi, co zmiana zmieniła”;
    - skrypt sprawdzający zlecenie po słowach „push”, „walk”, „foreground” — nie złapie następnego pomysłu prowadzącego.
  - Source: Mariusz, przegląd warstwy AI 2026-12-05, sprawa AIR-803, zapisana w tej notatce 2026-12-05: „Przyjęty jest sens i podane niżej brzmienie; ostateczne brzmienie ustala cykl.”
- Co skrypt numerów wierszy robi z liczbą po `row`, która idzie po nazwie innej tabeli planu?
  - Answer: po `Choices` nie liczy się; po `Foundation entries` liczy się jako wiersze *Settlements to record*, które nazywa komórka *From* tego wpisu w planie, a jako żaden, gdy komórka żadnego nie nazywa; skrypt dostaje plan jako trzeci argument (punkt 4 *To do*).
  - Not chosen:
    - liczby po nazwie innej tabeli po prostu się nie liczą — odesłanie przez wpis fundamentu nie dawałoby już żadnego ustalenia, czyli wraca luka sprzed AIR-755 (np. kawałek 15 samouczka: [1, 6, 7] → []);
    - plan pisze zawsze „Settlements row N”, a skrypt czyta tylko tę formę — gołe „row N” przestałoby być łapane (pierwsze-narzedzie ma ich 17).
  - Source: Mariusz, przegląd warstwy AI 2026-12-05, sprawa AIR-804, zapisana w tej notatce 2026-12-05: „Przyjęty jest sens i podane niżej brzmienie; ostateczne brzmienie ustala cykl.”; podstawa w `task-cycle/plan/SKILL.md` @ `a1037baf`, ok. linii 114–117: „*From* names the row, the projected entry or the spec”.
- Jak skrypt czyta w komórce *From* wiersza *Foundation entries* numery wierszy *Settlements to record*?
  - Answer: a — tą samą regułą, którą skrypt czyta skopiowaną sekcję kawałka: każda liczba po `row`/`rows`, z „and”, przecinkami i zakresami, a liczba po nazwie innej tabeli się nie liczy; test sprawdza trzy formy *From* z planów loop2 (punkt 5 *To do*).
  - Not chosen:
    - b) tylko liczby z nazwą ustaleń przed sobą („Settlements row N”, „*Settlements to record*, row N”, „rows N and M”) — osobny wzorzec na nazwę tabeli; pomija „To do 6 (what row 5 makes…)”, więc w samouczku wpis 4 straciłby ustalenie 5.
    - c) dosłownie brzmienie z przeglądu, tylko `Settlements row(s) N` — w planie pierwszego-narzedzia żadna komórka *From* nie dałaby ustalenia, czyli wraca luka sprzed AIR-755; nie daje celu zadania.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „a. Uzasadnienie: jedna reguła czytania dla sekcji kawałka i dla From zamiast dwóch, łapie wszystkie trzy plany, a jej błąd jest głośniejszy i tańszy — zbędne ustalenie w zleceniu wykonawca widzi i pomija, brakujące ustalenie ginie po cichu (to gorszy błąd). Dopisz do zadania test na trzech formach z planów loop2, które pokazałaś. Sprawa techniki, cofalna jedną poprawką, więc decyduję bez Mariusza.”
- Które skrypty sprawdzające bez wiersza w tabeli „Files of this kind” w `guidelines/coding-check.md` dostają w tym zadaniu wiersz?
  - Answer: b — oba: `task-cycle/handoff_rows_check.py` i `task-cycle/record_form_check.py` (punkt 7 *To do*).
  - Not chosen:
    - a) tylko `task-cycle/handoff_rows_check.py` — `record_form_check.py` zostaje bez wiersza.
    - c) żaden — agent piszący nowy skrypt sprawdzający nie wie, czy na tych plikach wolno się wzorować, a luka rośnie z każdym nowym skryptem.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „5 b. Drobna luka domykana przy okazji, bez osobnego zadania (Mariusz nie zakłada zadań na drobiazgi), przy tej samej lekturze reguł.”
- Co skrypt robi, gdy zlecenie odsyła do wiersza *Foundation entries*, którego tabela w planie nie ma (np. „Foundation entries, row 40” przy 12 wierszach)?
  - Answer: wariant pośredni — odesłanie nie daje żadnego wiersza i skrypt nie kończy się błędem, ale wypisuje ostrzeżenie z planem i numerem brakującego wiersza tam, gdzie prowadzący już czyta jego wynik przy wysyłce zlecenia (punkty 4–6 *To do*).
  - Not chosen:
    - a) brak wiersza bez błędu i bez komunikatu, jak dziś przy numerach ustaleń — nieaktualne odesłanie przechodzi niezauważone, a wykonawca dostaje o jedno ustalenie mniej.
    - b) błąd z kodem 2, który nazywa plan i numer — nowa ścieżka błędu w kodzie zarezerwowanym na złe wywołanie albo nieczytelny plik; wysyłka zlecenia staje przez literówkę w prozie planu.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „6 — wariant pośredni zamiast a albo b: skrypt nie kończy się błędem (wysyłka zlecenia nie staje przez literówkę w prozie), ale wypisuje ostrzeżenie z planem i numerem wiersza, którego w tabeli nie ma, a prowadzący widzi je przy wysyłce zlecenia. Powód: brakujące ustalenie ginące po cichu to gorszy błąd niż głośny (tą samą miarą rozstrzygnąłem pytanie 4), a ostrzeżenie kosztuje jedną linię kodu i jeden test. Jeśli dziś skrypt nie ma kanału ostrzeżeń, użyj tego, którym prowadzący już czyta jego wynik.”
- Kiedy skrypt sprawdza, czy plan ma pola, których potrzebuje (nagłówek `## Foundation entries`, tabelę pod nim, kolumnę *From*)?
  - Answer: a — przy każdym uruchomieniu, tak jak pola zadania (punkty 4–5 *To do*).
  - Not chosen:
    - b) tylko gdy zlecenie odsyła do wpisu fundamentu — uszkodzony plan przechodzi po cichu, dopóki żaden kawałek do niego nie odeśle; to czytanie braku jako pustej wartości, którego WAY-344 zabrania.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „7 a — tak każe WAY-344 i tak działa skrypt dla zadania.”

## Context

- Trzy poprawki przyjął Mariusz w przeglądzie warstwy AI 2026-12-05 (sprawy AIR-802, AIR-803, AIR-804 w zeszycie przeglądów w jego notatkach; po 14 dniach spływają do archiwum tego zeszytu); przyjęty jest sens i podane brzmienie, a ostateczne brzmienie ustala cykl.
- Miejsca w plikach cytowane są z the-way na `origin/foundations` @ `a1037baf`.
- Przypadki źródłowe pochodzą z trzech cykli loop2, czytanych przez `git -C <the checkout of the repository loop2> show <commit>:docs/task-cycles/<zadanie>/…`: katalog-przedmiotow (PR #194 @ `53a0988`), pierwsze-narzedzie (PR #195 @ `4a29928`), samouczek (PR #196 @ `9b0a108`).
- AIR-802 w liczbach: kawałki na najtańszym modelu, w których sam wykonawca uznał, że zmiana zmienia ekran, obeszły grę w 5 z 16 przypadków; prowadzący przerzucał obejścia na kolejne kawałki i dał mocniejszy model trzem kawałkom katalogu.
- AIR-802, przyczyna: zakaz w zleceniu (katalog `reports/executor-14-handoff.md:107`: „Never run the product's full gate … it takes several gigabytes of memory”) i raport kawałka 14 (`reports/executor-14-report.md:118`: „the handoff bars the full gate for memory, and a browser run would need the same memory”); tak tłumaczy się 7 z 9 raportów bez obejścia.
- AIR-802, dowód działania: w samouczku zlecenia kawałków 14–16 nie miały notatki o pamięci, a miały wprost linię obejścia (`reports/executor-15-handoff.md:78`: „The walk runs the game on this computer and in a real browser as `.claude/skills/loop2-play/SKILL.md` gives…”) — najtańszy model obszedł grę 3 razy na 3.
- AIR-802, ryzyko do oceny w cyklu: najtańszy model zacznie uruchamiać przeglądarkę na komputerze, na którym brak pamięci raz przerwał pełną bramkę (katalog `cycle.md:101`); przejście, które się nie uda, raport podaje jako nieudane sprawdzenie, nie jako pominięte (`task-cycle/change/ui_check.md`, pierwszy punkt).
- Brzmienie z punktu 1 *To do* („its *Goal* leaves the walk to no later slice”) pomija kawałek, który odkłada późniejszemu kawałkowi tylko część przejścia, a resztę przechodzi sam, jak pozwala WAY-406; reguła ma objąć i ten kawałek, w części, którą przechodzi.
- AIR-803, zrzuty: linia „Do not push, open a request or deploy.” stała w 41 z 68 zleceń katalogu; zrzutów nie pokazały kawałek 1 i poprawka po przeglądzie całej zmiany w katalogu (`cycle.md:336`, `:420`) oraz korekta 1 w samouczku (`reports/correction-1-handoff.md:7`: „Commit by path; push nothing.”; prowadzący wznowił agenta osobno po trzy zrzuty, `cycle.md:142-143`).
- AIR-803, zrzuty: wyjątek dla zrzutu stoi w `task-cycle/skill/SKILL.md` (akapit „The cycle writes only in the task's worktree…”, ok. linii 80–84), który czyta prowadzący, a nie w `task-cycle/change/ui_check.md`, który agent czyta przy zrzucie.
- AIR-803, krok powrotu: w samouczku zlecenie kroku powrotu mówiło „You change no product code and no test.” (`reports/return-handoff.md:5`), agent uznał je za ważniejsze od `task-cycle/change/SKILL.md`, sekcja „1. Read” (WAY-420, „the whole change as the one author, or the return step of a planned change: every such place”), a `task-cycle/skill/return_step.md` o tym milczy.
- AIR-803, krok powrotu: nowe zdanie w `return_step.md` nie poszerza WAY-420 — zapisy dawnych cykli, *Rationale* i *Rejected* decyzji oraz cytaty starego tekstu zostają, jak mówi sekcja „1. Read” `task-cycle/change/SKILL.md` („A place counts where it states it as what holds today…”); agent na tańszym modelu, który czyta tylko `return_step.md`, powinien to zobaczyć w samym zdaniu.
- AIR-804: skrypt `task-cycle/handoff_rows_check.py` (od 2026-11-29, AIR-755) bierze każdą liczbę po `row`/`rows` za wiersz *Settlements to record* — tak, jak kazało zadanie, które go wprowadziło; odesłań do innych tabel planu tamto zadanie nie przewidziało.
- AIR-804, przypadki: w katalogu wykonawca kawałka 3 dostał ustalenie 2 („Noszona odzież spowalnia wychładzanie ciała.”, `reports/executor-1-handoff.md:28`) i zapytał prowadzącego (Q-12, `cycle.md:241`); w pierwszym-narzedziu prowadzący dopisywał sprostowania (`reports/executor-10-handoff.md:70`); w samouczku kawałek 2 odsyłał do „Foundation entries, rows 1 and 9” i po cichu dostał ustalenia 1 i 9 (`reports/executor-2-handoff.md:33-35`), choć wpis 9 pochodzi z ustalenia 6 (`plan.md`, tabela *Foundation entries*, kolumna *From*: „Settlements row 6”).
- AIR-804, pomiar na wszystkich zleceniach trzech cykli: katalog 31 dopisanych wierszy, z czego 28 z innych tabel; pierwsze-narzedzie 34 → 19 po wykluczeniu; samouczek 43 → 18.
- AIR-804, formy odesłań w zleceniach trzech cykli: nazwa tabeli stoi prawie zawsze zaraz przed numerem („Foundation entries, row N”, „Foundation entries row N”, „(Choices, row N”, „Depends on: Foundation entries rows N, N”).
- AIR-804, nazwa tabeli w zleceniach stoi też w kursywie („the plan's *Choices*, row 5”, pierwsze-narzedzie, m.in. `reports/executor-4-handoff.md`) i może być złamana między wierszami, bo sekcja kawałka to tekst planu łamany na ok. 100 znakach; plan ma trzy tabele — *Foundation entries*, *Coverage*, *Choices* (`task-cycle/plan/SKILL.md`, sekcja „3. Write the plan”).
- AIR-804, grupa liczb po nazwie tabeli: w zleceniach stoją formy „Foundation entries, rows 1 and 9”, „Foundation entries, rows 3, 4 and 5” i zakres „Foundation entries rows 1–8” (samouczek `reports/executor-1-handoff.md:34`).
- AIR-804, numer wpisu: tabela *Foundation entries* nie ma kolumny numeru; w planach katalogu i samouczka komórka *Entry* zaczyna się od numeru („16. D-58 — …”), zgodnego z pozycją wiersza, a plan pierwszego-narzedzia nie numeruje wpisów wcale.
- AIR-804, formy komórki *From* w trzech planach: „Settlements row 2; Choice C11” (katalog), „*Settlements to record*, row 5” i „*Settlements to record*, rows 17 and 18” (pierwsze-narzedzie), „Settlements row 6” i „To do 6 (what row 5 makes of D-337's sentence on the health cell)” (samouczek, gdzie „row 5” to ustalenie 5 o komórce zdrowia).
- Zasady WAY-148, że zlecenie niesie fragment planu słowo w słowo, i decyzji WAY-420 (szukanie innych miejsc zmienionego faktu) zadanie nie zmienia — punkty 3–6 *To do* opierają się na nich; WAY-148 dostaje tylko zdanie o bloku z wiersza 4 *Settlements to record*.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- **WAY-148**, akapit drugi — zmieniana przez to zadanie: dostaje zdanie z wiersza 4 *Settlements to record*; zasada kopiowania fragmentu planu słowo w słowo zostaje; na tym akapicie stoją punkty 4–6 *To do*: „Where the section of the plan that a slice's handoff carries names a row of the task's *Settlements to record* by its number, the handoff carries under that section, apart from its copied words, a block with one line for each such number that gives the words of that row from the task and, where the foundation step wrote an entry for the row, the entry's identifier beside them. Before the orchestrator sends such a handoff it runs on it a script of the-way that ends with an error where a number has no line with the words of its row, prints the lines missing and, with its switch `--fix`, writes them into the block itself; the script does not check the identifier.”
- **WAY-406** — bez zmiany; punkt 1 *To do* każe zleceniu nie zatrzymywać przejścia, które ta decyzja nakłada: „in a change made from a plan, the executor of each slice that alters such behaviour walks through its slice, read against the passages of the task its handoff gives, save what its slice leaves to a later slice.”
- **WAY-160** — bez zmiany; ograniczenie bramki, które punkt 1 *To do* odróżnia od przejścia: „The gate's run on the cycle's own system is the orchestrator's alone: no author, executor or reviewer runs it, and neither a plan's *Checks* nor a handoff names a run of it.”
- **WAY-229** — bez zmiany; klasa kawałka zostaje domyślna, czego dotyczy odrzucony wariant z pytania 1: „by default a class cheaper than the orchestrator's, for code that carries settled matters into the product, ordinary implementation that takes decisions of its own included”.
- **WAY-316** — bez zmiany; punkt 2 *To do* stoi na niej: „Where a change alters what a screen shows, the screenshots that its author or reviewer shows the human are embedded as images in the description of the request, from a place that the foundation of the product settles outside the product's repository; the-way names no place.”
- **WAY-420** — bez zmiany; punkt 3 *To do* przenosi ją do pliku kroku powrotu: „The one author, and the agent of a planned change's return step, change every place the search finds.”
- **WAY-11** — bez zmiany; zdanie, za którym staje punkt 3 *To do*: „an agent compares with the code the foundation entries the change writes or changes, those its task names and those the search of the foundation found, and the part map of the parts the task touched, and corrects in the same change whatever no longer matches.”
- **WAY-344** — bez zmiany; obejmuje nowe czytanie planu przez skrypt (punkty 4–5 *To do*): „where a field is missing or stands under another name the script ends with an error that names it, never guessing and never reading the absence as an empty value”; „Each reading of a file that the rule covers has one test that gives the file without one of the fields it needs and asserts the failure that names that field”.

## Settlements to record

Candidates: 8 shown, 6 accepted — 2026-12-05

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Zlecenie kawałka, który zmienia to, co widzi użytkownik, i sam przechodzi przez działający produkt, mówi, że przejście uruchamia produkt; ograniczenie uruchamiania sprawdzeń w zleceniu nazywa, co wstrzymuje, i nie wstrzymuje przejścia. | skill or instruction file: `task-cycle/skill/planning.md` | *Questions to settle*, pytanie 1 (z *Not chosen*) | czy zamiast zdania w zasadach zlecenia dołożyć obejście do mechanicznego sprawdzenia raportu kawałka |
| 2 | Zlecenie zabraniające wypychania zabrania wypychania gałęzi zadania i nie zatrzymuje zrzutu ekranu w miejscu zrzutów. | skill or instruction file: `task-cycle/change/ui_check.md` | *Questions to settle*, pytanie 2 (z *Not chosen*) | czy pisać ogólne zdanie o zakazach zlecenia sprzecznych z metodą zamiast zdania przy zrzucie |
| 3 | Skrypt numerów wierszy nie liczy liczby po nazwie innej tabeli planu, a liczbę po `Foundation entries` liczy jako wiersze ustaleń, które nazywa komórka *From* tego wpisu, czytana tą samą regułą co sekcja kawałka. | data or code: `task-cycle/handoff_rows_check.py` (opis skryptu i testy) | *Questions to settle*, pytania 3 i 4 (z *Not chosen*) | czy liczby po innej tabeli po prostu pomijać, i czy w *From* czytać tylko formę `Settlements row N` |
| 4 | WAY-148 mówi, że blok pod skopiowaną sekcją niesie też wiersze ustaleń, do których sekcja odsyła przez wiersz *Foundation entries*, a liczba po nazwie innej tabeli planu nie nazywa wiersza ustaleń. | sentence of WAY-148 | punkt 4 *To do*; przyjęte przez doradcę dnia w imieniu Mariusza, 2026-12-05: „przyjmuję wiersz 4; decyzja ma mówić to, co robi kod, a zdanie nie rusza zasady kopiowania fragmentu planu słowo w słowo, której dotyczyło »nie ruszać WAY-148«” | czy krok powrotu dopisze do WAY-148 rozszerzenie bloku, czy zostawi decyzję mówiącą tylko o numerach wierszy ustaleń |
| 5 | Skrypty sprawdzające `task-cycle/handoff_rows_check.py` i `task-cycle/record_form_check.py` mają wiersz ze statusem w tabeli „Files of this kind”. | guidelines: coding | *Questions to settle*, pytanie 5 (z *Not chosen*) | czy dopisać wiersz także pliku, którego zadanie poza tym nie zmienia |
| 6 | Odesłanie do wiersza *Foundation entries*, którego plan nie ma, nie daje ustalenia i nie zatrzymuje skryptu, ale skrypt wypisuje ostrzeżenie z planem i numerem wiersza, które prowadzący widzi przy wysyłce zlecenia. | data or code: `task-cycle/handoff_rows_check.py` (opis skryptu i test) | *Questions to settle*, pytanie 6 (z *Not chosen*) | czy przy brakującym wierszu kończyć skrypt błędem, czy milczeć |

## Out of scope

- Rzadsze formy odesłań do wpisów fundamentu bez nazwy tabeli, np. „the new decision of row 1” (5 razy w samouczku) — dalej dadzą zły wiersz; wzorzec pod każdą formę byłby łataniem.
