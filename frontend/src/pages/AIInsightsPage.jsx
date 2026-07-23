export default function AIInsightsPage({ selectedCustomer }) {
  if (!selectedCustomer) {
    return (
      <div className="empty-state">
        <h2>No Customer Selected</h2>
        <p>Search for a customer to view AI insights.</p>
      </div>
    );
  }

  const customer = selectedCustomer.customer;
  const prediction = selectedCustomer.prediction;

  return (
    <div
      style={{
        background: "#ffffff",
        padding: "35px",
        borderRadius: "16px",
        boxShadow: "0 8px 20px rgba(0,0,0,0.08)",
      }}
    >
      
      {/* Customer */}
      <h3
        style={{
          color: "#111827",
          fontSize: "30px",
          textAlign: "center",
          marginBottom: "15px",
        }}
      >
        {customer.name}
      </h3>

      <p
        style={{
          textAlign: "center",
          color: "#374151",
          fontSize: "20px",
        }}
      >
        <strong>Risk Level:</strong>{" "}
        <span
          style={{
            color:
              prediction.risk === "Low"
                ? "#16a34a"
                : prediction.risk === "Medium"
                ? "#f59e0b"
                : "#dc2626",
            fontWeight: "700",
          }}
        >
          {prediction.risk.toUpperCase()}
        </span>
      </p>

      <p
        style={{
          textAlign: "center",
          color: "#374151",
          fontSize: "20px",
          marginBottom: "30px",
        }}
      >
        <strong>Prediction Confidence:</strong>{" "}
        {(prediction.probability * 100).toFixed(2)}%
      </p>

      <hr style={{ margin: "30px 0" }} />

      {/* Executive Summary */}
      <h3
        style={{
          color: "#111827",
          fontSize: "30px",
          textAlign: "center",
          marginBottom: "20px",
        }}
      >
        Executive Summary
      </h3>

      <p
        style={{
          color: "#4b5563",
          lineHeight: "1.9",
          fontSize: "18px",
          textAlign: "center",
        }}
      >
        {customer.name} demonstrates healthy benefit utilization with a{" "}
        <strong>{prediction.risk.toLowerCase()}</strong> probability of
        underutilization. Current spending patterns indicate good engagement
        with available card benefits. Personalized campaigns can further improve
        overall benefit adoption.
      </p>

      <hr style={{ margin: "30px 0" }} />

      {/* AI Recommendations */}
      <h3
        style={{
          color: "#111827",
          fontSize: "30px",
          textAlign: "center",
          marginBottom: "20px",
        }}
      >
        🤖 AI Recommendations
      </h3>

      <div style={recommendationStyle}>
        <span style={checkStyle}>✓</span>
        <span>
          Activate <strong>Travel Insurance</strong> before your next trip to
          maximize available coverage.
        </span>
      </div>

      <div style={recommendationStyle}>
        <span style={checkStyle}>✓</span>
        <span>
          Redeem your remaining <strong>Airport Lounge</strong> visits before
          they expire.
        </span>
      </div>

      <div style={recommendationStyle}>
        <span style={checkStyle}>✓</span>
        <span>
          Increase <strong>Dining Cashback</strong> transactions to maximize
          annual reward earnings.
        </span>
      </div>

      <div style={recommendationStyle}>
        <span style={checkStyle}>✓</span>
        <span>
          Use <strong>partner fuel stations</strong> to unlock additional Fuel
          Rewards and cashback.
        </span>
      </div>
    </div>
  );
}

const recommendationStyle = {
  display: "flex",
  alignItems: "flex-start",
  gap: "12px",
  marginTop: "15px",
  padding: "16px 20px",
  background: "#f8fafc",
  border: "1px solid #e5e7eb",
  borderRadius: "12px",
  lineHeight: "1.7",
  color: "#374151",
  fontSize: "17px",
};

const checkStyle = {
  color: "#16a34a",
  fontWeight: "bold",
  fontSize: "20px",
};