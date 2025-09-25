from mcp.server.fastmcp import FastMCP
import tools

mcp = FastMCP("system info mcp")
mcp.add_tool(tools.get_system_info)


def main():
    print("Hello from ai-mcp!")
    mcp.run("stdio")


if __name__ == "__main__":
    main()
