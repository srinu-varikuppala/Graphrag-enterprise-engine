from datasets import Dataset


class RagasDatasetBuilder:
    """
    Builds a RAGAS-compatible dataset from
    benchmark results.
    """

    def __init__(self):

        self.records = []

    def add_sample(
            self,
            question,
            answer,
            contexts,
            ground_truth
    ):
        """
        Add one evaluation sample.

        Args:
            question (str)
            answer (str)
            contexts (list[str])
            ground_truth (str)
        """

        if contexts is None:
            contexts = []

        self.records.append(

            {
                "question": question,
                "answer": answer,
                "contexts": contexts,
                "ground_truth": ground_truth
            }

        )

    def build(self):
        """
        Convert records into a HuggingFace Dataset.

        Returns:
            Dataset
        """

        return Dataset.from_list(
            self.records
        )

    def size(self):
        """
        Number of evaluation samples.
        """

        return len(self.records)

    def print_summary(self):

        print("\n")
        print("=" * 60)
        print("RAGAS DATASET")
        print("=" * 60)

        print(f"Samples : {self.size()}")

    def display(self):

        print("\n")
        print("=" * 60)
        print("RAGAS DATASET PREVIEW")
        print("=" * 60)

        for index, sample in enumerate(
                self.records,
                start=1
        ):

            print(f"\nSample {index}")
            print("-" * 60)

            print(f"Question : {sample['question']}")
            print(f"Answer   : {sample['answer']}")
            print(f"Contexts : {len(sample['contexts'])}")
            print(f"Ground Truth : {sample['ground_truth']}")