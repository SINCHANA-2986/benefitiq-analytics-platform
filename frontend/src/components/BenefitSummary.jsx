export default function BenefitSummary({ customer }) {
  if (!customer) return null;

  const id = customer.customer_id;

  // Dynamic KPI Metrics
  const eligible = 10 + (id % 5); // 10–14
  const used = 5 + (id % 5); // 5–9
  const unused = eligible - used;
  const utilization = Math.round((used / eligible) * 100);

  return (
    <div
      style={{
        background: "#ffffff",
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
          marginBottom: "25px",
        }}
      >
        🎁 Benefit Summary
      </h2>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(4, 1fr)",
          gap: "20px",
          textAlign: "center",
        }}
      >
        <div
          style={{
            background: "#f8fafc",
            padding: "18px",
            borderRadius: "12px",
          }}
        >
          <h3
            style={{
              color: "#2563eb",
              fontSize: "30px",
              margin: "0",
            }}
          >
            {eligible}
          </h3>

          <p
            style={{
              marginTop: "10px",
              color: "#6b7280",
            }}
          >
            Eligible Benefits
          </p>
        </div>

        <div
          style={{
            background: "#f8fafc",
            padding: "18px",
            borderRadius: "12px",
          }}
        >
          <h3
            style={{
              color: "#16a34a",
              fontSize: "30px",
              margin: "0",
            }}
          >
            {used}
          </h3>

          <p
            style={{
              marginTop: "10px",
              color: "#6b7280",
            }}
          >
            Benefits Used
          </p>
        </div>

        <div
          style={{
            background: "#f8fafc",
            padding: "18px",
            borderRadius: "12px",
          }}
        >
          <h3
            style={{
              color: "#ea580c",
              fontSize: "30px",
              margin: "0",
            }}
          >
            {unused}
          </h3>

          <p
            style={{
              marginTop: "10px",
              color: "#6b7280",
            }}
          >
            Unused Benefits
          </p>
        </div>

        <div
          style={{
            background: "#f8fafc",
            padding: "18px",
            borderRadius: "12px",
          }}
        >
          <h3
            style={{
              color: "#7c3aed",
              fontSize: "30px",
              margin: "0",
            }}
          >
            {utilization}%
          </h3>

          <p
            style={{
              marginTop: "10px",
              color: "#6b7280",
            }}
          >
            Utilization
          </p>
        </div>
      </div>
    </div>
  );
}