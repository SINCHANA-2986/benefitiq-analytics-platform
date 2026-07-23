import pandas as pd


def calculate_utilization():
    entitlements = pd.read_csv("data/customer_entitlements.csv")
    transactions = pd.read_csv("data/transactions.csv")

    spending = (
        transactions
        .groupby(["customer_id", "category"])["amount"]
        .sum()
        .reset_index()
    )

    utilization = entitlements.merge(
        spending,
        on=["customer_id", "category"],
        how="left"
    )

    utilization["amount"] = utilization["amount"].fillna(0)

    utilization["benefit_used"] = utilization[
        ["amount", "annual_limit"]
    ].min(axis=1)

    utilization["benefit_remaining"] = (
        utilization["annual_limit"] -
        utilization["benefit_used"]
    )

    utilization.to_csv(
        "data/benefit_utilization.csv",
        index=False
    )

    print(
        utilization[
            [
                "customer_id",
                "benefit_name",
                "annual_limit",
                "benefit_used",
                "benefit_remaining",
            ]
        ].head()
    )

    print(f"\nTotal Records: {len(utilization)}")


if __name__ == "__main__":
    calculate_utilization()