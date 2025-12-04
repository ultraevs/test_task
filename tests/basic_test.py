from fastapi.testclient import TestClient
from app.main import app
import pytest


@pytest.fixture
def client():
    return TestClient(app)


def test_simple_flow(client):
    op1 = client.post("/operators/", json={
        "name": "Op1",
        "is_active": True,
        "max_active_load": 100
    }).json()
    op2 = client.post("/operators/", json={
        "name": "Op2",
        "is_active": True,
        "max_active_load": 100
    }).json()

    src = client.post("/sources/", json={
        "name": "BotA",
        "code": "bot_a"
    }).json()

    client.put(f"/sources/{src['id']}/routing", json={
        "operators": [
            {"operator_id": op1["id"], "weight": 10},
            {"operator_id": op2["id"], "weight": 30}
        ]
    })

    for i in range(20):
        resp = client.post("/contacts/", json={
            "lead_external_id": f"lead-{i}",
            "lead_name": f"Lead {i}",
            "source_code": "bot_a",
            "payload": {"msg": "test"}
        })
        assert resp.status_code == 200
        data = resp.json()
        assert data["operator_id"] in (op1["id"], op2["id"])
