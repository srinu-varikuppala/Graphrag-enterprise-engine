class EvaluationMetrics:
    """
    Computes evaluation statistics from
    benchmark results.
    """

    def __init__(self, results):

        self.results = results

    def total_questions(self):

        return len(self.results)

    def baseline_completed(self):

        count = 0

        for result in self.results:

            if result["baseline_answer"]:

                count += 1

        return count

    def graph_completed(self):

        count = 0

        for result in self.results:

            if result["graph_answer"]:

                count += 1

        return count

    def completion_rate(self):

        total = self.total_questions()

        if total == 0:
            return 0

        return round(
            (self.graph_completed() / total) * 100,
            2
        )

    def summary(self):

        print("\n")
        print("=" * 60)
        print("EVALUATION METRICS")
        print("=" * 60)

        print(f"Total Questions       : {self.total_questions()}")

        print(f"Baseline Answers      : {self.baseline_completed()}")

        print(f"GraphRAG Answers      : {self.graph_completed()}")

        print(f"Completion Rate       : {self.completion_rate()}%")