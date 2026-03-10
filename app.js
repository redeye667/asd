require('dotenv').config();
const express = require('express');
const app = express();
const port = process.env.PORT || 3000;

app.use(express.json());

// Выбор DB
const dbType = process.env.DB_TYPE || 'memory';
let db;

if (dbType === 'memory') {
  db = require('./db/memory');
  console.log('Using in-memory DB');
} else if (dbType === 'mongo') {
  db = require('./db/mongo');
  console.log('Using MongoDB');
} else {
  throw new Error('Invalid DB_TYPE');
}

// Эндпоинты (простые, как у одногруппников)
app.post('/items', async (req, res) => {
  try {
    const item = await db.create(req.body);
    res.status(201).json(item);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

app.get('/items', async (req, res) => {
  try {
    const items = await db.getAll();
    res.json(items);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

app.listen(port, () => {
  console.log(`Server on http://localhost:${port} with ${dbType}`);
});