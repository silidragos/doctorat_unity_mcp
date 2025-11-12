from fastmcp import FastMCP
import logging

logging.basicConfig(filename="mcp_server.log", level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
def log(msg):
    logging.info(msg)
    print(msg)

mcp = FastMCP("UnityMCP")

@mcp.tool(description="Move the agent within the Unity environment.")
async def walk(direction: str, distance: float):
    """
    Move the agent in a direction.
    
    Args:
        direction: One of "forward", "backward", "left", "right"
        distance: Distance in Unity units (meters)
    """
    log(f"Moving the agent in the {direction} direction by {distance} units.")
    # TODO: Send command to Unity
    return {"status": "success", "action": "walk", "direction": direction, "distance": distance}

@mcp.tool(description="Rotate the agent around its Y axis.")
async def rotateY(angle: float):
    """
    Rotate the agent around its vertical (Y) axis.
    
    Args:
        angle: Rotation angle in degrees (positive = clockwise, negative = counter-clockwise)
    """
    log(f"Rotating the agent around its Y axis by {angle} degrees.")
    # TODO: Send command to Unity
    return {"status": "success", "action": "rotate", "angle": angle}

@mcp.tool(description="Get the current position and orientation of the agent.")
async def get_position():
    """
    Returns the agent's current position (x, y, z) and rotation (yaw) in the Unity environment.
    """
    # TODO: Get actual data from Unity
    # For now, return mock data
    position = {"x": 0.0, "y": 0.0, "z": 0.0}
    rotation = {"yaw": 0.0}  # degrees
    
    log(f"Agent position: {position}, rotation: {rotation}")
    return {
        "position": position,
        "rotation": rotation
    }

@mcp.tool(description="Get visual information from the camera, optionally filtered by a specific query or focus.")
async def get_visual_information(query: str = ""):
    """
    Returns comprehensive visual information from Unity's main camera.
    
    Args:
        query: Optional query to focus the visual analysis (e.g., "describe the table", 
               "what's on the left side", "find red objects")
    
    Returns:
        Structured visual data including scene description and detected objects,
        optionally filtered or focused based on the query.
    """
    # TODO: Get actual camera data from Unity
    # TODO: Use the query parameter to filter or focus the visual information
    # For example, if query="find red objects", only return red objects
    
    log(f"Getting visual information" + (f" with query: {query}" if query else ""))
    
    visual_data = {
        "timestamp": "2024-01-01T00:00:00Z",  # TODO: Real timestamp
        "query": query if query else "general view",
        "scene_description": "Indoor room with furniture. Well-lit environment.",
        "objects_detected": [
            {"name": "Table", "confidence": 0.95},
            {"name": "Chair", "confidence": 0.89},
            {"name": "Lamp", "confidence": 0.78}
        ],
        "lighting": "bright",
        "camera_info": {
            "position": {"x": 0, "y": 1.6, "z": 0},  # Eye level
            "rotation": {"yaw": 0},
            "field_of_view": 60
        }
    }
    
    # TODO: Filter objects or adjust description based on query
    # Example: if "red" in query.lower(), filter for red objects
    
    return visual_data

if __name__ == "__main__":
    mcp.run()