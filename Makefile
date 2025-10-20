.PHONY: run-api
run-api:
	uv run opentelemetry-instrument \
		--traces_exporter otlp \
		--logs_exporter otlp \
		--metrics_exporter otlp \
		--service_name api-server \
		uv run api/app.py

.PHONY: run-mcp
run-mcp:
	uv run opentelemetry-instrument \
		--traces_exporter otlp \
		--logs_exporter otlp \
		--metrics_exporter otlp \
		--service_name mcp-server \
		uv run mcp/app.py