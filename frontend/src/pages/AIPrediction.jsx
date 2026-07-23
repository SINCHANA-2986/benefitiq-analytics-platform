function AIPrediction() {
  return (
    <div style={{ padding: "30px" }}>
      <h1>AI Customer Prediction</h1>

      <input
        type="number"
        placeholder="Enter Customer ID"
        style={{
          padding: "12px",
          width: "250px",
          marginRight: "10px",
          fontSize: "16px",
        }}
      />

      <button
        style={{
          padding: "12px 20px",
          background: "#2563eb",
          color: "white",
          border: "none",
          borderRadius: "6px",
          cursor: "pointer",
        }}
      >
        Predict
      </button>
    </div>
  );
}

export default AIPrediction;