# 6. A small Git glossary

**Branch** — A movable name pointing to a commit. Branches let you work on separate lines of development.

**Commit** — A saved snapshot and message, identified by a commit ID. A commit records tracked content, not every file on your computer.

**Conflict** — A situation where Git cannot automatically combine changes. A person must decide what the final content should be.

**Diff** — A view of what changed between two versions.

**HEAD** — Git’s name for the commit or branch position currently checked out.

**Index / staging area** — The selection of changes that the next commit will include. `git add` updates this area.

**Local** — On your computer, in contrast to a remote host.

**Merge** — Combine histories from different branches, usually preserving both lines of work.

**Pull request (PR)** — A proposal, on a hosting service, to merge changes from one branch into another. The feature may be called a “merge request” on some services.

**Remote** — A named reference to another copy of a repository, commonly hosted online. `origin` is a common name, not a requirement.

**Rebase** — Reapply commits onto another base, creating new commit IDs. Useful in some workflows, but it rewrites history.

**Reflog** — A local record of recent changes to branch tips and `HEAD`. Helpful for finding recent commits that are no longer on a visible branch.

**Repository (repo)** — A project directory and its Git history.

**Reset** — Move the current branch to a different commit, with options that affect what happens to staged and working files.

**Revert** — Add a new commit that reverses an earlier commit’s changes.

**Staged** — Selected in the index for the next commit.

**Tracked** — A file Git already knows about because it is committed or staged. Untracked files are not yet part of Git’s saved history.

**Working tree** — The files and folders currently checked out on disk.
