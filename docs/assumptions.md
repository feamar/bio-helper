# Assumptions

Record what the design stands on that nobody proved, and how it would be found wrong.

| # | Assumption | Falsified if | Detector / verify by | Fragility | Fallback |
| --- | --- | --- | --- | --- | --- |
| A1 | A meal photo, with an optional hint, gives a rough calorie estimate, good enough to make Frank aware of what he eats, including for home-cooked meals (bar lowered by Frank, 2026-11-30: rough beats nothing) | On a set of Frank's own weighed home-cooked meals, the estimates are not even roughly right: they don't tell a light meal from a heavy one | A PoC on real meals from Frank's kitchen, before the architecture rests on it | high | Photo plus a guided question or two, or logging by hand for the meals the app gets wrong (Claude, 2026-11-30) |
| A3 | Frank photographs what he eats in the evening too, including snacks | Evenings Frank remembers eating show no photo | Every week during PI-1, Sunday around 16:00, Frank compares the week's evenings with the photos (a mismatch counts as eaten; see the MVP) | high | Ask once each evening ("ate anything after dinner?"), or Frank judges the verdict by memory (Claude, 2026-11-30) |
| A4 | Frank's phone is a OnePlus Nord CE 5, and it exposes step counting and activity recognition to apps (Health Connect or the sensors) | The model differs, or the needed sensors or APIs are missing | Read the model and the available sensors on the phone itself, in the PoC for A2 | low, while the phone is checked before the stack is chosen | Pick the stack for the actual model |
| A5 | The chat in Frank's own account can read the data repository and write timed meal records to it, including evening snacks | A meal logged in the chat doesn't reach the repository, or arrives without its time | A PoC before architecture.md (W7), with ChatGPT and Claude | high | The app captures the meal and its time; the chat only estimates |
| A6 | The phone alone measures sleep onset, wake time and duration well enough | Over a few nights the phone's times differ clearly from what Frank remembers | A PoC on Frank's phone before architecture.md | high | Frank logs bed and wake times by hand, or a wearable becomes a source |
| A7 | Frank eats after dinner on most evenings today | The first week of PI-1 shows he rarely does | The first week of PI-1 as a baseline, or Frank's estimate now | high | Re-aim the hypothesis at what the baseline shows |
| A2 | The phone alone, with no wearable, can tell steps, cycling and sitting still apart well enough to count them | A day of known activity (a walk, a ride, an evening of gaming) is counted wrong by type or by much in duration | A PoC on Frank's own phone over a few ordinary days | high | A wearable as a data source, or Frank confirming activities by hand |

High fragility: the design bends if it's wrong; it gets a PoC, or a decision that makes it not
matter, before anything is built on it. Low: a setting changes.
