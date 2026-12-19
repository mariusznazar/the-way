# Findings of a red CI run (head 596e320c, run https://github.com/mariusznazar/the-way/actions/runs/50438888488) — for the fix

The final gate (CI, `tests` on Linux and `tests-windows`) failed on one test, in the directory `product-guidelines`:
`test_skill_references.TheSkillsOfTheWay.test_no_skill_file_holds_a_dead_pointer`, with four listed pointers:

- `project-level/lead/skill/SKILL.md:155: 'conversation_template.md' names no file of the-way: no file of that name beside the skill or below it`
- `project-level/lead/skill/SKILL.md:217: 'conversation_template.md' names no file of the-way: no file of that name beside the skill or below it`
- `project-level/lead/skill/SKILL.md:217: 'conversation_template.md' names no file or skill of the-way: no file of that name beside the skill or below it` (the same place, listed twice, in the two checks of the test)
- one more element of the same list that the log cut off (the lists differ in 4 additional elements)

Cause: `project-level/lead/skill/SKILL.md` names the template by its bare file name, but the file lies at `project-level/lead/conversation_template.md`, not beside the skill (`project-level/lead/skill/`) or below it, so the pointer does not resolve. Fix: name the file by its path from the repository's root, `project-level/lead/conversation_template.md`, in every place of that skill file that names it by the bare name (check the whole file and the other changed files, not only lines 155 and 217), and run `python -B -m unittest discover -s product-guidelines -p "test_skill_references.py"` (or `python -B gate/run_tests.py product-guidelines`) and `python -B elements/common/foundation_check.py` before you return.
