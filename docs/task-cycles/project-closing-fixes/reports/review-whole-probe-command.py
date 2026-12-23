import sys, unittest
sys.dont_write_bytecode = True
sys.path.insert(0, "project-level")
import test_plan_state as t

class Probe(t.Command):
    def _one(self, relation, membership):
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.state("done")
        self.cycle(record, source="the task document", relation=membership)
        self.set_line(record, "Task relation", relation)
        self.commit_cycles()
        try:
            out = self.run_reader(0)
            code = 0
        except AssertionError:
            code = 1
            out = self.run_reader(1)
        print("\n##", relation, "|", membership, "| exit", code)
        print("\n".join(l for l in out.splitlines() if " reports:" in l))
    def test_zz1(self): self._one("plan item: the plan in the backlog — reports", "plan.md — reports")
    def test_zz2(self): self._one("plan item: the plan in the backlog — reports", "other-plan.md — reports")
    def test_zz3(self): self._one("plan item: plan.md (handed over 2026-10-02) — reports", "plan.md — reports")
def load_tests(loader, tests, pattern):
    return unittest.TestSuite(Probe("test_zz%d" % i) for i in (1, 2, 3))
if __name__ == "__main__":
    unittest.main()
