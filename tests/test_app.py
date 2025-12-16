import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import app

def test_health_check():
    response = app.test_client().get('/health')
    assert response.status_code == 200

def test_create_task():
    response = app.test_client().post('/tasks', json={"title": "Test task"})
    assert response.status_code == 201
    assert "id" in response.json

def test_get_tasks():
    # Ensure at least one task exists
    app.test_client().post('/tasks', json={"title": "Another task"})
    response = app.test_client().get('/tasks')
    assert response.status_code == 200
    assert isinstance(response.json, dict)
