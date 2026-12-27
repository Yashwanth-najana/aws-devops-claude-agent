
---

# Agent Architecture & Governance Review

This repository also includes the Module 3 Agent Architecture and Governance Design Review.

## Design Review

The review covers:

- System architecture and data flow
- Session management and recovery
- Reusable skills and tools
- Specialized subagent strategy
- Permission model and least privilege
- Human oversight and approval workflows
- Token budgets and cost management
- Risk analysis and governance

Read the complete review:

[DESIGN_REVIEW.md](DESIGN_REVIEW.md)

## Architecture Diagram

The proposed enterprise architecture is documented in:

[architecture.mmd](architecture.mmd)

The diagram illustrates:

- Enterprise users and identity provider
- Application API and authorization
- Main agent orchestrator
- AWS and Kubernetes subagents
- Reusable skills and tools
- Human approval workflow
- Session database and audit logs
- External LLM API and knowledge cache

## Assessment Deliverables

| Deliverable | File |
|---|---|
| Written design review | DESIGN_REVIEW.md |
| Architecture diagram | architecture.mmd |
| Project implementation | src/ |
| Sample queries | samples/sample_queries.md |
| Session persistence notes | samples/session_persistence.md |