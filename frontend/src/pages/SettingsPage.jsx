import { useTheme } from "../context/ThemeContext";

export default function SettingsPage({ selectedCustomer }) {
  const { theme, setTheme } = useTheme();

  return (
    <div>
      
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(380px, 1fr))",
          gap: "25px",
        }}
      >
        {/* Reports */}
        <div style={cardStyle}>
          <h3 style={titleStyle}>📄 Reports</h3>

          <button
            style={buttonStyle}
            onClick={() => {
              if (!selectedCustomer) {
                alert("Please search and select a customer first.");
                return;
              }

              window.open(
                `http://127.0.0.1:8000/reports/customer/${selectedCustomer.customer.customer_id}`,
                "_blank"
              );
            }}
          >
            📄 Download Customer Report
          </button>

          <p style={textStyle}>
            Download a personalized PDF report containing customer profile,
            AI prediction, benefit utilization and personalized
            recommendations.
          </p>
        </div>

        {/* Preferences */}
        <div style={cardStyle}>
          <h3 style={titleStyle}>⚙️ Preferences</h3>

          <div style={rowStyle}>
            <span>🌙 Theme</span>

            <select
              value={theme}
              onChange={(e) => setTheme(e.target.value)}
              style={selectStyle}
            >
              <option value="light">Light</option>
              <option value="dark">Dark</option>
              <option value="system">System</option>
            </select>
          </div>

          <div style={rowStyle}>
            <span>🌐 Language</span>
            <strong>English</strong>
          </div>

          <div style={rowStyle}>
            <span>🔔 Notifications</span>
            <strong>Enabled</strong>
          </div>
        </div>

        {/* Help */}
        <div style={cardStyle}>
          <h3 style={titleStyle}>📞 Help & Support</h3>

          <p style={textStyle}>📧 support@benefitiq.ai</p>
          <p style={textStyle}>📞 1800-123-4567</p>
          <p style={textStyle}>🕘 Monday – Friday</p>
          <p style={textStyle}>9:00 AM – 6:00 PM IST</p>
        </div>

        {/* About */}
        <div style={cardStyle}>
          <h3 style={titleStyle}>ℹ️ About BenefitIQ</h3>

          <p style={textStyle}>
            <strong>Version:</strong> 1.0
          </p>

          <p
            style={{
              ...textStyle,
              marginTop: "12px",
            }}
          >
            BenefitIQ is an AI-powered Benefit Utilization Analytics Platform
            that identifies underutilized customer benefits and provides
            personalized recommendations to improve engagement and maximize
            benefit adoption.
          </p>

          <p
            style={{
              marginTop: "25px",
              color: "#9ca3af",
              fontSize: "14px",
            }}
          >
            © 2026 BenefitIQ. All rights reserved.
          </p>
        </div>
      </div>
    </div>
  );
}

const cardStyle = {
  background: "var(--card)",
  padding: "28px",
  borderRadius: "16px",
  border: "1px solid var(--border)",
  boxShadow: "0 8px 20px rgba(0,0,0,0.08)",
};

const titleStyle = {
  color: "var(--text)",
  fontSize: "26px",
  fontWeight: "700",
  marginBottom: "20px",
};

const textStyle = {
  color: "var(--subtext)",
  fontSize: "16px",
  lineHeight: "1.8",
};

const rowStyle = {
  display: "flex",
  justifyContent: "space-between",
  alignItems: "center",
  padding: "14px 0",
  borderBottom: "1px solid var(--border)",
  color: "var(--text)",
  fontSize: "16px",
};

const buttonStyle = {
  width: "100%",
  background: "#2563eb",
  color: "#ffffff",
  border: "none",
  padding: "14px",
  borderRadius: "10px",
  fontSize: "16px",
  fontWeight: "600",
  cursor: "pointer",
  marginBottom: "20px",
};

const selectStyle = {
  padding: "8px 12px",
  borderRadius: "8px",
  border: "1px solid var(--border)",
  background: "var(--card)",
  color: "var(--text)",
  fontWeight: "600",
  cursor: "pointer",
};