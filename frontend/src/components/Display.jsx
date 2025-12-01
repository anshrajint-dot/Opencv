import React, { useEffect, useState } from "react";
import axios from "axios";

export default function Display() {
  const ROOM_ID = "room1"; // change as needed
  const [count, setCount] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchCount = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`http://localhost:5000/status/${ROOM_ID}`);
      setCount(response.data.count);
      setError("");
    } catch (err) {
      setError("Failed to fetch count");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchCount();

    // optional: refresh every 5 seconds
    const interval = setInterval(fetchCount, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>Room: {ROOM_ID}</h1>
      {loading ? (
        <p>Loading...</p>
      ) : error ? (
        <p style={{ color: "red" }}>{error}</p>
      ) : (
        <p style={{ fontSize: "2rem" }}>People Count: {count}</p>
      )}
    </div>
  );
}
