import { useState } from "react";
import { getCustomer, getPrediction } from "../api/api";

export default function SearchCustomer({ onSearch }) {
  const [searchValue, setSearchValue] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSearch = async () => {
    if (!searchValue.trim()) {
      alert("Please enter a Customer ID");
      return;
    }

    try {
      setLoading(true);

      const customer = await getCustomer(searchValue);
      const prediction = await getPrediction(searchValue);

      onSearch({
        customer,
        prediction,
      });
    } catch (error) {
      console.error(error);
      alert(error.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        background: "#fff",
        padding: "24px",
        borderRadius: "16px",
        marginBottom: "24px",
        boxShadow: "0 8px 20px rgba(0,0,0,0.08)",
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
        Search Customer
      </h2>

      <div
        style={{
          display: "flex",
          gap: "12px",
        }}
      >
        <input
          type="number"
          placeholder="Enter Customer ID"
          value={searchValue}
          onChange={(e) => setSearchValue(e.target.value)}
          style={{
            flex: 1,
            padding: "14px",
            fontSize: "16px",
            border: "1px solid #d1d5db",
            borderRadius: "8px",
            outline: "none",
            color: "white",
          }}
        />

        <button
          onClick={handleSearch}
          disabled={loading}
          style={{
            padding: "14px 24px",
            background: "#2563eb",
            color: "#ffffff",
            border: "none",
            borderRadius: "8px",
            cursor: loading ? "not-allowed" : "pointer",
            fontWeight: "600",
            opacity: loading ? 0.7 : 1,
          }}
        >
          {loading ? "Loading..." : "Predict"}
        </button>
      </div>
    </div>
  );
}