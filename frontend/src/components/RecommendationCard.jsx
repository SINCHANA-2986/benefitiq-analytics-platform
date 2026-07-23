export default function RecommendationCard({ customer, prediction }) {
  if (!customer || !prediction) return null;

  let recommendation = "";

  if (prediction.risk === "Low") {
    recommendation =
      "Offer premium travel benefits and increase credit limit.";
  } else if (prediction.risk === "Medium") {
    recommendation =
      "Recommend cashback offers and monitor spending patterns.";
  } else {
    recommendation =
      "Limit high-risk transactions and encourage payment reminders.";
  }

  return (
    <div
      style={{
        background: "white",
        padding: "20px",
        borderRadius: "12px",
        marginBottom: "20px",
        boxShadow: "0 4px 12px rgba(0,0,0,0.08)",
      }}
    >
       <h2
        style={{
          color: "#111827",
          fontWeight: "700",
          textAlign: "center",
          marginBottom: "20px",
        }}
      >
        💡 AI Recommendations
      </h2>


      <p>
        <strong>Customer:</strong> {customer.name}
      </p>

      <p>{recommendation}</p>
    </div>
  );
}