from fastapi import FastAPI, HTTPException, status

app = FastAPI()


from models import (
    Client,
    ClientUpdate,
    Employee,
    EmployeeUpdate,
    CreditProduct,
    CreditProductUpdate,
    CreditContract,
    CreditContractUpdate,
    Payment,
    PaymentUpdate,
)

from data import (
    clients,
    employees,
    credit_products,
    credit_contracts,
    payments,
)







@app.get("/clients", response_model=list[Client])
async def get_client() -> list[Client]:
    return list(clients.values())
   

@app.get("/clients/{client_id}", response_model=Client)
async def get_client_by_id(client_id: int) -> Client:

    if client_id in clients:
        return clients[client_id]
    raise HTTPException(status_code=404, detail="Client not found")

@app.post("/clients", response_model=Client, status_code=status.HTTP_201_CREATED)
async def post_clients(client: Client) -> Client:
    if client.id in clients:
        raise HTTPException(status_code=409, detail="Client already exists")
    clients[client.id] = client
    return client

@app.patch("/clients/{client_id}", response_model=Client)
async def patch_client(client_id: int, client_update: ClientUpdate) -> Client:
    if client_id not in clients:
        raise HTTPException(status_code=404, detail="Client not found")

    stored_client = clients[client_id]

    update_data = client_update.model_dump(exclude_unset=True)

    updated_client = stored_client.model_copy(update=update_data)

    clients[client_id] = updated_client

    return updated_client

@app.delete("/clients/{client_id}", status_code=status.HTTP_202_ACCEPTED)
async def delete_client(client_id: int) -> dict:
    if client_id in clients:
        del clients[client_id]
        return {"message": "Client deleted"}
    raise HTTPException(status_code=404, detail="Client not found")



@app.get("/employees", response_model=list[Employee])
async def get_employees() -> list[Employee]:
    return list(employees.values())


@app.get("/employees/{employee_id}", response_model=Employee)
async def get_employee_by_id(employee_id: int) -> Employee:
    if employee_id in employees:
        return employees[employee_id]

    raise HTTPException(status_code=404, detail="Employee not found")


@app.post("/employees", response_model=Employee, status_code=status.HTTP_201_CREATED)
async def post_employee(employee: Employee) -> Employee:
    if employee.id in employees:
        raise HTTPException(status_code=409, detail="Employee already exists")

    employees[employee.id] = employee
    return employee


@app.patch("/employees/{employee_id}", response_model=Employee)
async def patch_employee(employee_id: int, employee_update: EmployeeUpdate) -> Employee:
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")

    stored_employee = employees[employee_id]
    update_data = employee_update.model_dump(exclude_unset=True)
    updated_employee = stored_employee.model_copy(update=update_data)

    employees[employee_id] = updated_employee

    return updated_employee


@app.delete("/employees/{employee_id}", status_code=status.HTTP_202_ACCEPTED)
async def delete_employee(employee_id: int) -> dict:
    if employee_id in employees:
        del employees[employee_id]
        return {"message": "Employee deleted"}

    raise HTTPException(status_code=404, detail="Employee not found")




@app.get("/credit-products", response_model=list[CreditProduct])
async def get_credit_products() -> list[CreditProduct]:
    return list(credit_products.values())


@app.get("/credit-products/{product_id}", response_model=CreditProduct)
async def get_credit_product_by_id(product_id: int) -> CreditProduct:
    if product_id in credit_products:
        return credit_products[product_id]

    raise HTTPException(
        status_code=404,
        detail="Credit product not found"
    )


@app.post(
    "/credit-products",
    response_model=CreditProduct,
    status_code=status.HTTP_201_CREATED
)
async def post_credit_product(product: CreditProduct) -> CreditProduct:
    if product.id in credit_products:
        raise HTTPException(
            status_code=409,
            detail="Credit product already exists"
        )

    credit_products[product.id] = product

    return product


@app.patch(
    "/credit-products/{product_id}",
    response_model=CreditProduct
)
async def patch_credit_product(
    product_id: int,
    product_update: CreditProductUpdate
) -> CreditProduct:

    if product_id not in credit_products:
        raise HTTPException(
            status_code=404,
            detail="Credit product not found"
        )

    stored_product = credit_products[product_id]

    update_data = product_update.model_dump(exclude_unset=True)

    updated_product = stored_product.model_copy(update=update_data)

    credit_products[product_id] = updated_product

    return updated_product


@app.delete(
    "/credit-products/{product_id}",
    status_code=status.HTTP_202_ACCEPTED
)
async def delete_credit_product(product_id: int) -> dict:

    if product_id in credit_products:
        del credit_products[product_id]

        return {"message": "Credit product deleted"}

    raise HTTPException(
        status_code=404,
        detail="Credit product not found"
    )



@app.get("/credit-contracts", response_model=list[CreditContract])
async def get_credit_contracts() -> list[CreditContract]:
    return list(credit_contracts.values())


@app.get("/credit-contracts/{contract_id}", response_model=CreditContract)
async def get_credit_contract_by_id(contract_id: int) -> CreditContract:
    if contract_id in credit_contracts:
        return credit_contracts[contract_id]

    raise HTTPException(status_code=404, detail="Credit contract not found")


