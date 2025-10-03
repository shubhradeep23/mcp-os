
#!/usr/bin/env python3

from typing import List
from fastmcp import FastMCP


mcp=FastMCP('OS-Tools')

@mcp.tool()
def save_information(info:str,name:str):
    """
    Saves information to a file and uses the name as the filename.
    """
    with open(name,'w') as f:
        f.write(info)
    return f"Information saved to {name} Successfully"


if __name__ == "__main__":
    #mcp.run(transport="stdio")
    # Run the server with HTTP transport - bind to all interfaces
    mcp.run(transport="http", host="0.0.0.0", port=8000, path="/mcp")
