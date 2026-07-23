import "./App.css";
import { useState } from "react";

import Sidebar from "./components/Sidebar";
import SearchCustomer from "./components/SearchCustomer";

import DashboardPage from "./pages/DashboardPage";
import CustomersPage from "./pages/CustomersPage";
import BenefitsPage from "./pages/BenefitsPage";
import AIInsightsPage from "./pages/AIInsightsPage";
import SettingsPage from "./pages/SettingsPage";

function App() {
  // Sidebar navigation
  const [activePage, setActivePage] = useState("dashboard");

  // Selected customer
  const [selectedCustomer, setSelectedCustomer] = useState(null);

  const handleSearch = (data) => {
    console.log(data);
    setSelectedCustomer(data);
  };

  const pageTitle = {
  dashboard: "BenefitIQ Analytics Dashboard",
  customers: "BenefitIQ Customer Insights",
  benefits: "BenefitIQ Benefits Overview",
  ai: "BenefitIQ AI Insights",
  settings: "BenefitIQ Analytics Settings",
  };

  const renderPage = () => {
    switch (activePage) {
      case "dashboard":
        return <DashboardPage />;

      case "customers":
        return (
          <CustomersPage
            selectedCustomer={selectedCustomer}
          />
        );

      case "benefits":
        return (
          <BenefitsPage
            selectedCustomer={selectedCustomer}
          />
        );

      case "ai":
        return (
          <AIInsightsPage
            selectedCustomer={selectedCustomer}
          />
        );

      case "settings":
         return (
           <SettingsPage
             selectedCustomer={selectedCustomer}
          />
        );

      default:
        return <DashboardPage />;
    }
  };

  return (
    <div className="layout">
      <Sidebar
        activePage={activePage}
        setActivePage={setActivePage}
      />

      <main className="content">
        <h1>{pageTitle[activePage]}</h1>

        {/* Show search only on Customers page */}
        {activePage === "customers" && (
          <SearchCustomer onSearch={handleSearch} />
        )}

        {/* Current Page */}
        {renderPage()}
      </main>
    </div>
  );
}

export default App;