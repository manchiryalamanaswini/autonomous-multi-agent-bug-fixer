from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key from .env
load_dotenv()

# Create Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",

)


def architect_agent(state):

    prompt = f"""
You are a software architect.

Analyze the broken Python project.

Project path:
{state["project_path"]}

Test output:
{state.get("test_output", "")}

Your job is to identify the bugs.

Provide:
1. Which file contains the problem
2. What the problem is
3. What should be changed
4. A short repair plan

Do NOT modify any files.
Do NOT write the complete code.

Return only the repair plan.
"""

    response = llm.invoke(prompt)

    return {
        "architect_plan": response.text
    }