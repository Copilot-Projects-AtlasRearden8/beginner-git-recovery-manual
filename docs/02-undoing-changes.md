# 2. Undoing changes without panic

There is no single “undo” button in Git because different changes live in different places. This chapter helps you identify the right layer.

## A quick decision guide

| What happened? | Usually safest starting point |
| --- | --- |
| You edited a file and want to keep those edits, but not include them yet | Do nothing; the edits are still in your working tree |
| You staged a file by mistake | `git restore --staged -- path/to/file` |
| You want to throw away edits to one tracked file | Inspect it, then `git restore -- path/to/file` |
| You made a local commit and want a new commit that reverses it | `git revert <commit>` |
| You made a local commit that has not been shared and want to adjust it | Review `git log` first; consider `git reset` or `git commit --amend` only if you understand the consequences |
| You pushed a commit and need to reverse it safely | `git revert <commit>`, then push the new commit |
| You cannot find a commit you recently had | Inspect `git reflog` before changing anything |

`<commit>` is a placeholder, not text to type literally. A short commit ID can be copied from `git log --oneline`.

## Unstage, without discarding the edits

Staging means selecting changes for the next commit. If you staged the wrong file, remove it from staging while keeping the file edits:

```sh
git restore --staged -- path/to/file
git status
```

To unstage everything while keeping all file edits:

```sh
git restore --staged .
```

The dot means “from this directory downward.” Check your location and status first; use a specific path if you only mean one file.

## Discard edits to a tracked file

This is destructive to the edits in that file. Inspect them before discarding:

```sh
git diff -- path/to/file
```

If you are certain the changes are unwanted:

```sh
git restore -- path/to/file
```

This restores the file from the index (normally the last commit). If the file was staged, the index may contain the staged version. To discard both staged and unstaged changes to a file, be sure you have copied anything worth keeping, then use:

```sh
git restore --source=HEAD --staged --worktree -- path/to/file
```

`HEAD` means the commit currently checked out. This command replaces both the staged and working copies for that path. It is not a preview.

## Untracked files are different

An untracked file has not been added to Git. `git restore` does not remove it. First check what is untracked:

```sh
git status --short
```

Open the file or move it somewhere safe if it might matter. To remove an individual untracked file, use your file manager or a targeted file-removal command only after verifying its exact path. `git clean -n` previews which untracked items Git would remove; it does not delete them.

## Undo a commit with a new commit: `revert`

`git revert` creates a new commit whose changes reverse an earlier commit. The original remains in history, making this the normal choice for a commit that has already been pushed or shared:

```sh
git log --oneline
git revert <commit>
git status
```

Git may open an editor for the new commit message. If the revert conflicts, resolve the files, inspect the result, then follow Git’s instructions. To stop a revert that is in progress, use `git revert --abort`.

Reverting a merge commit needs a mainline parent selection. Do not guess at `-m`; inspect the merge history and get help if unsure.

## Amend a commit: only when it is yours and private

If your latest commit is local and has not been pushed, `git commit --amend` can update its message or include additional staged changes. It replaces that commit with a new one:

```sh
git status
git diff --staged
git commit --amend
```

It does not automatically include unstaged edits. Stage only what belongs in the commit. Avoid amending commits already pushed or shared; use a follow-up commit instead unless you have coordinated a history rewrite.

## Reset: move a branch, with care

`git reset` moves the current branch to another commit. The modes differ:

- `--soft` moves the branch but leaves changes staged.
- `--mixed` (the default) moves the branch and leaves changes in files, unstaged.
- `--hard` also replaces tracked files and the index; uncommitted tracked edits can be lost.

For example, `git reset --soft HEAD~1` removes the latest commit from the branch while leaving its changes staged. This is a local-history tool, not the normal way to undo a pushed commit. Always inspect `git status` and `git log` first, and make a safety branch if you are unsure.

## Find a commit with the reflog

The reflog is a local record of recent movements of `HEAD` and branch tips:

```sh
git reflog
```

If a commit seems to have disappeared after a reset or branch change, its ID may still appear there. Inspect before acting:

```sh
git show <commit>
```

If it is the state you want, preserve it with a branch:

```sh
git branch recovered-work <commit>
```

Reflogs are local and expire over time; they are not a backup or a guarantee. A branch made from the commit gives it a durable name.

## Why “revert” is often safer than “undo”

A commit that other people can see is part of shared history. Rewriting that history can leave collaborators with confusing versions. `git revert` adds a clear counter-change without erasing the original record. For shared work, transparency is usually worth one extra commit.
