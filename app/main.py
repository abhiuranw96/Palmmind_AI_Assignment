from fastapi import FastAPI
from app.routes.ingestion import router as ingestion_router
from app.routes.chat import router as chat_router
from app.database.db import create_tables


app = FastAPI(
    title="PalmMind AI Assignment",
    description="Document Ingestion and Conversational RAG API",
    version="1.0.0"
)

# Create database tables
create_tables()

# Register ingestion route
app.include_router(
    ingestion_router,
    prefix="/api",
    tags=["Document Ingestion"]
)

# Register chat route
app.include_router(
    chat_router,
    prefix="/api",
    tags=["Conversational RAG"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to PalmMind AI Backend",
        "status": "Running"
    }
