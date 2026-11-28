from fastapi.testclient import TestClient
from main import app
client = TestClient(app)
def test_health():
    assert client.get('/health').status_code == 200
def test_inventory(monkeypatch):
    monkeypatch.setenv('API_TOKEN','test-only')
    headers = {'Authorization':'Bearer test-only'}
    assert client.get('/inventory',headers={'Authorization':'Bearer invalid'}).status_code == 401
    assert client.put('/inventory/R001',json={'name':'Arroz','stock':10},headers=headers).status_code == 200
    assert client.get('/inventory',headers=headers).json()['R001']['stock'] == 10
    assert client.put('/inventory/R001',json={'name':'Arroz','stock':-1},headers=headers).status_code == 422
