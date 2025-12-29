import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient  
from langchain.agents import create_agent
from langchain_core.messages import ToolMessage

from src.io.path_definition import get_file
from src.initialization import credential_init

credential_init()


async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "stdio",  # ✅ works in terminal
                "command": "python",
                "args": [get_file(os.path.join("src", "langchain_mcp_authentication", "math_server.py"))],
            },
            "weather": {
                "transport": "http",
                "url": "http://localhost:8000/mcp",
                "headers": {
                    "x-api-key": "super-secret-key"
                }
            },
            "deepwiki": {
                "transport": "http",
                "url": "https://mcp.deepwiki.com/mcp",
            },
            "alphavantage": {
                "transport": "http",
                "url": "https://mcp.alphavantage.co/mcp?apikey=PANYFYFKU4TE68F6",
            }
        }
    )

    tools = await client.get_tools()

    agent = create_agent(
        "gpt-4o-mini",
        tools
    )

    # Example agent usage (optional)
    # result = await agent.ainvoke(
    # {"messages": [{"role": "user", "content": "what is the weather in nyc?"}]}
    #
    result = await agent.ainvoke(
    {"messages": [{"role": "user", "content": "What is the recent Brent oil price"}]}
    )

    print(result)

if __name__ == "__main__":
    asyncio.run(main())