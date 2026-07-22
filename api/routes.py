from fastapi import APIRouter, HTTPException

from api.schemas import (
    HealthResponse,
    InfoResponse,
    QuestionRequest,
    QuestionResponse
)
from api.services import graph_service


router = APIRouter()


# ---------------------------------------------------------
# Health Check
# ---------------------------------------------------------

@router.get(
    "/",
    response_model=HealthResponse,
    tags=["Health"]
)
def health_check():

    return HealthResponse(
        message="GraphRAG API is running."
    )


# ---------------------------------------------------------
# Project Information
# ---------------------------------------------------------

@router.get(
    "/info",
    response_model=InfoResponse,
    tags=["Information"]
)
def project_info():

    return InfoResponse(
        project="Enterprise GraphRAG",
        version="1.0",
        retriever="Hybrid Retrieval",
        generator="Graph-aware Generator",
        graph_database="Neo4j",
        vector_database="ChromaDB"
    )


# ---------------------------------------------------------
# Ask GraphRAG
# ---------------------------------------------------------

@router.post(
    "/ask",
    response_model=QuestionResponse,
    tags=["GraphRAG"]
)
def ask_question(request: QuestionRequest):

    try:

        result = graph_service.ask(
            request.question
        )

        return QuestionResponse(
            question=result["question"],
            answer=result["answer"],
            contexts=result["contexts"]
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )