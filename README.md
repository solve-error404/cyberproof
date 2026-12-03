# CyberProof

[![Tests](https://github.com/solve-error404/cyberproof/actions/workflows/tests.yml/badge.svg)](https://github.com/solve-error404/cyberproof/actions/workflows/tests.yml)

**Evidence-Based Security Intelligence**  
Building security. Solving problems.  
Created by **Error_404** — GitHub: **solve-error404**.

CyberProof is a conservative, evidence-first HTTPS response-header auditor. It records the observed response, reports which common browser security headers are present or missing, and gives a practical recommendation for each check. It does not exploit targets, crawl sites, or claim that a missing header proves a vulnerability.

## Current release: 0.1.0 MVP

Implemented: HTTPS-only single-URL check, five response-header checks, evidence and severity fields, JSON output, CLI, unit tests, and GitHub Actions test workflow.

Not yet implemented: web dashboard, desktop client, authenticated scans, asset discovery, CVE correlation, PDF/HTML reports, remediation re-checks, and multi-target projects. See `docs/STATUS.md`.

## Kali Linux / Linux setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
pytest -q
```

## Run

```bash
cyberproof https://example.com
cyberproof https://example.com --output report.json
```

Only assess systems you own or have explicit permission to assess. The current MVP makes one HTTPS GET request to the supplied URL.

## Design principles

- Evidence before conclusions; confidence and severity are not interchangeable.
- Missing controls are review signals, not automatic proof of exploitability.
- No exploit payloads, stealth, persistence, or destructive testing.
- Reports must preserve limitations and observed evidence.

## Ownership

Copyright (c) 2026 Error_404 (solve-error404). **All Rights Reserved.** No license is granted to use, copy, modify, distribute, sublicense, or create derivative works from this software without prior written permission. See `LICENSE`.

**Building security. Solving problems.**