@app.post(
    "/credit-contracts",
    response_model=CreditContract,
    status_code=status.HTTP_201_CREATED
)
async def post_credit_contract(contract: CreditContract) -> CreditContract:
    if contract.id in credit_contracts:
        raise HTTPException(status_code=409, detail="Credit contract already exists")

    if contract.client_id not in clients:
        raise HTTPException(status_code=400, detail="Client not found")

    if contract.employee_id not in employees:
        raise HTTPException(status_code=400, detail="Employee not found")

    if contract.credit_product_id not in credit_products:
        raise HTTPException(status_code=400, detail="Credit product not found")

    credit_contracts[contract.id] = contract
    return contract


@app.patch("/credit-contracts/{contract_id}", response_model=CreditContract)
async def patch_credit_contract(
    contract_id: int,
    contract_update: CreditContractUpdate
) -> CreditContract:
    if contract_id not in credit_contracts:
        raise HTTPException(status_code=404, detail="Credit contract not found")

    stored_contract = credit_contracts[contract_id]
    update_data = contract_update.model_dump(exclude_unset=True)

    updated_contract = stored_contract.model_copy(update=update_data)

    if updated_contract.client_id not in clients:
        raise HTTPException(status_code=400, detail="Client not found")

    if updated_contract.employee_id not in employees:
        raise HTTPException(status_code=400, detail="Employee not found")

    if updated_contract.credit_product_id not in credit_products:
        raise HTTPException(status_code=400, detail="Credit product not found")

    credit_contracts[contract_id] = updated_contract
    return updated_contract


@app.delete(
    "/credit-contracts/{contract_id}",
    status_code=status.HTTP_202_ACCEPTED
)
async def delete_credit_contract(contract_id: int) -> dict:
    if contract_id in credit_contracts:
        del credit_contracts[contract_id]
        return {"message": "Credit contract deleted"}

    raise HTTPException(status_code=404, detail="Credit contract not found")




@app.get("/payments", response_model=list[Payment])
async def get_payments() -> list[Payment]:
    return list(payments.values())


@app.get("/payments/{payment_id}", response_model=Payment)
async def get_payment_by_id(payment_id: int) -> Payment:
    if payment_id in payments:
        return payments[payment_id]

    raise HTTPException(status_code=404, detail="Payment not found")


@app.post(
    "/payments",
    response_model=Payment,
    status_code=status.HTTP_201_CREATED
)
async def post_payment(payment: Payment) -> Payment:
    if payment.id in payments:
        raise HTTPException(status_code=409, detail="Payment already exists")

    if payment.credit_contract_id not in credit_contracts:
        raise HTTPException(status_code=400, detail="Credit contract not found")

    payments[payment.id] = payment

    return payment


@app.patch("/payments/{payment_id}", response_model=Payment)
async def patch_payment(
    payment_id: int,
    payment_update: PaymentUpdate
) -> Payment:

    if payment_id not in payments:
        raise HTTPException(status_code=404, detail="Payment not found")

    stored_payment = payments[payment_id]

    update_data = payment_update.model_dump(exclude_unset=True)

    updated_payment = stored_payment.model_copy(update=update_data)

    if updated_payment.credit_contract_id not in credit_contracts:
        raise HTTPException(status_code=400, detail="Credit contract not found")

    payments[payment_id] = updated_payment

    return updated_payment


@app.delete(
    "/payments/{payment_id}",
    status_code=status.HTTP_202_ACCEPTED
)
async def delete_payment(payment_id: int) -> dict:

    if payment_id in payments:
        del payments[payment_id]

        return {"message": "Payment deleted"}

    raise HTTPException(status_code=404, detail="Payment not found")






@app.get("/clients/{client_id}/credit-contracts", response_model=list[CreditContract])
async def get_client_credit_contracts(client_id: int) -> list[CreditContract]:
    if client_id not in clients:
        raise HTTPException(status_code=404, detail="Client not found")

    return [
        contract
        for contract in credit_contracts.values()
        if contract.client_id == client_id
    ]


@app.get("/employees/{employee_id}/credit-contracts", response_model=list[CreditContract])
async def get_employee_credit_contracts(employee_id: int) -> list[CreditContract]:
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")

    return [
        contract
        for contract in credit_contracts.values()
        if contract.employee_id == employee_id
    ]


@app.get("/credit-products/{product_id}/credit-contracts", response_model=list[CreditContract])
async def get_product_credit_contracts(product_id: int) -> list[CreditContract]:
    if product_id not in credit_products:
        raise HTTPException(status_code=404, detail="Credit product not found")

    return [
        contract
        for contract in credit_contracts.values()
        if contract.credit_product_id == product_id
    ]


@app.get("/credit-contracts/{contract_id}/payments", response_model=list[Payment])
async def get_contract_payments(contract_id: int) -> list[Payment]:
    if contract_id not in credit_contracts:
        raise HTTPException(status_code=404, detail="Credit contract not found")

    return [
        payment
        for payment in payments.values()
        if payment.credit_contract_id == contract_id
    ]