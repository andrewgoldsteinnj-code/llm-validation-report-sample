# LLM validation report: rules for Claude Code

Read DECISIONS.md before starting work. Log finished work in PROGRESS.md.

## Rules
- Build fresh. No code, data or client details from any company or college. Companies, people and systems in the report are fictional.
- No secrets ever. Never commit keys, tokens or .env files.
- Plain writing: no em dashes, no filler. `tests/test_report.py` checks the em dash rule.
- Every number in the report comes from a file in `evidence/`. Do not change a number without changing or adding the evidence file it comes from.
- `evidence/` files are copies. Never edit them by hand. Recopy from the source commit, update `scripts/make_manifest.py`, and run it.
- Framework IDs (ATLAS, OWASP, NIST, SR 26-2) are checked against the source before they go in. If not checked, say so in the file.
- No real model runs and no paid API here. This repo holds a report, not a harness. New runs happen in ai-eval-harness first.
- The README says it was built with Claude Code and lists known limits.
- Andrew reviews and merges every change. Ask before adding any dependency or anything that costs money.
- Small and done beats big. New ideas go in NEXT.md.

## Workflow
- Work on a feature branch and open a draft PR. Never push to main.
- Tests must pass before finishing: `python -m pytest -q`.
- Before every push or PR, run `scripts/check.sh` and paste its summary block into the PR description. GitHub Actions may be unavailable, so don't rely on it.
- Setup: `pip install -r requirements-dev.txt`.
