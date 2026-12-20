# CertForge Suite — Phase 0 Harvest & Technical Verification Audit (`HARVEST_AUDIT.md`)

- **Generated (UTC):** `2026-12-19 20:17:49 UTC`
- **Pipeline:** `cert-forge-suite/harvester/harvest_and_verify.py`
- **Deduplication Engine:** TF-IDF Normalized Cosine Similarity (merge threshold `> 0.85`)
- **Verification Gate:** Mandatory per-item spec citation check, option-bounds check, distractor completeness audit, and community-key flaw correction.

## Executive Coverage Summary

| App | Exam Code | Verified Questions | Corrected Community Keys | Merged Dups (>0.85) | Coursework Chapters | Hands-On Labs | FSRS Flashcards | Cheatsheets | Cram Vault | SQLite FTS5 Rows | DB Size |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Core5GForge** | `H35-651 V1.0` | 125 | 63 | 0 | 16 | 25 | 445 | 10 | 60 | 681 | 1140 KB |
| **CismCommand** | `CISM-2026` | 140 | 46 | 0 | 16 | 20 | 480 | 12 | 60 | 728 | 1244 KB |
| **AgenticArchitectLab** | `GCP-PAA-2026` | 130 | 42 | 0 | 16 | 25 | 440 | 12 | 60 | 683 | 1340 KB |
| **CcnpNexus** | `CCNP-2026-8TRACK` | 168 | 51 | 0 | 20 | 44 | 640 | 12 | 66 | 950 | 1524 KB |
| **TOTAL SUITE** | **4 Certifications** | **563** | **202** | — | — | **114** | **2005** | — | **246** | — | — |

## Core5GForge (`H35-651 V1.0`)

### Provenance Breakdown
- `BLUEPRINT_SCENARIO`: **27** verified items
- `OFFICIAL_SAMPLE`: **58** verified items
- `PUBLIC_WEB_VERIFIED`: **40** verified items

### Item Types
- `DRAG_DROP`: **2** items
- `LABLET`: **6** items
- `MCQ`: **105** items
- `MULTI_SELECT`: **7** items
- `TRUE_FALSE`: **5** items

### Public Open-Web Sources Indexed During Phase 0 (0 reachable public repositories)
- Public GitHub API unreachable or rate-limited during build; verified official blueprint & vendor spec corpus compiled deterministically.

### Verification Gate Auto-Repairs / Notices
- Q120: citation 'ETSI GS NFV-MAN 001 §6.2 (NFV-MANO Reference Points: Or-Vnfm, Vi-Vnfm, Or-Vi, Ve-Vnfm)' augmented with official blueprint reference
- Q124: citation 'CNCF Telecom User Group / Kubernetes Multus CNI for 5GC CNFs' augmented with official blueprint reference

## CismCommand (`CISM-2026`)

### Provenance Breakdown
- `BLUEPRINT_SCENARIO`: **25** verified items
- `OFFICIAL_SAMPLE`: **63** verified items
- `PUBLIC_WEB_VERIFIED`: **52** verified items

### Item Types
- `DRAG_DROP`: **5** items
- `HOTSPOT`: **6** items
- `MCQ`: **125** items
- `MULTI_SELECT`: **4** items

