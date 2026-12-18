"""The readiness check of a project definition: the conditions of the readiness approval a script
can decide (WAY-118).

Usage, from any directory:

    python -B <the-way>/project-level/readiness_check.py DEFINITION [--before-approval]
    python -B <the-way>/project-level/readiness_check.py DEFINITION --fingerprint

The definition follows `project-level/definition_template.md`. The check reports:

- structure — a `Status:` line under the title, and every heading of the template once, in its
  order, with no other second-level heading;
- a — no section holds the word `TODO`, and none is empty (`none` states that nothing is there);
  under "Projected foundation changes" a `TODO` in a field of an entry — a line `- **<Field>:** …`
  and the indented lines that continue it — or in a meaning sentence (lines beginning with `>`) is
  no gap: the task that writes the entry into the foundation completes the fields waiting for code
  or the world, and its foundation check reads them. The binding sentence, a definition, and a
  decision's *Rationale* and *Rejected*, which the human can settle at the project level, stay
  gaps;
- d — every item under "Open questions" ends with `— resolved in: breakdown` or
  `— resolved in: task: <name>`;
- e — the approval record holds its two lines, and its fingerprint matches the definition;
- f — "Projected foundation changes" begins with `Candidates: <n> shown, <k> accepted —
  YYYY-MM-DD`, k is no more than n, and no working table `### Candidates in progress` stands in it;
- g — "Technology" lists the choices the project needs, each item ending
  `— held by: <PREFIX>-<NN>` or `— projected: <question>`, whose question a heading
  `#### <identifier> — <question>` under "Projected foundation changes" holds; no item still
  reads `— open`, and the section never reads `none`;
- h — no projected decision, a heading `#### (new) — <question>` or `#### <PREFIX>-<NN> —
  <question>` under `### Decisions` of "Projected foundation changes", has a paragraph of binding
  sentences of more than three sentences or 300 words, or binding sentences of more than 600 words
  in all (WAY-05), the limits and the count of `elements/common/foundation_text.py`, which
  `foundation_check.py` reports in the entry once a task writes it; and no `###` heading there is
  none of the template's subsections, and no other line under `### Decisions` that begins with `#`
  is no decision heading, since a decision under such a heading would pass unmeasured.

With --before-approval the check leaves out e and the approval record, since the human has not
approved yet, and reports h as a finding. Without it h is a line beginning `listed:`, counted in
no total and changing no exit code: a definition already approved is not approved again for a
decision the log holds shorter. --fingerprint prints the fingerprint the approval record is to
carry, once the structure holds. Exit codes: 0 nothing found, 1 findings, 2 the call or the file
is wrong. The check decides neither condition c (the one search of the whole foundation an agent
makes at the readiness approval) nor what the human approved; no projected entry carries a field of
approval.
"""

import argparse
import os
import re
import sys
from dataclasses import dataclass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "relation-model"))
sys.path.insert(0, os.path.join(HERE, "..", "elements", "common"))
from fingerprint import fingerprint  # noqa: E402
from foundation_text import binding, measures  # noqa: E402

SECTIONS = (
    "Goal",
    "Background",
    "In scope",
    "Out of scope",
    "Inputs and constraints",
    "Deliverables",
    "Success",
    "Risks",
    "Open questions",
    "Touched parts and decisions",
    "Technology",
    "Projected foundation changes",
    "Approval record",
)
APPROVAL_RECORD = "Approval record"
OPEN_QUESTIONS = "Open questions"
PROJECTED = "Projected foundation changes"
TECHNOLOGY = "Technology"

