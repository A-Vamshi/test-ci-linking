import json
from pathlib import Path

import pytest
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

from agent import answer

GOLDENS = json.loads((Path(__file__).parent / "goldens.json").read_text())


@pytest.mark.parametrize(
    "golden", GOLDENS, ids=[golden["input"] for golden in GOLDENS]
)
def test_agent(golden):
    test_case = LLMTestCase(
        input=golden["input"],
        actual_output=answer(golden["input"]),
        expected_output=golden["expected_output"],
    )
    assert_test(test_case, [AnswerRelevancyMetric(threshold=0.7)])
