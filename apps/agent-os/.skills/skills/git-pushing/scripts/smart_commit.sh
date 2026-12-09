#!/usr/bin/env bash
set -euo pipefail

message=${1:?Provide a commit message.}
branch=$(git symbolic-ref --short HEAD)
git remote get-url origin >/dev/null

if git diff --cached --quiet; then
    printf '%s\n' 'Stage the reviewed files before running this helper.' >&2
    exit 1
fi

git commit -m "$message"
git push -u origin "$branch"
