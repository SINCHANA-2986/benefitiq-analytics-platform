import pandas as pd


def calculate_opportunities():
    utilization = pd.read_csv("data/benefit_utilization.csv")

    utilization["unclaimed_value"] = utilization["benefit_remaining"]

    utilization["utilization_percent"] = (
        utilization["benefit_used"]
        / utilization["annual_limit"]
        * 100
    ).fillna(0).round(2)

    utilization["opportunity_score"] = (
        100 - utilization["utilization_percent"]
    ).clip(0, 100)

    utilization["priority"] = pd.cut(
        utilization["opportunity_score"],
        bins=[-1, 25, 50, 75, 100],
        labels=["Low", "Medium", "High", "Critical"]
    )

    utilization.to_csv(
        "data/opportunity_scores.csv",
        index=False
    )

    print(
        utilization[
            [
                "customer_id",
                "benefit_name",
                "benefit_used",
                "benefit_remaining",
                "utilization_percent",
                "opportunity_score",
                "priority",
            ]
        ].head()
    )

    print(f"\nTotal Opportunities: {len(utilization)}")


if __name__ == "__main__":
    calculate_opportunities()