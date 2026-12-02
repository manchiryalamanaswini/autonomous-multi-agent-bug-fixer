from tools.test_runner import run_tests


def tester_agent(state):

    result = run_tests(
        state["project_path"]
    )

    test_output = (
        result["stdout"]
        + "\n"
        + result["stderr"]
    )

    return {
        "test_output": test_output,
        "tests_passed": result["passed"]
    }