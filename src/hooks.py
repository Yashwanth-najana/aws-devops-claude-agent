
from datetime import datetime


def on_tool_start(tool_name, question):
    """Callback executed before a custom tool runs."""

    print("\n========== TOOL START CALLBACK ==========")
    print("Time:", datetime.now().isoformat())
    print("Tool:", tool_name)
    print("Question:", question)
    print("Status: Tool execution started")
    print("==========================================")


def on_tool_result(tool_name, result):
    """Callback executed after a custom tool returns."""

    print("\n========== TOOL RESULT CALLBACK ==========")
    print("Tool:", tool_name)
    print("Status: Tool execution completed")
    print("Result received:", bool(result))
    print("==========================================")