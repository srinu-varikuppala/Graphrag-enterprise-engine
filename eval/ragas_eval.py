import json
from datetime import datetime

from ragas import evaluate
from ragas.metrics import (
    Faithfulness,
    AnswerRelevancy,
    ContextPrecision,
    ContextRecall
)


class RagasEvaluator:
    """
    Evaluates GraphRAG using RAGAS.
    """

    def __init__(self, dataset):

        self.dataset = dataset
        self.results = None

    # --------------------------------------------------
    # Run Evaluation
    # --------------------------------------------------

    def evaluate(self):
        """
        Run RAGAS evaluation.
        """

        print("\n")
        print("=" * 60)
        print("RUNNING RAGAS EVALUATION")
        print("=" * 60)

        self.results = evaluate(

            dataset=self.dataset,

            metrics=[
                Faithfulness(),
                AnswerRelevancy(),
                ContextPrecision(),
                ContextRecall()
            ]

        )

        return self.results

    # --------------------------------------------------
    # Convert Results
    # --------------------------------------------------

    def to_dict(self):
        """
        Convert RAGAS results into a Python dictionary.
        """

        if self.results is None:
            raise RuntimeError("Run evaluate() first.")

        return dict(self.results)

    # --------------------------------------------------
    # Print Results
    # --------------------------------------------------

    def print_results(self):

        if self.results is None:

            print("Run evaluate() first.")
            return

        print("\n")
        print("=" * 60)
        print("RAGAS RESULTS")
        print("=" * 60)

        metrics = self.to_dict()

        for metric, score in metrics.items():

            print(f"{metric:<25}: {score:.4f}")

    # --------------------------------------------------
    # Save JSON
    # --------------------------------------------------

    def save_json(
            self,
            output_path="eval/ragas_results.json"
    ):
        """
        Save RAGAS metrics as JSON.
        """

        metrics = self.to_dict()

        with open(
                output_path,
                "w",
                encoding="utf-8"
        ) as file:

            json.dump(
                metrics,
                file,
                indent=4
            )

        print(f"\nResults saved to: {output_path}")

    # --------------------------------------------------
    # Save Report
    # --------------------------------------------------

    def save_report(
            self,
            output_path="eval/ragas_report.txt"
    ):
        """
        Save a formatted text report.
        """

        metrics = self.to_dict()

        with open(
                output_path,
                "w",
                encoding="utf-8"
        ) as file:

            file.write("=" * 60 + "\n")
            file.write("GRAPHRAG RAGAS EVALUATION REPORT\n")
            file.write("=" * 60 + "\n\n")

            file.write(
                f"Generated : "
                f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
            )

            for metric, score in metrics.items():

                file.write(
                    f"{metric:<25}: {score:.4f}\n"
                )

        print(f"Report saved to: {output_path}")