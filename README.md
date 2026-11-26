
# Integrated AI Assistant

## 1. Project Overview

The Integrated AI Assistant is a FastAPI-based application that combines Generative AI, Retrieval-Augmented Generation (RAG), CRM integration, PostgreSQL database tools, and email drafting.

The application allows users to:
- Upload PDF and DOCX documents.
- Ask questions about uploaded documents.
- Receive AI-generated answers with document sources.
- Retrieve customer information through a Mock CRM API.
- Check order status and customer orders using PostgreSQL.
- Generate formal or friendly email drafts.
- Maintain conversation history using session IDs.

## 2. Architecture

```mermaid
flowchart TD
    A[Frontend HTML and JavaScript] --> B[FastAPI Backend]

    B --> C[Task 1: Document Upload]
    B --> D[Task 2: RAG Chat]
    B --> E[Task 3: CRM Integration]
    B --> F[Task 4: PostgreSQL Orders]
    B --> G[Task 5: Email Drafting]

    C --> H[PDF and DOCX Extraction]
    H --> I[Chroma Vector Database]
    D --> I

    D --> J[OpenRouter LLM]
    E --> K[Mock CRM API]
    F --> L[PostgreSQL Database]
    G --> J
```

## 3. Technology Stack

- Python 3.12
- FastAPI
- OpenRouter API
- ChromaDB
- PostgreSQL
- SQLAlchemy
- Pydantic
- PyMuPDF
- python-docx
- Requests
- HTML, CSS and JavaScript
- Python unittest

## 4. Project Structure

```text
Week4_Day4_Integrated_AI_Assistant/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── routers/
│   │   ├── task1.py
│   │   ├── task2.py
│   │   ├── task3.py
│   │   └── task5.py
│   ├── services/
│   │   ├── llm.py
│   │   └── rag.py
│   ├── tools/
│   │   ├── crm.py
│   │   └── task4.py
│   └── db/
│       └── database.py
│
├── frontend/
│   └── task6_frontend.html
│
├── tests/
│   ├── task7_end_to_end_tests.py
│   ├── task7_test_results.csv
│   └── task7_unit_tests.py
│
├── docs/
│   └── task8_architecture.md
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.12
- PostgreSQL
- OpenRouter API key
- Git

### Create and activate virtual environment

```powershell
python -m venv .venv312
.\.venv312\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## 6. Environment Variables

Create a `.env` file in the project root.

Configure the following variables using your own credentials:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
DATABASE_URL=your_postgresql_connection_string
```

Never commit API keys, database passwords, or other secrets to GitHub.

## 7. Run the Application

Activate the virtual environment and run:

```powershell
uvicorn app.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

Swagger API documentation:

http://127.0.0.1:8000/docs

## 8. Run the Frontend

Open a separate PowerShell terminal:

```powershell
python -m http.server 5500
```

Open the frontend in your browser:

http://127.0.0.1:5500/frontend/task6_frontend.html

Keep both servers running while using the application.

## 9. Main API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /documents | Upload documents |
| GET | /documents | List uploaded documents |
| POST | /chat | Ask questions |
| GET | /customers/{id} | Retrieve CRM customer |
| POST | /draft-email | Generate email draft |

Order tools are integrated into the chat workflow.

## 10. Example Questions

Document questions:
- What are the main tasks in the uploaded document?
- Explain the document upload requirements.
- What are the chat endpoint requirements?

CRM questions:
- Get the details for customer ID 1.
- Find customer ID 2.

Order questions:
- What is the status of order 1?
- Show the orders for customer ID 1.

Email drafting:
- Prepare a formal follow-up email about my order.
- Draft a friendly email asking for an update.

## 11. Testing

### End-to-end tests

```powershell
python tests\task7_end_to_end_tests.py
```

Results are saved in:

`tests/task7_test_results.csv`

### Unit tests

```powershell
$env:PYTHONPATH = (Get-Location).Path
python tests\task7_unit_tests.py -v
```

Current test results:
- 10 end-to-end scenarios passed.
- 8 CRM and PostgreSQL unit tests passed.

## 12. Security and Reliability

- API credentials are stored in environment variables.
- Database queries use parameterized SQL.
- CRM requests include retry handling.
- Email drafting does not send emails.
- Conversation history is maintained by session ID.
- CORS is configured for local frontend development.

## 13. Project Status

The integrated application includes document processing, AI chat, CRM integration, PostgreSQL order tools, email drafting, and a browser-based frontend.

End-to-end and mocked unit tests have been executed successfully.



# Integrated AI Assistant – Test Report

## 1. End-to-End Testing

A total of 10 scenarios were executed.

| Scenario | Test category | Result |
|---|---|---|
| 1 | Document question 1 | PASS |
| 2 | Document question 2 | PASS |
| 3 | Document question 3 | PASS |
| 4 | Unanswerable question 1 | PASS |
| 5 | Unanswerable question 2 | PASS |
| 6 | CRM customer details | PASS |
| 7 | CRM customer details | PASS |
| 8 | Order status | PASS |
| 9 | Customer orders | PASS |
| 10 | Email draft | PASS |

Detailed response times and recorded results are available in `tests/task7_test_results.csv`.

## 2. Unit Testing

Eight mocked unit tests were executed.

- CRM successful response.
- CRM HTTP error.
- CRM timeout.
- Order status successful response.
- Order not found.
- Customer orders successful response.
- Customer orders empty response.
- Database connection failure.

**Result:** 8 tests passed.

## 3. Security Checks

- API credentials are configured through environment variables.
- Parameterized SQL queries are used.
- Email generation creates drafts only and does not send emails.
- Environment secrets must not be committed to GitHub.

## 4. Failure Fixes

The assessment requires at least two application failures to be identified and fixed. Record each actual defect, its correction, and the test used to verify the fix here.

## 5. Conclusion

The 10 end-to-end scenarios and 8 mocked unit tests passed. The application was tested across document retrieval, CRM integration, PostgreSQL order tools, and email drafting.
