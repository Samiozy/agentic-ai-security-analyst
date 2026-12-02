# Colin's reproducible service experiments

Run from the repository root. Each stage saves an archive and a latest-result
copy. No paid API runs are available until an API key/provider is configured in
ignored `.env`. The service findings must already exist.

```bash
.venv/bin/python -m experiments.service_stages --model HOSTED --stage chain
.venv/bin/python -m experiments.service_stages --model HOSTED --stage rag
.venv/bin/python -m experiments.service_stages --model HOSTED --stage agent
.venv/bin/python -m experiments.service_coverage
.venv/bin/python -m experiments.approval_demo
```

The agent and approval demonstration pause for your own typed response. An agent
analyzes the observation it collects; its run is not a same-input comparison
against a full three-finding Chain/RAG report. Its elapsed wall time includes
human waiting. The model and input/KB hashes are recorded; costs and verified
coverage are deliberately unset pending evidence/review. Failed calls are saved,
not substituted with invented results. A `finish_reason` of `length` indicates
a truncated model response and must be reported as such.

For CPU-only local inference, `.env` can set `HOSTED_MAX_TOKENS=512` and
`HOSTED_TIMEOUT_SECONDS=900`. Record the same token cap for API comparisons.
Model files download through Ollama; inference is through local loopback.

Build the executed artifact-viewing notebook:

```bash
.venv/bin/pip install -r experiments/requirements-notebook.txt
.venv/bin/python -m ipykernel install --user --name colin-service --display-name 'Colin service lab'
.venv/bin/python -m experiments.build_service_notebook
```

The notebook loads saved results and identifies missing files as PENDING. It
never silently approves actions or represents imported outputs as new scans.
It is separate from Rojan's shared notebook to avoid overwriting his work.

### Report quality and review exports

New Chain and RAG prompts request one concise paragraph per observation. Reports
retain raw model text and `finish_reason`; `complete_response` is false for a
length cutoff, empty output, or missing finish metadata. A normal stop only proves
that generation ended normally: a reviewer must still check coverage and truth.
Agent reporting propagates incomplete status without losing the original tool result.
No automatic retry runs another scan.

Retrieval now requires two meaningful heading terms or a specific banner, robots,
or Telnet heading match. Generic service words cannot create a match. This lexical
filter reduces irrelevant candidates; it is not verified grounding or semantic search.

Agent timing separates proposal generation, human approval wait, MCP round-trip,
and report processing. Total time includes orchestration overhead. Chain/RAG expose
model report time. Earlier archives lack these measurements and are not backfilled.

Export a draft review worksheet, choosing a fresh output path each time:

```sh
python -m experiments.review_worksheet results/reports/service_rag_hosted_experiment.json results/reviews/rag_review.json
```

The JSON worksheet includes source hash, evidence, retrieved candidates, and draft
paragraphs. Split compound passages into individual claims and fill in claim,
citation, supported, gap, reviewer, and notes. Judgments start as null. Existing
files are never overwritten. This helper supplements the team's evaluation work;
it does not calculate verified coverage or sign off on claims.

GitHub Actions runs tests on Python 3.11 and 3.12 and validates/builds the Docker
lab on pushes to main/colin-dev and pull requests. It needs no model key and does
not launch scans. Local checks do not constitute a successful hosted CI run.
