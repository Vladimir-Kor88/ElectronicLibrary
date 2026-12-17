from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import engine, Base
from models.books import Book
from routers.books import router as books_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()


app = FastAPI(
    title="My Library API",
    description="REST API для управления библиотекой книг",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(books_router)
