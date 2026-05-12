from pydantic import BaseModel, Field, EmailStr, model_validator
from decimal import Decimal
from datetime import datetime


class Client(BaseModel):
    id: int = Field(gt=0)
    first_name: str = Field(min_length=2, max_length=20, description="First name")
    last_name: str = Field(min_length=2, max_length=20, description="Last name")
    phone_number: str | None = Field(default=None, max_length=20, pattern=r"^\+?[0-9]{10,15}$", description="Phone number")
    email: EmailStr | None = Field(default=None, max_length=100, description="Email")
    passport: str = Field(pattern=r"^[0-9]{10}$", description="Passport")
    address: str | None = Field(default=None, max_length=200, description="Address")


class ClientUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=2, max_length=20)
    last_name: str | None = Field(default=None, min_length=2, max_length=20)
    phone_number: str | None = Field(default=None, max_length=20, pattern=r"^\+?[0-9]{10,15}$")
    email: EmailStr | None = Field(default=None, max_length=100)
    passport: str | None = Field(default=None, pattern=r"^[0-9]{10}$")
    address: str | None = Field(default=None, max_length=200)


class Employee(BaseModel):
    id: int = Field(gt=0)
    first_name: str = Field(min_length=2, max_length=20, description="First name")
    last_name: str = Field(min_length=2, max_length=20, description="Last name")
    phone_number: str | None = Field(default=None, max_length=20, pattern=r"^\+?[0-9]{10,15}$", description="Phone number")
    email: EmailStr | None = Field(default=None, max_length=100, description="Email")
    passport: str = Field(pattern=r"^[0-9]{10}$", description="Passport")
    address: str | None = Field(default=None, max_length=200, description="Address")


class EmployeeUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=2, max_length=20)
    last_name: str | None = Field(default=None, min_length=2, max_length=20)
    phone_number: str | None = Field(default=None, max_length=20,pattern=r"^\+?[0-9]{10,15}$")
    email: EmailStr | None = Field(default=None, max_length=100)
    passport: str | None = Field(default=None, pattern=r"^[0-9]{10}$")
    address: str | None = Field(default=None, max_length=200)



class CreditProduct(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=50, description="Name of the credit product")
    description: str | None = Field(default=None, max_length=255, description="Description")
    minimum_amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2, description="Minimum amount")
    minimum_term: int = Field(gt=0, description="Minimum term")
    interest_rate: Decimal = Field(ge=0, max_digits=5, decimal_places=2, description="Interest rate")



class CreditProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=255)
    minimum_amount: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=12,
        decimal_places=2
    )
    minimum_term: int | None = Field(default=None, gt=0)
    interest_rate: Decimal | None = Field(
        default=None,
        ge=0,
        max_digits=5,
        decimal_places=2
    )



class CreditContract(BaseModel):
    id: int = Field(gt=0)
    date_start: datetime = Field(description="Date start")
    date_stop: datetime = Field(description="Date stop")
    client_id: int = Field(gt=0)
    employee_id: int = Field(gt=0)
    currency: str = Field(min_length=3, max_length=3, description="Currency")
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2, description="Amount")
    credit_product_id: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_dates(self):
        if self.date_stop <= self.date_start:
            raise ValueError("date_stop must be later than date_start")
        return self



class CreditContractUpdate(BaseModel):
    date_start: datetime | None = Field(default=None)
    date_stop: datetime | None = Field(default=None)
    client_id: int | None = Field(default=None, gt=0)
    employee_id: int | None = Field(default=None, gt=0)
    currency: str | None = Field(default=None, min_length=3, max_length=3)
    amount: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    credit_product_id: int | None = Field(default=None, gt=0)

    @model_validator(mode="after")
    def validate_dates(self):
        if self.date_start is not None and self.date_stop is not None:
            if self.date_stop <= self.date_start:
                raise ValueError("date_stop must be later than date_start")
        return self


class Payment(BaseModel):
    id: int = Field(gt=0)
    is_overdue: bool = Field(default=False, description="Overdue")
    payment_date: datetime = Field(description="Payment date")
    credit_contract_id: int = Field(gt=0)


class PaymentUpdate(BaseModel):
    is_overdue: bool | None = Field(default=None)
    payment_date: datetime | None = Field(default=None)
    credit_contract_id: int | None = Field(default=None, gt=0)