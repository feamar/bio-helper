# Open questions

Hold everything not decided, with its level and who needs the answer.

Levels: **large** could change the architecture; **medium** changes behavior, not the architecture.
States: **proposed** (a default exists, work proceeds on it until Frank rules) or **deferred**
(with the trigger that reopens it). A settled question moves into its document and is deleted here.

| # | Question | Level | State | Default / trigger | Needed by |
| --- | --- | --- | --- | --- | --- |
| OQ-1 | How is the MVP verdict judged: how many evenings, over which weeks, and how does the app know Frank ate in the evening? | medium | proposed | The last 2 weeks of the 4; an evening counts as eating when there is a meal photo after dinner (needs A3) | MVP mindful eating |
| OQ-2 | Which AI provider runs the chat: ChatGPT or Claude? Under the hybrid shape it is Frank's own subscription; what matters is which one can read the data repository and write meals back to it with their time (A5) | large | proposed | ChatGPT (Frank's preference); the A1 PoC tries both on the same meals, including writing back | stack.md (W8) |

| OQ-4 | Plan order: the PoCs for A1, A4, A5 and A6 must come before architecture.md, but W9 depends on W8 | medium | proposed | Plan edit in its own merge after W1: PoCs move in front of W7; also retitle W3 (MVP reviewed with the PRD) | the plan |
| OQ-5 | What is "dinner", and what share of evenings makes Right, Partly wrong and Wrong? | medium | proposed | Dinner: the last main meal of the day. Right: no eating after dinner on 6 of 7 evenings in the last 2 weeks; Wrong: eating after 20:00 on 3 or more | MVP mindful eating |
| OQ-6 | Does regulating sleep (F2) need the app to schedule reminders or alarms itself? | large | deferred | Reopens with PI-2's PRD | PI-2 |
