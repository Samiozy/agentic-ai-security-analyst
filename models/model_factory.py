"""Two real OpenAI-compatible backends: self-hosted Jetstream2 and paid API.

No fake outputs: if credentials or model endpoint are missing, fail explicitly.
Host the open-source model with an OpenAI-compatible endpoint (e.g., Ollama
/v1 or vLLM). Keep model settings and keys outside Git.
"""
import json
import os
import urllib.request

class ModelConfigurationError(RuntimeError): pass

class ChatModel:
    def __init__(self, prefix):
        self.url=os.getenv(prefix+"_BASE_URL", "").rstrip("/")
        self.key=os.getenv(prefix+"_API_KEY", "")
        self.model=os.getenv(prefix+"_MODEL", "")
        self.prefix=prefix
        if not self.url or not self.model:
            raise ModelConfigurationError(f"Set {prefix}_BASE_URL and {prefix}_MODEL in .env")
        if not self.url.startswith(("http://127.0.0.1:","http://localhost:","https://")):
            raise ModelConfigurationError("Model endpoints must use HTTPS or local loopback")
    def complete(self, system, user):
        body={"model":self.model,"temperature":0,
            "messages":[{"role":"system","content":system},{"role":"user","content":user}]}
        max_tokens=os.getenv(self.prefix+"_MAX_TOKENS")
        if max_tokens:
            body["max_tokens"]=int(max_tokens)
        payload=json.dumps(body).encode()
        request=urllib.request.Request(self.url+"/chat/completions",data=payload,
            headers={"Content-Type":"application/json",**({"Authorization":"Bearer "+self.key} if self.key else {})})
        with urllib.request.urlopen(request,timeout=float(os.getenv(self.prefix+"_TIMEOUT_SECONDS", "180"))) as r:
            result=json.load(r)
        usage=dict(result.get('usage',{}))
        usage['finish_reason']=result['choices'][0].get('finish_reason')
        return result['choices'][0]['message']['content'],usage

def get_model(name):
    if name not in ('HOSTED','API'):
        raise ValueError("Choose HOSTED or API")
    return ChatModel(name)
