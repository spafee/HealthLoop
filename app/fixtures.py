"""Explicitly fictional examples — never user health information."""
OBSERVATIONS = [
    {"code": "LDL_C", "date": "2022-10-01", "value": 3.1, "unit": "mmol/L", "source_id": "synthetic-2022", "verified": True},
    {"code": "LDL_C", "date": "2023-10-01", "value": 3.3, "unit": "mmol/L", "source_id": "synthetic-2023", "verified": True},
    {"code": "LDL_C", "date": "2024-10-01", "value": 3.2, "unit": "mmol/L", "source_id": "synthetic-2024", "verified": True},
    {"code": "LDL_C", "date": "2025-10-01", "value": 3.0, "unit": "mmol/L", "source_id": "synthetic-2025", "verified": True},
    {"code": "HDL_C", "date": "2025-10-01", "value": 1.4, "unit": "mmol/L", "source_id": "synthetic-2025", "verified": True}
]
TASKS = [{"title": "Bring previous reports to clinician", "status": "demo", "physician_confirmed": True}]
REFERRALS = [{"specialty": "General medicine", "source": "fictional example only", "bookable": False}]
