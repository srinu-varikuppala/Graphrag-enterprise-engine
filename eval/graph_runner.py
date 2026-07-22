from retrieval.hybrid_retriever import HybridRetriever
from retrieval.fusion_ranker import FusionRanker
from generation.graph_generator import GraphAwareGenerator
from utils.cache_manager import CacheManager


class GraphRunner:
    """
    Executes the complete GraphRAG pipeline.

    Pipeline:
        Question
            ↓
        Cache Lookup
            ↓
    Hybrid Retriever
            ↓
    Fusion Ranker
            ↓
    Graph-aware Generator
            ↓
       Cache Answer
            ↓
          Answer
    """

    def __init__(self):

        self.hybrid = HybridRetriever()
        self.ranker = FusionRanker()
        self.generator = GraphAwareGenerator()

        self.cache = CacheManager(
            "cache/graph_answers.json"
        )

    def run(self, question):
        """
        Execute the complete GraphRAG pipeline.

        Returns:
            dict
            {
                "answer": str,
                "contexts": list[str]
            }
        """

        # -----------------------------------
        # Check Cache
        # -----------------------------------

        cached = self.cache.get(question)

        if cached is not None:

            print("✓ Graph Cache Hit")

            return cached

        print("• Graph Cache Miss")

        # -----------------------------------
        # Hybrid Retrieval
        # -----------------------------------

        result = self.hybrid.retrieve(question)

        # -----------------------------------
        # Fusion Ranking
        # -----------------------------------

        fused_context = self.ranker.rank(
            result["graph_context"],
            result["vector_context"]
        )

        # -----------------------------------
        # Generate Answer
        # -----------------------------------

        answer = self.generator.generate(
            question=question,
            fused_context=fused_context
        )

        # -----------------------------------
        # Extract Document Contexts
        # -----------------------------------

        contexts = [
            chunk["text"]
            for chunk in result["vector_context"]
        ]

        output = {
            "answer": answer,
            "contexts": contexts
        }

        # -----------------------------------
        # Save to Cache
        # -----------------------------------

        self.cache.set(
            question,
            output
        )

        return output

    def close(self):
        """
        Close Neo4j connection.
        """

        self.hybrid.close()