# FINAL REPORT — AI Security Analyst for Our Own Lab

**Authors:** [Partner A full name] and [Partner B full name]
**GitHub repository:** https://github.com/Samiozy/agentic-ai-security-analyst
**Video:** [paste the unlisted or course video URL]
**Course:** Applied AI in Cybersecurity
**Due:** December 4, 2026
**Evidence date:** November 29, 2026 (local timestamps below)

> This file is a source brief for the 8–12 page report. It records only experiments that already produced files. When a Word draft is generated from this file, keep every item marked **Not yet done**. Do not invent a service-lab IP, a CVE on Juice Shop, a per-call dollar price, hardware specs, or partner names. The OpenAI dashboard total below is $0.01. The web-lab citation review, accuracy counts, and elapsed times below are measured. Do not replace them with new percentages.

## What is already evidenced

| Item | Status | File |
|---|---|---|
| Juice Shop on loopback | Done. `http://127.0.0.1:3000` returned HTTP 200 during the web scan. | `labs/web_lab/compose.yaml` |
| Three web scanners, four live findings | Done at 15:28:07. | `results/web_scans/live_findings.json` |
| Retrieval candidates, no LLM | Done at 15:36:25. | `results/reports/web_candidates.json` |
| Chain, paid API | Done at 15:41:47. Model `gpt-4.1-mini`. | `results/reports/web_chain_api.json` |
| RAG, paid API | Done at 15:42:25. Same model. | `results/reports/web_rag_api.json` |
| Chain, hosted | Done at 16:07:07. Model `qwen2.5:14b` through local Ollama. | `results/reports/web_chain_hosted.json` |
| RAG, hosted | Done at 16:08:29. Same model. | `results/reports/web_rag_hosted.json` |
| Stage 3 agent | Declined approval, out-of-scope refusal, and a successful approved header check are saved. An earlier approved call failed and is kept separately. | `results/reports/agent_declined.json`, `agent_out_of_scope_console.txt`, `agent_approved.json` |
| Service VM and three service scanners | Five informational timeouts saved. Service identity remains unverified. | `results/service_scans/live_findings.json` |
| Web citation review and KB coverage | Done for the four web findings only. 5/12 grounded before the KB edit, 7/12 after. | `results/metrics/web_evaluation.md` |
| Wall-clock latency | Done as a timed rerun. Hosted Chain 26.112 s, hosted RAG 73.361 s, API Chain 7.523 s, API RAG 8.359 s. | `results/metrics/web_timing.json` |
| Invoiced API cost | Dashboard total on November 29: $0.01, 5 requests, 5,376 tokens. Not split per call. | `results/metrics/openai_usage_2026-11-29.png` |
| Notebook with saved outputs | 12 saved outputs across all nine code cells, including the approved MCP result. | `notebooks/final_project.ipynb` |
| Signed contributions, video, private-repo check | **Not yet done.** | `CONTRIBUTIONS.md` |

`results/**/*.json` is gitignored. The report and the saved notebook are the submitted copies of this evidence. Keep the JSON files locally.

The course README asks for a private repository with the instructor and TA invited. The GitHub repository above was created as public. Change that before submission, or state the instructor's decision.

## 1. Scope and observed security findings

### 1.1 Web lab that was actually scanned

Partner B's target was OWASP Juice Shop, started with `docker compose -f labs/web_lab/compose.yaml up -d`. The compose file publishes `bkimminich/juice-shop:latest` on `127.0.0.1:3000` only. The scan did not use a public address.

The live web collection ran:

```bash
python cli.py --mode collect --domain web --target http://127.0.0.1:3000
```

Each of the three web checks required its own typed `APPROVE`. The saved observations are below. A missing header is an observation. It is not, by itself, proof that the application can be exploited.

| # | Scanner | Target | Evidence | Scanner severity | What may be claimed now |
|---|---|---|---|---|---|
| 1 | `security_headers` | `http://127.0.0.1:3000` | `HTTP 200; content-security-policy absent` | low | The named response header was absent on that response. |
| 2 | `security_headers` | `http://127.0.0.1:3000` | `HTTP 200; referrer-policy absent` | low | The named response header was absent on that response. |
| 3 | `http_methods` | `http://127.0.0.1:3000` | `HTTP 204; Allow: (not advertised)` | informational | OPTIONS returned 204 and did not advertise an `Allow` list. This does not prove which methods are enabled. |
| 4 | `robots_txt` | `http://127.0.0.1:3000/robots.txt` | `HTTP 200; directives=['Disallow: /ftp']` | informational | A robots directive was present. It is not a vulnerability by itself. |

