"""Deterministic, nonclinical comparison of synthetic laboratory observations."""
from datetime import date
from math import isfinite

UNITS = {"LDL_C": "mmol/L", "HDL_C": "mmol/L", "TC": "mmol/L"}
class InvalidObservation(ValueError):
    pass

def validate_observation(obs):
    required = ("code", "date", "unit", "value", "source_id", "verified")
    if not isinstance(obs, dict) or any(k not in obs for k in required):
        raise InvalidObservation("missing required field")
    if obs["code"] not in UNITS:
        raise InvalidObservation("unsupported code")
    if obs["unit"] != UNITS[obs["code"]]:
        raise InvalidObservation("unsupported or incompatible unit")
    if type(obs["value"]) not in (float, int) or not isfinite(obs["value"]) or not 0 <= obs["value"] <= 100:
        raise InvalidObservation("invalid numeric value")
    try:
        date.fromisoformat(obs["date"])
    except (TypeError, ValueError) as exc:
        raise InvalidObservation("invalid date") from exc
    if not isinstance(obs["source_id"], str) or not obs["source_id"].strip():
        raise InvalidObservation("source ID required")
    if type(obs["verified"]) is not bool:
        raise InvalidObservation("verification flag must be boolean")
    return dict(obs)

def compare(observations, code):
    if code not in UNITS:
        raise InvalidObservation("unsupported code")
    valid = [validate_observation(obs) for obs in observations]
    return sorted((obs for obs in valid if obs["code"] == code and obs["verified"]), key=lambda x: x["date"])
