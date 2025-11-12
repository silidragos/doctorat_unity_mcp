"""
Search Agent for Unity MCP
Searches for objects by rotating and analyzing visual information.
"""
import asyncio
import sys
from pathlib import Path
from fastmcp import Client
import json


async def search_for_object(target_object: str, max_iterations: int = 20):
    """
    Search for a target object by rotating and checking visual information.
    
    Args:
        target_object: Name of the object to find (e.g., "remote control", "table")
        max_iterations: Maximum number of search iterations
    
    Returns:
        True if object found, False otherwise
    """
    # Get the project root and server path
    project_root = Path(__file__).parent.parent
    server_path = project_root / "unity_mcp_agent" / "__main__.py"
    
    print(f"🔍 Starting search for: {target_object}")
    print(f"📍 Max iterations: {max_iterations}\n")
    
    # Connect to MCP server
    async with Client(str(server_path)) as client:
        # Get list of available tools
        tools = await client.list_tools()
        print("🛠️  Available Tools:")
        for tool in tools:
            print(f"   • {tool.name}: {tool.description}")
        print()
        
        total_rotation = 0  # Track total rotation
        
        for iteration in range(1, max_iterations + 1):
            print(f"{'='*60}")
            print(f"Iteration {iteration}/{max_iterations}")
            print(f"{'='*60}")
            
            # Step 1: Get Visual Information
            print("\n📷 Getting visual information...")
            visual_data = await client.call_tool(
                "get_visual_information",
                query=f"Is there a {target_object} visible?"
            )
            
            print(f"Scene: {visual_data.get('scene_description', 'N/A')}")
            print(f"Objects detected: {len(visual_data.get('objects_detected', []))}")
            
            # Display detected objects
            for obj in visual_data.get('objects_detected', []):
                obj_name = obj.get('name', 'Unknown')
                confidence = obj.get('confidence', 0)
                print(f"  • {obj_name} (confidence: {confidence:.2f})")
            
            # Step 2: Check if target object is found
            objects_detected = visual_data.get('objects_detected', [])
            found = any(
                target_object.lower() in obj.get('name', '').lower()
                for obj in objects_detected
            )
            
            if found:
                print(f"\n✅ SUCCESS! Found {target_object}!")
                print(f"Total rotation: {total_rotation} degrees")
                print(f"Iterations taken: {iteration}")
                return True
            
            print(f"\n❌ {target_object} not found in current view")
            
            # Step 3: Decide rotation amount
            # Simple strategy: rotate 45 degrees each time to scan 360°
            rotation_angle = 45
            
            print(f"\n🔄 Deciding to rotate {rotation_angle} degrees...")
            
            # Step 4: Execute rotation
            print(f"Executing: rotateY({rotation_angle})")
            result = await client.call_tool("rotateY", angle=rotation_angle)
            total_rotation += rotation_angle
            
            print(f"Rotation result: {result.get('status', 'unknown')}")
            print(f"Total rotation so far: {total_rotation} degrees")
            
            # Step 5: Wait before next iteration
            print("\n⏳ Waiting 1 second...\n")
            await asyncio.sleep(1)
        
        # If we get here, object was not found
        print(f"\n{'='*60}")
        print(f"❌ SEARCH FAILED")
        print(f"{target_object} not found after {max_iterations} iterations")
        print(f"Total rotation: {total_rotation} degrees")
        print(f"{'='*60}")
        return False


async def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python search_agent.py 'object_name'")
        print("Example: python search_agent.py 'remote control'")
        print("Example: python search_agent.py 'table'")
        sys.exit(1)
    
    target_object = sys.argv[1]
    
    try:
        found = await search_for_object(target_object)
        sys.exit(0 if found else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Search interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())