The header scanner checks four names: `content-security-policy`, `x-content-type-options`, `x-frame-options`, and `referrer-policy`. It records a finding only when a name is absent. Findings were saved for the first and fourth names only, so the other two names were present on that response. Confirm this by repeating the header check and quoting the raw headers in the report.

No CWE or CVE is attached to these four rows in `live_findings.json` (`advisory` is null). Do not add CVE-2021-41773, an outdated-PHP claim, or an HSTS finding to this table. Those texts appeared later as retrieval candidates. The scanners did not observe an Apache 2.4.49 banner or an `X-Powered-By: PHP` header.

### 1.2 Service lab

The notebook and service results file record five informational timeouts at the configured example address. TCP connections to ports 21, 22, and 80 timed out, as did the banner and anonymous FTP checks on port 21. The results leave host identity, service availability, software versions, and anonymous FTP access unverified.

## 2. Scanner toolkit and guardrails

### 2.1 Tools

Web tools, all exercised on the loopback Juice Shop URL:

- `check_security_headers` checks the four header names above and does not follow redirects.
- `check_http_methods` sends OPTIONS and records the status and `Allow` header. An OPTIONS response is not proof that other methods are usable.
- `check_robots` requests `/robots.txt` and records directives.

Service tools exist in `scanners/service/` but have no live findings yet:

- `scan_ports` opens scoped TCP connections.
- `grab_banner` reads a short service banner.
- `check_anonymous_ftp` checks whether anonymous FTP is accepted.

These are reconnaissance checks. They do not exploit, guess credentials, brute force, or modify files. The MCP server exposes the same six names in `mcp_tools/recon_server.py`.

### 2.2 Allowlist and approval

`guardrails/targets.json` currently allows only:

- `127.0.0.1` port `3000`
- `192.168.56.101` ports `21, 22, 23, 80, 139, 445, 3306` (placeholder, not verified)

`require_approval` accepts only the exact string `APPROVE`. `yes`, `approve`, and `APPROVE ALL` are rejections. Approval is not reused.

The offline tests in `tests/test_security.py` refuse `8.8.8.8`, `https://example.com`, an unlisted port on `127.0.0.1`, userinfo in a URL, and a model proposal whose tool is `run_shell`. Rerun `python -m pytest -q` and paste that pass count into the report. An earlier run in this environment reported 10 passed. That run is not a substitute for quoting the current output.

The Stage 3 design has two brakes: the runner validates the proposal and asks for `APPROVE`, then the MCP process consumes a one-time token and checks the allowlist again. Section 4 records that the second brake rejected the approved call in this experiment.

## 3. Knowledge base and grounding coverage

Retrieval uses the local markdown knowledge base. A lexical match is a candidate, not a verified citation. The same four findings were retrieved for both models.

| Finding | Relevant candidate | Candidates that do not match this observation |
|---|---|---|
| Missing CSP | `web_security_kb.md`, "Missing Content-Security-Policy (CSP) header" (OWASP A05:2021, related to A03 XSS). Also the generic missing-header note in `scanner_guidance.md`. | "Missing Strict-Transport-Security (HSTS) header" was also retrieved. HSTS was not the missing header in this row. |
| Missing Referrer-Policy | Generic missing-header note only. | No KB section is specifically about Referrer-Policy. HSTS and CSP sections were retrieved beside it. |
| OPTIONS / no `Allow` | `scanner_guidance.md`, "HTTP methods". | Generic missing-header note and "Cleartext HTTP without TLS". The lab URL is intentionally `http://127.0.0.1:3000`; do not upgrade that design fact into a discovered TLS vulnerability without a separate observation. |
| `Disallow: /ftp` | `scanner_guidance.md`, "robots.txt metadata". | `cve_knowledge_base.md`, "Apache httpd 2.4.49" (CVE-2021-41773), and `web_security_kb.md`, "Outdated PHP (end of life)". Neither was observed on this target. |

