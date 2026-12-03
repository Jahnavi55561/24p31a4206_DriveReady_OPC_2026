
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt


class AegisState(TypedDict, total=False):
    user_task: str
    action: str
    data_sensitivity: str
    destination: str
    decision: str
    reason: str
    approved: bool
    result: str


# Stage 1: Agent prepares an action
def agent_prepare(state: AegisState) -> dict:
    return {
        "action": state["action"],
        "reason": "Agent submitted an action for security review."
    }


# Stage 2: AEGISFLOW security review
def security_review(state: AegisState) -> dict:
    action = state["action"].lower()
    sensitivity = state["data_sensitivity"].lower()
    destination = state["destination"].lower()

    if sensitivity == "confidential" and destination == "external":
        return {
            "decision": "BLOCK",
            "reason": "Confidential data cannot be sent to an external destination."
        }

    if sensitivity == "sensitive" or action in (
        "send_email", "delete_file", "transfer_data"
    ):
        return {
            "decision": "HUMAN APPROVAL",
            "reason": "This action requires owner approval."
        }

    return {
        "decision": "ALLOW",
        "reason": "Action passed the security policy checks."
    }


# Stage 3: Ask owner before sensitive action
def owner_approval(state: AegisState) -> dict:
    answer = interrupt({
        "question": "Do you approve this action?",
        "action": state["action"],
        "reason": state["reason"]
    })

    approved = str(answer).strip().lower() in ("yes", "y")

    return {"approved": approved}


# Stage 4: Mock protected tool execution
def execute_action(state: AegisState) -> dict:
    return {
        "result": "Action executed successfully (simulation)."
    }


def block_action(state: AegisState) -> dict:
    return {
        "result": "Action blocked. No tool was executed."
    }


def after_review(state: AegisState) -> str:
    if state["decision"] == "BLOCK":
        return "block"

    if state["decision"] == "HUMAN APPROVAL":
        return "approval"

    return "execute"


def after_approval(state: AegisState) -> str:
    return "execute" if state["approved"] else "block"


# Build AEGISFLOW graph
builder = StateGraph(AegisState)

builder.add_node("agent_prepare", agent_prepare)
builder.add_node("security_review", security_review)
builder.add_node("owner_approval", owner_approval)
builder.add_node("execute", execute_action)
builder.add_node("block", block_action)

builder.add_edge(START, "agent_prepare")
builder.add_edge("agent_prepare", "security_review")

builder.add_conditional_edges(
    "security_review",
    after_review,
    {
        "execute": "execute",
        "approval": "owner_approval",
        "block": "block"
    }
)

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "execute": "execute",
        "block": "block"
    }
)

builder.add_edge("execute", END)
builder.add_edge("block", END)

graph = builder.compile(checkpointer=InMemorySaver())
