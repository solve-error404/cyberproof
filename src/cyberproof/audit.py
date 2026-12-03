"""Conservative HTTP security-header checks; no exploitation or crawling."""
from dataclasses import asdict, dataclass
from urllib.parse import urlparse
from urllib.request import Request, urlopen

@dataclass
class Finding:
    check: str
    status: str
    severity: str
    evidence: str
    recommendation: str

REQUIRED = {
    "strict-transport-security": ("high", "Enable HSTS after confirming HTTPS is fully deployed."),
    "content-security-policy": ("medium", "Define a restrictive Content-Security-Policy."),
    "x-content-type-options": ("low", "Set X-Content-Type-Options: nosniff."),
    "referrer-policy": ("low", "Set a privacy-conscious Referrer-Policy."),
    "permissions-policy": ("low", "Restrict browser features with Permissions-Policy."),
}

def evaluate_headers(headers):
    normalized = {str(k).lower(): str(v) for k, v in headers.items()}
    findings = []
    for name, (severity, recommendation) in REQUIRED.items():
        value = normalized.get(name)
        findings.append(Finding(name, "present" if value else "missing", "info" if value else severity,
                                value or "Header not returned by server", recommendation))
    return findings

def audit_url(url, timeout=8):
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Provide a public HTTPS URL without embedded credentials")
    request = Request(url, headers={"User-Agent": "CyberProof/0.1 (defensive audit)"}, method="GET")
    with urlopen(request, timeout=timeout) as response:
        headers = dict(response.headers.items())
        status_code = response.status
        final_url = response.geturl()
    if urlparse(final_url).scheme != "https":
        raise ValueError("Redirect left HTTPS; audit stopped")
    return {"target": url, "final_url": final_url, "http_status": status_code,
            "findings": [asdict(x) for x in evaluate_headers(headers)],
            "limitations": ["Checks response headers only; not a penetration test.",
                            "A missing header is a signal for review, not proof of exploitability."]}
