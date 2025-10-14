from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, context_precision
from datasets import Dataset
from agents.graph import run

CASES = [
  {"question":"Fix failing CI due to dependency vulnerabilities","ground_truth":"Pin dependencies, update action versions, add SAST"},
  {"question":"Add SAST scan to pipeline","ground_truth":"Add CodeQL with PR and cron triggers"}
]

def collect(case):
    out = run(case["question"])
    return {
      "question": case["question"],
      "answer": out["pr"],
      "contexts": [out["context"]],
      "ground_truth": case["ground_truth"]
    }

if __name__ == "__main__":
    ds = Dataset.from_list([collect(c) for c in CASES])
    res = evaluate(ds, metrics=[faithfulness, answer_relevancy, context_precision])
    print(res)
