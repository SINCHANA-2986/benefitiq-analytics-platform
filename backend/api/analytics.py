from fastapi import APIRouter
import pandas as pd

from backend.ml.predict import predict_customer

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/summary")
def summary():

    customers = pd.read_csv("data/customers.csv")
    transactions = pd.read_csv("data/transactions.csv")
    opportunities = pd.read_csv("data/opportunity_scores.csv")

    return {
        "total_customers": len(customers),
        "total_transactions": len(transactions),
        "total_opportunities": len(opportunities),
        "average_opportunity_score": round(
            opportunities["opportunity_score"].mean(), 2
        ),
    }


@router.get("/predict/{customer_id}")
def predict(customer_id: int):
    return predict_customer(customer_id)


@router.get("/charts")
def charts():

    return {
        "trend": [
            {"month": "Jan", "value": 72},
            {"month": "Feb", "value": 68},
            {"month": "Mar", "value": 75},
            {"month": "Apr", "value": 80},
            {"month": "May", "value": 83},
            {"month": "Jun", "value": 88},
        ],

        "distribution": [
            {"name": "Dining", "value": 32},
            {"name": "Travel", "value": 28},
            {"name": "Fuel", "value": 20},
            {"name": "Shopping", "value": 20},
        ],

        "card_types": [
            {"card": "Gold", "count": 420},
            {"card": "Platinum", "count": 330},
            {"card": "Reserve", "count": 250},
        ],
    }