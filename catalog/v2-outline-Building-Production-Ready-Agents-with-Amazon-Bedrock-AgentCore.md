# Building Production-Ready Agents with Amazon Bedrock AgentCore

**Duration:** 2 days, 8 hours per day, including breaks and lunch

**Audience:** Software Developers, ML Engineers, Platform Engineers

**Skill level:** Intermediate

**Delivery:** Sequential, instructor-led, single cohort

**Prerequisites:**

- Experience with Python and AI agents
- Experience with an agent framework such as LangGraph or LangChain
- Familiarity with AWS fundamentals, including IAM, Lambda, and APIs
- Familiarity with REST APIs and OAuth 2.0

## Course Overview

This course moves from the AgentCore service architecture to the engineering decisions involved in operating agents in production. Learners examine Runtime, Gateway, Identity, Memory, Observability, and Evaluations, then apply those capabilities to a pre-provisioned AWS sandbox. The labs use per-team credentials and resources in `us-east-1`; students deploy and invoke an agent but do not provision the supporting infrastructure.

The examples focus on adopting a managed agent platform and the controls that remain the application team's responsibility when managed services are introduced.

## Environment and Lab Notes

- The course examples use Python 3.12 with a minimum supported version of Python 3.10 and `boto3 >=1.43.14`.
- The lab environment is pre-provisioned in `us-east-1` with a per-team IAM user and execution role, S3 bucket, AgentCore Gateway, short-term AgentCore Memory, and CloudWatch log group.
- The provided Gateway target returns deterministic synthetic data. No production or regulated dataset is included in the lab.
- Pre-delivery readiness: confirm whether CloudWatch Transaction Search is enabled in the sandbox for live console trace viewing; Lab 6.1 provides a self-contained trace artifact so the exercise does not depend on learner console access.

## Learning Outcomes

By the end of the course, participants will be able to:

- Explain the role of Amazon Bedrock AgentCore in the AWS AI agent ecosystem.
- Build and run AI agents using AgentCore Runtime and Gateway.
- Secure agent execution using AgentCore Identity and AWS IAM.
- Implement stateful agent behavior using AgentCore Memory.
- Operate, troubleshoot, and evaluate agents using AgentCore Observability.

## Day 1: AgentCore Architecture, Runtime, Gateway, and Identity

### 1. Introduction to Amazon Bedrock AgentCore

- Define what Amazon Bedrock AgentCore is and explain its relationship to Amazon Bedrock.
- Outline the high-level architecture and trace a request from an agent caller through managed execution and tool access.
- Introduce the course capabilities: Runtime, Gateway, Identity, Memory, Observability, and Evaluation.
- Connect platform adoption to the production controls application teams still own.
- **Engagement:** Predict-and-commit check before the demonstration, asking learners to classify which controls in a sample request belong to AgentCore versus the application team, then verify during the walkthrough.
- **Instructor demonstration focus:** Orient learners to an end-to-end AgentCore request flow before the first mapping lab.

### Lab 1.1: Map an AgentCore Request

**Task:** Place each AgentCore capability and application-owned responsibility in a request-flow diagram.

**Starting point:** A blank architecture canvas and cards for caller, agent, Runtime, Gateway, Identity, Memory, and Observability.

**Activity:**

- Draw the request path from the caller to the agent and its tool.
- Mark where identity and authorization decisions occur.
- Label which state belongs in session context and which requires persistent memory.
- Identify the signals that should be available to troubleshoot the request.

**Outcome:** An annotated request-flow map that separates managed services from application responsibilities.

### 2. AgentCore Runtime

- Explain serverless Runtime execution, session management, and session isolation, and distinguish Runtime session identifiers from application user and tenant authorization.
- Compare supported communication protocols and the synchronous and asynchronous deployment paths.
- Walk through packaging, deployment, invocation, and version promotion.
- Describe the current V2 platform default for new Runtime deployments in `us-east-1` and distinguish platform versions from Runtime configuration versions.
- **Engagement:** Vote, defend, and revote on whether a Runtime `sessionId` alone isolates tenant data across requests, surfacing the boundary between session state and application authorization.

### Lab 2.1: Deploy and Invoke a Runtime Agent

**Task:** Deploy or update the supplied Python agent in the assigned team sandbox and verify that the Runtime reaches `READY`.

**Starting point:** A prepared agent package, team-specific S3 bucket, execution-role ARN, and Runtime deployment instructions.

**Activity:**

