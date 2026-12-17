Uwagi doradcy dnia w imieniu Mariusza

Fix or let through, 1 (where the shared command-line module stands) — move it in this request to `elements-common`; the dependency of `process-audit` on `elements-common` is allowed (one line in the part map). Shared rules of form are that part's job, and a later move costs a file and the imports of seventeen scripts, while now it costs the same round that item 2 takes anyway.

Fix or let through, 2 (Minor findings 1 and 2) — fix in this request. With the module in `elements-common` both mostly fall away: the clause leaves the sentence of `project-level` in `foundations/part_map.md`, restoring its old reading, and `guidelines/coding-shared-module.md` already names `elements-common` in *Applies to* and *Where in code*. Check after the move that both lines read right and that nothing else still points to `project-level/command_line.py`.

