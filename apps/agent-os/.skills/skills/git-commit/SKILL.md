---
name: git-commit
description: Review and stage changes, write a conventional commit, and verify local Git history. Use when asked to make a commit or prepare changes for review.
---

# Git Commit

1. Run `git status --short`, `git diff`, and `git diff --cached`. Check the repository root and ensure the selected changes belong to the task.
2. Stage the intended paths explicitly. Keep credentials, local settings, generated artifacts, and unrelated edits outside the commit.
3. Run the relevant project checks. Write a conventional commit subject such as `feat(cli): add workspace installer`.
4. Verify the new commit and working tree with `git log -1 --oneline` and `git status --short`.

When the user has also requested a push, follow [Git Pushing](../git-pushing/SKILL.md).
