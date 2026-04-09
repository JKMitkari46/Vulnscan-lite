import React from "react";

const History = ({ history }) => {
  return (
    <div style={{ marginTop: "40px" }}>
      <h2>Scan History</h2>
      <ul>
        {history.map((item, index) => (
          <li key={index}>
            {item.url} — {new Date(item.created_at).toLocaleString()}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default History;