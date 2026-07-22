import json
import time

from graph.graph_utils import normalize_entities
from utils.llm import get_client, get_model

client = get_client()
MODEL = get_model()


def extract_entities(chunk):
    """
    Extract typed entities from either:
    - a document chunk (dict)
    - a user question (str)

    Returns:
        dict
    """

    # --------------------------------------------
    # Support both chunk(dict) and question(str)
    # --------------------------------------------

    if isinstance(chunk, dict):

        text = chunk["text"]

        metadata = {
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "page": chunk["page"],
            "text": text
        }

    elif isinstance(chunk, str):

        text = chunk

        metadata = {
            "chunk_id": None,
            "source": "user_query",
            "page": None,
            "text": text
        }

    else:

        raise TypeError(
            "Input must be either dict or str."
        )

    # --------------------------------------------
    # Prompt
    # --------------------------------------------

    prompt = f"""
You are an expert Knowledge Graph Entity Extractor.

Extract all important entities from the text.

For each entity return:

- name
- type

Allowed entity types:

Person
Organization
Company
Technology
Framework
Library
Database
ProgrammingLanguage
AIModel
ResearchPaper
Dataset
Tool
Product
Algorithm
Concept
Method
API
CloudService

Rules:

1. Return ONLY valid JSON.
2. Do NOT include explanations.
3. Do NOT invent entities.
4. Choose the closest type from the allowed list.

Example:

{{
    "entities": [
        {{
            "name": "Microsoft Research",
            "type": "Organization"
        }},
        {{
            "name": "GraphRAG",
            "type": "Technology"
        }},
        {{
            "name": "Neo4j",
            "type": "Database"
        }}
    ]
}}

Text:

{text}
"""

    # --------------------------------------------
    # LLM Call
    # --------------------------------------------

    try:

        print(f"Using model: {MODEL}")

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You extract entities for a knowledge graph. "
                        "Return ONLY valid JSON."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        # Remove Markdown code fences
        if content.startswith("```"):
            content = (
                content
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

        data = json.loads(content)

        entities = normalize_entities(
            data.get("entities", [])
        )

        metadata["entities"] = entities

        return metadata

    except Exception as error:

        print("\nEntity extraction failed.")
        print(error)

        time.sleep(2)

        metadata["entities"] = []

        return metadata