<div align="center">
  <a href="https://geometal.store">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
      <img alt="Khang Nguyen — Technical Lead to Solution Architect" src="./assets/banner-dark.svg" width="100%" />
    </picture>
  </a>
</div>

<p align="center">
  <a href="https://geometal.store">Portal</a> ·
  <a href="https://arch.geometal.store">Architecture Vault</a> ·
  <a href="https://sa.geometal.store">SA Hub</a> ·
  <a href="https://tools.geometal.store">Developer Tools</a> ·
  <a href="https://insight.geometal.store/insight/">InsightManager</a> ·
  <a href="mailto:info@geometal.store">info@geometal.store</a>
</p>

### System Design and Python practice in Vietnamese

Two customers want the last item. Four API servers accept orders. Which database operation lets one customer reserve it, and what happens if the payment arrives after the hold expires?

[Try the three-question flash sale interview](https://geometal.store/system-design/flash-sale) · [Browse all eight scenarios](https://geometal.store/system-design)

For a coding exercise, [turn a CSV inventory into JSON in Python 3.12](https://geometal.store/courses/3/doc-csv-xuat-json). Try a quoted product name with a comma, then [check for duplicate IDs and blank cells in the CSV converter](https://tools.geometal.store/csv-json). [Start a 25-minute focus session](https://insight.geometal.store/insight/pomodoro.html).

### Core Architecture Focus

- **Event-Driven OpenAPI:** Idempotent partner gateways, Apache Kafka transactional outbox, and HMAC webhooks (`Java 17`, `PostgreSQL`).
- **Real-Time Streaming & ML:** Stateful sliding-window rules (`Apache Flink`, `PySpark`) paired with low-latency tree scoring (`XGBoost`).
- **Enterprise GenAI, A2A & MCP:** Multi-agent A2A v1.0 orchestration, MCP 2025-03-26 tool runtimes, full-duplex Voice AI, and ACL-scoped Hybrid RAG (`AWS Bedrock`, `Milvus`, `LangChain`, `Cohere`).
- **Cloud-Native Zero-Trust:** Hardened workloads on `AWS EKS` with `Calico` default-deny network policies, `Jenkins`, and `Grafana`.

### Featured Architecture Blueprints

| Domain | Repository | Architectural Focus | CI |
| :--- | :--- | :--- | :---: |
| **Pure-Rust AI Fabric** | [`agentmesh-rs`](https://github.com/nhkhangit/agentmesh-rs) | 50 Features, A2A v1.0, MCP 2025-03-26, Voice AI, SDK & Embedded UI | [![CI](https://img.shields.io/github/actions/workflow/status/nhkhangit/agentmesh-rs/ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/nhkhangit/agentmesh-rs/actions/workflows/ci.yml) |
| **Enterprise AI Fabric** | [`agentmesh-enterprise`](https://github.com/nhkhangit/agentmesh-enterprise) | Unified A2A v1.0, MCP 2025-03-26, Voice AI & Pluggable Adapters | [![CI](https://img.shields.io/github/actions/workflow/status/nhkhangit/agentmesh-enterprise/ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/nhkhangit/agentmesh-enterprise/actions/workflows/ci.yml) |
| **Event-Driven OpenAPI** | [`event-driven-openapi-blueprint`](https://github.com/nhkhangit/event-driven-openapi-blueprint) | Idempotency-Key SHA-256 Store, Kafka Outbox & Webhooks | [![CI](https://img.shields.io/github/actions/workflow/status/nhkhangit/event-driven-openapi-blueprint/java-ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/nhkhangit/event-driven-openapi-blueprint/actions/workflows/java-ci.yml) |
| **Streaming & ML** | [`realtime-streaming-ml-blueprint`](https://github.com/nhkhangit/realtime-streaming-ml-blueprint) | Keyed Sliding-Window Rules (`Flink`) & Online ML Scoring | [![CI](https://img.shields.io/github/actions/workflow/status/nhkhangit/realtime-streaming-ml-blueprint/streaming-ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/actions/workflows/streaming-ci.yml) |
| **Enterprise GenAI** | [`enterprise-rag-bedrock-milvus-kit`](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit) | Milvus Scalar ACLs, Hybrid RRF, Rerank & Bedrock Routing | [![CI](https://img.shields.io/github/actions/workflow/status/nhkhangit/enterprise-rag-bedrock-milvus-kit/rag-ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/actions/workflows/rag-ci.yml) |
| **Cloud & Zero-Trust** | [`aws-eks-calico-security-blueprint`](https://github.com/nhkhangit/aws-eks-calico-security-blueprint) | AWS EKS + Calico Default-Deny, Non-Root Pods & Grafana | [![CI](https://img.shields.io/github/actions/workflow/status/nhkhangit/aws-eks-calico-security-blueprint/eks-policy-ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/actions/workflows/eks-policy-ci.yml) |

> **More Blueprints:** [`geometal-adr-vault`](https://github.com/nhkhangit/geometal-adr-vault) · [`python-mcp-architect-kit`](https://github.com/nhkhangit/python-mcp-architect-kit) · [`rust-modular-ddd`](https://github.com/nhkhangit/rust-modular-ddd-blueprint) · [`wasm-workbench`](https://github.com/nhkhangit/wasm-dev-workbench) · [`jwt-sso-gateway`](https://github.com/nhkhangit/unified-jwt-sso-gateway) · [`sub1gb-vps-infra`](https://github.com/nhkhangit/sub1gb-vps-infra-kit)

### Live Ecosystem & Latest ADRs

<!-- ECOSYSTEM_STATUS:START -->
| Subdomain | Bounded Context & Use Case | Core Engine | Status |
| :--- | :--- | :--- | :---: |
| [`geometal.store`](https://geometal.store) | Daily System Design interviews · 3D topology · Unified SSO | `Rust Axum + React 3D` | 🟢 Live |
| [`sa.geometal.store`](https://sa.geometal.store) | Solution Architect roadmap · Lessons and labs | `Rust mod-knowledge + RAG` | 🟢 Live |
| [`arch.geometal.store`](https://arch.geometal.store) | Visual System Architecture Gallery · Mermaid & ADRs | `Rust mod-architecture` | 🟢 Live |
| [`tools.geometal.store`](https://tools.geometal.store) | CSV and JSON conversion · Mermaid editor · Developer tools | `Web Workers + Rust WASM` | 🟢 Live |
| [`insight.geometal.store`](https://insight.geometal.store/insight/) | Living Product Case Study · Enterprise Ops + 28 MCP Tools | `Python FastAPI + MCP` | 🟢 Live |
<!-- ECOSYSTEM_STATUS:END -->

<!-- ADR_FEED:START -->
- [`ADR-0004`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0004-local-first-rust-wasm-privacy-boundary.md) — Local-First Rust WebAssembly Privacy Boundary
- [`ADR-0005`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0005-hybrid-rag-and-ai-consent-governance.md) — Hybrid RAG Streaming & Explicit AI Consent Governance
- [`ADR-0006`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) — Idempotent Event-Driven OpenAPI & Transactional Outbox
- [`ADR-0007`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) — Dual-Path Streaming & Low-Latency Online ML Serving
- [`ADR-0008`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0008-enterprise-hybrid-rag-with-acl-and-reranking.md) — Enterprise Hybrid RAG with Scalar ACLs & Reranking
<!-- ADR_FEED:END -->

### Core Stack

- **Backend & Messaging:** `Java 17` · `Python` · `Apache Kafka` · `PostgreSQL` · `Oracle`
- **Streaming, Data & AI:** `Apache Flink` · `PySpark` · `XGBoost` · `AWS Bedrock` · `Milvus` · `LangChain` · `Cohere` · `A2A v1.0` · `MCP`
- **Cloud, Security & Systems:** `AWS EKS` · `Calico Zero-Trust` · `Docker` · `Jenkins` · `Grafana` · `Rust / WASM` · `Go`

<p align="center">
  <a href="https://github.com/nhkhangit/nhkhangit/actions/workflows/ecosystem-health.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/nhkhangit/nhkhangit/ecosystem-health.yml?branch=main&label=Ecosystem%20Sync&style=flat-square" alt="Ecosystem Sync" />
  </a>
</p>
