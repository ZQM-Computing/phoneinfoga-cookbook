#!/usr/bin/env python3
"""Flatten a PhoneInfoga result into a validation record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"number":"+15551234567","valid":True,"country":"US"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"number": data.get("number", ""), "valid": bool(data.get("valid")), "country": data.get("country", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
