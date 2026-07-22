from eval.graph_runner import GraphRunner


class GraphRAGService:
    """
    Service layer for GraphRAG.

    Loads the GraphRAG pipeline once and
    serves all incoming requests.
    """

    def __init__(self):

        self.runner = GraphRunner()

    def ask(self, question: str) -> dict:
        """
        Execute the GraphRAG pipeline.

        Args:
            question (str)

        Returns:
            dict
        """

        result = self.runner.run(question)

        return {
            "question": question,
            "answer": result["answer"],
            "contexts": result["contexts"]
        }

    def close(self):
        """
        Close external resources.
        """

        self.runner.close()


# ---------------------------------------------------------
# Singleton Service Instance
# ---------------------------------------------------------

graph_service = GraphRAGService()