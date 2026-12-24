from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi_pagination import add_pagination  # noqa: F401
from loguru import logger

from .config.db import Base, engine
from .config.settings import setting
from .routers import auth_router


# manage application lifecycles gracefully (Startup and Shutdown events)
@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        logger.info("🚀 Starting up FastAPI application and connecting to database...")
        await conn.run_sync(Base.metadata.create_all)
    # startup task
    yield
    # shut down task
    await engine.dispose()
    logger.warning(
        "🛑 Database connection closed gracefully. Application shutting down."
    )


app = FastAPI(title="Ma'hadul Ilmi wad Da'wah", version="1.0.0", lifespan=lifespan)

origins = [
    setting.FRONTEND_URL,  # frontend url
    setting.BACKEND_URL,  # backend url
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)


@app.get("/health")
def health_checker():
    return {"status": "Ok"}
