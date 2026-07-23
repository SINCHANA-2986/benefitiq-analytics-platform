import {
  FaChartPie,
  FaUsers,
  FaGift,
  FaRobot,
  FaCog,
} from "react-icons/fa";

export default function Sidebar({
  activePage,
  setActivePage,
}) {
  return (
    <aside className="sidebar">
      <h2 className="logo">BenefitIQ</h2>

      <nav>
        <ul>

          <li
            className={activePage === "dashboard" ? "active" : ""}
            onClick={() => setActivePage("dashboard")}
          >
            <FaChartPie /> Dashboard
          </li>

          <li
            className={activePage === "customers" ? "active" : ""}
            onClick={() => setActivePage("customers")}
          >
            <FaUsers /> Customers
          </li>

          <li
            className={activePage === "benefits" ? "active" : ""}
            onClick={() => setActivePage("benefits")}
          >
            <FaGift /> Benefits
          </li>

          <li
            className={activePage === "ai" ? "active" : ""}
            onClick={() => setActivePage("ai")}
          >
            <FaRobot /> AI Insights
          </li>

          <li
            className={activePage === "settings" ? "active" : ""}
            onClick={() => setActivePage("settings")}
          >
            <FaCog /> Settings
          </li>

        </ul>
      </nav>
    </aside>
  );
}