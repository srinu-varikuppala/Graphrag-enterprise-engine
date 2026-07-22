from retrieval.retriever import retrieve_documents
from generation.generator import generate_answer


from retrieval.retriever import retrieve_documents
from generation.generator import generate_answer
from utils.cache_manager import CacheManager


class BaselineRunner:
    """
    Executes the baseline RAG pipeline.

    Pipeline:
    Question
        ↓
    Cache Lookup
        ↓
    Retrieved Documents
        ↓
    LLM Generation
        ↓
    Cache Answer
        ↓
    Return Answer
    """

    def __init__(self):

        self.cache = CacheManager(
            "cache/baseline_answers.json"
        )

    def run(self, question):
        """
        Execute baseline RAG.

        Args:
            question (str)

        Returns:
            str
        """

        # ------------------------------------------
        # Check Cache
        # ------------------------------------------

        cached_answer = self.cache.get(question)

        if cached_answer is not None:

            print("✓ Baseline Cache Hit")

            return cached_answer

        print("• Baseline Cache Miss")

        # ------------------------------------------
        # Retrieve Documents
        # ------------------------------------------

        retrieved_chunks = retrieve_documents(
            query=question,
            top_k=3
        )

        # ------------------------------------------
        # Generate Answer
        # ------------------------------------------

        answer = generate_answer(
            question=question,
            retrieved_chunks=retrieved_chunks
        )

        # ------------------------------------------
        # Save to Cache
        # ------------------------------------------

        self.cache.set(
            question,
            answer
        )

        return answer