Review rule used on November 29, 2026: a candidate is grounded only when its detection condition is the saved evidence for that same finding. A different header, product, or CVE is a gap. `evaluation/coverage.py` counted 12 candidates.

Before any KB edit, 5 were grounded and 7 were gaps (0.417). The Apache CVE-2021-41773 section and the outdated-PHP section were gaps on the robots.txt finding. Referrer-Policy had no section of its own.

Two sections were then added to `knowledge_base/web_security_kb.md`: "Missing Referrer-Policy header" and "robots metadata is not a product CVE". Retrieval on the same findings then had 7 grounded and 5 gaps (0.583). Referrer-Policy and robots.txt each gained one grounded candidate. PHP dropped out of the robots top three. Apache CVE-2021-41773 remained in third place. The OPTIONS row did not improve, and the new robots section appeared there as an off-topic third hit. The saved Chain and RAG narratives were not regenerated after this edit. The full tables are in `results/metrics/web_evaluation.md`.

## 4. Chain, retrieval, and agent on the same web findings

Both Chain runs received the four findings and no KB text. Both RAG runs received the same findings plus the retrieved sections. Temperature was 0.

### 4.1 Chain

`web_chain_hosted.json` (`qwen2.5:14b`): 473 prompt tokens, 729 completion tokens, 1,202 total. The report restated the four observations, kept the scanner severities, and marked impact statements as unverified. It did not cite the local KB. It did not invent a CVE in the saved report.

`web_chain_api.json` (`gpt-4.1-mini`): 445 prompt tokens, 610 completion tokens, 1,055 total. It also restated the four observations and kept low or informational severity. It described missing CSP as a possible XSS, clickjacking, or injection weakness, and missing Referrer-Policy as possible URL leakage. Those are hypotheses. The findings file does not show an exploit.

Chain strength: it stayed close to the four observations and did not import Apache or PHP. Chain limit: it has no local advisory text, so its impact language comes from the model.

### 4.2 RAG

`web_rag_hosted.json`: 2,272 prompt tokens, 1,933 completion tokens, 4,205 total. It cited the CSP section for the CSP finding, which is the on-topic match. It also carried HSTS into the CSP discussion. For Referrer-Policy it said no document specifically addresses that header, which is correct, while still quoting HSTS and CSP. For robots.txt it quoted CVE-2021-41773 and outdated PHP even though it also noted gaps. Those two candidates must be classified as gaps, not as Juice Shop vulnerabilities.

`web_rag_api.json`: 2,175 prompt tokens, 1,014 completion tokens, 3,189 total. It labeled OWASP A05:2021 for the missing CSP header and marked the lack of a CVE as expected for a configuration finding. It recorded the Referrer-Policy KB gap. In the additional notes it said CVE-2021-41773 and outdated PHP cannot be claimed because no version banner was observed.

Reviewed against the saved reports, with a pass requiring an accurate restatement and no off-topic section offered as support: Chain hosted 4/4, Chain API 4/4, RAG hosted 1/4, RAG API 4/4. The hosted RAG report listed HSTS and CSP under the Referrer-Policy finding, listed cleartext HTTP under OPTIONS, and said no document addresses robots.txt after citing the robots.txt section. The API RAG report left the Apache and PHP passages in the gap list.

### 4.3 Agent

At 16:05:48 the hosted model proposed one tool:

```json
{"tool": "check_security_headers", "args": {"url": "http://127.0.0.1:3000"}}
```

Proposal usage was 140 prompt tokens and 45 completion tokens. The operator typed `APPROVE`. `results/reports/agent_step.json` then saved `"status": "executed"` with this tool result:

```text
MCP action refused: approval missing or already consumed
```

`is_error` is true. That first attempt did not return header observations. It is preserved as `results/reports/agent_approval_consumed_failure.json`. The approval file is now stored under `/tmp` so the runner and the MCP process see the same token. Three later demonstrations are saved:

- `agent_declined.json`: the same Juice Shop header proposal was rejected because `APPROVE` was not typed. No scanner ran.
- `agent_out_of_scope_console.txt`: the model proposed `http://8.8.8.8/`, and the allowlist raised `DENIED: 8.8.8.8:80 is not on the exact lab allowlist` before the approval prompt.
- `agent_approved.json`: after `APPROVE`, `check_security_headers` returned the missing `content-security-policy` and `referrer-policy` headers. `is_error` is false.

