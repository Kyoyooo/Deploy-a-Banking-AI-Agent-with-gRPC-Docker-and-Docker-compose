# Video Demonstration Script

Recommended length: 2-3 minutes.

## 1. Architecture overview
Show the project structure and explain:

- `api-gateway`: FastAPI entrypoint and workflow orchestrator.
- `intent-service`: standalone gRPC service for intent detection.
- `ollama`: HTTP model server for response generation.
- `frontend`: Streamlit user interface.

## 2. Run with Docker Compose
```bash
docker compose up -d ollama
docker compose exec ollama ollama pull gpt-oss:20b
docker compose up -d --build
docker compose ps
```

## 3. Call the API Gateway
```bash
curl -X POST http://localhost:8000/run-agent \
  -H "Content-Type: application/json" \
  -d '{"query":"My card was stolen and I see an unauthorized transaction."}'
```

## 4. Show final workflow output
Highlight:

- predicted intent and confidence.
- priority and policy.
- draft response.
- validation result.
- routing decision and next action.

## 5. Show the frontend
Open:

```text
http://localhost:8501
```

Submit the same customer message and show the final response plus workflow trace.
