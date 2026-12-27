
import os

from dotenv import load_dotenv
from groq import Groq

from src.tools.aws_knowledge import search_aws_knowledge
from src.tools.kubernetes_troubleshooter import troubleshoot_kubernetes
from src.governance import validate_request
from src.spend_control import (
    MAX_OUTPUT_TOKENS,
    MAX_SESSION_TOKENS,
    MAX_RUN_COST_USD,
    estimate_cost
)
from src.hooks import on_tool_start, on_tool_result

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

SYSTEM_PROMPT = """
You are an AWS and DevOps knowledge assistant.
Use the supplied tool result as your primary source.
Explain the result clearly and simply.
Do not invent tool results.
If information is unavailable, say so.
"""


def run_agent(
    question,
    conversation_history=None,
    user_id="demo-user",
    previous_session_tokens=0
):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    text = question.lower()

    # Step 1: Select a tool
    if any(word in text for word in [
        "crashloopbackoff",
        "imagepullbackoff",
        "errimagepull",
        "oomkilled",
        "kubernetes pod",
        "kubectl",
        "pod pending"
    ]):
        tool_name = "kubernetes_troubleshooter"

    elif any(word in text for word in [
        "ec2", "s3", "iam", "vpc",
        "eks", "jenkins", "docker", "aws"
    ]):
        tool_name = "aws_knowledge_search"

    else:
        tool_name = None

    # Step 2: Enforce governance
    validate_request(user_id, MODEL, tool_name)

    # Step 3: Execute approved tool with callbacks
    if tool_name:
        on_tool_start(tool_name, question)

    if tool_name == "kubernetes_troubleshooter":
        tool_result = troubleshoot_kubernetes(question)

    elif tool_name == "aws_knowledge_search":
        tool_result = search_aws_knowledge(question)

    else:
        tool_result = "No matching custom tool was selected."

    if tool_name:
        on_tool_result(tool_name, tool_result)

    # Step 4: Prepare conversation history
    if conversation_history is None:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
    else:
        messages = list(conversation_history)

    user_content = f"""
Employee question:
{question}

Selected tool:
{tool_name or "None"}

Tool result:
{tool_result}

Answer the employee using the available tool result.
"""

    messages.append({
        "role": "user",
        "content": user_content
    })

    # Step 5: Estimate input tokens
    estimated_input_tokens = sum(
        len(str(message["content"])) // 4 + 1
        for message in messages
    )

    projected_session_tokens = (
        previous_session_tokens
        + estimated_input_tokens
        + MAX_OUTPUT_TOKENS
    )

    if projected_session_tokens > MAX_SESSION_TOKENS:
        raise PermissionError(
            "Session token limit reached. Please start a new session."
        )

    projected_cost = estimate_cost(
        estimated_input_tokens,
        MAX_OUTPUT_TOKENS
    )

    if projected_cost > MAX_RUN_COST_USD:
        raise PermissionError(
            "Projected run cost exceeds the configured limit."
        )

    # Step 6: Call Groq
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=MAX_OUTPUT_TOKENS
    )

    usage = response.usage

    input_tokens = usage.prompt_tokens if usage else 0
    output_tokens = usage.completion_tokens if usage else 0

    answer = response.choices[0].message.content or ""

    # Step 7: Calculate usage
    actual_cost = estimate_cost(
        input_tokens,
        output_tokens
    )

    if actual_cost > MAX_RUN_COST_USD:
        raise PermissionError(
            "Actual run cost exceeded the configured limit."
        )

    total_session_tokens = (
        previous_session_tokens
        + input_tokens
        + output_tokens
    )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    return {
        "answer": answer,
        "history": messages,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_session_tokens": total_session_tokens,
        "estimated_cost_usd": round(actual_cost, 8),
        "tool_name": tool_name
    }