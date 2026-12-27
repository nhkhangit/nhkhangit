# Khang Nguyen

**Systems Integration** · **Big Data** · **Applied AI**

I’m a **Solution Architect** with **5 years of experience in IT**. I built [Geometal](https://geometal.store/) to turn lessons from my work into hands-on labs. You can follow the diagrams, run the code, and test how a design handles failures.

[Tiếng Việt](https://github.com/nhkhangit/nhkhangit/blob/main/GEOMETAL.vi.md) · [Architecture decisions](https://github.com/nhkhangit/geometal-adr-vault) · [Rust examples](https://github.com/nhkhangit/geometal-tools-rs) · [info@geometal.store](mailto:info@geometal.store)

## Technical Expertise

| Area | Skills and public examples |
| --- | --- |
| **Solution Architecture** | [System Design](https://geometal.store/system-design) · Distributed Systems · [Microservices](https://arch.geometal.store/blueprints/saga-pattern-orchestration-vs-choreography-microservices) · [Domain-Driven Design (DDD)](https://github.com/nhkhangit/rust-modular-ddd-blueprint) |
| **Enterprise Integration** | [Event-Driven Architecture](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) · REST APIs · [OpenAPI](https://github.com/nhkhangit/event-driven-openapi-blueprint/blob/main/openapi/partner-payments-v1.yaml) · Webhooks · Transactional Outbox |
| **Big Data** | [Stream Processing](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/stream/src/main/java/store/geometal/Rewards.java) with Apache Kafka and Apache Flink · [Batch Data Pipelines](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/batch/src/main/java/store/geometal/Reconcile.java) with Apache Spark and Apache Iceberg |
| **Applied AI** | Generative AI · [Retrieval-Augmented Generation (RAG)](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit) · Milvus vector database · [AI Agents](https://github.com/nhkhangit/agentmesh-enterprise) · [Model Context Protocol (MCP)](https://github.com/nhkhangit/agentmesh-rs) |
| **Cloud & Infrastructure** | [AWS EKS and Kubernetes](https://github.com/nhkhangit/aws-eks-calico-security-blueprint) · [Docker](https://github.com/nhkhangit/agentmesh-rs/blob/main/docker-compose.yml) · [CI/CD with GitHub Actions](https://github.com/nhkhangit/agentmesh-rs/blob/main/.github/workflows/release.yml) · Prometheus · Grafana |

## Architecture in practice

### Safe retries for partner APIs

When a partner retries a request after a timeout, my [sample API](https://github.com/nhkhangit/event-driven-openapi-blueprint) returns the original response if the idempotency key and payload match. If the payload changes under the same key, the API returns `409 Conflict`. A [transactional outbox](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) lets me commit the business change and the event together, then publish the event to Kafka.

### Stream recovery after a crash

In my [Kafka and Flink lab](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/README.md), I stop a worker while it’s awarding loyalty points, then restore it from a checkpoint. I use Spark to recalculate the awards from the original data. In the [recorded run](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/evidence/million.json), every streaming decision matched the batch result.

### Permissions for AI assistants

My [retrieval example](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py) filters documents by department before ranking them, so an engineer’s search excludes restricted HR files. In [AgentMesh](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-app/src/http.rs#L380), I can let an assistant check stock and require human approval for refunds.

## Explore Geometal

- **Practice system design** with a case study and an editable diagram. [Exercises](https://geometal.store/system-design) · [SA Hub](https://sa.geometal.store/roadmap) · [Architecture Studio](https://arch.geometal.store/)
- **Test data and APIs** with browser tools and 21 Rust modules. [Tools](https://tools.geometal.store/) · [RequestLab](https://requestlab.geometal.store/) · [PG Doctor](https://pg.geometal.store/) · [Webhook Chaos](https://webhook.geometal.store/) · [MCP Shield](https://mcp.geometal.store/)
- **Build a retail assistant** that looks up products and answers questions using store policies. [AgentMesh](https://agentmesh.geometal.store/) · [Rust implementation](https://github.com/nhkhangit/agentmesh-rs) · [Enterprise adapters](https://github.com/nhkhangit/agentmesh-enterprise)

<details>
<summary>More examples and projects</summary>

- **Plan for a zone outage** across three availability zones. The EKS examples cover network access and monitoring. [Capacity model](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs) · [Network policy](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/calico/02-allow-api-to-kafka-postgres.yaml) · [Alerts](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/observability/prometheus-alerts.yaml)
- **Investigate late events** by comparing a streaming count with a batch replay. [Streaming ML blueprint](https://github.com/nhkhangit/realtime-streaming-ml-blueprint) · [Window reconciliation](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/window_replay.rs)
- **Test document permissions** by checking which files a search can return for an engineer. [Access tests](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/tests/test_enterprise_rag.py)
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
| [Geometal Games](https://games.geometal.store/) | 🟢 Live |
<!-- ECOSYSTEM_STATUS:END -->

**Recent architecture decisions**

<!-- ADR_FEED:START -->
- [`ADR-0004`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0004-local-first-rust-wasm-privacy-boundary.md) — Local-First Rust WebAssembly Privacy Boundary
- [`ADR-0005`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0005-hybrid-rag-and-ai-consent-governance.md) — Hybrid RAG Streaming & Explicit AI Consent Governance
- [`ADR-0006`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) — Idempotent Event Driven Apis With Outbox
- [`ADR-0007`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) — Dual Path Streaming And Low Latency Ml Serving
- [`ADR-0008`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0008-enterprise-hybrid-rag-with-acl-and-reranking.md) — Enterprise Hybrid RAG with Scalar ACLs & Reranking
<!-- ADR_FEED:END -->

</details>
