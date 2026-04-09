import React, { useState, useEffect } from "react";
import { startScan, getScanStatus } from "../services/api";
import GaugeChart from "./GaugeChart";
import ScanResults from "./ScanResults";
import History from "./History";
import ScoreChart from "./ScoreChart";

const [history, setHistory] = useState([]);

useEffect(() => {
  const fetchHistory = async () => {
    const data = await fetch("http://localhost:8000/history");
    const json = await data.json();
    setHistory(json);
  };

  fetchHistory();
}, []);

function Dashboard() {
  const [url, setUrl] = useState("");
  const [taskId, setTaskId] = useState(null);
  const [results, setResults] = useState(null);
  const [score, setScore] = useState(0);

  const handleStart = async () => {
    const data = await startScan(url);
    setTaskId(data.task_id);
  };

  useEffect(() => {
    if (!taskId) return;
    const interval = setInterval(async () => {
      const data = await getScanStatus(taskId);
      if (data.status === "SUCCESS") {
        setResults(data.result);
        setScore(calculateScore(data.result));
        clearInterval(interval);
      }
    }, 2000);
    return () => clearInterval(interval);
  }, [taskId]);

  const calculateScore = (result) => {
    // Example: sum +10/-10 per header
    let total = 0;
    if (result.headers) total += result.headers.length * 10; 
    if (result.ssl_valid) total += 20;
    if (result.cms_outdated) total -= 10;
    return total > 100 ? 100 : total;
  };

  return (
    <div>
      <h1>VulnScan Lite Dashboard</h1>
      <input
        type="text"
        placeholder="Enter website URL"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />
      <button onClick={handleStart}>Start Scan</button>
      {results && (
        <>
          <GaugeChart score={score} />
          <ScanResults results={results} />
          
          <div style={{ textAlign: "center", marginTop: "20px" }}>
            <a
              href={`http://localhost:8000/scan/${taskId}/download`}
              target="_blank"
              rel="noreferrer"
              style={{
                padding: "10px 20px",
                backgroundColor: "#2563eb",
                color: "white",
                borderRadius: "5px",
                textDecoration: "none"
              }}
            >
              Download PDF Report
            </a>
          </div>
        </>
      )}
      <History history={history} />
      <ScoreChart history={history} />
    </div>
  );
}
return (
  <div>
    ...
  </div>
);
export default Dashboard;