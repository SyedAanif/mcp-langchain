from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name='Weather')

@mcp.tool()
async def get_weather(location:str) -> str:
    """
    Retrieve the weather location.
    """
    return "It's always raining!!!"

if __name__ == "__build__":
    mcp.run(transport='streamable-http')