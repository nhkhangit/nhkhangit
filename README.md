# Khang Nguyen

**Systems Integration** · **Big Data** · **Applied AI**

I’m a **Solution Architect** with **5 years of experience in IT**. I built [Geometal](https://geometal.store/) to turn lessons from my work into hands-on labs. You can follow the diagrams, run the code, and test how a design handles failures.

[Tiếng Việt](https://github.com/nhkhangit/nhkhangit/blob/main/GEOMETAL.vi.md) · [Architecture decisions](https://github.com/nhkhangit/geometal-adr-vault) · [Rust examples](https://github.com/nhkhangit/geometal-tools-rs) · [info@geometal.store](mailto:info@geometal.store)

## Technical Expertise

| Area | Skills and public examples |
| --- | --- |
| **Solution Architecture** | [System Design](https://geometal.store/system-design) · Distributed Systems · [Microservices](https://github.com/nhkhangit/rust-modular-ddd-blueprint/blob/main/bench/README.md#keep-one-writer-through-the-read-split) · [Domain-Driven Design (DDD)](https://github.com/nhkhangit/rust-modular-ddd-blueprint) |
| **Enterprise Integration** | [Event-Driven Architecture](https://github.com/nhkhangit/event-driven-openapi-blueprint/blob/main/kafka/events-schema.json) · REST APIs · [OpenAPI](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/adapters/openapi.rs) · Webhooks · [Transactional Outbox](https://github.com/nhkhangit/event-driven-openapi-blueprint/blob/main/src/main/java/com/geometal/openapi/events/OutboxPublisher.java) |
| **Big Data** | [Stream Processing](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) with Apache Kafka and Apache Flink · [Batch Data Pipelines](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/batch/pom.xml#L11-L26) with Apache Spark and Apache Iceberg |
| **Applied AI** | Generative AI · [Retrieval-Augmented Generation (RAG)](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py) · Milvus vector database · [AI Agents](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/a2a/tracer.rs) · [Model Context Protocol (MCP)](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/mcp/protocol.rs) |
| **Cloud & Infrastructure** | [AWS EKS and Kubernetes](https://github.com/nhkhangit/aws-eks-calico-security-blueprint) · [Docker](https://github.com/nhkhangit/agentmesh-rs/blob/main/docker-compose.yml) · [CI/CD with GitHub Actions](https://github.com/nhkhangit/agentmesh-rs/blob/main/.github/workflows/release.yml) · Prometheus · Grafana |

## Architecture in practice

### Isolating a slow API

In AgentMesh, my [Rust OpenAPI adapter](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/adapters/openapi.rs) checks the destination against an allowlist and sets a five-second timeout. A [circuit breaker](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/governance/resilience.rs) tracks failures by host. If one service repeatedly times out, the adapter pauses calls to that host and continues to call the others.

### Recovering a data stream

In my [Kafka and Flink lab](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/replay.py#L57-L74), I stop a worker after a checkpoint, restart it and compare the restored counters with the values saved at that checkpoint. I then use Spark to recompute the results from the original events and check for missing or duplicate output.

### Controlling what an AI assistant can read and run

My [RAG retriever](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py#L31-L57) filters documents by department before ranking search results. In AgentMesh, each tool call goes through a separate [MCP permission check](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/mcp/policy.rs). If a tool requires human approval, AgentMesh returns `pending_approval` and queues the call for review. [Approval flow](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-app/src/http.rs#L353-L414)

## Geometal Incident Lab (Planned)

**A gateway returns HTTP 504. Was the network slow, or was the API waiting for a PostgreSQL lock?**

I plan to simulate both failures. Learners will use a trace ID to follow a request across services and compare the gateway’s connection time with PostgreSQL lock waits. They’ll rerun the scenario to verify their fix.

Kafka will carry OpenTelemetry logs and traces, Flink will flag latency spikes, and Spark will reconstruct the incident timeline from stored events. An AI assistant will cite specific log entries and trace spans when suggesting what to check next.

## Explore Geometal

- **Practice system design** with a case study and an editable diagram. [Exercises](https://geometal.store/system-design) · [SA Hub](https://sa.geometal.store/roadmap) · [Architecture Studio](https://arch.geometal.store/)
- **Debug an API request** by replaying it and checking how a PostgreSQL lock affects the connection pool. [RequestLab](https://requestlab.geometal.store/) · [PG Doctor](https://pg.geometal.store/) · [Rust simulation](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs)
- **Inspect an AI tool call** by checking the caller’s role, the requested tool and the result. [MCP Shield](https://mcp.geometal.store/) · [AgentMesh call log](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/mcp/inspector.rs)

<details>
<summary>More examples and projects</summary>

- **Plan for a zone outage** across three availability zones. The EKS examples cover network access and monitoring. [Capacity model](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs) · [Network policy](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/calico/02-allow-api-to-kafka-postgres.yaml) · [Alerts](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/observability/prometheus-alerts.yaml)
- **Split reads from writes** by moving a fraction of API traffic to a new reader, then stopping it to test fallback. [Rust cutover experiment](https://github.com/nhkhangit/rust-modular-ddd-blueprint/blob/main/bench/README.md#keep-one-writer-through-the-read-split)
- **Test document permissions** by checking which files a search can return for an engineer. [Access tests](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/tests/test_enterprise_rag.py#L43-L57)
- **Manage work** by connecting time spent to goals, tasks and approvals. [InsightManager](https://insight.geometal.store/insight/)
- **Play together** in browser-based board games, puzzles and shared worlds. [Geometal Games](https://games.geometal.store/)

</details>

<details>
<summary>Service checks and recent architecture decisions</summary>

The [daily check](https://github.com/nhkhangit/nhkhangit/actions/workflows/ecosystem-health.yml) records HTTP reachability of the public pages.

<!-- ECOSYSTEM_STATUS:START -->
| Service | HTTP |
| --- | --- |
| [Geometal Portal](https://geometal.store/) | 🟢 Live |
| [SA Hub](https://sa.geometal.store/) | 🟢 Live |
| [Architecture Studio](https://arch.geometal.store/) | 🟢 Live |
| [Geometal Tools](https://tools.geometal.store/) | 🟢 Live |
| [RequestLab](https://requestlab.geometal.store/) | 🟢 Live |
| [PG Doctor](https://pg.geometal.store/) | 🟢 Live |
| [Webhook Chaos](https://webhook.geometal.store/) | 🟢 Live |
| [MCP Shield](https://mcp.geometal.store/) | 🟢 Live |
| [InsightManager](https://insight.geometal.store/insight/) | 🟢 Live |
| [AgentMesh](https://agentmesh.geometal.store/) | 🟢 Live |
| [Geometal Games](https://games.geometal.store/) | 🟡 Checking |
<!-- ECOSYSTEM_STATUS:END -->

**Recent architecture decisions**

<!-- ADR_FEED:START -->
- [`ADR-0004`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0004-local-first-rust-wasm-privacy-boundary.md) — Local-First Rust WebAssembly Privacy Boundary
- [`ADR-0005`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0005-hybrid-rag-and-ai-consent-governance.md) — Hybrid RAG Streaming & Explicit AI Consent Governance
- [`ADR-0006`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) — Idempotent Event-Driven OpenAPI & Transactional Outbox
- [`ADR-0007`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) — Dual-Path Streaming & Low-Latency Online ML Serving
- [`ADR-0008`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0008-enterprise-hybrid-rag-with-acl-and-reranking.md) — Enterprise Hybrid RAG with Scalar ACLs & Reranking
<!-- ADR_FEED:END -->

</details>
