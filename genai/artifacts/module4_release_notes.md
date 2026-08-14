# Module 4 Companion Release Notes

## Version 1.0.0

### Added
- Stress-test data validator (`validate_stress_rows`) with status, latency, and error-rate checks.
- Smoke-check and file-existence helpers for delivery readiness verification.
- Prompt log tracing three GenAI-assisted tasks and their verification outcomes.
- Runbook with setup, run, and troubleshooting sections.

### Changed
- Tightened error_rate validation to reject values outside [0, 1].
- Added explicit status enum check after initial scaffold accepted arbitrary strings.

### Verified
- All stress-test rows pass validation.
- Required artifact files are present and readable.
- Notebook runs top-to-bottom from a clean book root.
