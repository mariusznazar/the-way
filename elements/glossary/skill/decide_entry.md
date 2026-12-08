# Decide entry

- Find what asks for the entry: a word met in the work — writing an entry, the search of the
  foundation, a task's return step (WAY-11) — that means in the product something other than a
  reader who knows its field takes it to mean; a word used in two meanings; a definition to change;
  a `TODO` in *Not* whose word the human has chosen.
- Choose the glossary by the template's "Two glossaries". A product session does not edit its
  pinned copy of the-way; a word of the process it needs goes to the human as a change for the-way
  (WAY-34).
- List the word's uses before judging it: search the English text of every file git tracks for each
  form of the word, with line breaks read as spaces so that a multi-word term split across lines is
  found (from the repository's root, in a POSIX shell such as Git Bash,
  `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -i -w`, with `\s+` between its words, which
  leaves out a pinned the-way, `.the-way`, in a product; read the printed matches, not the exit code,
  since `xargs` returns 123 when one batch of files has no match). Read every use; the uses, never a
  sense of the word, settle what follows.
- Put the word through the template's "Which words take an entry". A word that takes none: show
  the human why, with the uses, and stop once they agree.
- Search the glossary — the-way's too, in a product — for the same meaning: found under this word,
  a change to that entry; found under another term, a question in step 4; not found, a new entry.
