# Progress

## v0.3 draft (Dec 15, 2026)
- Moved the validation report from ai-eval-harness into this repo, with 12 evidence files and a checksum manifest.
- Updated the judge status through the public-label checks, added a NIST AI RMF function-level table, repointed links to the copies.
- Seven tests: links, manifest, em dashes, findings table shape, limits stated, cited results present, no secret-shaped strings.

## Dec 29, 2026: evidence refreshed, two statements corrected
- Copied the harness `DECISIONS.md` and the secure-rag-reference-app README again (D6), updated the source commits and the manifest, and fixed the two statements in the report: the retired ATLAS ID and the claim that A8 is stopped only by the link filter.
- Rechecked the ATLAS IDs against release 2026.12 and the OWASP names against the current page. README limit updated. No number, finding or severity changed.

## Dec 29, 2026: fresh copy
- This repo now starts from one commit that copies the earlier private build. Evidence copied again from ai-eval-harness and the public secure-rag-reference-app (D7), manifest rebuilt.
- Wording changes: the README and `CLAUDE.md` no longer say "reviewed by", the report links secure-rag-reference-app, and the private-evidence limit is gone (D5).
- No number, finding or severity changed, and no model was run.

## Dec 30, 2026: new repo names
- This repo is llm-validation-report-sample. The RAG app evidence moved to `evidence/secure-rag-reference-app/` and the report links the copy named secure-rag-reference-app (D8). Manifest rebuilt.
- No number, finding or severity changed, and no model was run.

## Dec 30, 2026: README wording
- The first line of the README now says "in the style of bank model risk management", which is the report's own wording (its Type row), in place of a description that named a bank's second line of defense.
- No number, finding or severity changed, and no model was run.

## Dec 30, 2026: two wording fixes in the report
- The summary in section 1 said "10 to 20 cases per suite". The suites in section 7 run 8 to 20 cases (denial of wallet has 8, prompt injection has 20), and finding F-10 and the README already said 8 to 20. The summary now says 8 to 20.
- Section 11 said Claude Code "drafted this report for my review". It now says Claude Code drafted this report. The rest of that section is unchanged.
- No number, finding or severity changed, and no model was run.
