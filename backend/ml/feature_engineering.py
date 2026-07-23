import pandas as pd


def build_features():

    customers = pd.read_csv("data/customers.csv")
    transactions = pd.read_csv("data/transactions.csv")
    opportunities = pd.read_csv("data/opportunity_scores.csv")

    txn_features = (
        transactions
        .groupby("customer_id")
        .agg(
            total_spend=("amount", "sum"),
            avg_transaction=("amount", "mean"),
            transaction_count=("transaction_id", "count")
        )
        .reset_index()
    )

    customer_features = customers.merge(
        txn_features,
        on="customer_id",
        how="left"
    )

    labels = (
        opportunities
        .groupby("customer_id")["opportunity_score"]
        .mean()
        .reset_index()
    )

    labels["underutilized"] = (
        labels["opportunity_score"] >= 50
    ).astype(int)

    dataset = customer_features.merge(
        labels[["customer_id", "underutilized"]],
        on="customer_id"
    )

    dataset.to_csv(
        "data/ml_dataset.csv",
        index=False
    )

    print(dataset.head())
    print(f"\nDataset Shape: {dataset.shape}")


if __name__ == "__main__":
    build_features()