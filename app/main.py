from fastapi import FastAPI
from app.routes.server import router as server_router
from app.database.database import engine
from app.models.server import Base
from app.routes.user import router as user_router
from app.models.recommendation import Recommendation
from app.routes.recommendation import router as recommendation_router
from app.routes.server import router as server_router
from app.routes.dashboard import router as dashboard_router
from fastapi.middleware.cors import CORSMiddleware
# from app.routes.recommendation import (
#     router as recommendation_router
# )

#app.include_router(recommendation_router)
# app.include_router(user_router)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CloudOps Dashboard API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3001"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router)
app.include_router(server_router)
app.include_router(recommendation_router)
app.include_router(dashboard_router)


@app.get("/")
def root():
    return {
        "message": "CloudOps Dashboard Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
