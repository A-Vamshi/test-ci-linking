"""Pushes goldens.json to Confident AI as the dataset the eval gate scores.

Log in first with `deepeval login`, then run: poetry run python push_dataset.py
"""

import json
from pathlib import Path

from deepeval.dataset import EvaluationDataset, Golden

DATASET_ALIAS = "my-dataset"


def main() -> None:
    goldens = [
        Golden(input=golden["input"], expected_output=golden["expected_output"])
        for golden in json.loads(
            (Path(__file__).parent / "goldens.json").read_text()
        )
    ]
    EvaluationDataset(goldens=goldens).push(alias=DATASET_ALIAS)
    print(f"Pushed {len(goldens)} goldens to the dataset {DATASET_ALIAS}.")


if __name__ == "__main__":
    main()
