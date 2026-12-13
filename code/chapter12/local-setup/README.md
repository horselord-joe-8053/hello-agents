# Chapter 12 local checks

Run from this directory with uv and Python 3.12.

    uv venv --python 3.12
    uv pip sync requirements.lock
    uv pip check
    .venv/bin/python smoke.py

The lock captures the tested environment. The direct dependency in requirements.in selects 0.2.9 to resolve the older evaluation extra's conflicting NumPy constraints. The smoke test exercises BFCL and GAIA metrics and adapts scripted judge output locally. Live grading, the unmodified judge example and full benchmarks remain unverified.
