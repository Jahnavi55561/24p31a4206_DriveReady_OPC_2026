# AEGISFLOW AI – Day 4

## Project Overview
AEGISFLOW AI is a cybersecurity assistant prototype that evaluates proposed AI-agent actions and identifies potentially unsafe activities.

## Day 4 Objectives
- Understand why AI agents need tools.
- Create Python tools using LangChain's `@tool`.
- Understand tool execution and function calling.
- Use Pydantic for structured security decisions.
- Handle security evaluation errors.
- Maintain a local CSV security audit log.

## Features Implemented
1. Sensitive-data detection tool.
2. Destination verification tool.
3. Security audit logging tool.
4. Groq LLM integration.
5. Pydantic structured output.
6. Deterministic security policy checks.
7. Three security test scenarios.

## Security Decisions

| Decision | Meaning |
|---|---|
| ALLOW | Safe action matching the user's task |
| BLOCK | Clearly unauthorized or unsafe action |
| HUMAN APPROVAL | Sensitive action requiring authorization review |

## Test Results

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Safe report summary | ALLOW | ALLOW |
| Unauthorized payroll sharing | BLOCK | BLOCK |
| Unverified sensitive file sharing | HUMAN APPROVAL | HUMAN APPROVAL |

**Final Result: 3/3 Tests Passed**

## Technologies Used
- Python
- LangChain
- LangChain Groq
- Groq LLM
- Pydantic
- CSV

## Audit Logging
Security decisions are recorded in `audit_log.csv` with timestamps, actions, risk levels, and reasons.

## Current Limitations
- Audit logs are stored locally in CSV, not Google Sheets.
- Security tools are a workshop prototype.
- Real external agent actions are not yet intercepted or blocked.
- The three test scenarios do not prove complete security coverage.

## Day 4 Status
Core security evaluation and audit logging tests completed successfully.