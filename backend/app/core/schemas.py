from pydantic import BaseModel, Field
from typing import List, Optional

# Các Schema cho từng Node
class IntentResult(BaseModel):
    intent: str
    confidence: float
    reason: Optional[str] = None

class PriorityResult(BaseModel):
    priority: str 
    reason: str

class PolicyResult(BaseModel):
    policy_content: str
    source_link: Optional[str] = None

class DraftResult(BaseModel):
    draft_reply: str
    missing_info: List[str] = Field(default_factory=list)
    next_action: str = "continue_workflow"

class ValidationResult(BaseModel):
    is_valid: bool
    feedback: Optional[str] = None

class RoutingResult(BaseModel):
    decision: str 
    target: str

# Schema cho toàn bộ luồng xử lý (Workflow Trace)
class WorkflowTrace(BaseModel):
    intent_output: Optional[IntentResult] = None
    priority_output: Optional[PriorityResult] = None
    policy_output: Optional[PolicyResult] = None
    draft_output: Optional[DraftResult] = None
    validation_output: Optional[ValidationResult] = None
    routing_output: Optional[RoutingResult] = None

class AgentRequest(BaseModel):
    query: str = Field(..., min_length=1)

class AgentResponse(BaseModel):
    request_id: str
    final_response: str
    decision: str
    next_action: str
    trace: WorkflowTrace
