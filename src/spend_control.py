
import os
from dotenv import load_dotenv

load_dotenv()

MAX_OUTPUT_TOKENS = int(
    os.getenv("MAX_OUTPUT_TOKENS", "700")
)

MAX_SESSION_TOKENS = int(
    os.getenv("MAX_SESSION_TOKENS", "10000")
)

MAX_RUN_COST_USD = float(
    os.getenv("MAX_RUN_COST_USD", "0.05")
)

INPUT_COST_PER_MILLION = float(
    os.getenv("COST_PER_1M_INPUT_TOKENS", "0")
)

OUTPUT_COST_PER_MILLION = float(
    os.getenv("COST_PER_1M_OUTPUT_TOKENS", "0")
)


def estimate_cost(input_tokens, output_tokens):
    input_cost = (
        input_tokens / 1_000_000
    ) * INPUT_COST_PER_MILLION

    output_cost = (
        output_tokens / 1_000_000
    ) * OUTPUT_COST_PER_MILLION

    return input_cost + output_cost


def check_session_limit(
    previous_tokens,
    input_tokens,
    output_tokens
):
    total_tokens = (
        previous_tokens
        + input_tokens
        + output_tokens
    )

    if total_tokens > MAX_SESSION_TOKENS:
        raise PermissionError(
            "Session token limit exceeded. "
            "Please start a new session."
        )

    return total_tokens


def check_run_cost(input_tokens, output_tokens):
    cost = estimate_cost(input_tokens, output_tokens)

    if cost > MAX_RUN_COST_USD:
        raise PermissionError(
            "Maximum run cost limit exceeded."
        )

    return cost


def get_usage_report(
    input_tokens,
    output_tokens,
    total_session_tokens
):
    cost = estimate_cost(input_tokens, output_tokens)

    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_session_tokens": total_session_tokens,
        "estimated_cost_usd": round(cost, 8),
        "max_output_tokens": MAX_OUTPUT_TOKENS,
        "max_session_tokens": MAX_SESSION_TOKENS,
        "max_run_cost_usd": MAX_RUN_COST_USD
    }