# Vision

*Requirements · `docs/vision.md` · Decide the whole product: what it is, and which increment each
feature belongs to.*

Status: interview done 2026-11-30; waiting for its design review (W2).

## Problem, users and core

What Frank said when he started the project (Frank, 2026-11-30, project description, his words
translated from Dutch):

> I want an app that checks everything about my health and adds value to my life with extreme
> ease. A first is that I want to count calories using photos of my food. A second is that I want
> to regulate my sleep better. For that I need to track biomedical data about myself on this
> phone. Based on that, I want recommendations that make my life healthier and better than it is
> now.

- **Problem:** Frank counted calories fully by hand before, and it stopped being feasible for
  home-cooked food, which his wife often makes: he doesn't know what went into it, and part of it
  can't be seen. Hidden ingredients (molten goat cheese in a salad with nuts) add significantly
  to the calories. (Frank, 2026-11-30)
- **Users:** Frank alone. (Frank, 2026-11-30) So no accounts, sharing or distribution to others. (Claude, 2026-11-30; confirmed by Frank, 2026-11-30)
- **Core:** Effort is acceptable when it pays off: more than a photo a day is fine, as long as the
  recommendations are good. (Frank, 2026-11-30, answer 3 of "how much effort per day")
  A rough calorie estimate is already worth having: today he tracks nothing, and any awareness
  helps him eat mindfully. (Frank, 2026-11-30)

## Features

Each feature is marked with its increment, or "none yet".

| # | Feature | Increment | Source |
| --- | --- | --- | --- |
| F1 | Count calories from photos of meals | PI-1 | Frank, 2026-11-30 |
| F2 | Regulate sleep better | PI-2 | Frank, 2026-11-30 |
| F3 | Track sleep on the phone (onset, wake time, duration) | PI-1 | Frank, 2026-11-30 |
| F1a | Optional hint with a meal photo, spoken, saying what is in it that can't be seen ("there's molten goat cheese under the nuts"), so the estimate improves | PI-1 | Frank, 2026-11-30 |
| F5 | Track movement from the phone's own sensors, GPS and inference: steps, cycling, and time sitting still (work, gaming) | PI-1 | Frank, 2026-11-30 |
| F3b | Track other biomedical data about himself (the rest of his original wish) | none yet | Frank, 2026-11-30; split from F3 by Claude, 2026-11-30, review V8 |
| F6 | Take in weight from a smart scale | none yet | Frank, 2026-11-30 |
| F4 | Recommendations, based on the tracked data, that make his life healthier | PI-2 | Frank, 2026-11-30 |

## Increments

- **PI-1:** calories from photos with hints (F1, F1a), sleep data (F3) and movement (F5).
  It collects and shows data; it gives no advice. (Frank, 2026-11-30)
- **PI-2:** recommendations (F4), once there are a few weeks of data. (Frank, 2026-11-30)
  Regulating sleep (F2) moves with them, since regulating is advice; PI-1 only tracks sleep.
  (Claude, 2026-11-30; confirmed by Frank, 2026-11-30)

## Viability hypothesis and MVPs

- **MVP mindful eating** (`docs/mvp/mindful-eating.md`): seeing his own data makes Frank stop
  eating after dinner. Grouped increments: PI-1. (Frank, 2026-11-30)

## Constraints and quality levels

- **Device:** Frank's Android phone, a OnePlus Nord CE 5 (Frank, 2026-11-30; model from memory; Claude checks it
  on the phone in the first PoC, A4). Android only; no iPhone. (Frank, 2026-11-30)
- **Privacy:** all data may go to the cloud (meal photos, hints, sleep, movement), anonymously:
  no location data and no personal data leave the phone (Frank, 2026-11-30; rule R1, agreed by Frank, 2026-11-30).
- **Shape: hybrid.** The app gathers what the phone measures (sleep, movement) and stores it
  locally or pushes it to a data repository. A chat with an AI model (ChatGPT or Claude, under
  Frank's own account) reads that data and does the rest: meals from photos and hints, and later
  the analysis and recommendations. If it doesn't work, the shape is redone. (Frank, 2026-11-30)
  What architecture.md must settle for it (Claude, 2026-11-30): meals from the chat stored with their time (the MVP
  verdict needs it); what starts the Sunday check, since a chat can't start a conversation; a
  fixed prompt so estimates don't drift between chats; the phone's credentials for the data
  repository; failed pushes without network; the app and the chat writing the same data.
- **AI provider:** Frank prefers OpenAI (he has ChatGPT), Anthropic is the alternative (Frank,
  2026-11-30). Decided in stack.md (OQ-2).
- **Languages:** Dutch and English for the app and the hints; Danish too if possible. (Frank,
  2026-11-30)

## What the architecture must keep possible

- **Recommendations (F4, PI-2):** need weeks of history. Every measurement and meal is kept, with
  its type, its time and its source, not only daily totals. (Claude, 2026-11-30, so PI-2 needs no
  migration)
- **Weight from a smart scale (F6):** a new source and type joins without a rebuild: the data
  format is open to new types and sources. (Frank, 2026-11-30, chose weight over wearables)
- **How advice reaches Frank (F4, F2, PI-2):** a chat can't start a conversation, so the app must
  be able to show a notification from data the chat writes back. (Claude, 2026-11-30, review V10)
- **Regulating sleep (F2, PI-2):** may need the app to schedule reminders or alarms itself. Kept
  possible by the same notification path; whether more is needed is OQ-6. (Claude, 2026-11-30,
  review V10)
