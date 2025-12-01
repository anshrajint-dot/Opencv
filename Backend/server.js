const express = require("express");
const cors = require("cors");

const app = express();
app.use(cors());
app.use(express.json());

let roomCount = {
  room1: { count: 0, lastUpdated: null }
};

// GET status of room
app.get("/status/:roomId", (req, res) => {
  const roomId = req.params.roomId;
  res.json(roomCount[roomId] || { count: 0, lastUpdated: null });
});

// UPDATE room count (called from Python YOLO script)
app.post("/update-count", (req, res) => {
  const { count } = req.body;
  roomCount.room1 = { count, lastUpdated: Date.now() };
  console.log("Updated Count:", count);
  res.json({ success: true });
});

const PORT = 5000;
app.listen(PORT, () => console.log("Backend running on port", PORT));
