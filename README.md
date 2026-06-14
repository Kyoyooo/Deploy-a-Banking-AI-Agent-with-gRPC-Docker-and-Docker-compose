# Deploy a Banking AI-Agent with gRPC, Docker and Docker Compose

## Thông tin sinh viên
- **Họ và tên:** Võ Trần Duy Hoàng
- **MSSV:** 23120266
- **Môn học:** Ứng dụng xử lý ngôn ngữ tự nhiên trong doanh nghiệp - CSC15012
- **Giảng viên hướng dẫn:** TS. Nguyễn Hồng Bửu Long, CN. Lê Đức Khoan

## Mô tả kiến trúc microservice
Hệ thống Banking AI-Agent được triển khai theo kiến trúc nhiều service:

- **api-gateway**: FastAPI service nhận request HTTP từ người dùng, điều phối agentic workflow, gọi Intent Service bằng gRPC, gọi Ollama bằng HTTP và trả structured output.
- **intent-service**: gRPC microservice độc lập cho intent detection. Service expose RPC `IntentRecognizer`, nhận customer message và trả `intent`, `confidence`, `reason`.
- **ollama**: model server dùng cho response generation và có thể dùng cho intent classification. Mặc định project dùng model `gpt-oss:20b`.
- **frontend**: Streamlit interface để nhập câu hỏi, gọi API Gateway và xem workflow trace.

Luồng chính:

```text
User/Frontend
    -> api-gateway:8000 /run-agent
    -> intent-service:50051 IntentRecognizer
    -> priority, policy, draft, validation, routing nodes
    -> ollama:11434 /api/generate
    -> structured response
```

## Cấu trúc project
```text
.
├── backend/
│   ├── app/
│   │   ├── agent/orchestrator.py
│   │   ├── clients/grpc_intent_client.py
│   │   ├── clients/ollama_client.py
│   │   ├── core/settings.py
│   │   ├── core/schemas.py
│   │   ├── data/policies.py
│   │   ├── intent_grpc/intent_service_pb2.py
│   │   ├── intent_grpc/intent_service_pb2_grpc.py
│   │   ├── main.py
│   │   └── nodes/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── run.py
├── intent_service/
│   ├── app/
│   ├── client.py
│   ├── Dockerfile
│   ├── intent_service.proto
│   ├── intent_service_pb2.py
│   ├── intent_service_pb2_grpc.py
│   ├── Makefile
│   ├── requirements.txt
│   └── server.py
├── frontend/
│   ├── Dockerfile
│   ├── interface.py
│   └── requirements.txt
├── docker-compose.yml
├── Makefile
└── README.md
```

## API Gateway
FastAPI gateway cung cấp các endpoint:

- `GET /health`: kiểm tra service gateway.
- `GET /config`: xem cấu hình service, model và endpoint.
- `POST /run-agent`: chạy toàn bộ workflow.
- `POST /api/chat`: alias tương thích với prototype cũ.

Ví dụ gọi API:

```bash
curl -X POST http://localhost:8000/run-agent \
  -H "Content-Type: application/json" \
  -d '{"query":"My card was stolen and I see an unauthorized transaction."}'
```

## Generate gRPC code từ proto
File proto chính nằm ở `intent_service/intent_service.proto`.

Generate code cho intent-service:

```bash
cd intent_service
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. intent_service.proto
```

Hoặc chạy từ root:

```bash
make proto
```

Nếu chỉnh `.proto`, generate lại client stub cho backend:

```bash
python -m grpc_tools.protoc \
  -I intent_service \
  --python_out=backend/app/intent_grpc \
  --grpc_python_out=backend/app/intent_grpc \
  intent_service/intent_service.proto
```

## Build Docker images
Build toàn bộ hệ thống:

```bash
docker compose build
```

Build từng service:

```bash
docker compose build api-gateway
docker compose build intent-service
docker compose build frontend
```

## Chạy hệ thống bằng Docker Compose
Khởi động Ollama và tải model:

```bash
docker compose up -d ollama
docker compose exec ollama ollama pull gpt-oss:20b
```

Build và chạy toàn bộ hệ thống:

```bash
docker compose up -d --build
```

Kiểm tra service:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/config
```

Mở frontend:

```text
http://localhost:8501
```

Dừng hệ thống:

```bash
docker compose down
```

## Vai trò từng container
- **banking-api-gateway**: entrypoint HTTP, chạy FastAPI, điều phối các workflow node và trả kết quả cuối.
- **banking-intent-service**: chạy gRPC server ở port `50051`, xử lý intent detection.
- **banking-frontend**: chạy Streamlit UI ở port `8501`.
- **banking-ollama**: chạy Ollama HTTP API ở port `11434`, lưu model trong Docker volume `ollama_data`.

## Chạy local không dùng Docker
Cài dependencies cho backend và intent service:

```bash
pip install -r backend/requirements.txt
pip install -r intent_service/requirements.txt
```

Terminal 1:

```bash
cd intent_service
python server.py
```

Terminal 2:

```bash
cd backend
python run.py
```

Terminal 3:

```bash
cd frontend
streamlit run interface.py
```

## Video demonstration
Video nộp bài nên dài khoảng 2-3 phút và thể hiện:

- Tổng quan kiến trúc các service.
- Chạy hệ thống bằng `docker compose up`.
- Gọi API Gateway qua `/run-agent`.
- Hiển thị final response và workflow trace trên API hoặc frontend.

Kịch bản quay demo được chuẩn bị trong `VIDEO_DEMO.md`.
