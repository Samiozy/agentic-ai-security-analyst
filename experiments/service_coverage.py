"""Compare retrieval before/after KB additions; never equate matches with validation."""
import json
from pathlib import Path
import subprocess
from unittest.mock import patch
from agent.retrieval import grounding
from cli import save


def main():
    findings = json.loads(Path('results/service_scans/live_findings.json').read_text())
    baseline = []
    for name in ['cve_knowledge_base.md','web_security_kb.md','scanner_guidance.md']:
        text = subprocess.check_output(['git','show',f'a24b87c:knowledge_base/{name}'], text=True)
        for section in text.split('\n# '):
            chunk = section.strip().lstrip('#').strip()
            if chunk:
                baseline.append({'source':name,'title':chunk.splitlines()[0],'text':chunk})
    with patch('agent.retrieval.read_sections',return_value=baseline):
        before = grounding(findings)
    after = grounding(findings)
    rows = []
    for index, (old,new) in enumerate(zip(before,after)):
        rows.append({'finding_id':index,'category':new['finding']['category'],
                     'before_candidates':old['candidates'], 'after_candidates':new['candidates'],
                     'before_verified_grounded':None, 'after_verified_grounded':None,
                     'reviewer':None,'review_note':'Pending personal source and evidence review'})
    save('metrics/service_kb_before_after.json', {
        'baseline_commit':'a24b87c','total_findings':len(rows),
        'before_candidate_matches':sum(bool(r['before_candidates']) for r in rows),
        'after_candidate_matches':sum(bool(r['after_candidates']) for r in rows),
        'verified_coverage_before':None,'verified_coverage_after':None,
        'note':'Candidate availability is not verified grounding. Complete reviewer fields before claiming coverage.',
        'rows':rows})


if __name__ == '__main__':
    main()
