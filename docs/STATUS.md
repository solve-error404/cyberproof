# CyberProof — implementation status

## Implemented in 0.1.0
- HTTPS-only single-target request with redirect scheme validation.
- Checks for HSTS, CSP, X-Content-Type-Options, Referrer-Policy, and Permissions-Policy.
- Finding records include check, status, severity, observed evidence, and recommendation.
- JSON terminal/file output, package metadata, tests, and CI workflow.

## Deliberately not claimed
This is not a vulnerability scanner or penetration-testing framework. It does not identify CVEs, discover assets, crawl links, authenticate, or prove exploitability. A web dashboard, Tauri desktop shell, PDF/HTML report generation, confidence calibration, multi-target scope controls, and fix verification remain roadmap work.

## Next milestones
1. Add explicit scope files and allowlists for authorized multi-target assessments.
2. Add TLS configuration checks and reproducible evidence bundles.
3. Add confidence rationale and false-positive review workflow.
4. Add HTML/PDF exports and post-remediation verification.
5. Build React/TypeScript web UI and Tauri desktop packaging.

## Safety
Use only on systems you own or are authorized to assess. Keep rate limits conservative and obtain written scope approval before expanding beyond a single URL.