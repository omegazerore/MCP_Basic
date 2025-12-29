# https://mcp.alphavantage.co/#core_stock_apis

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
            "firecrawl": {
                "transport": "http",
                "url": "https://mcp.firecrawl.dev/v2/mcp",
                "headers": {
                    "Authorization": f"Bearer {os.environ['FIRECRAWL_API_KEY']}"
                },
            }
        }
    )

    tools = await client.get_tools()

    # agent = create_agent(
    #     "gpt-4o-mini",
    #     tools
    # )

    docs = await tools[0].ainvoke({"url": "https://warhammer40k.fandom.com/wiki/Titan",
              "formats": ["markdown"]})

    print(docs)

if __name__ == "__main__":
    asyncio.run(main())