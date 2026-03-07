import ScheduleDashboard from "./ScheduleDashboard.jsx";

export default function App() {
  return (
    <div
      style={{
        padding: 24,
        fontFamily: "system-ui",
        background: "#0f172a",
        minHeight: "100vh",
      }}
    >
      <div
        style={{
          maxWidth: 1400,
          margin: "0 auto",
        }}
      >
        <div style={{ marginBottom: 24 }}>
          <div
            style={{
              fontSize: 11,
              fontWeight: 700,
              letterSpacing: "0.1em",
              textTransform: "uppercase",
              color: "#94a3b8",
              marginBottom: 6,
            }}
          >
            AIRFLOW
          </div>

          <h1
            style={{
              margin: 0,
              fontSize: 26,
              fontWeight: 700,
              color: "#e5e7eb",
            }}
          >
            Schedule Insights
          </h1>

          <div
            style={{
              marginTop: 6,
              fontSize: 14,
              color: "#94a3b8",
            }}
          >
            Visualize DAG schedule distribution, peak load, and better scheduling windows.
          </div>
        </div>

        <ScheduleDashboard />
      </div>
    </div>
  );
}