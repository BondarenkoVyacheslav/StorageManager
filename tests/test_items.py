def test_items_crud_and_filters(client):
    # Prereqs: company, storage
    company_id = client.post("/api/v1/companies/", json={"name": "Co"}).json()["idcompany"]
    storage_id = client.post(
        "/api/v1/storages/",
        json={"name": "Main", "company_idcompany": company_id},
    ).json()["idstorage"]

    # Create item
    resp = client.post(
        "/api/v1/items/",
        json={"name": "Box", "description": "Desc", "state": "in_stock", "storage_idstorage": storage_id},
    )
    assert resp.status_code == 200
    item = resp.json()
    item_id = item["iditem"]

    # List by storage
    resp = client.get(f"/api/v1/items/storage/{storage_id}")
    assert resp.status_code == 200
    assert any(i["iditem"] == item_id for i in resp.json())

    # List by state
    resp = client.get("/api/v1/items/state/in_stock")
    assert resp.status_code == 200
    assert any(i["iditem"] == item_id for i in resp.json())

    # Update
    resp = client.put(f"/api/v1/items/{item_id}", json={"state": "sold"})
    assert resp.status_code == 200
    assert resp.json()["state"] == "sold"

    # Delete
    assert client.delete(f"/api/v1/items/{item_id}").status_code == 200


