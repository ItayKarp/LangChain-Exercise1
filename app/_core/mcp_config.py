import os
import json
from app._core.config import settings

MCP_SERVERS = {
    "tavily": {
        "type": "mcp",
        "server_label": "tavily",
        "server_url":f"https://mcp.tavily.com/mcp/?tavilyApiKey={settings.tavily_api_key}",
        "require_approval": "never"
    }
}