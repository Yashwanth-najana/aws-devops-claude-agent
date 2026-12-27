
from src.tools.aws_knowledge import search_aws_knowledge
from src.tools.kubernetes_troubleshooter import troubleshoot_kubernetes


SKILL_NAME = "devops-troubleshooting"

SKILL_DESCRIPTION = """
A reusable AWS and Kubernetes troubleshooting workflow.

Use this skill when a user asks about:
- AWS infrastructure concepts
- EC2, S3, IAM, VPC, or EKS
- Kubernetes pod errors
- Docker and Jenkins basics
- Common DevOps deployment problems
"""


def run_devops_skill(query: str) -> str:
    """
    Analyze a DevOps question and use the appropriate
    knowledge or troubleshooting tool.
    """

    if not query or not query.strip():
        return "Please provide a DevOps question."

    query_lower = query.lower()

    results = []

    kubernetes_keywords = [
        "crashloopbackoff",
        "imagepullbackoff",
        "errimagepull",
        "pending",
        "oomkilled"
    ]

    aws_keywords = [
        "ec2",
        "s3",
        "iam",
        "vpc",
        "eks",
        "jenkins",
        "docker"
    ]

    for keyword in kubernetes_keywords:
        if keyword in query_lower:
            results.append(
                troubleshoot_kubernetes(query)
            )
            break

    for keyword in aws_keywords:
        if keyword in query_lower:
            results.append(
                search_aws_knowledge(query)
            )
            break

    if not results:
        return (
            "This skill supports AWS and Kubernetes topics. "
            "Try asking about EC2, S3, IAM, VPC, EKS, "
            "CrashLoopBackOff, or ImagePullBackOff."
        )

    return "\n\n".join(results)


def get_skill_info() -> dict:
    """Return skill metadata for reuse by another agent."""

    return {
        "name": SKILL_NAME,
        "description": SKILL_DESCRIPTION.strip(),
        "function": run_devops_skill
    }