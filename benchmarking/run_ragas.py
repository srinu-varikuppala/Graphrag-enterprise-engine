from eval.graph_runner import GraphRunner
from eval.bench_mark import Benchmark
from eval.ragas_dataset import RagasDatasetBuilder
from eval.ragas_eval import RagasEvaluator


def main():

    print("\n" + "=" * 70)
    print("GRAPHRAG RAGAS EVALUATION")
    print("=" * 70)

    # ---------------------------------------
    # Load Benchmark Questions
    # ---------------------------------------

    benchmark = Benchmark("eval/test_questions.json")
    benchmark.load_questions()

    # ---------------------------------------
    # Initialize GraphRAG
    # ---------------------------------------

    graph = GraphRunner()

    # ---------------------------------------
    # Build RAGAS Dataset
    # ---------------------------------------

    builder = RagasDatasetBuilder()

    for sample in benchmark.questions:

        question = sample["question"]
        ground_truth = sample["ground_truth"]

        print(f"\nQuestion: {question}")

        try:

            result = graph.run(question)

            answer = result["answer"]
            contexts = result["contexts"]

        except Exception as error:

            print(error)

            answer = "Generation Failed"
            contexts = []

        builder.add_sample(
            question=question,
            answer=answer,
            contexts=contexts,
            ground_truth=ground_truth
        )

    graph.close()

    # ---------------------------------------
    # Dataset Summary
    # ---------------------------------------

    builder.print_summary()

    dataset = builder.build()

    # ---------------------------------------
    # Run RAGAS
    # ---------------------------------------

    evaluator = RagasEvaluator(dataset)

    evaluator.evaluate()

    evaluator.print_results()

    # ---------------------------------------
    # Export Results
    # ---------------------------------------

    evaluator.export_json(
        "eval/ragas_results.json"
    )

    evaluator.export_report(
        "eval/ragas_report.txt"
    )

    print("\n" + "=" * 70)
    print("RAGAS EVALUATION COMPLETED")
    print("=" * 70)
    print("Results : eval/ragas_results.json")
    print("Report  : eval/ragas_report.txt")


if __name__ == "__main__":
    main()