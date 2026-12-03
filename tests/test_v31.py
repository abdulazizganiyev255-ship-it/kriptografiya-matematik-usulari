from math import gcd

import pytest

from analytics.jacobi_trace import jacobi_trace
from core.number_theory import jacobi_symbol


def test_jacobi_trace_exhaustive():
    for n in range(1, 202, 2):
        for a in range(-n, 2 * n):
            value, rows, truncated = jacobi_trace(a, n)
            assert value == jacobi_symbol(a, n)
            assert len(rows) <= 32
            assert not truncated
            if gcd(a, n) != 1:
                assert value == 0


def test_jacobi_trace_sign_and_truncation():
    assert jacobi_trace(2, 5)[0] == -1
    assert jacobi_trace(3, 7)[0] == -1
    value, rows, truncated = jacobi_trace(377, 987, limit=1)
    assert value == jacobi_symbol(377, 987)
    assert len(rows) == 1 and truncated


def test_large_round_log_contract():
    pytest.importorskip("fastapi")
    from api.main import RoundModel
    n = "9" * 2048
    record = RoundModel(round_idx=1, witness_a=n, expression=f"{n}/{n}/{n}/{n}/{n}",
                        computed_value=f"{n} vs {n} (J=-1)", passed=False, note=f"{n}/{n}/{n}/{n}/{n}/{n}")
    assert record.witness_a == n


def test_api_returns_jacobi_transformations():
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.testclient import TestClient
    from api.main import app
    from core.models import RoundLog
    from dataclasses import asdict
    log = RoundLog(1, 2, "", "4 vs 4 (J=-1)", True, "")
    response = TestClient(app).post("/api/trace", json={"n": "5", "algorithm": "Solovay-Strassen", "log": asdict(log) | {"witness_a": "2"}})
    assert response.status_code == 200
    assert response.json()["matches_log"]
    assert any(step["title"].startswith("Yakobi: 2") for step in response.json()["steps"])
