import httpx
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class DeepseekAPI:
    def __init__(self, api_key: str, api_base: str = "https://api.deepseek.com/v1"):
        self.api_key = api_key
        self.api_base = api_base
        self.client = httpx.AsyncClient(
            base_url=api_base,
            headers={"Authorization": f"Bearer {api_key}"}
        )

    async def verify_connection(self) -> bool:
        """Verify connection to Deepseek API"""
        try:
            # Make a simple API call to verify connection
            response = await self.client.get("/models")
            response.raise_for_status()
            return True
        except Exception as e:
            logger.error(f"Failed to verify Deepseek API connection: {e}")
            raise

    async def chat_completion(
        self,
        messages: list[Dict[str, str]],
        model: str = "deepseek-chat",
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> Dict[str, Any]:
        """
        Create a chat completion using Deepseek's API
        """
        try:
            data = {
                "model": model,
                "messages": messages,
                "temperature": temperature,
            }
            if max_tokens:
                data["max_tokens"] = max_tokens

            response = await self.client.post(
                "/chat/completions",
                json=data,
                timeout=30.0
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Chat completion failed: {e}")
            raise

    async def create_embedding(
        self,
        text: str,
        model: str = "deepseek-embedding"
    ) -> Dict[str, Any]:
        """
        Create embeddings using Deepseek's API
        """
        try:
            response = await self.client.post(
                "/embeddings",
                json={
                    "model": model,
                    "input": text
                }
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Embedding creation failed: {e}")
            raise

    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()