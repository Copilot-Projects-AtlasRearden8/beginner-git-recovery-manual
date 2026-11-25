# 5. Recovery recipes

These are starting points, not commands to run without checking. First run `git status`; substitute your actual branch and file names. If a recipe does not match your state, stop rather than combining commands from different recipes.

## “I staged the wrong file”

Keep the edits but remove the file from the next commit:

```sh
git restore --staged -- path/to/file
git status
```

## “I changed a file and want to compare it”

See the edits first:

```sh
git diff -- path/to/file
```

Keep all or part by editing normally. Discard all edits to that tracked file only if you are certain:

```sh
git restore -- path/to/file
```

## “I committed to the wrong branch”

If you have not pushed the commit, preserve it on a branch before moving anything:

```sh
git log --oneline --decorate -5
git branch save-misplaced-commit
```

Switch to the intended branch and inspect the commit. If it is not already there, you can apply it with `git cherry-pick <commit>`. Verify the result before deciding what to do with the original branch. If the commit was pushed or someone else may have based work on it, do not reset or rewrite it; talk with collaborators and usually add a follow-up commit.

## “I committed too early”

For a private commit that has not been pushed, stage any additional intended changes and amend:

```sh
git status
git diff --staged
git commit --amend
```

If you only need to add a follow-up change, a new commit is simpler and safer. Do not amend a commit others may already have.

## “I pushed a mistake”

For a normal content change, make a reversing commit and push that:

```sh
git log --oneline
git revert <commit>
git push
```

Read the revert’s diff and resolve any conflicts before pushing. If the mistake exposed a secret, deleting it in a later commit does not make it safe: revoke or rotate the credential immediately, then follow the provider’s incident guidance. Never put the secret itself in a bug report or recovery commit.

## “I cannot find my commit”

Inspect the local reflog and the commit, then give the commit a branch name:

```sh
git reflog
git show <commit>
git branch recovered-work <commit>
```

Do not use `reset --hard` or garbage-collection commands while trying to locate the work.

## “I have a merge conflict”

Check what Git is asking you to resolve:

```sh
git status
```

Open each conflicted file. Git brackets a conflict with markers such as `<<<<<<< HEAD`, `=======`, and `>>>>>>> other-branch`.

Choose or combine the intended lines, remove all marker lines, and save. Then inspect and test:

```sh
git diff
git add path/to/resolved-file
git diff --staged
```

When every conflict is resolved, finish the operation as Git instructed. For a merge, that is usually `git commit`; for a rebase, it is usually `git rebase --continue`. To abandon an in-progress merge or rebase, use its matching `--abort` command only if you intend to return to the pre-operation state. If unsure, make a copy of the conflicted files first.

## “Git says my branch has diverged”

Do not force-push immediately. Inspect local commits, the upstream status, and recent history:

```sh
git status
git log --oneline --graph --decorate --all -12
git fetch
```

If both local and remote have new commits, decide whether to merge or rebase based on whether the branch is shared and on your project’s convention. Ask a knowledgeable collaborator if you cannot tell which commits belong to whom.
