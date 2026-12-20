# CertForge Suite — 4 Self-Contained, 100% Offline Android Certification Mastery Apps

**CertForge Suite** is a collection of four completely distinct, zero-internet Android 15 (API 26–35) engineering war rooms built with **Kotlin**, **Jetpack Compose (Material 3)**, **Compose Canvas**, **SQLite FTS5**, and **FSRS-4.5 spaced repetition**.

Every app ships with **zero `android.permission.INTERNET`** (verified on both source manifests and compiled binary APKs via `aapt2 dump permissions`) and bundles all coursework, interactive offline simulators, audited question banks, forensic explanations, cheatsheets, FSRS flashcards, and cram vaults directly inside `assets/db/`.

<p align="center">
  <img src="docs/screenshots/00-cert-folder-icons.jpg" width="220" alt="CertForge Suite 4 Custom App Icons on Android 15" />
</p>

---

## Live On-Device Screenshots (Android 15 Hardware)

| **1. Core5GForge** (Huawei H35-651) | **2. CismCommand** (ISACA CISM 2026) | **3. AgenticArchitectLab** (GCP PAA 2026) | **4. CcnpNexus** (Cisco CCNP 8 Tracks) |
| :---: | :---: | :---: | :---: |
| <img src="docs/screenshots/01-core5gforge-noc.jpg" width="190" alt="Core5GForge NOC War Room" /> | <img src="docs/screenshots/02-cismcommand-boardroom.jpg" width="190" alt="CismCommand Executive Risk Board" /> | <img src="docs/screenshots/03-agenticarchitectlab-studio.jpg" width="190" alt="AgenticArchitectLab Cloud Studio" /> | <img src="docs/screenshots/04-ccnpnexus-terminal.jpg" width="190" alt="CcnpNexus 8-Track Terminal" /> |

---

## Verified Suite Inventory & Audit Proof

All content was compiled, spec-audited, and deduplicated via TF-IDF cosine similarity (`>0.85` merge gate) by [`harvester/harvest_and_verify.py`](harvester/harvest_and_verify.py). Full breakdown in [`HARVEST_AUDIT.md`](HARVEST_AUDIT.md).

| App | Certification & Code | Package ID | Verified Questions | Community Keys Audited & Fixed | Coursework Chapters | Graded Offline Labs | FSRS-4.5 Flashcards | Cheatsheets | Cram Vault | Embedded SQLite FTS5 | JUnit 5 | Permissions |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| **Core5GForge** | Huawei HCIP-5G-Core (`H35-651 V1.0`) | `com.certforge.hcip5gcore` | 125 | 63 | 16 | 25 MML Labs | 445 | 10 | 60 | 1,140 KB | `4/4` PASS | `0` |
| **CismCommand** | ISACA CISM (`2026 ECO`) | `com.certforge.cism2026` | 140 | 46 | 16 | 20 Tabletops | 480 | 12 | 60 | 1,244 KB | `3/3` PASS | `0` |
| **AgenticArchitectLab** | Google Cloud Professional Agentic Architect (`GA Nov 2026`) | `com.certforge.gcpagentic` | 130 | 42 | 16 | 25 Gate-2 Labs | 440 | 12 | 60 | 1,340 KB | `3/3` PASS | `0` |
| **CcnpNexus** | Cisco CCNP Unified 2026 Suite (`8 Active Tracks / 37 Papers`) | `com.certforge.ccnpnexus` | 168 | 51 | 20 | 44 CLI/IaC Labs | 640 | 12 | 66 | 1,524 KB | `3/3` PASS | `0` |
| **TOTAL** | **4 Certifications** | **4 Unique Apps** | **563** | **202** | **68** | **114** | **2,005** | **46** | **246** | **5,248 KB** | **`13/13` PASS** | **`0` INTERNET** |

---

## Step-by-Step Tutorial: How to Install, Study, Lab & Extend Offline

