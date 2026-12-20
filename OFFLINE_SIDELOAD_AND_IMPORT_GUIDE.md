# CertForge Suite — Offline Sideload & Local Bank Import Guide

All four Android certification mastery war-room apps are **100% offline**, verified via `aapt2 dump permissions` to declare **zero `android.permission.INTERNET` (and zero network/storage permissions)**, signed with **APK Signature Scheme V2 + V3**, and pre-packaged with SQLite FTS5 knowledge bases inside `assets/db/`.

---

## 1. Verified Debug APK Inventory

| App | Certification | Package ID | APK Path | Size | Embedded DB | Permissions |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| **Core5GForge** | Huawei HCIP-5G-Core (`H35-651 V1.0`) | `com.certforge.hcip5gcore` | `cert-forge-suite/Core5GForge/app/build/outputs/apk/debug/Core5GForge-debug.apk` | 7,480 KB | `core5gforge_bank.db` (1,140 KB) | `0` (`INTERNET` absent) |
| **CismCommand** | ISACA CISM (`2026 ECO`) | `com.certforge.cism2026` | `cert-forge-suite/CismCommand/app/build/outputs/apk/debug/CismCommand-debug.apk` | 7,576 KB | `cismcommand_bank.db` (1,244 KB) | `0` (`INTERNET` absent) |
| **AgenticArchitectLab** | Google Cloud Professional Agentic Architect (`GA Nov 2026`) | `com.certforge.gcpagentic` | `cert-forge-suite/AgenticArchitectLab/app/build/outputs/apk/debug/AgenticArchitectLab-debug.apk` | 7,668 KB | `agenticarchitectlab_bank.db` (1,340 KB) | `0` (`INTERNET` absent) |
| **CcnpNexus** | Cisco CCNP Unified 2026 Suite (`8 Active Tracks`) | `com.certforge.ccnpnexus` | `cert-forge-suite/CcnpNexus/app/build/outputs/apk/debug/CcnpNexus-debug.apk` | 7,860 KB | `ccnpnexus_bank.db` (1,524 KB) | `0` (`INTERNET` absent) |

Copies of all four APKs are also exported to:
- `cert-forge-suite/dist/`
- `/sdcard/Download/` (`Core5GForge-debug.apk`, `CismCommand-debug.apk`, `AgenticArchitectLab-debug.apk`, `CcnpNexus-debug.apk`) for 1-tap on-device installation.

---

## 2. Sideloading the 4 APKs Offline

### Option A: Direct On-Device Sideload (Zero PC Required)
1. Open the Android **Files** app and navigate to **Downloads** (`/sdcard/Download/`).
2. Tap each APK (`Core5GForge-debug.apk`, `CismCommand-debug.apk`, `AgenticArchitectLab-debug.apk`, `CcnpNexus-debug.apk`).
3. If prompted on first install, grant **Install unknown apps** for your Files app.
4. Enable **Airplane Mode** and launch any app — every lesson, interactive Canvas diagram, CLI/MML/Code/Tabletop simulator, math workbench, cheatsheet, FSRS flashcard deck, exam bank, and FTS5 search runs 100% offline.

### Option B: Wireless Debugging or USB ADB Sideload
```bash
adb install -r cert-forge-suite/Core5GForge/app/build/outputs/apk/debug/Core5GForge-debug.apk
adb install -r cert-forge-suite/CismCommand/app/build/outputs/apk/debug/CismCommand-debug.apk
adb install -r cert-forge-suite/AgenticArchitectLab/app/build/outputs/apk/debug/AgenticArchitectLab-debug.apk
adb install -r cert-forge-suite/CcnpNexus/app/build/outputs/apk/debug/CcnpNexus-debug.apk
```

### Independent Offline Permission Verification
Verify zero network permissions on any compiled APK using `aapt2`:
```bash
aapt2 dump permissions cert-forge-suite/dist/Core5GForge-debug.apk
aapt2 dump permissions cert-forge-suite/dist/CismCommand-debug.apk
aapt2 dump permissions cert-forge-suite/dist/AgenticArchitectLab-debug.apk
aapt2 dump permissions cert-forge-suite/dist/CcnpNexus-debug.apk
```
Each command prints only `package: com.certforge.<...>` with zero `uses-permission` lines.

---

## 3. Importing Extra Local Study Banks Offline (SAF Importer)

