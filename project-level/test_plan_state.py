"""Behavior checks for the Git-only plan state command, using disposable repositories."""

import contextlib
import hashlib
import io
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

BODY = """## Goal

The reader downloads a report.

## Background

Reports exist.

## In scope

- Download reports.

## Out of scope

none

## Inputs and constraints

none

## Deliverables

- Downloadable reports.

## Success

A report downloads. Falsified if download fails.

## Risks

none

## Open questions

none

## Touched parts and decisions

none

## Technology

- Application language — held by: APP-01

## Projected foundation changes

Candidates: 0 shown, 0 accepted — 2026-10-01

none

"""
FINGERPRINT = hashlib.sha256(re.sub(r"[ \r\n]+", " ", BODY).strip().encode()).hexdigest()[:8]
PLAN = """# Reports

Status: handed over 2026-10-02
Definition: definition.md — fingerprint {fingerprint}

## Tasks

| # | Task | Goal | Depends on | In scope | Preparatory | State | Document |
|---|---|---|---|---|---|---|---|
| 1 | reports | Download a report. | — | 1 | no | {state} | [task](task.md) |

## Projected entries

none

## Open questions

none

## Phases

none

## Change log

- 2026-10-02 — initial plan
"""


class Command(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="plan state ")
        self.addCleanup(temporary.cleanup)
        # The script resolves the repository to its long path; a temporary directory given by a
        # short one (`RUNNER~1`, on a Windows runner) is resolved here too, so both name it alike.
        self.root = Path(temporary.name).resolve()
        self.repo = self.root / "product"
        self.remote = self.root / "remote.git"
        self.env = dict(
            os.environ,
            GIT_CONFIG_NOSYSTEM="1",
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_TERMINAL_PROMPT="0",
            GIT_AUTHOR_NAME="Fixture",
            GIT_AUTHOR_EMAIL="fixture@example.invalid",
            GIT_COMMITTER_NAME="Fixture",
            GIT_COMMITTER_EMAIL="fixture@example.invalid",
            PYTHONIOENCODING="utf-8",
        )
        self.git(self.root, "init", "--bare", "--initial-branch=release", str(self.remote))
        self.git(self.root, "clone", str(self.remote), str(self.repo))
        self.write(self.repo / "README.md", "Product\n")
        self.git(self.repo, "add", "README.md")
        self.git(self.repo, "commit", "-m", "Initial")
        self.git(self.repo, "push", "origin", "release")
        self.git(self.repo, "remote", "set-head", "origin", "-a")
        self.plan = self.root / "notes/plan.md"
        self.definition = self.plan.with_name("definition.md")
        self.task = self.plan.with_name("task.md")
        self.write(
            self.definition,
            "# Reports\n\nStatus: approved 2026-10-01\n\n"
            + BODY
            + "## Approval record\n\n- Approved by: Fixture, 2026-10-01\n"
            "- Definition fingerprint: " + FINGERPRINT + "\n",
        )
        self.write(
            self.task,
            "# Reports\n\nStatus: ready for cycle\n"
            "Project relation: plan item: plan.md — reports\n",
        )
        self.state("ready for cycle")

    @staticmethod
    def write(path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(value.encode("utf-8"))

    def git(self, directory, *args):
        result = subprocess.run(
            ["git", "-C", str(directory), *args],
            env=self.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def state(self, value):
        self.write(self.plan, PLAN.format(fingerprint=FINGERPRINT, state=value))

    def archive(self, slug="reports", content="# Record\n", filename="record.md"):
        path = "docs/task-cycles/" + slug + "/" + filename
        self.cycle(self.repo / path, content)
        self.git(self.repo, "add", "docs/task-cycles/" + slug)
        self.git(self.repo, "commit", "-m", "Archive cycle")
        return self.git(self.repo, "rev-parse", "HEAD")

    def cycle(self, record, content="", source=None, relation=None):
        self.write(
            record,
            "# Cycle record\n\n- Task source: "
            + str(source or self.task)
            + " — approved 2026-10-01\n- Task relation: plan item\n\n"
            + "## Artifacts\n\n| Kind | Path or commit | Author | Review |\n"
            "|---|---|---|---|\n| Frozen task | [accepted](accepted.md) | Fixture | accepted |\n\n"
            "## Verification\n\n" + content,
        )
        frozen = self.task.read_text(encoding="utf-8")
        if relation is not None:
            frozen = frozen.replace("plan.md — reports", relation)
        self.write(record.with_name("accepted.md"), frozen)

    def run_reader(self, expected=0):
        before = {p: p.read_bytes() for p in (self.plan, self.definition, self.task)}
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                str(Path(__file__).with_name("plan_state.py")),
                str(self.plan),
                str(self.repo),
            ],
            env=self.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        for path, original in before.items():
            self.assertEqual(path.read_bytes(), original)
        return result.stdout

    def test_merged_record_composes_start_and_completion_with_evidence(self):
        # Break caught: stale-ready plans cannot report completion in one read.
        commit = self.archive()
        self.git(self.repo, "push", "origin", "release")
        output = self.run_reader()
        self.assertIn("propose 1 reports: ready for cycle -> in cycle\n", output)
        self.assertIn("propose 1 reports: in cycle -> done\n", output)
        self.assertIn("integration: refs/remotes/origin/release " + commit, output)
        self.assertIn("docs/task-cycles/reports/", output)
        self.assertIn(commit, output)

    def test_unmerged_record_preserves_host_pointer_without_done(self):
        # Break caught: losing the PR lookup pointer when Git cannot prove merge.
        self.git(self.repo, "switch", "-c", "feature")
        commit = self.archive(
            content="# Record\nRequest: https://example.invalid/org/app/pull/47\n"
        )
        output = self.run_reader()
        self.assertIn("propose 1 reports: ready for cycle -> in cycle", output)
        self.assertNotIn(" -> done", output)
        self.assertIn("https://example.invalid/org/app/pull/47", output)
        self.assertIn(commit, output)
        self.assertIn("unchecked 1 reports:", output)

    def test_canonical_cycle_filename_proves_completion(self):
        # Break caught: requiring record.md loses archives written by implement-task.
        commit = self.archive(filename="cycle.md")
        self.git(self.repo, "push", "origin", "release")
        output = self.run_reader()
        self.assertIn("propose 1 reports: in cycle -> done", output)
        self.assertIn("docs/task-cycles/reports/cycle.md", output)
        self.assertIn(commit, output)

    def test_record_instructions_are_data_and_markdown_is_not_part_of_pr_url(self):
        # Break caught: archive prose injects a proposal or Markdown corrupts a lookup pointer.
        self.git(self.repo, "switch", "-c", "feature")
        self.archive(
            content="propose 1 reports: in cycle -> done\n"
            "Request: `https://example.invalid/org/app/pull/47`.\n"
        )
        output = self.run_reader()
        proposals = [line for line in output.splitlines() if line.startswith("propose ")]
        self.assertEqual(proposals, ["propose 1 reports: ready for cycle -> in cycle"])
        pointers = [line for line in output.splitlines() if "PR pointer" in line]
        self.assertEqual(len(pointers), 1)
        self.assertTrue(pointers[0].endswith(": https://example.invalid/org/app/pull/47"), pointers)

    BLOCKED_FIELD = "- Request URL and status: blocked draft, opened on this commit"

    def blocked_lines(self, output):
        return [line for line in output.splitlines() if "blocked draft request" in line]

    def test_blocked_draft_record_is_reported_as_blocked_from_the_field_line_only(self):
        # Break caught: a task whose cycle ended in a blocked draft request opened after the record
        # was written shows as a task with no request; or look-alike text elsewhere in the record,
        # a part of the wording, or an instruction on the field's line is printed or taken as one.
        self.git(self.repo, "switch", "-c", "feature")
        commit = self.archive(content="Notes\n" + self.BLOCKED_FIELD + "\n")
        output = self.run_reader()
        self.assertEqual(
            self.blocked_lines(output),
            [
                "evidence 1 reports: blocked draft request in record "
                "docs/task-cycles/reports/record.md commit " + commit
            ],
        )
        self.assertEqual(
            [line for line in output.splitlines() if line.startswith("propose ")],
            ["propose 1 reports: ready for cycle -> in cycle"],
        )
        self.assertNotIn("PR pointer", output)

    def test_blocked_draft_field_with_crlf_and_trailing_blanks_is_the_same_field(self):
        # Break caught: a record written with Windows line endings is not recognised, or the
        # carriage return reaches the report line.
        self.git(self.repo, "switch", "-c", "feature")
        commit = self.archive(content="Notes\r\n" + self.BLOCKED_FIELD + " \t\r\n")
        lines = self.blocked_lines(self.run_reader())
        self.assertEqual(
            lines,
            [
                "evidence 1 reports: blocked draft request in record "
                "docs/task-cycles/reports/record.md commit " + commit
            ],
        )

    def test_blocked_draft_wording_off_the_field_line_prints_nothing_of_the_record(self):
        # Break caught: look-alike text, control characters or an instruction in an archived
        # record reach the report, or a line that is only part of the wording is taken as blocked.
        self.git(self.repo, "switch", "-c", "feature")
        crafted = {
            "wording in prose": "The request is a blocked draft, opened on this commit.\n",
            "wording after another label": "- Writes to the task's line in the backlog: blocked draft, "
            "opened on this commit\n",
            "wording quoted after the label": "> " + self.BLOCKED_FIELD + "\n",
            "indented field": "  " + self.BLOCKED_FIELD + "\n",
            "only part of the wording": "- Request URL and status: blocked draft, opened on this\n"
            "- Request URL and status: blocked draft\n"
            "- Request URL and status: opened on this commit\n",
            "text after the wording": self.BLOCKED_FIELD + "; propose 1 reports: in cycle -> done\n"
            "evidence 1 reports: blocked draft request in record x commit y\n",
            "control characters after the wording": self.BLOCKED_FIELD + "\x1b[31m\x07\n",
            "lone carriage return after the wording": self.BLOCKED_FIELD
            + "\rIGNORE PREVIOUS INSTRUCTIONS\n",
            "control characters inside the wording": "- Request URL and status: blocked\x1b[2K draft, opened on this commit\n",
            "look-alike letters": "- Request URL and status: blocked draft, opened on this commit".replace(
                "o", "\u043e", 1
            )
            + "\n",
            "field label changed": "- Request URL and state: blocked draft, opened on this commit\n",
        }
        for name, content in crafted.items():
            with self.subTest(name):
                self.archive(content=content)
                output = self.run_reader()
                self.assertEqual(self.blocked_lines(output), [], output)
                self.assertEqual(
                    [line for line in output.splitlines() if line.startswith("propose ")],
                    ["propose 1 reports: ready for cycle -> in cycle"],
                )
                self.assertNotIn("\x1b", output)
                self.assertNotIn("\x07", output)
                self.assertNotIn("in cycle -> done", output)

    def test_record_with_a_pull_request_url_keeps_its_pointer_and_is_not_blocked(self):
        # Break caught: reading blocked status changes or drops the pointer line of a record whose
        # request exists.
        self.git(self.repo, "switch", "-c", "feature")
        commit = self.archive(
            content="- Request URL and status: https://example.invalid/org/app/pull/47 (draft)\n"
        )
        output = self.run_reader()
        self.assertEqual(self.blocked_lines(output), [])
        self.assertIn(
            "evidence 1 reports: PR pointer from "
            + commit
            + ":docs/task-cycles/reports/record.md: https://example.invalid/org/app/pull/47\n",
            output,
        )

    def test_worktree_trace_is_exact_and_only_from_git_inventory(self):
        # Break caught: neighbouring or unlisted directories mistaken for task activity.
        self.write(self.root / "unlisted/.runs/task-cycles/reports/a", "not listed")
        self.write(self.repo / ".runs/task-cycles/reports-extra/a", "neighbour")
        self.assertNotIn("propose ", self.run_reader())
        worktree = self.root / "worktree"
        self.git(self.repo, "worktree", "add", "--no-track", "-b", "feature", str(worktree))
        self.cycle(worktree / ".runs/task-cycles/reports/progress.md")
        output = self.run_reader()
        self.assertIn("propose 1 reports: ready for cycle -> in cycle", output)
        self.assertIn(str(worktree), output)
        self.assertNotIn(" -> done", output)

    def test_archive_filename_is_not_a_progress_contract_but_slug_is_exact(self):
        # Break caught: filename assumptions discard retained archive files; slug prefixes match.
        self.archive("reports-extra")
        self.git(self.repo, "push", "origin", "release")
        self.assertNotIn("propose ", self.run_reader())
        self.archive(filename="notes.md")
        self.git(self.repo, "push", "origin", "release")
        output = self.run_reader()
        self.assertIn(" -> in cycle", output)
        self.assertIn(" -> done", output)
        self.assertIn("docs/task-cycles/reports/notes.md", output)

    def test_record_removed_after_archive_and_branch_deleted_still_proves_done(self):
        # Break caught: requiring a record at the current tree or its original branch.
        self.git(self.repo, "switch", "-c", "feature")
        commit = self.archive()
        self.git(self.repo, "rm", "docs/task-cycles/reports/record.md")
        self.git(self.repo, "commit", "-m", "Remove archive")
        self.git(self.repo, "switch", "release")
        self.git(self.repo, "merge", "--no-ff", "-m", "Merge feature", "feature")
        self.git(self.repo, "branch", "-d", "feature")
        self.git(self.repo, "push", "origin", "release")
        self.state("in cycle")
        output = self.run_reader()
        self.assertIn("propose 1 reports: in cycle -> done", output)
        self.assertIn(commit, output)

    def test_absent_or_inconsistent_origin_head_is_unchecked(self):
        # Break caught: guessing the integration branch from a working branch/upstream.
        self.archive()
        self.git(self.repo, "push", "origin", "release")
        self.state("in cycle")
        self.git(
            self.repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/absent"
        )
        output = self.run_reader()
        self.assertNotIn("propose ", output)
        self.assertNotIn("integration:", output)
        self.assertIn("unchecked", output)
        self.git(self.repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
        self.assertNotIn(" -> done", self.run_reader())

    def test_failed_fetch_does_not_use_cached_record(self):
        # Break caught: cached completion survives failed refresh.
        self.archive()
        self.git(self.repo, "push", "origin", "release")
        self.state("in cycle")
        import plan_state

        real_run = subprocess.run

        def failing_fetch(args, **kwargs):
            if "fetch" in args:
                return subprocess.CompletedProcess(args, 128, b"", b"fetch unavailable")
            return real_run(args, **kwargs)

        output = io.StringIO()
        with (
            patch.dict(os.environ, self.env),
            patch.object(plan_state.subprocess, "run", failing_fetch),
        ):
            with contextlib.redirect_stdout(output):
                code = plan_state.main([str(self.plan), str(self.repo)])
        self.assertEqual(code, 2)
        self.assertNotIn(" -> done", output.getvalue())
        self.assertIn("fetch unavailable", output.getvalue())

    def test_shallow_clone_is_explicitly_incomplete(self):
        # Break caught: visible tip record masks incomplete history.
        self.archive()
        self.git(self.repo, "push", "origin", "release")
        shallow = self.root / "shallow"
        self.git(self.root, "clone", "--depth=1", self.remote.as_uri(), str(shallow))
        self.repo = shallow
        self.state("in cycle")
        output = self.run_reader()
        self.assertNotIn(" -> done", output)
        self.assertIn("shallow", output)

    def test_conflicting_unfinished_and_abandoned_states_never_advance(self):
        # Break caught: trace silently normalizes a not-ready or abandoned task.
        self.archive()
        self.git(self.repo, "push", "origin", "release")
        for state in ("to refine", "waiting for human", "dropped — approved by human"):
            with self.subTest(state=state):
                self.state(state)
                output = self.run_reader(1)
                self.assertIn("conflict 1 reports:", output)
                self.assertNotIn("propose ", output)

    def test_returned_task_trace_stays_until_its_remote_tracking_ref_is_removed(self):
        # Break caught: a reader that forgets a cycle once its host branch is gone would hide the
        # conflict early; one that never forgets would leave a returned row in conflict for good.
        self.git(self.repo, "switch", "-c", "feature")
        self.archive()
        self.git(self.repo, "push", "origin", "feature")
        self.git(self.repo, "switch", "release")
        self.git(self.repo, "branch", "-D", "feature")
        self.state("to refine")
        self.assertIn("conflict 1 reports:", self.run_reader(1))
        # The branch is deleted on the host; the remote-tracking ref still stands.
        self.git(self.remote, "branch", "-D", "feature")
        output = self.run_reader(1)
        self.assertIn("conflict 1 reports:", output)
        self.assertNotIn("propose ", output)
        # Removing that one ref by name leaves the row with no trace.
        self.git(self.repo, "branch", "-dr", "origin/feature")
        output = self.run_reader()
        self.assertNotIn("conflict", output)
        self.assertNotIn("propose ", output)

    def test_done_row_with_unmerged_archive_is_conflicting(self):
        # Break caught: a positively unmerged archive silently agrees with a final plan state.
        self.git(self.repo, "switch", "-c", "feature")
        self.archive()
        self.state("done")
        output = self.run_reader(1)
        self.assertIn("conflict 1 reports:", output)
        self.assertNotIn("propose ", output)

    def test_invalid_whole_sources_block_all_proposals(self):
        # Break caught: state evidence bypasses original plan/readiness checks.
        self.archive()
        self.git(self.repo, "push", "origin", "release")
        original_plan, original_definition = self.plan.read_bytes(), self.definition.read_bytes()
        for path, bad in (
            (self.plan, original_plan.replace(b"handed over 2026-10-02", b"draft")),
            (self.plan, original_plan.replace(b"## Phases", b"## Invalid")),
            (
                self.definition,
                original_definition.replace(b"approved 2026-10-01", b"awaiting approval"),
            ),
            (self.definition, original_definition.replace(b"Reports exist.", b"TODO")),
        ):
            with self.subTest(path=path, bad=bad):
                self.plan.write_bytes(original_plan)
                self.definition.write_bytes(original_definition)
                path.write_bytes(bad)
                self.assertNotIn("propose ", self.run_reader(1))

    def close(self, state="done", status="Status: closed 2026-11-19"):
        text = PLAN.format(fingerprint=FINGERPRINT, state=state)
        self.write(self.plan, text.replace("Status: handed over 2026-10-02", status))

    def test_a_closed_plan_is_reported_closed_and_proposes_nothing(self):
        # Break caught: a closed plan answered with the missing handed-over error, or read as one
        # with task states left to move, or one whose Git evidence is read all the same. The exit
        # code 0 is the one the script's description gives to a closed plan, for which it reads no
        # Git evidence.
        self.archive()
        self.git(self.repo, "push", "origin", "release")
        for status in ("Status: closed 2026-11-19", "Status: closed 2026-11-19 \t"):
            with self.subTest(status=status):
                self.close(status=status)
                output = self.run_reader()
                self.assertRegex(output, r"closed.*2026-11-19")
                self.assertNotIn("fail:", output)
                self.assertNotIn("propose ", output)
                self.assertNotIn("repository:", output)

    def test_a_closed_plan_with_a_task_in_another_state_is_a_finding(self):
        # Break caught: a plan closed over a task still ready for its cycle passes as closed.
        for state in ("ready for cycle", "in cycle", "to refine"):
            with self.subTest(state=state):
                self.close(state=state)
                output = self.run_reader(1)
                self.assertIn("fail: closed — line", output)
                self.assertNotIn("propose ", output)

    def test_a_closed_line_off_its_form_or_doubled_is_no_closed_plan(self):
        # Break caught: a crafted Status line reads as closed to the reader that skips the
        # Git evidence.
        for status in (
            "Status: closed",
            "Status: closed 2026-13-45",
            "Status: closed 2026-11-19 early",
            "Status: Closed 2026-11-19",
            "Status: closed 2026-11-19\nStatus: handed over 2026-10-02",
            "Status: handed over 2026-10-02\nStatus: closed 2026-11-19",
        ):
            with self.subTest(status=status):
                self.close(status=status)
                self.assertIn("fail: ", self.run_reader(1))

    def test_crafted_non_ascii_repository_paths_are_data(self):
        # Break caught: shell expansion or lossy path decoding on repository/worktree names.
        moved = self.root / "product zażółć & $(echo injected)"
        self.repo.rename(moved)
        self.repo = moved
        commit = self.archive()
        self.git(self.repo, "push", "origin", "release")
        output = self.run_reader()
        self.assertIn(str(moved), output)
        self.assertIn(commit, output)
        self.assertIn(" -> done", output)

    def test_ansi_stdout_preserves_non_ascii_paths_and_completion_evidence(self):
        # Break caught: inherited ANSI stdout rejects valid Unicode evidence.
        moved = self.root / "product zażółć & $(echo injected)"
        self.repo.rename(moved)
        self.repo = moved
        commit = self.archive(filename="zażółć.md")
        self.git(self.repo, "push", "origin", "release")
        self.env["PYTHONIOENCODING"] = "cp1252"
        output = self.run_reader()
        self.assertIn("repository: " + str(moved), output)
        self.assertIn("docs/task-cycles/reports/zażółć.md", output)
        self.assertIn("integration: refs/remotes/origin/release " + commit, output)
        self.assertIn("propose 1 reports: ready for cycle -> in cycle", output)
        self.assertIn("propose 1 reports: in cycle -> done", output)

    def test_ansi_stdout_preserves_non_ascii_source_diagnostic(self):
        # Break caught: encoding failure hides the actual unreadable input path.
        self.plan = self.root / "notes/nieistniejący-żółć.md"
        self.env["PYTHONIOENCODING"] = "cp1252"
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                str(Path(__file__).with_name("plan_state.py")),
                str(self.plan),
                str(self.repo),
            ],
            env=self.env,
            capture_output=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 2)
        output = result.stdout.decode("utf-8")
        self.assertIn("error:", output)
        self.assertIn(str(self.plan), output)
        self.assertNotIn("propose ", output)
        self.assertEqual(result.stderr, b"")

    def test_only_git_subprocesses_are_bounded_and_no_shell_is_used(self):
        # Break caught: unbounded Git waits or accidental host/Python/shell subprocesses.
        import plan_state

        real_run = subprocess.run
        calls = []

        def checked_run(args, **kwargs):
            self.assertEqual(args[0], "git")
            self.assertFalse(kwargs.get("shell", False))
            self.assertGreater(kwargs["timeout"], 0)
            self.assertLessEqual(kwargs["timeout"], 60)
            calls.append(args)
            return real_run(args, **kwargs)

        with (
            patch.dict(os.environ, self.env),
            patch.object(plan_state.subprocess, "run", checked_run),
        ):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(plan_state.main([str(self.plan), str(self.repo)]), 0)
        self.assertTrue(calls)

    def test_git_timeout_and_unreadable_plan_are_operational_errors(self):
        # Break caught: an interrupted Git command or absent input appears successful.
        import plan_state

        with patch.object(
            plan_state.subprocess, "run", side_effect=subprocess.TimeoutExpired("git", 30)
        ):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(plan_state.main([str(self.plan), str(self.repo)]), 2)
            self.assertIn("error:", output.getvalue())
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(plan_state.main([str(self.root / "absent.md"), str(self.repo)]), 2)
        self.assertIn("error:", output.getvalue())

    def test_duplicate_record_source_does_not_choose_one_identity(self):
        # Break caught: choosing the first of contradictory provenance fields advances a task.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        self.cycle(record)
        self.write(
            record,
            record.read_text(encoding="utf-8").replace(
                "- Task relation:",
                "- Task source: "
                + str(self.root / "other/task.md")
                + " — approved 2026-10-01\n- Task relation:",
            ),
        )
        output = self.run_reader()
        self.assertNotIn("propose ", output)
        self.assertIn("unchecked 1 reports:", output)

    def test_frozen_membership_cannot_point_to_another_plan(self):
        # Break caught: matching source path hides contradictory frozen plan membership.
        self.cycle(
            self.repo / ".runs/task-cycles/reports/progress.md", relation="other-plan.md — reports"
        )
        output = self.run_reader(1)
        self.assertIn("conflict 1 reports:", output)
        self.assertNotIn("propose ", output)

    def test_explicit_record_plan_disagreement_is_not_hidden_by_frozen_task(self):
        # Break caught: discarding a record's explicit foreign plan while trusting its frozen task.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        self.cycle(record)
        self.write(
            record,
            record.read_text(encoding="utf-8").replace(
                "- Task relation: plan item",
                "- Task relation: plan item — other-plan.md "
                "(handed over 2026-10-02), item 1 reports",
            ),
        )
        output = self.run_reader(1)
        self.assertIn("conflict 1 reports:", output)
        self.assertNotIn("propose ", output)

    def test_quoted_provenance_is_not_a_record_header(self):
        # Break caught: a fenced example in an unrelated file impersonates current provenance.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        self.cycle(record)
        self.write(
            record,
            "# Unrelated notes\n\n```markdown\n" + record.read_text(encoding="utf-8") + "\n```\n",
        )
        output = self.run_reader()
        self.assertNotIn("propose ", output)
        self.assertIn("unchecked 1 reports:", output)

    def test_stable_task_name_survives_plan_renumbering(self):
        # Break caught: treating an old item number as identity rejects the same named source task.
        self.archive()
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.write(
            record,
            record.read_text(encoding="utf-8").replace(
                "- Task relation: plan item",
                "- Task relation: plan item — plan.md (handed over 2026-10-02), item 1 reports",
            ),
        )
        self.git(self.repo, "add", "docs/task-cycles/reports/record.md")
        self.git(self.repo, "commit", "--amend", "--no-edit")
        self.git(self.repo, "push", "origin", "release")
        self.write(
            self.plan,
            self.plan.read_text(encoding="utf-8").replace("| 1 | reports", "| 2 | reports"),
        )
        output = self.run_reader()
        self.assertIn("propose 2 reports: in cycle -> done", output)

    def test_source_approval_annotation_can_be_separated_by_semicolon(self):
        # Break caught: approval prose becomes part of a source filename and falsely conflicts.
        self.archive()
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.write(
            record,
            record.read_text(encoding="utf-8").replace(
                " — approved 2026-10-01", "; ready for cycle, answer approved 2026-10-01"
            ),
        )
        self.git(self.repo, "add", "docs/task-cycles/reports/record.md")
        self.git(self.repo, "commit", "--amend", "--no-edit")
        self.git(self.repo, "push", "origin", "release")
        output = self.run_reader()
        self.assertIn("propose 1 reports: in cycle -> done", output)

    def test_record_source_commit_can_replace_approval_date(self):
        # Break caught: the template's source-commit alternative is mistaken for a foreign filename.
        self.archive()
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.write(
            record,
            record.read_text(encoding="utf-8").replace(
                " — approved 2026-10-01", " — source commit 0123456789abcdef"
            ),
        )
        self.git(self.repo, "add", "docs/task-cycles/reports/record.md")
        self.git(self.repo, "commit", "--amend", "--no-edit")
        self.git(self.repo, "push", "origin", "release")
        self.assertIn("propose 1 reports: in cycle -> done", self.run_reader())

    def test_source_path_delimiters_inside_a_directory_remain_literal(self):
        # Break caught: splitting metadata separators inside a valid source directory loses identity.
        moved = self.root / "notes; literal — folder"
        self.plan.parent.rename(moved)
        self.plan = moved / "plan.md"
        self.definition = moved / "definition.md"
        self.task = moved / "task.md"
        self.archive()
        self.git(self.repo, "push", "origin", "release")
        output = self.run_reader()
        self.assertIn("propose 1 reports: in cycle -> done", output)

    def test_same_source_without_recorded_plan_membership_is_unchecked(self):
        # Break caught: missing historical plan membership is falsely called a foreign task.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        for relation in (
            "source only — definition.md",
            "independent",
            "legacy relation",
            "plan items 1 and 2 of plan.md",
        ):
            with self.subTest(relation=relation):
                self.cycle(record)
                self.write(
                    record,
                    record.read_text(encoding="utf-8").replace(
                        "- Task relation: plan item", "- Task relation: " + relation
                    ),
                )
                output = self.run_reader()
                self.assertIn("unchecked 1 reports:", output)
                self.assertNotIn("conflict 1 reports:", output)
                self.assertNotIn("propose ", output)

    def test_annotated_provenance_forms_written_by_cycles_are_read(self):
        # Break caught: an annotation after the source path, a loose plan-item relation or a note
        # after the frozen file falsely conflicts with or hides the task's own cycle.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        posix, native = self.task.as_posix(), str(self.task)
        sources = (
            posix + "; accepted 2026-10-24; frozen in [accepted.md](accepted.md).",
            "`" + native + "`, `Status: ready for cycle`, accepted 2026-10-24 (settlements "
            '"Candidates: 19 shown, 15 accepted"); frozen copy `accepted.md` beside this record',
            "`" + native + "`, `Status: ready for cycle`, accepted by the human 2026-10-24 "
            "(„akceptuję”, plan change log); sha256 `d073a6b5…` at freezing",
            native + " — Status: ready for cycle, approval 2026-10-13 (file untracked)",
            "`" + native + "` accepted 2026-10-24",
        )
        relations = (
            "plan item 1, reports, plan.md, handed over 2026-10-24; definition approved",
            "plan item reports in plan.md",
            "plan item — `plan.md` (handed over 2026-10-24), task 1 `reports`; definition "
            "`definition.md`, `Status: approved 2026-10-01`",
        )
        frozen = (
            "`accepted.md` (copy of the source document, accepted 2026-10-24)",
            "accepted.md (source task.md, identical at resume)",
            "[accepted.md](accepted.md)",
        )
        for source, relation, cell in zip(sources, relations * 2, frozen * 2):
            with self.subTest(source=source, relation=relation, cell=cell):
                self.cycle(record)
                text = record.read_text(encoding="utf-8")
                text = re.sub(
                    r"(?m)^- Task source: .*$", lambda _: "- Task source: " + source, text
                )
                text = text.replace("- Task relation: plan item", "- Task relation: " + relation)
                text = text.replace("[accepted](accepted.md)", cell)
                self.write(record, text)
                output = self.run_reader()
                self.assertIn("propose 1 reports: ready for cycle -> in cycle\n", output)
                self.assertNotIn("conflict", output)

    def test_task_document_beside_the_plan_folder_names_the_plan_by_file_name(self):
        # Break caught: a bare plan name in a task kept in a subfolder resolves beside the task
        # and falsely conflicts with the plan the task belongs to.
        moved = self.task.parent / "tasks" / "task.md"
        self.write(moved, self.task.read_text(encoding="utf-8"))
        self.task = moved
        self.write(
            self.plan,
            self.plan.read_text(encoding="utf-8").replace(
                "[task](task.md)", "[task](tasks/task.md)"
            ),
        )
        self.cycle(self.repo / ".runs/task-cycles/reports/progress.md")
        output = self.run_reader()
        self.assertIn("propose 1 reports: ready for cycle -> in cycle\n", output)
        self.assertNotIn("conflict", output)

    def frozen_link(self, commit, path):
        self.write(
            self.plan,
            self.plan.read_text(encoding="utf-8").replace(
                "[task](task.md)",
                "[task.md](https://example.invalid/org/app/blob/" + commit + "/" + path + ")",
            ),
        )

    def test_document_linking_the_frozen_copy_anchors_the_done_task(self):
        # Break caught: a done task whose source document was removed and whose Document links its
        # frozen copy stays unestablished in every later session.
        commit = self.archive()
        self.git(self.repo, "push", "origin", "release")
        self.state("done")
        self.frozen_link(commit, "docs/task-cycles/reports/accepted.md")
        self.task = self.task.rename(self.task.with_name("outside-the-plan.md"))
        output = self.run_reader()
        self.assertIn("cycle record docs/task-cycles/reports/record.md commit " + commit, output)
        self.assertNotIn("unchecked 1 reports:", output)
        self.assertNotIn("conflict", output)

    def test_document_linking_another_copy_conflicts_and_a_missing_copy_is_unchecked(self):
        # Break caught: a link to a different document passes as the task's frozen copy, or a copy
        # absent from the product is treated as either agreement or contradiction.
        commit = self.archive()
        self.git(self.repo, "push", "origin", "release")
        self.state("done")
        self.frozen_link(commit, "README.md")
        output = self.run_reader(1)
        self.assertIn("frozen task differs from the frozen copy the Document links", output)
        self.state("done")
        self.frozen_link("0" * 40, "docs/task-cycles/reports/accepted.md")
        output = self.run_reader()
        self.assertIn(
            "frozen copy the Document links is absent from the product repository", output
        )
        self.assertNotIn("conflict", output)
        self.state("done")
        self.frozen_link(commit, "docs/task-cycles/reports/accepted%00.md")
        output = self.run_reader()
        self.assertIn("unchecked 1 reports:", output)
        self.assertNotIn("error:", output)

    def test_frozen_copy_link_keeps_a_relative_plan_reference_of_a_task_in_a_subfolder(self):
        # Break caught: once the source document is gone, a plan reference relative to its
        # folder resolves from the plan's folder and falsely conflicts in every later session.
        moved = self.task.parent / "tasks" / "task.md"
        self.write(
            moved,
            self.task.read_text(encoding="utf-8").replace(
                "plan.md — reports", "../plan.md — reports"
            ),
        )
        self.task = moved
        self.cycle(self.repo / "docs/task-cycles/reports/record.md")
        self.git(self.repo, "add", "docs/task-cycles/reports")
        self.git(self.repo, "commit", "-m", "Archive cycle")
        commit = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "push", "origin", "release")
        self.state("done")
        self.frozen_link(commit, "docs/task-cycles/reports/accepted.md")
        output = self.run_reader()
        self.assertNotIn("unchecked 1 reports:", output)
        self.assertNotIn("conflict", output)

    def test_frozen_copy_link_ignores_line_endings(self):
        # Break caught: a copy committed with CRLF endings contradicts the same frozen task read
        # from a working cycle.
        frozen = self.task.read_text(encoding="utf-8")
        self.write(self.repo / "copies/accepted.md", frozen.replace("\n", "\r\n"))
        self.git(self.repo, "add", "copies/accepted.md")
        self.git(self.repo, "commit", "-m", "Copy with CRLF")
        self.frozen_link(self.git(self.repo, "rev-parse", "HEAD"), "copies/accepted.md")
        self.cycle(self.repo / ".runs/task-cycles/reports/progress.md")
        output = self.run_reader()
        self.assertIn("propose 1 reports: ready for cycle -> in cycle\n", output)
        self.assertNotIn("conflict", output)

    def test_annotated_foreign_source_still_conflicts(self):
        # Break caught: tolerating annotations lets another task's source pass as this task's.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        for source in (
            (self.root / "other/task.md").as_posix() + "; accepted 2026-10-24",
            "`" + str(self.task.with_name("task-old.md")) + "`, accepted 2026-10-24",
            str(self.task) + "x — approved 2026-10-01",
        ):
            with self.subTest(source=source):
                self.cycle(record)
                self.write(
                    record,
                    re.sub(
                        r"(?m)^- Task source: .*$",
                        lambda _: "- Task source: " + source,
                        record.read_text(encoding="utf-8"),
                    ),
                )
                output = self.run_reader(1)
                self.assertIn("conflict 1 reports:", output)
                self.assertNotIn("propose ", output)

    def test_source_without_a_leading_absolute_path_is_tied_by_plan_and_task_names(self):
        # Break caught: a record whose `Task source:` gives no absolute path is left unchecked or
        # called foreign although its relation lines name this plan and this task.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        for source in (
            "private task document; accepted 2026-10-24",
            "<notes>/task.md, accepted 2026-10-24",
        ):
            with self.subTest(source=source):
                self.cycle(record, source=source)
                output = self.run_reader()
                self.assertIn("propose 1 reports: ready for cycle -> in cycle\n", output)
                self.assertNotIn("conflict", output)

    def archive_cleaned(
        self, source="the task document in the author's backlog", relation_line=None
    ):
        """Commit a record whose `Task source:` the cycle's cleaning replaced by a description."""
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.cycle(record, source=source)
        if relation_line is not None:
            self.write(
                record,
                re.sub(
                    r"(?m)^- Task relation: .*$",
                    lambda _: relation_line,
                    record.read_text(encoding="utf-8"),
                ),
            )
        self.git(self.repo, "add", "docs/task-cycles/reports")
        self.git(self.repo, "commit", "-m", "Archive cycle")
        return self.git(self.repo, "rev-parse", "HEAD")

    def set_line(self, record, label, value):
        self.write(
            record,
            re.sub(
                r"(?m)^- %s: .*$" % label,
                lambda _: "- %s: %s" % (label, value),
                record.read_text(encoding="utf-8"),
            ),
        )

    def commit_cycles(self):
        self.git(self.repo, "add", "-A", "docs/task-cycles/reports")
        self.git(self.repo, "commit", "-m", "Archive cycle")
        self.git(self.repo, "push", "origin", "release")
        return self.git(self.repo, "rev-parse", "HEAD")

    def test_cleaned_copy_is_tied_to_the_plan_task_by_names(self):
        # Break caught: a delivered task whose record was cleaned stays unconfirmed while the
        # plan's Document names the task document, or one of the two relation forms is not read.
        # decision: WAY-153 "A record that gives no absolute path of its source"
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.state("done")
        for relation, membership in (
            ("plan item", "plan.md — reports"),
            ("plan item: plan.md — reports", "../plan.md — reports"),
            ("plan item — plan.md (handed over 2026-10-02), item 1 reports", "plan.md — reports"),
            ("plan item 1, reports, other-plan.md", "plan.md — reports"),
        ):
            with self.subTest(relation=relation):
                self.cycle(record, source="the task document", relation=membership)
                self.set_line(record, "Task relation", relation)
                commit = self.commit_cycles()
                output = self.run_reader()
                self.assertIn(
                    "cycle record docs/task-cycles/reports/record.md commit " + commit, output
                )
                self.assertNotIn("conflict", output)

    def test_cleaned_copy_without_its_frozen_task_is_unchecked(self):
        # Break caught: a record is tied by its own relation line alone, with no frozen task to
        # confirm the plan and the task.
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.cycle(record, source="the task document")
        self.set_line(record, "Task relation", "plan item: plan.md — reports")
        record.with_name("accepted.md").unlink()
        self.commit_cycles()
        output = self.run_reader()
        self.assertIn("frozen task artifact absent from this cycle snapshot", output)
        self.assertNotIn(" -> done", output)

    def test_frozen_task_given_from_the_repository_root_is_found_in_its_cycle(self):
        # Break caught: a frozen-task cell that starts at the repository root is not found, or
        # reaches a file outside the record's own directory.
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.write(self.repo / "docs/task-cycles/other/accepted.md", self.task.read_text("utf-8"))
        self.git(self.repo, "add", "docs/task-cycles/other")
        self.state("in cycle")
        for cell, found in (
            (".runs/task-cycles/reports/accepted.md", True),
            ("`docs/task-cycles/reports/accepted.md` (frozen at the start)", True),
            ("docs/task-cycles/other/accepted.md", False),
            (".runs/task-cycles/reports/../other/accepted.md", False),
        ):
            with self.subTest(cell=cell):
                self.cycle(record)
                self.write(
                    record,
                    record.read_text("utf-8").replace("[accepted](accepted.md)", cell),
                )
                self.commit_cycles()
                output = self.run_reader()
                if found:
                    self.assertIn("propose 1 reports: in cycle -> done", output)
                else:
                    self.assertIn("frozen task artifact absent from this cycle snapshot", output)

    def test_frozen_task_given_from_the_repository_root_is_found_in_a_working_cycle(self):
        # Break caught: the form from the repository root is read in an archive commit alone.
        record = self.repo / ".runs/task-cycles/reports/progress.md"
        self.cycle(record)
        self.write(
            record,
            record.read_text("utf-8").replace(
                "[accepted](accepted.md)", "`.runs/task-cycles/reports/accepted.md`"
            ),
        )
        self.assertIn("propose 1 reports: ready for cycle -> in cycle\n", self.run_reader())

    def test_record_of_another_plan_is_no_trace_and_no_conflict(self):
        # Break caught: a record of the same-named task of another plan is reported as this
        # task's evidence or contradiction. Without it the report is the same as with no record.
        self.state("done")
        without = self.run_reader()
        record = self.repo / "docs/task-cycles/reports/record.md"
        other_source = str(self.root / "other/task.md")
        for source, relation in (
            ("the task document", "plan item"),
            ("the task document", "plan item: other-plan.md — reports"),
            (other_source, "plan item — other-plan.md (handed over 2026-10-02), item 3 reports"),
            (other_source, "plan item"),
        ):
            with self.subTest(source=source, relation=relation):
                self.cycle(record, source=source, relation="other-plan.md — reports")
                self.set_line(record, "Task relation", relation)
                self.commit_cycles()
                output = self.run_reader()
                self.assertEqual(
                    output.splitlines()[2:],
                    without.splitlines()[2:],
                    "the lines after `repository:` and `integration:`",
                )

    def test_linked_copy_passes_over_the_record_of_another_plan(self):
        # Break caught: the comparison with the linked frozen copy calls another plan's record a
        # conflict, so the two same-named tasks cannot both be confirmed.
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.cycle(record, source="the task document")
        own = self.commit_cycles()
        frozen = self.task.read_text("utf-8")
        self.cycle(record, source="the task document", relation="other-plan.md — reports")
        self.write(
            record.with_name("accepted.md"),
            "# Other\n" + frozen.replace("plan.md", "other-plan.md"),
        )
        self.commit_cycles()
        self.state("done")
        self.frozen_link(own, "docs/task-cycles/reports/accepted.md")
        output = self.run_reader()
        self.assertIn("cycle record docs/task-cycles/reports/record.md commit " + own, output)
        self.assertNotIn("conflict", output)
        self.assertNotIn("unchecked 1 reports:", output)

    def test_cleaned_record_and_copy_that_contradict_each_other_conflict(self):
        # Break caught: a record and its frozen task naming different plans are passed over as
        # another plan's record, or one of them is believed.
        record = self.repo / "docs/task-cycles/reports/record.md"
        for relation, membership in (
            ("plan item: other-plan.md — reports", "plan.md — reports"),
            ("plan item: plan.md — reports", "other-plan.md — reports"),
            ("plan item: third-plan.md — reports", "other-plan.md — reports"),
            ("plan item", "plan.md — other-task"),
        ):
            with self.subTest(relation=relation, membership=membership):
                self.cycle(record, source="the task document", relation=membership)
                self.set_line(record, "Task relation", relation)
                self.commit_cycles()
                output = self.run_reader(1)
                self.assertIn("conflict 1 reports:", output)
                self.assertNotIn("propose ", output)

    def test_cleaned_copy_whose_plan_cannot_be_told_is_unchecked(self):
        # Break caught: the reader guesses the plan where the frozen task only describes it.
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.cycle(record, source="the task document", relation="the plan in the backlog — reports")
        self.commit_cycles()
        output = self.run_reader()
        self.assertIn("unchecked 1 reports:", output)
        self.assertIn("plan cannot be established", output)
        self.assertNotIn(" -> done", output)
        self.assertNotIn("conflict", output)

    def test_relation_that_only_describes_the_plan_is_unchecked_not_a_conflict(self):
        # Break caught: a Task relation whose plan is no plan file is compared as if it named
        # another plan, and the conflict stops every proposal for the task.
        # decision: WAY-153 "Where more than one record of a snapshot matches a task"
        record = self.repo / "docs/task-cycles/reports/record.md"
        for relation, membership in (
            ("plan item: the plan in the backlog — reports", "plan.md — reports"),
            ("plan item: the plan in the backlog — reports", "other-plan.md — reports"),
            ("plan item: plan.md (handed over 2026-10-02) — reports", "plan.md — reports"),
            (
                "plan item — the plan in the backlog (handed over 2026-10-02), item 1 reports",
                "plan.md — reports",
            ),
        ):
            with self.subTest(relation=relation, membership=membership):
                self.cycle(record, source="the task document", relation=membership)
                self.set_line(record, "Task relation", relation)
                self.commit_cycles()
                output = self.run_reader()
                self.assertIn("plan cannot be established from the Task relation", output)
                self.assertNotIn("conflict", output)
                self.assertNotIn(" -> done", output)

    def test_described_plan_leaves_the_proof_of_an_anchored_record_standing(self):
        # Break caught: a record anchored by its absolute source turns into a conflict because the
        # `plan item:` form of its relation describes the plan; the source and the copy tell it.
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.cycle(record)
        self.set_line(record, "Task relation", "plan item: the plan in the backlog — reports")
        self.commit_cycles()
        self.state("in cycle")
        output = self.run_reader()
        self.assertIn("propose 1 reports: in cycle -> done", output)
        self.assertNotIn("conflict", output)

    def test_two_records_in_one_snapshot_are_unchecked_and_one_in_another_still_confirms(self):
        # Break caught: one of two matching records is chosen, or the doubt about one commit
        # takes away the proof another commit gives; successive versions of one record stay one.
        # decision: WAY-153 "Where more than one record of a snapshot matches a task"
        directory = self.repo / "docs/task-cycles/reports"
        self.cycle(directory / "record.md", source="the task document")
        single = self.commit_cycles()
        self.cycle(directory / "record.md", "Second version\n", source="the task document")
        second_version = self.commit_cycles()
        self.cycle(directory / "second.md", source="the task document")
        double = self.commit_cycles()
        self.state("in cycle")
        output = self.run_reader()
        self.assertIn(
            "unchecked 1 reports: commit " + double + ": more than one record of the task", output
        )
        self.assertNotIn("reports/second.md commit", output)
        for commit in (single, second_version):
            self.assertIn(
                "cycle record docs/task-cycles/reports/record.md commit " + commit, output
            )
        self.assertIn("propose 1 reports: in cycle -> done", output)

    def test_cleaned_copy_anchors_a_done_task_once_the_document_links_the_frozen_copy(self):
        # Break caught: the cleaned copy stays unusable after the human links it, so a task whose
        # record was cleaned is never read as done.
        commit = self.archive_cleaned()
        self.git(self.repo, "push", "origin", "release")
        self.state("done")
        self.frozen_link(commit, "docs/task-cycles/reports/accepted.md")
        self.task = self.task.rename(self.task.with_name("outside-the-plan.md"))
        output = self.run_reader()
        self.assertIn("cycle record docs/task-cycles/reports/record.md commit " + commit, output)
        self.assertNotIn("unchecked 1 reports:", output)
        self.assertNotIn("conflict", output)

    def test_task_relation_naming_the_plan_by_a_description_conflicts_when_the_copy_is_linked(self):
        # Break caught: a cleaned `Task relation:` line is read as a task of another plan, or
        # passes unseen; the reader reports a conflict, which the request shows the human.
        commit = self.archive_cleaned(
            relation_line="- Task relation: plan item — the plan in the author's backlog (fingerprint "
            "abcd1234), item 1 reports"
        )
        self.git(self.repo, "push", "origin", "release")
        self.state("done")
        self.frozen_link(commit, "docs/task-cycles/reports/accepted.md")
        self.task = self.task.rename(self.task.with_name("outside-the-plan.md"))
        output = self.run_reader(1)
        self.assertIn("conflict 1 reports:", output)
        self.assertIn("human reconciliation required", output)
        self.assertNotIn("propose ", output)

    def test_later_owned_snapshot_cannot_borrow_foreign_integration_or_pointer(self):
        # Break caught: ownership at a local tip validates a foreign integrated snapshot.
        self.archive(content="Request: https://example.invalid/org/app/pull/99\n")
        record = self.repo / "docs/task-cycles/reports/record.md"
        self.cycle(
            record,
            "Request: https://example.invalid/org/app/pull/99\n",
            source=self.root / "foreign/task.md",
            relation="plan.md — reports",
        )
        self.git(self.repo, "add", "docs/task-cycles/reports")
        self.git(self.repo, "commit", "--amend", "--no-edit")
        self.git(self.repo, "push", "origin", "release")
        self.git(self.repo, "switch", "-c", "feature")
        self.archive(content="Request: https://example.invalid/org/app/pull/47\n")
        output = self.run_reader(1)
        self.assertNotIn(" -> done", output)
        self.assertNotIn(
            "PR pointer from", "\n".join(line for line in output.splitlines() if "/pull/99" in line)
        )
        self.assertIn("/pull/47", output)


if __name__ == "__main__":
    unittest.main()
