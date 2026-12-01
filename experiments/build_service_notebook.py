"""Execute a side-specific evidence notebook without replaying scans or approvals."""
from pathlib import Path
import sys
import nbformat
from nbclient import NotebookClient

ROOT=Path(__file__).resolve().parents[1]
n=nbformat.v4.new_notebook()
n.metadata['kernelspec']={'name':'colin-service','display_name':'Python 3','language':'python'}
n.cells=[nbformat.v4.new_markdown_cell('''# Colin — service evidence and local model experiments

This notebook **loads saved real outputs**. It does not replay scanner actions or
pretend approvals were typed inside notebook cells. The original collection had
three separate user approvals in Codex. Remaining approval demonstrations and
model runs retain their own artifacts. Paid API work and personal claim review
remain incomplete until explicitly recorded. Synthetic lab contents are clearly
identified; the network observations themselves are real.'''),nbformat.v4.new_code_cell('''from pathlib import Path
import json
ROOT=Path.cwd()
assert (ROOT/'cli.py').exists()
def show(relative):
    path=ROOT/relative
    if not path.exists():
        print('PENDING:',relative)
        return
    value=json.loads(path.read_text())
    print(json.dumps(value,indent=2))
''')]
for title,path in [
 ('Three approved service scans','results/service_scans/live_findings.json'),
 ('Actual scope refusal before connecting','results/reports/service_scope_refusal.json'),
 ('Human approval refusal demonstration','results/reports/service_approval_demo.json'),
 ('Local Chain run','results/reports/service_chain_hosted_experiment.json'),
 ('Local RAG run','results/reports/service_rag_hosted_experiment.json'),
 ('Local agent run','results/reports/service_agent_hosted_experiment.json'),
 ('Before/after retrieval and pending human review','results/metrics/service_kb_before_after.json'),
 ('Execution summary and paid-API limitation','results/metrics/service_execution_summary.json')]:
 n.cells += [nbformat.v4.new_markdown_cell('## '+title),nbformat.v4.new_code_cell(f'show({path!r})')]
n.cells += [nbformat.v4.new_markdown_cell('''## Remaining personal work
Inspect every model claim against the scanner evidence and cited source. Complete
the KB review table yourself; candidate matches are not verified coverage.
The paid API comparison is blocked by the absence of a key. Record the video
with your teammates and sign CONTRIBUTIONS.md only after your own review.''')]
NotebookClient(n,timeout=60,resources={'metadata':{'path':str(ROOT)}},kernel_name='colin-service').execute()
nbformat.write(n, ROOT/'notebooks/colin_service_evidence.ipynb')
print('Saved executed evidence notebook')
