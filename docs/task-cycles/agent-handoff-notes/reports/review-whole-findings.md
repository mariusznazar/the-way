# Findings of the review of the whole change (d1d76a08)

## Findings

### Critical

none

### Important

1. **The new paragraph of WAY-148 has no check, and *Verification* does not say so.** Blocking, within the task (row 1 of *Settlements to record*).
   - **Place:** `foundations/decisions.md:6932-6935` (the new binding paragraph) and the *Verification* of the same entry, which the change leaves as it was.
   - **What is wrong:** the paragraph has four parts: the definition of each type tells the agent to wait for a missing or empty handoff; it tells the agent to read no other file of the record directory until then; the general ban stays in the handoff and out of the definitions; an agent in Codex or in a session without the types gets no rule of waiting. No invariant holds any of them. No test holds them: no file has a line `decision: WAY-148`, and the eight tests of `task-cycle/test_agent_types.py` check nothing of the waiting paragraph. *Verification* has an agent compare "the stage handoff, return, report and orchestrator's ruling" with the decision. The definitions of the types are not among those objects, neither example names them, and nothing says the parts are unchecked.
   - **Why it matters:** a later change can delete the paragraph from both definitions, or move the general ban into them, with every test green. The generated copies would follow the definitions, so their test stays green too. A reviewer who compares by *Verification* is not pointed at the definitions. WAY-419 grades this Important whatever the form of the entry; WAY-12 asks for the unchecked part in *Verification*.
   - **Evidence:** `git grep -n "decision: WAY-148"` finds nothing; `grep -n "148" foundations/invariants.md` finds nothing; `task-cycle/test_agent_types.py` read whole; the diff of the entry touches only the binding paragraph, *Rationale* and *Rejected*.
   - **What would settle it:** name the parts in *Verification* as unchecked, or hold the sentence on the definitions with a test that carries a line `decision:` and name the remaining parts as unchecked.
