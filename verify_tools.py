#!/usr/bin/env python3
"""Verify presence and minimal usability of required tooling."""

import importlib
import json
import os
import sys
import tempfile

import numpy as np

RESULT: dict[str, dict[str, object]] = {}


def check_import(name: str, attr_checks: list[str] | None = None):
    """Import *name* and optionally verify attributes exist."""
    try:
        module = importlib.import_module(name)
        ok = True
        missing: list[str] = []
        if attr_checks:
            for attr in attr_checks:
                if not hasattr(module, attr):
                    ok = False
                    missing.append(attr)
        RESULT[name] = {
            "ok": ok,
            "version": getattr(module, "__version__", "unknown"),
            "missing": missing,
        }
        return module
    except Exception as exc:  # pragma: no cover - import failure path
        RESULT[name] = {"ok": False, "error": repr(exc)}
        return None


def safe(func, key: str):
    """Run *func* and record any exception under RESULT[key]['smoke']."""
    try:
        func()
        RESULT[key]["smoke"] = "ok"
    except Exception as exc:  # pragma: no cover - smoke failure path
        RESULT[key]["smoke"] = f"fail: {exc}"


# ---------- Core packages with tiny smoke tests ----------
check_import("pyModeS")

pyais = check_import("pyais", attr_checks=["decode"])
try:
    nmea = importlib.import_module("pyais.nmea")
    RESULT.setdefault("pyais", {})
    RESULT["pyais"]["entry_points"] = [
        name for name in dir(nmea) if name.startswith("NMEAMessage")
    ][:1]
except Exception:  # pragma: no cover - best effort
    RESULT.setdefault("pyais", {})

check_import("traffic")

mp = check_import("movingpandas")
if mp:
    try:
        from movingpandas import Trajectory  # noqa: F401

        RESULT["movingpandas"]["has_Trajectory"] = True
    except Exception:  # pragma: no cover - best effort
        RESULT["movingpandas"]["has_Trajectory"] = False

h3_mod = check_import("h3")
if h3_mod:
    def h3_smoke():
        import h3

        if hasattr(h3, "geo_to_h3"):
            idx = h3.geo_to_h3(37.775, -122.418, 9)
        else:
            idx = h3.latlng_to_cell(37.775, -122.418, 9)
        assert isinstance(idx, (int, str))

    safe(h3_smoke, "h3")

scipy = check_import("scipy")
if scipy:
    def scipy_smoke():
        from scipy import signal

        x = np.random.randn(2048)
        f, pxx = signal.welch(x, fs=1024.0)
        assert len(f) == len(pxx)

    safe(scipy_smoke, "scipy")

skrf = check_import("skrf")
if skrf:
    def skrf_smoke():
        import skrf as rf

        s1p = """# Hz S RI R 50
0.0  0.0 0.0
1e9  0.5 0.0
2e9  0.3 0.1
"""
        with tempfile.NamedTemporaryFile("w", suffix=".s1p", delete=False) as tmp:
            tmp.write(s1p)
            path = tmp.name
        ntwk = rf.Network(path)
        os.unlink(path)
        assert ntwk.s.shape[0] > 0

    safe(skrf_smoke, "skrf")

check_import("presidio_analyzer")
check_import("presidio_anonymizer")

# ---------- Optional packages ----------
check_import("gnuradio")
check_import("dsatools")
check_import("cusignal")

CORE = [
    "pyModeS",
    "pyais",
    "traffic",
    "movingpandas",
    "h3",
    "scipy",
    "skrf",
    "presidio_analyzer",
    "presidio_anonymizer",
]
core_ok = all(RESULT.get(name, {}).get("ok") for name in CORE)

print(json.dumps({"core_ok": core_ok, "details": RESULT}, indent=2, ensure_ascii=False))

sys.exit(0 if core_ok else 1)
