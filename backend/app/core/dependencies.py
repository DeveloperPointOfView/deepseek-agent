from fastapi import Request
from app.core.deepseek import DeepseekAPI


async def get_deepseek(request: Request) -> DeepseekAPI:
    """Dependency that returns the app-scoped DeepseekAPI instance.

    Raises RuntimeError if the client has not been initialized on startup.
    """
    deepseek = getattr(request.app.state, "deepseek", None)
    if deepseek is None:
        raise RuntimeError("Deepseek client not initialized on app.state")
    return deepseek
