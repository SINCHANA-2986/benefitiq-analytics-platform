import pandas as pd

# Load dataset
df = pd.read_csv("data/ml_dataset.csv")

# Percentiles of spending
p50 = df["total_spend"].quantile(0.50)
p75 = df["total_spend"].quantile(0.75)
p90 = df["total_spend"].quantile(0.90)

risk = []

for _, row in df.iterrows():

    spend = row["total_spend"]

    if spend >= p90:
        risk.append("Critical")
    elif spend >= p75:
        risk.append("High")
    elif spend >= p50:
        risk.append("Medium")
    else:
        risk.append("Low")

df["risk_level"] = risk

print("\nRisk Distribution:")
print(df["risk_level"].value_counts())

df.to_csv("data/ml_dataset.csv", index=False)

print("\n✅ risk_level column updated successfully.")