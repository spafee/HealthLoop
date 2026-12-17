# HealthLoop — Codex project instructions

## Goal
Build an affordable consumer medical-information, longitudinal evidence and clinician-navigation platform. Later medical AI modules must undergo independent clinical validation and applicable regulatory review before clinical release.

## Workflow
1. Read `docs/PRD.md`, `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, `docs/SAFETY.md`.
2. Use one feature branch per end-to-end vertical slice. Preserve unrelated code.
3. Add deterministic positive/negative tests. Run `python3 -m unittest discover -s tests -v` and `python3 -m compileall -q app`; report actual results.
4. Submit a PR summarizing behavior, evidence, risks, and remaining tasks; do not bypass CI and review gates.
5. Keep source documents immutable relative to AI-derived extracted data; keep provenance, units, time, explicit verification flags and auditability.
6. Never fabricate clinical findings, lab results, doctors, booking slots, risk percentages, diagnoses, doses or medical credentials.

## Safety and public repository boundaries
- All demos and tests must use **synthetic, nonidentifying** information.
- No real patient uploads, medical images, API keys, user tokens, PHI in Git, prompts, logs, screenshots, analytics or CI.
- The current demo is NOT for diagnosis, treatment, triage or medical decisions.
- No autonomous medication change, valid prescription, unsupported image interpretation or unvalidated disease probability.
- Any live clinical/consumer data collection needs consent, authentication, encryption, data rights, security review, incident plan and jurisdiction-specific legal assessment.
- Clinician ranking must be neutral, verified and free of hidden referral-fee influence.

## Done
A feature is done only after scoped tests pass, source lineage is documented, privacy/safety risks are addressed, and changes are ready for review. Never claim production/clinical readiness based on unit tests.