### Step 1: Download & Sideload the APKs (Zero Internet Required After Install)

1. Go to the **[GitHub Releases (`v1.0.0`)](../../releases)** page and download any or all of the four APKs:
   - `Core5GForge-debug.apk` (`7.3 MB`)
   - `CismCommand-debug.apk` (`7.3 MB`)
   - `AgenticArchitectLab-debug.apk` (`7.4 MB`)
   - `CcnpNexus-debug.apk` (`7.6 MB`)
2. **Install directly on Android (API 26–35):** Open **Files -> Downloads** and tap each APK (allow *Install unknown apps* if prompted).
3. **Or install via ADB:**
   ```bash
   adb install -r Core5GForge-debug.apk
   adb install -r CismCommand-debug.apk
   adb install -r AgenticArchitectLab-debug.apk
   adb install -r CcnpNexus-debug.apk
   ```
4. **Verify zero network permissions yourself:**
   ```bash
   aapt2 dump permissions Core5GForge-debug.apk
   # Output: package: com.certforge.hcip5gcore  (zero uses-permission entries)
   ```
5. Turn on **Airplane Mode** and launch all four apps — every search query, Canvas diagram, lab parser, calculator, mock exam, and FSRS flashcard review works 100% offline.

---

### Step 2: Follow the 7-Pillar Study Workflow Inside Every App

Each app implements a complete **7-Pillar Mastery Loop**:

1. **Coursework Academy (Pillar 1):** Read domain-weighted chapters mapped 1:1 to the 2026 official exam outline. Tap the embedded **Compose Canvas diagrams** to step through protocol flows/architectures, inspect real config/code blocks, read the *"Why the Exam Tests This"* callout, and reveal the Chapter Mastery Checkpoint before marking the chapter complete.
2. **Hands-On Lab Workbench (Pillar 2):** Switch to the middle lab tab (`MML Lab` / `Tabletop` / `Gate-2` / `CLI Lab`) to practice deterministic, rubric-graded tasks in Guided or Timed Challenge mode. Your highest score per lab persists locally in SQLite.
3. **Exam & Weakest-Domain Punisher (Pillar 3):**
   - **Study Mode:** Practice untimed with instant forensic breakdown after every question.
   - **Timed Exam Parity Mode:** Exact duration, question count, and vendor scaled scoring.
   - **Weakest-Domain Punisher:** Automatically queues missed and unseen items ordered by failure & difficulty until you reach 95%+ mastery.
4. **Forensic Answer Breakdown (Pillar 4):** After submitting any question, inspect:
   - **Community-Trap Warning** (highlighted whenever public practice sites commonly vote for the wrong key — 202 audited & fixed across the suite),
   - **Step-by-Step Distractor Elimination** explaining *every* wrong option,
   - **Official Spec / RFC / Command Citation**,
   - **1-Tap `Save to Cram Vault`** and **1-Tap `+ Flashcard`** buttons that persist directly into your local database.
5. **Ultra-Dense Cheatsheets (Pillar 5):** Filter and horizontally scroll dense reference matrices (MML order, 5QI table, ISACA Golden Rules, GCP service/memory selectors, Cisco AD/OSPF/BGP/EVPN/RF tables).
6. **FSRS-4.5 Flashcard Engine (Pillar 6):** Tap a card to flip and grade recall with **Again / Hard / Good / Easy**. The deterministic FSRS-4.5 scheduler updates Stability (`S`), Difficulty (`D`), and next due timestamp locally in SQLite.
7. **"Things to Remember" Cram Vault + FTS5 Search (Pillar 7):** Filter pre-exam cram cards by `EXAM_TRAP`, `MUST_MEMORIZE`, `MNEMONIC`, `VENDOR_MINDSET`, and `DELTA_2026`, or use the home screen **FTS5 Offline Search** bar to jump directly to any term across lessons, questions, labs, cheatsheets, and cram notes.

