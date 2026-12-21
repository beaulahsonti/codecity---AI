#!/usr/bin/env python3
"""Export actual local Git history, without source content."""
import json, subprocess, sys
from pathlib import Path

repo = str(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve())
def git(*args):
    return subprocess.check_output(["git", "-C", repo, *args])
hashes = git("log", "-n", "100", "--format=%H").decode().splitlines()
commits = []
for sha in hashes:
    date, subject = git("show", "-s", "--format=%aI%x00%s", sha).decode("utf-8", "replace").strip().split("\0", 1)
    paths = git("diff-tree", "--root", "-m", "--no-commit-id", "--name-only", "-r", "-z", sha).decode("utf-8", "replace").split("\0")
    commits.append({"hash": sha, "date": date, "subject": subject, "files": sorted(set(filter(None, paths)))})
print(json.dumps({"commits": commits}, indent=2))
