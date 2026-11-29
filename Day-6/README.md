# AEGISFLOW AI – Day 6: Final Security Workflow

## Overview
AEGISFLOW AI is a cybersecurity-focused AI agent protection prototype. It evaluates proposed AI agent actions and routes them through a security workflow before they are approved.

## Objectives
- Understand workflows and AI agents.
- Build a simple Python decision router.
- Understand LangGraph state, nodes, edges, and conditional routing.
- Integrate a policy research AI agent into a workflow.
- Implement ALLOW, BLOCK, and HUMAN APPROVAL paths.
- Maintain a security audit log.

## Key Features
1. **Policy Research Agent:** Searches relevant AEGISFLOW security policies.
2. **Security Evaluation:** Applies deterministic security rules to proposed actions.
3. **Conditional Routing:** Routes each action to the correct decision path.
4. **Three Security Decisions:**
   - ALLOW – Safe action.
   - BLOCK – Clearly dangerous or unauthorized action.
   - HUMAN APPROVAL – Sensitive action requiring authorization.
5. **Audit Logging:** Records decisions and reasons in a CSV file.
6. **Workflow Diagram:** Generates a Mermaid workflow diagram when supported.

## Workflow
User Task → Policy Research Agent → Security Evaluation → Conditional Router

- ALLOW → Safe Path
- BLOCK → Blocked Path
- HUMAN APPROVAL → Approval Path

## Technologies Used
- Python
