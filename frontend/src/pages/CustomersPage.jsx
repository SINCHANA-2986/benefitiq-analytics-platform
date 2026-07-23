import CustomerProfile from "../components/CustomerProfile";
import PredictionCard from "../components/PredictionCard";
import RecommendationCard from "../components/RecommendationCard";
import BenefitSummary from "../components/BenefitSummary";

export default function CustomersPage({ selectedCustomer }) {
  if (!selectedCustomer) {
    return (
      <div className="empty-state">
        <h2>Select a Customer</h2>
        <p>
          Search for a customer above to view their profile and AI insights.
        </p>
      </div>
    );
  }

  return (
    <>
      <div
        className="row"
        style={{
          display: "flex",
          gap: "20px",
          marginBottom: "20px",
          alignItems: "stretch",
        }}
      >
        <CustomerProfile customer={selectedCustomer.customer} />

        <PredictionCard
          prediction={selectedCustomer.prediction}
        />
      </div>

      <RecommendationCard
        customer={selectedCustomer.customer}
        prediction={selectedCustomer.prediction}
      />

      <BenefitSummary
        customer={selectedCustomer.customer}
      />
    </>
  );
}