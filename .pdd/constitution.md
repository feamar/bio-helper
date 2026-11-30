# Plan constitution

The rules for `.pdd/plan.json`, from mlmd (`docs/mlmd/process.md`, The plan).

- Cycles (`batches`) are numbered by increment: `1-2` is PI-1's second cycle. Each increment's
  first entry (`1-0`) holds its phase 1 and 2 documents, not a build cycle.
- Items are numbered W1, W2 across the project. An id is never reused.
- `depends_on` means "cannot correctly start until". Leave out dependencies another one implies.
- Sizes are S, M, L or XL, never times.
- `delivers` names the behaviors an item delivers; every behavior of the current increment is
  delivered by some item.
- Frank's items carry `"operator": true`.
- Exactly one item has nothing depending on it: using the current increment's release (or the
  MVP's verdict, when the increment ends an MVP).
- Status comes from git: done = a `Done: W<n>` trailer on a first-parent merge into main; in
  progress = a branch named for the item; blocked = the item's `status`, with a note.
- Plan edits reach main in merges of their own.

`scripts/plan_check.py` checks the structure; it runs in the pre-push hook.