- Confirm the AWS identity and region for the assigned team.
- Review the Runtime artifact and its deployment configuration.
- Deploy or update the agent using the prepared workflow.
- Invoke the Runtime with a non-sensitive test request and record the response and Runtime version.

**Outcome:** A successful Runtime invocation and a record of the deployed Runtime version and endpoint.

### 3. AgentCore Gateway

- Compare the course's API-based and event-based access patterns.
- Explain how Gateway standardizes access across MCP tool aggregation, HTTP passthrough to services or other agents, and inference routing.
- Trace the request and response flow between an agent, Gateway, and a target.
- Discuss rate limiting, throttling, versioning, and deployment strategies.
- Connect the lab's pre-provisioned read-only tool target to how application teams consume approved Gateway endpoints in production.
- **Engagement:** Chat waterfall where learners name one failure or versioning risk of direct agent-to-API calls and match it to the Gateway control that mitigates it.

### Lab 3.1: Call a Read-Only Gateway Tool

**Task:** Invoke the assigned deterministic tool target and validate its structured response.

**Starting point:** Team credentials and the instructor-provided Gateway endpoint, tool name, and expected synthetic response.

**Activity:**

- Confirm the request uses the assigned team's AWS identity.
- Send a tool request using the protocol and helper supplied for the lab.
- Check the response structure and expected fixture fields.
- Identify where throttling, a target error, or an incompatible tool version would appear.

**Outcome:** A successful read-only tool call with the expected synthetic response and a short explanation of the request path.

### 4. AgentCore Identity

- Introduce the agent identity directory and credential management.
- Distinguish authentication from authorization.
- Separate the human caller, Runtime execution role, and downstream service identity.
- Review IAM roles and policies for agents, including least-privilege delegation.
- Position OAuth 2.0 and external identity-provider integration alongside the lab's AWS identity path.
- **Engagement:** Flawed policy review where pairs spot an over-broad permission and a caller-versus-workload identity mix-up in a short IAM snippet before inspecting the sandbox role.

### Lab 4.1: Inspect Agent and Workload Permissions

**Task:** Identify the identities and permission boundaries used by the team sandbox without changing its prepared roles.

**Starting point:** Team credentials, the prepared Runtime execution role, and its attached policy.

**Activity:**

- Confirm the learner IAM user's identity and the Runtime execution role.
- Read the supplied role policy and identify the model, Gateway, Memory, and telemetry permissions.
- Compare authentication and authorization in the request flow.
- Mark any permission that should be narrowed or reviewed before production use.

**Outcome:** A permission map that distinguishes the learner identity from the agent workload identity and identifies the policy boundary.

### Day 1 Session Breakdown

| Topic | Duration |
|---|---:|
| Welcome & Course Intro | 15 mins |
| 1. Introduction to Amazon Bedrock AgentCore: lecture | 25 mins |
| 1. Introduction to Amazon Bedrock AgentCore: demonstration | 10 mins |
| Lab 1.1: Map an AgentCore Request | 50 mins |
| Morning Break | 20 mins |
| 2. AgentCore Runtime: lecture | 30 mins |
| Lab 2.1: Deploy and Invoke a Runtime Agent | 60 mins |
| Knowledge Check 1 | 10 mins |
| Lunch | 60 mins |
| 3. AgentCore Gateway: lecture | 30 mins |
| Lab 3.1: Call a Read-Only Gateway Tool | 40 mins |
| 4. AgentCore Identity: lecture | 30 mins |
| Afternoon Break | 20 mins |
| Lab 4.1: Inspect Agent and Workload Permissions | 50 mins |
| Lab Debrief | 10 mins |
| Knowledge Check 2 | 10 mins |
| Q & A | 10 mins |
| **Total** | **8 hours** |

## Day 2: Memory, Observability, Evaluation, and Production Readiness

### 5. AgentCore Memory

- Compare the types of AgentCore Memory and distinguish session-scoped context from persistent memory.
- Explain built-in strategies and the conditions required for long-term memory extraction.
- Discuss memory scoping, retention, and lifecycle.
- Treat AgentCore Memory as contextual state rather than an authoritative system of record.
- **Engagement:** Predict-and-commit check before the demonstration, asking learners to predict what context carries into a new Runtime session with short-term Memory alone versus a configured long-term strategy.
- **Instructor demonstration focus:** Contrast a short-term interaction event with a strategy-backed long-term memory example using synthetic content.

### Lab 5.1: Verify Short-Term Memory Continuity

