# HealthLoop — Architecture

## Current demo
Python stdlib HTTP API -> pure observation validation/comparison -> hard-coded synthetic fixtures -> static HTML/CSS/JS. Localhost only. No auth, database, real uploads, AI inference, DICOM processing or external healthcare provider calls.

## Target modules
- Identity, patient consent, privacy/retention, export/delete
- Immutable encrypted medical source documents; extracted facts and human verification separated
- Observation, MeasurementDefinition, ImagingStudy, Lesion, Medication, CarePlan, EvidenceLink, Consent, ModelRun
- Time-aware unit/context normalization and longitudinal projection
- Evidence-based model orchestration with uncertainty and abstention
- Licensed specialist imaging/risk integrations; independently evaluated per intended use
- Neutral professional and hospital navigation, user-authorized handoff
- Audit events without sensitive raw payloads

## Invariants
1. AI proposals never overwrite source facts.
2. No incompatible laboratory comparisons or silently fabricated conversion.
3. Nonclinical information is not medical diagnosis.
4. No AI-generated actionable prescription or unsupported patient-specific risk percentage.
5. Clinical modules gated by professional review, clinical validation and applicable regulatory clearance.
6. No hidden payment-based provider ranking.
7. Public repository always contains synthetic data only.
