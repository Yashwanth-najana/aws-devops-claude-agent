# Agent Architecture & Governance Review

**Project:** Enterprise AWS DevOps AI Knowledge Assistant  
**Author:** Yashwanth_najana  
**Module:** 3 – Agent Architecture & Governance Review

## 1. Architecture

The proposed system is an enterprise AWS and DevOps AI assistant that helps employees understand AWS services, troubleshoot Kubernetes issues, and retrieve approved operational knowledge.

The architecture consists of an employee interface, authentication layer, agent orchestrator, reusable skills, specialized subagents, approved tools, persistent storage, and an external LLM API.

**Data flow:**

1. An employee submits a question through the application.
2. The identity layer authenticates the employee.
3. The orchestrator checks user permissions and request policies.
4. The orchestrator selects an appropriate skill or delegates to a specialized subagent.
5. The selected tool retrieves approved AWS or Kubernetes information.
6. The model generates a response using the retrieved information.
7. Output validation checks the response before it is returned.
8. Session information, tool activity, token usage, and security events are recorded.

**Design rationale:** Separating authentication, orchestration, tools, and storage makes the system easier to secure, maintain, and scale.

## 2. Session Management

The agent uses persistent conversation sessions identified by a unique session ID.

Conversation history and token usage are stored in a database. SQLite is used in the current prototype. For production, an encrypted and managed database such as Amazon RDS would provide stronger operational scalability.

Session management includes:

- Unique session IDs associated with authenticated users.
- Conversation history persistence.
- Session ownership validation.
- Configurable session expiration and inactivity timeout.
- Recovery after application restarts.
- Token usage tracking per session.

Sensitive information should not be stored unnecessarily in conversation history. Data retention and deletion policies must follow organizational requirements.

**Design rationale:** Persistent sessions improve continuity, while ownership checks and expiration reduce unauthorized access and unnecessary data retention.

## 3. Skills and Reusability

The architecture uses reusable skills to organize domain-specific tasks.

The DevOps troubleshooting skill handles AWS knowledge questions and Kubernetes troubleshooting requests.

Custom tools include:

- AWS Knowledge Search
- Kubernetes Troubleshooter

Each tool uses typed input schemas and should validate inputs before execution.

Skills provide reusable task workflows, while tools perform narrowly scoped operations.

**Design rationale:** Modular skills and tools improve maintainability, testing, and reuse without duplicating business logic.

## 4. Subagent Strategy

The proposed production architecture uses specialized child agents for complex requests.

- **AWS Subagent:** Handles EC2, S3, IAM, VPC, and EKS questions.
- **Kubernetes Subagent:** Investigates pod errors, deployment issues, and cluster health.
- **Security Review Subagent:** Reviews proposed operational actions for security and policy violations.

The main orchestrator delegates tasks based on request classification. Child agents receive only the context and tools necessary for their assigned task.

Child agents cannot independently perform privileged infrastructure changes. Their recommendations are returned to the orchestrator for validation.

**Design rationale:** Specialization improves task clarity and limits unnecessary tool access. Delegation is used only when it provides meaningful value because multiple model calls increase latency and cost.

## 5. Permission Model

The system follows the principle of least privilege.

- Authenticate users through enterprise identity services such as AWS IAM Identity Center or an OIDC-compatible identity provider.
- Authorize users using roles and explicit permissions.
- Maintain an approved model allow-list.
- Maintain an approved tool allow-list.
- Give AWS diagnostic tools read-only IAM permissions.
- Use Kubernetes RBAC with restricted namespaces and read-only permissions.
- Store API credentials in AWS Secrets Manager.
- Never expose credentials or sensitive infrastructure information in model prompts or responses.

Any infrastructure modification must use a separate, explicitly authorized execution service.

**Design rationale:** Restricting access at the identity, application, and infrastructure layers reduces the risk of privilege escalation and unauthorized operations.

## 6. Human Oversight

The assistant is designed primarily for knowledge retrieval and operational recommendations.

Human approval is mandatory before production-impacting operations, including infrastructure modifications, deployments, permission changes, and resource deletion.

The approval workflow is:

1. The agent prepares a proposed action.
2. A policy engine checks the action and its risk level.
3. A change request is sent to an authorized engineer.
4. The engineer approves or rejects the request.
5. An execution service performs an approved action.
6. The result is recorded in the audit log.

High-risk or ambiguous requests are escalated to a human operator.

**Design rationale:** Human approval prevents autonomous execution of potentially destructive operations and provides accountability.

## 7. Cost Management

The system applies configurable cost and token controls.

- Maximum output tokens per request.
- Maximum token budget per session.
- Maximum estimated cost per run.
- Model selection based on task complexity.
- Caching for frequently requested, non-sensitive knowledge.
- Monitoring of input tokens, output tokens, latency, and estimated API cost.

Simple AWS questions can use a smaller, lower-cost model. Complex troubleshooting requests can use a more capable approved model when justified.

Cache entries must have expiration periods and must not expose one employee's private information to another.

**Design rationale:** Token limits and caching reduce unnecessary model calls, latency, and operational expenditure.

## 8. Risk Analysis

| Risk | Mitigation |
|---|---|
| Prompt injection | Treat user input and retrieved content as untrusted; enforce policies outside the model. |
| Unauthorized access | Authenticate users and enforce role-based authorization. |
| Sensitive data disclosure | Redact secrets and apply output filtering. |
| Excessive agent permissions | Restrict tools and use read-only infrastructure access. |
| Incorrect model responses | Ground answers in approved knowledge and escalate uncertain cases. |
| Destructive operations | Require explicit human approval. |
| API or model failure | Use timeouts, bounded retries, and graceful error handling. |
| Excessive API spending | Enforce token budgets, cost monitoring, and caching. |
| Session data exposure | Enforce session ownership, encryption, and retention policies. |

Security testing should include prompt-injection tests, authorization tests, input validation, output validation, dependency scanning, and audit-log verification.

## 9. Observability and Governance

Every request should have a correlation ID and an auditable record of the authenticated user, selected skill, tool invocation, policy decision, model identifier, token usage, latency, and outcome.

Sensitive information and API secrets must be excluded from logs.

The governance approach follows the NIST AI Risk Management Framework:

- **GOVERN:** Establish ownership, policies, and accountability.
- **MAP:** Identify system context and potential risks.
- **MEASURE:** Test security, reliability, accuracy, and performance.
- **MANAGE:** Mitigate risks, monitor incidents, and improve controls.

## 10. Implementation Status and Limitations

The current prototype implements AWS and Kubernetes knowledge tools, a reusable DevOps skill, SQLite session persistence, basic user and tool allow-lists, token controls, estimated cost reporting, and tool callbacks.

The enterprise architecture described above includes additional proposed production controls, including federated identity, specialized subagents, human approval workflows, centralized audit storage, and production-grade output filtering. These are design recommendations and are not all implemented in the current prototype.

The prototype uses the Groq API with `openai/gpt-oss-20b` and Python-based tool routing. It does not use the official Anthropic Claude Agent SDK.

## References

1. Anthropic – [Building with Claude](https://docs.anthropic.com/en/docs/build-with-claude/overview)
2. OWASP – [Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
3. NIST – [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
4. AWS – [Well-Architected Machine Learning Lens](https://docs.aws.amazon.com/wellarchitected/latest/machine-learning-lens/)