**Task:** Confirm that the prepared agent can retrieve session-scoped interaction history across separate Runtime sessions.

**Starting point:** The team's pre-created short-term Memory resource, a supplied test agent or known-good endpoint, and non-sensitive synthetic turns.

**Activity:**

- Record the assigned `actorId` and Memory `sessionId`.
- Send a first request that writes a synthetic interaction to Memory.
- Invoke the agent from a different Runtime session using the same Memory identifiers.
- Verify that the expected interaction is available and explain why the identifiers are not authorization controls.

**Outcome:** Evidence of short-term continuity across Runtime sessions and a clear distinction between Memory identifiers and authorization.

### 6. AgentCore Observability and Evaluation

- Describe observability challenges in agent systems and the roles of logs, metrics, and traces.
- Read an end-to-end agent trace and identify model decisions, tool calls, Memory activity, and errors.
- Compare on-demand, online, and batch evaluation modes, ground-truth assertions and expected responses, LLM-as-a-judge metrics, programmatic trajectory matching, and regression baselines.
- Relate performance monitoring and cost visibility to latency, token use, tool errors, and Memory operations.
- Debug failed or degraded agent behavior by locating the failing stage and selecting supporting evidence.
- **Engagement:** Predict-and-commit check before the demonstration, asking learners to predict which trace span and evaluation signal will expose an unexpected tool path.
- **Instructor demonstration focus:** Inspect an agent trace and show how an evaluation signal assesses a response or expected tool trajectory.

### Lab 6.1: Diagnose and Evaluate an Agent Trace

**Task:** Use a self-contained synthetic trace to locate a failure and define an evaluation check for the expected behavior.

**Starting point:** A prepared trace artifact containing model, tool, Memory, latency, and error details, plus a short expected interaction.

**Activity:**

- Reconstruct the request path from the trace and identify the failing or degraded stage.
- Record the evidence for latency, tool activity, Memory activity, and status.
- Select an LLM-as-a-judge metric for response quality and a trajectory check for tool use.
- Write one regression case that could detect a repeat of the failure.

**Outcome:** A concise diagnostic record and one evaluation case tied to a known expected response or tool trajectory.

### 7. Best Practices and Production Readiness

- Design scalable agent architectures that separate managed execution, tool access, identity, state, and operations.
- Apply cost controls to model usage, Runtime activity, tool calls, Memory, and observability.
- Analyze failure modes and resilience strategies, including timeouts, bounded retries, and recovery paths.
- Compare when to use AgentCore with when to retain or build a custom framework.
- Identify the production controls that remain application-owned, including authorization, data governance, evaluation, and incident response.
- **Engagement:** Structured tradeoff discussion where pairs commit to AgentCore or a custom agent framework for a constrained workload and defend the deciding factor.

### Lab 7.1: Review a Production-Readiness Scenario

**Task:** Assess a self-contained agent architecture and recommend controls for scale, failure handling, cost, and framework choice.

**Starting point:** A fictional architecture scenario, a set of operational constraints, and a production-readiness checklist.

**Activity:**

- Mark the Runtime, Gateway, Identity, Memory, and Observability boundaries.
- Identify one scaling risk, one failure mode, and one cost-control opportunity.
- Recommend a recovery path for a failed model or tool call.
- Decide whether the scenario fits AgentCore or a custom framework and state the trade-off.
- Note which compliance or data-governance questions require confirmation before production rollout.

**Outcome:** A short architecture review with prioritized production controls and open governance questions.

### Day 2 Session Breakdown

| Topic | Duration |
|---|---:|
| Recap and Questions on Day 1 | 20 mins |
| 5. AgentCore Memory: lecture | 35 mins |
| 5. AgentCore Memory: demonstration | 15 mins |
| Lab 5.1: Verify Short-Term Memory Continuity | 50 mins |
| Morning Break | 20 mins |
| 6. AgentCore Observability and Evaluation: lecture | 35 mins |
| Knowledge Check 3 | 10 mins |
| Lunch | 60 mins |
| 6. AgentCore Observability and Evaluation: demonstration | 15 mins |
| Lab 6.1: Diagnose and Evaluate an Agent Trace | 60 mins |
| 7. Best Practices and Production Readiness: lecture | 35 mins |
| Afternoon Break | 20 mins |
| Lab 7.1: Review a Production-Readiness Scenario | 75 mins |
| Lab Debrief | 10 mins |
| Knowledge Check 4 | 10 mins |
| Wrap up and Q & A | 10 mins |
| **Total** | **8 hours** |
