import pandas as pd


def generate_entitlements():
    customers = pd.read_csv("data/customers.csv")
    benefits = pd.read_csv("data/benefit_catalog.csv")

    entitlements = customers.merge(
        benefits,
        on="card_type",
        how="left"
    )

    entitlements = entitlements[[
        "customer_id",
        "name",
        "card_type",
        "benefit_name",
        "category",
        "annual_limit",
        "benefit_type"
    ]]

    entitlements.to_csv(
        "data/customer_entitlements.csv",
        index=False
    )

    print(entitlements.head())

    print(f"\nTotal Entitlements: {len(entitlements)}")


if __name__ == "__main__":
    generate_entitlements()