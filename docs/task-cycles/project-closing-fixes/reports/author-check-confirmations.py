import json, re, subprocess
def run(*a):
    return subprocess.run(a, capture_output=True, check=True).stdout.decode("utf-8", "replace")
git = lambda *a: run("git", "-C", "loop2", *a)
rows = []
PRS = json.loads(run("gh", "pr", "list", "--repo", "mariusznazar/loop2", "--state", "merged", "--limit", "1000", "--json", "number,headRefName,mergeCommit,title"))
def inside_pr(commit, merge):
    anc = lambda a, b: subprocess.run(["git", "-C", "loop2", "merge-base", "--is-ancestor", a, b]).returncode == 0
    return anc(commit, merge) and not anc(commit, merge + "^1")
for n in (2, 3, 4):
    out = open("out_%d.txt" % n, encoding="utf-8").read()
    for task in re.findall(r"^task (\d+ [a-z0-9-]+): done$", out, re.M):
        slug = task.split()[1]
        found = re.findall(r"^evidence %s: cycle record (.+?) commit ([0-9a-f]{40}) reachable" % task, out, re.M)
        records = sorted({r for r, _ in found})
        relations, prs = set(), set()
        for record, commit in found:
            files = git("ls-tree", "-r", "--name-only", commit, "--", "docs/task-cycles/%s/" % slug).split()
            text = git("show", commit + ":" + record)
            head = text.split("\n## ")[0]
            relations.add("R " + " | ".join(re.findall(r"Task relation: (.+)", head))[:110])
            cell = re.search(r"^\|\s*[Ff]rozen task\s*\|([^|]*)\|", text, re.M)[1]
            names = [f for f in files if f.rsplit("/", 1)[1] in cell]
            for f in names:
                relations.add("F " + " | ".join(re.findall(r"Project relation: (.+)", git("show", commit + ":" + f).split("\n## ")[0])))
        hits = []
        for pr in PRS:
            if pr["headRefName"] == "task/" + slug:
                merge = pr["mergeCommit"]["oid"]
                inside = [c for _, c in found if inside_pr(c, merge)]
                if inside:
                    hits.append("#%d holds %d/%d of the record commits (%s)" % (pr["number"], len(inside), len(found), pr["title"]))
        others = [c[:8] for _, c in found if not any(inside_pr(c, p["mergeCommit"]["oid"]) for p in PRS if p["headRefName"] == "task/" + slug)]
        if others:
            hits.append("commits outside: " + ",".join(others))
        rows.append("plan %d | %s | %s | %d commits | %s | MERGED %s" % (n, task, ",".join(records), len(found), " ; ".join(sorted(relations)), " ; ".join(hits)))
open("confirmations.txt", "w", encoding="utf-8").write("\n".join(rows) + "\n")
print(len(rows))
