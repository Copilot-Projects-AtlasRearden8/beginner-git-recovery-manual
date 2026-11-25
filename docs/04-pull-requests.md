# 4. Pull requests—even when you are the whole team

A pull request (PR) proposes merging one branch into another. It gives you a focused place to inspect a diff, run checks, record a decision, and keep a useful history. A PR does not require a large team: a solo builder can use one as a personal review checkpoint.

## Before opening one

1. Confirm the feature branch contains only the task you intend to merge.
2. Run `git status` and make sure there is no unrelated work.
3. Read the branch’s changes:

   ```sh
   git diff main...HEAD
   ```

4. Run relevant tests or checks.
5. Push the branch if your host needs it to create a PR:

   ```sh
   git push -u origin docs/improve-install-guide
   ```

The three dots compare the branch with its merge base on `main`. Replace `main` with your actual base branch.

## Write a useful description

Keep the description short and answer:

- **What changed?** Name the user-facing result.
- **Why?** State the problem or goal.
- **How was it checked?** List actual commands or manual checks you ran.
- **Anything to watch?** Mention limitations, trade-offs, or follow-up work.

Do not claim tests passed unless you ran them. Add screenshots only when they help someone understand a visible change. Keep secrets, private data, and credentials out of the PR description and files.

## Review your own diff

Read the PR diff as if you did not write it. Look for:

- Accidental files, generated output, or unrelated formatting.
- Missing documentation or tests for a behavior change.
- Credentials, tokens, private data, and machine-specific paths.
- Commands that delete, overwrite, publish, or spend money.
- Claims in docs that do not match what the code does.

Click through changed files if the web diff hides context. The PR’s green check is not a substitute for understanding what is being merged.

## Choose a merge style

Git hosts commonly offer:

- **Merge commit:** keeps the branch and merge event visible.
- **Squash and merge:** combines the branch’s commits into one commit on the base.
- **Rebase and merge:** replays commits onto the base and creates a linear history.

For a solo beginner, squash-and-merge can keep the default branch tidy; merge commits preserve more detail. Use the repository’s established convention, if it has one. The choice does not make the code correct by itself.

## After merge

Verify the PR is merged, then update and clean up locally:

```sh
git switch main
git pull
git branch --merged
git branch -d docs/improve-install-guide
```

If the remote branch was not automatically deleted, remove only that feature branch after confirming the merge. Do not delete the base branch.

## If the PR has conflicts

Do not resolve conflicts by choosing “ours” or “theirs” everywhere without reading the files. A conflict means Git cannot safely decide which lines belong in the result. Inspect the conflict markers, decide the intended combined content, remove the markers, run relevant checks, and commit the resolution. If uncertain, preserve a copy of the conflicted files before editing.

## A PR is a habit, not ceremony

For a tiny solo change, a PR may be more process than value. The useful habit is the review: inspect the diff, test it, and record a clear change. Use PRs when the review trail, preview, or automated checks help you work safely.
