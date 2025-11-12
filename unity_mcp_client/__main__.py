"""
FastMCP Client for introspecting unity_mcp_agent server.
"""
import asyncio
from pathlib import Path
from fastmcp import Client


async def introspect_server():
    """Connect to MCP server and introspect capabilities."""
    
    # Get the project root (parent of unity_mcp_client)
    project_root = Path(__file__).parent.parent
    server_path = project_root / "unity_mcp_agent" / "__main__.py"
    
    print(f"Connecting to server at: {server_path}")
    print(f"Server exists: {server_path.exists()}\n")
    
    # Client will spawn the server automatically via stdio
    async with Client(str(server_path)) as client:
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


if __name__ == "__main__":
    print("=== MCP Server Introspection ===\n")
    asyncio.run(introspect_server())