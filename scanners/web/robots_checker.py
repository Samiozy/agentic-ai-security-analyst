"""Read only the /robots.txt resource of the allowlisted application."""
from urllib.parse import urlsplit, urlunsplit
from scanners.common import safe_request
from guardrails.scope import check_url
from schemas.finding import Finding

def check_robots(url: str) -> list[dict]:
    check_url(url)
    p=urlsplit(url)
    target=urlunsplit((p.scheme,p.netloc,"/robots.txt","",""))
    res=safe_request(target)
    if res["status"] != 200:
        return [Finding(target,"robots_txt","robots_unverified",
            "Crawler directives not verified: robots.txt did not return HTTP 200",
            f"HTTP {res['status']}").to_dict()]
    content_type=next((v for k,v in res["headers"].items() if k.lower()=="content-type"),"")
    if content_type.split(";")[0].strip().lower() != "text/plain":
        return [Finding(target,"robots_txt","robots_unverified",
            "Crawler directives not verified: response is not text/plain",
            f"HTTP 200; Content-Type: {content_type or '(not advertised)'}").to_dict()]
    disallowed=[s.strip() for s in res['body'].splitlines() if s.lower().strip().startswith('disallow:')]
    return [Finding(target,"robots_txt","robots_metadata",
        "Robots directives discovered; not automatically a vulnerability",
        f"HTTP {res['status']}; directives={disallowed[:15]}").to_dict()]
