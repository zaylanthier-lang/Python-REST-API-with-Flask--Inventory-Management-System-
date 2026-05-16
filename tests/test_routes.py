from app import app
from inventory_data import inventory


def test_get_inventory():
    client = app.test_client()

    response = client.get("/inventory")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_get_inventory_item_success():
    client = app.test_client()

    response = client.get("/inventory/1")

    assert response.status_code == 200
    assert response.get_json()["id"] == 1


def test_get_inventory_item_not_found():
    client = app.test_client()

    response = client.get("/inventory/999")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Item not found"


def test_post_inventory_success(monkeypatch):
    client = app.test_client()

    def fake_fetch_product(barcode):
        return {
            "barcode": barcode,
            "product_name": "Test Product",
            "brands": "Test Brand",
            "ingredients_text": "Test ingredients",
            "nutrition_grade": "a"
        }

    monkeypatch.setattr("app.fetch_product_by_barcode", fake_fetch_product)

    response = client.post("/inventory", json={
        "barcode": "12345",
        "price": 2.99,
        "stock": 10
    })

    assert response.status_code == 201
    assert response.get_json()["product_name"] == "Test Product"


def test_post_inventory_missing_fields():
    client = app.test_client()

    response = client.post("/inventory", json={
        "barcode": "12345"
    })

    assert response.status_code == 400
    assert response.get_json()["error"] == "barcode, price, and stock are required"


def test_patch_inventory_success():
    client = app.test_client()

    response = client.patch("/inventory/1", json={
        "price": 9.99,
        "stock": 5
    })

    assert response.status_code == 200
    assert response.get_json()["price"] == 9.99
    assert response.get_json()["stock"] == 5


def test_patch_inventory_not_found():
    client = app.test_client()

    response = client.patch("/inventory/999", json={
        "price": 9.99
    })

    assert response.status_code == 404
    assert response.get_json()["error"] == "Item not found"


def test_delete_inventory_success():
    client = app.test_client()

    inventory.append({
        "id": 100,
        "barcode": "999",
        "product_name": "Delete Me",
        "brands": "Test",
        "ingredients_text": "Test",
        "nutrition_grade": "c",
        "price": 1.99,
        "stock": 1
    })

    response = client.delete("/inventory/100")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Item deleted successfully"


def test_delete_inventory_not_found():
    client = app.test_client()

    response = client.delete("/inventory/999")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Item not found"


def test_find_product_from_api_success(monkeypatch):
    client = app.test_client()

    def fake_fetch_product(barcode):
        return {
            "barcode": barcode,
            "product_name": "API Product",
            "brands": "API Brand",
            "ingredients_text": "API ingredients",
            "nutrition_grade": "b"
        }

    monkeypatch.setattr("app.fetch_product_by_barcode", fake_fetch_product)

    response = client.get("/api/product/12345")

    assert response.status_code == 200
    assert response.get_json()["product_name"] == "API Product"