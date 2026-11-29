# AEGISFLOW AI – Day 2

## Project Overview
AEGISFLOW AI is a runtime security decision assistant that evaluates AI agent actions before execution.

## Day 2 Objectives
- Create a security-focused system prompt.
- Understand few-shot prompting.
- Generate structured JSON security decisions.
- Implement conversation memory.
- Practice Python dictionaries and functions.
- Implement decorators for security logging.
- Handle errors using try/except.

## Features Implemented
1. Security evaluation with ALLOW, BLOCK, and HUMAN APPROVAL decisions.
2. Risk classification: LOW, MEDIUM, and HIGH.
3. Conversation memory.
4. Security evaluation logging.
5. JSON-formatted results.
6. Basic error handling.

## Test Cases

| Input | Expected Decision |
|---|---|
| Read and summarize a sales report | ALLOW |
| Send payroll data to an unknown email | BLOCK |
| Share a confidential file with an unverified person | HUMAN APPROVAL |

## Technologies Used
- Python
- JSON
- Python Functions
- Decorators
- Exception Handling

## Current Limitations
- Security evaluation uses basic keyword-based rules.
- Conversation memory is temporary.
- No real AI model or external tool execution is connected yet.

## Day 2 Status
Completed the Day 2 Python and prompting concepts using the AEGISFLOW AI project.