---

### Step 3: App-by-App Deep-Dive Tutorials

#### 1. `Core5GForge` — Huawei HCIP-5G-Core (`H35-651 V1.0`)
- **Theme & Layout:** Telecom NOC Dark-Slate + Signal Cyan/Amber (`NOC` / `Academy` / `MML Lab` / `Exam` / `Vault`).
- **Blueprint Weights:** D1 5G SA Core Deployment & Commissioning (`60%`), D2 Advanced O&M & Troubleshooting (`20%`), D3 Evolution & Key Tech (`5%`), D4 Basic Principles (`5%`), D5 Routine O&M (`5%`), D6 NFV Solution & O&M (`5%`).
- **How to use the MML Lab Simulator:**
  1. Open **MML Lab** and choose any of the 25 UNC/UDG/UDM/UPCF/SPS labs.
  2. Tap quick-insert MML chips (`ADD UPAREA:`, `ADD PNFDNN:`, `ADD PNFNS:`, `ADD IPADDR:`, `ADD DMPEER:`, `ADD DMLKS:`, `ADD DMLNK:`, `ADD KI:`, `MOD`, `LST`, `DSP`, `RMV`) or type full MML commands terminated by `;`.
  3. Tap **RUN** — the stateful parser returns authentic `RETCODE = 0` execution logs, updates in-memory NE tables (queryable with `LST`/`DSP`), and checks off rubric steps in real time.
- **How to use the 5G Math & Signaling Tools:** Open **Academy** to animate 6 interactive 3GPP signaling ladders (`REGISTRATION`, `PDU_SESSION`, `N4_PFCP`, `XN_N2_HANDOVER`, `EPS_FALLBACK`, `NRF_DISCOVERY`), or open **Vault -> 5G Math** to decode 5QI PDB/PER budgets, 32-bit S-NSSAI (`SST` + 24-bit `SD`), SUPI/SUCI (Null / Curve25519 Profile A / P-256 Profile B), and PLMN/GUAMI/TAI.

#### 2. `CismCommand` — ISACA CISM (`2026 Exam Content Outline`)
- **Theme & Layout:** Executive Risk-Board Charcoal + Deep Navy & Brushed Gold (`Board` / `Playbook` / `Tabletop` / `Exam` / `Risk/Vault`).
- **2026 Active Outline Weights:** D1 Governance (`18%`, includes **Enterprise Architecture**), D2 Risk Management (`20%`), D3 Security Program (`33%`, includes **Information Security Architecture**), D4 Incident Management (`29%`).
- **Exam Parity:** 150 questions, 240 min, ISACA scaled `200–800` (`450` pass).
- **How to master the ISACA Mindset:**
  1. In **Exam**, leave **Triggers** enabled so every `FIRST`, `BEST`, `MOST`, `PRIMARY`, `GREATEST`, and `LEAST` qualifier automatically displays its ISACA decision rule above the question.
  2. Open **Tabletop** to run 20 branching executive crisis war-games (ransomware containment vs. volatile RAM forensics, Board risk-appetite clashes, nth-party SaaS breaches, 2026 EA/SABSA harmonization) with a live **Board Confidence** gauge.
  3. Open **Risk/Vault** for **SLE/ALE/ARO/Safeguard ROI** math, the interactive **Compose Canvas RPO / RTO / WRT / MTD timeline** (flags red whenever `RTO + WRT > MTD`), the **KRI vs. KPI vs. KGI** classifier drill, and side-by-side **Manager vs. Technician** elimination drills.

