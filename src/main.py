
from src.agent import run_agent
from src.governance import validate_user
from src.session_manager import (
    initialize_database,
    create_session,
    load_history,
    save_history,
    get_session_usage,
    update_session_usage
)
from src.spend_control import get_usage_report
import uuid


def main():
    initialize_database()

    print("\n======================================")
    print("       AWS DEVOPS AI AGENT")
    print("======================================")
    print("Model: openai/gpt-oss-20b")

    # Step 1: Get and validate user
    user_id = input(
        "Enter user ID (default: demo-user): "
    ).strip()

    if not user_id:
        user_id = "demo-user"

    try:
        validate_user(user_id)
    except PermissionError as error:
        print("\n", error)
        return

    # Step 2: Resume or create a session
    session_id = input(
        "Enter existing session ID to resume (leave blank for new): "
    ).strip()

    if session_id:
        try:
            history = load_history(session_id, user_id)
        except PermissionError as error:
            print("\n", error)
            return

        if history is None:
            print("Session not found. Creating a new session.")
            session_id = str(uuid.uuid4())
            create_session(session_id, user_id)
            history = None
        else:
            print("Previous conversation restored successfully.")

    else:
        session_id = str(uuid.uuid4())
        create_session(session_id, user_id)
        history = None

    print("\nSession ID:", session_id)
    print("Type 'exit' to quit.\n")

    # Step 3: Main conversation loop
    while True:
        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Agent stopped.")
            print("Save this session ID to resume later:")
            print(session_id)
            break

        if not question:
            continue

        try:
            previous_input, previous_output = get_session_usage(
                session_id
            )

            previous_total = previous_input + previous_output

            result = run_agent(
                question,
                history,
                user_id,
                previous_total
            )

            history = result["history"]

            save_history(
                session_id,
                user_id,
                history
            )

            update_session_usage(
                session_id,
                result["input_tokens"],
                result["output_tokens"]
            )

            report = get_usage_report(
                result["input_tokens"],
                result["output_tokens"],
                result["total_session_tokens"]
            )

            print("\nAgent:")
            print(result["answer"])

            print("\n----- Usage Metrics -----")
            print("Input tokens:", report["input_tokens"])
            print("Output tokens:", report["output_tokens"])
            print(
                "Session total tokens:",
                report["total_session_tokens"]
            )
            print(
                "Estimated cost (USD):",
                report["estimated_cost_usd"]
            )
            print(
                "Maximum output tokens:",
                report["max_output_tokens"]
            )
            print(
                "Maximum session tokens:",
                report["max_session_tokens"]
            )
            print(
                "Maximum run cost (USD):",
                report["max_run_cost_usd"]
            )
            print("-------------------------\n")

        except Exception as error:
            print("\nAgent error:", error, "\n")


if __name__ == "__main__":
    main()