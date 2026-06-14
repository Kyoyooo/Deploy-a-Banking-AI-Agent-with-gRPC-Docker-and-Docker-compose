# Generated-compatible protobuf definitions for intent_service.proto.
from google.protobuf import descriptor_pb2 as _descriptor_pb2
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import message_factory as _message_factory


def _build_file_descriptor():
    file_proto = _descriptor_pb2.FileDescriptorProto()
    file_proto.name = "intent_service.proto"
    file_proto.package = "intent_classify.v1"
    file_proto.syntax = "proto3"

    request = file_proto.message_type.add()
    request.name = "IntentRequest"
    message_field = request.field.add()
    message_field.name = "message"
    message_field.number = 1
    message_field.label = _descriptor_pb2.FieldDescriptorProto.LABEL_OPTIONAL
    message_field.type = _descriptor_pb2.FieldDescriptorProto.TYPE_STRING

    response = file_proto.message_type.add()
    response.name = "IntentResponse"
    intent_field = response.field.add()
    intent_field.name = "intent"
    intent_field.number = 1
    intent_field.label = _descriptor_pb2.FieldDescriptorProto.LABEL_OPTIONAL
    intent_field.type = _descriptor_pb2.FieldDescriptorProto.TYPE_STRING

    confidence_field = response.field.add()
    confidence_field.name = "confidence"
    confidence_field.number = 2
    confidence_field.label = _descriptor_pb2.FieldDescriptorProto.LABEL_OPTIONAL
    confidence_field.type = _descriptor_pb2.FieldDescriptorProto.TYPE_FLOAT

    reason_field = response.field.add()
    reason_field.name = "reason"
    reason_field.number = 3
    reason_field.label = _descriptor_pb2.FieldDescriptorProto.LABEL_OPTIONAL
    reason_field.type = _descriptor_pb2.FieldDescriptorProto.TYPE_STRING

    service = file_proto.service.add()
    service.name = "IntentService"
    method = service.method.add()
    method.name = "IntentRecognizer"
    method.input_type = ".intent_classify.v1.IntentRequest"
    method.output_type = ".intent_classify.v1.IntentResponse"
    return file_proto


_pool = _descriptor_pool.Default()
try:
    DESCRIPTOR = _pool.Add(_build_file_descriptor())
except TypeError:
    DESCRIPTOR = _pool.FindFileByName("intent_service.proto")

IntentRequest = _message_factory.GetMessageClass(
    _pool.FindMessageTypeByName("intent_classify.v1.IntentRequest")
)
IntentResponse = _message_factory.GetMessageClass(
    _pool.FindMessageTypeByName("intent_classify.v1.IntentResponse")
)
