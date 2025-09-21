from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app as fastapi_app
from app.database import Base, get_db
import app.models.company  # noqa: F401
import app.models.user  # noqa: F401
import app.models.storage  # noqa: F401
import app.models.item  # noqa: F401
import app.models.history  # noqa: F401


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


fastapi_app.dependency_overrides[get_db] = override_get_db

client = TestClient(fastapi_app)


def test_create_and_list_companies():
    resp = client.post("/api/v1/companies/", json={"name": "Acme"})
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert data["name"] == "Acme"
    assert "idcompany" in data

    resp = client.get("/api/v1/companies/")
    assert resp.status_code == 200
    items = resp.json()
    assert any(c["name"] == "Acme" for c in items)


