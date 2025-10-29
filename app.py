from fastapi import FastAPI
from fastmcp import FastMCP

# --- MCP setup ---
mcp = FastMCP("My MCP Server")

@mcp.tool()
def greet(name: str) -> str:
    return f"Hello, {name}!"

# --- FastAPI wrapper ---
app = FastAPI(title="FastMCP + FastAPI Wrapper")

@app.get("/")
def home():
    return {"message": "Welcome to FastMCP via FastAPI!"}

@app.get("/greet/{name}")
def greet_user(name: str):
    """Expose the MCP greet tool as an HTTP route."""
    # Directly call the MCP tool
    result = greet(name)
    return {"result": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
