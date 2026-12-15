# test-ci-linking

A mock support agent for Nimbus Notes, a made-up note-taking app, used to demo
deepeval's CI/CD integration with Confident AI.

The agent (`agent.py`) answers from a small built-in knowledge base, so it needs
no model or API key. Its answers only change when the code does, which makes
regressions easy to show.

| File | What it's for |
| --- | --- |
| `agent.py` | The agent: `answer(question)` returns a reply |
| `goldens.json` | Six questions with expected answers |
| `test_agent.py` | Unit tests for `deepeval test run`, scored with Answer Relevancy |
| `push_dataset.py` | Pushes `goldens.json` to Confident AI as the eval gate's dataset |

deepeval is pinned to the `feat/ci-unit-test-runs-2` branch until `deepeval link-ci`
ships in a release.

## Setup

```bash
poetry install
poetry run deepeval login
```

Put `OPENAI_API_KEY` in `.env`: the unit tests use it to score answers.

## Demo

**Unit tests in CI**

```bash
poetry run deepeval test run test_agent.py
poetry run deepeval link-ci
```

`link-ci` opens a pull request that adds `.github/workflows/deepeval.yml`. Every
pull request then runs the tests, and the runs show under the repository's
Unit tests tab in Confident AI.

**Eval gate on pull requests**

```bash
poetry run python push_dataset.py
poetry run deepeval link-ci --dataset my-dataset --metric-collection my-metrics \
  --branch deepeval/link-ci-eval-gate
```

Create the `my-metrics` evaluator collection in Confident AI first, for example
with Answer Relevancy. The pull request `link-ci` opens adds
`.github/workflows/confident-eval-gate.yml` and `confident_eval.py`, whose `run(input)`
the eval gate calls for every golden. Make it call the agent:

```python
from agent import answer


def run(input):
    return answer(input)
```

Then merge the pull request: that push to `main` scores the first baseline. Later
pull requests into `main` are compared with it.

**Show a regression**

Open a pull request that makes `answer()` in `agent.py` return `FALLBACK` for
every question. The unit tests fail, and the eval gate reports a regression
against the baseline.
