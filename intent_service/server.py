from concurrent import futures

import grpc

import intent_service_pb2
import intent_service_pb2_grpc
from app.core.settings import settings
from app.nodes.intent_node import IntentNode


class IntentService(intent_service_pb2_grpc.IntentServiceServicer):
    def __init__(self):
        self.intent_node = IntentNode()

    def IntentRecognizer(self, request, context):
        result = self.intent_node.process(request.message)
        return intent_service_pb2.IntentResponse(
            intent=result.intent,
            confidence=result.confidence,
            reason=result.reason,
        )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    intent_service_pb2_grpc.add_IntentServiceServicer_to_server(
        IntentService(),
        server,
    )
    address = (
        f"[::]:{settings.GRPC_PORT}"
        if settings.GRPC_HOST in {"0.0.0.0", "::"}
        else f"{settings.GRPC_HOST}:{settings.GRPC_PORT}"
    )
    server.add_insecure_port(address)
    server.start()
    print(f"[*] {settings.SERVICE_NAME} is listening on {address}")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
