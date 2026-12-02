# Colin's service implementation and experiment handoff

## Implemented on colin-dev

- Service scan preflight checks all requested ports before the first connection;
  a request is limited to 1–12 ports. This echoes TCP port enumeration.
- Banner scanner records a bounded unsolicited greeting; an empty response does
  not establish an identity. This echoes service/version discovery, without
  claiming a version proves a CVE.
- Anonymous FTP scanner checks login only, and now handles connection/protocol
  failures without the invalid nested exception tuple. This echoes anonymous
  FTP enumeration; no file access is tested.
- A loopback-only FTP teaching lab supports allowed/denied anonymous login.
- The approved MCP agent passes actual returned findings to the RAG reporting
  step. The report is a draft requiring citation and evidence review. Tool or
  model failures preserve the original result and record report status.
- CLI saves append-only run directories under `results/runs/` with UTC metadata
  and an unreviewed manifest. Existing latest-result paths remain for consumers.
  Agent filenames include side and backend. Archives contain potentially private
  observations: inspect before selectively adding to Git.
- Service guidance adds sources and interpretation limits; it does not invent
  CVEs or count retrieval hits as verified coverage.

Samuel's original architecture and scanner implementations remain the baseline.
These additions were implemented with Codex assistance at Colin's request.
Colin must inspect, understand, execute, and review the work before signing.

## Verified live collection

On 2026-11-30, Colin supplied separate typed approvals for the Docker lab port,
anonymous FTP, and banner checks. All completed. Evidence is committed under
`results/runs/20261130T212402209613Z-6fd7b92f/`. Port 2121 was reachable, anonymous
login was accepted, and the synthetic greeting was captured. Anonymous access is
intentional here; the default medium severity is not a verified vulnerability.

## Interactive experiments still required

Local Ollama is now configured as the user-selected hosted fallback. A real
1B Chain pilot is archived, and 14B experiments are being recorded separately.
The paid API comparison is blocked because no API key is available. Automated
tests use mocked models; those tests remain separate from real model results.

1. Follow `labs/service_lab/README.md`. Type each approval yourself and save both
   anonymous-enabled and anonymous-denied runs. Choose one fixed dataset for the
   stage/model comparisons; the latest-result path is what chain/RAG read.
2. Configure `.env` locally using `.env.example`; keep secrets out of Git.
3. Execute all four commands on the same service evidence:

```bash
.venv/bin/python cli.py --mode chain --domain service --model HOSTED
.venv/bin/python cli.py --mode rag --domain service --model HOSTED
.venv/bin/python cli.py --mode chain --domain service --model API
.venv/bin/python cli.py --mode rag --domain service --model API
```

4. Run agent actions for each backend, one approved action per invocation:

```bash
.venv/bin/python cli.py --mode agent --domain service --model HOSTED --objective 'Read the service banner on 127.0.0.1 port 2121'
.venv/bin/python cli.py --mode agent --domain service --model API --objective 'Read the service banner on 127.0.0.1 port 2121'
```

Repeat for port scan and anonymous FTP as needed. The final report uses the same
backend as the proposal and sends the returned evidence and retrieved KB to that
backend; paid API mode therefore transmits those observations to the provider.
The agent does not automatically run another action after analysis.

5. Demonstrate a denied approval and out-of-scope request, preserving outputs in
   Rojan's integrated notebook/video. Never type APPROVE for someone else.
6. Review every claim/source, record real timings, usage/cost, and KB coverage in
   Rojan's evaluation workflow. Keep the same findings and a fixed KB version for
   fair comparisons; use baseline commit `a24b87c` to recover the original KB.
7. Write the service findings and toolkit/report sections using observed results;
   add your own reflection and signatures only after personal review.

## Boundaries

Do not claim the synthetic lab represents a deployed vulnerable FTP product or
that missing/closed ports are vulnerabilities. Keep raw results, human judgments,
and model-generated text distinct. The contribution statement must include work
by Samuel and Rojan; this file documents only Colin's additions, not their work.

## Experiment helpers

See `experiments/README.md` for measured stage runs, the human refusal demo,
before/after retrieval, and the executed `notebooks/colin_service_evidence.ipynb`.
The notebook displays saved evidence; it does not replay scans or approvals.
