from graph import app


state = {
    "project_path": "./broken_project"
}


for event in app.stream(state):

    for node_name, node_output in event.items():

        print(f"\n========== {node_name.upper()} ==========")

        if "test_output" in node_output:
            print(node_output["test_output"])

        if "tests_passed" in node_output:
            print("Tests Passed:", node_output["tests_passed"])

        if "architect_plan" in node_output:
            print("Repair Plan:")
            print(node_output["architect_plan"])

        if "coder_response" in node_output:
            print("Coder Response:")
            print(node_output["coder_response"])

        if "fixed_file" in node_output:
            print("Fixed file:", node_output["fixed_file"])

        if "reviewer_feedback" in node_output:
            print("Reviewer Feedback:")
            print(node_output["reviewer_feedback"])