import pytest
import requests

SERVICES = {
    "api-gateway": 8000,
    "user": 8001,
    "product": 8002,
    "cart": 8003,
    "order": 8004,
    "inventory": 8005,
    "payment": 8006,
}


@pytest.mark.parametrize("name,port", SERVICES.items())
def test_service_repond(name, port):
    r = requests.get(f"http://localhost:{port}/openapi.json", timeout=10)
    assert r.status_code == 200


def test_liste_produits():
    r = requests.get("http://localhost:8002/products", timeout=10)
    assert r.status_code == 200
    assert len(r.json()) > 0


def test_frontend():
    r = requests.get("http://localhost:5500", timeout=10)
    assert r.status_code == 200