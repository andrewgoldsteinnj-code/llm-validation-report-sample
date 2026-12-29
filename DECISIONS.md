# Decisions

## D1: the report moves out of ai-eval-harness into its own repo (Dec 15)
Issue #8 asked for a validation report in its own right. A v0.2 draft already lived in `ai-eval-harness/reports/`. This repo starts from that text, so nothing is rewritten for the sake of it. The harness copy stays as it is until Andrew decides whether to remove it or link here.

## D2: evidence is copied in, with checksums (Dec 15)
The report cited files in two other repos, one of them private at the time. Copies in `evidence/` with a manifest let a reader check a number from this repo alone, and a test fails if a copy drifts.

## D3: what changed from v0.2 to v0.3 (Dec 15)
- Judge status updated through the Dec 7 and 8 checks. Numbers read from the evidence file.
- NIST AI RMF function-level table added, marked unchecked because nist.gov was unreachable. No subcategory IDs.
- Links and evidence index point to the copies.
- Test results, findings F-01 to F-10 and their severities are unchanged. No new model runs.

## D4: the report's voice stays Andrew's, and says so where Claude added text (Dec 15)
The report is written in the first person as the author. Where Claude Code added text about what was or was not checked, the text names Claude Code or "the session".

## D5: private evidence (Dec 15)
The RAG app evidence was from a private repo whose README said it was not public yet, so this repo stayed private. Resolved Dec 30: the evidence comes from a fresh copy of that repo, secure-rag-reference-app (D7, D8). The report links to that copy, so a reader needs access to both repos.

## D6: evidence copied again after two source fixes (Dec 29)
Two copies held a statement that was wrong, and the report repeated it. The harness `DECISIONS.md` listed AML.T0056, which is not in ATLAS release 2026.12 (ATLAS moved it to AML.T0085.003). The secure-rag-reference-app README said the image attack A8 is stopped only by the link filter, but the code, its test and the committed attack table show the contact-change guard stops it too. Both were fixed in their own repos first, then copied here again, with `scripts/make_manifest.py` updated and run. The other ten evidence files are byte-identical at the new commits. The harness copy now also holds decisions D21 to D26, which the report does not cite. The report's wording changed in three places: the framework ID paragraph, the single-control sentence in section 7 and the source commits. No number, finding or severity changed, and no model was run.

## D7: a fresh copy of this repo (Dec 29)
This repo starts from one commit that copies the earlier private build. The evidence was copied again from two sources: ai-eval-harness (public) and a fresh copy of the RAG app. The harness files come from ai-eval-harness at 3d2cf41: the seven results files are byte-identical to the ones before, and `DECISIONS.md` differs only where D24 now words a company reference generically. The RAG app files come from secure-rag-reference-app at e040f34, itself a fresh copy of the earlier private repo: the results files are byte-identical, and the README and `DECISIONS.md` differ only in wording (no reviewer claim, no pointer to a private tracker). `scripts/make_manifest.py` was updated and run. No number, finding or severity changed, and no model was run. The README and the matching `CLAUDE.md` rule no longer say "reviewed by".

## D8: names of the fresh copies (Dec 30)
The earlier private repos keep their names, so this repo is llm-validation-report-sample and the RAG app copy is secure-rag-reference-app. The evidence folder `evidence/secure-rag-reference-app/` and the links in the report use the new name, and the manifest and `scripts/make_manifest.py` were updated. The evidence files did not change. The commit the report cites for the RAG app, e040f34, is the first commit of secure-rag-reference-app. No number, finding or severity changed, and no model was run.
