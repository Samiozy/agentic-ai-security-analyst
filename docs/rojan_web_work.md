# Rojan — web validation and evaluation (December 4, 2026)

Developed with AI coding assistance; Rojan ran the tests, local Docker lab and model experiments. Review this draft before signing.

The three web scanners now distinguish unsuccessful responses from verified header or method observations, and robots.txt requires HTTP 200 and text/plain. Three RFC-based KB entries cover inconclusive outcomes. The local suite increased from 77 to 88 passing tests (11 new regression cases). Juice Shop was published only on 127.0.0.1:3000. The live scan reproduced two low-severity header omissions (CSP and Referrer-Policy), OPTIONS HTTP 204 without Allow, and robots.txt HTTP 200 with Disallow: /ftp. Neither the latter directive nor the OPTIONS result establishes a vulnerability.

## Retrieval relevance

Baseline bbb705a; identical four live observations and current lexical retrieval algorithm.
| Observation | Before | After |
|---|---:|---:|
| CSP | 1/3 | 1/3 |
| Referrer-Policy | 2/3 | 2/3 |
| OPTIONS | 1/1 | 1/2 |
| robots.txt | 2/3 | 2/3 |
| Total | 6/10 (60%) | 6/11 (54.55%) |

Each observation retained at least one relevant candidate. The new failure-context guidance was not applicable to these successful responses and added an irrelevant OPTIONS candidate. This is a distinct baseline from Samuel's earlier review. Candidate judgments are an AI-assisted draft for personal confirmation.

## Qwen2.5:7b via local Ollama

| Stage | Input tokens | Output tokens | Total | Seconds excluding approval | Findings |
|---|---:|---:|---:|---:|---:|
| Chain | 532 | 78 | 610 | 1.45 | 4 |
| RAG | 2255 | 263 | 2518 | 7.00 | 4 |
| Agent | 1519 | 312 | 1831 | 6.64 | 2 |

All responses ended normally. Agent totals include proposal and analysis; elapsed time 113.58 s including 106.94 s approval wait. Agent was limited to one header check, so inputs differ. Chain misstated OPTIONS as advertised. RAG correctly noted no advertised methods but mischaracterized robots.txt as access restriction and omitted explicit source citations. Agent selected the correct approved tool and target and reproduced both headers, but introduced an unsupported HSTS finding from retrieval. No applicable CVE was established. Completion and authorization are distinct from factual accuracy.

Paid API runs by Samuel in the team report are separate experiments, not Rojan's own. No individual paid run is claimed here. Local token counts do not establish hardware cost. The raw evidence is preserved under results/rojan; reviewed data is separate.
