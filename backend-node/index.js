require('dotenv').config();
const express = require('express');
const axios = require('axios');
const cors = require('cors');

const app = express();
app.use(express.json());

const corsOptions = {
  origin: 'http://localhost:5173',
  optionsSuccessStatus: 200
};
app.use(cors(corsOptions));

const deepseek = axios.create({
  baseURL: process.env.DEEPSEEK_API_BASE || 'https://api.deepseek.com/v1',
  headers: {
    'Authorization': `Bearer ${process.env.DEEPSEEK_API_KEY}`
  }
});

app.post('/api/v1/chat/completions', async (req, res) => {
  try {
    const { messages, temperature, max_tokens } = req.body;
    const response = await deepseek.post('/chat/completions', {
      messages,
      temperature,
      max_tokens,
      model: 'deepseek-chat'
    });
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ detail: error.message });
  }
});

app.post('/api/v1/embeddings', async (req, res) => {
  try {
    const { text, model } = req.body;
    const response = await deepseek.post('/embeddings', {
      input: text,
      model: model || 'deepseek-embedding'
    });
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ detail: error.message });
  }
});

app.get('/health', (req, res) => {
  res.json({ status: 'healthy', service: 'deepseek-agent-node' });
});

const port = process.env.PORT || 3001;
app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
