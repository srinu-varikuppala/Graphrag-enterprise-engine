import time

from utils.llm import get_client, get_model

client = get_client()
MODEL = get_model()


def generate_answer(question, retrieved_chunks):
    """
    Generate an answer using retrieved document chunks.

    Args:
        question (str): User question.
        retrieved_chunks (list): Retrieved chunks.

    Returns:
        str: AI-generated answer.
    """

    # Combine retrieved chunks
    context = "\n\n".join(
        chunk["text"] for chunk in retrieved_chunks
    )

    # Build prompt
    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

Rules:
1. Do not make up information.
2. If the answer is not present in the context, reply:
   "I don't have enough information to answer this question."

Context:
{context}

Question:
{question}

Answer:
"""

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "Answer only from the provided context."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
        )

        return response.choices[0].message.content

    except Exception as error:

        print("LLM request failed")
        print(error)

        time.sleep(2)

        raise RuntimeError(
            "LLM request failed."
        ) from error