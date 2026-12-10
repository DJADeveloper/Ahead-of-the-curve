---
name: experiment
description: Turn today's Daily AI dose mini project, and an optional repo or Space to remix, into a scaffolded experiment and build it
argument-hint: [mini project text] [optional repo or Space link]
disable-model-invocation: true
---

Today's input: $ARGUMENTS

1. Make `experiments/<today's date>-<short-slug>/` by copying `templates/python/`.
2. If the input includes a GitHub repo or Hugging Face Space link, read its README and license first. Copy only what is needed into the folder, record the source URL and license in the README, and get its example running before changing anything. Ask before running any install or setup script.
3. Write `README.md` in the folder with these sections: Goal, Steps, Done when, Source (if remixed), Model, Result (empty for now).
4. If the mini project is generic, propose one twist toward a focus area in CLAUDE.md and say what it is.
5. Write the failing test for "Done when" first.
6. Propose a plan that fits in 30 minutes. Cut steps if needed and say which.
7. Build step by step, running the tests after each step.
8. Stop when the test passes or at 45 minutes. Fill in Result with the number, then run /log.
