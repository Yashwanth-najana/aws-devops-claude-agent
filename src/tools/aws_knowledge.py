
from pydantic import BaseModel, Field


class AWSKnowledgeInput(BaseModel):
    query: str = Field(
        description="AWS or DevOps topic to search for"
    )


KNOWLEDGE_BASE = {
    "ec2": {
        "title": "Amazon EC2",
        "content": (
            "Amazon EC2 provides scalable virtual servers in AWS. "
            "You can select instance types, operating systems, "
            "storage, and networking configurations."
        ),
        "source": "AWS EC2 documentation"
    },
    "s3": {
        "title": "Amazon S3",
        "content": (
            "Amazon S3 is an object storage service. "
            "It stores files as objects inside buckets. "
            "It supports versioning, lifecycle policies, "
            "encryption, and access control."
        ),
        "source": "AWS S3 documentation"
    },
    "iam": {
        "title": "AWS IAM",
        "content": (
            "AWS IAM manages identities and permissions. "
            "Use users, roles, policies, and groups to control "
            "access. Follow least-privilege permissions."
        ),
        "source": "AWS IAM documentation"
    },
    "vpc": {
        "title": "Amazon VPC",
        "content": (
            "Amazon VPC provides an isolated virtual network. "
            "It supports public and private subnets, route tables, "
            "internet gateways, and security groups."
        ),
        "source": "AWS VPC documentation"
    },
    "eks": {
        "title": "Amazon EKS",
        "content": (
            "Amazon EKS is a managed Kubernetes service. "
            "It runs Kubernetes control planes and supports "
            "deploying containerized applications."
        ),
        "source": "AWS EKS documentation"
    },
    "jenkins": {
        "title": "Jenkins CI/CD",
        "content": (
            "Jenkins automates software build, test, and deployment "
            "pipelines. A Jenkinsfile can define pipeline stages "
            "such as checkout, build, test, and deploy."
        ),
        "source": "Jenkins documentation"
    },
    "docker": {
        "title": "Docker",
        "content": (
            "Docker packages applications and dependencies into "
            "containers. Docker images are used to create "
            "consistent application environments."
        ),
        "source": "Docker documentation"
    }
}


def search_aws_knowledge(query: str) -> str:
    """Search the local AWS and DevOps knowledge base."""

    if not query or not query.strip():
        return "Please provide an AWS or DevOps search query."

    query = query.lower().strip()

    matches = []

    for keyword, item in KNOWLEDGE_BASE.items():
        if keyword in query or query in item["title"].lower():
            matches.append(item)

    if not matches:
        return (
            "No matching information found in the local knowledge base. "
            "Try searching for EC2, S3, IAM, VPC, EKS, Jenkins, or Docker."
        )

    results = []

    for item in matches:
        results.append(
            f"Topic: {item['title']}\n"
            f"Information: {item['content']}\n"
            f"Source: {item['source']}"
        )

    return "\n\n".join(results)