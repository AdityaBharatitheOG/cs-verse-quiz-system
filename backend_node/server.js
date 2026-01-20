const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const apiRoutes = require('./routes/api');

const app = express();
const PORT = 3000; // Running on different port than Flask(5000)

// Middleware
app.use(cors());
app.use(bodyParser.json());

// Routes
app.use('/api', apiRoutes);

// Root Endpoint
app.get('/', (req, res) => {
    res.json({ message: "CS Verse Node.js Backend is Running!" });
});

// Start Server
app.listen(PORT, () => {
    console.log(`Node.js server running on http://localhost:${PORT}`);
});
