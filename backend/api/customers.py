from fastapi import APIRouter
import pandas as pd

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/")
def get_customers():
    customers = pd.read_csv("data/customers.csv")
    return customers.to_dict(orient="records")


@router.get("/{customer_id}")
def get_customer(customer_id: int):
    customers = pd.read_csv("data/customers.csv")

    customer = customers[
        customers["customer_id"] == customer_id
    ]

    if customer.empty:
        return {"message": "Customer not found"}

    return customer.to_dict(orient="records")[0]