from fastapi.testclient import TestClient
from app.main import app, tasks

client = TestClient(app)


def setup_function():
    tasks.clear()


def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "title": "Learn FastAPI",
            "description": "Practice testing"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Learn FastAPI"
    assert data["completed"] is False


def test_empty_title():
    response = client.post(
        "/tasks",
        json={
            "title": "",
            "description": "Invalid task"
        }
    )

    assert response.status_code == 422