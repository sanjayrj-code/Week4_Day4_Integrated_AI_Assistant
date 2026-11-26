
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.task1 import router as documents_router
from app.routers.task2 import router as chat_router
from app.routers.task3 import router as crm_router
from app.routers.task5 import router as email_router


app = FastAPI(
    title="Integrated AI Assistant",
    description="AI Assistant with RAG, CRM and PostgreSQL tools",
    version="1.0.0"
)


# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Integrated AI Assistant API is running!",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Register application routers
app.include_router(documents_router)
app.include_router(chat_router)
app.include_router(crm_router)
app.include_router(email_router)
