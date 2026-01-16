from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_items():
    response = client.get("/items/")
    assert response.status_code == 200
    body = response.json()
    assert "items" in body
    assert "total" in body
    assert isinstance(body["items"], list)


def test_get_item_by_id():
    response = client.get("/items/")
    first_item = response.json()["items"][0]

    item_id = first_item["id"]
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["id"] == item_id


def test_search_items():
    response = client.get("/items/search/?q=lego")
    assert response.status_code == 200
    assert "items" in response.json()
    
def test_predict_condition_ok():
    response = client.post(
        "/items/predict-condition",
        json={
            "id": "TEST123",
            "title": "iPhone nuevo sellado en caja",
            "price": 1200,
            "initial_quantity": 5,
            "available_quantity": 5,
            "category_id": "MLA1055",
            "accepts_mercadopago": True,
            "shipping": {"free_shipping": True},
            "pictures": [{}],
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert "predicted_condition" in body
    assert body["predicted_condition"] in ["new", "used"]
    assert "confidence" in body
    assert 0 <= body["confidence"] <= 1


def test_predict_condition_missing_fields():
    response = client.post(
        "/items/predict-condition",
        json={
            "id": "TEST124",
            "title": "producto incompleto"
        },
    )

    # FastAPI debe rechazar input inválido
    assert response.status_code in (400, 422)