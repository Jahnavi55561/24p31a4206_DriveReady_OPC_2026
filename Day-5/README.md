# AEGISFLOW AI – Day 5
## Memory and Retrieval-Augmented Generation (RAG)

### Overview
Day 5 focuses on building a security knowledge base for AEGISFLOW AI. The system retrieves relevant cybersecurity policies and uses them to provide context-aware answers.

### Objectives
- Understand different types of AI memory.
- Store security policies using ChromaDB.
- Understand embeddings and vector search.
- Implement document chunking.
- Build a Retrieval-Augmented Generation (RAG) system.
- Add conversation memory using LangGraph.
- Maintain separate memory for different conversation threads.

### Features Implemented
1. **Security Knowledge Base:** Stores 10 cybersecurity policies.
2. **Chunking:** Splits policy documents into smaller sections.
3. **Embeddings:** Converts text into numerical representations for semantic search.
4. **ChromaDB:** Stores and retrieves relevant policy chunks.
5. **RAG:** Retrieves security policies before generating an answer.
6. **Conversation Memory:** Remembers information within the same conversation thread.
7. **Thread Isolation:** Keeps separate conversation histories.
8. **Audit Logging:** Saves questions and responses in a CSV file.

### Technologies Used
- Python
- LangChain
- LangGraph
- Groq LLM
- ChromaDB
- CSV

### Testing Results

| Test | Result |
|---|---|
| Security policy retrieval | PASS |
| RAG-based security answer | PASS |
| Same-thread conversation memory | PASS |
| Separate-thread memory isolation | PASS |

**Overall: 4/4 tests successful.**

### Output Files
- `task.py` – Main implementation
- `README.md` – Project documentation
- `day5_audit_log.csv` – Audit records

### Limitations
- Uses a sample cybersecurity policy knowledge base.
- Uses in-memory ChromaDB storage.
- Conversation memory is temporary and resets when the program restarts.
- The prototype provides security recommendations but does not execute or enforce real external actions.

### Conclusion
AEGISFLOW AI successfully demonstrates policy retrieval, RAG-based responses, conversation memory, and thread isolation. These capabilities prepare the project for the final workflow implementation in Day 6.
