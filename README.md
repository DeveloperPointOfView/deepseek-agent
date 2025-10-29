# Deepseek Agent (Node.js/React Edition)

A Node.js/Express-based service that exclusively uses Deepseek's API for all LLM operations. This project provides a simple API for chat completions and embeddings using Deepseek's models, with a React frontend.

## Features

- 🤖 Full Deepseek API integration for chat and embeddings
- 🚀 Node.js/Express backend with async support
- ⚛️ React frontend built with Vite
- 🐳 Docker and Docker Compose setup for easy development

## Quick Start

1. Clone the repository:
```bash
git clone <repository-url>
cd deepseek-agent
```

2. Create a `.env` file for the backend:
```bash
cp .env.example backend-node/.env
```

3. Add your Deepseek API key to `backend-node/.env`:
```env
DEEPSEEK_API_KEY=your-api-key-here
```

4. Start the services:
```bash
docker compose up -d
```

5. Access the application:
- Frontend: http://localhost:5173

## API Endpoints

### Chat Completion

```bash
curl -X POST http://localhost:3001/api/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "What is the capital of France?"}
    ],
    "temperature": 0.7
  }'
```

### Embeddings

```bash
curl -X POST http://localhost:3001/api/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello world",
    "model": "deepseek-embedding"
  }'
```

## Development

### Backend Setup

1. Install dependencies:
```bash
cd backend-node
npm install
```

2. Run the development server:
```bash
npm start
```

### Frontend Setup

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Run the development server:
```bash
npm run dev
```

## Docker Commands

- Build and start all services:
```bash
docker compose up -d
```

- View logs:
```bash
docker compose logs -f
```

- Rebuild a specific service:
```bash
docker compose up -d --no-deps --build backend
```
