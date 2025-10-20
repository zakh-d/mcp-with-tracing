# Run

FastAPI
```
uv run opentelemetry-instrument \
    --traces_exporter otlp \
    --service_name api-server \
    uv run api/app.py
```

FastMCP
```
uv run opentelemetry-instrument \
    --traces_exporter otlp \
    --service_name mcp-server \
    uv run mcp/app.py
```