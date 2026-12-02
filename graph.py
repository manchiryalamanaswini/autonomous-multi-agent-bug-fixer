from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.architect import architect_agent
from agents.coder import coder_agent, apply_code_fix
from agents.tester import tester_agent
from agents.reviewer import reviewer_agent


class AgentState(TypedDict, total=False):

    project_path: str

    test_output: str
    tests_passed: bool

    architect_plan: str

    coder_response: str
    fixed_file: str

    reviewer_feedback: str

graph = StateGraph(AgentState)

graph.add_node("tester", tester_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)
graph.add_node("apply_fix", apply_code_fix)
graph.add_node("reviewer", reviewer_agent)


graph.add_edge(START, "tester")



graph.add_edge("architect", "coder")

graph.add_edge("coder", "apply_fix")

graph.add_edge("apply_fix", "tester")

graph.add_edge("reviewer", END)

def check_test_result(state):

    if state["tests_passed"]:
        return "reviewer"
    else:
        return "architect"

graph.add_conditional_edges(
    "tester",
    check_test_result,
    {
        "architect": "architect",
        "reviewer": "reviewer"
    }
)

app = graph.compile()


