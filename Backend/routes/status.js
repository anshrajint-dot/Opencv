const express = require('express');
const router = express.Router();
const { updateCount, getStatus, getAll } = require('../controllers/statusController');

// POST /api/status/update
router.post('/update', updateCount);

// GET /api/status/:roomId
router.get('/:roomId', getStatus);

// GET /api/status (admin)
router.get('/', getAll);

module.exports = router;
