# Khang Nguyen

**Solution Architect · Big Data, Cloud & AI Integration**

I design event-driven systems and build Geometal. I turn questions about data freshness, cloud capacity and AI permissions into small experiments that engineers can run, break and adapt.

[Geometal](https://geometal.store/) · [Architecture decisions](https://github.com/nhkhangit/geometal-adr-vault) · [Rust library](https://github.com/nhkhangit/geometal-tools-rs) · [Tiếng Việt](https://github.com/nhkhangit/nhkhangit/blob/main/GEOMETAL.vi.md) · [info@geometal.store](mailto:info@geometal.store)

## What happens when a courier reports one delivery three times?

The first response gets lost. The courier retries, then sends a fresh event ID for the same order. Deduplicating by event ID alone lets the third message through.

I track the delivery by `(shop, event_id)` and the reward by `(shop, order)`. The Rust example awards **10 points once** and flags a later request for 15. Restart the in-memory ledger between requests to see where the design needs durable storage.

[Run the Rust example](https://github.com/nhkhangit/geometal-tools-rs#can-three-delivery-notifications-award-points-just-once) · [Read the transactional outbox decision](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) · [Edit the sequence diagram](https://tools.geometal.store/mermaid-sandbox#mau=webhook)

## Architecture work

| Area | Decision and trade-off | Evidence |
| --- | --- | --- |
| **Big Data** | Compute historical features in batches and score new events as they arrive. Closing a window early reduces waiting time. A batch replay shows which counts need correcting. | [Streaming ML blueprint](https://github.com/nhkhangit/realtime-streaming-ml-blueprint) · [Window reconciliation](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/window_replay.rs) |
| **Cloud** | In my three-zone model, 14 replicas must survive a zone outage. That costs 7 extra replicas. On EKS, I restrict ingress from API pods to data services and monitor p99 latency and 5xx rates. | [Capacity model](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs) · [Network policy](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/calico/02-allow-api-to-kafka-postgres.yaml) · [Alerts](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/observability/prometheus-alerts.yaml) |
| **AI integration** | I filter documents by department before ranking. When an MCP catalog adds a refund action, I review the new permission and route sensitive calls for human approval. | [Hybrid retrieval](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py) · [Access tests](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/tests/test_enterprise_rag.py) · [AgentMesh approval path](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-app/src/http.rs#L380) |

## Geometal

I built Geometal so engineers can follow one problem from a design exercise to a diagram, a failing test and a working implementation.

- **Learn system design** by working through a case, reading the reasoning and editing a blueprint. [Practice](https://geometal.store/system-design) · [SA Hub](https://sa.geometal.store/roadmap) · [Architecture Studio](https://arch.geometal.store/)
- **Test data and APIs** with browser tools and 21 Rust modules. [Tools](https://tools.geometal.store/) · [RequestLab](https://requestlab.geometal.store/) · [PG Doctor](https://pg.geometal.store/) · [Webhook Chaos](https://webhook.geometal.store/) · [MCP Shield](https://mcp.geometal.store/)
- **Manage work** by connecting time spent to goals, tasks and approvals. [InsightManager](https://insight.geometal.store/insight/)
- **Integrate AI into a shop** with catalog lookup, policy-aware replies and human review for refunds. [AgentMesh](https://agentmesh.geometal.store/) · [Rust implementation](https://github.com/nhkhangit/agentmesh-rs) · [Enterprise adapters](https://github.com/nhkhangit/agentmesh-enterprise)
- **Play together** in browser-based board games, puzzles and shared worlds. [Geometal Games](https://games.geometal.store/)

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
- [`ADR-0006`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) — Idempotent Event-Driven OpenAPI & Transactional Outbox
- [`ADR-0007`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) — Dual-Path Streaming & Low-Latency Online ML Serving
- [`ADR-0008`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0008-enterprise-hybrid-rag-with-acl-and-reranking.md) — Enterprise Hybrid RAG with Scalar ACLs & Reranking
<!-- ADR_FEED:END -->

</details>
