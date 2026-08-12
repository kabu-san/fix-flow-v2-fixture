# FixFlow v2 fixture

Public, credential-free Cloud Run fixture for FixFlow v2 live end-to-end tests.

- `/health` returns 200.
- `/boom` deterministically logs one repairable exception and returns 500.
- `test_app.py` describes the expected repaired behavior and intentionally fails on `main`.

This repository contains no production code, user data, credentials, deployment workflow, or
automatic merge path.
