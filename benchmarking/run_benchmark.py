from pathlib import Path

from eval.baseline_runner import BaselineRunner
from eval.graph_runner import GraphRunner
from eval.bench_mark import Benchmark
from eval.evaluator import Evaluator
from eval.metrics import EvaluationMetrics

# --------------------------------------------------
# Project Root
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

QUESTION_FILE = BASE_DIR / "eval" / "test_questions.json"

# --------------------------------------------------
# Load Benchmark Dataset
# --------------------------------------------------

benchmark = Benchmark(str(QUESTION_FILE))
benchmark.load_questions()

# --------------------------------------------------
# Initialize Pipelines
# --------------------------------------------------

baseline = BaselineRunner()
graph = GraphRunner()

# --------------------------------------------------
# Evaluate
# --------------------------------------------------

evaluator = Evaluator(
    benchmark_questions=benchmark.questions,
    baseline_pipeline=baseline.run,
    graph_pipeline=graph.run
)

evaluator.evaluate()
evaluator.print_results()

# --------------------------------------------------
# Metrics
# --------------------------------------------------

metrics = EvaluationMetrics(evaluator.results)
metrics.summary()

graph.close()