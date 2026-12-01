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
