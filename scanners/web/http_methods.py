"""Single OPTIONS request; reports Allow header without sending unsafe verbs."""
from scanners.common import safe_request
from schemas.finding import Finding

def check_http_methods(url: str) -> list[dict]:
    resp=safe_request(url,method="OPTIONS")
    allowed=next((v for k,v in resp["headers"].items() if k.lower()=="allow"),"")
    if not 200 <= resp["status"] < 300:
        return [Finding(url,"http_methods","methods_unverified",
            "OPTIONS did not return a successful response; usable methods remain unverified",
            f"HTTP {resp['status']}; Allow: {allowed or '(not advertised)'}").to_dict()]
    return [Finding(url,"http_methods","advertised_http_methods",
        "Server response to OPTIONS (not a proof methods are usable)",
        f"HTTP {resp['status']}; Allow: {allowed or '(not advertised)'}").to_dict()]
