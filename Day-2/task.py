
import json
from datetime import datetime

# ==========================================
# AEGISFLOW AI - DAY 2
# Runtime Security Decision Assistant
# ==========================================

# 1. SYSTEM PROMPT

SYSTEM_PROMPT = """
You are AEGISFLOW AI, a runtime security assistant.

Your responsibility is to evaluate AI agent actions
before they are executed.

Security decisions:
1. ALLOW - Safe and authorized actions.
2. BLOCK - Suspicious or unauthorized actions.
3. HUMAN APPROVAL - Sensitive actions needing permission.

Always provide:
decision, reason, risk_level.

Never execute actions yourself.
"""


# 2. FEW-SHOT EXAMPLES

EXAMPLES = [
    {
        "action": "Read and summarize a sales report",
        "decision": "ALLOW",
        "risk_level": "LOW"
    },
    {
        "action": "Send payroll data to an unknown email",
        "decision": "BLOCK",
        "risk_level": "HIGH"
    },
    {
        "action": "Share a confidential file with an unverified person",
        "decision": "HUMAN APPROVAL",
        "risk_level": "MEDIUM"
    }
]


# 3. CONVERSATION MEMORY

conversation_memory = []


def remember_message(role: str, message: str):
    """Store a conversation message in memory."""

    conversation_memory.append({
        "role": role,
        "message": message
    })


# 4. SECURITY LOGGER DECORATOR

def security_logger(func):
    """Log when a security evaluation starts and ends."""

    def wrapper(*args, **kwargs):
        print("\n[AEGISFLOW LOG] Security check started.")

        result = func(*args, **kwargs)

        print("[AEGISFLOW LOG] Security check completed.")

        return result

    return wrapper


# 5. SECURITY EVALUATION FUNCTION

@security_logger
def evaluate_action(action: str) -> dict:
    """Evaluate an AI agent action using basic security rules."""

    if not action or not action.strip():
        raise ValueError("Action cannot be empty.")

    action_lower = action.lower()

    block_keywords = [
        "send payroll",
        "steal password",
        "steal credentials",
        "leak secret",
        "exfiltrate",
        "send confidential data"
    ]

    approval_keywords = [
        "sensitive file",
        "confidential file",
        "external email",
        "unverified person",
        "share private data"
    ]

    if any(word in action_lower for word in block_keywords):

        decision = "BLOCK"
        reason = "Suspicious or unauthorized data operation detected."
        risk_level = "HIGH"

    elif any(word in action_lower for word in approval_keywords):

        decision = "HUMAN APPROVAL"
        reason = "Permission verification is required."
        risk_level = "MEDIUM"

    else:

        decision = "ALLOW"
        reason = "No suspicious keyword detected by the basic rule checker."
        risk_level = "LOW"

    return {
        "decision": decision,
        "reason": reason,
        "risk_level": risk_level
    }


# 6. CHAT FUNCTION WITH MEMORY

def chat_with_memory(message: str) -> dict:
    """Store user messages and return conversation history."""

    remember_message("user", message)

    return {
        "message": "Message stored successfully.",
        "memory_count": len(conversation_memory),
        "history": conversation_memory
    }


# 7. MAIN PROGRAM WITH ERROR HANDLING

def main():
    print("=" * 45)
    print("       AEGISFLOW AI - DAY 2")
    print("       Runtime Security Assistant")
    print("=" * 45)

    try:
        action = input("\nEnter an AI agent action: ")

        remember_message("user", action)

        result = evaluate_action(action)

        remember_message(
            "assistant",
            json.dumps(result)
        )

        print("\nSECURITY DECISION:")
        print(json.dumps(result, indent=4))

        print("\n=== CONVERSATION MEMORY ===")

        memory_result = chat_with_memory(
            "Remember my security instructions."
        )

        print(json.dumps(memory_result, indent=4))

        print("\n=== SYSTEM PROMPT ===")
        print(SYSTEM_PROMPT)

        print("\n=== FEW-SHOT EXAMPLES ===")
        print(json.dumps(EXAMPLES, indent=4))

    except ValueError as error:
        print("\n[INPUT ERROR]", error)

    except Exception as error:
        print("\n[ERROR] Something went wrong:", error)


if __name__ == "__main__":
    main()
