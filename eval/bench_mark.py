import json


class Benchmark:
    """
    Loads benchmark questions for evaluation.
    """

    def __init__(self, file_path):

        self.file_path = file_path
        self.questions = []

    def load_questions(self):
        """
        Load benchmark questions from JSON file.
        """

        with open(
                self.file_path,
                "r",
                encoding="utf-8"
        ) as file:

            self.questions = json.load(file)

        return self.questions

    def total_questions(self):

        return len(self.questions)

    def print_summary(self):

        print("\n")
        print("=" * 60)
        print("BENCHMARK DATASET")
        print("=" * 60)

        print(f"Total Questions : {self.total_questions()}")

    def display_questions(self):

        print("\nBenchmark Questions")
        print("-" * 60)

        for index, question in enumerate(
                self.questions,
                start=1
        ):

            print(f"{index}. {question['question']}")