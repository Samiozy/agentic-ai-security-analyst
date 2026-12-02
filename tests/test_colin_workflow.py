"""Controlled fixtures and mocked models; these are not submitted model experiments."""
import asyncio
import ftplib
import json
from unittest.mock import AsyncMock, Mock
import pytest
from agent.security_agent import run_agent_step, extract_findings
from agent.run_store import archive_run
from scanners.service.ftp_checker import check_anonymous_ftp
from scanners.service.port_scanner import scan_ports
from schemas.finding import Finding


@pytest.mark.parametrize('error', [OSError('offline'), EOFError(), ftplib.error_temp('421 unavailable')])
def test_ftp_connection_failures_are_observations(monkeypatch, error):
    monkeypatch.setattr(ftplib.FTP, 'connect', Mock(side_effect=error))
    result = check_anonymous_ftp('192.168.56.101', 21)
    assert result[0]['category'] == 'ftp_unavailable'


def test_all_ports_checked_before_any_connection(monkeypatch):
    connect = Mock()
    monkeypatch.setattr('scanners.service.port_scanner.tcp_connect', connect)
    with pytest.raises(ValueError):
        scan_ports('192.168.56.101', [21, 9999])
    connect.assert_not_called()


@pytest.mark.parametrize('ports', [[], [21]*13, '21'])
def test_bounded_port_scan(ports):
    with pytest.raises(ValueError):
        scan_ports('192.168.56.101', ports)


def test_archive_does_not_overwrite(tmp_path):
    first = archive_run(tmp_path, 'reports/service_agent_hosted.json', {'report':'first'})
    second = archive_run(tmp_path, 'reports/service_agent_hosted.json', {'report':'second'})
    assert first != second
    assert json.loads(first.read_text())['report'] == 'first'
    assert json.loads(second.with_name('manifest.json').read_text())['review_status'] == 'unreviewed'


def setup_agent(monkeypatch, result, report_error=False):
    proposal = json.dumps({'tool':'grab_banner','args':{'host':'192.168.56.101','port':21}})
    model = Mock()
    model.complete.side_effect = [(proposal, {}), RuntimeError('offline') if report_error else ('Evidence-grounded draft', {'finish_reason':'stop'})]
    call = AsyncMock(return_value=result)
    monkeypatch.setattr('mcp_tools.client.call_tool', call)
    monkeypatch.setattr('guardrails.tool_authorization.mint_approval', Mock(return_value='test-token'))
    return model, call


def evidence():
    return Finding('192.168.56.101:21','banner_grab','service_banner','Service greeting','220 fixture').to_dict()


def test_denial_prevents_tool_and_reporting(monkeypatch):
    model, call = setup_agent(monkeypatch, {})
    result = asyncio.run(run_agent_step(model, 'lab', input_fn=lambda _: 'DENY'))
    assert result['status'] == 'rejected'
    call.assert_not_awaited()
    assert model.complete.call_count == 1


def test_agent_reports_only_returned_evidence(monkeypatch):
    result = {'is_error':False,'content':[json.dumps([evidence()])]}
    model, call = setup_agent(monkeypatch, result)
    outcome = asyncio.run(run_agent_step(model, 'lab', input_fn=lambda _: 'APPROVE'))
    assert outcome['report_status'] == 'needs_human_validation'
    assert outcome['analysis']['retrieved'][0]['finding'] == evidence()
    assert '220 fixture' in model.complete.call_args.args[1]
    call.assert_awaited_once()


@pytest.mark.parametrize('result', [{'is_error':True,'content':[]}, {'is_error':False,'content':['bad json']}])
def test_tool_errors_do_not_get_reported_as_findings(monkeypatch, result):
    model, call = setup_agent(monkeypatch, result)
    outcome = asyncio.run(run_agent_step(model, 'lab', input_fn=lambda _: 'APPROVE'))
    assert outcome['report_status'] == 'failed'
    assert outcome['tool_result'] == result
    assert model.complete.call_count == 1


def test_reporting_failure_preserves_scan(monkeypatch):
    result = {'is_error':False,'content':[json.dumps(evidence())]}
    model, call = setup_agent(monkeypatch, result, report_error=True)
    outcome = asyncio.run(run_agent_step(model, 'lab', input_fn=lambda _: 'APPROVE'))
    assert outcome['report_status'] == 'failed'
    assert outcome['tool_result'] == result


def test_findings_accept_multiple_mcp_blocks():
    assert len(extract_findings({'content':[json.dumps(evidence()),json.dumps(evidence())]})) == 2


@pytest.mark.parametrize('anonymous,category', [(True,'anonymous_ftp_enabled'),(False,'anonymous_ftp_denied')])
def test_real_ftp_protocol_on_loopback(monkeypatch, tmp_path, anonymous, category):
    """Real stdlib FTP client against a tiny controlled protocol fixture."""
    import socketserver
    import threading
    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            self.wfile.write(b'220 synthetic FTP fixture\r\n')
            while True:
                line = self.rfile.readline(512)
                if not line:
                    return
                command = line.split(b' ',1)[0].strip().upper()
                if command == b'USER':
                    response = b'331 Password required\r\n'
                elif command == b'PASS':
                    response = b'230 Anonymous accepted\r\n' if anonymous else b'530 Anonymous denied\r\n'
                elif command == b'QUIT':
                    self.wfile.write(b'221 Goodbye\r\n')
                    return
                else:
                    response = b'502 Unsupported\r\n'
                self.wfile.write(response)
    with socketserver.TCPServer(('127.0.0.1',0), Handler) as server:
        host, port = server.server_address
        config = tmp_path/'targets.json'
        config.write_text(json.dumps({'targets':[{'ip':host,'ports':[port]}]}))
        monkeypatch.setattr('guardrails.scope.CONFIG',config)
        thread = threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        try:
            assert check_anonymous_ftp(host,port)[0]['category'] == category
        finally:
            server.shutdown()
            thread.join(timeout=2)


def test_out_of_scope_agent_never_requests_approval(monkeypatch):
    model = Mock()
    model.complete.return_value = (json.dumps({'tool':'grab_banner','args':{'host':'8.8.8.8','port':21}}),{})
    approval = Mock()
    call = AsyncMock()
    monkeypatch.setattr('mcp_tools.client.call_tool', call)
    with pytest.raises(ValueError):
        asyncio.run(run_agent_step(model, 'lab', input_fn=approval))
    approval.assert_not_called()
    call.assert_not_awaited()
