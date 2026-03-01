from fastapi import FastAPI

from app.api.routes import router as execution_router
from app.config.settings import settings

app = FastAPI(title=settings.app_name)
app.include_router(execution_router)
