"""
Basic security-oriented checks for VigilAI APIs (no exploit payloads).
"""

import pytest

try:
    import httpx
except ImportError:
    httpx = None

ML = "http://localhost:8500"


@pytest.mark.skipif(httpx is None, reason="httpx not installed")
def test_predict_rejects_wrong_feature_count():
    try:
        r = httpx.post(f"{ML}/predict", json={"features": [0.0] * 10}, timeout=3)
    except Exception:
        pytest.skip("ML API not running")
    assert r.status_code in (400, 422)


@pytest.mark.skipif(httpx is None, reason="httpx not installed")
def test_health_no_stack_trace_leak_on_404():
    try:
        r = httpx.get(f"{ML}/does-not-exist", timeout=3)
    except Exception:
        pytest.skip("ML API not running")
    assert r.status_code == 404
    body = r.text.lower()
    assert "traceback" not in body
