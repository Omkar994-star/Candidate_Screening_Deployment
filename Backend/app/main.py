from sqlalchemy import text
from app.core.database import get_db
from fastapi import Depends
from sqlalchemy.orm import Session

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.candidate import router as candidate_router
from app.routers import evaluation


app = FastAPI(
    title="AI Candidate Screening API",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://keen-amazement-production-4f9b.up.railway.app",
        "https://ai-candidate-screening.up.railway.app",
        "https://aicandidatescreening.up.railway.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(candidate_router)
app.include_router(evaluation.router)


@app.get("/")
def health_check():
    return {
        "message": "AI Candidate Screening API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    try:
        result = db.execute(text("SELECT NOW()"))

        return {
            "status": "Database connected successfully!",
            "database_time": str(result.scalar())
        }

    except Exception as e:
        return {
            "status": "Database connection failed",
            "error": str(e)
        }