#### 3. `AgenticArchitectLab` — Google Cloud Professional Agentic Architect (`GA Nov 2026`)
- **Theme & Layout:** Cloud Studio with live **Light/Dark Blueprint toggle**, Blueprint Blue & Cloud Teal (`Studio` / `GEAR` / `Gate-2` / `Exam` / `Econ/Vault`).
- **Blueprint Weights:** S1 Low-Code Agent Tools (`~13%`), S2 Coding Agents for App Dev (`~17%`), S3 Custom Agents — ADK/MCP/A2A (`~33%`), S4 Evaluating & Deploying (`~22%`), S5 Securing & Governing — Model Armor/SPIFFE (`~15%`).
- **Dual-Gate Parity:** Gate 1 Proctored MCQ (`55` questions / `120` min) + Gate 2 Offline Hands-On Skills Lab Simulator.
- **How to run Gate-2 Code & Config Labs:**
  1. Open **Gate-2** and pick any of the 25 challenges (`PYTHON_AST` for ADK `LlmAgent`/`SequentialAgent`/`ParallelAgent`/`LoopAgent`, `JSON_SCHEMA` for A2A `/.well-known/agent.json` & MCP tools, `YAML_FRONTMATTER` for `SKILL.md`, and `POLICY_RULES` for `PreToolUse` hooks / Model Armor / SPIFFE).
  2. Edit the starter code directly in the offline editor and tap **Run Offline AST/Schema Grader** for immediate syntax + rubric scoring.
  3. Open **Econ/Vault -> Econ & RAG** to model context-window token growth, latency waterfalls, context-rot thresholds, RAG `Precision@k / Recall@k / MRR / NDCG / Faithfulness`, and **Agent Runtime vs. Cloud Run vs. GKE** trade-offs.

#### 4. `CcnpNexus` — Cisco CCNP Unified 2026 Suite (`8 Active Tracks`)
- **Theme & Layout:** Engineering Terminal Dark + Cisco Cobalt & Emerald (`Tracks` / `Academy` / `CLI Lab` / `Exam` / `Math/Vault`).
- **All 8 Active 2026 Tracks (37 Active Paper Codes — Feb 2, 2026 EOL papers excluded & documented in Chapter 20):**
  1. **Enterprise:** `350-401 ENCOR` v1.2 (wireless removed Mar 19, 2026) + `300-410 ENARSI`, `300-415 ENSDWI`, `300-420 ENSLD`, `300-435 ENAUTO`, `300-440 ENCC`, `300-445 ENNA`
  2. **Wireless (Relaunched Mar 19, 2026):** `350-101 WLCOR` v1.0 + `300-110 WLSD`, `300-120 WLSI`
  3. **Automation (Feb 3, 2026, ex-DevNet):** `350-901 AUTOCOR` v2.0 + `300-435 ENAUTO`, `300-635 DCNAUTO`
  4. **Security:** `350-701 SCOR` + `300-710 SNCF`, `300-715 SISE`, `300-720 SESA`, `300-725 SWSA`, `300-730 SVPN`, `300-740 SCAZT`, `300-745 SDSI`
  5. **Data Center:** `350-601 DCCOR` + `300-610 DCID`, `300-615 DCIT`, `300-620 DCACI`, `300-630 DCACIA`, `300-635 DCNAUTO`, `300-640 DCAI` (GA Feb 2026)
  6. **Service Provider:** `350-501 SPCOR` + `300-510 SPRI`, `300-515 SPVI`, `300-540 SPCNI`
  7. **Collaboration (v2.0 Feb 3, 2026):** `350-801 CLCOR` v2.0 + `300-815 CLACC`, `300-820 CLHCT`, Cloud Customer Experience
  8. **Cybersecurity (Feb 3, 2026, ex-CyberOps):** `350-201 CBRCOR` + `300-215 CBRFIR`, `300-220 CBTHD`
