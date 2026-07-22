class Evaluator:
    """
    Runs benchmark questions through
    Baseline RAG and GraphRAG.
    """

    def __init__(

            self,
            benchmark_questions,
            baseline_pipeline,
            graph_pipeline

    ):

        self.questions = benchmark_questions

        self.baseline = baseline_pipeline

        self.graph = graph_pipeline

        self.results = []

    def evaluate(self):

        print("\n")
        print("=" * 60)
        print("RUNNING EVALUATION")
        print("=" * 60)

        for item in self.questions:

            question = item["question"]

            print(f"\nQuestion : {question}")

            baseline_answer = self.baseline(question)

            graph_answer = self.graph(question)

            self.results.append(

                {

                    "question": question,

                    "baseline_answer": baseline_answer,

                    "graph_answer": graph_answer

                }

            )

        return self.results

    def print_results(self):

        print("\n")
        print("=" * 60)
        print("EVALUATION RESULTS")
        print("=" * 60)

        for result in self.results:

            print(f"\nQuestion : {result['question']}")

            print("\nBaseline RAG")
            print(result["baseline_answer"])

            print("\nGraphRAG")
            print(result["graph_answer"])

            print("-" * 60)