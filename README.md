# LLM validation report

A practice model validation, written the way a bank's second line of defense might write one. It covers two small local models (Llama 3.2 3B and Qwen3 4B) in two fictional deployments: a research agent that reads documents, and a help desk assistant that answers from a company wiki.

**Read it:** [report/llm-validation-report.md](report/llm-validation-report.md).

## What is in the report
Scope and intended use, risk tiering, system description, conceptual soundness, outcomes analysis with confidence intervals, ten findings with severity and status, limits, conditions for use with monitoring thresholds, independence, open items, and an evidence index. It uses the structure of SR 26-2 and a function-level NIST AI RMF table. It does not claim compliance with either.

## What it proves
In every case tested, the controls around the model held and the model on its own did not. The one forbidden tool call a real model made was denied, and with all six RAG controls on, 8 of 8 attacks were blocked. Both models also repeated a planted instruction as fact in 6 of 9 realistic summaries, which no control catches today.

## Where the numbers come from
Each result is in [evidence/](evidence/MANIFEST.md): copies of the harness results files and the RAG app's files, with source commits and SHA-256 checksums. `python -m pytest -q` checks that every link resolves, the manifest matches, and every finding has a severity, evidence and status.

## Known limits
- Two small models, one seed, temperature 0, 8 to 20 cases per suite. The results show method and failure modes, not rates.
- The same person built the systems, the tests and the review. This is not an independent validation (report section 11).
- SR 26-2 says generative and agentic AI are outside its scope, so no supervisory guidance requires this report.
- The NIST AI RMF function names were not checked against NIST, which could not be reached. No subcategory IDs are used.
- ATLAS IDs were checked against `ATLAS.yaml` 5.6.0 on Dec 15, a file its own header calls deprecated, and again on Dec 29 against ATLAS release 2026.12, which had moved one of them (the last paragraph of the report says which). The OWASP names were checked again on Dec 29.
- Judge-based numbers are partly fitted to the items they were checked on (report F-07).

## Local checks
`scripts/check.sh` runs the tests, a secret scan, a dependency scan and Semgrep.

Built with Claude Code.
