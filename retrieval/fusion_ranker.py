class FusionRanker:
    """
    Combines graph retrieval and vector retrieval
    into a single ranked context.
    """

    def __init__(self):
        pass

    def rank(self, graph_context, vector_context):
        """
        Merge graph facts and vector chunks.

        Args:
            graph_context (list)
            vector_context (list)

        Returns:
            list
        """

        fused_context = []

        # ----------------------------------
        # Graph Facts
        # ----------------------------------

        for item in graph_context:

            nodes = " -> ".join(item["nodes"])

            relations = " -> ".join(item["relations"])

            fused_context.append(
                {
                    "type": "graph",
                    "content": f"{nodes} ({relations})",
                    "score": 2.0
                }
            )

        # ----------------------------------
        # Vector Chunks
        # ----------------------------------

        for chunk in vector_context:

            fused_context.append(
                {
                    "type": "vector",
                    "content": chunk["text"],
                    "score": 1.0
                }
            )

        # ----------------------------------
        # Sort by score
        # ----------------------------------

        fused_context.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return fused_context