Every app embeds an **Offline Bank Importer** powered by Android's Storage Access Framework (`OpenDocument`), requiring **zero storage permissions** and **zero internet access**.

### How to Import in Any App
1. Open the 5th bottom tab (`Vault` / `Risk/Vault` / `Econ/Vault` / `Math/Vault`).
2. Tap the **Import** sub-tab.
3. Tap **Select Local File (SAF)** and choose any supported file from phone storage, SD card, or USB OTG drive.
4. Imported questions immediately appear in Study Mode, Mock Exams, and the Weakest-Domain Punisher; imported flashcards immediately join the FSRS-4.5 review scheduler.

### Supported Offline File Formats

#### 1. Canonical JSON (`schemas/bank_schema_v1.json`)
```json
{
  "schema_version": "1.0",
  "exam_code": "H35-651",
  "pack_name": "My Custom 5GC Drills",
  "questions": [
    {
      "id": "CUSTOM_001",
      "domain_id": "D1",
      "item_type": "MCQ",
      "stem": "Which transport port does 3GPP TS 29.244 define for N4 PFCP?",
      "options": ["SCTP 38412", "UDP 8805", "UDP 2152", "TCP 3868"],
      "correct_indices": [1],
      "explanation_right": "N4 PFCP between SMF and UPF uses UDP port 8805 per 3GPP TS 29.244.",
      "distractor_analysis": {
        "0": "SCTP 38412 is N2 NGAP.",
        "1": "Correct — UDP 8805 is PFCP.",
        "2": "UDP 2152 is N3/N9 GTP-U.",
        "3": "TCP/SCTP 3868 is Diameter."
      },
      "official_citation": "3GPP TS 29.244",
      "community_trap_warning": "Public dumps frequently confuse N4 PFCP (8805) with N3 GTP-U (2152).",
      "community_key_corrected": true
    }
  ],
  "flashcards": [
    {
      "id": "CUSTOM_FC_001",
      "domain_id": "D1",
      "deck_name": "Custom Deck",
      "card_type": "PROTOCOL_PORT",
      "front": "N4 PFCP Transport & Port",
      "back": "UDP 8805 (3GPP TS 29.244)"
    }
  ]
}
```

#### 2. CSV (`.csv`)
- **Flashcards CSV:** Header `front,back,deck`
  ```csv
  front,back,deck
  BIA precedes what?,BCP and DRP — always run BIA first,CISM Golden Rules
  ```
- **Questions CSV:** Header `stem,A,B,C,D,answer,explanation`
  ```csv
  stem,A,B,C,D,answer,explanation
  Which port carries CAPWAP control?,5246,5247,1812,4789,A,CAPWAP Control uses UDP 5246 (DTLS); Data uses UDP 5247.
  ```

#### 3. Markdown or Plain Text Q&A (`.md` / `.txt`)
```markdown
## Q1: What is the EIGRP Feasibility Condition for a Feasible Successor?
A) Reported Distance <= Feasible Distance
B) Reported Distance < Feasible Distance (strictly less than)
C) Feasible Distance < Reported Distance
D) Administrative Distance < 90
Answer: B
Explanation: EIGRP requires AD (Reported Distance) to be STRICTLY LESS THAN the Successor's Feasible Distance (AD < FD) to guarantee a loop-free backup path.
```

#### 4. Anki Shared Decks (`.apkg`)
Drop any standard Anki `.apkg` zip archive containing `collection.anki2` or `collection.anki21`. The offline importer unpacks notes directly into an **Imported Anki Deck** scheduled by FSRS-4.5.

#### 5. Plain-Text Q&A PDFs (`.pdf`)
Select any text-selectable (non-scanned) Q&A PDF. The pure-Kotlin offline stream inflater extracts `Tj` text streams and parses Q&A blocks into local questions or flashcards with zero external cloud services.

---

## 4. Rebuilding Locally from Source

Each app is a completely independent Gradle project:
```bash
# Optional: re-run Phase 0 harvester & SQLite FTS5 exporter
.venv/bin/python cert-forge-suite/harvester/harvest_and_verify.py

# Build & run JUnit tests for any app
cd cert-forge-suite/Core5GForge && bash ./gradlew assembleDebug
cd cert-forge-suite/CismCommand && bash ./gradlew assembleDebug
cd cert-forge-suite/AgenticArchitectLab && bash ./gradlew assembleDebug
cd cert-forge-suite/CcnpNexus && bash ./gradlew assembleDebug
```
