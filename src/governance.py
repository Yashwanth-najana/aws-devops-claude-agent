
import os
from dotenv import load_dotenv

load_dotenv()

# Approved AI models
ALLOWED_MODELS = {
    os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
}

# Approved users
AUTHORIZED_USERS = {
    "demo-user"
}

# Approved custom tools
ALLOWED_TOOLS = {
    "aws_knowledge_search",
    "kubernetes_troubleshooter"
}


def validate_user(user_id):
    if user_id not in AUTHORIZED_USERS:
        raise PermissionError(
            f"Access denied: User '{user_id}' is not authorized."
        )
    return True


def validate_model(model):
    if model not in ALLOWED_MODELS:
        raise PermissionError(
            f"Blocked: Model '{model}' is not approved."
        )
    return True


def validate_tool(tool_name):
    if tool_name not in ALLOWED_TOOLS:
        raise PermissionError(
            f"Blocked: Tool '{tool_name}' is not approved."
        )
    return True


def validate_request(user_id, model, tool_name=None):
    validate_user(user_id)
    validate_model(model)

    if tool_name:
        validate_tool(tool_name)

    return True