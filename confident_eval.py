"""The entrypoint Confident's eval gate calls for every golden in the dataset.

Keep this file at the repository root and keep the function named `run`.
"""

from agent import answer


def run(input):
    return answer(input)
