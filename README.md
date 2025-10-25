# Deepseek Agent

A FastAPI-based service that exclusively uses Deepseek's API for all LLM operations. This project provides a simple API for chat completions and embeddings using Deepseek's models.

## Features

- 🤖 Full Deepseek API integration for chat and embeddings
- 🚀 FastAPI backend with async support
- 🔒 Environment-based configuration
- 📝 Automatic API documentation
- 🗄️ MongoDB for chat history (optional)
- 🔄 Redis for rate limiting and caching
- 🐳 Docker and Docker Compose setup

## Quick Start

1. Clone the repository:
```bash
git clone <repository-url>
cd deepseek-agent
```

2. Create a `.env` file:
```bash
cp .env.example .env
```

3. Add your Deepseek API key to `.env`:
```env
DEEPSEEK_API_KEY=your-api-key-here
```

4. Start the services:
```bash
docker compose up -d
```

5. Access the API documentation:
- OpenAPI UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Chat Completion

```bash
curl -X POST http://localhost:8000/api/v1/chat/completions \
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
curl -X POST http://localhost:8000/api/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello world",
    "model": "deepseek-embedding"
  }'
```

## Development

### Backend Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

3. Run the development server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Configuration

Key environment variables (see `.env.example` for all options):

- `DEEPSEEK_API_KEY`: Your Deepseek API key
- `DEEPSEEK_MODEL`: Default model to use (default: "deepseek-chat")
- `DEBUG`: Enable debug mode (default: false)
- `MONGODB_URL`: MongoDB connection URL
- `REDIS_URL`: Redis connection URL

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

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

MIT

## Security

- The `.env` file contains sensitive information and should never be committed
- Use appropriate API key rotation policies
- Consider implementing rate limiting for production use
- Use secure headers in production
- Consider adding authentication for the API endpoints