from builtins import mcp

@mcp.tool()
def create_user(name, email):
    return {"name": name, "email": email}

@mcp.tool()
def list_users():
    return ["user1", "user2"]
