from mcp.server.fastmcp import FastMCP
import platform
import json

mcp = FastMCP("system information mcp")

@mcp.tool()
def get_system_info() ->str:
    """Retrieve system information including OS, CPU, and memory details.
    Returns:
        dict[str, str]: A dictionary containing system information.
    """
    system_info:dict[str, str] = {
        "os": platform.system(),
        "os_version": platform.version(),
        "python_version": platform.python_version(),
        "system": platform.system()
    }

    # make dict to json string
    json_string = json.dumps(system_info, indent=4)
    return json_string


if __name__ == "__main__":
    print("Hello from system information mcp")
    mcp.run("stdio")
    #print(get_system_info())
