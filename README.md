# Autonomous Multi-Agent Software Engineer & Bug Fixer

An AI-powered Python code repair system built using **LangGraph, Gemini, Python, and Streamlit**.

## Project Overview

This project uses multiple AI agents to automatically identify bugs, generate fixes, apply code changes, run tests again, and review the final result.

## Multi-Agent Workflow

1. **Tester Agent** – Runs pytest and identifies failing tests.
2. **Architect Agent** – Analyzes errors and creates a repair plan.
3. **Coder Agent** – Generates corrected Python code using Gemini.
4. **Apply Fix** – Applies the generated code to the project.
5. **Tester Agent** – Runs tests again to verify the fix.
6. **Reviewer Agent** – Reviews the final test results.

## Technologies Used

- Python
- LangGraph
- Gemini API
- LangChain Google GenAI
- Streamlit
- Pytest

## Project Structure

```text
multi-agent-code-fixer/
│
├── agents/
│   ├── architect.py
│   ├── coder.py
│   ├── reviewer.py
│   └── tester.py
│
├── tools/
│   └── test_runner.py
│
├── broken_project/
│   ├── calculator.py
│   └── test_calculator.py
│
├── app.py
├── graph.py
├── main.py
├── requirements.txt
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/manchiryalamanaswini/autonomous-multi-agent-bug-fixer.git
```

2. Open the project folder:

```bash
cd autonomous-multi-agent-bug-fixer
```

3. Create and activate a virtual environment:

```bash
python -m venv myenv
```

Windows:

```powershell
myenv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project folder and add your Gemini API key:

```text
GOOGLE_API_KEY=your_gemini_api_key
```

Do not upload your `.env` file or API key to GitHub.

## Run the Application

```bash
streamlit run app.py
```

Upload a Python source file and its pytest test file through the Streamlit interface to start the bug-fixing workflow.

## Example Output

- Initial test result: 2 failed, 1 passed
- AI agents analyze and fix the bugs.
- Final test result: 3 passed
- Reviewer checks the final result.

## Future Enhancements

- Support for multiple Python files and complete project uploads.
- Secure isolated code execution.
- Cloud deployment.
- Improved code review and debugging capabilities.

## Author

Manaswini
