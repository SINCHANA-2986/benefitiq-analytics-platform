import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
from xgboost import XGBClassifier


def train():

    df = pd.read_csv("data/ml_dataset.csv")

    # Encode card type
    card_encoder = LabelEncoder()
    df["card_type"] = card_encoder.fit_transform(df["card_type"])

    # Encode target labels
    risk_encoder = LabelEncoder()
    df["risk_level"] = risk_encoder.fit_transform(df["risk_level"])

    X = df[
        [
            "age",
            "income",
            "card_type",
            "total_spend",
            "avg_transaction",
        ]
    ]

    y = df["risk_level"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    model = XGBClassifier(
        objective="multi:softprob",
        num_class=4,
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        random_state=42,
        eval_metric="mlogloss",
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nAccuracy:", accuracy_score(y_test, predictions))
    print("\nClassification Report:\n")
    print(classification_report(y_test, predictions))

    joblib.dump(model, "backend/ml/xgboost_model.pkl")
    joblib.dump(card_encoder, "backend/ml/card_encoder.pkl")
    joblib.dump(risk_encoder, "backend/ml/risk_encoder.pkl")

    print("\n✅ Model saved.")
    print("✅ Card encoder saved.")
    print("✅ Risk encoder saved.")


if __name__ == "__main__":
    train()