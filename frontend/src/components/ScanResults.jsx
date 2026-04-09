import React from "react";

const ScanResults = ({ results }) => {
  const passed = results.passed_checks || [];
  const failed = results.failed_checks || [];

  return (
    <div>
      <h2>Passed Checks</h2>
      <ul>{passed.map((p, i) => <li key={i}>{p}</li>)}</ul>

      <h2>Failed Checks</h2>
      <ul>{failed.map((f, i) => (<li key={i}>{f} - {results.remediation[f]}</li>))}</ul>
    </div>
  );
};

export default ScanResults;