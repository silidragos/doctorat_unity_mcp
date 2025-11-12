"""
MCP Commands - Client-side functions to call server tools.
"""

from fastmcp import Client
from pathlib import Path


async def call_walk(client: Client, direction: str, distance: float) -> dict:
    print(f"🚶 Calling walk tool: direction={direction}, distance={distance}")
    try:
        result = await client.call_tool("walk", {"direction": direction, "distance": distance})
        print(f"✅ Walk command executed: {result}")
        return result
    except Exception as e:
        print(f"❌ Error calling walk: {e}")
        import traceback

        traceback.print_exc()
        return {"status": "error", "message": str(e)}
