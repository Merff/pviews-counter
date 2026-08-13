from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from .redis_client import create_redis_client
from .routers import views


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.redis = create_redis_client()
    try:
        yield
    finally:
        await app.state.redis.aclose()


app = FastAPI(title="pviews-counter", lifespan=lifespan)
app.include_router(views.router)
