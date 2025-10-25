from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.core.deepseek import DeepseekAPI
from app.routes import chat, embeddings
from app.core.logger import setup_logging
import logging

# Initialize logging
setup_logging()
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title="Deepseek Agent API",
        description="A FastAPI service that exclusively uses Deepseek's API for LLM operations",
        version="1.0.0",
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, replace with actual frontend origin
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(chat.router, prefix="/api/v1", tags=["chat"])
    app.include_router(embeddings.router, prefix="/api/v1", tags=["embeddings"])

    @app.on_event("startup")
    async def startup_event():
        logger.info("Starting Deepseek Agent API")
        # Create app-scoped Deepseek client and verify connection
        deepseek = DeepseekAPI(settings.DEEPSEEK_API_KEY, api_base=settings.DEEPSEEK_API_BASE)
        app.state.deepseek = deepseek

        try:
            await app.state.deepseek.verify_connection()
            logger.info("Successfully connected to Deepseek API")
        except Exception as e:
            logger.error(f"Failed to connect to Deepseek API: {e}")
            # Re-raise to prevent app from starting in a bad state
            raise

    @app.on_event("shutdown")
    async def shutdown_event():
        deepseek = getattr(app.state, "deepseek", None)
        if deepseek:
            await deepseek.close()
            logger.info("Closed Deepseek client")

    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "service": "deepseek-agent"}

    return app


app = create_app()