# API Gateway

FastAPI service for the Banking AI-Agent workflow.

Endpoints:

- `GET /health`
- `GET /config`
- `POST /run-agent`
- `POST /api/chat`

Run locally:

```bash
pip install -r requirements.txt
python run.py
```

The gateway expects:

- `INTENT_SERVICE_HOST` and `INTENT_SERVICE_PORT` for the gRPC Intent Service.
- `OLLAMA_BASE_URL` for the Ollama HTTP API.
