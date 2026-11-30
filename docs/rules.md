# Rules

State the rules every session follows, and what enforces each.

Numbered R1, R2. Each rule has **Says**, **From** and **Tier** (Gated: a script fails; Reviewed: a
person checks, and when; Registered: a file must exist and be current). The product's own rules
(nutrition maths, sleep advice) are behaviors in `docs/behaviors.md`, not rules here.

## R1 Nothing that leaves the phone identifies Frank or where he is, except to his own AI account

- **Says:** data sent off the phone (to an AI model, a backup or any other service) carries no
  location data (GPS, places, photo EXIF location) and no personal data (name, contacts, account
  identifiers beyond the API key itself). Exceptions: the AI chat runs under Frank's own account,
  so that provider knows who he is; and his health data goes only to a private data repository or
  local storage, never to the public bio-helper repository. (Claude, 2026-11-30, following from the
  hybrid shape; confirmed by Frank, 2026-11-30)
- **From:** Frank, 2026-11-30, Vision constraints: everything may go to the cloud, anonymously.
- **Tier:** Reviewed, in each item's adversarial review, until phase 2 builds a gate for it (for
  example a test that inspects every outgoing request). Then Gated.
