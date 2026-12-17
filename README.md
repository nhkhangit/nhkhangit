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
  <a href="https://geometal.store"><img src="https://img.shields.io/badge/Ecosystem-geometal.store-0284c7?style=flat-square&labelColor=24292f" alt="Ecosystem · geometal.store" /></a>
  <a href="https://arch.geometal.store"><img src="https://img.shields.io/badge/Architecture-ADRs%20%26%20Blueprints-d97706?style=flat-square&labelColor=24292f" alt="Architecture · ADRs & Blueprints" /></a>
  <a href="https://docs.geometal.store"><img src="https://img.shields.io/badge/Tech%20Docs-docs.geometal.store-0f766e?style=flat-square&labelColor=24292f" alt="Tech Docs · docs.geometal.store" /></a>
  <a href="https://tools.geometal.store"><img src="https://img.shields.io/badge/WASM%20Tools-14%20Local--First%20Apps-654FF0?style=flat-square&labelColor=24292f" alt="WASM Tools · 14 Local-First Apps" /></a>
  <a href="https://insight.geometal.store"><img src="https://img.shields.io/badge/InsightManager-28%20MCP%20Tools-7c3aed?style=flat-square&labelColor=24292f" alt="InsightManager · 28 MCP Tools" /></a>
  <a href="mailto:info@geometal.store"><img src="https://img.shields.io/badge/Contact-info%40geometal.store-475569?style=flat-square&labelColor=24292f" alt="Contact · info@geometal.store" /></a>
</p>

### Core Architecture Focus

- **High-Throughput OpenAPI & Event-Driven Systems:** Designing idempotent partner integration platforms, Kafka event contracts, transactional outbox pipelines, and automated SIT sandboxes (`Java`, `Python`, `PostgreSQL`).
- **Real-Time Streaming & Low-Latency ML Serving:** Architecting stateful sliding-window rule engines (`Apache Flink`, `PySpark`) paired with online tree-ensemble scoring (`XGBoost`) under tight latency budgets.
- **Enterprise GenAI, Hybrid RAG & Agentic AI:** Building ACL-scoped knowledge assistants (`AWS Bedrock`, `Milvus`, `LangChain`, `Cohere`), voice-driven workflows, and `MCP` tool runtimes with evaluation loops.
- **Cloud-Native Kubernetes & Zero-Trust Security:** Hardening production workloads on `AWS EKS` with `Calico` default-deny network policies, `Docker` / `Jenkins` CI/CD, and `Grafana` Golden Signals observability.

### Featured Architecture Blueprints

