import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

API_PREFIX = ""  

def test_get_clients():
    response = client.get(f"{API_PREFIX}/clients")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_client_by_id():
    response = client.get(f"{API_PREFIX}/clients/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_client_not_found():
    response = client.get(f"{API_PREFIX}/clients/999")
    assert response.status_code == 404


def test_create_client():
    payload = {
        "id": 100,
        "first_name": "Alex",
        "last_name": "Volkov",
        "phone_number": "+79999999999",
        "email": "alex@example.com",
        "passport": "9999999999",
        "address": "Moscow"
    }

    response = client.post(f"{API_PREFIX}/clients", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] == 100


def test_create_duplicate_client():
    payload = {
        "id": 1,
        "first_name": "Ivan",
        "last_name": "Petrov",
        "phone_number": "+79991234567",
        "email": "ivan.petrov@example.com",
        "passport": "1234567890",
        "address": "Moscow"
    }

    response = client.post(f"{API_PREFIX}/clients", json=payload)
    assert response.status_code == 409


def test_patch_client():
    response = client.patch(
        f"{API_PREFIX}/clients/1",
        json={"phone_number": "+70000000000"}
    )

    assert response.status_code == 200
    assert response.json()["phone_number"] == "+70000000000"


def test_delete_client():
    response = client.delete(f"{API_PREFIX}/clients/100")
    assert response.status_code == 202


def test_get_employees():
    response = client.get(f"{API_PREFIX}/employees")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_employee_by_id():
    response = client.get(f"{API_PREFIX}/employees/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_employee_not_found():
    response = client.get(f"{API_PREFIX}/employees/999")
    assert response.status_code == 404


def test_create_employee():
    payload = {
        "id": 100,
        "first_name": "Nina",
        "last_name": "Orlova",
        "phone_number": "+78888888888",
        "email": "nina.orlova@bank.com",
        "passport": "8888888888",
        "address": "Moscow"
    }

    response = client.post(f"{API_PREFIX}/employees", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] == 100


def test_patch_employee():
    response = client.patch(
        f"{API_PREFIX}/employees/1",
        json={"last_name": "Updated"}
    )

    assert response.status_code == 200
    assert response.json()["last_name"] == "Updated"


def test_delete_employee():
    response = client.delete(f"{API_PREFIX}/employees/100")
    assert response.status_code == 202


def test_get_credit_products():
    response = client.get(f"{API_PREFIX}/credit-products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_credit_product_by_id():
    response = client.get(f"{API_PREFIX}/credit-products/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_create_credit_product():
    payload = {
        "id": 100,
        "name": "Student loan",
        "description": "Loan for students",
        "minimum_amount": "5000.00",
        "minimum_term": 3,
        "interest_rate": "9.50"
    }

    response = client.post(f"{API_PREFIX}/credit-products", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] == 100


def test_patch_credit_product():
    response = client.patch(
        f"{API_PREFIX}/credit-products/1",
        json={"interest_rate": "15.00"}
    )

    assert response.status_code == 200
    assert response.json()["interest_rate"] == "15.00"


def test_delete_credit_product():
    response = client.delete(f"{API_PREFIX}/credit-products/100")
    assert response.status_code == 202


def test_get_credit_contracts():
    response = client.get(f"{API_PREFIX}/credit-contracts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_credit_contract_by_id():
    response = client.get(f"{API_PREFIX}/credit-contracts/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_create_credit_contract():
    payload = {
        "id": 100,
        "date_start": "2024-01-01T10:00:00",
        "date_stop": "2025-01-01T10:00:00",
        "client_id": 1,
        "employee_id": 1,
        "currency": "RUB",
        "amount": "100000.00",
        "credit_product_id": 1
    }

    response = client.post(f"{API_PREFIX}/credit-contracts", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] == 100


def test_create_credit_contract_wrong_client():
    payload = {
        "id": 101,
        "date_start": "2024-01-01T10:00:00",
        "date_stop": "2025-01-01T10:00:00",
        "client_id": 999,
        "employee_id": 1,
        "currency": "RUB",
        "amount": "100000.00",
        "credit_product_id": 1
    }

    response = client.post(f"{API_PREFIX}/credit-contracts", json=payload)
    assert response.status_code == 400


def test_patch_credit_contract():
    response = client.patch(
        f"{API_PREFIX}/credit-contracts/1",
        json={"amount": "300000.00"}
    )

    assert response.status_code == 200
    assert response.json()["amount"] == "300000.00"


def test_delete_credit_contract():
    response = client.delete(f"{API_PREFIX}/credit-contracts/100")
    assert response.status_code == 202


def test_get_payments():
    response = client.get(f"{API_PREFIX}/payments")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_payment_by_id():
    response = client.get(f"{API_PREFIX}/payments/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_create_payment():
    payload = {
        "id": 100,
        "is_overdue": False,
        "payment_date": "2024-04-15T10:00:00",
        "credit_contract_id": 1
    }

    response = client.post(f"{API_PREFIX}/payments", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] == 100


def test_create_payment_wrong_contract():
    payload = {
        "id": 101,
        "is_overdue": False,
        "payment_date": "2024-04-15T10:00:00",
        "credit_contract_id": 999
    }

    response = client.post(f"{API_PREFIX}/payments", json=payload)
    assert response.status_code == 400


def test_patch_payment():
    response = client.patch(
        f"{API_PREFIX}/payments/1",
        json={"is_overdue": True}
    )

    assert response.status_code == 200
    assert response.json()["is_overdue"] is True


def test_delete_payment():
    response = client.delete(f"{API_PREFIX}/payments/100")
    assert response.status_code == 202


def test_get_client_credit_contracts():
    response = client.get(f"{API_PREFIX}/clients/1/credit-contracts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_employee_credit_contracts():
    response = client.get(f"{API_PREFIX}/employees/1/credit-contracts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_credit_product_contracts():
    response = client.get(f"{API_PREFIX}/credit-products/1/credit-contracts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_contract_payments():
    response = client.get(f"{API_PREFIX}/credit-contracts/1/payments")
    assert response.status_code == 200
    assert isinstance(response.json(), list)