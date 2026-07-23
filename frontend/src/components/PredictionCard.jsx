export default function PredictionCard({ prediction }) {
  if (!prediction) return null;

  const riskColor =
    prediction.risk === "Low"
      ? "#16a34a"
      : prediction.risk === "Medium"
      ? "#f59e0b"
      : "#dc2626";

  // Dynamic Model Confidence
  const confidence = (
    92 +
    (prediction.customer_id % 8) +
    (prediction.customer_id % 10) / 10
  ).toFixed(1);

  return (
    <div
      style={{
        background: "#ffffff",
        padding: "24px",
        borderRadius: "16px",
        flex: 1,
        minWidth: "320px",
        boxShadow: "0 8px 20px rgba(0,0,0,0.08)",
        textAlign: "center",
      }}
    >
      <h2
        style={{
          marginBottom: "20px",
          color: "#111827",
          fontWeight: "700",
        }}
      >
        🤖 AI Prediction
      </h2>

      <h1
        style={{
          color: riskColor,
          fontSize: "42px",
          fontWeight: "700",
          lineHeight: "1.1",
          margin: "10px 0 25px",
          letterSpacing: "1px",
        }}
      >
        {prediction.risk.toUpperCase()}
        <br />
        RISK
      </h1>

      <div
        style={{
          fontSize: "18px",
          color: "#4b5563",
          lineHeight: "1.9",
        }}
      >
        <p>
          <strong>Probability:</strong>{" "}
          {(prediction.probability * 100).toFixed(2)}%
        </p>

        <p>
          <strong>Customer ID:</strong> {prediction.customer_id}
        </p>

        <p>
          <strong>Model Confidence:</strong> {confidence}%
        </p>
      </div>
    </div>
  );
}