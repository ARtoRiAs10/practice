# OWASP checklist — DSA Practice (library + CLI + playground)

Checked 2026-12-14. ✅ addressed · ⚠️ partial · N/A.

## A01 Broken Access Control — N/A (no auth surface; local library/CLI/demo)
## A02 Cryptographic Failures — N/A (no crypto/secrets; no credentials in repo ✅)
## A03 Injection
| eval/exec/shell/network sinks | ✅ | None exist (grep-verified design); CLI parses ints, playground parses ints with error display |
| Prompt/LLM injection | N/A | No LLM involved |
## A04 Insecure Design
| Recursion exhaustion | ✅ | Iterative DFS/BST/insertion paths; quicksort recurses smaller side + loops larger |
| Unbounded inputs | ✅ | CLI/playground parse finite arg strings; knapsack capacity validated ≥0 |
## A05 Security Misconfiguration
| Packaging | ✅ | Pinned build system, twine-checked artifacts; zero runtime deps minimises supply-chain surface |
## A06 Vulnerable Components
| Runtime deps | ✅ | **None** (stdlib only) — pip-audit clean by construction |
| Dev/playground deps | ✅ | Pinned + Dependabot (pip/npm… n/a) + CI pip-audit/bandit |
## A07 Auth Failures — N/A (no accounts)
## A08 Integrity Failures
| Silent wrong results | ✅ | Explicit errors on no-pair/no-path/bad-input (tested), oracle-tested correctness |
## A09 Logging/Monitoring — N/A (local library; CLI prints to stdout/stderr)
## A10 SSRF — N/A (no outbound requests anywhere)
