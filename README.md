# Week 4 Day 4 – Integrated AI Assistant

## Project Overview

An Integrated AI Assistant built using FastAPI, Retrieval-Augmented Generation (RAG), OpenRouter, ChromaDB, a mock CRM API, and PostgreSQL.

The assistant can answer questions from uploaded documents, retrieve customer information from a CRM API, and retrieve order information from a PostgreSQL database.

## Features

### 1. Document RAG
- Upload PDF and DOCX documents.
- Extract document text and split it into chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document chunks using ChromaDB.
- Return answers with document filenames and page sources.
- Maintain conversation history for each session.

### 2. Mock CRM Integration
- Retrieve customer details using customer IDs.
- Support five sample customers.
- Handle missing customers and API errors.
- Use an HTTP client with retry support.

### 3. PostgreSQL Integration
- Store customer orders and order items.
- Retrieve individual order status.
- Retrieve order history by customer ID.
- Use parameterized SQL queries.
- Connect using a read-only database role.

### 4. AI Tool Calling
- Use OpenRouter for AI responses.
- Allow the model to select CRM and order tools.
- Return tool results in natural language.
- Prevent the model from directly writing SQL.

### 5. Customer Order Access Checks
- Check customer ownership before returning order details.
- Block access to another customer's individual order.
- Require a customer ID for order lookups.

**Note:** The customer ID in the demonstration request is not production-grade authentication. A real deployment must obtain identity from a verified login or authentication token.

## Technology Stack

- Python 3.12
- FastAPI
- OpenRouter
- ChromaDB 0.6.3
- Sentence Transformers
- PyMuPDF
- python-docx
- PostgreSQL
- SQLAlchemy
- Requests
- Pydantic
- Uvicorn

## Project Structure

```text
Week4_Day4_Integrated_AI_Assistant/
│
├── app/
│   ├── db/
│   │   └── database.py
│   ├── routers/
│   │   ├── chat.py
│   │   ├── documents.py
│   │   └── mock_crm.py
│   ├── services/
│   │   ├── ingestion.py
│   │   ├── rag.py
│   │   └── llm.py
│   ├── tools/
│   │   ├── crm.py
│   │   └── orders.py
│   ├── main.py
│   └── models.py
│
├── data/
│   └── uploads/
│
├── tests/
├── .env
├── .gitignore
├── requirements.txt
├── test_crm.py
├── test_database.py
└── test_orders.py
```

## Installation

### 1. Create and activate the virtual environment

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openrouter/free
UPLOAD_DIR=data/uploads
CHROMA_DIR=data/chroma
DATABASE_URL=postgresql+psycopg://assistant_readonly:YOUR_PASSWORD@localhost:5432/assistant_db
```

Replace the placeholders with your own credentials. Never upload `.env` to GitHub.

### 4. Configure PostgreSQL

Create the `assistant_db` database, the `orders` and `order_items` tables, sample records, and a read-only database role.

Configure the database connection in `.env`.

### 5. Start the FastAPI server

```powershell
python -m uvicorn app.main:app --reload
```

## API Documentation

Once the server is running, open:

http://127.0.0.1:8000/docs

### Main Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/documents` | Upload PDF or DOCX |
| GET | `/documents` | List uploaded documents |
| POST | `/chat` | Ask the integrated assistant |
| GET | `/customers/{customer_id}` | Retrieve mock CRM customer |

## Testing

Run the following commands:

```powershell
python test_crm.py
python test_database.py
python test_orders.py
python -m compileall app
```

## Security

- Environment variables protect API credentials.
- PostgreSQL uses a read-only database role.
- Parameterized SQL queries help prevent SQL injection.
- Customer ownership checks restrict order access.
- The AI assistant uses predefined tools instead of generating SQL.

## Project Status

Core document RAG, CRM integration, PostgreSQL order retrieval, AI tool calling, and individual-order ownership checks have been implemented and tested.

This project was developed as part of the Week 4 Day 4 assessment.
