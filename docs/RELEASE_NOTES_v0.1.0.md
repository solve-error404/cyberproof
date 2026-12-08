# CyberProof 0.1.0 — Initial MVP

**Status:** Release notes prepared. This file does not mean a GitHub Release has been published.

## What is included

- HTTPS-only, single-target response-header audit.
- Redirect validation that prevents the request from silently leaving HTTPS.
- Checks for:
  - Strict-Transport-Security (HSTS)
  - Content-Security-Policy (CSP)
  - X-Content-Type-Options
  - Referrer-Policy
  - Permissions-Policy
- Structured findings with observed evidence, status, severity, and recommendations.
- Command-line interface and JSON report output.
- Automated unit tests and GitHub Actions workflow.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
pytest -q
cyberproof https://example.com
cyberproof https://example.com --output report.json
```

## Scope and safety

Use only against systems you own or are explicitly authorized to assess. The MVP makes one HTTPS GET request to the supplied URL. It is not a penetration-testing framework, does not exploit targets, and does not prove that a missing header is exploitable.

## Known limitations

- One URL per invocation; no project-wide asset discovery or crawling.
- No authenticated assessment.
- No CVE correlation or vulnerability verdict.
- No HTML/PDF report generation.
- No web dashboard or desktop application yet.
- Header presence alone does not establish that a security policy is correctly configured.

## Ownership

Copyright (c) 2026 Error_404 (solve-error404). All Rights Reserved. No license is granted. See `LICENSE`.

**Building security. Solving problems.**
