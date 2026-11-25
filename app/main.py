from fastapi import FastAPI
from app.routers.task1 import router as documents_router
from app.routers.task2 import router as chat_router
from app.routers.task3 import router as crm_router

app = FastAPI(
    title="Integrated AI Assistant",
    description="AI Assistant with RAG, CRM and PostgreSQL tools",
    version="1.0.0"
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


app.include_router(documents_router)

app.include_router(chat_router)
app.include_router(crm_router)