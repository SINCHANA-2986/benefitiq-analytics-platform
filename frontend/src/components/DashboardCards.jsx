import { useEffect, useState } from "react";
import axios from "axios";

export default function DashboardCards() {
  const [summary, setSummary] = useState(null);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/analytics/summary")
      .then((res) => setSummary(res.data))
      .catch((err) => console.error(err));
  }, []);

  if (!summary) {
    return <div className="card">Loading dashboard...</div>;
  }

  const cards = [
    {
      title: "Customers",
      value: summary.total_customers,
    },
    {
      title: "Transactions",
      value: summary.total_transactions,
    },
    {
      title: "Benefit Opportunities",
      value: summary.total_opportunities,
    },
    {
      title: "Avg Opportunity Score",
      value: summary.average_opportunity_score.toFixed(2),
    },
  ];

  return (
    <div className="kpi-grid">
      {cards.map((card) => (
        <div className="kpi-card" key={card.title}>
          <h2>{card.value}</h2>
          <p>{card.title}</p>
        </div>
      ))}
    </div>
  );
}