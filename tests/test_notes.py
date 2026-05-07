from sqlmodel import SQLModel, create_engine, Session
from fastapi.testclient import TestClient
from app.main import app
from app.db import get_db
import pytest

DATABASE_URL = "sqlite:///tests.db"
engine = create_engine(DATABASE_URL)

def override_get_db():
    with Session(engine) as session:
        yield session
app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(autouse=True)
def setup_db():
    SQLModel.metadata.create_all(engine)
    yield
    SQLModel.metadata.drop_all(engine)
client = TestClient(app)
def test_create_note():
    response = client.post("/notes", json={"title": "Shopping list", "content": "Buy milk and eggs"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Shopping list"
    assert data["content"] == "Buy milk and eggs"
    assert "id" in data
    assert "created_at" in data
def test_list_notes():
    client.post("/notes", json={"title": "Note 1", "content": "Content 1"})
    client.post("/notes", json={"title": "Note 2", "content": "Content 2"})
    response = client.get("/notes")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
def test_note_not_found():
    response = client.get("/notes/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Note not found."