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
readiness; they are not completed human-approved scan or real-model experiments.
The installation itself is a local machine change, not a repository artifact.

## Planned ownership and remaining work

| Contributor | Lead area | Remaining deliverables |
|---|---|---|
| Colin | Service security and agent reporting | Personally review and explain the implementation; approve and collect service scans; run Chain, RAG, and Agent with hosted/API models; verify findings and citations; record coverage and model results; contribute service/toolkit report sections and video demonstration. |
| Rojan | Web security and evaluation | Proposed ownership: web scanner improvements and lab evidence, web KB additions, before/after coverage, stage/model comparisons, and notebook integration. Add actual commits and results when completed. |
| Samuel | Foundation and wider scope | The foundation is already credited above. TLS certificate inspection, protocol checks, and trust/chain validation were proposed as an additional area; record the final agreed implementation and evidence rather than treating this proposal as completed work. |
| All three | Report, video, review, and submission | Integrate evidence, review each other's side, write the report, present in the video, and complete the final contribution record. |

Each member should execute and explain all three AI stages on their own findings,
verify source support, and document their individual work. Do not infer completion
from assigned ownership or shared files. Rojan and Samuel should update their own
entries with verified work and commit links.

## Current evidence limits

- The interactive service collection was started but is paused at its first
  typed-approval prompt. No findings from that collection are claimed here.
- Model endpoints and credentials were not configured during implementation;
  no actual hosted/API comparison is claimed.
- Controlled local fixtures and mocked model responses in tests are not final
  experiment results. The FTP teaching lab uses synthetic public data and does
  not establish a product CVE.
- Report, recorded video, coverage measurements, and submission remain pending.
- Colin's changes were implemented with Codex assistance at his request. He must
  review, understand, and validate them before signing. This statement does not
  reassign authorship of Samuel's original code or claim work for Rojan.

## Individual confirmation

Sign personally after reviewing the final record; signatures are not supplied
by the assistant.

**Colin signature/date:** _____________________

**Rojan signature/date:** _____________________

**Samuel signature/date:** _____________________
