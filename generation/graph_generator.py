
import time

from utils.llm import get_client, get_model

client = get_client()
MODEL = get_model()


class GraphAwareGenerator:
    """
    Generates answers using:
    1. Graph facts
    2. Retrieved document chunks
    """

    def __init__(self):
        pass

    # ---------------------------------------------------------
    # Build Context
    # ---------------------------------------------------------

    def build_context(self, fused_context):

        graph_context = []
        document_context = []

        for item in fused_context:

            if item["type"] == "graph":
                graph_context.append(item["content"])

            elif item["type"] == "vector":
                document_context.append(item["content"])

        return (
            "\n".join(graph_context),
            "\n\n".join(document_context)
        )

    # ---------------------------------------------------------
    # Build Prompt
    # ---------------------------------------------------------

    def build_prompt(
        self,
        question,
        graph_context,
        document_context
    ):

        return f"""
You are an Enterprise GraphRAG Assistant.

Answer ONLY using the supplied information.

==========================
GRAPH FACTS
==========================

{graph_context}

==========================
DOCUMENT CONTEXT
==========================

{document_context}

==========================
RULES
==========================

1. Use graph facts to understand relationships.

2. Use document context for detailed explanations.

3. Never invent facts.

4. If the answer is unavailable, reply exactly:

I don't have enough information to answer this question.

==========================
QUESTION
==========================

{question}

==========================
ANSWER
==========================
"""

    # ---------------------------------------------------------
    # Generate Answer
    # ---------------------------------------------------------

    def generate(
        self,
        question,
        fused_context
    ):

        graph_context, document_context = self.build_context(
            fused_context
        )

        prompt = self.build_prompt(
            question,
            graph_context,
            document_context
        )

        try:

            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Answer only using the supplied graph and "
                            "document context."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.2
            )

            return response.choices[0].message.content

        except Exception as error:

            print("LLM request failed.")
            print(error)

            time.sleep(2)

            raise RuntimeError(
                "OpenRouter request failed."
            )