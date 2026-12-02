"""Summarize recorded execution facts without assigning accuracy or paid costs."""
import json
from pathlib import Path
from cli import save


def main():
    rows=[]
    for stage in ['chain','rag','agent']:
        path=Path(f'results/reports/service_{stage}_hosted_experiment.json')
        if not path.exists():
            rows.append({'backend':'HOSTED','stage':stage,'status':'pending'})
            continue
        data=json.loads(path.read_text())
        result=data.get('result',{})
        usage=result.get('usage',result.get('analysis',{}).get('usage',{}))
        rows.append({'backend':data['backend'],'model':data['model_id'],'stage':stage,
                     'status':data['status'],'elapsed_seconds':data['elapsed_seconds'],
                     'usage':usage,'complete_response':result.get('analysis',result).get('complete_response',usage.get('finish_reason')=='stop'),
                     'timing':result.get('timing'),
                     'accuracy':None,'cost_usd':None,'source':str(path)})
    rows.append({'backend':'API','status':'not_run','reason':'User has no API key','accuracy':None,'cost_usd':None})
    save('metrics/service_execution_summary.json',{'rows':rows,'review_status':'pending_human_review',
        'limits':'Single runs, not a benchmark. Agent timing includes human wait and uses only its newly collected finding. Local hardware cost is unmeasured. No paid comparison is available.'})


if __name__=='__main__':
    main()
