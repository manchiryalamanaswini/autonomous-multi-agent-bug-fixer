import streamlit as st
import tempfile
from pathlib import Path

from graph import app


st.set_page_config(
    page_title="AI Bug Fixer",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Autonomous Multi-Agent Software Engineer & Bug Fixer")

st.markdown(
    """
    ### 🛠️ AI-Powered Code Repair System
    Upload your Python code and test file, then let our multi-agent system
    **test → analyze → fix → re-test → review** your code automatically.
    """
)
st.markdown("### ⚙️ How It Works")

st.info(
    "1️⃣ AI Tester finds the bugs\n\n"
    "2️⃣ Architect creates a repair plan\n\n"
    "3️⃣ Coder generates the fix\n\n"
    "4️⃣ System applies the fix and re-tests\n\n"
    "5️⃣ Reviewer checks the final result"

)


st.subheader("📂 Upload Your Project")

st.info(
    "Upload your Python source file and its pytest test file "
    "to start the automatic bug-fixing process."
)

col1, col2 = st.columns(2)

with col1:

    uploaded_file = st.file_uploader(
        "🐍 Python Source Code",
        type=["py"],
        help="Upload the Python file that contains the code you want to fix."
    )

with col2:

    test_file = st.file_uploader(
        "🧪 Pytest Test File",
        type=["py"],
        help="Upload the pytest file used to test your Python code."
    )

if uploaded_file is not None:

   if uploaded_file is not None:

    st.success(
        f"✅ Source file ready: `{uploaded_file.name}`"
    )

    code = uploaded_file.read().decode("utf-8")
    st.subheader("Your Code")

    st.code(
        code,
        language="python"
    )


if uploaded_file is not None and test_file is not None:

    st.success("Both files are ready.")

    if st.button(
    "🚀 Start Automatic Bug Fixing",
    use_container_width=True
):

        # Create temporary project folder
        temp_dir = tempfile.mkdtemp()

        # Save uploaded Python file
        source_path = Path(temp_dir) / uploaded_file.name

        source_path.write_text(
            code,
            encoding="utf-8"
        )

        # Save uploaded test file
        test_code = test_file.read().decode("utf-8")

        test_path = Path(temp_dir) / test_file.name

        test_path.write_text(
            test_code,
            encoding="utf-8"
        )

        st.info("🤖 Multi-Agent Bug Fixer is running...")


        # Initial state for LangGraph
        state = {
            "project_path": temp_dir
        }


        try:

            # Run LangGraph
            for event in app.stream(state):

                for node_name, node_output in event.items():

                    agent_titles = {
                        "tester": "🧪 TESTER",
                        "architect": "🏗️ ARCHITECT",
                        "coder": "💻 CODER",
                        "apply_fix": "🔧 APPLY FIX",
                        "reviewer": "🔍 REVIEWER"
                    }

                    st.subheader(
                        agent_titles.get(
                            node_name,
                            node_name.upper()
                        )
                    )
                    # Tester output
                    if "test_output" in node_output:

                        st.code(
                            node_output["test_output"],
                            language="text"
                        )


                    if "tests_passed" in node_output:

                      if node_output["tests_passed"]:
                         st.success("✅ All tests passed successfully!")
                      else:
                        st.error("❌ Some tests failed. AI agents are working on the fix...")


                    # Architect output
                    if "architect_plan" in node_output:

                        st.markdown("### 📋 Repair Plan")

                        st.info(
                        node_output["architect_plan"]
                        )
                        


                    # Coder output
                if "coder_response" in node_output:

                    st.markdown("### 💻 Generated Fix")

                    st.code(
                 node_output["coder_response"],
                 language="python"
                 )


                    # Apply Fix output
                    if "fixed_file" in node_output:

                     st.success(
                     f"🔧 Fix applied successfully to: "
                     f"{node_output['fixed_file']}"
                      )


                    # Reviewer output
                    if "reviewer_feedback" in node_output:

                      st.markdown("### 🔍 Final Code Review")

                      st.success(
                      node_output["reviewer_feedback"]
                     )


            st.success(
                "🎉 Bug fixing process completed successfully!"
                 )

            st.markdown(
              "### ✅ Final Result"
            )

            st.write(
                 "The AI agents tested your code, identified the problem, "
                 "applied a fix, re-tested the code, and completed the review."
            )

            # Find the fixed file
            fixed_file_path = (
                Path(temp_dir)
                / uploaded_file.name
            )


            if fixed_file_path.exists():

                fixed_code = fixed_file_path.read_text(
                    encoding="utf-8"
                )


                st.subheader(
                    "📥 Fixed Code"
                )


                st.code(
                    fixed_code,
                    language="python"
                )


                st.download_button(
                    label="📥 Download Fixed Code",
                    data=fixed_code,
                    file_name=f"fixed_{uploaded_file.name}",
                    mime="text/plain"
                )


        except Exception as e:

            st.error(
                "❌ Something went wrong."
            )

            st.exception(e)