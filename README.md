<div align="center">
  <a href="https://geometal.store">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
      <img alt="Khang Nguyen — Solution Architect & Founder at Geometal" src="./assets/banner-dark.svg" width="100%" />
    </picture>
  </a>
</div>

<p align="center">
  <a href="https://geometal.store"><img src="https://img.shields.io/badge/Portal-geometal.store-0284c7?style=flat-square&labelColor=24292f" alt="Portal · geometal.store" /></a>
  <a href="https://docs.geometal.store"><img src="https://img.shields.io/badge/Docs-docs.geometal.store-0f766e?style=flat-square&labelColor=24292f" alt="Docs · docs.geometal.store" /></a>
  <a href="https://arch.geometal.store"><img src="https://img.shields.io/badge/Architecture-ADRs%20%26%20Blueprints-d97706?style=flat-square&labelColor=24292f" alt="Architecture · ADRs & Blueprints" /></a>
  <a href="https://tools.geometal.store"><img src="https://img.shields.io/badge/WASM%20Tools-14%20Local--First%20Apps-654FF0?style=flat-square&labelColor=24292f" alt="WASM Tools · 14 Local-First Apps" /></a>
  <a href="https://insight.geometal.store"><img src="https://img.shields.io/badge/InsightManager-28%20MCP%20Tools-7c3aed?style=flat-square&labelColor=24292f" alt="InsightManager · 28 MCP Tools" /></a>
  <a href="mailto:info@geometal.store"><img src="https://img.shields.io/badge/Contact-info%40geometal.store-475569?style=flat-square&labelColor=24292f" alt="Contact · info@geometal.store" /></a>
</p>

### About & Engineering Philosophy

- Founder & Solution Architect at **Geometal** — guided by one principle: *"Deliver Real Value"* through open engineering knowledge and local-first tools.
- Architecting **Polyglot Modular DDD** systems with clean Bounded Contexts (**Rust Axum** for core APIs & WASM + **Python FastAPI** for AI RAG & MCP).
- Obsessed with lean infrastructure: running multi-subdomain production stacks cleanly under `1 GB RAM` with Unified JWT SSO and zero-trust data clarity.
- Sharing Architecture Decision Records (ADRs), trade-off analyses, and zero-server WebAssembly developer utilities freely for the engineering community.

### Featured 6-Layer Solution Architect Stack

