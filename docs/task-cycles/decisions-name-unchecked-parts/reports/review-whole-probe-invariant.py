import sys, unittest
sys.path.insert(0, "elements/common")
import test_foundation_check as t
# the case class that offers derived(), on_topic(), with_new_rule()
C = [c for c in vars(t).values() if isinstance(c, type) and hasattr(c, "on_topic") and hasattr(c, "derived")][0]
new = ("- **Verification:** invariants: clock-steady. No invariant and no test checks the folder's name. An agent compares a\n  change with that part:\n  - complies: a;\n  - violates: b.")
class P(C):
    def runTest(self): pass
p = P(); p.setUp()
def show(label, v, **f):
    print("==", label); print(p.on_topic(t.DECISIONS + "\n" + p.decision(v), **f).check())
show("new form, names an invariant that does not derive from it", new)
show("unchecked words only, nothing holds", "- **Verification:** No invariant and no test checks any part of this decision.")
show("none, nothing holds", "- **Verification:** none")
show("none, test holds", "- **Verification:** none", tests__test_store_dot_py=p.STORE_TEST)
p.doCleanups()
