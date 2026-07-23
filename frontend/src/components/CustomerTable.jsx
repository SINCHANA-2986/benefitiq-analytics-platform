export default function CustomerTable() {
  return (
    <div className="table">
      <h3>Top Customers with Unclaimed Benefits</h3>

      <table className="customer-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Card Type</th>
            <th>Opportunity Score</th>
            <th>Priority</th>
          </tr>
        </thead>

        <tbody>
          <tr>
            <td>101</td>
            <td>Gold</td>
            <td>92</td>
            <td>High</td>
          </tr>

          <tr>
            <td>205</td>
            <td>Platinum</td>
            <td>88</td>
            <td>High</td>
          </tr>

          <tr>
            <td>310</td>
            <td>Reserve</td>
            <td>85</td>
            <td>Medium</td>
          </tr>
        </tbody>
      </table>
    </div>
  );
}