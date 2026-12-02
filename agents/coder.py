from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pathlib import Path

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash"
)


def coder_agent(state):

    project_path = Path(state["project_path"])
    plan = state["architect_plan"]

    python_files = list(project_path.glob("*.py"))

    project_code = ""

    for file in python_files:
        project_code += f"\n\n===== {file.name} =====\n"
        project_code += file.read_text()

    prompt = f"""
You are a Python software engineer.

The Architect gave this repair plan:

{plan}

Here is the current project code:

{project_code}

Fix the problem described in the repair plan.

Return:

FILE: filename.py

CODE:
The complete corrected Python code.

Do not modify test files.
"""

    response = llm.invoke(prompt)

    coder_response = response.text

    return {
        "coder_response": coder_response
    }


def apply_code_fix(state):

    response = state["coder_response"]

    # Get the filename
    file_name = response.split("FILE:")[1].splitlines()[0].strip()

    # If Gemini gives the full path, keep only the filename
    file_name = Path(file_name).name

    # Get the Python code
    if "```python" in response:
        code = response.split("```python", 1)[1].split("```", 1)[0].strip()
    else:
        code = response.split("CODE:", 1)[1].strip()

    # Create the correct file path
    file_path = Path(state["project_path"]) / file_name

    # Write corrected code into the actual Python file
    file_path.write_text(code, encoding="utf-8")

    return {
        "fixed_file": file_name
    }