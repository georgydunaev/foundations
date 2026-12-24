"""The clones beside this repository: the prover and the site.

[WHY] In a worktree (.claude/worktrees/NAME) the parent folder is not the workspace; the main
checkout, named by git's common directory, has the other clones beside it (#8518).
"""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def sibling(name):
    """The path of the clone `name` beside this repository."""
    common = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            capture_output=True, text=True).stdout.strip()
    return (Path(common).parent if common else ROOT).parent / name
