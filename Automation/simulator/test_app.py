
from flask.testing import FlaskClient
import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_equipment(client: FlaskClient):
    response = client.get('/api/equipement')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert data[0]['id'] == 101
    assert data[0]['name'] == "flight control unit"
    assert data[0]['type'] == "FCU"
    assert data[0]['status'] == "operational"

@app.get("/api/equipement/<int:equipment_id>")
def test_get_equipment_by_id(client: FlaskClient, equipment_id: int):
    response = client.get('/api/equipement/101')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, dict)
    assert len(data) == 2
    assert data[0]['id'] == 101
    assert data[0]['name'] == "Navigation System"
    assert data[0]['type'] == "NS"
    assert data[0]['status'] == "operational"