import DashboardCards from "../components/DashboardCards";
import LineChart from "../components/LineChart";
import DonutChart from "../components/DonutChart";
import BarChart from "../components/BarChart";
import Insights from "../components/Insights";

export default function DashboardPage() {
  return (
    <>
      <DashboardCards />

      <div className="row">
        <LineChart />
        <DonutChart />
      </div>

      <div className="row">
        <BarChart />
        <Insights />
      </div>
    </>
  );
}