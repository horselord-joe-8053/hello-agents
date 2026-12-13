"""Local checks with synthetic results. No remote model or datasets."""
import json
from unittest.mock import Mock
from hello_agents.evaluation import BFCLDataset, BFCLEvaluator, GAIAEvaluator, LLMJudgeEvaluator, AIDataset, WinRateEvaluator
from hello_agents.tools import BFCLEvaluationTool, GAIAEvaluationTool, SearchTool
from hello_agents.evaluation.benchmarks.bfcl.metrics import BFCLMetrics
from hello_agents.evaluation.benchmarks.gaia.metrics import GAIAMetrics

def score(problem, model):
    result = LLMJudgeEvaluator(llm=model).evaluate_single(problem)
    return dict(result["scores"], average_score=result["total_score"], feedback=result["evaluation_text"])

if __name__ == "__main__":
    assert BFCLMetrics.calculate_accuracy(["search","read"],["search","save"]) == .5
    assert GAIAMetrics.calculate_exact_match_rate([{"exact_match":True},{"exact_match":False}]) == .5
    model = Mock()
    model.invoke.return_value = json.dumps(dict(correctness=5, clarity=4, difficulty_match=2, completeness=5))
    result = score(dict(problem_id="sample",problem="2+2",answer="4",solution="Add two and two."),model)
    assert result["average_score"] == 4 and result["difficulty_match"] == 2
    print("PASS: BFCL and GAIA metrics, scripted judge result mapping")
