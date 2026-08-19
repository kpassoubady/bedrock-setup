# Building Production-Ready Agents with Amazon Bedrock AgentCore

## AM/PM Delivery Outline

| Course detail | Value |
| --- | --- |
| Duration | 4 hours per cohort |
| Audience | Software Developers, ML Engineers, Platform Engineers |
| Skill level | Intermediate |
| Format | Instructor-led course with demonstrations, quizzes, and a hands-on lab |
| Primary client context | Salesforce and Agentforce integration boundaries |
| Secondary reference context | Retail and e-commerce; retained in the PDF and skipped during live delivery |

## Delivery Model

| | Day 1 |
| --- | --- |
| **Morning Cohort** | Session 1 (AM) |
| **Afternoon Cohort** | Session 1 (PM, repeated) |

The instructor delivers the same four-hour session twice. The morning cohort attends from 8:00 AM to 12:00 PM. The afternoon cohort attends from 1:00 PM to 5:00 PM. Both cohorts receive the same instruction, demonstrations, quiz questions, lab tasks, and completion criteria.

## Course Overview

Participants learn how Amazon Bedrock AgentCore supports the execution and operation of agentic applications. The course follows one request from an authenticated caller through Runtime, Gateway, Identity, Memory, and Observability. These are the five capabilities covered in the session, not the complete AgentCore service catalog. The instructor briefly positions Harness, Policy, Evaluations, Registry, Browser, Code Interpreter, Payments, and Optimization without expanding the four-hour scope.

The session distinguishes managed infrastructure from a production-ready system. Runtime supplies managed execution and session isolation, while the application still owns session-to-user mapping, least-privilege authorization, memory governance, tool safety, behavioral evaluation, and operational response.

## Main Topics Covered

- AgentCore architecture and current service taxonomy
- Runtime hosting, session isolation, and deployment boundaries
- AgentCore Gateway and governed tool access
- Caller, workload, and downstream identities
- IAM roles and least-privilege authorization
- Short-term and long-term memory governance
- OpenTelemetry-compatible traces, CloudWatch metrics, and audit evidence
- OWASP agentic risks, AWS Well-Architected guidance, and NIST AI RMF
- Enterprise deployment boundaries, cost controls, and operational ownership

## Learning Outcomes

By the end of the session, participants will be able to:

- Explain the roles of Runtime, Gateway, Identity, Memory, and Observability in an AgentCore request flow.
- Distinguish AgentCore Harness orchestration from Runtime hosting.
- Explain why Runtime session isolation does not replace user-to-session authorization or tenant partitioning.
- Distinguish AgentCore Gateway from Amazon API Gateway and identify where each may appear in an enterprise design.
- Identify the human caller, Runtime workload, and downstream service credentials in an agent transaction.
- Compare broad development permissions with a supplied least-privilege IAM policy.
- Deploy or update a pre-configured Python agent on AgentCore Runtime.
- Invoke a read-only tool through a pre-created Gateway and verify short-term memory continuity.
- Inspect an end-to-end trace for latency, token use, tool activity, memory activity, and errors.
- Relate selected production controls to the AWS Well-Architected Agentic AI Lens, OWASP Top 10 for Agentic Applications 2026, and NIST AI RMF.

## Project Context and Tools

Participants use an AWS sandbox assigned to an individual or team. Each sandbox has Amazon Bedrock model access, regional service availability, quotas, networking, and CloudWatch permissions verified before class. Participant or team prefixes prevent resource-name collisions.

The lab uses Python, the AWS CLI, and a tested AgentCore CLI or SDK configuration with pinned dependencies. The course team pre-creates the AgentCore Gateway, a deterministic read-only retail order tool, an AgentCore Memory resource, log groups, identity or authorizer configuration, and an execution-role shell with its trust policy. Students use synthetic Salesforce case context, work with a supplied restricted IAM policy, and deploy or update only the Runtime endpoint.

