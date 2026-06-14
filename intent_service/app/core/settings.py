from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SERVICE_NAME: str = "Banking Intent Service"
    GRPC_HOST: str = "0.0.0.0"
    GRPC_PORT: int = 50051

    OLLAMA_BASE_URL: str = "http://localhost:11434"
    INTENT_MODEL_NAME: str = "gpt-oss:20b"
    OLLAMA_TIMEOUT: float = 30.0


settings = Settings()
