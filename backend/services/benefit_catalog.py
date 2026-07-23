import pandas as pd

benefits = [
    {
        "benefit_id": 1,
        "card_type": "Gold",
        "benefit_name": "Dining Cashback",
        "category": "Dining",
        "annual_limit": 5000,
        "benefit_type": "Cashback"
    },
    {
        "benefit_id": 2,
        "card_type": "Gold",
        "benefit_name": "Fuel Cashback",
        "category": "Fuel",
        "annual_limit": 3000,
        "benefit_type": "Cashback"
    },
    {
        "benefit_id": 3,
        "card_type": "Platinum",
        "benefit_name": "Travel Credit",
        "category": "Travel",
        "annual_limit": 20000,
        "benefit_type": "Statement Credit"
    },
    {
        "benefit_id": 4,
        "card_type": "Platinum",
        "benefit_name": "Airport Lounge",
        "category": "Travel",
        "annual_limit": 8,
        "benefit_type": "Visits"
    },
    {
        "benefit_id": 5,
        "card_type": "Reserve",
        "benefit_name": "Travel Credit",
        "category": "Travel",
        "annual_limit": 50000,
        "benefit_type": "Statement Credit"
    },
    {
        "benefit_id": 6,
        "card_type": "Reserve",
        "benefit_name": "Airport Lounge",
        "category": "Travel",
        "annual_limit": 999,
        "benefit_type": "Unlimited"
    },
    {
        "benefit_id": 7,
        "card_type": "Reserve",
        "benefit_name": "Purchase Protection",
        "category": "Shopping",
        "annual_limit": 100000,
        "benefit_type": "Insurance"
    }
]

benefit_catalog = pd.DataFrame(benefits)

benefit_catalog.to_csv("data/benefit_catalog.csv", index=False)

print(benefit_catalog)

print("\n✅ benefit_catalog.csv created successfully!")