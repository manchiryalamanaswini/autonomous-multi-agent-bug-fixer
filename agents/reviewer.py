from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash"
)


def reviewer_agent(state):

    project_path = state["project_path"]
    test_output = state["test_output"]

    prompt = f"""
You are a senior Python code reviewer.

The Python project is located at:
{project_path}

The latest test results are:

{test_output}

Review the result and decide whether the code fix was successful.

If all tests passed, explain briefly why the fix is acceptable.

If tests failed, explain what still needs to be fixed.

Return a short review.
"""

    response = llm.invoke(prompt)

    return {
        "reviewer_feedback": response.text
    }