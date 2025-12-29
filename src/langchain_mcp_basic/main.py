import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient  
from langchain.agents import create_agent

from src.io.path_definition import get_file
from src.initialization import credential_init

credential_init()


async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "stdio",  # ✅ works in terminal
                "command": "python",
                "args": [get_file("math_server.py")],
            },
            "weather": {
                "transport": "http",
                "url": "http://localhost:8000/mcp",
            },
        }
    )

    tools = await client.get_tools()

    agent = create_agent(
        "gpt-4o-mini",
        tools
    )

    # Example agent usage (optional)
    result = await agent.ainvoke(
    {"messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]}
    )

    print(result)

if __name__ == "__main__":
    asyncio.run(main())