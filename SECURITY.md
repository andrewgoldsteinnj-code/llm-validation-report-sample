# Security

This repo is a report and its evidence. It runs no model and contacts no outside service. Everything in it is fictional.

## Reporting a problem
Please don't open a public issue for a security problem. Once the repo is public, use GitHub's "Report a vulnerability" button.

## Checks
`scripts/check.sh` runs tests, a secret scan (gitleaks), a dependency scan (OSV-Scanner) and Semgrep. GitHub Actions may be unavailable, so the script is the check of record.

## Known issues
None as of the last run (see PROGRESS.md).

## Adding a dependency
Ask Andrew first. Pin it, regenerate `requirements-lock.txt`, and run `scripts/check.sh`.
