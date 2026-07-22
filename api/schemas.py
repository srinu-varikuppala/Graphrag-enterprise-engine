from typing import List

from pydantic import BaseModel


class QuestionRequest(BaseModel):
    """
    Request model for GraphRAG queries.
    """

    question: str


class QuestionResponse(BaseModel):
    """
    Response model returned by GraphRAG.
    """

    question: str
    answer: str
    contexts: List[str]


class HealthResponse(BaseModel):
    """
    Health check response.
    """

    message: str


class InfoResponse(BaseModel):
    """
    Project information.
    """

    project: str
    version: str
    retriever: str
    generator: str
    graph_database: str
    vector_database: str