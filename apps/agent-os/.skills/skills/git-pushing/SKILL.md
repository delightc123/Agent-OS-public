---
name: git-pushing
description: Push an approved Git commit to its intended remote and branch. Use when asked to push, publish a branch, or commit and push.
---

# Git Pushing

Review the remote URL and current branch using `git remote -v` and `git branch --show-current`. Confirm the files staged for publication using `git diff --cached`. Follow the repository's branch rules.

Run the staged commit and push helper from the repository you intend to publish.

```sh
bash path/to/git-pushing/scripts/smart_commit.sh "feat(cli): add workspace installer"
```

The helper commits the current index and pushes the current branch to `origin`. For an existing commit, push it directly to the intended remote branch. Verify the remote branch points to the expected commit.
