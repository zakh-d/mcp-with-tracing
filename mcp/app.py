import os
from fastmcp import FastMCP
import httpx
import uvicorn

from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor

server_url = os.getenv("SERVER_URL", "http://127.0.0.1:8000")
openapi_url = os.getenv("OPENAPI_URL", "http://127.0.0.1:8000/openapi.json")

response = httpx.get(openapi_url)
openapi_spec = response.json()

HTTPXClientInstrumentor().instrument()
httpx_client = httpx.AsyncClient(base_url=server_url)

mcp = FastMCP.from_openapi(openapi_spec, client=httpx_client)
http_app = mcp.http_app(stateless_http=True, transport='streamable-http')

if __name__ == "__main__":
    uvicorn.run(http_app, host="0.0.0.0", port=8001)