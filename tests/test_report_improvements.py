import asyncio
import json
from unittest.mock import Mock, AsyncMock
import pytest
from agent.reporting import completion
from agent.retrieval import retrieve
from agent.security_agent import run_agent_step
from experiments.review_worksheet import worksheet


@pytest.mark.parametrize('text,reason,expected', [('draft','length',False),('draft','stop',True),('', 'stop',False),('draft',None,False)])
def test_completion_is_not_truth_verification(text,reason,expected):
    result=completion(text,{'finish_reason':reason})
    assert result['complete_response'] is expected
    assert result['review_status']=='pending_human_review'


def test_banner_retrieval_excludes_telnet():
    docs=retrieve('service banner FTP greeting')
    assert docs
    assert not any('telnet' in d['title'].lower() for d in docs)


def test_generic_words_do_not_create_grounding():
    assert retrieve('service observed scanner finding')==[]


def test_review_keeps_judgments_blank(tmp_path):
    source=tmp_path/'report.json'
    source.write_text('{}')
    output=worksheet({'result':{'report':'First claim.\n\nSecond claim.','usage':{'finish_reason':'length'}}},source)
    assert len(output['rows'])==2
    assert output['complete_response'] is False
    assert all(row['supported'] is None and row['reviewer'] is None for row in output['rows'])


def test_timing_separates_human_wait_and_model(monkeypatch):
    ticks=iter([0,2,12,13])
    monkeypatch.setattr('agent.security_agent.time.perf_counter',lambda:next(ticks))
    model=Mock()
    model.complete.return_value=(json.dumps({'tool':'grab_banner','args':{'host':'192.168.56.101','port':21}}),{})
    call=AsyncMock()
    monkeypatch.setattr('mcp_tools.client.call_tool',call)
    result=asyncio.run(run_agent_step(model,'lab',input_fn=lambda _: 'DENY'))
    assert result['timing']=={'proposal_seconds':2,'approval_wait_seconds':10,'tool_seconds':0.0,'report_seconds':0.0,'total_seconds':13}
    call.assert_not_called()


def test_executed_timing_and_truncated_report(monkeypatch):
    ticks=iter([0,2,12,13,17,18,23,24,25,26])
    monkeypatch.setattr('agent.security_agent.time.perf_counter',lambda:next(ticks))
    proposal=json.dumps({'tool':'grab_banner','args':{'host':'192.168.56.101','port':21}})
    model=Mock()
    model.complete.side_effect=[(proposal,{}),('truncated draft',{'finish_reason':'length'})]
    finding={'target':'192.168.56.101:21','scanner':'banner_grab','category':'service_banner','description':'FTP greeting','evidence':'220 fixture'}
    original={'is_error':False,'content':[json.dumps(finding)]}
    monkeypatch.setattr('mcp_tools.client.call_tool',AsyncMock(return_value=original))
    monkeypatch.setattr('guardrails.tool_authorization.mint_approval',lambda *args:'fixture')
    result=asyncio.run(run_agent_step(model,'lab',input_fn=lambda _: 'APPROVE'))
    assert result['report_status']=='incomplete'
    assert result['tool_result']==original
    assert result['timing']['approval_wait_seconds']==10
    assert result['timing']['tool_seconds']==4
    assert result['timing']['report_seconds']==7


def test_tool_transport_failure_keeps_timing(monkeypatch):
    model=Mock()
    model.complete.return_value=(json.dumps({'tool':'grab_banner','args':{'host':'192.168.56.101','port':21}}),{})
    monkeypatch.setattr('mcp_tools.client.call_tool',AsyncMock(side_effect=RuntimeError('offline')))
    monkeypatch.setattr('guardrails.tool_authorization.mint_approval',lambda *args:'fixture')
    result=asyncio.run(run_agent_step(model,'lab',input_fn=lambda _: 'APPROVE'))
    assert result['status']=='failed'
    assert result['tool_error_type']=='RuntimeError'
    assert result['timing']['report_seconds']==0
    assert model.complete.call_count==1


def test_export_does_not_overwrite_review(tmp_path,monkeypatch):
    from experiments.review_worksheet import main
    source=tmp_path/'source.json'
    output=tmp_path/'review.json'
    source.write_text('{"report":"draft"}')
    output.write_text('human judgments')
    monkeypatch.setattr('sys.argv',['review',str(source),str(output)])
    with pytest.raises(FileExistsError):
        main()
    assert output.read_text()=='human judgments'
