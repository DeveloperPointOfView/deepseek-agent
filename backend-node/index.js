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

const swaggerUi = require('swagger-ui-express');
const openapiSpecification = require('./swagger');

app.use('/api-docs', swaggerUi.serve, swaggerUi.setup(openapiSpecification));

const deepseek = axios.create({
  baseURL: process.env.DEEPSEEK_API_BASE || 'https://api.deepseek.com/v1',
  headers: {
    'Authorization': `Bearer ${process.env.DEEPSEEK_API_KEY}`
  }
});

/**
 * @swagger
 * /api/v1/chat/completions:
 *   post:
 *     summary: Creates a model response for the given chat conversation.
 *     tags: [Chat]
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               messages:
 *                 type: array
 *                 items:
 *                   type: object
 *                   properties:
 *                     role:
 *                       type: string
 *                       example: user
 *                     content:
 *                       type: string
 *                       example: Hello!
 *               temperature:
 *                 type: number
 *                 example: 0.7
 *               max_tokens:
 *                 type: integer
 *                 example: 1024
 *     responses:
 *       200:
 *         description: The model's response.
 *       500:
 *         description: Server error.
 */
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

/**
 * @swagger
 * /api/v1/embeddings:
 *   post:
 *     summary: Get a vector representation of a given input.
 *     tags: [Embeddings]
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               text:
 *                 type: string
 *                 example: Hello, world!
 *               model:
 *                 type: string
 *                 example: deepseek-embedding
 *     responses:
 *       200:
 *         description: The embedding vector.
 *       500:
 *         description: Server error.
 */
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

/**
 * @swagger
 * /health:
 *   get:
 *     summary: Returns the health status of the service.
 *     tags: [Health]
 *     responses:
 *       200:
 *         description: The health status of the service.
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: healthy
 *                 service:
 *                   type: string
 *                   example: deepseek-agent-node
 */
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', service: 'deepseek-agent-node' });
});

const port = process.env.PORT || 3001;
app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
