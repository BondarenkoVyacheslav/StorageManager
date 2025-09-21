def test_user_crud_flow(client):
    # Create company first
    resp = client.post("/api/v1/companies/", json={"name": "Co"})
    assert resp.status_code == 200
    company_id = resp.json()["idcompany"]

    # Create user
    payload = {
        "name": "John",
        "email": "john@example.com",
        "password": "secret",
        "role": "admin",
        "company_idcompany": company_id,
    }
    resp = client.post("/api/v1/users/", json=payload)
    assert resp.status_code == 200, resp.text
    user = resp.json()
    user_id = user["iduser"]
    assert user["company_idcompany"] == company_id

    # Read by id
    resp = client.get(f"/api/v1/users/{user_id}")
    assert resp.status_code == 200

    # Update
    resp = client.put(f"/api/v1/users/{user_id}", json={"name": "Johnny"})
    assert resp.status_code == 200
    assert resp.json()["name"] == "Johnny"

    # List by company
    resp = client.get(f"/api/v1/users/company/{company_id}")
    assert resp.status_code == 200
    assert any(u["iduser"] == user_id for u in resp.json())

    # Delete
    resp = client.delete(f"/api/v1/users/{user_id}")
    assert resp.status_code == 200


