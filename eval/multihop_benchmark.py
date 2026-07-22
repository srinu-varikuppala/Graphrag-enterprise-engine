class MultiHopBenchmark:
    """
    Runs multi-hop benchmark on both
    Baseline RAG and GraphRAG pipelines.
    """

    def __init__(
            self,
            questions,
            baseline_runner,
            graph_runner
    ):

        self.questions = questions
        self.baseline = baseline_runner
        self.graph = graph_runner
        self.results = []

    def run(self):

        print("\n")
        print("=" * 60)
        print("MULTI-HOP BENCHMARK")
        print("=" * 60)

        for index, item in enumerate(self.questions, start=1):

            question = item["question"]
            expected = item.get("expected_answer", "")

            print(f"\n[{index}/{len(self.questions)}] {question}")

            # -------------------------
            # Baseline
            # -------------------------
            try:

                baseline_answer = self.baseline.run(
                    question
                )

            except Exception as error:

                baseline_answer = f"ERROR: {error}"

                print(
                    f"Baseline failed: {error}"
                )

            # -------------------------
            # GraphRAG
            # -------------------------
            try:

                graph_answer = self.graph.run(
                    question
                )

            except Exception as error:

                graph_answer = f"ERROR: {error}"

                print(
                    f"GraphRAG failed: {error}"
                )

            # -------------------------
            # Save Result
            # -------------------------
            self.results.append(

                {
                    "question": question,
                    "expected_answer": expected,
                    "baseline_answer": baseline_answer,
                    "graph_answer": graph_answer
                }

            )

        return self.results

    def print_results(self):

        print("\n")
        print("=" * 60)
        print("MULTI-HOP RESULTS")
        print("=" * 60)

        for result in self.results:

            print(f"\nQuestion")
            print("-" * 60)
            print(result["question"])

            print("\nExpected")
            print(result["expected_answer"])

            print("\nBaseline")
            print(result["baseline_answer"])

            print("\nGraphRAG")
            print(result["graph_answer"])

            print("=" * 60)

    def successful_baseline(self):

        return sum(
            1
            for result in self.results
            if not str(result["baseline_answer"]).startswith("ERROR")
        )

    def successful_graph(self):

        return sum(
            1
            for result in self.results
            if not str(result["graph_answer"]).startswith("ERROR")
        )

    def print_statistics(self):

        total = len(self.results)

        print("\n")
        print("=" * 60)
        print("BENCHMARK STATISTICS")
        print("=" * 60)

        print(f"Total Questions      : {total}")
        print(f"Baseline Success     : {self.successful_baseline()}")
        print(f"GraphRAG Success     : {self.successful_graph()}")