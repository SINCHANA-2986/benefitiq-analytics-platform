import pandas as pd


def generate_recommendations():
    opportunities = pd.read_csv("data/opportunity_scores.csv")

    recommendations = []

    for _, row in opportunities.iterrows():

        if row["priority"] == "Critical":
            message = (
                f"Urgent: You have ₹{row['benefit_remaining']:.2f} "
                f"remaining under {row['benefit_name']}. "
                "Use this benefit before it expires."
            )

        elif row["priority"] == "High":
            message = (
                f"You still have ₹{row['benefit_remaining']:.2f} "
                f"available for {row['benefit_name']}."
            )

        elif row["priority"] == "Medium":
            message = (
                f"Consider using your {row['benefit_name']} "
                "to maximize your card benefits."
            )

        else:
            message = (
                f"Great job! You're utilizing your "
                f"{row['benefit_name']} effectively."
            )

        recommendations.append({
            "customer_id": row["customer_id"],
            "benefit_name": row["benefit_name"],
            "priority": row["priority"],
            "recommendation": message
        })

    recommendations = pd.DataFrame(recommendations)

    recommendations.to_csv(
        "data/recommendations.csv",
        index=False
    )

    print(recommendations.head())

    print(f"\nTotal Recommendations: {len(recommendations)}")


if __name__ == "__main__":
    generate_recommendations()