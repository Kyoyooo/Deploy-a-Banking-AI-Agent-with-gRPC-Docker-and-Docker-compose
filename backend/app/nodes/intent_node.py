from app.clients.grpc_intent_client import GrpcIntentClient
from app.core.schemas import IntentResult


class IntentNode:
    def __init__(self):
        self.client = GrpcIntentClient()

    def process(self, message: str) -> IntentResult:
        return self.client.predict_intent(message)
