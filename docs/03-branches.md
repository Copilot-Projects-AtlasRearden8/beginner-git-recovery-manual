# 3. Branches: a safe place to work

A branch is a movable name for a line of commits. Think of it as a labeled path through your project’s history—not a separate permanent copy of the repository. Creating a branch is quick, so you can isolate a feature, experiment, or fix without changing your default branch.

## Start a small piece of work

Begin from an up-to-date default branch when practical:

```sh
git switch main
git pull
git switch -c docs/improve-install-guide
```

Some repositories use `master` or another default branch name. Use the branch your repository actually has. `git pull` downloads and integrates upstream changes; if you are unsure whether a remote is configured, check `git remote -v` and `git status` first.

The `-c` option creates a new branch and switches to it. Pick a short, descriptive name. Keep one task per branch so the eventual review is focused.

## Save progress in small commits

Check your branch and changes:

```sh
git branch --show-current
git status
git diff
```

Stage a specific file, then review what will be committed:

```sh
git add path/to/file
git diff --staged
git commit -m "Explain the change"
```

A useful commit message says what changed, in ordinary words. If a task spans multiple logical steps, make a few understandable commits instead of one giant snapshot.

## Switch branches without surprises

Before switching, run `git status`. Git may prevent a switch if your edits would be overwritten. It may also carry edits across if they do not conflict, which can be confusing. Commit the work, or temporarily save it with `git stash` if you understand how you will bring it back:

```sh
git stash push -m "work in progress"
git switch main
```

Later, return to your branch and inspect before applying the stash:

```sh
git switch docs/improve-install-guide
git stash list
git stash apply
```

`apply` keeps the stash entry. Once you have verified the changes and no longer need the saved copy, you can remove it with `git stash drop`. Avoid `git stash pop` when you are still learning: it applies and then removes the stash entry if successful.

## Keep your branch current

For a solo project, the simplest approach is often to finish a small branch promptly and merge it. If the default branch has moved, update your branch deliberately. A merge brings the newer base into your branch and preserves the existing commits:

```sh
git switch docs/improve-install-guide
git fetch
git merge origin/main
```

Replace `main` with the actual remote default branch name. Resolve conflicts carefully; see the recovery recipes. Rebasing can make a private branch’s history more linear, but it rewrites commits. Learn it after you are comfortable with merge, and do not rebase a branch others are using.

## Publish a branch

To share your branch on the remote named `origin`:

```sh
git push -u origin docs/improve-install-guide
```

This sends commits to the configured remote; it does not publish a website or create a repository. If the push is rejected, read the message and inspect your branch status. Do not force-push as a reflex.

## Merge and clean up

After review and checks, merge the branch using the host’s pull-request interface or your project’s normal process. Then update your local default branch:

```sh
git switch main
git pull
```

Delete the local feature branch only after you confirm the work is merged and no longer needed:

```sh
git branch --merged
git branch -d docs/improve-install-guide
```

`-d` refuses to delete a branch Git considers unmerged. Do not switch to `-D` just to make the warning go away.

## If you accidentally worked on the wrong branch

Stop editing and inspect:

```sh
git status
git log --oneline --decorate -5
```

If the edits are uncommitted, they may be moved safely by creating a new branch now: `git switch -c correct-branch-name`. The new branch starts at the current commit and keeps your working-tree edits. If you already committed, first create a branch at the current commit so the work has a name; then decide whether to cherry-pick or reset based on whether that commit was shared. Do not reset until you have identified exactly which commit and files are involved.
