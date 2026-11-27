
from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.database import close_mongo_client, initialize_database
from app.config.settings import settings
from app.routers.users import router as users_router
from app.routers.email import router as email_router


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    try:
        initialize_database()
        yield
    finally:
        close_mongo_client()

app = FastAPI(title="UserForm API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.cors_origins),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "FastAPI is running"}

app.include_router(users_router)
app.include_router(email_router)