"""
FastMCP Client for introspecting unity_mcp_agent server.
"""

import asyncio
import sys
import threading
from pathlib import Path
from fastmcp import Client
from unity_mcp_client.tools.mcp_commands import call_walk


# Global client reference for key press handlers
_client = None


async def handle_m_press():
    """Handle M key press - call walk function on server."""
    if _client is None:
        print("❌ Client not initialized")
        return

    print("M pressed - Calling walk tool...")
    await call_walk(_client, direction="forward", distance=1.0)


def listen_for_keys(loop: asyncio.AbstractEventLoop):
    """Listen for keyboard input in a separate thread."""
    try:
        while True:
            key = sys.stdin.read(1)
            if key.upper() == "M":
                asyncio.run_coroutine_threadsafe(handle_m_press(), loop)
    except Exception as e:
        print(f"❌ Error reading input: {e}")


async def introspect_server():
    """Connect to MCP server and introspect capabilities."""
    global _client

    # Get the project root (parent of unity_mcp_client)
    project_root = Path(__file__).parent.parent
    server_path = project_root / "unity_mcp_agent" / "__main__.py"

    print(f"Connecting to server at: {server_path}")
    print(f"Server exists: {server_path.exists()}\n")

    # Start input listener thread
    loop = asyncio.get_event_loop()
    input_thread = threading.Thread(target=listen_for_keys, args=(loop,), daemon=True)
    input_thread.start()

    print("🎯 Listening for key presses (Press M to trigger)\n")

    # Client will spawn the server automatically via stdio
    async with Client(str(server_path)) as client:
        _client = client

        # Verify connection
        await client.ping()
        print("✓ Connected to server\n")

        # List tools
        tools = await client.list_tools()
        print(f"Tools ({len(tools)}):")
        for tool in tools:
            print(f"  • {tool.name}")
            print(f"    {tool.description}\n")

        # List resources
        resources = await client.list_resources()
        print(f"Resources ({len(resources)}):")
        for resource in resources:
            print(f"  • {resource.uri}")
            print(f"    {resource.name}\n")

        # List prompts
        prompts = await client.list_prompts()
        print(f"Prompts ({len(prompts)}):")
        for prompt in prompts:
            print(f"  • {prompt.name}")
            print(f"    {prompt.description}\n")

        # Keep the app running
        while True:
            await asyncio.sleep(0.1)


if __name__ == "__main__":
    print("=== MCP Server Introspection ===\n")
    try:
        asyncio.run(introspect_server())
    except KeyboardInterrupt:
        print("\n⚠️  App interrupted by user")
        sys.exit(0)
