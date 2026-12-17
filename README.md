# HealthLoop

Consumer AI medical navigation platform — **evidence first, clinician connected**.

**Status:** V0.1 engineering demo, synthetic data only. Not a clinical AI, medical device, approved diagnostic service, or prescription tool.

## Product
- B2C longitudinal medical records and traceable laboratory trends
- Evidence-backed medical information and clinician-ready history summaries
- Future regulated tracks: AI-assisted diagnostic support, imaging analysis, calibrated disease risk and clinician-reviewed treatment support
- Neutral doctor/hospital navigation with patient consent
- Free entry, low-cost document services, optional separately billed clinical services

## Run
Requires Python 3.11+; no external packages.

```bash
python3 -m app.server
# http://127.0.0.1:8765
```

## Verify
```bash
python3 -m unittest discover -s tests -v
python3 -m compileall -q app
```

## Routes
- `GET /api/health`
- `GET /api/demo/observations`
- `GET /api/demo/tasks`
- `GET /api/demo/referrals`
- `POST /api/demo/compare` with `{"code":"LDL_C"}`

All data are **fictional**. No real upload, login, medical inference, external integration, booking or prescription actions. Do not upload real medical reports to this demo.

## Codex
Open the GitHub checkout as a separate Codex project. Read `AGENTS.md` and `docs/ROADMAP.md`. Implement HL-001 through HL-003 in small feature branches with tests and PRs. Do not modify GTraderPlatform.

## Public repository rules
Never commit health information, credentials, private customer information, patient uploads or secrets. Do not promote synthetic outputs as real clinical evidence.
