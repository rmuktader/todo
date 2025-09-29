from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends

from .database import engine, get_async_db
from .config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic here
    print(f"Database URL: {settings.async_database_url}")
    yield
    # Shutdown logic here
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

@app.get("/")
async def root():
    return {
        "message": "Todo API is running!",
        "database_host": settings.postgres_host
    }

@app.get("/health")
async def health_check(db=Depends(get_async_db)):
    from sqlalchemy import text
    try:
        await db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "database": "disconnected", "error": str(e)}