- **How to use Multi-OS CLI Labs & Per-Paper Simulator:**
  1. Tap any track card on **Tracks** to jump straight into a **Per-Paper Mock** (120m for `350-*` Core / 90m for `300-*` Concentration, Cisco `300–1000` scaled scoring, `825` pass).
  2. Open **CLI Lab** to practice 44 stateful lablets across `IOS-XE`, `NX-OS`, `AI-FABRIC-NXOS` (RoCEv2/PFC/ECN/DCQCN), `IOS-XR` (`commit`), `ASA-FTD`, `WLC-9800`, `ANSIBLE`, `TERRAFORM`, `RESTCONF-YANG`, and `PYTHON-NETMIKO`.
  3. Open **Math/Vault -> Net/RF Math** for IPv4 VLSM/Wildcard/Summarization, OSPF Cost, EIGRP Classic Metric & Feasibility Condition (`AD < FD` strictly less than), QoS Token Bucket (`Tc = Bc/CIR`), and Wireless RF (`dBm/mW/EIRP/FSPL/SNR`).

---

### Step 4: Import Additional Study Banks Offline (JSON / CSV / Markdown / Anki `.apkg` / PDF)

Every app includes a zero-permission Android Storage Access Framework (SAF) importer under its 5th tab (`Vault -> Import`):

1. Prepare a local file using [`schemas/bank_schema_v1.json`](schemas/bank_schema_v1.json) (JSON), CSV (`front,back,deck` or `stem,A,B,C,D,answer,explanation`), Markdown Q&A (`## Q1:` / `A)` / `Answer:` / `Explanation:`), Anki `.apkg`, or text-selectable Q&A `.pdf`.
2. Tap **Select Local File (SAF)** inside the app.
3. Imported questions immediately appear in Study Mode, Mock Exams, and the Weakest-Domain Punisher; imported cards enter the FSRS-4.5 review queue.

Full copy-paste format examples are in [`OFFLINE_SIDELOAD_AND_IMPORT_GUIDE.md`](OFFLINE_SIDELOAD_AND_IMPORT_GUIDE.md).

---

### Step 5: Rebuild Databases & APKs from Source

```bash
# 1. Re-run Phase 0 open-web repository index, technical verification gate,
#    cosine deduplicator (>0.85), SQLite FTS5 export, and HARVEST_AUDIT.md
python3 harvester/harvest_and_verify.py

# 2. Run JUnit 5 unit tests and build verified zero-INTERNET debug APKs
cd Core5GForge         && bash ./gradlew assembleDebug
cd ../CismCommand      && bash ./gradlew assembleDebug
cd ../AgenticArchitectLab && bash ./gradlew assembleDebug
cd ../CcnpNexus        && bash ./gradlew assembleDebug
```

---

## Repository Structure

```text
cert-forge-suite/
├── README.md                              # This tutorial & technical guide
├── HARVEST_AUDIT.md                       # Phase 0 verification & coverage audit
├── OFFLINE_SIDELOAD_AND_IMPORT_GUIDE.md   # Sideloading & SAF offline import examples
├── schemas/
│   └── bank_schema_v1.json                # Shared offline JSON import contract
├── docs/screenshots/                      # Real Android 15 on-device screenshots
├── harvester/
│   ├── harvest_and_verify.py              # Build-time open-web harvester, verifier & SQLite FTS5 exporter
│   ├── content_core5g.py                  # H35-651 verified curriculum, MML labs & question corpus
│   ├── content_cism.py                    # CISM 2026 ECO curriculum, tabletops & QAE corpus
│   ├── content_agentic.py                 # GCP PAA 2026 curriculum, Gate-2 labs & question corpus
│   └── content_ccnp.py                    # Cisco CCNP 2026 8-track curriculum, 44 CLI labs & corpus
├── tools/
│   └── certforge_android_build.py         # Android 15 Kotlin/Compose + aapt2 + D8 + apksig + zero-INTERNET audit
├── Core5GForge/                           # App 1 (com.certforge.hcip5gcore)
├── CismCommand/                           # App 2 (com.certforge.cism2026)
├── AgenticArchitectLab/                   # App 3 (com.certforge.gcpagentic)
└── CcnpNexus/                             # App 4 (com.certforge.ccnpnexus)
```
