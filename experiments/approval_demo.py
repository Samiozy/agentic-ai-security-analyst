"""Interactive refusal evidence: a non-APPROVE response makes no scanner call."""
from cli import save
from guardrails.approval import require_approval
from scanners.service.banner_grabber import grab_banner

if __name__ == '__main__':
    approved = require_approval('Read FTP banner on 127.0.0.1:2121 (type DENY to demonstrate refusal)')
    result = {'status':'executed' if approved else 'rejected','target':'127.0.0.1:2121','scanner_called':approved}
    if approved:
        result['findings'] = grab_banner('127.0.0.1',2121)
    save('reports/service_approval_demo.json',result)
    print(result)
