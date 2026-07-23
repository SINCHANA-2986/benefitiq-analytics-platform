import joblib
import pandas as pd

# Load model and encoders
model = joblib.load("backend/ml/xgboost_model.pkl")
card_encoder = joblib.load("backend/ml/card_encoder.pkl")
risk_encoder = joblib.load("backend/ml/risk_encoder.pkl")


def predict_customer(customer_id: int):

    df = pd.read_csv("data/ml_dataset.csv")

    customer = df[df["customer_id"] == customer_id]

    if customer.empty:
        return {"error": "Customer not found"}

    customer = customer.copy()

    # Encode card type
    customer["card_type"] = card_encoder.transform(customer["card_type"])

    # Select features
    features = customer[
        [
            "age",
            "income",
            "card_type",
            "total_spend",
            "avg_transaction",
        ]
    ]

    # Predict class probabilities
    probabilities = model.predict_proba(features)[0]

    # Predicted class index
    predicted_class = probabilities.argmax()

    # Decode class label
    risk = risk_encoder.inverse_transform([predicted_class])[0]

    # Probability of predicted class
    probability = probabilities[predicted_class]

    return {
        "customer_id": int(customer_id),
        "risk": risk,
        "probability": round(float(probability), 4),
    }


if __name__ == "__main__":
    print(predict_customer(1))