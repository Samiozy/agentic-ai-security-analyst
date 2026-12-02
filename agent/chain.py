"""Stage 1: LLM-only narrative over real, saved scanner evidence."""
import json
import time
from agent.prompts import CHAIN_SYSTEM
from agent.reporting import completion, CONCISE

def run_chain(model, findings):
    started=time.perf_counter()
    text,usage=model.complete(CHAIN_SYSTEM+CONCISE,"Analyze observations:\n"+json.dumps(findings,indent=2))
    return {'stage':'chain','report':text,'usage':usage,'timing':{'report_seconds':time.perf_counter()-started},'findings':findings,**completion(text,usage)}
