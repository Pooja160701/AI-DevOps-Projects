from fastapi import FastAPI

from app.api.routes import router

from app.database.models import Base
from app.database.database import engine

app = FastAPI(
    title="AI Kubernetes Troubleshooting Agent",
    version="1.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)