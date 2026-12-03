from cyberproof.audit import evaluate_headers

def test_missing_headers_are_reported_with_evidence():
    results = evaluate_headers({})
    assert len(results) == 5
    assert all(item.status == "missing" for item in results)
    assert all(item.evidence for item in results)

def test_present_header_is_not_flagged_missing():
    results = evaluate_headers({"Content-Security-Policy": "default-src 'self'"})
    csp = next(x for x in results if x.check == "content-security-policy")
    assert csp.status == "present"
    assert csp.severity == "info"
