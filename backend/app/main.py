
from fastapi import FastAPI

from app.api.v1.database import router as database_router

app = FastAPI(
    title="Enterprise AI Knowledge Platform",
    description="An enterprise-grade AI-powered knowledge platform",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {"message": "Enterprise AI Knowledge Platform API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


app.include_router(
    database_router,
    prefix="/api/v1",
    tags=["Database"]
)
