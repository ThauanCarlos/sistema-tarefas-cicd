import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get('/')
    assert response.status_code == 200

def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert b"OK" in response.data

def test_tarefas(client):
    response = client.get('/tarefas')
    assert response.status_code == 200