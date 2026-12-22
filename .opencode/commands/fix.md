---
description: Fix a bug and commit it locally
---
Task: $ARGUMENTS

1. If `git status` shows uncommitted changes, stop and tell me.
2. Create a new branch from the current one: fix/<short-description>.
3. Explain the cause, then fix it.
4. Run the tests. After 3 failed attempts, stop and report.
5. Commit only the files you changed, with a clear message saying what was fixed and why.
6. Do not push.