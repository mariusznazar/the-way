# Audit

The human who approves the exemplar tests does not judge tests below end-to-end ones, so the audit
shows each proposal with what the product gains by it and each fault with its place and its effect.

Where the product has tests:

- **Levels** (WAY-242). Name the levels the product's tests already stand at, each with its
  tests; the audit covers every one of them. For each level, judge its tests, compare them, and
  give:
  - its proposed exemplar test, with one sentence of what the product gains by it, such as "every
    new integration test sets up its data through the fixtures as this one does";
  - its findings, all of them, under no limit, each with its file and line and one sentence of its
    effect, measured against the rules of the testing template and those the product holds — such
    as a test that builds the value it expects by calling the function under test, so that it
    passes whatever the code gives.
- **Trust boundaries** (WAY-235). For each trust boundary of the product's map, say whether
  a test checks its refusal directly, with that test's file and line, or that none does. A boundary
  a test is due at under WAY-235 that has none is also a cause of the audit's list, its place the
  boundary's name. A boundary that is only the configuration of someone else's service has
  no test due and stays with the review of each change that touches it (WAY-48): say that beside it,
  and it is no cause. At each boundary where a refusal loses the only copy of the data, say which
  decision of the product settles what becomes of the refused data; where none does, that is also a
  cause of the list, its place the boundary's name, weighed as every cause is (WAY-235).
- The audit ends as `product-guidelines/audit_end.md` gives.
