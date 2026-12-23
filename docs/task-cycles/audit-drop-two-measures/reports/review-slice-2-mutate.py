"""Three breaks of behaviour that stays after the slice, applied to the worktree given."""
import pathlib
import sys

root = pathlib.Path(sys.argv[1])


def swap(path, old, new):
    file = root / path
    data = file.read_bytes().decode("utf-8")
    end = "\r\n" if "\r\n" in data else "\n"
    old, new = old.replace("\n", end), new.replace("\n", end)
    assert data.count(old) == 1, (path, old, data.count(old))
    file.write_bytes(data.replace(old, new).encode("utf-8"))


version = "process-audit/version_analysis.py"
# M1: the first copy of the record judges the change of a tool, not the last one.
swap(version, "last = cycle.later[-1] if cycle.later else cycle.record", "last = cycle.record")
# M2: a cycle whose version does not resolve is put in doubt.
swap(
    version,
    "            if version is None:\n                continue\n",
    "            if version is None:\n"
    "                for file, _ in TOOL_GROUPS:\n"
    '                    withdraw_values(cycle, file, "the cycle changed the tool that wrote them")\n'
    "                continue\n",
)
# M3: a git failure on the measures file is no longer caught at that file.
swap(
    "process-audit/record_reading.py",
    "    except (GitError, ValueError, UnicodeError) as error:\n"
    '        return None, f"git could not read the copy: {display(error)}"\n\n\ndef measure_fits',
    "    except ZeroDivisionError as error:\n"
    '        return None, f"git could not read the copy: {display(error)}"\n\n\ndef measure_fits',
)
