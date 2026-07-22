import json
import time

from graph.graph_utils import entity_names
from utils.llm import get_client, get_model

client = get_client()
MODEL = get_model()


def extract_relations(chunk):
    """
    Extract relationships between entities from a text chunk.

    Args:
        chunk (dict)

    Returns:
        dict
    """

    # --------------------------------------------
    # Extract entity names
    # --------------------------------------------

    names = entity_names(chunk["entities"])

    # --------------------------------------------
    # Prompt
    # --------------------------------------------

    prompt = f"""
You are an expert Knowledge Graph Builder.

Your task is to identify relationships between the provided entities.

Text:
{chunk["text"]}

Entities:
{names}

Instructions:

1. Use ONLY the entities provided.
2. Do NOT create new entities.
3. Ignore relationships that are not explicitly supported by the text.
4. Use concise UPPERCASE relationship names.

Examples:

DEVELOPED
USES
CREATED_BY
IMPLEMENTS
SUPPORTS
PROVIDES
OWNS
TRAINS
DEPLOYS
INTEGRATES_WITH

Return ONLY valid JSON.

Example:

{{
    "relations": [
        {{
            "source": "Microsoft Research",
            "relation": "DEVELOPED",
            "target": "GraphRAG"
        }},
        {{
            "source": "GraphRAG",
            "relation": "USES",
            "target": "Neo4j"
        }}
    ]
}}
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
                    "content": "Return only valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        # Remove markdown code fences if present
        if content.startswith("```"):
            content = (
                content
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

        data = json.loads(content)

        return {
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "page": chunk["page"],
            "text": chunk["text"],
            "entities": chunk["entities"],
            "relations": data.get("relations", [])
        }

    except Exception as error:

        print("\nRelation extraction failed.")
        print(error)

        time.sleep(2)

        return {
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "page": chunk["page"],
            "text": chunk["text"],
            "entities": chunk["entities"],
            "relations": []
        }