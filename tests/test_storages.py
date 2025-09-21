def test_storage_crud_flow(client):
    # Prereq: company
    company_id = client.post("/api/v1/companies/", json={"name": "Co"}).json()["idcompany"]

    # Create storage
    payload = {"name": "Main", "description": "Desc", "company_idcompany": company_id}
    resp = client.post("/api/v1/storages/", json=payload)
    assert resp.status_code == 200
    storage = resp.json()
    storage_id = storage["idstorage"]

    # Read by id
    assert client.get(f"/api/v1/storages/{storage_id}").status_code == 200

    # Update
    resp = client.put(f"/api/v1/storages/{storage_id}", json={"description": "Updated"})
    assert resp.status_code == 200
    assert resp.json()["description"] == "Updated"

    # List by company
    resp = client.get(f"/api/v1/storages/company/{company_id}")
    assert resp.status_code == 200
    assert any(s["idstorage"] == storage_id for s in resp.json())

    # Delete
    assert client.delete(f"/api/v1/storages/{storage_id}").status_code == 200


