**State: ready** — the change is made and reviewed, and no item below waits for your answer.

## What you will see

Three situations in which agents working on the-way lose time now have a written instruction:

- An agent whose instruction file is not there yet waits for it, about 20 seconds at a time and up to three times. Until it has the file, it reads no other file of the cycle's record. If the file never comes, the agent ends its turn and says so.
- The agent that leads a cycle keeps a line range given at an older commit as it is. Before it calls a foundation entry gone, it looks for the entry in every file of the foundation. For an entry that is gone, it names what took its place or which part of the plan writes it.
- An agent that changes the code of the-way learns where the code formatter is installed, that it installs no copy of its own, and which command checks the layout of one directory.

### Underneath

The first instruction stands in the definitions of the two agent types that Claude Code loads, and the decision about how the stages of a cycle pass their work now says so. An agent in Codex, or in a session without those types, does not get the waiting instruction.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. The waiting instruction stands in the agent definitions, although an earlier decision had refused to put the general ban on reading other files there. The day's adviser session answered this on your behalf while the task was prepared, and you have not confirmed it yet. The answer: the decision gets a sentence that covers only the time while the instruction file is missing, the general ban stays in the instruction file, and agents without the definitions get no waiting rule. The other ways were to leave the decision alone, or to drop the ban on reading other files from the new text.
2. The decision now says that no test and no standing rule checks any part of it, and that the agent definitions belong to what a reviewer compares with it. The review asked for this. A test that only looks for the words of the new text was the other way, and it would check no behaviour.
3. The explanation under an older decision, about sessions without the agent types, still says that such a session loses only a saving. It now also lacks the waiting instruction. The cycle left that explanation as it is, because explanations of decisions are not rewritten.

## Cost

About 14 minutes of work up to the opening of this request, and 8.7 million tokens, most of them read from a cache: 6.9 million on Claude Sonnet and 1.7 million on Claude Opus. One round of review and fix. The table of stages is in the record linked at the end.

## How to merge

Merge with a merge commit, so that the link to the record keeps working.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** - zmiana jest zrobiona i przejrzana, a żaden punkt poniżej nie czeka na Twoją odpowiedź.

## Co zobaczysz

Trzy sytuacje, w których agenci pracujący nad the-way tracą czas, mają teraz zapisaną instrukcję:

- Agent, którego plik z poleceniem jeszcze nie istnieje, czeka na niego, za każdym razem około 20 sekund i najwyżej trzy razy. Dopóki go nie ma, nie czyta żadnego innego pliku z dziennika cyklu. Jeśli plik się nie pojawi, agent kończy turę i mówi o tym.
- Agent prowadzący cykl zostawia bez zmian zakres linii podany dla starszego commita. Zanim uzna wpis fundamentu za usunięty, szuka go we wszystkich plikach fundamentu. Dla wpisu, którego nie ma, podaje następcę albo część planu, która go napisze.
- Agent zmieniający kod the-way dowiaduje się, gdzie jest zainstalowany program układający kod, że nie instaluje własnej kopii i którą komendą sprawdza układ jednego katalogu.

### Pod spodem

Pierwsza instrukcja stoi w definicjach dwóch typów agentów, które ładuje Claude Code, a decyzja o tym, jak etapy cyklu przekazują sobie pracę, teraz to mówi. Agent w Codeksie albo w sesji bez tych typów nie dostaje reguły czekania.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

none

### Akceptujesz, scalając

Scalenie przyjmuje te punkty; jeśli któryś Ci nie pasuje, napisz który.

1. Instrukcja czekania stoi w definicjach agentów, choć wcześniejsza decyzja odrzuciła umieszczenie tam ogólnego zakazu czytania innych plików. Odpowiedział na to w Twoim imieniu doradca dnia przy przygotowaniu zadania i jeszcze tego nie potwierdziłeś. Odpowiedź: decyzja dostaje zdanie tylko o czasie, gdy pliku z poleceniem brakuje, ogólny zakaz zostaje w pliku z poleceniem, a agenci bez tych definicji nie dostają reguły czekania. Pozostałe drogi to nie ruszać decyzji albo usunąć z nowego tekstu zakaz czytania innych plików.
2. Decyzja mówi teraz, że żaden test ani stała reguła nie sprawdza żadnej jej części i że recenzent porównuje z nią także definicje agentów. Poprosił o to przegląd. Drugą drogą był test szukający samych słów nowego tekstu, który nie sprawdzałby żadnego zachowania.
3. Objaśnienie pod starszą decyzją, o sesjach bez tych typów agentów, dalej mówi, że taka sesja traci tylko oszczędność. Teraz brakuje jej też instrukcji czekania. Cykl zostawił to objaśnienie, bo objaśnień decyzji się nie przepisuje.

## Koszt

Około 14 minut pracy do otwarcia tej prośby i 8,7 miliona tokenów, w większości z pamięci podręcznej: 6,9 miliona na Claude Sonnet i 1,7 miliona na Claude Opus. Jedna runda przeglądu i poprawki. Tabela etapów jest w dzienniku, do którego link stoi na końcu.

## Jak scalić

Scalić commitem scalającym, żeby link do dziennika dalej działał.

</details>

## Technical changes

- Agents now wait for a missing handoff: one new paragraph in `task-cycle/agent-types/the-way-stage.md` and `the-way-author.md`, with the generated copies in `.claude/agents/` (commit `d1d76a08`).
- The slice handoff keeps a range at a named commit and searches the whole foundation before calling an entry gone: `task-cycle/skill/planning.md` (commit `d1d76a08`).
- The coding guidelines say where Ruff stands and how to check the layout of one directory: `guidelines/coding.md` (commit `d1d76a08`).
- The decision on how stages pass their work carries the new paragraph (commit `d1d76a08`) and says in *Verification* that nothing checks it (commit `fc8cd754`): WAY-148 in `foundations/decisions.md`.

## Checks

- The final gate is the CI run on the last head of this request; its result is added here once it ends. The full gate was not run on the cycle's own system.
- Focused checks of the author and the reviewer passed: the foundation check with 0 errors, the tests of `agent-instructions` (53), the agent type tests, the installation tests of the agent types and of the coding guidelines, the skill reference tests, the instruction file check and the layout check of `agent-instructions`.
- Own-work check of the author: the three texts of the task stand word for word in the six files, line breaks aside; the reviewer repeated it with the same result.
- The record checks are added here with the record's link.

## Foundation entries

- WAY-148, how the stages of a task cycle pass their work (row 1): the definition of an agent type tells an agent that lacks its handoff to wait and to read no other file of the record directory until it has it; the general ban stays in the handoff, and Codex and a session without the types get no rule of waiting. No invariant and no test checks any part of the decision.

## Minor findings

none

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** an independent task that adds three instructions for agents and one sentence of WAY-148; the task document as accepted on 2026-12-24, on base `88eec3e7`.
- **Process pin:** `88eec3e7`.
- **Spec:** none; the task gives the texts and their places, so no design choice was open.
- **Route:** one author without a plan, since the change is a few short texts.
- **Plan:** none.
- **Choices:** 2 rows in the questions table of the record.
- **Blocking findings left:** none; the one blocking finding of the review was fixed and the fix passed.
- **Record:** added after this request opens.
