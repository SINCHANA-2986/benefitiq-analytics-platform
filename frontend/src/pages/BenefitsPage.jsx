export default function BenefitsPage({ selectedCustomer }) {
  if (!selectedCustomer) {
    return (
      <div className="empty-state">
        <h2>No Customer Selected</h2>
        <p>Search for a customer to view benefit utilization.</p>
      </div>
    );
  }

  const customer = selectedCustomer.customer;

  const id = customer.customer_id;

  // KPI Metrics
  const eligible = 10 + (id % 5); // 10–14
  const used = 5 + (id % 5); // 5–9
  const unused = eligible - used;
  const utilization = Math.round((used / eligible) * 100);

  // Dynamic Benefit Values
  const diningAvailable = 2000 + (id % 8) * 250;
  const diningUsed = 1200 + (id % 6) * 180;

  const fuelAvailable = 1000 + (id % 6) * 200;
  const fuelUsed = 600 + (id % 5) * 150;

  const travelCoverage = 500000 + (id % 6) * 100000;
  const travelClaimed = id % 2 === 0;

  const loungeRemaining = 2 + (id % 5);
  const loungeUsed = 6 - loungeRemaining;

  return (
    <div
      style={{
        background: "#ffffff",
        borderRadius: "16px",
        padding: "30px",
        boxShadow: "0 8px 20px rgba(0,0,0,0.08)",
      }}
    >
      <p
        style={{
          color: "#111827",
          fontSize: "22px",
          textAlign: "center",
          marginBottom: "30px",
        }}
      >
        <strong>{customer.name}</strong>
      </p>

      {/* KPI Cards */}
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(4,1fr)",
          gap: "20px",
          marginBottom: "35px",
        }}
      >
        <div className="kpi-card">
          <h2>{eligible}</h2>
          <p>Eligible Benefits</p>
        </div>

        <div className="kpi-card">
          <h2>{used}</h2>
          <p>Benefits Used</p>
        </div>

        <div className="kpi-card">
          <h2>{unused}</h2>
          <p>Unused Benefits</p>
        </div>

        <div className="kpi-card">
          <h2>{utilization}%</h2>
          <p>Overall Utilization</p>
        </div>
      </div>

      <h3
        style={{
          marginBottom: "20px",
          color: "#111827",
          fontSize: "28px",
          fontWeight: "700",
          textAlign: "center",
        }}
      >
        🎁 Benefit Portfolio
      </h3>

      <table
        style={{
          width: "100%",
          borderCollapse: "collapse",
        }}
      >
        <thead>
          <tr
            style={{
              background: "#f3f4f6",
            }}
          >
            <th style={thStyle}>Benefit</th>
            <th style={thStyle}>Available</th>
            <th style={thStyle}>Usage</th>
          </tr>
        </thead>

        <tbody>
          <tr>
            <td style={tdStyle}>🍽 Dining Cashback</td>
            <td style={tdStyle}>
              ₹{diningAvailable.toLocaleString()} Remaining
            </td>
            <td style={tdStyle}>
              ₹{diningUsed.toLocaleString()} Used
            </td>
          </tr>

          <tr>
            <td style={tdStyle}>⛽ Fuel Rewards</td>
            <td style={tdStyle}>
              ₹{fuelAvailable.toLocaleString()} Remaining
            </td>
            <td style={tdStyle}>
              ₹{fuelUsed.toLocaleString()} Used
            </td>
          </tr>

          <tr>
            <td style={tdStyle}>✈ Travel Insurance</td>
            <td style={tdStyle}>
              ₹{travelCoverage.toLocaleString()} Coverage
            </td>
            <td style={tdStyle}>
              {travelClaimed ? "Claimed" : "Not Claimed"}
            </td>
          </tr>

          <tr>
            <td style={tdStyle}>🛋 Airport Lounge Access</td>
            <td style={tdStyle}>
              {loungeRemaining} Visits Remaining
            </td>
            <td style={tdStyle}>
              {loungeUsed} / 6 Visits Used
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  );
}

const thStyle = {
  textAlign: "left",
  padding: "14px",
  borderBottom: "2px solid #e5e7eb",
  fontWeight: "700",
  color: "#111827",
  fontSize: "16px",
};

const tdStyle = {
  padding: "14px",
  borderBottom: "1px solid #e5e7eb",
  color: "#374151",
  fontSize: "15px",
};