# 1. Start with safety, not a command

Git keeps snapshots of your project, but not every change is safely saved in a snapshot. The safest fix depends on two questions:

1. **Where is the change?** Only in a file, staged for a commit, committed locally, or already pushed?
2. **Who can see it?** Only you, or other people through a shared branch?

When uncertain, pause. A minute spent identifying the state is cheaper than trying to recover work after an irreversible command.

## The first three checks

Run these from inside your repository:

```sh
git status
git log --oneline --decorate -5
git branch --show-current
```

`git status` tells you which files are modified, staged, or untracked, and whether your branch is ahead of or behind its upstream. `git log` shows recent saved snapshots (commits). The branch command names the branch you are on.

For a closer look at edits that are not staged:

```sh
git diff
```

For edits already staged for the next commit:

```sh
git diff --staged
```

Read the output before deciding what to do. Git commands generally run from your current directory, and a path such as `notes.txt` refers to a file relative to that directory.

## Make a safety point

Before attempting a confusing recovery, preserve the current state:

```sh
git branch safety-before-recovery
```

This names the current commit so you can return to it later. It does **not** save uncommitted file edits. To preserve those too, copy the important files outside the repository or make a temporary commit on a clearly named branch after reviewing what it contains.

Do not make a safety branch with a name already in use. Check first:

```sh
git branch --list
```

## The safest-action ladder

Prefer the least disruptive remedy that solves the actual problem:

1. Edit a file normally if the desired result is straightforward.
2. Unstage changes if they were added to the index by mistake.
3. Restore a file only if you are certain you want to discard its edits.
4. Add a new commit to reverse a published change.
5. Rewrite local history only when you understand which commits move and no one else depends on them.

## Commands that deserve a pause

- `git reset --hard` discards tracked working-tree and index changes. It can destroy work that has no commit.
- `git clean` deletes untracked files. Preview first with `git clean -n`; never use a force option casually.
- `git push --force` replaces remote branch history. It can overwrite other people’s work. Prefer `--force-with-lease` only when rewriting a branch you own, and coordinate before doing so.
- `git rebase` changes commit identities. It is usually fine for your private, unpushed branch, but can disrupt collaborators on a shared branch.

If Git reports a conflict or an unexpected result, do not repeat the command blindly. Run `git status`, read the message, and inspect the affected files.

## A simple rule

**Uncommitted work is easiest to lose. Shared history is easiest to disrupt.** Protect the work first, then choose a remedy based on what is actually saved and shared.
