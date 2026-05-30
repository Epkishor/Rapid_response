import Navbar from "../components/Navbar";

function Dashboard() {
  const reports = [
    {
      id: 1,
      prediction: "accident",
      confidence: 0.91,
      alertStatus: "Sent",
      location: "Kathmandu",
      time: "2026-05-30 10:30 AM",
    },
    {
      id: 2,
      prediction: "no_accident",
      confidence: 0.84,
      alertStatus: "Not Required",
      location: "Lalitpur",
      time: "2026-05-30 11:15 AM",
    },
  ];

  return (
    <div className="app">
      <Navbar />

      <header className="hero">
        <h1>Accident Reports Dashboard</h1>
        <p>View prediction records, alert status, and emergency response history.</p>
      </header>

      <main className="dashboard-container">
        <table className="report-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Prediction</th>
              <th>Confidence</th>
              <th>Alert Status</th>
              <th>Location</th>
              <th>Time</th>
            </tr>
          </thead>

          <tbody>
            {reports.map((report) => (
              <tr key={report.id}>
                <td>{report.id}</td>
                <td>{report.prediction}</td>
                <td>{(report.confidence * 100).toFixed(2)}%</td>
                <td>{report.alertStatus}</td>
                <td>{report.location}</td>
                <td>{report.time}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </main>
    </div>
  );
}

export default Dashboard;