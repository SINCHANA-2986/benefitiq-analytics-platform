export default function CustomerProfile({ customer }) {
  if (!customer) return null;

  return (
    <div
      style={{
        background: "#ffffff",
        padding: "24px",
        borderRadius: "12px",
        flex: 1,
        minWidth: "320px",
        boxShadow: "0 4px 12px rgba(0,0,0,0.08)",
      }}
    >
      <h2
        style={{
          marginBottom: "20px",
          color: "black",
        }}
      >
        👤 Customer Profile
      </h2>

      <p><strong>Customer ID:</strong> {customer.customer_id}</p>
      <p><strong>Name:</strong> {customer.name}</p>
      <p><strong>Age:</strong> {customer.age}</p>
      <p><strong>City:</strong> {customer.city}</p>
      <p><strong>Card Type:</strong> {customer.card_type}</p>
      <p><strong>Income:</strong> ₹{customer.income.toLocaleString()}</p>
      <p><strong>Join Date:</strong> {customer.join_date}</p>
    </div>
  );
}