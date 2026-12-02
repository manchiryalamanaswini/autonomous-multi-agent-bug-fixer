import subprocess


def run_tests(project_path: str):
    result = subprocess.run(
        ["pytest", "-q"],
        cwd=project_path,
        capture_output=True,
        text=True
    )

    return {
        "return_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "passed": result.returncode == 0
    }