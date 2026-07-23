from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker()

CARD_TYPES = ["Gold", "Platinum", "Reserve"]

CITIES = [
    "Bengaluru",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Chennai",
    "Pune",
    "Kolkata"
]

MERCHANTS = {
    "Dining": ["Starbucks", "McDonald's", "Domino's", "KFC"],
    "Travel": ["IndiGo", "Air India", "MakeMyTrip", "IRCTC"],
    "Fuel": ["Indian Oil", "Shell", "BPCL", "HP"],
    "Shopping": ["Amazon", "Flipkart", "Myntra", "Reliance Digital"],
    "Groceries": ["DMart", "BigBasket", "Blinkit", "Reliance Fresh"],
    "Entertainment": ["BookMyShow", "PVR", "Netflix", "Spotify"]
}


def generate_customers(num_customers=1000):
    customers = []

    for customer_id in range(1, num_customers + 1):
        customers.append({
            "customer_id": customer_id,
            "name": fake.name(),
            "age": random.randint(21, 65),
            "city": random.choice(CITIES),
            "income": random.randint(300000, 3000000),
            "card_type": random.choice(CARD_TYPES),
            "join_date": fake.date_between(start_date="-5y", end_date="today")
        })

    return pd.DataFrame(customers)


def generate_transactions(customers_df, transactions_per_customer=50):
    transactions = []
    transaction_id = 1

    for _, customer in customers_df.iterrows():
        for _ in range(transactions_per_customer):
            category = random.choice(list(MERCHANTS.keys()))
            merchant = random.choice(MERCHANTS[category])

            transactions.append({
                "transaction_id": transaction_id,
                "customer_id": customer["customer_id"],
                "transaction_date": fake.date_between(
                    start_date="-1y",
                    end_date="today"
                ),
                "category": category,
                "merchant": merchant,
                "amount": round(random.uniform(100, 10000), 2)
            })

            transaction_id += 1

    return pd.DataFrame(transactions)


if __name__ == "__main__":

    customers = generate_customers()

    transactions = generate_transactions(customers)

    customers.to_csv("data/customers.csv", index=False)
    transactions.to_csv("data/transactions.csv", index=False)

    print("\nCustomers")
    print(customers.head())

    print("\nTransactions")
    print(transactions.head())

    print(f"\nCustomers: {len(customers)}")
    print(f"Transactions: {len(transactions)}")

    print("\nCSV files saved successfully!")