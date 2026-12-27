
# AWS DevOps AI Agent

A domain-specific AI assistant designed to answer AWS and DevOps questions and troubleshoot common Kubernetes issues.

## Features

- AWS knowledge search
- Kubernetes troubleshooting
- Reusable DevOps troubleshooting skill
- SQLite-based conversation history
- Session restoration across application restarts
- User authorization and model/tool allow-lists
- Maximum output token and session token controls
- Estimated API cost monitoring
- Tool execution start and result callbacks

## Technology Stack

- Python
- Groq API
- openai/gpt-oss-20b
- Pydantic
- SQLite
- python-dotenv

## Project Structure

```text
aws-devops-claude-agent/
├── src/
│   ├── main.py
│   ├── agent.py
│   ├── governance.py
│   ├── session_manager.py
│   ├── spend_control.py
│   ├── hooks.py
│   ├── tools/
│   │   ├── aws_knowledge.py
│   │   └── kubernetes_troubleshooter.py
│   └── skills/
│       └── devops_troubleshooting/
│           ├── __init__.py
│           └── skill.py
├── data/
├── samples/
├── .env
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd aws-devops-claude-agent
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install groq python-dotenv pydantic
```

## Environment Configuration

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

MAX_OUTPUT_TOKENS=700
MAX_SESSION_TOKENS=10000
MAX_RUN_COST_USD=0.05

COST_PER_1M_INPUT_TOKENS=0.0
COST_PER_1M_OUTPUT_TOKENS=0.0
```

Never commit your API key.

## Run the Agent

```bash
python -m src.main
```

Use the authorized user ID:

```text
demo-user
```

Ask questions such as:

- Explain AWS EC2
- Explain Amazon S3
- What is AWS IAM?
- My Kubernetes pod is showing CrashLoopBackOff. How can I fix it?
- How do I troubleshoot ImagePullBackOff?

## Session Management

The application stores conversation history and token usage in SQLite.

Session IDs can be saved and reused after restarting the application to restore previous conversations.

Database location:

```text
data/sessions.db
```

## Governance

The application implements:

- Authorized user validation
- Approved model validation
- Approved custom tool validation
- Access denial for unauthorized users

The default authorized user is `demo-user`.

## Spend Controls

The application includes:

- Maximum output token configuration
- Maximum session token configuration
- Maximum estimated run cost
- Input and output token usage reporting

Token estimates and cost calculations depend on configured rates. Zero cost rates represent a configured free-tier estimate, not a guarantee of unlimited free API usage.

## Tool Callbacks

The hooks module provides callbacks before and after custom tool execution.

- `on_tool_start()`
- `on_tool_result()`

## Reusable Skill

The `devops_troubleshooting` skill provides a reusable workflow for AWS knowledge questions and Kubernetes troubleshooting.

## Implementation Note

This project uses the Groq API with `openai/gpt-oss-20b` and Python-based tool routing.

It is an alternative implementation inspired by the Claude Agent SDK assignment. It does not use the official Anthropic Claude Agent SDK or its native hooks and tool execution framework.

## License

MIT License