The instructor keeps a known-good endpoint and recorded trace evidence available. These fallbacks preserve the learning objectives if deployment or telemetry propagation is delayed.

## Pre-Class Environment Requirements

The course team must complete these checks before each cohort begins:

- Confirm that every sandbox can invoke the selected Bedrock model in the course region.
- Confirm that the AgentCore Gateway target returns the expected synthetic response.
- Confirm that Runtime deployment, Memory access, and CloudWatch trace viewing work with the student role.
- Confirm that each participant or team has a unique resource prefix.
- Confirm that `deploy_agent.py`, `check_gateway.py`, and `verify_memory.py` succeed from a clean environment.
- Confirm that the fallback endpoint, trace JSON, and screenshots match the current lab version.
- Reset cohort-specific Runtime, actor, Memory session, and evidence identifiers between AM and PM delivery.

## Day 1: Core Agent Infrastructure

### 1. Welcome and Architecture Overview

The instructor reviews the learning outcomes, validates environment access, and traces one request through the five course focus capabilities. Students see the difference between the human caller, Runtime workload, and downstream service identity. The instructor distinguishes Harness orchestration from Runtime hosting and briefly identifies other services in the current AgentCore catalog.

The block closes with the shared-responsibility boundary. AgentCore manages parts of the execution platform, while the application team remains responsible for authorization, tenant partitioning, tool safety, memory governance, evaluation, and incident response.

### 2. Core Execution: Runtime and Gateway

The instructor explains how Runtime hosts agent or tool code, isolates sessions, and supports synchronous and asynchronous work. The discussion makes clear that the application backend must maintain the authenticated user-to-session mapping.

A demonstration follows the deployment and invocation path for a versioned Runtime endpoint. The instructor then shows how AgentCore Gateway exposes approved tools through MCP or HTTP targets. The block distinguishes this agent-facing role from the conventional client-edge functions commonly handled by Amazon API Gateway, AWS WAF, or a backend-for-frontend.

### Bio Break

Participants take a scheduled break. The instructor uses this time to resolve environment access issues before the security and lab blocks.

### Kahoot Quiz 1

The quiz checks the request flow, Harness and Runtime distinction, session boundary, Gateway purpose, and difference between AgentCore Gateway and Amazon API Gateway.

### 3. Securing the Agent: Identity and Least Privilege

The instructor separates inbound caller authentication, Runtime workload identity, and outbound delegated or service credentials. IAM SigV4 is used for the classroom service-to-service path. Verified JWT and OAuth flows are positioned as production patterns rather than built during class.

Students compare a broad development policy with a supplied restricted policy. The instructor connects least privilege and governed tool access to OWASP risks such as agent goal hijacking, tool misuse, identity and privilege abuse, and unexpected code execution. High-impact actions require deterministic authorization and approval outside the model prompt.

### 4. State and Visibility: Memory and Observability

The instructor explains short-term and long-term memory, then covers actor and tenant partitioning, retention, deletion, provenance, sensitive-data handling, and memory poisoning. Agent memory is treated as contextual state rather than an authoritative system of record.

The observability section follows a request across model interaction, tool execution, memory access, and response generation. Students learn why stage-level telemetry is more useful than a single request-duration metric. The instructor identifies useful signals such as latency, token use, tool errors, memory operations, output-validation results, and cost. Trace redaction, retention, and access control are included because prompts and tool arguments may contain sensitive data.

### Bio Break

Participants take a scheduled break. The instructor confirms that each participant or team can access the prepared role, project, and checkpoint commands before the lab begins.

### 5. Breakout Lab: Deploy and Inspect a Governed Agent

Participants use the pre-configured project and pre-created supporting resources. They complete the following tasks in order:

