# 🧠 使用 MCP（Model Context Protocol）搭配 LangChain

本專案示範如何在 LangChain Agent 中使用 MCP（Model Context Protocol） 的基礎用法，並透過多個 MCP Server（本地與遠端）作為工具提供者。

此範例展示了如何：

- 使用 FastMCP 啟動 MCP Server
- 透過 MultiServerMCPClient 連接多個 MCP Server
- 將 MCP 工具暴露給 LangChain Agent 使用
- 讓 LLM 能夠跨 MCP Server 自動呼叫工具

⚠️ 本章節僅涵蓋 基礎 MCP 使用方式。後續將加入更進階的 外部 MCP 工具整合、複雜工具鏈（Tool Chaining）以及實務應用範例，因此整體架構與說明皆可持續擴充。

## 📦 什麼是 MCP？

Model Context Protocol（MCP） 是一種標準化協議，用於以結構化的方式，將 工具（Tools）、資源（Resources） 與 提示（Prompts） 暴露給大型語言模型（LLM）。

透過 MCP：

- 🔌 工具邏輯獨立於 LLM 本身（LLM 不直接實作工具）
- 🌍 MCP Server 可在本地或遠端執行
- 🔍 Client 可在執行時動態探索可用工具
- 🧠 LLM 可在不需硬編碼 function schema 的情況下呼叫工具

此設計使 MCP 特別適合用於：

- 多工具、多服務整合
- agent 架構
- 可擴展的 AI 系統設計

## 基本範例

    src/langchain_mcp_basic/

啟動服務:

    工具服務:
    - 1. python -m src.langchain_mcp_basic.math_server
    - 2. python -m src.langchain_mcp_basic.weather_server

    Agent 服務:
    - python -m src.langchain_mcp_basic.main

## 進階範例

### 在工具中加入API KEY

    src/langchain_mcp_authentication/

### 第三方服務

#### alphavantage
    
    src/langchain_mcp_authentication/main_alphavantage.py
    
調用全工具: 

"url": f"https://mcp.alphavantage.co/mcp?apikey={os.environ['ALPHAVANTAGE_API_KEY']}"

限制工具種類:

https://mcp.alphavantage.co/#core_stock_apis

譬如說想要調動的工具只限於 core_stock_apis 這個類別

"url": f"https://mcp.alphavantage.co/mcp?apikey={os.environ['ALPHAVANTAGE_API_KEY']}&categories=core_stock_apis"


#### firecrawl
    
    src/langchain_mcp_authentication/main_firecrawl.py

MCP 工具 Endpoints: https://docs.firecrawl.dev/mcp-server

工具:

>- firecrawl_scrape
>- firecrawl_map
>- firecrawl_search
>- firecrawl_crawl
>- firecrawl_check_crawl_status
>- firecrawl_extract
>- firecrawl_agent
>- firecrawl_agent_status

