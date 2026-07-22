from enum import Enum


class EntityType(str, Enum):

    PERSON = "Person"

    ORGANIZATION = "Organization"

    COMPANY = "Company"

    TECHNOLOGY = "Technology"

    FRAMEWORK = "Framework"

    LIBRARY = "Library"

    DATABASE = "Database"

    PROGRAMMING_LANGUAGE = "ProgrammingLanguage"

    AI_MODEL = "AIModel"

    RESEARCH_PAPER = "ResearchPaper"

    DATASET = "Dataset"

    TOOL = "Tool"

    PRODUCT = "Product"

    ALGORITHM = "Algorithm"

    CONCEPT = "Concept"

    METHOD = "Method"

    API = "API"

    CLOUD_SERVICE = "CloudService"


VALID_ENTITY_TYPES = {
    entity.value
    for entity in EntityType
}


DEFAULT_ENTITY_TYPE = EntityType.CONCEPT.value