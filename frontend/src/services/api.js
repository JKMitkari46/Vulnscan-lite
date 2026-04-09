import axios from "axios";

const API_BASE = "http://backend:8000";

export const startScan = async (url) => {
  const res = await fetch(`${API_BASE}/scan?url=${encodeURIComponent(url)}`, {
    method: "POST",
  });
  return res.json();
};

export const getScanStatus = async (taskId) => {
  const res = await fetch(`${API_BASE}/scan/${taskId}`);
  return res.json();
};

export const getScanHistory = async () => {
  const res = await fetch("http://localhost:8000/history");
  return res.json();
};