HEADING = re.compile(r"^## (?!#)(.*?)\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
TODO = re.compile(r"\bTODO\b")
ITEM = re.compile(r"^- ")
NESTED_ITEM = re.compile(r"^\s+([-*+]|\d+[.)]) ")
RESOLVED = re.compile(r"— resolved in: (breakdown|task: \S.*)$")
CANDIDATES = re.compile(r"^Candidates: (\d+) shown, (\d+) accepted — \d{4}-\d{2}-\d{2}$")
WORKING_TABLE = "### Candidates in progress"
TECHNOLOGY_ITEM = re.compile(
    r"^\S.*? — (?:held by: (?P<held>\S.*?)|projected: (?P<question>\S.*?)"
    r"|(?P<open>open))\s*$"
)
DECISION_IDENTIFIER = re.compile(r"^[A-Z][A-Z0-9]*-\d+$")
PROJECTED_HEADING = re.compile(r"^#### .+? — (.+?)\s*$")
DECISIONS = "### Decisions"
DECISION_HEADING = re.compile(r"^#### (?:\(new\)|[A-Z][A-Z0-9]*-\d+) — \S")
SUBSECTIONS = tuple(
    "### " + name
    for name in ("Decisions", "Invariants", "Glossary", "Environment facts", "Part map")
)
SUBSECTION_FORM = "one of " + ", ".join("`%s`" % name for name in SUBSECTIONS)
DECISION_FORM = "`#### (new) — <question>` or `#### <PREFIX>-<NN> — <question>`"
FIELD = re.compile(r"^- \*\*([^*]+):\*\*")
MEANING = re.compile(r"^>")
STATUS = re.compile(
    r"^Status: (definition — open: \S.*|awaiting approval"
    r"|approved \d{4}-\d{2}-\d{2})$"
)
APPROVAL_LINES = (
    ("Approved by", re.compile(r"^- Approved by: \S.*, \d{4}-\d{2}-\d{2}$")),
    ("Definition fingerprint", re.compile(r"^- Definition fingerprint: ([0-9a-f]{8})$")),
)


@dataclass
class Finding:
    condition: str
    line: int
    message: str

    def __str__(self):
        return "fail: %s — line %d: %s" % (self.condition, self.line, self.message)


@dataclass
class Section:
    name: str
    heading_line: int
    lines: list  # (line number, text) of every line up to the next heading


def split(text):
    """Return the lines of the definition outside its sections, and its sections in order.

    A line inside a fenced block is never a heading."""
    preamble, sections, fenced = [], [], False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            fenced = not fenced
        heading = None if fenced else HEADING.match(line)
        if heading:
            sections.append(Section(heading.group(1), number, []))
        elif sections:
            sections[-1].lines.append((number, line))
        else:
            preamble.append((number, line))
    return preamble, sections


def check_structure(preamble, sections):
    findings = []
    status = [(n, line) for n, line in preamble if line.startswith("Status:")]
    if not status:
        findings.append(Finding("structure", 1, "no `Status:` line above the first section"))
    elif not STATUS.match(status[0][1].rstrip()):
        findings.append(
            Finding(
                "structure",
                status[0][0],
                "the status reads none of "
                "`definition — open: <sections>`, `awaiting approval`, "
                "`approved YYYY-MM-DD`",
            )
        )
    names = [s.name for s in sections]
    for section in sections:
        if section.name not in SECTIONS:
            findings.append(
                Finding(
                    "structure",
                    section.heading_line,
                    "`## %s` is no section of the template" % section.name,
                )
            )
        elif names.count(section.name) > 1 and names.index(section.name) != sections.index(section):
            findings.append(
                Finding(
                    "structure", section.heading_line, "`## %s` stands a second time" % section.name
                )
            )
    for name in SECTIONS:
        if name not in names:
            findings.append(Finding("structure", 1, "the section `## %s` is missing" % name))
    known = [name for name in dict.fromkeys(names) if name in SECTIONS]
    if known != [name for name in SECTIONS if name in known]:
        line = next(s.heading_line for s in sections if s.name in SECTIONS)
        findings.append(
            Finding(
                "structure",
                line,
                "the sections stand out of the template's order: %s" % ", ".join(known),
            )
        )
    return findings


def content(section):
    return [(n, line) for n, line in section.lines if line.strip()]


def field_lines(section):
    """Return the numbers of the lines of a section that belong to a field of an entry — a line
    `- **<Field>:** …` and the indented lines that continue it — or to a meaning sentence."""
    numbers, in_field = set(), False
    for number, line in section.lines:
        if FIELD.match(line):
            in_field = True
        elif not (in_field and line.startswith((" ", "\t")) and line.strip()):
            in_field = False
        if in_field or MEANING.match(line):
            numbers.add(number)
    return numbers


def check_gaps(sections):
    findings = []
    for section in sections:
        lines = content(section)
        if not lines:
            findings.append(
                Finding(
                    "a",
                    section.heading_line,
                    "`## %s` is empty — write `none` or `TODO`" % section.name,
                )
            )
        exempt = field_lines(section) if section.name == PROJECTED else set()
        for number, line in lines:
            if TODO.search(line) and number not in exempt:
                findings.append(Finding("a", number, "`## %s` holds TODO" % section.name))
    return findings


def check_candidates(section):
    """Condition f: the step that finds foundation entries has ended and left its line."""
    lines = content(section)
    if not lines or [line.strip() for _, line in lines] == ["TODO"]:
        return []  # condition a reports the section as empty or open
    findings = []
    number, first = lines[0]
    match = CANDIDATES.match(first.rstrip())
    if not match:
        findings.append(
            Finding(
                "f",
                number,
                "`## %s` does not begin with `Candidates: <n> shown, "
                "<k> accepted — YYYY-MM-DD`" % PROJECTED,
            )
        )
    elif int(match.group(2)) > int(match.group(1)):
        findings.append(Finding("f", number, "more candidates accepted than shown"))
    for number, line in lines:
        if line.rstrip() == WORKING_TABLE:
            findings.append(
                Finding(
                    "f",
                    number,
                    "the working table of candidates still stands — "
                    "the step that finds foundation entries has not ended",
                )
            )
    return findings


def items(section):
    """Return each list item of a section as (first line number, its own text joined over the
    indented lines that continue it), and every other line of text as (number, None).

    A nested list under an item is a detail of it, and what follows the first nested item is no
    longer the item's own text."""
    result = []
    for number, line in content(section):
        if ITEM.match(line):
            result.append([number, line[2:].strip(), True])
        elif line.startswith((" ", "\t")) and result and result[-1][1] is not None:
            if NESTED_ITEM.match(line):
                result[-1][2] = False
            elif result[-1][2]:
                result[-1][1] += " " + line.strip()
        else:
            result.append([number, None, False])
    return [(number, text) for number, text, _ in result]


def check_open_questions(section):
    findings = []
    lines = content(section)
    if [line.strip() for _, line in lines] == ["none"]:
        return findings
    for number, text in items(section):
        if text is None:
            findings.append(
                Finding(
                    "d", number, "a line under `## %s` that is no question item" % OPEN_QUESTIONS
                )
            )
        elif not RESOLVED.search(text):
            findings.append(
                Finding(
                    "d",
                    number,
                    "the question names no place it is resolved "
                    "in — end it with `— resolved in: breakdown` or "
                    "`— resolved in: task: <name>`",
                )
            )
    return findings


def projected_questions(section):
    """Return the question of every decision heading `#### <identifier> — <question>` of a
    section."""
    return {match.group(1) for _, line in section.lines if (match := PROJECTED_HEADING.match(line))}


def check_technology(section, projected_section):
    """Condition g: the step that settles the project's technology has ended and left its list."""
    lines = content(section)
    if not lines or [line.strip() for _, line in lines] == ["TODO"]:
        return []  # condition a reports the section as empty or open
    if [line.strip() for _, line in lines] == ["none"]:
        return [
            Finding(
                "g",
                lines[0][0],
                "`## %s` reads `none` — list the choices the project "
                "needs, each with the entry that settles it" % TECHNOLOGY,
            )
        ]
    questions = projected_questions(projected_section)
    findings = []
    for number, text in items(section):
        if text is None:
            findings.append(
                Finding("g", number, "a line under `## %s` that is no choice item" % TECHNOLOGY)
            )
            continue
        match = TECHNOLOGY_ITEM.match(text)
        if not match:
            findings.append(
                Finding(
                    "g",
                    number,
                    "the choice ends with none of "
                    "`— held by: <decision>`, `— projected: <question>`",
                )
            )
        elif match.group("open"):
            findings.append(
                Finding(
                    "g",
                    number,
                    "the choice is still open — the step that settles the technology has not ended",
                )
            )
        elif match.group("held") is not None and not DECISION_IDENTIFIER.match(match.group("held")):
            findings.append(Finding("g", number, "`held by:` names no decision as `<PREFIX>-<NN>`"))
        elif match.group("question") is not None and match.group("question") not in questions:
            findings.append(
                Finding(
                    "g",
                    number,
                    "`projected:` names a question no heading under `## %s` holds" % PROJECTED,
                )
            )
    return findings


def read_decisions(section):
    """The projected decisions of a section and the headings that keep one from being read.

    Returns (line number, heading, binding paragraphs) of each decision under `### Decisions`,
    read as `foundation_check.py` reads an entry: from its heading to the next line that begins
    with `#`, the binding sentences before its first field, `*Rationale:*` or `*Rejected:*`, a
    meaning sentence (a line beginning with `>`) left out; and (line number, heading, what it
    should read) of each `###` heading that is none of the template's subsections and each other
    line under `### Decisions` that begins with `#` and is no decision heading. A line inside a
    fenced block is never a heading."""
    decisions, odd, inside, body, fenced = [], [], False, None, False
    for number, line in section.lines:
        if FENCE.match(line):
            fenced = not fenced
        heading = None if fenced else line.startswith("#")
        if not heading:
            if body is not None and not MEANING.match(line):
                body.append((number, line))
            continue
        body = None
        if line.startswith("### "):
            inside = line.rstrip() == DECISIONS
            if line.rstrip() not in SUBSECTIONS and line.rstrip() != WORKING_TABLE:
                odd.append((number, line.rstrip(), SUBSECTION_FORM))
        elif inside:
            if DECISION_HEADING.match(line):
                body = []
                decisions.append((number, line.rstrip(), body))
            else:
                odd.append((number, line.rstrip(), DECISION_FORM))
    return [(number, heading, binding(body)) for number, heading, body in decisions], odd


def check_projected_decisions(section):
    """Condition h: a decision that is read holds the limits of WAY-05 that the foundation check
    holds the entry to once a task writes it, and a heading that keeps a decision from being read
    is a finding, since the decision would pass unmeasured (WAY-344)."""
    decisions, odd = read_decisions(section)
    findings = [
        Finding("h", number, "`%s` is no heading the check reads: it reads %s" % (heading, form))
        for number, heading, form in odd
    ]
    for number, heading, paragraphs in decisions:
        for what in measures(paragraphs):
            findings.append(Finding("h", number, "`%s`: %s" % (heading, what)))
    return findings


def definition_fingerprint(text):
    """The fingerprint of the definition: of its text from the `## Goal` line up to the
    `## Approval record` line, that line left out."""
    lines = text.splitlines()
    _, sections = split(text)
    start = next(s.heading_line for s in sections if s.name == SECTIONS[0])
    end = next(s.heading_line for s in sections if s.name == APPROVAL_RECORD)
    return fingerprint("\n".join(lines[start - 1 : end - 1]))


def check_approval_record(section, text):
    findings = []
    lines = content(section)
    if len(lines) != len(APPROVAL_LINES):
        return [
            Finding(
                "e",
                section.heading_line,
                "the approval record holds %d lines, not the "
                "two: Approved by, Definition fingerprint" % len(lines),
            )
        ]
    for (number, line), (name, form) in zip(lines, APPROVAL_LINES):
        match = form.match(line.rstrip())
        if not match:
            findings.append(Finding("e", number, "the line is not `- %s: …` in its form" % name))
        elif name == "Definition fingerprint" and match.group(1) != definition_fingerprint(text):
            findings.append(
                Finding(
                    "e",
                    number,
                    "the fingerprint %s does not match the "
                    "definition, whose fingerprint is %s — the definition "
                    "changed after its approval and goes through the readiness "
                    "approval again" % (match.group(1), definition_fingerprint(text)),
                )
            )
    return findings


def check(text, before_approval=False):
    preamble, sections = split(text)
    findings = check_structure(preamble, sections)
    if findings:
        return findings
    by_name = {s.name: s for s in sections}
    checked = [s for s in sections if not (before_approval and s.name == APPROVAL_RECORD)]
    findings += check_gaps(checked)
    findings += check_open_questions(by_name[OPEN_QUESTIONS])
    findings += check_candidates(by_name[PROJECTED])
    findings += check_technology(by_name[TECHNOLOGY], by_name[PROJECTED])
    if before_approval:
        findings += check_projected_decisions(by_name[PROJECTED])
    if not before_approval:
        findings += check_approval_record(by_name[APPROVAL_RECORD], text)
    return sorted(findings, key=lambda f: f.line)


def listed_lines(text):
    """The lines that report condition h in a definition already approved: no finding, so that a
    caller that takes the findings of `check` as failures does not take these."""
    _, sections = split(text)
    section = next((s for s in sections if s.name == PROJECTED), None)
    if section is None:
        return []
    return [
        "listed: %s — line %d: %s" % (f.condition, f.line, f.message)
        for f in check_projected_decisions(section)
    ]


def read(path):
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read(), None
    except FileNotFoundError:
        return None, "no file %s" % path
    except UnicodeDecodeError:
        return None, "%s is not UTF-8 text" % path
    except OSError as error:
        return None, "cannot read %s: %s" % (path, error.strerror)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check a project definition against the "
        "conditions of the readiness approval a script decides."
    )
    parser.add_argument("definition", help="the project definition, a Markdown file")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--before-approval", action="store_true", help="leave out the approval record"
    )
    mode.add_argument(
        "--fingerprint",
        action="store_true",
        help="print the fingerprint the approval record is to carry",
    )
    args = parser.parse_args(argv)
    text, error = read(args.definition)
    if error:
        print("error: " + error, file=sys.stderr)
        return 2
    if args.fingerprint:
        findings = check_structure(*split(text))
        if findings:
            for finding in findings:
                print(finding)
            return 1
        print(definition_fingerprint(text))
        return 0
    findings = check(text, before_approval=args.before_approval)
    for finding in findings:
        print(finding)
    if not args.before_approval:
        for line in listed_lines(text):
            print(line)
    left_out = " (approval record left out: --before-approval)" if args.before_approval else ""
    print(
        "readiness: %s%s"
        % ("%d finding(s)" % len(findings) if findings else "nothing found", left_out)
    )
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
