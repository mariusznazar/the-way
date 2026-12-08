# Probes of the review of the whole change of ai-review-08-12-fixes, run in Git Bash.
# Run from a directory of working copies under .runs/ of the task's worktree; remove probe/ afterwards.

# 1. A product that pins a repository as the submodule .the-way, with the phrase wrapped over two
#    lines in the product, on one line in a subdirectory, and wrapped in the pinned copy.
mkdir -p probe/lib && cd probe/lib && git init -q
printf 'above the\ncarrying capacity\n' > planted.md
git add planted.md && git -c user.email=r@x -c user.name=r commit -qm lib
cd .. && mkdir product && cd product && git init -q
printf 'Load above the\ncarrying capacity here.\n' > note.md
mkdir docs && printf 'docs above the carrying line\n' > docs/d.md
git add note.md docs
git -c protocol.file.allow=always submodule add -q ../lib .the-way
git -c user.email=r@x -c user.name=r commit -qm p
git ls-files --stage | grep 160000                      # .the-way, mode 160000
git ls-files -z -- ':!.the-way' | xargs -0 rg -U -n 'above\s+the\s+carrying'
#   -> note.md:1-2 and docs/d.md:1, nothing of .the-way, exit 0 (acceptance criterion met)
git ls-files -z | xargs -0 rg -U -n 'above\s+the\s+carrying'
#   -> also .the-way\planted.md:1-2 (control)
cd docs && git ls-files -z -- ':!.the-way' | xargs -0 rg -U -n 'above\s+the\s+carrying'
#   -> only 1:docs above the carrying line, exit 0; note.md at the root is not searched (Minor 1)
cd ../../..

# 2. Exit code of the pipe, in the-way at the head f4eb26b1, from the worktree's root.
git ls-files -z -- ':!.the-way' | xargs -0 rg -U -l 'above\s+the\s+carrying'; echo $?
#   -> exit 123 for no match (rg alone gives 1)
git ls-files -z -- ':!.the-way' | xargs -0 rg -U -l 'leaves\s+out\s+a\s+pinned\s+the-way'; echo $?
#   -> two files, exit 0 (one batch)
git ls-files -z -- ':!.the-way' | xargs -0 -n 50 rg -U -l 'leaves\s+out\s+a\s+pinned\s+the-way'; echo $?
#   -> the same two files, exit 123: once xargs splits the list, a phrase that is present ends
#      in 123 (Minor 2). xargs --show-limits in this Git Bash: 19058 bytes of command usable.

# 3. In Windows PowerShell 5.1 on the same machine:
#    Get-Command xargs  -> not found;  Get-Command rg -> WinGet\Links\rg.exe (Minor 3)
