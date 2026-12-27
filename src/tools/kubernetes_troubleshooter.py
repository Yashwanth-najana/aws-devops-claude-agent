
from pydantic import BaseModel, Field


class KubernetesTroubleshooterInput(BaseModel):
    error: str = Field(
        description="Kubernetes error or pod status to troubleshoot"
    )


KUBERNETES_ISSUES = {
    "crashloopbackoff": {
        "meaning": "The container repeatedly starts and crashes.",
        "causes": [
            "Application startup failure",
            "Incorrect environment variables",
            "Missing configuration or secrets",
            "Application process exits unexpectedly"
        ],
        "commands": [
            "kubectl get pods",
            "kubectl logs <pod-name>",
            "kubectl describe pod <pod-name>"
        ]
    },
    "imagepullbackoff": {
        "meaning": "Kubernetes cannot pull the container image.",
        "causes": [
            "Incorrect image name or tag",
            "Private registry authentication failure",
            "Image does not exist",
            "Network connectivity problems"
        ],
        "commands": [
            "kubectl describe pod <pod-name>",
            "kubectl get events --sort-by=.metadata.creationTimestamp"
        ]
    },
    "pending": {
        "meaning": "The pod has not been scheduled onto a node.",
        "causes": [
            "Insufficient CPU or memory",
            "Node selector mismatch",
            "Unbound persistent volume claim",
            "Node scheduling restrictions"
        ],
        "commands": [
            "kubectl describe pod <pod-name>",
            "kubectl get nodes",
            "kubectl get pvc"
        ]
    },
    "oomkilled": {
        "meaning": "The container was terminated because it exceeded its memory limit.",
        "causes": [
            "Application memory leak",
            "Insufficient container memory limit",
            "High workload or memory consumption"
        ],
        "commands": [
            "kubectl describe pod <pod-name>",
            "kubectl top pod <pod-name>",
            "kubectl get pod <pod-name> -o yaml"
        ]
    },
    "errimagepull": {
        "meaning": "The container image could not be downloaded.",
        "causes": [
            "Invalid image reference",
            "Registry authentication issue",
            "Image unavailable in registry"
        ],
        "commands": [
            "kubectl describe pod <pod-name>",
            "kubectl get events"
        ]
    }
}


def troubleshoot_kubernetes(error: str) -> str:
    """Identify common Kubernetes errors and suggest diagnostic steps."""

    if not error or not error.strip():
        return "Please provide a Kubernetes error or pod status."

    error = error.lower().strip()

    matches = []

    for issue, details in KUBERNETES_ISSUES.items():
        if issue in error:
            matches.append((issue, details))

    if not matches:
        return (
            "No matching issue found. Supported issues: "
            "CrashLoopBackOff, ImagePullBackOff, ErrImagePull, "
            "Pending, and OOMKilled."
        )

    results = []

    for issue, details in matches:
        result = [
            f"Issue: {issue}",
            f"Meaning: {details['meaning']}",
            "Possible causes:"
        ]

        result.extend(f"- {cause}" for cause in details["causes"])

        result.append("Diagnostic commands:")
        result.extend(f"- {command}" for command in details["commands"])

        results.append("\n".join(result))

    return "\n\n".join(results)