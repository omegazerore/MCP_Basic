from fastmcp import FastMCP
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware

mcp = FastMCP("Weather")

API_KEY = "super-secret-key"


class ApiKeyMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Optional: allow health / root
        if request.url.path in {"/", "/health"}:
            return await call_next(request)

        if request.headers.get("x-api-key") != API_KEY:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or missing API key",
            )

        return await call_next(request)


@mcp.tool()
async def get_weather(location: str) -> str:
    """Get weather for location."""
    return "It's always sunny in New York"


if __name__ == "__main__":
    mcp.run(transport="streamable-http",
            middleware=[(ApiKeyMiddleware, (), {})])