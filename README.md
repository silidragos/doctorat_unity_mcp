### Setup:
To install dependencies for the `unity_mcp_client`:

1. Navigate to the project root (where `pyproject.toml` is located):

`cd <project-root>`

2. Install with Poetry:

`poetry install`

This will set up a virtual environment and install all required packages for `unity_mcp_client`.

### RUN APP
RUN command:
`poetry run python unity_cmp_client`


## PROJECT ARCHITECTURE

Unity_MCP_AGENT:
- Communication with unity
- receives commands from unity_mcp_client


UNITY_MCP_CLIENT:
- Agents think what to call from unity_mcp_agent.