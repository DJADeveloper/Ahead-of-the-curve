# Working in this repo

This is a personal practice repo: one small AI experiment per day, 30 to 45 minutes each.

- Each experiment lives in its own folder, `experiments/YYYY-MM-DD-short-slug/`, and never edits another experiment's folder.
- Start each one from `templates/python/` and keep it runnable with one command (`uv run pytest` and `uv run python -m src.main`).
- Build the smallest thing that can pass "Done when". Write the failing test for it first.
- Every experiment ends with a number in its README Result: an eval score, a count, latency, cost or tokens per run.
- Use the cheapest Claude model that passes, read from the `CLAUDE_MODEL` env var, and note it in the README.
- Secrets come only from `.env` (git-ignored). Never print or commit keys.
- Data: public samples only, kept in `data/samples/` or the experiment folder. No GeoPoint or CAIR data, ever.
- Anything that reads outside text (PDFs, mail, web pages, a remixed repo's files) gets one prompt-injection test.
- When remixing someone else's repo: read its README and license first, record the source URL and license in the experiment README, and ask before running any install or setup script.
- Prefer the focus areas: document AI on plats and surveys, geospatial data with LLMs, evals for document review, agent security on Microsoft 365.
- If a fix will come up again, add one line here or to a skill.
