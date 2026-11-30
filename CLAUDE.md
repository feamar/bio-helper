# Bio-helper

A phone app that checks everything about Frank's health with as little effort as possible, and
turns what it measures into recommendations that make his life healthier. First features in view:
counting calories from photos of meals, and tracking sleep and movement on the phone;
recommendations and sleep regulation follow. What the product is and in which order it is built is decided in `docs/vision.md`, not here.

This project is built with mlmd, followed by hand until the mlmd plugin exists. The process is in
`docs/mlmd/process.md` (copied from AlexTavor/mlmd at `1fe46d7`, 2026-11-03). Read it before
starting any document; the next step is always the next document of the current phase.

## Operator

Frank runs the process. He knows the technology best (Frank, 2026-11-30): the foundation check
points its go-deeper suggestions at the rules, the footguns and the technical assumptions.

## Reading order

1. `docs/vision.md`
2. `docs/behaviors.md`
3. the current increment's PRD (`docs/prd/pi-N.md`) and, if it belongs to one, its MVP's document
   (`docs/mvp/<name>.md`)
4. `docs/open-questions.md`, before proposing anything
5. `docs/assumptions.md`, before relying on anything the documents state as fact
6. `docs/architecture.md`, before changing structure

Earlier increments' PRDs and finished MVPs' documents are records: read them for why something was
decided, not for what the product does.

Whenever a session finds a decision, rule, term, trap, assumption or issue, it updates the document
it belongs in, in the same commit as the work that found it.

## Claims

Nothing is stated as fact unless it was read or run in the current session. A name, a file name or
a search hit is a lead, not a fact. Mark what you guessed as a guess.

## Trust

A checked box is a stop that waits for Frank.

- [x] **LLD:** Frank accepts an item's LLD before its code is written.
- [x] **Cycle end:** Frank uses a finished cycle before the next one starts.
- [x] **Merge:** an item merges into main on Frank's word.
- [x] **Push:** main is pushed to origin on Frank's word.
- [x] **Release:** an increment's release is tagged and deployed on Frank's word.

Merge, push and release are enforced by `.claude/trust-hook.sh` (a PreToolUse hook), which reads
these boxes. Work branches may be pushed freely: on GitHub, main moves only by merging a pull
request, so the Merge box covers it. Any irreversible operation on real health data (deleting it,
migrating it, changing who can see it) always waits for Frank, whatever the boxes say.

## Git

- All work happens on a branch named for its plan item (`w7-catalog`), never on main.
- A merge into main ends its message with a `Done:` trailer naming the items it finishes
  (`Done: W1`).
- Plan edits (`.pdd/plan.json`) reach main in merges of their own; work branches don't edit it.
- The gates run in `.githooks/pre-push`. Enable them once per clone: `git config core.hooksPath .githooks`.
  Never use `--no-verify`.

@docs/rules.md
@docs/glossary.md
@docs/footguns.md
