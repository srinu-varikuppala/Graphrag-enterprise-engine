from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.routes import router
from api.services import graph_service


# ---------------------------------------------------------
# Application Lifespan
# ---------------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application startup and shutdown.
    """

    print("\nStarting Enterprise GraphRAG API...")

    yield

    print("\nShutting down Enterprise GraphRAG API...")

    graph_service.close()


# ---------------------------------------------------------
# FastAPI Application
# ---------------------------------------------------------

app = FastAPI(
    title="Enterprise GraphRAG API",
    description=(
        "A GraphRAG-powered Question Answering API "
        "using Neo4j, ChromaDB, Hybrid Retrieval, "
        "and Graph-aware Generation."
    ),
    version="1.0.0",
    lifespan=lifespan
)


# ---------------------------------------------------------
# Register Routes
# ---------------------------------------------------------

app.include_router(router)


# ---------------------------------------------------------
# Run with:
#
# uvicorn api.main:app --reload
#
# Swagger UI:
# http://127.0.0.1:8000/docs
#
# ReDoc:
# http://127.0.0.1:8000/redoc
# ---------------------------------------------------------