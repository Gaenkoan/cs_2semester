from decimal import Decimal
from datetime import datetime

from models import Client, Employee, CreditProduct, CreditContract, Payment

clients = {
    1: Client(
        id=1,
        first_name="Ivan",
        last_name="Petrov",
        phone_number="+79991234567",
        email="ivan.petrov@example.com",
        passport="1234567890",
        address="Moscow, Tverskaya 10"
    ),
    2: Client(
        id=2,
        first_name="Anna",
        last_name="Smirnova",
        phone_number="+79997654321",
        email="anna.smirnova@example.com",
        passport="2345678901",
        address="Saint Petersburg, Nevsky 25"
    ),
    3: Client(
        id=3,
        first_name="Oleg",
        last_name="Sokolov",
        phone_number="+79001234567",
        email="oleg.sokolov@example.com",
        passport="3456789012",
        address=None
    ),
}

employees = {
    1: Employee(
        id=1,
        first_name="Elena",
        last_name="Ivanova",
        phone_number="+79111111111",
        email="elena.ivanova@bank.com",
        passport="4567890123",
        address="Moscow, Bank street 1"
    ),
    2: Employee(
        id=2,
        first_name="Dmitry",
        last_name="Kozlov",
        phone_number="+79222222222",
        email="dmitry.kozlov@bank.com",
        passport="5678901234",
        address="Moscow, Credit avenue 7"
    ),
}

credit_products = {
    1: CreditProduct(
        id=1,
        name="Consumer loan",
        description="Loan for personal expenses",
        minimum_amount=Decimal("10000.00"),
        minimum_term=6,
        interest_rate=Decimal("14.50")
    ),
    2: CreditProduct(
        id=2,
        name="Car loan",
        description="Loan for buying a car",
        minimum_amount=Decimal("100000.00"),
        minimum_term=12,
        interest_rate=Decimal("11.90")
    ),
    3: CreditProduct(
        id=3,
        name="Mortgage",
        description="Long-term housing loan",
        minimum_amount=Decimal("500000.00"),
        minimum_term=60,
        interest_rate=Decimal("8.70")
    ),
}

credit_contracts = {
    1: CreditContract(
        id=1,
        date_start=datetime(2024, 1, 15, 10, 0),
        date_stop=datetime(2026, 1, 15, 10, 0),
        client_id=1,
        employee_id=1,
        currency="RUB",
        amount=Decimal("250000.00"),
        credit_product_id=1
    ),
    2: CreditContract(
        id=2,
        date_start=datetime(2024, 5, 10, 12, 30),
        date_stop=datetime(2029, 5, 10, 12, 30),
        client_id=2,
        employee_id=2,
        currency="RUB",
        amount=Decimal("1200000.00"),
        credit_product_id=2
    ),
    3: CreditContract(
        id=3,
        date_start=datetime(2023, 9, 1, 9, 0),
        date_stop=datetime(2043, 9, 1, 9, 0),
        client_id=3,
        employee_id=1,
        currency="RUB",
        amount=Decimal("5000000.00"),
        credit_product_id=3
    ),
}

payments = {
    1: Payment(
        id=1,
        is_overdue=False,
        payment_date=datetime(2024, 2, 15, 10, 0),
        credit_contract_id=1
    ),
    2: Payment(
        id=2,
        is_overdue=False,
        payment_date=datetime(2024, 3, 15, 10, 0),
        credit_contract_id=1
    ),
    3: Payment(
        id=3,
        is_overdue=True,
        payment_date=datetime(2024, 6, 10, 12, 30),
        credit_contract_id=2
    ),
    4: Payment(
        id=4,
        is_overdue=False,
        payment_date=datetime(2023, 10, 1, 9, 0),
        credit_contract_id=3
    ),
}