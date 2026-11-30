# Assumptions

Record what the design stands on that nobody proved, and how it would be found wrong.

| # | Assumption | Falsified if | Detector / verify by | Fragility | Fallback |
| --- | --- | --- | --- | --- | --- |
| A1 | A meal photo, with an optional hint, gives a rough calorie estimate, good enough to make Frank aware of what he eats, including for home-cooked meals (bar lowered by Frank, 2026-11-30: rough beats nothing) | On a set of Frank's own weighed home-cooked meals, the estimates are not even roughly right: they don't tell a light meal from a heavy one | A PoC on real meals from Frank's kitchen, before the architecture rests on it | high | Photo plus a guided question or two, or logging by hand for the meals the app gets wrong |
| A3 | Frank photographs what he eats in the evening too, including snacks | Evenings Frank remembers eating show no photo | Frank checks a week of evenings against his memory during PI-1 | high | Ask once each evening ("ate anything after dinner?"), or Frank judges the verdict by memory |
| A2 | The phone alone, with no wearable, can tell steps, cycling and sitting still apart well enough to count them | A day of known activity (a walk, a ride, an evening of gaming) is counted wrong by type or by much in duration | A PoC on Frank's own phone over a few ordinary days | high | A wearable as a data source, or Frank confirming activities by hand |

High fragility: the design bends if it's wrong; it gets a PoC, or a decision that makes it not
matter, before anything is built on it. Low: a setting changes.
