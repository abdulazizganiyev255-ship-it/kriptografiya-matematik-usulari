"""Check distribution of the dependency-free browser client."""
import pytest
pytest.importorskip('fastapi')
pytest.importorskip('httpx')
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

@pytest.mark.parametrize('path, marker', [('/lab/', 'id="check-form"'), ('/lab/style.css', 'prefers-reduced-motion'), ('/lab/app.js', 'api/')])
def test_lab_assets(path, marker):
    response = client.get(path)
    assert response.status_code == 200
    assert marker in response.text
