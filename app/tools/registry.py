from app.tools.search_tools import get_search_tools

async def get_advanced_tools(mcp_client):
    return [
        *await get_search_tools(),
        *mcp_client.get_tools()
    ]

async def get_basic_tools(mcp_client):
    return [
        *await get_search_tools(),
        *mcp_client.get_tools("mem0"),
    ]
