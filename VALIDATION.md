# Phase 3.3 v1.2 regression validation
Python interpreter: 3.12.16
Local pytest exit: 0

.............                                                            [100%]
=============================== warnings summary ===============================
../../../opt/pyvenv/lib/python3.12/site-packages/anyio/pytest_plugin.py:14
  /opt/pyvenv/lib/python3.12/site-packages/anyio/pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
13 passed, 1 warning in 10.40s


Pending: clean Python 3.11-3.13 on Windows/macOS/Linux, remote CI, dependency resolution, signed tags, GitHub release, canonical Nexus data and Chapter 4 golden baseline.
