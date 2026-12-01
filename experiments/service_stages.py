"""Run real model stages on fixed service evidence; preserve measurements and errors."""
import argparse
import asyncio
import hashlib
import json
import platform
import os
import time
from pathlib import Path
from agent.chain import run_chain
from agent.retrieval import run_retrieval
from agent.security_agent import run_agent_step
from cli import load_env, save
from models.model_factory import get_model

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', choices=['HOSTED', 'API'], required=True)
    parser.add_argument('--stage', choices=['chain', 'rag', 'agent'], required=True)
    parser.add_argument('--objective', default='Read the service banner on 127.0.0.1 port 2121 using grab_banner. Propose exactly one action.')
    args = parser.parse_args()
    load_env()
    model = get_model(args.model)
    source = ROOT / 'results/service_scans/live_findings.json'
    raw = source.read_bytes()
    findings = json.loads(raw)
    started = time.perf_counter()
    record = {'backend': args.model, 'model_id': model.model, 'stage': args.stage,
              'input_sha256': hashlib.sha256(raw).hexdigest(),
              'python': platform.python_version(), 'cost_usd': None,
              'max_tokens': os.getenv(args.model+'_MAX_TOKENS'),
              'data_destination': 'local loopback Ollama' if model.url.startswith('http://127.0.0.1:11434') else 'configured model endpoint',
              'kb_sha256': {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'knowledge_base').glob('*.md')},
              'cost_note': 'Billing or local resource costs require separate evidence.',
              'claim_review': 'pending_human_review'}
    try:
        if args.stage == 'agent':
            record['objective'] = args.objective
            record['input_note'] = 'Agent analyzes its newly returned finding, not the full fixed collection.'
            record['result'] = asyncio.run(run_agent_step(model, args.objective))
        else:
            record['result'] = (run_chain if args.stage == 'chain' else run_retrieval)(model, findings)
        result=record['result']
        analysis=result.get('analysis',result)
        record['status'] = (result.get('status') if result.get('status') in {'rejected','failed'} else
                            'failed' if result.get('report_status') == 'failed' else
                            'incomplete' if analysis.get('complete_response') is False else 'completed')
    except Exception as exc:
        record['status'] = 'failed'
        record['error_type'] = type(exc).__name__
    record['elapsed_seconds'] = round(time.perf_counter() - started, 3)
    record['timing_note'] = 'Agent wall time includes human approval wait; not inference-only latency.'
    save(f'reports/service_{args.stage}_{args.model.lower()}_experiment.json', record)
    print(json.dumps(record, indent=2))


if __name__ == '__main__':
    main()
