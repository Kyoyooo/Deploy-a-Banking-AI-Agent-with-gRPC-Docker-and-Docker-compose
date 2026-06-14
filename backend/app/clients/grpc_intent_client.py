import sys
from pathlib import Path

import grpc

from app.core.schemas import IntentResult
from app.core.settings import settings

PROTO_DIR = Path(__file__).resolve().parents[1] / "intent_grpc"
if str(PROTO_DIR) not in sys.path:
    sys.path.insert(0, str(PROTO_DIR))

import intent_service_pb2  # noqa: E402
import intent_service_pb2_grpc  # noqa: E402


class GrpcIntentClient:
    def __init__(self):
        self.address = f"{settings.INTENT_SERVICE_HOST}:{settings.INTENT_SERVICE_PORT}"
        self.timeout = settings.INTENT_SERVICE_TIMEOUT
        print(f"[*] Intent gRPC client connected to {self.address}")

    def predict_intent(self, message: str) -> IntentResult:
        try:
            with grpc.insecure_channel(self.address) as channel:
                stub = intent_service_pb2_grpc.IntentServiceStub(channel)
                response = stub.IntentRecognizer(
                    intent_service_pb2.IntentRequest(message=message),
                    timeout=self.timeout,
                )
            return IntentResult(
                intent=response.intent or "unknown_intent",
                confidence=float(response.confidence),
                reason=response.reason or None,
            )
        except grpc.RpcError as exc:
            details = exc.details() or str(exc)
            print(f"[Intent gRPC Error] {details}")
            return IntentResult(
                intent="error_connection",
                confidence=0.0,
                reason=f"Cannot reach Intent Service at {self.address}: {details}",
            )
