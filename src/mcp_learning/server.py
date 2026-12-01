from fastmcp import FastMCP
mcp = FastMCP("mcp_learning")

@mcp.tool
def hello(name: str):
    """Say hello to someone."""
    return f"Hello, {name}!"

def main() ->None:
    mcp.run()
