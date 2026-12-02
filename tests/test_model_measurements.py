import json
from unittest.mock import MagicMock
from models.model_factory import ChatModel


def test_generation_limits_and_finish_reason(monkeypatch):
    monkeypatch.setenv('HOSTED_BASE_URL','http://127.0.0.1:11434/v1')
    monkeypatch.setenv('HOSTED_MODEL','test-model')
    monkeypatch.setenv('HOSTED_MAX_TOKENS','512')
    monkeypatch.setenv('HOSTED_TIMEOUT_SECONDS','900')
    response=MagicMock()
    response.__enter__.return_value.read.return_value=json.dumps({'choices':[{'message':{'content':'draft'},'finish_reason':'length'}],'usage':{'completion_tokens':512}}).encode()
    request=MagicMock(return_value=response)
    monkeypatch.setattr('urllib.request.urlopen',request)
    text,usage=ChatModel('HOSTED').complete('system','input')
    assert json.loads(request.call_args.args[0].data)['max_tokens']==512
    assert request.call_args.kwargs['timeout']==900
    assert usage['finish_reason']=='length'
    assert text=='draft'
