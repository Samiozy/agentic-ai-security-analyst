# Colin's service-side report material

Draft for the shared report; Colin must review and add his own reflection.

## Scope and observed findings

The service side uses a real FTP teaching server in Docker on Colin's computer.
Docker publishes only 127.0.0.1:2121. The container runs as a non-root user with a
read-only root filesystem and temporary synthetic public files. This deliberately
simple configuration allows anonymous login and does not represent an identified
vulnerable software release. Three separate typed approvals preceded collection.

| Observation | Actual evidence | Interpretation and mapping |
|---|---|---|
| Reachable TCP service | TCP connect to 127.0.0.1:2121 succeeded | Inventory only; no demonstrated CWE/CVE. |
| Anonymous FTP accepted | 230 Login successful. | Intentional configuration in this lab; no verified weakness. Review against access policy before assigning a weakness category. |
| Service greeting | 220 Colin local FTP teaching lab (synthetic data) | Service identification evidence, not proof of sensitive disclosure or a vulnerable version. |

These findings are stored in the committed 20261130T212402209613Z-6fd7b92f run.
No directory listing, file transfer, exploit, or password guessing was performed.
The scanner labels accepted anonymous login medium by default; that label is not
an adjudicated risk rating. A successful login cannot demonstrate unrestricted
file access. RFC 2577 section 9 distinguishes public anonymous FTP from dangerous
file access configurations: https://www.rfc-editor.org/rfc/rfc2577.txt.

## Toolkit and brakes

The port scanner echoes TCP connection enumeration. It validates every requested
port before opening any socket and caps a request at twelve ports. The banner
scanner echoes service fingerprinting but reads only a bounded unsolicited
message. The FTP scanner echoes anonymous-login enumeration and reports refused
logins separately from connection failures. All three are exposed as MCP tools.

The allowlist is enforced before scanner network operations. The interactive
runner pauses for APPROVE before each action, and MCP calls require a single-use
action-bound token. The agent generates a proposal; after approval, only the
returned evidence enters the RAG reporting step. A generated report is not
permission for another action. An out-of-scope scanner invocation was rejected
before connecting; the saved refusal is in results/reports/service_scope_refusal.json.
Colin also supplied DENY to the separate interactive banner-read demonstration;
its saved outcome records rejected and scanner_called=false in
results/reports/service_approval_demo.json.

## Knowledge base and evaluation limits

The added service guidance explains that reachability and banners are not CVE
proof, distinguishes accepted/denied/unavailable FTP outcomes, and points to an
original RFC and NIST guidance. Source inspection corrected an erroneous RFC
section reference from section 5 to section 9 before the main RAG experiment.

The before/after retrieval comparison uses fixed recorded findings and the KB at
commit a24b87c as its baseline. Candidate matches exist for all three findings
both before and after expansion. That is 3/3 candidate availability, not 100%
verified grounding. The review table deliberately leaves verified coverage unset
until Colin checks the evidence and source support himself.

## Model experiments

A preliminary real llama3.2:1b Chain run took 63.442 seconds and returned 630
completion tokens. It called an open port a confirmed vulnerability and asserted
that port-scan output was missing despite the supplied evidence. Those statements
are unsupported. This pilot is evidence of a failure, not the final hosted-model
comparison. Its archived raw output is preserved unchanged.

The qwen2.5:14b Chain run completed in 369.434 seconds with 359 prompt tokens
and 512 completion tokens. Its finish reason was length, so the report is
truncated and must not be presented as a complete answer. It correctly described
the open port as informational, but repeated a medium-risk framing for anonymous
access without establishing an unintended permission. These are assistant review
notes pending Colin's own verification. The RAG run took 669.558 seconds with 1,531 prompt tokens and 512 completion
tokens. It also ended with finish reason length. It cited relevant KB sections
and treated the open port as inventory, but did not finish all three findings.
Neither bounded 14B output should be described as a complete final analyst report.
The agent proposed grab_banner for 127.0.0.1:2121, paused for Colin's typed
APPROVE, executed the MCP tool, and received the expected synthetic greeting.
Its proposal used 46 completion tokens and finished normally. The grounded
analysis used 512 completion tokens and was truncated. The generated text
correctly treated the greeting as informational and rejected an irrelevant
Telnet retrieval candidate. Total agent workflow time was 781.377 seconds,
including the human approval wait; this is not inference-only latency.
A follow-up experiment should request concise per-finding answers or increase
the token budget, retaining these original failures for comparison.
The machine reports an Intel Core Ultra 7 155U and approximately 23 GiB RAM;
no NVIDIA GPU was detected. This is a local fallback rather than Jetstream2.
Ollama reports the 14B model running entirely on CPU with approximately 9.9 GB
resident model allocation. The 14B download is about 9 GB; with roughly 11 GiB
available RAM before loading, it was selected as the practical larger local
model for this session. A 32B model was not tested.
There is no paid API key, so no paid-model output, price, or comparison result may
be claimed. Local generation has hardware/energy costs even without an API bill.

## Reflection prompts for Colin

Explain why an intentionally public anonymous service should not automatically
receive a vulnerability label. Describe how you caught the unsupported pilot
claims and the incorrect source section. Explain the difference between a
retrieved match and a verified claim, and demonstrate the approval gate yourself.
Add your own reflection after reviewing and running the notebook; this draft
must not be presented as a completed personal reflection or signed statement.
