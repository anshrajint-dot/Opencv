const mongoose = require('mongoose');

const RoomStatusSchema = new mongoose.Schema({
  roomId: { type: String, required: true, unique: true },
  count: { type: Number, default: 0 },
  lastUpdated: { type: Date, default: Date.now },
});

module.exports = mongoose.model('RoomStatus', RoomStatusSchema);
