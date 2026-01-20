const express = require('express');
const router = express.Router();

// Mock Leaderboard Data for the Game
let leaderboard = [
    { name: "Student1", score: 1200 },
    { name: "Student2", score: 950 },
    { name: "Student3", score: 800 }
];

// Get Leaderboard
router.get('/leaderboard', (req, res) => {
    // Return sorted leaderboard
    const sorted = leaderboard.sort((a, b) => b.score - a.score);
    res.json(sorted);
});

// Add Score
router.post('/leaderboard', (req, res) => {
    const { name, score } = req.body;
    if (!name || !score) {
        return res.status(400).json({ error: "Name and score required" });
    }

    leaderboard.push({ name, score });
    // Keep top 10 only
    leaderboard = leaderboard.sort((a, b) => b.score - a.score).slice(0, 10);

    res.json({ message: "Score added", leaderboard });
});

// System Status (Example of another node-specific API)
router.get('/system-status', (req, res) => {
    res.json({
        uptime: process.uptime(),
        platform: process.platform,
        status: "Operational"
    });
});

module.exports = router;
