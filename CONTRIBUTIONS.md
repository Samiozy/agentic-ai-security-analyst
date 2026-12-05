# Three-person team contributions

Team: Colin, Rojan, and Samuel. The team reports that its expanded scope has been
confirmed. This record distinguishes completed implementation from planned work
and experiments still requiring individual execution and review.

## Completed work evidenced on this branch

| Contributor | Completed contribution | Evidence |
|---|---|---|
| Samuel | Initial repository and foundation: service/web scanners, MCP integration, scope and approval controls, AI stages, notebook and documentation scaffolds. | Base commit `291b58f`; attribution confirmed by the team. |
| Colin, with Codex assistance | Corrected redirects bypassing scope in runnable reference web examples and added regression coverage. | Commit `a24b87c`. |
| Colin, with Codex assistance | Improved service scan preflight and FTP error handling; added a local FTP teaching lab, service KB guidance, grounded reporting after an approved agent action, separate run archives, regression tests, and experiment handoff documentation. | Commit `fbc9782`; `docs/colin_service_work.md`. |
| Colin, with Codex assistance | Containerized the FTP lab with localhost-only port publishing, non-root execution, a read-only filesystem, and a greeting health check; documented startup and shutdown. | Commit `2ed4f26`; `labs/service_lab/Dockerfile`, `compose.yaml`, and `README.md`. |

Docker Engine was installed on Colin's machine, and the container was verified
healthy with only `127.0.0.1:2121` published. The test suite passed **64 tests**
after the Docker changes. These checks establish implementation and container
readiness. A subsequent human-approved live scan is recorded below; real-model
experiments remain pending.
The installation itself is a local machine change, not a repository artifact.

## Planned ownership and remaining work

| Contributor | Lead area | Remaining deliverables |
|---|---|---|
| Colin | Service security and agent reporting | Personally review and explain the implementation; collect any additional comparison scans; run Chain, RAG, and Agent with hosted/API models; verify findings and citations; record coverage and model results; contribute service/toolkit report sections and video demonstration. |
| Rojan | Web security and evaluation | Proposed ownership: web scanner improvements and lab evidence, web KB additions, before/after coverage, stage/model comparisons, and notebook integration. Add actual commits and results when completed. |
| Samuel | Foundation and wider scope | The foundation is already credited above. TLS certificate inspection, protocol checks, and trust/chain validation were proposed as an additional area; record the final agreed implementation and evidence rather than treating this proposal as completed work. |
| All three | Report, video, review, and submission | Integrate evidence, review each other's side, write the report, present in the video, and complete the final contribution record. |

Each member should execute and explain all three AI stages on their own findings,
verify source support, and document their individual work. Do not infer completion
from assigned ownership or shared files. Rojan and Samuel should update their own
entries with verified work and commit links.

## Current evidence limits

- Colin supplied three separate typed approvals for the live Docker lab scan on
  2026-11-30. All three scanners completed: TCP port 2121 accepted connections,
  anonymous FTP login succeeded, and the synthetic lab greeting was recorded.
  Committed evidence: `results/runs/20261130T212402209613Z-6fd7b92f/live_findings.json`
  and its manifest. These synthetic localhost artifacts were reviewed and
  explicitly added to Git; model-claim verification remains pending. Anonymous login is intentional in this lab; the scanner severity is
  a default classification, not a verified vulnerability assessment.
- Local Ollama was configured at Colin's request. A real llama3.2:1b Chain
  pilot and qwen2.5:14b Chain/RAG/Agent runs are saved, with timings, usage, and
  truncation flags. All three 14B analysis reports reached the 512-token cap and
  are incomplete. The agent proposal completed normally; Colin separately
  approved its real MCP banner read. A separate DENY demonstration recorded
  scanner_called=false.
  The paid API comparison is blocked because Colin has no API key. No paid
  output or comparison is claimed.
- Controlled local fixtures and mocked model responses in tests are not final
  experiment results. The FTP teaching lab uses synthetic public data and does
  not establish a product CVE.
- A service report draft and an executed artifact-viewing notebook are prepared.
  The notebook loads saved outputs; it does not replay approvals. Before/after
  retrieval shows 3/3 candidate matches in both versions, but personally verified
  coverage remains pending. Final report, video, signature, and submission remain
  pending.
- Colin's changes were implemented with Codex assistance at his request. He must
  review, understand, and validate them before signing. This statement does not
  reassign authorship of Samuel's original code or claim work for Rojan.

## Individual confirmation

Sign personally after reviewing the final record; signatures are not supplied
by the assistant.

**Colin signature/date:** _____________________

**Rojan signature/date:** _____________________

**Samuel signature/date:** _____________________

### Colin: report and evaluation support follow-up

Added concise reporting prompts and explicit incomplete-response flags; filtered
weak retrieval matches; separated model proposal, human wait, MCP, and reporting
timing; added a source-linked draft review worksheet exporter with blank human
judgments; and configured GitHub Actions tests plus Docker validation/build.
Implemented with Codex assistance. These code changes do not replace human claim
review, the unavailable paid API comparison, personal reflection, signatures, or
video evidence. Historical model results retain their original truncation status.

### Rojan: web validation and evaluation

With AI coding assistance, added conservative web scanner response validation,
three RFC-based KB sections, 11 regression cases (88 tests passed locally), and
a before/after retrieval review exporter. Independently ran Juice Shop on loopback,
collected four observations, and executed Chain, RAG and MCP Agent using local
Qwen2.5:7b. The approved agent reproduced the two header omissions but generated
an unsupported HSTS claim. Results and draft review: `results/rojan/`;
methodology and comparison: `docs/rojan_web_work.md`. Personal confirmation of
the assisted review and individual paid model experiment remain outstanding.
