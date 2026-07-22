from graph.graph_schema import (
    VALID_ENTITY_TYPES,
    DEFAULT_ENTITY_TYPE
)


def normalize_entity(entity):
    """
    Normalize a single entity dictionary.
    """

    name = entity.get("name", "").strip()

    entity_type = entity.get(
        "type",
        DEFAULT_ENTITY_TYPE
    ).strip()

    if entity_type not in VALID_ENTITY_TYPES:
        entity_type = DEFAULT_ENTITY_TYPE

    return {
        "name": name,
        "type": entity_type
    }


def normalize_entities(entities):
    """
    Normalize and deduplicate entities.
    """

    unique = {}

    for entity in entities:

        entity = normalize_entity(entity)

        if entity["name"]:
            unique[entity["name"].lower()] = entity
    return list(unique.values())


def entity_names(entities):
    """
    Return only entity names.
    """

    return [
        entity["name"]
        for entity in entities
    ]