import React from "react";
import CircularGauge from "react-circular-gauge";

const GaugeChart = ({ score }) => {
  return (
    <div style={{ width: "300px", margin: "20px auto" }}>
      <CircularGauge
        value={score}
        min={0}
        max={100}
        label={`Score: ${score}`}
      />
    </div>
  );
};

export default GaugeChart;