| Layer | Repository | Architectural Focus | CI Status |
| :---: | :--- | :--- | :---: |
| **L1 · Governance** | [`geometal-adr-vault`](https://github.com/nhkhangit/geometal-adr-vault) | Architecture Decision Records (ADRs) & Mermaid System Blueprints | [![ADR CI](https://github.com/nhkhangit/geometal-adr-vault/actions/workflows/adr-ci.yml/badge.svg)](https://github.com/nhkhangit/geometal-adr-vault/actions/workflows/adr-ci.yml) |
| **L2 · Backend DDD** | [`rust-modular-ddd-blueprint`](https://github.com/nhkhangit/rust-modular-ddd-blueprint) | Plug-and-Play Modular DDD in Rust (Axum + Cargo Feature Flags) | [![Rust CI](https://github.com/nhkhangit/rust-modular-ddd-blueprint/actions/workflows/rust-ci.yml/badge.svg)](https://github.com/nhkhangit/rust-modular-ddd-blueprint/actions/workflows/rust-ci.yml) |
| **L3 · Client WASM** | [`wasm-dev-workbench`](https://github.com/nhkhangit/wasm-dev-workbench) | Local-First Rust WebAssembly Utilities (JWT, SHA-256, JSON Diff) | [![WASM CI](https://github.com/nhkhangit/wasm-dev-workbench/actions/workflows/wasm-ci.yml/badge.svg)](https://github.com/nhkhangit/wasm-dev-workbench/actions/workflows/wasm-ci.yml) |
| **L4 · AI & MCP** | [`python-mcp-architect-kit`](https://github.com/nhkhangit/python-mcp-architect-kit) | Modular DDD Starter for FastAPI & Model Context Protocol (MCP) | [![Python CI](https://github.com/nhkhangit/python-mcp-architect-kit/actions/workflows/python-ci.yml/badge.svg)](https://github.com/nhkhangit/python-mcp-architect-kit/actions/workflows/python-ci.yml) |
| **L5 · Security & SSO** | [`unified-jwt-sso-gateway`](https://github.com/nhkhangit/unified-jwt-sso-gateway) | Zero-Dependency Go Cross-Subdomain JWT SSO & Rate Limiting Gateway | [![Go CI](https://github.com/nhkhangit/unified-jwt-sso-gateway/actions/workflows/go-ci.yml/badge.svg)](https://github.com/nhkhangit/unified-jwt-sso-gateway/actions/workflows/go-ci.yml) |
| **L6 · Infra & FinOps** | [`sub1gb-vps-infra-kit`](https://github.com/nhkhangit/sub1gb-vps-infra-kit) | Sub-1GB VPS Blueprint (Nginx, systemd, PostgreSQL Tuning & Budget Gate) | [![Infra CI](https://github.com/nhkhangit/sub1gb-vps-infra-kit/actions/workflows/infra-ci.yml/badge.svg)](https://github.com/nhkhangit/sub1gb-vps-infra-kit/actions/workflows/infra-ci.yml) |

### The Geometal Ecosystem

<!-- ECOSYSTEM_STATUS:START -->
| Subdomain | Bounded Context & Use Case | Core Engine | Status |
| :--- | :--- | :--- | :---: |
| [`geometal.store`](https://geometal.store) | Main Portal · 3D System Topology · Unified SSO · Architect Profile | `Rust Axum + React 3D` | 🟢 Live |
| [`docs.geometal.store`](https://docs.geometal.store) | Technical Docs · Design Patterns · Study Notes · AI Tutor Bot | `Rust mod-knowledge + RAG` | 🟢 Live |
| [`arch.geometal.store`](https://arch.geometal.store) | Visual System Architecture Gallery · Mermaid Zoom · ADRs & Trade-offs | `Rust mod-architecture` | 🟢 Live |
| [`tools.geometal.store`](https://tools.geometal.store) | 14 Local-First Dev & Architect Tools (Crypto, JWT, Diff, Estimator) | `Rust WebAssembly` | 🟢 Live |
| [`insight.geometal.store`](https://insight.geometal.store) | Living Product Case Study · Enterprise Ops + 28 MCP Tools | `Python FastAPI + MCP` | 🟢 Live |
<!-- ECOSYSTEM_STATUS:END -->

### Latest Architecture Decision Records

<!-- ADR_FEED:START -->
- [`ADR-0001`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0001-polyglot-modular-ddd-rust-python.md) — Polyglot Modular DDD with Rust Axum & Python FastAPI
- [`ADR-0002`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0002-unified-jwt-sso-across-subdomains.md) — Unified Cookie/JWT SSO Across Five Subdomains
- [`ADR-0003`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0003-sub-1gb-vps-memory-budgeting.md) — Sub-1GB VPS Memory Budgeting & Process Isolation
- [`ADR-0004`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0004-local-first-rust-wasm-privacy-boundary.md) — Local-First Rust WebAssembly Privacy Boundary
- [`ADR-0005`](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0005-hybrid-rag-and-ai-consent-governance.md) — Hybrid RAG Streaming & Explicit AI Consent Governance
<!-- ADR_FEED:END -->

### Core Architecture & Tech Stack

| Category | Stack & Patterns |
| :--- | :--- |
| **Languages & Core** | ![Rust](https://img.shields.io/badge/Rust-dea584?style=flat-square&logo=rust&logoColor=111827) ![Python](https://img.shields.io/badge/Python-3572A5?style=flat-square&logo=python&logoColor=ffffff) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=0f172a) ![TypeScript](https://img.shields.io/badge/TypeScript-3178c6?style=flat-square&logo=typescript&logoColor=ffffff) ![SQL](https://img.shields.io/badge/PostgreSQL%20SQL-336791?style=flat-square&logo=postgresql&logoColor=ffffff) |
| **Architecture & AI** | ![Axum + Tokio](https://img.shields.io/badge/Axum%20%2B%20Tokio-0f766e?style=flat-square) ![WebAssembly](https://img.shields.io/badge/WebAssembly-654FF0?style=flat-square&logo=webassembly&logoColor=ffffff) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=ffffff) ![Modular DDD](https://img.shields.io/badge/Modular%20DDD-d97706?style=flat-square) ![RAG & MCP](https://img.shields.io/badge/RAG%20%26%20MCP-7c3aed?style=flat-square) |
| **Infra & Data** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=flat-square&logo=postgresql&logoColor=ffffff) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=ffffff) ![Nginx](https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=ffffff) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=111827) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=ffffff) |

### Engineering Highlights

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/highlights-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/highlights-light.svg" />
    <img alt="Khang Nguyen Engineering Snapshot and Architecture Focus" src="./assets/highlights-dark.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="https://github.com/nhkhangit/nhkhangit/actions/workflows/ecosystem-health.yml">
    <img src="https://github.com/nhkhangit/nhkhangit/actions/workflows/ecosystem-health.yml/badge.svg" alt="Geometal Ecosystem Health Check" />
  </a>
</p>
