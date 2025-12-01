const RoomStatus = require('../models/RoomStatus');

// create or update count for a room
exports.updateCount = async (req, res) => {
  try {
    const { roomId, count } = req.body;
    if (typeof roomId === 'undefined' || typeof count === 'undefined') {
      return res.status(400).json({ msg: 'roomId and count required' });
    }

    const updated = await RoomStatus.findOneAndUpdate(
      { roomId },
      { count, lastUpdated: Date.now() },
      { upsert: true, new: true }
    );

    return res.json(updated);
  } catch (err) {
    console.error(err);
    return res.status(500).send('Server error');
  }
};

exports.getStatus = async (req, res) => {
  try {
    const { roomId } = req.params;
    const room = await RoomStatus.findOne({ roomId });
    if (!room) {
      return res.json({ roomId, count: 0, lastUpdated: null });
    }
    return res.json(room);
  } catch (err) {
    console.error(err);
    return res.status(500).send('Server error');
  }
};

// get all rooms (admin)
exports.getAll = async (req, res) => {
  try {
    const rooms = await RoomStatus.find().sort({ lastUpdated: -1 });
    return res.json(rooms);
  } catch (err) {
    console.error(err);
    return res.status(500).send('Server error');
  }
};
