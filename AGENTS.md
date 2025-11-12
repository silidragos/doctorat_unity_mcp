This is an agents control MCP project in Python. 
We have two subdmodules:
- unity_mcp_agent that is the actual MCP server
- unity_mcp_client that is where the agentic logic happens.

AFFECT ONLY @unity_mcp_client/ subproject.
ADD LOG LINES so we always know what is happening.
DO NOT WRITE TESTS.
DO NOT WRITE DOCUMENTATION


+ # Unity MCP Agent - Coding Guidelines
+ 
+ ## Scope
+ AFFECT ONLY @unity_mcp_client/ subproject (not unity_mcp_agent/).
+ 
+ ## Build/Run Commands
+ - Install: `poetry install`
+ - Run client: `poetry run python unity_mcp_client`
+ - No tests (DO NOT WRITE TESTS)
+ 
+ ## Code Style
+ - Python 3.10+ with type hints on function signatures
+ - Async/await for all I/O operations
+ - Imports: stdlib first, then third-party (fastmcp, websockets), then local
+ - Use descriptive variable names (e.g., `target_object`, `visual_data`, `max_iterations`)
+ - Add docstrings to functions with Args/Returns sections
+ - ADD LOG LINES with print() statements so we always know what is happening
+ - Use emoji in print statements for clarity (🔍 search, ✅ success, ❌ failure, 📷 visual, 🔄 rotation)
+ 
+ ## Error Handling
+ - Use try/except with traceback.print_exc() for debugging
+ - Return structured dicts from functions ({"status": "success", ...})
+ - Exit codes: 0 for success, 1 for failure
+ 
+ ## Documentation
+ DO NOT WRITE DOCUMENTATION (no README updates, no separate docs)


## GOOD TO KNOW

### FASTMCP communication
The fastmcp.Client.call_tool() function doesn’t take keyword arguments — it only accepts a dictionary of parameters as its second argument.

So instead of this:
`await client.call_tool("walk", direction=direction, distance=distance)`

You need to pass the arguments as a dict, like this:
`await client.call_tool("walk", {"direction": direction, "distance": distance})`