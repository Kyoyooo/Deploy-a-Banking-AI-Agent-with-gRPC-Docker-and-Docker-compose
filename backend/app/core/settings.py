from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Banking AI-Agent"

    # Ollama is used by the gateway for response generation.
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    RESPONSE_MODEL: str = "gpt-oss:20b"

    # The API Gateway calls the standalone Intent Service through gRPC.
    INTENT_SERVICE_HOST: str = "localhost"
    INTENT_SERVICE_PORT: int = 50051
    INTENT_SERVICE_TIMEOUT: float = 30.0

    HOST: str = "0.0.0.0"
    PORT: int = 8000

settings = Settings()
