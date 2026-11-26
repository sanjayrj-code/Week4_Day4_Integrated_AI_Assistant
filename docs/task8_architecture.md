
# Integrated AI Assistant – Architecture Diagram

## System Architecture

```mermaid
flowchart TD
    U[User] --> UI[Frontend HTML CSS JavaScript]

    UI --> API[FastAPI Backend]

    API --> T1[Task 1 - Document Upload]
    API --> T2[Task 2 - RAG Chat]
    API --> T3[Task 3 - CRM Integration]
    API --> T4[Task 4 - PostgreSQL Order Tools]
    API --> T5[Task 5 - Email Drafting]

    T1 --> PDF[PDF and DOCX Extraction]
    PDF --> CH[ChromaDB Vector Store]

    T2 --> CH
    T2 --> LLM[OpenRouter LLM]

    T3 --> CRM[Mock CRM API]

    T4 --> DB[PostgreSQL Database]

    T5 --> LLM

    LLM --> API
    CRM --> API
    DB --> API

    API --> UI
    UI --> U
```

## Component Description

| Component | Responsibility |
|---|---|
| Frontend | User interface for upload, chat and email drafting |
| FastAPI | Handles API requests and application routing |
| Task 1 | Extracts and stores uploaded documents |
| Task 2 | Retrieves relevant document chunks and generates answers |
| Task 3 | Retrieves customer details from Mock CRM |
| Task 4 | Retrieves order information from PostgreSQL |
| Task 5 | Generates formal and friendly email drafts |
| ChromaDB | Stores document embeddings |
| OpenRouter | Provides LLM responses |
| PostgreSQL | Stores customer order information |

## Data Flow

1. User interacts with the frontend.
2. Frontend sends requests to FastAPI.
3. FastAPI routes requests to the appropriate task.
4. Document questions use ChromaDB retrieval and the LLM.
5. CRM questions use the Mock CRM API.
6. Order questions use PostgreSQL tools.
7. Email requests use the LLM to generate drafts.
8. FastAPI returns results to the frontend.
