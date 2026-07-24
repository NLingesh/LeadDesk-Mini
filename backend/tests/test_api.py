def valid_lead():
    return {"name": "Taylor Morgan", "email": "taylor@example.com", "budget": "$1,000 – $5,000", "message": "We need a more focused lead workflow for our small team."}


def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_login_and_reject_invalid_password(client):
    assert client.post("/api/login", json={"email": "admin@test.local", "password": "TestPassword123!"}).status_code == 200
    assert client.post("/api/login", json={"email": "admin@test.local", "password": "bad-password"}).status_code == 401


def test_create_validate_and_manage_lead(client, auth_headers):
    assert client.post("/api/leads", json={**valid_lead(), "email": "bad"}).status_code == 422
    created = client.post("/api/leads", json=valid_lead())
    assert created.status_code == 201
    lead = created.json()
    assert lead["status"] == "new"
    assert client.get("/api/leads").status_code == 401
    listing = client.get("/api/leads", headers=auth_headers)
    assert listing.json()["total"] == 1
    updated = client.patch(f"/api/leads/{lead['id']}", headers=auth_headers, json={"status": "qualified"})
    assert updated.status_code == 200
    assert updated.json()["status"] == "qualified"
