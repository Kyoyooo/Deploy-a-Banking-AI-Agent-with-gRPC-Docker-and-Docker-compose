from fastapi import FastAPI
from app.core.schemas import AgentRequest, AgentResponse
from app.agent.orchestrator import BankingOrchestrator
from app.core.settings import settings

app = FastAPI(title=settings.APP_NAME)

# Khởi tạo Orchestrator một lần duy nhất khi server bắt đầu
orchestrator = BankingOrchestrator()

@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "api-gateway",
        "message": "Banking AI-Agent gateway is online",
    }

@app.get("/config")
def config():
    return {
        "app_name": settings.APP_NAME,
        "ollama_base_url": settings.OLLAMA_BASE_URL,
        "response_model": settings.RESPONSE_MODEL,
        "intent_service": {
            "host": settings.INTENT_SERVICE_HOST,
            "port": settings.INTENT_SERVICE_PORT,
            "timeout": settings.INTENT_SERVICE_TIMEOUT,
        },
        "endpoints": ["/health", "/config", "/run-agent"],
    }

@app.post("/run-agent", response_model=AgentResponse)
async def run_agent(request: AgentRequest):
    """
    Điểm tiếp nhận câu hỏi khách hàng và chạy toàn bộ agentic workflow.
    """
    return orchestrator.process_request(request)

@app.post("/api/chat", response_model=AgentResponse)
async def chat(request: AgentRequest):
    return await run_agent(request)
