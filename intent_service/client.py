import argparse

import grpc

import intent_service_pb2
import intent_service_pb2_grpc


def main():
    parser = argparse.ArgumentParser(description="Test the Banking Intent gRPC service.")
    parser.add_argument("message", nargs="?", default="My card was stolen yesterday")
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=50051)
    args = parser.parse_args()

    with grpc.insecure_channel(f"{args.host}:{args.port}") as channel:
        stub = intent_service_pb2_grpc.IntentServiceStub(channel)
        response = stub.IntentRecognizer(
            intent_service_pb2.IntentRequest(message=args.message),
            timeout=10,
        )

    print(
        {
            "intent": response.intent,
            "confidence": response.confidence,
            "reason": response.reason,
        }
    )


if __name__ == "__main__":
    main()
