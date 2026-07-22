from graph.entity_extractor import extract_entities
from retrieval.graph_retriever import GraphRetriever
from retrieval.retriever import retrieve_documents


class HybridRetriever:
    """
    Combines graph retrieval and vector retrieval.
    """

    def __init__(self):
        self.graph_retriever = GraphRetriever()

    def retrieve(
            self,
            question,
            top_k=3,
            entities=None
    ):
        """
        Retrieve both graph facts and vector documents.

        Args:
            question (str)
            top_k (int)
            entities (list, optional):
                Pre-extracted entities. If None,
                entities are extracted using the LLM.

        Returns:
            dict
        """

        # -----------------------------------
        # Entity Extraction (Optional)
        # -----------------------------------

        if entities is None:

            entity_result = extract_entities(question)

            entities = entity_result.get(
                "entities",
                []
            )

        # -----------------------------------
        # Graph Retrieval
        # -----------------------------------

        graph_context = []

        for entity in entities:

            graph_context.extend(

                self.graph_retriever.retrieve(
                    entity["name"]
                )

            )

        # -----------------------------------
        # Vector Retrieval
        # -----------------------------------

        vector_context = retrieve_documents(
            question,
            top_k=top_k
        )

        return {

            "graph_context": graph_context,

            "vector_context": vector_context

        }

    def close(self):

        self.graph_retriever.close()