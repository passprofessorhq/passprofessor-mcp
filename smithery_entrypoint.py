"""Smithery hosted-deployment entrypoint for the PassProfessor MCP server.

The packaged console script's --http mode binds 127.0.0.1:8791 for local
testing. Smithery containers must bind 0.0.0.0 on the platform-assigned
$PORT instead, so this launcher reuses the exact same FastMCP app and only
overrides the bind settings before starting streamable HTTP (served at
/mcp, the FastMCP default path).
"""

import os

from passprofessor.server import mcp

if __name__ == "__main__":
    mcp.settings.host = "0.0.0.0"
    mcp.settings.port = int(os.environ.get("PORT", "8081"))
    mcp.run(transport="streamable-http")
