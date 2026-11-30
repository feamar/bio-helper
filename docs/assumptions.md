# Assumptions

Record what the design stands on that nobody proved, and how it would be found wrong.

| # | Assumption | Falsified if | Detector / verify by | Fragility | Fallback |
| --- | --- | --- | --- | --- | --- |
| A1 | A meal photo, with an optional hint, gives a calorie estimate close enough to steer Frank's eating, including for home-cooked meals | On a set of Frank's own weighed home-cooked meals, the estimates miss by more than an error Frank sets as useful | A PoC on real meals from Frank's kitchen, before the architecture rests on it | high | Photo plus a guided question or two, or logging by hand for the meals the app gets wrong |

High fragility: the design bends if it's wrong; it gets a PoC, or a decision that makes it not
matter, before anything is built on it. Low: a setting changes.