| Domain | Repository | Architectural Focus | CI Status |
| :--- | :--- | :--- | :---: |
| **Event-Driven OpenAPI** | [`event-driven-openapi-blueprint`](https://github.com/nhkhangit/event-driven-openapi-blueprint) | Idempotency-Key Deduplication, Kafka Outbox & HMAC Webhooks (`Java 17`) | [![Java CI](https://github.com/nhkhangit/event-driven-openapi-blueprint/actions/workflows/java-ci.yml/badge.svg)](https://github.com/nhkhangit/event-driven-openapi-blueprint/actions/workflows/java-ci.yml) |
| **Streaming & ML** | [`realtime-streaming-ml-blueprint`](https://github.com/nhkhangit/realtime-streaming-ml-blueprint) | Sliding-Window Rule Engine (`Flink`/`PySpark` pattern) & Online Tree Scoring | [![Streaming CI](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/actions/workflows/streaming-ci.yml/badge.svg)](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/actions/workflows/streaming-ci.yml) |
| **Enterprise GenAI** | [`enterprise-rag-bedrock-milvus-kit`](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit) | Milvus Scalar ACL Retrieval, Hybrid RRF, Reranking & Bedrock Multi-Model Routing | [![RAG CI](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/actions/workflows/rag-ci.yml/badge.svg)](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/actions/workflows/rag-ci.yml) |
| **Cloud & Zero-Trust** | [`aws-eks-calico-security-blueprint`](https://github.com/nhkhangit/aws-eks-calico-security-blueprint) | AWS EKS + Calico Default-Deny Policies, Non-Root Workloads & Grafana Signals | [![EKS Policy CI](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/actions/workflows/eks-policy-ci.yml/badge.svg)](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/actions/workflows/eks-policy-ci.yml) |
| **ADRs & Trade-Offs** | [`geometal-adr-vault`](https://github.com/nhkhangit/geometal-adr-vault) | Architecture Decision Records, Live Benchmarks & Post-Mortems | [![ADR CI](https://github.com/nhkhangit/geometal-adr-vault/actions/workflows/adr-ci.yml/badge.svg)](https://github.com/nhkhangit/geometal-adr-vault/actions/workflows/adr-ci.yml) |
| **Agentic AI & MCP** | [`python-mcp-architect-kit`](https://github.com/nhkhangit/python-mcp-architect-kit) | Modular DDD Starter for FastAPI & Model Context Protocol (`MCP`) Servers | [![Python CI](https://github.com/nhkhangit/python-mcp-architect-kit/actions/workflows/python-ci.yml/badge.svg)](https://github.com/nhkhangit/python-mcp-architect-kit/actions/workflows/python-ci.yml) |

> Additional Systems Blueprints: [`rust-modular-ddd-blueprint`](https://github.com/nhkhangit/rust-modular-ddd-blueprint) · [`wasm-dev-workbench`](https://github.com/nhkhangit/wasm-dev-workbench) · [`unified-jwt-sso-gateway`](https://github.com/nhkhangit/unified-jwt-sso-gateway) · [`sub1gb-vps-infra-kit`](https://github.com/nhkhangit/sub1gb-vps-infra-kit)

### Live Ecosystem & Latest ADRs

<!-- ECOSYSTEM_STATUS:START -->
| Subdomain | Bounded Context & Use Case | Core Engine | Status |
| :--- | :--- | :--- | :---: |
| [`geometal.store`](https://geometal.store) | Main Portal · 3D System Topology · Unified SSO | `Rust Axum + React 3D` | 🟢 Live |
| [`docs.geometal.store`](https://docs.geometal.store) | Technical Docs · Design Patterns · AI Tutor Bot | `Rust mod-knowledge + RAG` | 🟢 Live |
| [`arch.geometal.store`](https://arch.geometal.store) | Visual System Architecture Gallery · Mermaid & ADRs | `Rust mod-architecture` | 🟢 Live |
| [`tools.geometal.store`](https://tools.geometal.store) | 14 Local-First Dev & Architect Tools | `Rust WebAssembly` | 🟢 Live |
| [`insight.geometal.store`](https://insight.geometal.store) | Living Product Case Study · Enterprise Ops + 28 MCP Tools | `Python FastAPI + MCP` | 🟢 Live |
<!-- ECOSYSTEM_STATUS:END -->

<!-- ADR_FEED:START -->
- [`ADR-0004`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0004-local-first-rust-wasm-privacy-boundary.md) — Local-First Rust WebAssembly Privacy Boundary
- [`ADR-0005`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0005-hybrid-rag-and-ai-consent-governance.md) — Hybrid RAG Streaming & Explicit AI Consent Governance
- [`ADR-0006`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) — Idempotent Event-Driven OpenAPI & Transactional Outbox
- [`ADR-0007`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) — Dual-Path Streaming & Low-Latency Online ML Serving
- [`ADR-0008`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0008-enterprise-hybrid-rag-with-acl-and-reranking.md) — Enterprise Hybrid RAG with Scalar ACLs & Reranking
<!-- ADR_FEED:END -->

### Core Tech Stack

| Layer | Technologies & Patterns |
| :--- | :--- |
| **Backend & Messaging** | ![Java](https://img.shields.io/badge/Java%2017-b07219?style=flat-square&logo=openjdk&logoColor=ffffff) ![Python](https://img.shields.io/badge/Python-3572A5?style=flat-square&logo=python&logoColor=ffffff) ![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=ffffff) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=flat-square&logo=postgresql&logoColor=ffffff) ![Oracle](https://img.shields.io/badge/Oracle%20DB-F80000?style=flat-square&logo=oracle&logoColor=ffffff) |
| **Streaming, Data & AI** | ![Apache Flink](https://img.shields.io/badge/Apache%20Flink-E6526F?style=flat-square&logo=apacheflink&logoColor=ffffff) ![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=ffffff) ![XGBoost](https://img.shields.io/badge/XGBoost-189FDD?style=flat-square) ![AWS Bedrock](https://img.shields.io/badge/AWS%20Bedrock-232F3E?style=flat-square&logo=amazonaws&logoColor=ffffff) ![Milvus](https://img.shields.io/badge/Milvus-00A1EA?style=flat-square) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square) |
| **Cloud, Security & Systems** | ![AWS EKS](https://img.shields.io/badge/AWS%20EKS%20%2F%20Lambda-FF9900?style=flat-square&logo=amazonaws&logoColor=111827) ![Calico](https://img.shields.io/badge/Calico%20Zero--Trust-F9A000?style=flat-square) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=ffffff) ![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=ffffff) ![Rust](https://img.shields.io/badge/Rust%20%2B%20WASM-dea584?style=flat-square&logo=rust&logoColor=111827) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=0f172a) |

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/highlights-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/highlights-light.svg" />
    <img alt="Khang Nguyen Architecture and Systems Snapshot" src="./assets/highlights-dark.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="https://github.com/nhkhangit/nhkhangit/actions/workflows/ecosystem-health.yml">
    <img src="https://github.com/nhkhangit/nhkhangit/actions/workflows/ecosystem-health.yml/badge.svg" alt="Geometal Ecosystem Health Check" />
  </a>
</p>
