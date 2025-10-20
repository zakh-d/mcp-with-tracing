import os
from fastmcp import FastMCP
import httpx


server_url = os.getenv("SERVER_URL", "http://127.0.0.1:8000")
openapi_url = os.getenv("OPENAPI_URL", "http://127.0.0.1:8000/openapi.json")


response = httpx.get(openapi_url)
openapi_spec = response.json()


httpx_client = httpx.AsyncClient(base_url=server_url)

mcp = FastMCP.from_openapi(openapi_spec, client=httpx_client)


if __name__ == "__main__":
    mcp.run("http", host="0.0.0.0", port=8001, stateless_http=True)