"""Check educational trace metadata independently of the randomized test."""
from math import gcd

from analytics.jacobi_trace import jacobi_trace
from analytics.round_explainer import build_round_trace
from core.models import RoundLog
from core.number_theory import jacobi_symbol


def ss_trace(a, n):
    j = jacobi_symbol(a, n)
    v = pow(a, (n - 1) // 2, n)
    return build_round_trace('Solovay-Strassen', n, RoundLog(1, a, '', f'{v} vs {j % n} (J={j})', v == j % n, ''))


def test_long_jacobi_trace_reports_truncation_without_changing_outcome():
    a, n = 259695496911122585, 420196140727489673
    assert gcd(a, n) == 1
    assert jacobi_trace(a, n)[2]
    trace = ss_trace(a, n)
    assert trace.truncated and trace.matches_log
    assert any(s.title == 'Yakobi: qisqartirilgan iz' for s in trace.steps)
    assert sum(s.title.startswith('Yakobi:') for s in trace.steps) == 33


def test_jacobi_supplement_shows_arithmetic_and_negative_residue():
    trace = ss_trace(2, 5)
    step = next(s for s in trace.steps if s.title.startswith('Yakobi: 2'))
    assert '2 = 2^1 × 1' in step.value and 'ishora = -1' in step.value
    assert r'\frac{2}{n}' in step.formula
    assert any('J = -1; J mod n = 4' in s.value for s in trace.steps)
    assert trace.matches_log and trace.computed_pass and not trace.truncated


def test_reciprocity_records_before_after_and_sign():
    trace = ss_trace(3, 7)
    step = next(s for s in trace.steps if s.title.startswith('Yakobi: o'))
    assert 'a = 3; n = 7' in step.value and 'ishora = -1' in step.value
    assert 'yangi a = 1; yangi n = 3' in step.value
    assert trace.matches_log and trace.computed_pass