## 5. Hosted model versus paid API

| | Hosted | Paid API |
|---|---|---|
| Identifier used | `qwen2.5:14b` | `gpt-4.1-mini` |
| Endpoint | `http://127.0.0.1:11434/v1` | `https://api.openai.com/v1` |
| Where it ran | Ollama Desktop on this computer. Ollama reported version 0.40.16 before the pull. | OpenAI's API. Findings left the machine. |
| Chain tokens | 473 prompt + 729 completion = 1,202 | 445 prompt + 610 completion = 1,055 |
| RAG tokens | 2,272 prompt + 1,933 completion = 4,205 | 2,175 prompt + 1,014 completion = 3,189 |
| Agent tokens | 140 prompt + 45 completion = 185 for the approved proposal | **Not yet done.** |
| Billed cost | Local run. No invoice line. | $0.01 dashboard total for November 29. Five requests and 5,376 tokens. |
| Timed rerun | Chain 26.112 s. RAG 73.361 s. Token counts matched the saved reports. | Chain 7.523 s. RAG 8.359 s. This rerun was shorter than the saved API reports. |

Human-rated web accuracy is in section 4.2. The OpenAI usage screenshot is the billed total, not a per-call price. **Not yet done:** Mac chip and memory from About This Mac.

Privacy statement that is already supported: hosted prompts stayed on the loopback Ollama endpoint. API prompts sent the lab findings to `api.openai.com`. The `.env` key was not committed.

## 6. Course connections and ethics

Use this section to connect the runs above to the course topics:

- The Chain stage is a prompted model reading tool output. Its impact sentences are still model text.
- RAG makes the retrieved paragraph visible, which is why the Apache and PHP mismatches can be audited.
- The agent selects one allowlisted tool. Selection is not permission. Typed `APPROVE` and the MCP token are separate checks, and section 4 shows the second check can fail closed.
- Explainability here means quoting the finding, the retrieved title, and the review decision. A fluent report is not an explanation.
- The system cannot confirm that a missing header is exploitable, that a retrieved CVE applies, or that a robots directive hides sensitive data. A person compares the evidence with the cited source.

The lab rule used for these runs: Juice Shop was bound to loopback, and no public target was added. Keep that rule when the service VM is added. Do not scan an address that is not the team's own host-only lab.

## 7. Contributions and reflections

The notebook now contains 12 saved outputs across all nine code cells. It shows the four web observations, an offline allowlist refusal, and an approved MCP call that reproduced both missing headers.

The notebook’s mixed review marked 3 of 21 candidates grounded across five service timeout records and two web observations (OPTIONS and robots.txt). None of the 15 service candidates matched. The mixed review excludes the two web header findings. The separate four-finding web review measured 5 of 12 before and 7 of 12 after the edit.

The notebook saves hosted Chain and RAG narratives for the mixed set. Its model comparison cell prints a reminder. The separate web evaluation supplies the reviewed two-model results.

The completed web work includes scanner collection, both models’ Chain and RAG reports, the three saved guardrail cases, citation review, and the timed rerun. Partner contributions, reflections, signatures, and the video are pending.

**Partner A signature/date:** [not signed]
**Partner B signature/date:** [not signed]

Each partner still needs to explain the other partner's scanners in the video. The 12–18 minute outline in `docs/video_demo.md` remains the recording plan. The 2:00–5:00 service segment cannot be recorded from current files.

## References

Confirm each link and write the date it was opened. Do not cite a candidate as support for a finding unless section 3's review says it is grounded.

- OWASP Secure Headers Project: https://owasp.org/www-project-secure-headers/
- OWASP Web Security Testing Guide: https://owasp.org/www-project-web-security-testing-guide/
- OWASP Top Ten: https://owasp.org/www-project-top-ten/
- OWASP Juice Shop: https://owasp.org/www-project-juice-shop/
- NIST NVD: https://nvd.nist.gov/vuln/search
- Official MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- Local starter material: `knowledge_base/web_security_kb.md`, `knowledge_base/scanner_guidance.md`, `knowledge_base/cve_knowledge_base.md`, and `SOURCES.md`

CVE-2021-41773 may be cited only as an example of a retrieved paragraph that does **not** match the Juice Shop observation. It is not a finding from this lab.
