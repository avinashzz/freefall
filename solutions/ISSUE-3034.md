# Issue #3034 — stale one-shot CLI tasks

- Upstream: https://github.com/walidboulanouar/freefall/issues/3034
- Status: **fixed on this fork**

## Verdict

A CLI request ending through max-turns or another unfinished outcome stayed active and was demoted to queued by the next request. Repeated runs accumulated same-title rows in the planner's Tasks block, while a weak planner could confuse those rows with the current Task line.

The fork now closes earlier unfinished attempts with the same title when that request is run again. Other unfinished tasks remain queued and can still be explicitly activated with their notes intact. The planner prompt now explains that `Task:` is the current request and `Tasks:` is context for other tasks, with `task activate` reserved for an explicit switch. No schema migration or task deletion is required.

## Validation

`tests/test_cli_task_history.py`, `tests/test_task_queries.py`, the CLI test selection and the voice decision/local tests pass. Coverage includes repeated same-title runs, preservation of another task's notes, explicit reactivation, history retention and the prompt wording.
