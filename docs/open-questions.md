# Open questions

Hold everything not decided, with its level and who needs the answer.

Levels: **large** could change the architecture; **medium** changes behavior, not the architecture.
States: **proposed** (a default exists, work proceeds on it until Frank rules) or **deferred**
(with the trigger that reopens it). A settled question moves into its document and is deleted here.

| # | Question | Level | State | Default / trigger | Needed by |
| --- | --- | --- | --- | --- | --- |
| OQ-1 | How is the MVP verdict judged: how many evenings, over which weeks, and how does the app know Frank ate in the evening? | medium | proposed | The last 2 weeks of the 4; an evening counts as eating when there is a meal photo after dinner (needs A3) | MVP mindful eating |
| OQ-2 | Which AI provider recognizes meals: OpenAI or Anthropic? A ChatGPT or Claude subscription doesn't cover an app's API calls; either needs an API key, billed per use | medium | proposed | OpenAI (Frank's preference); the A1 PoC can try both on the same meals | stack.md (W8) |
| OQ-3 | Where are meals logged: in the app (photo + hint, sent to an AI API), or in an ongoing conversation in ChatGPT or Claude that writes the meal metrics somewhere the app reads (a repo), with the app doing only sensors and display? Frank's idea, 2026-11-30. The chat route uses his subscription and handles hints and languages for free, but the chat provider knows who he is (R1), and getting structured, timestamped meals out of a chat needs a bridge | large | proposed | Decided in architecture.md; the A1 PoC tries both routes on the same meals | architecture.md (W7) |
