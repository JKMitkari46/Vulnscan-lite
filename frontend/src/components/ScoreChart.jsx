import React from "react";
import {
  Chart as ChartJS,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
} from "chart.js";
import { Line } from "react-chartjs-2";

ChartJS.register(LineElement, CategoryScale, LinearScale, PointElement);

const ScoreChart = ({ history }) => {
  const data = {
    labels: history.map((item) =>
      new Date(item.created_at).toLocaleTimeString()
    ),
    datasets: [
      {
        label: "Security Score Trend",
        data: history.map((item) => item.result?.headers?.score || 0),
        fill: false,
        tension: 0.3,
      },
    ],
  };

  return (
    <div style={{ width: "600px", margin: "20px auto" }}>
      <Line data={data} />
    </div>
  );
};

export default ScoreChart;