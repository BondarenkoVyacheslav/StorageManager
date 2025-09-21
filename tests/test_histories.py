from datetime import datetime, UTC


def test_histories_create_and_filters(client):
    # Prereqs: company, user, storage, item
    company_id = client.post("/api/v1/companies/", json={"name": "Co"}).json()["idcompany"]
    user_id = client.post(
        "/api/v1/users/",
        json={"name": "U", "email": "u@example.com", "company_idcompany": company_id},
    ).json()["iduser"]
    storage_id = client.post(
        "/api/v1/storages/",
        json={"name": "Main", "company_idcompany": company_id},
    ).json()["idstorage"]
    item_id = client.post(
        "/api/v1/items/",
        json={"name": "Box", "storage_idstorage": storage_id},
    ).json()["iditem"]

    now = datetime.now(UTC).isoformat()

    # Create history
    resp = client.post(
        "/api/v1/histories/",
        json={
            "time": now,
            "user_iduser": user_id,
            "company_idcompany": company_id,
            "storage_idstorage": storage_id,
            "item_iditem": item_id,
        },
    )
    assert resp.status_code == 200, resp.text

    # Filters
    assert client.get(f"/api/v1/histories/user/{user_id}").status_code == 200
    assert client.get(f"/api/v1/histories/company/{company_id}").status_code == 200
    assert client.get(f"/api/v1/histories/item/{item_id}").status_code == 200