1. Identify the caller, Runtime endpoint, execution role, Gateway target, Memory resource, and telemetry destination on the supplied architecture diagram.
2. Compare the broad development policy with the supplied least-privilege policy, then attach the restricted policy to the prepared role.
3. Deploy or update the Python agent on the Runtime endpoint using the supplied script.
4. Invoke the deterministic read-only retail order tool through the pre-created Gateway and verify its structured response.
5. Use two different Runtime session IDs with the same Memory `actorId` and Memory `sessionId`, then verify Salesforce case continuity with `ListEvents`.
6. Inspect one end-to-end trace and record runtime latency, model or token data, tool activity, memory activity, and status or error evidence.

Checkpoint commands and expected outputs separate IAM, deployment, Gateway, Memory, and telemetry failures. The lab does not ask students to build OAuth, Cognito federation, a VPC, cross-account access, a custom MCP server, or an observability dashboard.

### Kahoot Quiz 2

The quiz checks identity boundaries, least privilege, memory partitioning, trace interpretation, and the difference between a classroom deployment and a production-ready system.

### 6. Enterprise Practices and Course Wrap-Up

The instructor maps the lab to a production architecture with a client edge, versioned Runtime endpoint, governed tool plane, partitioned state, and operations plane. The discussion covers policy enforcement, direct-Runtime bypass prevention, downstream authorization, idempotency, approval gates, timeouts, bounded retries, token and spend budgets, staged deployment, rollback, and incident ownership.

The AWS Well-Architected Agentic AI Lens frames reliability and stage-level telemetry. Selected OWASP Top 10 for Agentic Applications 2026 risks frame tool, identity, memory, and cascading-failure controls. NIST AI RMF supplies the Govern, Map, Measure, and Manage lifecycle. The instructor closes by reviewing lab evidence and answering questions.

## Session Breakdown Table

### Day 1 (4 hours / 240 minutes per cohort)

| AM Time | PM Time | Block | Duration |
| --- | --- | --- | ---: |
| 8:00-8:30 | 1:00-1:30 | 1. Welcome and Architecture Overview | 30 min |
| 8:30-9:00 | 1:30-2:00 | 2. Core Execution: Runtime and Gateway | 30 min |
| 9:00-9:15 | 2:00-2:15 | Bio Break | 15 min |
| 9:15-9:25 | 2:15-2:25 | Kahoot Quiz 1 | 10 min |
| 9:25-9:55 | 2:25-2:55 | 3. Securing the Agent: Identity and Least Privilege | 30 min |
| 9:55-10:25 | 2:55-3:25 | 4. State and Visibility: Memory and Observability | 30 min |
| 10:25-10:40 | 3:25-3:40 | Bio Break | 15 min |
| 10:40-11:25 | 3:40-4:25 | 5. Breakout Lab: Deploy and Inspect a Governed Agent | 45 min |
| 11:25-11:35 | 4:25-4:35 | Kahoot Quiz 2 | 10 min |
| 11:35-12:00 | 4:35-5:00 | 6. Enterprise Practices and Course Wrap-Up | 25 min |
| | | **Total per cohort** | **240 min** |

The afternoon session repeats the morning session without content changes. Combined instructor delivery time for both cohorts is 480 minutes.

## Lab Completion Criteria

A participant or team completes the lab when they can show:

- A successful deployment or update of the supplied Python agent on the assigned Runtime endpoint.
- The supplied restricted IAM policy attached to the prepared execution role.
- A successful read-only retail Gateway tool invocation with the expected structured response.
- Two different Runtime sessions that demonstrate Salesforce case continuity through the same Memory `actorId` and Memory `sessionId`, with stored events confirmed.
- One trace containing runtime, model or token, tool, memory, and status or error evidence.
- A short explanation of which controls remain outside the classroom deployment.

## Deliverable

Each participant or team leaves with a training deployment that demonstrates Runtime hosting, governed tool access, least-privilege IAM, memory continuity, and trace inspection. The deliverable is evidence of selected production controls, not a claim that the agent is ready for unrestricted production use.
