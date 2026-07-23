import Sidebar from "../components/Sidebar";
import DashboardCards from "../components/DashboardCards";
import LineChart from "../components/LineChart";
import DonutChart from "../components/DonutChart";
import BarChart from "../components/BarChart";
import CustomerTable from "../components/CustomerTable";
import Insights from "../components/Insights";

export default function Dashboard() {
  return (
    <div className="layout">
      <Sidebar />

      <main className="content">
        <h1>BenefitIQ Analytics Dashboard</h1>

        <DashboardCards />

        <div className="row">
          <LineChart />
          <DonutChart />
        </div>

        <div className="row">
          <BarChart />
          <Insights />
        </div>

        <CustomerTable />
      </main>
    </div>
  );
}