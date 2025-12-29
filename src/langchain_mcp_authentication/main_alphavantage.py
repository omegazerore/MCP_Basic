# https://mcp.alphavantage.co/#core_stock_apis

import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient  
from langchain.agents import create_agent

from src.initialization import credential_init

credential_init()


async def main():
    client = MultiServerMCPClient(
        {
            "alphavantage": {
                "transport": "http",
                "url": f"https://mcp.alphavantage.co/mcp?apikey={os.environ['ALPHAVANTAGE_API_KEY']}&categories=core_stock_apis",
            }
        }
    )

    tools = await client.get_tools()

    agent = create_agent(
        "gpt-4o-mini",
        tools
    )

    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is the recent Brent oil price"}]}
    )

    print(result)

if __name__ == "__main__":
    asyncio.run(main())