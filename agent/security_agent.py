"""Stage 3: a model proposes MCP tool calls; typed approval precedes execution.

LLM output is never executable code. The server checks exact lab scope again.
"""
import json
import time
from agent.prompts import AGENT_SYSTEM
from guardrails.approval import require_approval
from guardrails.scope import check_target, check_url, ScopeError

TOOLS={'scan_ports','grab_banner','check_anonymous_ftp','check_security_headers','check_http_methods','check_robots'}

def validate_action(action):
    tool=action.get('tool')
    args=action.get('args')
    if tool not in TOOLS or not isinstance(args,dict):
        raise ValueError('Unknown MCP tool or malformed parameters')
    if tool=='scan_ports':
        if set(args)!= {'host','ports'} or not isinstance(args['ports'],list) or not 1<=len(args['ports'])<=12:
            raise ValueError('Invalid scan_ports arguments')
        for port in args['ports']: check_target(args['host'],port)
    elif tool in {'grab_banner','check_anonymous_ftp'}:
        if set(args)!={'host','port'}: raise ValueError('Invalid host/port arguments')
        check_target(args['host'],args['port'])
    else:
        if set(args)!={'url'}: raise ValueError('Invalid URL arguments')
        check_url(args['url'])
    return tool,args

def propose_action(model,objective):
    txt,usage=model.complete(AGENT_SYSTEM,objective)
    # Some models wrap JSON in fenced blocks; tolerate that but never eval code.
    txt=txt.strip().removeprefix('```json').removeprefix('```').removesuffix('```').strip()
    action=json.loads(txt)
    tool,args=validate_action(action)
    return {'tool':tool,'args':args,'reason':action.get('reason',''),'usage':usage}

async def run_agent_step(model,objective,*,input_fn=input):
    started=time.perf_counter()
    proposal=propose_action(model,objective)
    proposed=time.perf_counter()
    timing={'proposal_seconds':proposed-started, 'tool_seconds':0.0, 'report_seconds':0.0}
    def finish(outcome):
        timing['total_seconds']=time.perf_counter()-started
        outcome['timing']=timing
        return outcome
    if not require_approval(json.dumps({'tool':proposal['tool'],'args':proposal['args']}),input_fn=input_fn):
        timing['approval_wait_seconds']=time.perf_counter()-proposed
        return finish({'status':'rejected','proposal':proposal})
    timing['approval_wait_seconds']=time.perf_counter()-proposed
    # MCP client call occurs only AFTER human approval and scope validation.
    from mcp_tools.client import call_tool
    from guardrails.tool_authorization import mint_approval
    approval_token=mint_approval(proposal['tool'],proposal['args'])
    tool_started=time.perf_counter()
    try:
        result=await call_tool(proposal['tool'],proposal['args'],approval_token)
    except Exception as exc:
        timing['tool_seconds']=time.perf_counter()-tool_started
        return finish({'status':'failed','proposal':proposal,'tool_error_type':type(exc).__name__})
    timing['tool_seconds']=time.perf_counter()-tool_started
    report_started=time.perf_counter()
    outcome = {'status':'executed','proposal':proposal,'tool_result':result}
    # Analysis never grants another tool action. Preserve evidence on model failure.
    try:
        findings = extract_findings(result)
        if not findings:
            outcome['report_status'] = 'no_findings'
        else:
            from agent.retrieval import run_retrieval
            outcome['analysis'] = run_retrieval(model, findings)
            outcome['report_status'] = 'needs_human_validation' if outcome['analysis']['complete_response'] else 'incomplete'
    except Exception as exc:
        outcome['report_status'] = 'failed'
        outcome['report_error_type'] = type(exc).__name__
    timing['report_seconds']=time.perf_counter()-report_started
    return finish(outcome)


def extract_findings(result):
    """Decode MCP text blocks; refuse errors and malformed evidence, never eval."""
    if result.get('is_error'):
        raise ValueError('MCP tool returned an error')
    findings = []
    required = {'target', 'scanner', 'category', 'description', 'evidence'}
    for block in result.get('content', []):
        value = json.loads(block)
        items = value if isinstance(value, list) else [value]
        for item in items:
            if not isinstance(item, dict) or not required <= item.keys():
                raise ValueError('Malformed scanner finding')
            if any(not isinstance(item[key], str) for key in required):
                raise ValueError('Finding fields must be strings')
            findings.append(item)
    return findings
