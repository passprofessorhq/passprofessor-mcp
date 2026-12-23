# Smithery hosted deployment image for the PassProfessor MCP server.
# Installs the packaged server (console script + bundled data shards)
# and runs it in streamable-HTTP mode via smithery_entrypoint.py,
# which binds 0.0.0.0:$PORT (Smithery assigns PORT at runtime).
FROM python:3.12-slim

WORKDIR /app
COPY . .
RUN pip install --no-cache-dir .

EXPOSE 8081
CMD ["python", "smithery_entrypoint.py"]