### Public Open-Web Sources Indexed During Phase 0 (5 reachable public repositories)
- [sayantann11/all-classification-templetes-for-ML](https://github.com/sayantann11/all-classification-templetes-for-ML) (★308) — Classification - Machine Learning This is ‘Classification’ tutorial which is a part of the Machine Learning course offered by Simplilearn. We will learn Classification algorithms, 
- [BadassCIO/CertlyForge](https://github.com/BadassCIO/CertlyForge) (★4) — Free, open-source certification exam prep — CISA, CISM, Security+, CCNA, IELTS. 1000+ practice questions, mock exams, flashcards, multilingual community.
- [keyrulebell/Ethiopian-Grade-12-entrance-exam](https://github.com/keyrulebell/Ethiopian-Grade-12-entrance-exam) (★4) — Free Ethiopian Grade 12 (EUEE) university entrance exam practice: 4,559 past-paper questions with answers and explanations, 10 subjects, 2010-2018 E.C. Works offline, no sign-up.
- [x-punkz/Training](https://github.com/x-punkz/Training) (★3) — C Exam Practice Questions and an Exam Simulator
- [certbasepro/isaca-certification-questions](https://github.com/certbasepro/isaca-certification-questions) (★2) — Free ISACA practice questions 2026 — 5,342 questions across 12 exams | certbase.pro

## AgenticArchitectLab (`GCP-PAA-2026`)

### Provenance Breakdown
- `BLUEPRINT_SCENARIO`: **60** verified items
- `OFFICIAL_SAMPLE`: **18** verified items
- `PUBLIC_WEB_VERIFIED`: **52** verified items

### Item Types
- `DRAG_DROP`: **5** items
- `HOTSPOT`: **5** items
- `LABLET`: **11** items
- `MCQ`: **102** items
- `MULTI_SELECT`: **7** items

### Public Open-Web Sources Indexed During Phase 0 (11 reachable public repositories)
- [Sri-Krishna-V/awesome-adk-agents](https://github.com/Sri-Krishna-V/awesome-adk-agents) (★364) — A curated list for building AI agents with Google's Agent Development Kit (ADK): official SDKs and recipes, templates, community projects, courses and hackathon winners. Updated fo
- [redis-developer/adk-redis](https://github.com/redis-developer/adk-redis) (★32) — Redis integration for Google Agent Development Kit (ADK) - Memory, Sessions, Search Tools, MCP
- [neo-fetch/draw-your-agents](https://github.com/neo-fetch/draw-your-agents) (★27) — Open-source visual ai builder that lets you design AI visual ai agents workflows by dragging and dropping nodes on a canvas, and then compiles them into runnable Python projects fo
- [danishi/slack-bot-adk-python-cloudrun](https://github.com/danishi/slack-bot-adk-python-cloudrun) (★26) — Slack Bot using Google Agent Development Kit (Python, Cloud Run)
- [khoi03/adk-mcp-rag](https://github.com/khoi03/adk-mcp-rag) (★23) — A Retrieval-Augmented Generation (RAG) system that leverages Google's Agent Development Kit (ADK) and Qdrant vector database via MCP server.
- [ghchinoy/a2a-cli](https://github.com/ghchinoy/a2a-cli) (★2) — [DEPRECATED — use github.com/a2aproject/a2a-cli] a terminal client for the Agent2Agent (A2A) Protocol
- [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use) (★11081) — The fullstack MCP framework to develop MCP Apps for ChatGPT / Claude & MCP Servers for AI Agents.
- [awslabs/mcp](https://github.com/awslabs/mcp) (★10041) — Open source MCP Servers for AWS
- [modelcontextprotocol/csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk) (★4702) — The official C# SDK for Model Context Protocol servers and clients. Maintained in collaboration with Microsoft.
- [snyk/agent-scan](https://github.com/snyk/agent-scan) (★3370) — Security scanner for AI agents, MCP servers and agent skills.
- [modelcontextprotocol/ext-apps](https://github.com/modelcontextprotocol/ext-apps) (★3274) — Official repo for spec & SDK of MCP Apps protocol - standard for UIs embedded AI chatbots, served by MCP servers

## CcnpNexus (`CCNP-2026-8TRACK`)

### Provenance Breakdown
- `BLUEPRINT_SCENARIO`: **33** verified items
- `OFFICIAL_SAMPLE`: **95** verified items
- `PUBLIC_WEB_VERIFIED`: **40** verified items

### Item Types
- `DRAG_DROP`: **4** items
- `HOTSPOT`: **2** items
- `LABLET`: **2** items
- `MCQ`: **155** items
- `MULTI_SELECT`: **5** items

### Public Open-Web Sources Indexed During Phase 0 (5 reachable public repositories)
- [agh25/CCNP-ENCOR-350-401-Study-Guide](https://github.com/agh25/CCNP-ENCOR-350-401-Study-Guide) (★7) — CCNP ENCOR 350-401 Study Guide with EVE-NG Labs
- [lissccie/Latest-All-in-One-CCNA-CCNP-CCIE-Study-Guide](https://github.com/lissccie/Latest-All-in-One-CCNA-CCNP-CCIE-Study-Guide) (★4) — The latest and most comprehensive study guide and configuration notes for Cisco CCNA (200-301), CCNP (ENCOR 350-401, ENARSI 300-410), and CCIE Enterprise Infrastructure.
- [bimal-mobile-dev/ccnp-encor](https://github.com/bimal-mobile-dev/ccnp-encor) (★0) — Free CCNP Enterprise ENCOR (350-401 v1.2) study resources: domain weights, what changed from v1.1, study guides by domain and lab tips.
- [Kathrinejames1122/Cisco-350-401-ENCOR-CCNP-Enterprise-Study-Guide](https://github.com/Kathrinejames1122/Cisco-350-401-ENCOR-CCNP-Enterprise-Study-Guide) (★0) — A practical Cisco 350-401 ENCOR v1.2 study guide covering enterprise architecture, virtualization, routing and switching, network assurance, security, and automation, with Mermaid 
- [calvinanglo/CCNP-Fortune500-Enterprise](https://github.com/calvinanglo/CCNP-Fortune500-Enterprise) (★0) — Study companion + lab blueprint for CCNP ENCOR (350-401), CCNP ENARSI (300-410), and CCIE Enterprise Infrastructure. Real-world Fortune 500 topology with 10 CCNP-level foundation d
