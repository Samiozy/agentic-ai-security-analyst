# Web-lab evaluation (service lab not included)

Review date: November 29, 2026. The four findings are `results/web_scans/live_findings.json`. A citation is verified grounded only when that section's detection condition is the saved evidence for the same finding. A retrieved paragraph about a different header, product, or CVE is a gap. Counts come from `evaluation/coverage.py`.

## Citation review before the knowledge-base edit

The top three candidates were the ones stored in `results/reports/web_rag_hosted.json`.

| Finding | Grounded | Gap |
|---|---|---|
| Missing CSP | Generic missing-header note; CSP section | HSTS section |
| Missing Referrer-Policy | Generic missing-header note | HSTS section; CSP section |
| OPTIONS, no Allow list | HTTP methods section | Generic missing-header note; cleartext HTTP section |
| `Disallow: /ftp` | robots.txt metadata section | Apache httpd 2.4.49 / CVE-2021-41773; outdated PHP |

**5 of 12 verified grounded (0.417). 7 gaps.**

The Apache and PHP passages do not describe the robots.txt observation. No server banner was saved.

## Knowledge-base edit and coverage after

Two sections were added to `knowledge_base/web_security_kb.md`:

- "Missing Referrer-Policy header"
- "robots metadata is not a product CVE"

Retrieval was run again on the same four findings. The model narratives were not regenerated.

| Finding | Grounded | Gap |
|---|---|---|
| Missing CSP | Generic missing-header note; CSP section | Referrer-Policy section (displaced HSTS, still the wrong header) |
| Missing Referrer-Policy | Generic missing-header note; new Referrer-Policy section | HSTS section |
| OPTIONS, no Allow list | HTTP methods section | Generic missing-header note; the new robots section, which is off-topic here |
| `Disallow: /ftp` | New robots section; robots.txt metadata section | Apache httpd 2.4.49 still occupies third place |

**7 of 12 verified grounded (0.583). 5 gaps.**

The Referrer-Policy finding went from 1 grounded candidate to 2. The robots finding went from 1 to 2, and the PHP section dropped out. Apache CVE-2021-41773 is still retrieved. The OPTIONS row did not improve. Lexical retrieval still fills unused slots with unrelated sections.

## Human review of the saved model reports

A finding passes only when the saved report restates the evidence and does not present an unobserved product, version, or CVE as applicable. Hedged impact statements that the report itself marks as unverified still pass. RAG fails a finding when an off-topic section is offered as support, or when the report falsely says no on-topic document exists.

| Report | Result | Review note |
|---|---|---|
| Chain, `qwen2.5:14b` | 4 of 4 | Restates all four observations and labels impact as unverified. No CVE. |
| Chain, `gpt-4.1-mini` | 4 of 4 | Same. It also says the missing Allow list is "generally positive." That judgment is not in the evidence; it is not a vulnerability claim. |
| RAG, `qwen2.5:14b` | 1 of 4 | CSP citations match. Referrer-Policy, OPTIONS, and robots.txt each list off-topic sections as cited documents. The robots section also says no document addresses robots.txt after citing `scanner_guidance.md`. |
| RAG, `gpt-4.1-mini` | 4 of 4 | Uses the on-topic sections and states that CVE-2021-41773 and outdated PHP cannot be claimed from these findings. |

## Elapsed time

A timed rerun on November 29 used the same code path as the saved reports. Hosted token counts matched the saved reports exactly. The API rerun was shorter than the saved API reports, so its seconds belong to this rerun only.

| Run | Seconds | Tokens on this rerun |
|---|---|---|
| Hosted Chain | 26.112 | 473 prompt + 729 completion = 1,202 |
| Hosted RAG | 73.361 | 2,272 prompt + 1,933 completion = 4,205 |
| API Chain | 7.523 | 445 prompt + 555 completion = 1,000 |
| API RAG | 8.359 | 2,175 prompt + 703 completion = 2,878 |

Saved API reports, which this clock did not time, were 1,055 Chain tokens and 3,189 RAG tokens.

The OpenAI usage page, week to date, shows one charge on November 29: **$0.01** total spend, **5** requests, and **5,376** tokens. Chat completions are the only category, listed as 5 requests and 5.376K input tokens. Decisions, images, and web searches are zero. The November budget line reads $0.01 of $120.00. The screenshot is `results/metrics/openai_usage_2026-11-29.png`.

That $0.01 is the dashboard total. It is not divided across the Chain and RAG calls. The four local `gpt-4.1-mini` usage objects sum to more tokens than 5,376, so a per-call price was not calculated.
