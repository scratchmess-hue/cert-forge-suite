"""
CismCommand Content Bundle — ISACA CISM (2026 Active Exam Content Outline).
Package: com.certforge.cism2026 | Exam Code: CISM-2026.

Strictly verified against:
- ISACA CISM 2026 Exam Content Outline (D1 18%, D2 20%, D3 33%, D4 29%)
  including 2026 additions: Enterprise Architecture (D1) & Information Security Architecture (D3)
- ISACA CISM Review Manual & COBIT 2019
- ISO/IEC 27001:2022, ISO/IEC 27002:2022, ISO/IEC 27005:2022, ISO 22301:2019
- NIST SP 800-30r1, NIST SP 800-34r1, NIST SP 800-61r2/r3, NIST SP 800-207, NIST CSF 2.0
- TOGAF Standard (10th Ed.) & SABSA Security Architecture Framework
"""

from __future__ import annotations

from typing import Any


def _build_meta() -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "app_id": "CismCommand",
        "package_name": "com.certforge.cism2026",
        "exam_code": "CISM-2026",
        "exam_title": "ISACA CISM (2026 Active Outline)",
        "vendor": "ISACA",
        "duration_min": 240,
        "passing_score": 450,
        "max_score": 800,
        "min_score": 200,
        "question_count_exam": 150,
        "pack_name": "CismCommand Official 2026 Executive Master Bank",
        "author": "CertForge Executive Governance Team",
        "outline_year": 2026,
    }


def _build_domains() -> list[dict[str, Any]]:
    return [
        {
            "id": "D1",
            "code": "D1",
            "name": "Information Security Governance",
            "weight_pct": 18,
            "description": (
                "Establish and maintain an information security governance framework and "
                "supporting processes to ensure that the information security strategy is "
                "aligned with organizational goals and objectives, including Enterprise Architecture "
                "integration introduced in the 2026 ECO."
            ),
            "key_topics": [
                "Enterprise Governance & Business Alignment",
                "Organizational Culture, Structure & Roles (Board, Steering Committee, CISO/ISM)",
                "Legal, Regulatory & Contractual Requirements",
                "Information Security Strategy & Business Cases",
                "Enterprise Architecture (2026 ECO Addition — TOGAF, Zachman, SABSA)",
                "Governance Frameworks (COBIT 2019, ISO/IEC 27001, NIST CSF 2.0)",
            ],
            "eco_2026_delta": (
                "Weight increased from 17% to 18%; explicit addition of Enterprise Architecture "
                "alignment with information security governance and strategy."
            ),
        },
        {
            "id": "D2",
            "code": "D2",
            "name": "Information Security Risk Management",
            "weight_pct": 20,
            "description": (
                "Manage information risk to an acceptable level based on risk appetite in order "
                "to meet organizational goals and objectives."
            ),
            "key_topics": [
                "Emerging Threats, Threat Landscapes & Asset Valuation",
                "Vulnerability & Control Deficiency Identification",
                "Qualitative & Quantitative Risk Assessment (SLE, EF, ARO, ALE, Safeguard Value)",
                "Risk Treatment Options (Mitigate, Avoid, Transfer, Accept) & Residual Risk",
                "Risk & Control Ownership Accountability",
                "Continuous Risk Monitoring & Reporting (KRI, KPI, KGI)",
            ],
            "eco_2026_delta": (
                "Weight retained at 20%; heightened emphasis on emerging technology/AI risk, "
                "supply-chain risk aggregation, and continuous KRI escalation."
            ),
        },
        {
            "id": "D3",
            "code": "D3",
            "name": "Information Security Program",
            "weight_pct": 33,
            "description": (
                "Develop and manage an information security program that identifies, manages, and "
                "protects the organization's assets while aligning with Information Security Architecture "
                "(2026 ECO addition) and enterprise objectives."
            ),
            "key_topics": [
                "Information Security Program Resources, Charter & Budgeting",
                "Information Security Architecture (2026 ECO Addition — SABSA, Zero Trust, Reference Architectures)",
                "Policy Hierarchy (Policies, Standards, Procedures, Guidelines)",
                "Information Asset Classification & Data Lifecycle Protection",
                "Control Design, Selection, Implementation & Effectiveness Testing",
                "Security Awareness, Training & Cultural Reinforcement",
                "Third-Party, Fourth-Party & Nth-Party Service Provider Management",
                "Program Performance Metrics & Executive Reporting",
            ],
            "eco_2026_delta": (
                "Weight retained at 33%; explicit elevation of Information Security Architecture "
                "as a core program domain capability alongside Zero Trust and nth-party governance."
            ),
        },
        {
            "id": "D4",
            "code": "D4",
            "name": "Incident Management",
            "weight_pct": 29,
            "description": (
                "Plan, establish, and manage the capability to detect, investigate, respond to, "
                "and recover from information security incidents to minimize business impact."
            ),
            "key_topics": [
                "Incident Management Readiness & Incident Response Plan (IRP)",
                "Business Impact Analysis (BIA), BCP & DRP Alignment (MTD, RTO, RPO, WRT, SDO)",
                "Incident Classification, Triage, Severity & Escalation",
                "Plan Testing Progression (Checklist, Walkthrough, Tabletop, Simulation, Parallel, Full Interruption)",
                "Forensic Investigation, Evidence Preservation & Chain of Custody",
                "Containment, Eradication, Recovery & Crisis Communications",
                "Post-Incident Review (PIR), Root Cause Analysis & Lessons Learned",
            ],
            "eco_2026_delta": (
                "Weight adjusted from 30% to 29% to accommodate D1 Enterprise Architecture expansion; "
                "strong focus on operational resilience, ransomware crisis comms, and BIA-driven recovery."
            ),
        },
    ]


def _build_lessons() -> list[dict[str, Any]]:
    return [
        {
            "id": "CISM-L01",
            "domain_id": "D1",
            "order_index": 1,
            "title": "The ISACA Manager Mindset vs. Technician Reflex",
            "subtitle": "How to decode FIRST, BEST, MOST, PRIMARY, and GREATEST like a CISO",
            "est_read_min": 12,
            "diagram_type": "GOV_HIERARCHY",
            "body_md": (
                "### Why Technical Experts Fail CISM\n"
                "ISACA tests **information security management**, not hands-on engineering. When a firewall rule breaks, "
                "a zero-day drops, or an engineer discovers shadow SaaS, the technician immediately patches, blocks, or reimages. "
                "The CISM manager pauses, evaluates **business impact**, verifies **governance authority**, checks **risk appetite**, "
                "and engages the **business owner**.\n\n"
                "### The Five Golden ISACA Rules\n"
                "1. **Business Alignment Reigns Supreme:** Security exists solely to enable the enterprise to achieve its objectives safely. "
                "A technically 'perfect' control that halts revenue or exceeds asset value is ALWAYS wrong.\n"
                "2. **Senior Management Owns Governance & Risk:** The Information Security Manager (ISM) advises, facilitates, and recommends; "
                "the Board/Senior Management sets risk appetite, approves policies, and signs risk acceptance.\n"
                "3. **Assess Before Acting (Except Immediate Life-Safety or Active Spread Containment):** Never deploy controls, buy tools, or rewrite "
                "policies before conducting a risk assessment or Business Impact Analysis (BIA).\n"
                "4. **Cost-Effectiveness Is Mandatory:** Controls must never cost more than the asset or risk exposure they protect (ALE before > ALE after + annual control cost).\n"
                "5. **Governance Sets Direction; Management Executes:** Under COBIT 2019, Governance = Evaluate, Direct, Monitor (EDM); "
                "Management = Align, Plan, Organize (APO), Build, Acquire, Implement (BAI), Deliver, Service, Support (DSS), Monitor, Evaluate, Assess (MEA).\n\n"
                "### Decoding ISACA Qualifier Triggers\n"
                "- **FIRST:** Look for the foundational prerequisite (e.g., assess impact, obtain senior management sponsorship, perform BIA, classify assets, verify/contain).\n"
                "- **BEST / MOST EFFECTIVE:** Look for the sustainable, systemic, governance-backed solution rather than a one-off technical band-aid.\n"
                "- **PRIMARY / GREATEST:** Look for the root business outcome (reducing risk to acceptable levels, aligning security with business objectives, protecting human life)."
            ),
            "exam_callout": (
                "TRAP ALERT: If two answers are technically accurate—one says 'configure the SIEM/firewall immediately' and the other says "
                "'assess business impact and align with risk appetite / escalate to the steering committee'—ISACA overwhelmingly favors the "
                "governance/risk-driven managerial choice unless active containment of a confirmed incident is underway."
            ),
            "checkpoint_q": (
                "A security analyst discovers a critical vulnerability on a revenue-generating legacy billing server. "
                "What should the Information Security Manager do FIRST?"
            ),
            "checkpoint_a": (
                "Assess the business impact and risk exposure (including existing compensating controls) in coordination with the "
                "business/system owner before recommending remediation or emergency patching."
            ),
            "key_takeaways": [
                "Security enables business objectives—never obstructs them without risk justification.",
                "ISMs recommend and coordinate; business owners accept risk and approve exceptions.",
                "Always evaluate risk/impact before buying tools or changing architecture.",
            ],
        },
        {
            "id": "CISM-L02",
            "domain_id": "D1",
            "order_index": 2,
            "title": "Enterprise Governance, Culture & Legal/Regulatory Drivers",
            "subtitle": "Board oversight, Steering Committees, Tone at the Top, and global compliance",
            "est_read_min": 14,
            "diagram_type": "GOV_HIERARCHY",
            "body_md": (
                "### Governance vs. Management (COBIT 2019)\n"
                "**Information Security Governance** is a subset of corporate governance owned by the Board of Directors and executive "
                "leadership. Its purpose is to provide strategic direction, ensure objectives are achieved, ascertain that risks are managed "
                "appropriately, and verify that enterprise resources are used responsibly.\n\n"
                "### The Governance Structure\n"
                "- **Board of Directors:** Ultimate accountability (due care and due diligence); approves high-level security strategy and enterprise risk appetite.\n"
                "- **Information Security Steering Committee:** Cross-functional executive body (Legal, HR, Finance, IT, Business Unit heads, CISO) "
                "that is the **BEST** mechanism to achieve enterprise-wide alignment, resolve competing priorities, and gain cross-departmental buy-in.\n"
                "- **Information Security Manager (CISO/ISM):** Translates strategy into program execution, reports KRIs/KPIs to executives, and maintains independence from IT operations where feasible to avoid conflicts of interest.\n\n"
                "### Organizational Culture & Tone at the Top\n"
                "A security policy fails without executive sponsorship. Visible leadership adherence ('Tone at the Top') is the **GREATEST** "
                "driver of security culture. When expanding globally or executing an M&A, the ISM must evaluate cultural norms (e.g., privacy expectations, "
                "power distance) and jurisdictional laws (GDPR, HIPAA, CCPA/CPRA, PCI DSS, NIS2/DORA).\n\n"
                "### Reporting Line Independence\n"
                "Reporting the CISO to the CIO creates an inherent conflict of interest because IT prioritizes availability, speed, and cost reduction, "
                "whereas Security prioritizes balanced risk management. Ideal reporting lines: CEO, Chief Risk Officer (CRO), General Counsel, or dotted-line to the Audit Committee of the Board."
            ),
            "exam_callout": (
                "EXAM GOLD: Whenever an exam question asks for the BEST way to align security with business units or gain executive "
                "consensus across departments, choose establishing/leveraging a cross-functional Information Security Steering Committee."
            ),
            "checkpoint_q": (
                "Why is it considered a governance weakness when the CISO reports directly to the Head of IT Operations?"
            ),
            "checkpoint_a": (
                "It creates a conflict of interest and impairs objectivity/independence, since IT Operations is incented for uptime and "
                "delivery velocity while Security must independently challenge operational risks and enforce controls."
            ),
            "key_takeaways": [
                "The Board holds ultimate accountability; accountability cannot be outsourced.",
                "Steering Committees are the primary vehicle for business-unit alignment.",
                "Legal/regulatory mandates establish a non-negotiable compliance baseline, not the ceiling of security.",
            ],
        },
        {
            "id": "CISM-L03",
            "domain_id": "D1",
            "order_index": 3,
            "title": "Information Security Strategy, Frameworks & Business Cases",
            "subtitle": "Translating executive vision into funded, measurable roadmaps",
            "est_read_min": 14,
            "diagram_type": "GOV_HIERARCHY",
            "body_md": (
                "### Building the Information Security Strategy\n"
                "An **Information Security Strategy** is a multi-year plan describing how the enterprise will move from its **current state** "
                "to its **desired state** of security maturity in alignment with corporate goals. The **FIRST** step in developing a strategy "
                "is understanding the organization's business objectives, mission, and risk appetite.\n\n"
                "### Gap Analysis & Capability Maturity\n"
                "Using CMMI / COBIT Capability Levels (0 Incomplete → 1 Initial → 2 Managed → 3 Defined → 4 Quantitative → 5 Optimizing), "
                "the ISM defines the *target* maturity level—note that **Level 5 is NOT always the goal**! Target maturity must be cost-justified "
                "based on business risk appetite (often Level 3 or 4).\n\n"
                "### Major Governance & Security Frameworks\n"
                "- **COBIT 2019:** Enterprise governance of IT (EGIT); bridges business goals → alignment goals → governance/management objectives.\n"
                "- **ISO/IEC 27001:2022:** Certifiable Information Security Management System (ISMS) standard (Clauses 4–10 + Annex A controls).\n"
                "- **NIST CSF 2.0:** Six functions — **Govern (GV)**, Identify (ID), Protect (PR), Detect (DE), Respond (RS), Recover (RC).\n"
                "- **SABSA & TOGAF:** Enterprise and security architecture frameworks linking business attributes to technical controls.\n\n"
                "### Constructing an Executive Business Case\n"
                "When requesting budget, executives do not care about CVE counts; they require a **Business Case** showing:\n"
                "1. Business problem & strategic alignment\n"
                "2. Alternatives analyzed (including 'do nothing')\n"
                "3. Financial justification (Total Cost of Ownership [TCO], ROI, Net Present Value, ALE reduction)\n"
                "4. Risk reduction & regulatory compliance impact"
            ),
            "exam_callout": (
                "EXAM TRAP: Never pick 'achieve CMMI Level 5 across all security processes.' ISACA tests whether you know the target maturity "
                "level must match the organization's risk appetite and cost-benefit threshold."
            ),
            "checkpoint_q": (
                "What is the MOST important element to include in a business case seeking Board funding for a new identity governance platform?"
            ),
            "checkpoint_a": (
                "Clear alignment with organizational business objectives supported by cost-benefit/ROI analysis showing measurable risk reduction."
            ),
            "key_takeaways": [
                "Strategy defines desired state vs. current state via gap analysis.",
                "Business cases justify funding via strategic alignment, risk reduction, and ROI/TCO.",
                "NIST CSF 2.0 elevated 'Govern (GV)' as the central cross-cutting function.",
            ],
        },
        {
            "id": "CISM-L04",
            "domain_id": "D1",
            "order_index": 4,
            "title": "[2026 ECO] Enterprise Architecture & Security Governance",
            "subtitle": "Embedding security into TOGAF, Zachman, and enterprise blueprints",
            "est_read_min": 15,
            "diagram_type": "EA_SEC_ARCH",
            "body_md": (
                "### Why ISACA Added Enterprise Architecture to Domain 1 in 2026\n"
                "Modern digital enterprises run hybrid cloud, SaaS ecosystems, APIs, and AI pipelines. Bolting security on after projects "
                "launch creates technical debt and catastrophic blind spots. The 2026 CISM Exam Content Outline elevates **Enterprise Architecture (EA)** "
                "inside Domain 1 (expanding D1 from 17% to 18%) so the ISM governs security *into* the enterprise blueprint from inception.\n\n"
                "### The Four Core Enterprise Architecture Domains (TOGAF)\n"
                "1. **Business Architecture:** Strategy, governance, organization, and key business processes.\n"
                "2. **Data Architecture:** Logical and physical data assets, classification, lineage, and data management resources.\n"
                "3. **Application Architecture:** Blueprint of individual applications, APIs, interactions, and business process mapping.\n"
                "4. **Technology Architecture:** Cloud, compute, network, identity, and hardware infrastructure supporting applications.\n\n"
                "### Governance Integration Mechanisms\n"
                "- **Enterprise Architecture Review Board (ARB):** Security must hold a formal voting/advisory seat on the ARB to enforce "
                "security architecture principles before capital is committed.\n"
                "- **TOGAF ADM Integration:** Security governance starts in the **Preliminary Phase** and **Phase A (Architecture Vision)**—not Phase G (Implementation Governance)!\n"
                "- **Zachman Framework:** Provides a 6×6 ontology (What, How, Where, Who, When, Why across Contextual to Functioning Enterprise) "
                "ensuring complete traceability of security requirements.\n"
                "- **EA Principles:** Standardize reusable building blocks (e.g., 'Single Enterprise IdP', 'Zero Trust Default', 'Data Residency by Design') "
                "to reduce complexity, cost, and shadow IT."
            ),
            "exam_callout": (
                "2026 ECO HIGH-YIELD: Expect questions asking WHEN security should engage Enterprise Architecture (Answer: at the earliest "
                "vision/conceptual stage—never after vendor procurement) and WHY EA matters to governance (Answer: ensures systemic alignment, "
                "reduces complexity/duplication, and embeds security-by-design across Business, Data, Application, and Technology layers)."
            ),
            "checkpoint_q": (
                "During an enterprise ERP cloud transformation, when is the MOST effective time for the ISM to integrate security requirements "
                "into the Enterprise Architecture?"
            ),
            "checkpoint_a": (
                "During the Architecture Vision / conceptual planning phase (before solution selection or procurement), via the Enterprise Architecture Review Board."
            ),
            "key_takeaways": [
                "EA aligns Business, Data, Application, and Technology domains with corporate strategy.",
                "Security participation on the Architecture Review Board (ARB) prevents costly retrofits.",
                "Standardized enterprise architecture directly shrinks attack surface and lowers TCO.",
            ],
        },
        {
            "id": "CISM-L05",
            "domain_id": "D2",
            "order_index": 5,
            "title": "Threats, Vulnerabilities, Control Deficiencies & Asset Valuation",
            "subtitle": "Foundations of accurate risk identification in a shifting threat landscape",
            "est_read_min": 13,
            "diagram_type": "RISK_LIFECYCLE",
            "body_md": (
                "### The Risk Equation\n"
                "Risk exists where a **Threat** exploits a **Vulnerability** (or control deficiency) against a valuable **Asset**, "
                "creating adverse **Business Impact**: `Risk = Likelihood × Impact`.\n\n"
                "### Asset Identification & Valuation\n"
                "You cannot protect what you do not know exists. Before performing a risk assessment, the organization must maintain an "
                "**Asset Inventory** and determine **Asset Value**—including not only replacement cost, but also confidentiality/integrity/availability "
                "sensitivity, regulatory fines, intellectual property value, and reputational harm. **Business/Data Owners** (not IT) determine asset value and classification.\n\n"
                "### Emerging Threats & Control Deficiencies\n"
                "- **Emerging Threats:** Generative AI data leakage, deepfake executive impersonation, supply-chain dependency poisoning, "
                "ransomware double/triple extortion, API abuse, and quantum harvest-now-decrypt-later risks.\n"
                "- **Vulnerability vs. Control Deficiency:** A vulnerability is a technical or process flaw; a control deficiency is an absent, "
                "poorly designed, or inconsistently operating safeguard (e.g., access reviews exist in policy but are skipped for 9 months).\n"
                "- **Risk Aggregation & Propagation:** Multiple 'Low' risks on shared infrastructure (e.g., an Identity Provider or common cloud VPC) "
                "can aggregate into a 'Critical' enterprise exposure."
            ),
            "exam_callout": (
                "DISTINCTION CHECK: Risk Aggregation = multiple smaller risks combining on the same asset/process to exceed risk appetite. "
                "Risk Propagation (Cascading Risk) = a failure in one interconnected system or vendor triggering downstream failures across business units."
            ),
            "checkpoint_q": (
                "Who is BEST suited to determine the criticality and classification value of customer financial records?"
            ),
            "checkpoint_a": (
                "The Business / Data Owner (the senior business executive accountable for those records), NOT the IT administrator or Information Security Manager."
            ),
            "key_takeaways": [
                "Asset inventory and business valuation precede risk assessment.",
                "Data/business owners assign classification and value; IT custodians implement technical controls.",
                "Watch for risk aggregation across shared platforms and third-party dependencies.",
            ],
        },
        {
            "id": "CISM-L06",
            "domain_id": "D2",
            "order_index": 6,
            "title": "Risk Assessment Methodologies & Quantitative Risk Math",
            "subtitle": "Qualitative vs. Quantitative analysis, SLE/EF/ARO/ALE, and Safeguard Value",
            "est_read_min": 15,
            "diagram_type": "RISK_LIFECYCLE",
            "body_md": (
                "### Qualitative vs. Quantitative Risk Assessment\n"
                "- **Qualitative:** Uses descriptive scales (High/Medium/Low, 1–5 heat maps), expert judgment, Delphi method, and scenarios. "
                "**Pros:** Fast, captures intangible reputational damage, low data overhead. **Cons:** Subjective, difficult to perform precise ROI.\n"
                "- **Quantitative:** Uses objective monetary figures and statistical probabilities (e.g., FAIR, Monte Carlo, ALE). "
                "**Pros:** Directly supports executive cost-benefit / ROI decisions. **Cons:** Time-consuming, requires reliable historical data.\n"
                "- **Semi-Quantitative (Hybrid):** Most organizations use qualitative triage first to filter critical risks, then apply quantitative analysis to high-exposure assets.\n\n"
                "### Must-Memorize Quantitative Formulas\n"
                "- **Single Loss Expectancy (SLE):** `SLE = Asset Value (AV) × Exposure Factor (EF)`\n"
                "- **Annualized Loss Expectancy (ALE):** `ALE = SLE × Annualized Rate of Occurrence (ARO)`\n"
                "- **Value of Safeguard (Annual Net Benefit):** `Net Value = (ALE_before − ALE_after) − Annual Cost of Safeguard (ACS)`\n"
                "- **Cost-Benefit Rule:** Implement the control ONLY if `(ALE_before − ALE_after) > ACS` (unless legally/regulatorily mandated or protecting human life).\n\n"
                "### Inherent vs. Residual Risk & Appetite vs. Tolerance\n"
                "- **Inherent Risk:** Raw risk level before any controls are applied.\n"
                "- **Residual Risk:** Risk remaining *after* controls are implemented. Must be at or below risk appetite—or formally accepted by senior management.\n"
                "- **Risk Appetite:** Broad executive boundary of how much risk the organization is willing to pursue/retain to achieve objectives.\n"
                "- **Risk Tolerance:** Specific, measurable acceptable deviation/variance around risk appetite thresholds (often monitored via KRIs)."
            ),
            "exam_callout": (
                "FORMULA CHECK: Example — Asset Value = $2,000,000; Exposure Factor = 25% (0.25); ARO = 0.5 (once every 2 years). "
                "SLE = $2,000,000 × 0.25 = $500,000. ALE = $500,000 × 0.5 = $250,000/yr. A control costing $300,000/yr is NOT cost-effective!"
            ),
            "checkpoint_q": (
                "An asset worth $400,000 has an Exposure Factor of 50% and an expected occurrence of once every 4 years (ARO = 0.25). "
                "What is the maximum annual cost justified for a safeguard that completely eliminates this risk?"
            ),
            "checkpoint_a": (
                "$50,000 per year (SLE = $400,000 × 0.50 = $200,000; ALE = $200,000 × 0.25 = $50,000)."
            ),
            "key_takeaways": [
                "SLE = AV × EF; ALE = SLE × ARO.",
                "Qualitative is fast and captures intangibles; Quantitative enables precise ROI.",
                "Risk Appetite is strategic willingness; Risk Tolerance is measurable acceptable variance.",
            ],
        },
        {
            "id": "CISM-L07",
            "domain_id": "D2",
            "order_index": 7,
            "title": "Risk Treatment, Risk Ownership & KRI/KPI/KGI Reporting",
            "subtitle": "The 4 Ts, Risk Registers, Risk Acceptance governance, and early-warning KRIs",
            "est_read_min": 14,
            "diagram_type": "RISK_LIFECYCLE",
            "body_md": (
                "### The Four Risk Treatment Options\n"
                "1. **Mitigate (Reduce):** Implement controls to lower likelihood and/or impact to an acceptable level.\n"
                "2. **Avoid (Terminate):** Discontinue the business activity, decommission the legacy system, or exit the risky market.\n"
                "3. **Transfer (Share):** Shift financial impact via cyber insurance, contractual indemnification, or outsourcing. "
                "**CRITICAL:** You can transfer financial loss or operational execution, NEVER ultimate legal accountability or reputational damage!\n"
                "4. **Accept (Retain):** Consciously accept the risk when it falls within risk appetite or when mitigation cost exceeds impact. "
                "Must be **formally documented, time-bound, periodically reviewed, and signed by the accountable Risk Owner / Senior Management**.\n\n"
                "### Risk Ownership & The Risk Register\n"
                "Every entry in the **Risk Register** must have a named **Risk Owner**—a senior business executive with both authority and budget "
                "to treat or accept the risk. The ISM maintains the risk register and advises on controls, but **NEVER signs off on business risk acceptance**.\n\n"
                "### Metrics Hierarchy: KGI vs. KPI vs. KRI\n"
                "- **Key Goal Indicator (KGI):** *Lagging* measure confirming whether a business/security objective was achieved (e.g., 'Zero material audit findings', '99.95% uptime achieved').\n"
                "- **Key Performance Indicator (KPI):** Measures *how well* a security process or control is operating (e.g., 'Mean Time to Patch = 8 days', '96% phishing training completion').\n"
                "- **Key Risk Indicator (KRI):** *Leading / early-warning* indicator signaling that risk exposure is approaching or exceeding risk tolerance (e.g., '18% increase in unpatched critical internet-facing assets', 'spike in privileged failed logins')."
            ),
            "exam_callout": (
                "HIGH-FREQUENCY EXAM TRAP: Cyber insurance does NOT transfer accountability or eliminate reputational damage—it only transfers "
                "financial impact. Likewise, an ISM NEVER accepts risk on behalf of a business unit; only senior management/the Risk Owner can."
            ),
            "checkpoint_q": (
                "Which metric type provides executive leadership with an early warning that risk exposure is trending toward an unacceptable threshold?"
            ),
            "checkpoint_a": (
                "Key Risk Indicator (KRI) — a leading indicator calibrated to trigger management action before risk tolerance is breached."
            ),
            "key_takeaways": [
                "Transferring risk shares financial burden, never accountability.",
                "Risk acceptance must be formal, documented, time-bound, and signed by the business Risk Owner.",
                "KRIs are early-warning risk signals; KPIs measure process efficiency; KGIs verify goal achievement.",
            ],
        },
        {
            "id": "CISM-L08",
            "domain_id": "D3",
            "order_index": 8,
            "title": "Security Program Charter, Resources & The Policy Hierarchy",
            "subtitle": "Turning strategy into funded execution through Policies, Standards, Procedures, and Guidelines",
            "est_read_min": 14,
            "diagram_type": "GOV_HIERARCHY",
            "body_md": (
                "### Information Security Program Charter & Roadmap\n"
                "The **Information Security Program** operationalizes the security strategy across people, processes, and technology. "
                "A formal **Program Charter** approved by senior management grants the ISM authority, scope, mandate, and resource governance.\n\n"
                "### The Four-Tier Governance Document Hierarchy\n"
                "1. **Policies (Mandatory, High-Level, Rarely Changed):** Express senior management's strategic intent and expectations "
                "(e.g., 'All sensitive customer data must be protected in transit and at rest'). Approved by Senior Management/Board.\n"
                "2. **Standards (Mandatory, Specific, Measurable):** Translate policies into enforceable technical or operational requirements "
                "(e.g., 'Use AES-256 for data at rest and TLS 1.3 for data in transit'). Ensure uniformity and auditability.\n"
                "3. **Procedures / SOPs (Mandatory, Step-by-Step):** Detailed operational instructions on *how* to execute a task to meet standards "
                "(e.g., 'Step-by-step firewall change approval runbook'). Owned by operational teams; updated frequently.\n"
                "4. **Guidelines (Optional / Recommended):** Best-practice advice offering flexibility when no strict standard applies "
                "(e.g., 'Recommended passphrase creation tips').\n\n"
                "### Policy Exception Process\n"
                "When a business unit cannot comply with a policy or standard, never grant an informal verbal waiver. Require a **formal Exception Request** "
                "including: business justification, risk assessment, **compensating controls**, defined **expiration date**, and **Risk Owner sign-off**."
            ),
            "exam_callout": (
                "CLASSIC CISM QUESTION: Why should technical specifications (like 'AES-256' or '14-character passwords') be placed in "
                "Standards rather than Policies? Because Policies should remain high-level, technology-agnostic, and stable, whereas Standards "
                "can be updated quickly as technology evolves without requiring full Board re-approval."
            ),
            "checkpoint_q": (
                "Which document type in the ISACA governance hierarchy is optional and provides flexible best-practice recommendations?"
            ),
            "checkpoint_a": (
                "Guidelines (Policies, Standards, and Procedures are mandatory; Guidelines are advisory/optional)."
            ),
            "key_takeaways": [
                "Policies = management intent; Standards = mandatory specifics; Procedures = step-by-step; Guidelines = optional advice.",
                "Every policy exception requires risk assessment, compensating controls, expiration date, and Risk Owner approval.",
                "Security Program Charter establishes authority, scope, and executive backing.",
            ],
        },
        {
            "id": "CISM-L09",
            "domain_id": "D3",
            "order_index": 9,
            "title": "[2026 ECO] Information Security Architecture (SABSA & Zero Trust)",
            "subtitle": "Designing resilient, business-driven security architectures across hybrid enterprises",
            "est_read_min": 16,
            "diagram_type": "EA_SEC_ARCH",
            "body_md": (
                "### The 2026 Domain 3 Elevation: Information Security Architecture\n"
                "In the 2026 CISM ECO, **Information Security Architecture** is elevated inside Domain 3 (33% weight) to bridge "
                "Domain 1's Enterprise Architecture with Domain 3's security controls. Security Architecture ensures controls are not isolated "
                "point products, but cohesive, reusable patterns traceable directly to business requirements.\n\n"
                "### SABSA (Sherwood Applied Business Security Architecture)\n"
                "SABSA is the premier business-driven security architecture methodology using a **6-layer traceability model**:\n"
                "1. **Contextual Security Architecture** (Business view — what assets & business drivers matter?)\n"
                "2. **Conceptual Security Architecture** (Architect's view — business attributes, trust models, control objectives)\n"
                "3. **Logical Security Architecture** (Designer's view — security services: IAM, encryption, segmentation, logging)\n"
                "4. **Physical Security Architecture** (Builder's view — specific platforms, cryptographic algorithms, cloud constructs)\n"
                "5. **Component Security Architecture** (Tradesman's view — vendor products, SDKs, hardware modules)\n"
                "6. **Operational Security Architecture** (Service Manager's view — continuous operations, SOC, patching, assurance)\n\n"
                "### Zero Trust Architecture (NIST SP 800-207)\n"
                "Zero Trust replaces obsolete castle-and-moat perimeter assumptions with:\n"
                "- **Never trust, always verify:** Every access request is dynamically authenticated and authorized per session.\n"
                "- **Policy Engine (PE) + Policy Administrator (PA) + Policy Enforcement Point (PEP):** Decoupled control plane and data plane.\n"
                "- **Microsegmentation & Least Privilege:** Limits blast radius and lateral movement.\n\n"
                "### Defense-in-Depth & Secure-by-Design\n"
                "Layer complementary controls (Identity → Endpoint → Network → Application → Data) so no single control failure causes catastrophic breach. "
                "Embed security architecture reviews into the **SDLC / DevSecOps** pipeline and cloud landing zones."
            ),
            "exam_callout": (
                "2026 ECO DISTINCTION: Domain 1 tests **Enterprise Architecture** (how security aligns with overall corporate Business/Data/App/Tech blueprints). "
                "Domain 3 tests **Information Security Architecture** (how security reference architectures, SABSA layers, Zero Trust, and defense-in-depth "
                "are designed, standardized, and enforced inside the Security Program)."
            ),
            "checkpoint_q": (
                "In SABSA, what ensures that every technical security component can be justified to executive leadership?"
            ),
            "checkpoint_a": (
                "Two-way vertical traceability from the Contextual/Conceptual business attribute layers all the way down to Physical/Component controls."
            ),
            "key_takeaways": [
                "SABSA links business attributes directly to security architecture layers.",
                "Zero Trust (NIST SP 800-207) enforces explicit verification, least privilege, and microsegmentation.",
                "Reference architectures eliminate ad-hoc point solutions and reduce program complexity.",
            ],
        },
        {
            "id": "CISM-L10",
            "domain_id": "D3",
            "order_index": 10,
            "title": "Asset Classification, Control Design, Testing & Awareness",
            "subtitle": "Right-sizing protection through classification, defense layers, and human behavior",
            "est_read_min": 14,
            "diagram_type": "GOV_HIERARCHY",
            "body_md": (
                "### Information Asset Classification\n"
                "Classification (e.g., Public, Internal, Confidential, Restricted/Top Secret) exists to ensure **cost-effective, commensurate protection**—preventing "
                "both under-protection of crown jewels and expensive over-protection of public data. **Data Owners** classify assets; **Custodians** "
                "apply labels, DLP, encryption, and retention schedules across the full data lifecycle (Create → Store → Use → Share → Archive → Destroy).\n\n"
                "### Control Categories & Types\n"
                "- **By Nature:** Administrative (policies, background checks, separation of duties), Technical/Logical (MFA, RBAC, SIEM, encryption), Physical (mantraps, locks, CCTV).\n"
                "- **By Function:**\n"
                "  - **Preventive:** Stops an event before it occurs (MFA, firewall deny rules, SoD).\n"
                "  - **Detective:** Identifies an event during or after occurrence (IDS, SIEM alerts, audit logs, reconciliations).\n"
                "  - **Corrective:** Restores systems or fixes flaws after detection (patching, restoring backups, revoking accounts).\n"
                "  - **Deterrent:** Discourages malicious action (warning banners, visible guards, disciplinary policy).\n"
                "  - **Compensating:** Alternative control offsetting a primary control that cannot be implemented (e.g., virtual patching/WAF + network isolation for an unpatchable legacy medical device).\n\n"
                "### Control Effectiveness Testing & Security Awareness\n"
                "- Measure both **Design Effectiveness** (does the control address the risk on paper?) and **Operating Effectiveness** (does it consistently work in practice via red-teaming, pen testing, BAS, continuous monitoring?).\n"
                "- **Security Awareness** must be **role-based**, continuous, and tailored to job function (executives = BEC/whaling; developers = secure coding; finance = wire fraud), measured by behavioral metrics (phishing report rate vs. click rate), not mere attendance."
            ),
            "exam_callout": (
                "EXAM FAVORITE: If a critical legacy system cannot be patched due to vendor EOL or uptime rules, the BEST CISM answer is "
                "implementing **compensating controls** (network segmentation, WAF/virtual patching, heightened monitoring) and obtaining formal "
                "Risk Owner approval for the residual risk."
            ),
            "checkpoint_q": (
                "What is the BEST metric to measure the effectiveness of an organization's security awareness program?"
            ),
            "checkpoint_a": (
                "Measurable reduction in human-error security incidents and improved positive behaviors (e.g., higher suspicious-email reporting rates and lower phishing click rates), rather than training completion percentages alone."
            ),
            "key_takeaways": [
                "Classification prevents both under-protection and wasteful over-protection.",
                "Compensating controls mitigate risk when primary controls are infeasible.",
                "Awareness effectiveness is measured by behavioral change, not attendance checklists.",
            ],
        },
        {
            "id": "CISM-L11",
            "domain_id": "D3",
            "order_index": 11,
            "title": "Third-Party, Fourth-Party & Nth-Party Supply Chain Governance",
            "subtitle": "Due diligence, SLAs, Right-to-Audit, SOC 2 Type II, and vendor exit strategies",
            "est_read_min": 14,
            "diagram_type": "NTH_PARTY_RISK",
            "body_md": (
                "### Accountability Never Transfers to a Vendor\n"
                "Organizations can outsource IT operations, cloud hosting, or payment processing—but **legal, regulatory, and brand accountability "
                "remain 100% with the contracting organization**. Third-party risk management (TPRM) spans the entire vendor lifecycle: "
                "Selection/Due Diligence → Contracting → Onboarding → Continuous Monitoring → Offboarding/Termination.\n\n"
                "### Essential Contractual Security Clauses\n"
                "Before signing a vendor contract, the ISM ensures inclusion of:\n"
                "- **Right-to-Audit** (or mandatory independent assurance such as **SOC 2 Type II** / ISO 27001 certification)\n"
                "- **Breach Notification SLAs** (e.g., 24-hour notification so the enterprise can meet 72-hour GDPR/regulatory clocks)\n"
                "- **Data Ownership, Residency & Sanitization** upon contract termination\n"
                "- **Subcontractor / Fourth-Party Approval & Flow-Down Clauses:** Vendor must disclose sub-processors and bind them to equal or stricter security controls.\n\n"
                "### SOC Report Mastery for CISM\n"
                "- **SOC 1:** Internal controls over financial reporting (ICFR).\n"
                "- **SOC 2:** Trust Services Criteria (Security, Availability, Processing Integrity, Confidentiality, Privacy) — **most relevant for SaaS/cloud security**.\n"
                "- **Type I vs. Type II:** Type I evaluates control *design* at a single point in time; **Type II** evaluates both design AND *operating effectiveness* over a period (typically 6–12 months). Always prefer **SOC 2 Type II**.\n\n"
                "### Nth-Party & Concentration Risk\n"
                "Fourth- and nth-party risks arise when multiple critical vendors depend on the same underlying cloud provider, DNS host, or open-source library (SBOM visibility). Maintain documented **Exit Strategies** and data portability plans before lock-in occurs."
            ),
            "exam_callout": (
                "EXAM GOLD: When asked how to obtain the GREATEST assurance over a SaaS provider's ongoing security controls, choose "
                "reviewing an independent **SOC 2 Type II** report (or exercising contractual Right-to-Audit) over self-assessed vendor questionnaires."
            ),
            "checkpoint_q": (
                "Why is a SOC 2 Type II report significantly more valuable to an Information Security Manager than a SOC 2 Type I report?"
            ),
            "checkpoint_a": (
                "SOC 2 Type II verifies that security controls actually operated effectively over an extended observation window (e.g., 6–12 months), whereas Type I only checks control design at a single snapshot date."
            ),
            "key_takeaways": [
                "You can outsource execution, NEVER accountability.",
                "Contracts must embed Right-to-Audit, breach notification SLAs, fourth-party flow-downs, and exit data destruction.",
                "SOC 2 Type II proves operating effectiveness over time.",
            ],
        },
        {
            "id": "CISM-L12",
            "domain_id": "D3",
            "order_index": 12,
            "title": "Security Program Metrics, Dashboards & Executive Reporting",
            "subtitle": "Aligning technical telemetry with Board-level decision intelligence",
            "est_read_min": 12,
            "diagram_type": "GOV_HIERARCHY",
            "body_md": (
                "### SMART Metrics & Audience Tailoring\n"
                "Security metrics must be **SMART** (Specific, Measurable, Achievable, Relevant, Time-bound) and tailored to the audience:\n"
                "- **Board / Executive Committee:** Strategic risk posture, KRI trends vs. risk appetite, regulatory compliance status, ROI of security investments, top enterprise risk scenarios.\n"
                "- **Business Unit Leaders:** Application-specific risk scores, overdue exceptions, BIA/RTO readiness, vendor risk ratings.\n"
                "- **Security Operations / IT:** MTTD, MTTR, patch compliance SLAs, vulnerability aging, SIEM alert false-positive rate.\n\n"
                "### Avoiding Vanity Metrics\n"
                "Reporting '2.4 million firewall packets blocked this month' to the Board is a classic **vanity metric**—it creates noise without "
                "informing business decisions. Instead, report actionable trends tied to business risk: 'Critical internet-facing vulnerabilities open >15 days "
                "dropped from 14% to 2%, moving exposure within Board risk tolerance.'\n\n"
                "### Balanced Scorecard for Information Security\n"
                "Adapted from Kaplan & Norton and COBIT 2019, a Security Balanced Scorecard tracks four perspectives:\n"
                "1. **Financial / Value Delivery** (cost of controls vs. loss reduction)\n"
                "2. **Stakeholder / Customer** (business enablement, customer trust, audit outcomes)\n"
                "3. **Internal Process** (incident response SLAs, architecture review compliance)\n"
                "4. **Learning & Growth** (staff retention, certifications, automation maturity)"
            ),
            "exam_callout": (
                "EXAM RULE: The MOST important characteristic of security metrics presented to senior management is that they are "
                "aligned with business objectives and support informed risk-based decision-making."
            ),
            "checkpoint_q": (
                "A CISO presents raw IDS alert counts and firewall block totals to the Board of Directors, who struggle to see the value of the security budget. What is the BEST corrective action?"
            ),
            "checkpoint_a": (
                "Redesign executive reporting around business-aligned KGIs, KPIs, and KRIs that link security posture directly to enterprise risk appetite and strategic goals."
            ),
            "key_takeaways": [
                "Tailor metrics to the audience; eliminate raw technical vanity counts in Board packs.",
                "Metrics must drive decisions and show trend lines against thresholds.",
                "Use Balanced Scorecards to prevent over-indexing purely on technical operations.",
            ],
        },
        {
            "id": "CISM-L13",
            "domain_id": "D4",
            "order_index": 13,
            "title": "Incident Management Readiness, Governance & Triage",
            "subtitle": "Event vs. Incident, IRP charter, CSIRT structure, and severity classification",
            "est_read_min": 14,
            "diagram_type": "INCIDENT_LIFECYCLE",
            "body_md": (
                "### Event vs. Adverse Event vs. Security Incident\n"
                "- **Event:** Any observable occurrence in a system or network (e.g., user login, firewall allow).\n"
                "- **Adverse Event:** An event with negative consequence (e.g., disk full, unauthorized scan).\n"
                "- **Information Security Incident:** A violation or imminent threat of violation of security policies, acceptable use, or standard security practices impacting CIA.\n\n"
                "### Incident Response Readiness & Authority\n"
                "The **PRIMARY goal** of Incident Management is to minimize business impact and restore normal operations quickly while preserving "
                "evidence and meeting legal obligations. **Human life and safety ALWAYS take absolute precedence over assets, data, or uptime.**\n\n"
                "### CSIRT Operating Models\n"
                "- **Centralized:** Single team handles all incidents across the enterprise (best for consistent governance in unified orgs).\n"
                "- **Distributed:** Regional/business-unit teams handle local incidents (best for large, geographically/culturally diverse global enterprises).\n"
                "- **Coordinating:** Central advisory team sets standards and coordinates autonomous regional CSIRTs.\n\n"
                "### Classification, Triage & Escalation\n"
                "Clear severity classification criteria (P1 Critical → P4 Low) based on **business impact, data sensitivity, and scope** prevent both "
                "alert fatigue and delayed escalation. Pre-approved **delegation of authority** in the IRP empowers the Incident Commander to execute "
                "emergency containment (e.g., isolating a subnet) without waiting hours for executive sign-off."
            ),
            "exam_callout": (
                "FIRST-STEP RULE IN INCIDENTS: When a potential incident is reported, the FIRST step is **Verification / Triage & Classification** "
                "(confirming it is a genuine incident and assessing severity/scope) BEFORE invoking full crisis escalation or public notification. "
                "Once confirmed as an active spreading attack (e.g., ransomware), immediate **Containment** takes priority."
            ),
            "checkpoint_q": (
                "Why must an Incident Response Plan include pre-authorized containment authority?"
            ),
            "checkpoint_a": (
                "To enable rapid isolation of compromised systems during an active breach without bureaucratic delays that allow lateral movement and catastrophic business impact."
            ),
            "key_takeaways": [
                "Human safety ALWAYS outranks data, systems, and business continuity.",
                "Triage and classification prioritize response by business impact, not technical curiosity.",
                "Pre-authorized escalation and containment authority eliminate crisis bottlenecks.",
            ],
        },
        {
            "id": "CISM-L14",
            "domain_id": "D4",
            "order_index": 14,
            "title": "BIA-to-BCP/DRP Alignment & Recovery Metrics Mastery",
            "subtitle": "MTD, RTO, RPO, WRT, SDO, and selecting cost-effective alternate recovery sites",
            "est_read_min": 16,
            "diagram_type": "BIA_RTO_RPO_MTD",
            "body_md": (
                "### Business Impact Analysis (BIA) Comes FIRST\n"
                "You CANNOT build an effective Business Continuity Plan (BCP) or Disaster Recovery Plan (DRP) without first completing a **BIA** "
                "(ISO 22301 / NIST SP 800-34). The BIA identifies critical business processes, upstream/downstream dependencies, financial and operational "
                "impacts over time, and derives recovery targets.\n\n"
                "### The Golden Recovery Metrics Equation\n"
                "- **MTD / MTPD (Maximum Tolerable Downtime / Period of Disruption):** Absolute longest time a business process can be down before suffering irreversible harm or existential failure.\n"
                "- **RTO (Recovery Time Objective):** Target time to restore IT infrastructure/systems after disruption.\n"
                "- **WRT (Work Recovery Time):** Time needed to verify system integrity, recover/re-enter lost transactions, and resume normal business operations *after* IT systems are back online.\n"
                "- **GOLDEN CONSTRAINT:** `RTO + WRT <= MTD` (Always! If RTO + WRT exceeds MTD, the recovery architecture fails business survival requirements.)\n"
                "- **RPO (Recovery Point Objective):** Maximum acceptable data loss measured backward in time (dictates backup/replication frequency: e.g., RPO = 15 min requires continuous/15-min replication, NOT nightly tape backups).\n"
                "- **SDO (Service Delivery Objective):** Minimum acceptable level of service during alternate/degraded operating mode.\n\n"
                "### Alternate Recovery Site Selection\n"
                "- **Hot Site / Active-Active Cloud:** Fully configured, live/near-real-time data sync. Lowest RTO/RPO (minutes); highest cost.\n"
                "- **Warm Site:** Hardware and connectivity present, requires data restoration & app spin-up. Moderate RTO (hours–days); moderate cost.\n"
                "- **Cold Site:** Empty facility with power/HVAC/floor space only. Highest RTO (days–weeks); lowest fixed cost.\n"
                "- **Reciprocal Agreement:** Mutual hosting pact with peer firm — low cost, **HIGH risk** (hard to enforce, incompatible configs, both impacted by regional disaster)."
            ),
            "exam_callout": (
                "MATH & LOGIC TRAP: If a BIA sets MTD = 8 hours and WRT = 2 hours, the MAXIMUM allowable RTO is 6 hours (`RTO <= MTD - WRT`). "
                "Also remember: shorter RTO/RPO ALWAYS costs exponentially more—never select a Hot Site when the BIA shows a 72-hour MTD!"
            ),
            "checkpoint_q": (
                "A critical trading platform has a Maximum Tolerable Downtime (MTD) of 4 hours and requires 1 hour for data verification and business resumption (WRT). What is the maximum permissible RTO?"
            ),
            "checkpoint_a": (
                "3 hours (since RTO + WRT must be less than or equal to MTD: 3h + 1h <= 4h)."
            ),
            "key_takeaways": [
                "BIA is the mandatory foundation for BCP and DRP—it determines MTD, RTO, and RPO.",
                "RTO + WRT must ALWAYS be <= MTD.",
                "RPO drives backup/replication cadence; RTO drives recovery site tier (Hot/Warm/Cold).",
            ],
        },
        {
            "id": "CISM-L15",
            "domain_id": "D4",
            "order_index": 15,
            "title": "BCP, DRP & IRP Testing Escalation Ladder",
            "subtitle": "Validating resilience from Checklist to Full Interruption without breaking production",
            "est_read_min": 13,
            "diagram_type": "INCIDENT_LIFECYCLE",
            "body_md": (
                "### An Untested Plan Is Worse Than No Plan\n"
                "A DRP or IRP sitting untouched on a share drive creates false executive confidence. Testing validates plan accuracy, trains personnel, "
                "reveals hidden dependencies, and verifies RTO/RPO achievability. Plans MUST be tested periodically (at least annually) AND after **major "
                "organizational, architectural, or system changes**.\n\n"
                "### The Six-Level Testing Escalation Ladder (Lowest → Highest Realism & Disruption)\n"
                "1. **Checklist / Desk Check:** Individual stakeholders review copies of the plan to verify contact lists, roles, and steps. (Zero disruption, lowest assurance.)\n"
                "2. **Structured Walkthrough:** Team meets together to step line-by-line through the plan to spot gaps and conflicts.\n"
                "3. **Tabletop Exercise (TTX):** Discussion-based scenario simulation led by a facilitator; executives and responders talk through decisions under pressure. (**BEST** cost-effective test for executive decision-making and cross-functional coordination.)\n"
                "4. **Simulation Test:** Hands-on execution of response procedures using realistic simulated injects/alerts without halting live production.\n"
                "5. **Parallel Test:** Alternate recovery site is brought fully online and processes live or mirrored production workloads *simultaneously* alongside the primary site. (**BEST** technical proof of DR capability without disrupting primary production!)\n"
                "6. **Full Interruption Test:** Primary production site is intentionally shut down and traffic fails over completely to the recovery site. (Highest realism, **HIGHEST operational risk**—never perform first; requires senior management approval and prior parallel-test success.)"
            ),
            "exam_callout": (
                "EXAM GOLD: When asked for the MOST thorough test that does NOT disrupt primary production operations, ALWAYS choose **Parallel Test**. "
                "When asked for the BEST low-cost way to validate executive crisis roles and decision flows, choose **Tabletop Exercise**."
            ),
            "checkpoint_q": (
                "Which disaster recovery test validates actual transaction processing at the alternate site while avoiding interruption to live primary production?"
            ),
            "checkpoint_a": (
                "A Parallel Test — both primary and recovery sites process workloads concurrently so output can be compared without risking primary production outage."
            ),
            "key_takeaways": [
                "Progress sequentially up the test ladder—never jump straight to Full Interruption.",
                "Parallel testing gives maximum technical validation with zero primary site shutdown.",
                "Retest plans immediately after major IT architecture or business process changes.",
            ],
        },
        {
            "id": "CISM-L16",
            "domain_id": "D4",
            "order_index": 16,
            "title": "Forensics, Containment, Crisis Comms & Post-Incident Review",
            "subtitle": "Chain of custody, NIST SP 800-61 lifecycle, legal hold, and systemic remediation",
            "est_read_min": 15,
            "diagram_type": "INCIDENT_LIFECYCLE",
            "body_md": (
                "### Incident Response Lifecycle (NIST SP 800-61 / ISACA)\n"
                "1. **Preparation:** IRP, playbooks, tooling, retainers, legal counsel alignment, training.\n"
                "2. **Detection & Analysis (Triage):** Confirm incident, determine scope, assign severity, preserve initial volatile data.\n"
                "3. **Containment:** Stop the bleeding (network isolation, credential revocation, block IOCs) while balancing **evidence preservation vs. business impact**.\n"
                "4. **Eradication:** Remove root cause (malware, persistence, rogue accounts, unpatched vulnerability)—NEVER jump straight to recovery without eradicating root cause!\n"
                "5. **Recovery:** Rebuild from trusted images, restore clean backups, validate integrity, heighten monitoring.\n"
                "6. **Post-Incident Review (Lessons Learned):** Root Cause Analysis (RCA), timeline review, control gap remediation, IRP/policy updates.\n\n"
                "### Digital Forensics & Chain of Custody\n"
                "If legal prosecution, regulatory inquiry, or disciplinary termination is possible:\n"
                "- Follow **Order of Volatility (RFC 3227):** CPU registers/cache → RAM/running processes/network state → swap/temp → disk → remote logs → archival backups. **Never power off a compromised host before capturing volatile memory** if forensic preservation is prioritized!\n"
                "- Work strictly on **bit-stream forensic copies** verified with cryptographic hashes (SHA-256); never analyze the original evidence drive.\n"
                "- Maintain unbroken **Chain of Custody** (who collected, when, where, how stored, every transfer).\n\n"
                "### Crisis Communications & Post-Incident Review\n"
                "- **Pre-designated Spokesperson** (typically Corporate Communications + Legal Counsel) handles all external media/regulator messaging; technical staff NEVER speak directly to the press.\n"
                "- Involve **Legal Counsel early** to protect attorney-client privilege and manage breach notification clocks (e.g., GDPR 72 hours).\n"
                "- **Post-Incident Review (PIR)** is conducted promptly (typically within 1–2 weeks while memories are fresh) and focuses on **process and control improvement, NOT blaming individuals**."
            ),
            "exam_callout": (
                "CLASSIC FORENSIC TRAP: 'Unplug the power cord immediately' destroys volatile RAM evidence (encryption keys, in-memory malware, C2 sockets). "
                "Instead, isolate network connectivity (disable switch port / EDR network containment) and capture a live memory image before powering down."
            ),
            "checkpoint_q": (
                "What is the PRIMARY objective of conducting a Post-Incident Review (PIR) after a major security breach?"
            ),
            "checkpoint_a": (
                "To identify root causes, document lessons learned, and improve controls, detection capabilities, and the Incident Response Plan to prevent recurrence."
            ),
            "key_takeaways": [
                "Follow Order of Volatility and maintain strict Chain of Custody for legal admissibility.",
                "Never recover systems before eradicating root cause and persistence mechanisms.",
                "Route external crisis communications exclusively through Legal and designated Corporate Comms.",
            ],
        },
    ]



def _build_questions_d1() -> list[dict[str, Any]]:
    """Domain 1: Information Security Governance (25 questions = 17.9% of 140, matching 18% 2026 ECO)."""
    return [
        {
            "id": "CISM-D1-001",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A newly hired Information Security Manager (ISM) is tasked with developing an enterprise-wide "
                "information security strategy from scratch. Which of the following should the ISM do FIRST?"
            ),
            "options": [
                "Conduct an external penetration test against all internet-facing assets.",
                "Align with senior leadership to understand business goals, objectives, and risk appetite.",
                "Select and adopt ISO/IEC 27001 Annex A controls across all business units.",
                "Draft detailed technical hardening standards for cloud and endpoint infrastructure.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "An information security strategy exists exclusively to enable business objectives within the "
                "organization's risk appetite. Understanding business goals and risk appetite is always the FIRST "
                "step before selecting frameworks, testing controls, or authoring standards."
            ),
            "distractor_analysis": {
                "0": "Technician trap: penetration testing assesses technical vulnerabilities before strategic scope or business alignment exists.",
                "2": "Premature framework selection: choosing a control catalog without understanding business drivers risks over- or under-securing.",
                "3": "Operational/tactical activity that belongs in Domain 3 after strategy and high-level policies are approved.",
            },
            "official_citation": "ISACA CISM 2026 ECO Task 1.1; ISACA CISM Review Manual (Ch. 1 — Security Strategy Development)",
            "community_trap_warning": (
                "Community exam forums frequently pick 'Conduct a gap assessment / ISO 27001 mapping' or 'Run a pen test' first. "
                "ISACA always requires understanding business objectives and risk appetite BEFORE any assessment or framework selection."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D1", "FIRST", "strategy", "business-alignment"],
        },
        {
            "id": "CISM-D1-002",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an enterprise digital transformation to multi-cloud microservices, the Chief Enterprise "
                "Architect proposes a new target architecture without consulting security. Under the 2026 CISM "
                "governance model, what is the BEST mechanism to ensure information security is permanently "
                "embedded into Enterprise Architecture decisions?"
            ),
            "options": [
                "Require security engineers to review firewall rules after each cloud deployment.",
                "Establish formal ISM representation and security gates within the Enterprise Architecture Review Board (ARB).",
                "Mandate that all cloud architects pass a vendor-specific cloud security certification.",
                "Block all cloud provisioning scripts in CI/CD until manual CISO sign-off is granted.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Embedding formal security representation and mandatory architecture governance gates within the "
                "Enterprise Architecture Review Board (ARB) ensures security principles are integrated across "
                "Business, Data, Application, and Technology domains from inception."
            ),
            "distractor_analysis": {
                "0": "Reactive, post-deployment technical check that results in expensive architectural retrofits.",
                "2": "Training helps awareness but does not establish formal governance authority or decision gates.",
                "3": "Creates an unsustainable operational bottleneck that violates business enablement principles.",
            },
            "official_citation": "ISACA CISM 2026 ECO D1 — Enterprise Architecture Integration; TOGAF Standard 10th Ed.",
            "community_trap_warning": (
                "Technical respondents often select CI/CD blocking gates, which ISACA considers a tactical DevSecOps control "
                "rather than an Enterprise Architecture governance structure."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D1", "BEST", "2026-ECO", "enterprise-architecture", "ARB"],
        },
        {
            "id": "CISM-D1-003",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following is the MOST effective way to ensure cross-departmental alignment and "
                "resolve competing business priorities for an enterprise information security program?"
            ),
            "options": [
                "Publish monthly vulnerability dashboards to all department managers.",
                "Establish a cross-functional Information Security Steering Committee with senior business leaders.",
                "Report the Information Security Manager directly to the Chief Information Officer (CIO).",
                "Mandate annual policy attestation signed by every employee.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A cross-functional Information Security Steering Committee (comprising executives from Business Units, "
                "Legal, HR, Finance, IT, and Security) is ISACA's canonical governance mechanism for achieving consensus, "
                "resolving priority conflicts, and aligning security with business operations."
            ),
            "distractor_analysis": {
                "0": "One-way operational reporting does not create executive consensus or resolve competing priorities.",
                "2": "Reporting to the CIO can actually weaken independence and create a conflict of interest with IT delivery.",
                "3": "Attestation proves policy receipt, not cross-departmental strategic alignment.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Governance Structures); COBIT 2019 EDM01",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "MOST", "steering-committee", "governance"],
        },
        {
            "id": "CISM-D1-004",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization's Board of Directors delegates oversight of a cloud migration security program "
                "to a global Managed Security Service Provider (MSSP). If a major customer data breach occurs "
                "due to an MSSP misconfiguration, who retains ULTIMATE accountability?"
            ),
            "options": [
                "The MSSP's Chief Information Security Officer under the SLA.",
                "The contracting organization's Board of Directors and senior management.",
                "The cloud infrastructure hyperscaler under the shared responsibility model.",
                "The internal Information Security Manager who selected the MSSP.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Under corporate governance and ISACA principles, operational responsibility can be delegated or "
                "outsourced, but ultimate accountability ALWAYS remains with the organization's Board of Directors "
                "and executive management."
            ),
            "distractor_analysis": {
                "0": "The MSSP may bear contractual liability/penalties, but never the enterprise's ultimate governance accountability.",
                "2": "The hyperscaler is responsible for security OF the cloud, not customer/MSSP governance accountability.",
                "3": "The ISM is responsible for managing security oversight, while the Board holds ultimate fiduciary accountability.",
            },
            "official_citation": "COBIT 2019 Governance Framework; ISACA CISM Review Manual (Ch. 1 — Accountability)",
            "community_trap_warning": (
                "Many candidates mistakenly blame the MSSP or the CISO. Remember ISACA's absolute law: "
                "Responsibility can be delegated; Accountability CANNOT be outsourced."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D1", "accountability", "board-oversight", "outsourcing"],
        },
        {
            "id": "CISM-D1-005",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When integrating Information Security into TOGAF Enterprise Architecture (2026 ECO), at which "
                "stage is it MOST critical for the Information Security Manager to establish security principles "
                "and high-level business protection requirements?"
            ),
            "options": [
                "Phase G (Implementation Governance) during final code acceptance.",
                "Preliminary Phase and Phase A (Architecture Vision) before solution design begins.",
                "Phase F (Migration Planning) once vendor contracts are signed.",
                "Phase H (Architecture Change Management) after go-live defects emerge.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Security governance principles must be defined in the Preliminary Phase and embedded in Phase A "
                "(Architecture Vision) so that Business, Data, Application, and Technology architectures inherit "
                "security-by-design constraints before capital is spent."
            ),
            "distractor_analysis": {
                "0": "Too late; changing architecture during implementation is exponentially more expensive.",
                "2": "Vendor lock-in has already occurred once contracts are executed.",
                "3": "Change management addresses post-deployment drift, not initial strategic alignment.",
            },
            "official_citation": "ISACA CISM 2026 ECO D1 — Enterprise Architecture; TOGAF Standard 10th Ed. ADM",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D1", "MOST", "2026-ECO", "TOGAF", "enterprise-architecture"],
        },
        {
            "id": "CISM-D1-006",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An Information Security Manager currently reports directly to the VP of Infrastructure Operations. "
                "The external auditor flags this reporting structure as a governance deficiency. What is the "
                "PRIMARY concern behind this audit finding?"
            ),
            "options": [
                "Infrastructure managers lack technical cybersecurity certifications.",
                "An inherent conflict of interest impairs the ISM's independence and objectivity.",
                "Security funding will be audited under IT capital expenditure rules.",
                "Incident response tickets will route through the IT service desk.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "IT Operations is measured on availability, speed of delivery, and cost efficiency. Reporting Security "
                "under Operations creates a conflict of interest where security risks may be suppressed to meet uptime "
                "or project deadlines, compromising governance independence."
            ),
            "distractor_analysis": {
                "0": "Lack of certifications is not the structural governance flaw.",
                "2": "Budget accounting classification is secondary to organizational independence.",
                "3": "Service desk integration is normal operational workflow, not a governance conflict.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Organizational Structure & Reporting Lines); COBIT 2019",
            "community_trap_warning": (
                "Community forums sometimes assume reporting to IT Infrastructure speeds up patching. ISACA strictly "
                "classifies CISO-under-IT-Ops as an independence/conflict-of-interest governance weakness."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "PRIMARY", "reporting-line", "conflict-of-interest"],
        },
        {
            "id": "CISM-D1-007",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following is the GREATEST contributor to sustaining a strong, positive information "
                "security culture across a rapidly growing global enterprise?"
            ),
            "options": [
                "Strict automated disciplinary blocking for any policy violation.",
                "Visible executive leadership commitment and adherence ('Tone at the Top').",
                "Deploying an AI-powered Data Loss Prevention (DLP) agent on all laptops.",
                "Publishing a 120-page enterprise security policy manual on the intranet.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Organizational culture follows leadership behavior. Visible executive sponsorship, funding, and "
                "personal compliance with security policies ('Tone at the Top') is the single greatest driver of "
                "enduring security culture."
            ),
            "distractor_analysis": {
                "0": "Punitive-only approaches encourage employees to hide mistakes and create shadow IT.",
                "2": "Technical enforcement controls behavior locally but does not build cultural ownership.",
                "3": "Long, unreadable manuals are ignored by staff and fail to influence day-to-day culture.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Organizational Culture); ISO/IEC 27001:2022 Clause 5.1",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D1", "GREATEST", "culture", "tone-at-the-top"],
        },
        {
            "id": "CISM-D1-008",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A multinational healthcare firm acquires a startup operating in the European Union. The startup "
                "processes EU citizen biometric data with minimal privacy controls. What should the ISM do FIRST?"
            ),
            "options": [
                "Immediately shut down the startup's production servers until ISO 27001 certification is achieved.",
                "Engage legal counsel and conduct a regulatory/gap assessment to map applicable jurisdictional mandates (e.g., GDPR) and risks.",
                "Force the startup to adopt the parent company's US-based HIPAA procedures verbatim.",
                "Purchase an expanded cyber insurance rider covering EU regulatory fines.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "During M&A integration across jurisdictions, the FIRST step is to partner with Legal Counsel to "
                "identify all applicable statutory/regulatory obligations (GDPR, EU AI Act, national biometric laws) "
                "and perform a risk/gap assessment before taking disruptive operational actions."
            ),
            "distractor_analysis": {
                "0": "Technician overreaction: halting production without business impact analysis destroys acquisition value.",
                "2": "US HIPAA procedures do not satisfy EU GDPR biometric and cross-border transfer mandates.",
                "3": "Insurance may not legally cover statutory GDPR fines and never fixes underlying non-compliance.",
            },
            "official_citation": "ISACA CISM 2026 ECO Task 1.2 — Legal & Regulatory Requirements; GDPR Art. 9",
            "community_trap_warning": (
                "Many test-takers pick 'apply parent company policies immediately,' ignoring that foreign privacy "
                "statutes like GDPR often impose stricter requirements than the acquiring parent's domestic baseline."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D1", "FIRST", "M&A", "legal-regulatory", "GDPR"],
        },
        {
            "id": "CISM-D1-009",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An Information Security Manager is preparing a business case to request $1.8 million for an "
                "enterprise Privileged Access Management (PAM) initiative. Which element will be MOST persuasive "
                "to the executive investment committee?"
            ),
            "options": [
                "A detailed matrix comparing 45 technical features across three PAM vendors.",
                "Clear linkage to strategic business goals backed by ROI, TCO, and quantifiable risk reduction.",
                "A list of 300 recent industry CVEs targeting unmanaged administrator accounts.",
                "A threat that external auditors will issue a qualified opinion if funding is denied.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Executive investment committees allocate capital based on strategic value delivery and financial "
                "stewardship. Demonstrating alignment with business objectives, Total Cost of Ownership (TCO), ROI, "
                "and measurable risk reduction is always the MOST effective business-case anchor."
            ),
            "distractor_analysis": {
                "0": "Vendor feature comparison belongs in procurement/RFP evaluation, not the executive business case.",
                "2": "Raw CVE lists are technical fear-uncertainty-doubt (FUD) without financial context.",
                "3": "Coercive compliance threats damage executive trust compared to balanced value-and-risk justification.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Business Case Development); COBIT 2019 APO05",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "MOST", "business-case", "ROI", "TCO"],
        },
        {
            "id": "CISM-D1-010",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "After performing a CMMI capability maturity assessment, an ISM finds the enterprise's security "
                "governance processes are at Level 2 (Managed). What is the BEST next step to set the target "
                "maturity state in the security strategy?"
            ),
            "options": [
                "Set Level 5 (Optimizing) as the mandatory target across all security domains within 12 months.",
                "Determine the target maturity level for each process based on business objectives, risk appetite, and cost-benefit.",
                "Benchmark against Fortune 100 banks and adopt their exact maturity score.",
                "Keep all processes at Level 2 to minimize administrative overhead.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Higher maturity costs more to build and maintain. Under ISACA governance principles, the optimal "
                "desired state is NOT universally Level 5—it is the maturity level justified by organizational risk "
                "appetite, regulatory exposure, and cost-effectiveness."
            ),
            "distractor_analysis": {
                "0": "Classic CISM trap: Level 5 is excessively costly and rarely justified for non-critical processes.",
                "2": "Peer benchmarks provide context, not an automatic substitute for the firm's own risk appetite.",
                "3": "Arbitrarily freezing at Level 2 ignores whether current maturity meets strategic risk thresholds.",
            },
            "official_citation": "COBIT 2019 Performance Management (CMMI Capability Levels); ISACA CISM Review Manual Ch. 1",
            "community_trap_warning": (
                "Candidates frequently pick 'target Level 5' assuming higher maturity is always better. ISACA explicitly "
                "penalizes over-engineering beyond business risk appetite."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D1", "BEST", "maturity-model", "CMMI", "strategy"],
        },
        {
            "id": "CISM-D1-011",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "In COBIT 2019, what is the PRIMARY distinction between Governance objectives (EDM) and "
                "Management objectives (APO, BAI, DSS, MEA)?"
            ),
            "options": [
                "Governance is performed by IT Operations; Management is performed by External Audit.",
                "Governance evaluates stakeholder needs, sets direction, and monitors performance; Management plans, builds, runs, and monitors activities to meet that direction.",
                "Governance focuses strictly on technical encryption controls; Management focuses on budgets.",
                "Governance applies only to publicly traded enterprises; Management applies to all firms.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "COBIT 2019 explicitly separates Governance (Evaluate, Direct, Monitor — Board accountability) from "
                "Management (Align/Plan/Organize, Build/Acquire/Implement, Deliver/Service/Support, Monitor/Evaluate/Assess — executive operational execution)."
            ),
            "distractor_analysis": {
                "0": "Reversed and inaccurate; IT Ops executes DSS/BAI while External Audit provides independent assurance.",
                "2": "Governance is strategic and non-technical; encryption is a technical control.",
                "3": "Governance applies to public, private, and non-profit enterprises alike.",
            },
            "official_citation": "ISACA COBIT 2019 Framework: Introduction and Methodology",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "PRIMARY", "COBIT-2019", "governance-vs-management"],
        },
        {
            "id": "CISM-D1-012",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A global retailer discovers that five regional divisions each built separate identity directories, "
                "API gateways, and logging pipelines, causing duplicate spend and inconsistent controls. From a "
                "2026 CISM Enterprise Architecture perspective, what is the PRIMARY governance benefit of "
                "standardizing on a unified Enterprise Architecture?"
            ),
            "options": [
                "Eliminating the need for regional incident response teams.",
                "Reducing architectural complexity, minimizing attack surface, and optimizing total security investment across the enterprise.",
                "Allowing IT administrators to bypass change control approvals.",
                "Guaranteeing zero software vulnerabilities across regional apps.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Enterprise Architecture governance standardizes reusable building blocks across Business, Data, "
                "Application, and Technology domains—reducing complexity, eliminating redundant controls, shrinking "
                "the attack surface, and optimizing enterprise resource usage."
            ),
            "distractor_analysis": {
                "0": "Regional IR capabilities may still be required for local time zones and regulations.",
                "2": "Standardization strengthens change governance; it never bypasses change control.",
                "3": "No architecture guarantees zero vulnerabilities; it reduces systemic complexity and risk.",
            },
            "official_citation": "ISACA CISM 2026 ECO D1 — Enterprise Architecture; COBIT 2019 APO03",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D1", "PRIMARY", "2026-ECO", "enterprise-architecture", "complexity-reduction"],
        },
        {
            "id": "CISM-D1-013",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "The Chief Revenue Officer (CRO) repeatedly shares confidential customer pricing spreadsheets via "
                "personal cloud storage, violating corporate security policy. What should the ISM do FIRST?"
            ),
            "options": [
                "Revoke the CRO's corporate email and network credentials immediately.",
                "Document the issue, assess the risk exposure, and engage the CRO to understand the business need while escalating through governance channels if non-compliance persists.",
                "Silently configure a firewall block for personal cloud domains without notifying executives.",
                "Report the CRO directly to external data protection regulators.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Executive policy violations frequently stem from friction between security controls and legitimate "
                "business workflows. The ISM should assess exposure, engage the executive collaboratively to provide "
                "a compliant alternative, and escalate via the Steering Committee / CEO / Legal if willful violations continue."
            ),
            "distractor_analysis": {
                "0": "Unilaterally cutting off a C-suite executive without authorization causes severe business disruption and political fallout.",
                "2": "Shadow technical blocking without stakeholder communication fails to address root behavioral/workflow causes.",
                "3": "Regulatory reporting is Legal Counsel's determination only if a reportable breach actually occurred.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Policy Compliance & Executive Governance)",
            "community_trap_warning": (
                "Many technicians vote to immediately block the domain or revoke access. ISACA stresses collaborative "
                "business enablement paired with formal governance escalation for executive exceptions."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D1", "FIRST", "executive-compliance", "policy-violation"],
        },
        {
            "id": "CISM-D1-014",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following BEST demonstrates that an organization's information security governance "
                "is delivering measurable business value?"
            ),
            "options": [
                "The SOC closes 99% of low-severity alerts within four hours.",
                "Strategic alignment, risk management, value delivery, resource optimization, and performance measurement are demonstrably achieved.",
                "The enterprise owns the latest generation of XDR and SOAR platforms.",
                "Zero employees have requested policy exceptions in the past year.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "ISACA defines the six core outcomes of effective information security governance as: Strategic Alignment, "
                "Risk Management, Value Delivery, Resource Management/Optimization, Performance Measurement, and Assurance Process Integration."
            ),
            "distractor_analysis": {
                "0": "Operational SOC throughput is a tactical KPI, not proof of enterprise governance value.",
                "2": "Tool acquisition measures spending, not business value delivery.",
                "3": "Zero exception requests often indicates staff are bypassing security (shadow IT), not perfect alignment.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Outcomes of Information Security Governance)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "BEST", "governance-outcomes", "value-delivery"],
        },
        {
            "id": "CISM-D1-015",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When using the Zachman Framework alongside information security governance (2026 ECO), what "
                "is its PRIMARY value to the Information Security Manager?"
            ),
            "options": [
                "It provides automated cloud vulnerability scanning scripts.",
                "It provides a structured ontology (What, How, Where, Who, When, Why across perspectives) to ensure complete security traceability across enterprise layers.",
                "It replaces ISO/IEC 27001 as a legally binding certification standard.",
                "It prescribes exact AES key lengths and TLS cipher suites.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The Zachman Framework is an Enterprise Architecture ontology (6 interrogatives × 6 audience perspectives) "
                "that helps the ISM ensure no blind spots exist when tracing business requirements down to operational controls."
            ),
            "distractor_analysis": {
                "0": "Zachman is a conceptual taxonomy/ontology, not a software tool.",
                "2": "Zachman is not a certifiable management system standard like ISO/IEC 27001.",
                "3": "Specific cipher suites belong in technical standards (D3), not an enterprise ontology.",
            },
            "official_citation": "ISACA CISM 2026 ECO D1 — Enterprise Architecture Frameworks; Zachman Enterprise Ontology",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 4,
            "tags": ["D1", "PRIMARY", "2026-ECO", "Zachman", "enterprise-architecture"],
        },
        {
            "id": "CISM-D1-016",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization operates under strict financial regulations that mandate multi-factor "
                "authentication for customer portals, yet a quantitative risk analysis suggests the annual cost "
                "of MFA slightly exceeds the direct ALE from credential theft. What should the ISM recommend?"
            ),
            "options": [
                "Accept the risk because controls must never cost more than ALE.",
                "Implement the mandatory MFA control because legal and regulatory compliance overrides pure ALE cost-benefit calculations.",
                "Transfer the regulatory compliance requirement to a cyber insurance policy.",
                "Wait until a regulatory fine is assessed before implementing MFA.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "While controls should normally be cost-effective relative to ALE, statutory/regulatory mandates and "
                "human safety are non-negotiable exceptions—failure to comply risks license revocation, enforcement "
                "actions, and catastrophic reputational damage far beyond direct theft ALE."
            ),
            "distractor_analysis": {
                "0": "Fails to account for mandatory regulatory penalties and license-to-operate risk.",
                "2": "Statutory compliance obligations cannot be transferred to an insurer.",
                "3": "Willful non-compliance violates Board fiduciary due care and triggers severe penalties.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Legal & Regulatory Compliance)",
            "community_trap_warning": (
                "Watch the CISM cost-benefit rule nuance! Students who blindly memorize 'Control Cost < ALE' get "
                "trapped here—mandatory laws/regulations and human life ALWAYS override pure ALE math."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D1", "regulatory-compliance", "cost-benefit-exception"],
        },
        {
            "id": "CISM-D1-017",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MULTI_SELECT",
            "stem": (
                "Under NIST CSF 2.0 and ISACA CISM 2026 governance principles, which TWO of the following are "
                "direct responsibilities of Senior Management and the Board of Directors (rather than operational IT)?"
            ),
            "options": [
                "Approving the enterprise information security policy and risk appetite statement.",
                "Configuring SIEM correlation rules for lateral movement detection.",
                "Ensuring adequate funding and executive sponsorship for the security strategy.",
                "Executing quarterly firewall rulebase cleanups.",
                "Performing forensic disk imaging after an endpoint malware alert.",
            ],
            "correct_indices": [0, 2],
            "explanation_right": (
                "Senior Management and the Board own strategic governance: approving high-level policies, setting "
                "enterprise risk appetite, and providing funding and visible sponsorship."
            ),
            "distractor_analysis": {
                "1": "Operational SOC engineering task (Domain 3/4).",
                "3": "Routine IT network administration task.",
                "4": "Tactical CSIRT forensic execution task (Domain 4).",
            },
            "official_citation": "NIST CSF 2.0 Govern (GV) Function; ISACA CISM Review Manual Ch. 1",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "MULTI_SELECT", "NIST-CSF-2.0", "board-responsibilities"],
        },
        {
            "id": "CISM-D1-018",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "DRAG_DROP",
            "stem": (
                "Sequence the following ISACA steps for establishing an Information Security Strategy in the "
                "CORRECT governance order from FIRST to LAST:"
            ),
            "options": [
                "Perform a gap analysis comparing current security maturity to the desired target state.",
                "Develop a prioritized multi-year roadmap and executive business case for funding.",
                "Understand enterprise business objectives, regulatory obligations, and Board risk appetite.",
                "Define the desired target security state aligned with business and Enterprise Architecture goals.",
            ],
            "correct_indices": [2, 3, 0, 1],
            "explanation_right": (
                "ISACA strategy formulation follows a strict logical sequence: (1) Understand business goals & risk "
                "appetite → (2) Define desired target state → (3) Perform gap analysis against current state → "
                "(4) Build prioritized roadmap & business case."
            ),
            "distractor_analysis": {
                "0": "Step 3: You cannot identify gaps until both the business-aligned desired state and current state are known.",
                "1": "Step 4: The roadmap and funding business case close the gaps discovered in Step 3.",
                "2": "Step 1: Business objectives and risk appetite always anchor strategy.",
                "3": "Step 2: Target state must be derived directly from business and EA objectives.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Strategy Development Lifecycle)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 3,
            "tags": ["D1", "DRAG_DROP", "strategy-sequence", "gap-analysis"],
        },
        {
            "id": "CISM-D1-019",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "HOTSPOT",
            "stem": (
                "HOTSPOT — Governance Role Identification: A healthcare insurer needs a formal body to mediate "
                "between the Clinical Operations VP (who wants faster tablet logins) and the CISO (who wants "
                "phishing-resistant MFA), ensuring alignment with enterprise risk appetite. Select the BEST "
                "governance entity for this role."
            ),
            "options": [
                "Information Security Steering Committee",
                "IT Help Desk Change Advisory Board (CAB)",
                "Internal Audit Department",
                "Security Operations Center (SOC) Tier 3",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "The Information Security Steering Committee brings together business unit executives and security "
                "leadership to resolve competing priorities and align security controls with operational needs."
            ),
            "distractor_analysis": {
                "1": "The CAB reviews technical change execution risk, not strategic executive policy tradeoffs.",
                "2": "Internal Audit provides independent assurance and MUST NOT make management risk/control decisions (independence impairment).",
                "3": "SOC Tier 3 handles threat hunting and incident escalation, not executive governance mediation.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Steering Committee Charter)",
            "community_trap_warning": (
                "Never pick Internal Audit to make management or control decisions—doing so destroys auditor independence!"
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D1", "HOTSPOT", "steering-committee", "roles"],
        },
        {
            "id": "CISM-D1-020",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization's Business Continuity Plan, Privacy Policy, and Enterprise Architecture roadmap "
                "all reference different definitions of 'Mission-Critical Data.' What is the BEST governance "
                "action for the ISM to take?"
            ),
            "options": [
                "Rewrite the Enterprise Architecture roadmap unilaterally without consulting IT.",
                "Establish an enterprise-wide data governance and classification taxonomy harmonized across policies, BIA, and Enterprise Architecture.",
                "Encrypt every file on all corporate servers with the strongest available cipher.",
                "Instruct each business unit to maintain its own local definition for agility.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Consistent governance requires a single, enterprise-wide asset classification taxonomy shared across "
                "security policies, privacy, BIA, and Data/Enterprise Architecture so controls are applied uniformly."
            ),
            "distractor_analysis": {
                "0": "Unilateral rewrites lack stakeholder buy-in and violate governance collaboration.",
                "2": "Blanket over-classification wastes resources and breaks operational usability.",
                "3": "Siloed definitions perpetuate the exact inconsistency causing compliance and recovery gaps.",
            },
            "official_citation": "ISACA CISM 2026 ECO D1 (Enterprise Architecture — Data Domain) & D3 (Asset Classification)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D1", "BEST", "2026-ECO", "data-architecture", "taxonomy"],
        },
        {
            "id": "CISM-D1-021",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An ISM discovers that a newly proposed corporate strategy to launch generative AI customer "
                "advisors is absent from the existing three-year Information Security Strategy. When should "
                "the Information Security Strategy be updated?"
            ),
            "options": [
                "At the next scheduled three-year cycle so multi-year budgets remain stable.",
                "Immediately upon significant changes to corporate strategy, technology landscape, or threat/regulatory environment.",
                "Only after the AI product experiences its first production security incident.",
                "After the external financial audit concludes at fiscal year-end.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Security strategy is a living governance artifact. It must be reviewed periodically (at least annually) "
                "AND immediately whenever major shifts occur in business strategy, enterprise architecture, regulations, "
                "or emerging technologies such as generative AI."
            ),
            "distractor_analysis": {
                "0": "Waiting three years leaves a major strategic initiative completely ungoverned.",
                "2": "Reactive governance violates due care and causes preventable loss.",
                "3": "Financial audit schedules should not delay strategic security alignment.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Maintaining the Security Strategy); ISO/IEC 27001 Clause 9.3",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D1", "strategy-review", "emerging-tech", "AI-governance"],
        },
        {
            "id": "CISM-D1-022",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A Board member asks the CISO to verify whether the security program truly complies with the "
                "organization's governance charter and ISO/IEC 27001 requirements. Which source provides the "
                "MOST objective assurance?"
            ),
            "options": [
                "A self-assessment completed by the CISO's own security engineering team.",
                "An independent audit conducted by qualified internal or external auditors.",
                "A compliance attestation letter from the company's primary firewall vendor.",
                "Monthly operational uptime metrics produced by IT Operations.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Independence is the cornerstone of objective assurance. Independent internal audit (reporting to the "
                "Audit Committee) or accredited external auditors provide unbiased verification free from self-review bias."
            ),
            "distractor_analysis": {
                "0": "Self-assessments suffer from inherent self-review bias and lack independence.",
                "2": "Vendor letters have commercial conflicts of interest and cover only a single product.",
                "3": "Uptime metrics measure availability operations, not comprehensive ISMS governance compliance.",
            },
            "official_citation": "ISO/IEC 27001:2022 Clause 9.2 (Internal Audit); COBIT 2019 MEA02",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "MOST", "independent-assurance", "audit"],
        },
        {
            "id": "CISM-D1-023",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following is the PRIMARY reason for defining a formal Information Security "
                "Governance Framework (such as COBIT 2019 or ISO/IEC 27001) rather than relying on informal "
                "executive oversight?"
            ),
            "options": [
                "To guarantee that cyber insurance premiums decrease by 50%.",
                "To establish repeatable, auditable accountability, decision rights, and strategic alignment across the enterprise.",
                "To shift legal liability from the CEO to the Information Security Manager.",
                "To eliminate the need for technical vulnerability management.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A formal governance framework codifies decision rights, accountability structures, escalation paths, "
                "and performance measurement so governance is consistent, repeatable, and aligned with enterprise goals."
            ),
            "distractor_analysis": {
                "0": "Insurance pricing varies by market and controls; governance frameworks do not guarantee fixed discounts.",
                "2": "Governance frameworks reinforce Board/executive accountability rather than shifting it away.",
                "3": "Governance directs and oversees operational vulnerability management; it never replaces it.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Governance Frameworks); COBIT 2019",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D1", "PRIMARY", "governance-framework", "COBIT-2019"],
        },
        {
            "id": "CISM-D1-024",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization is designing its Enterprise Architecture (EA) target state across Business, "
                "Data, Application, and Technology domains (2026 ECO). Which EA domain should the ISM examine "
                "FIRST to ensure security investments protect the organization's highest-value workflows?"
            ),
            "options": [
                "Technology Architecture (routers, cloud VPCs, and hypervisors).",
                "Business Architecture (core value streams, business capabilities, and mission-critical processes).",
                "Application Architecture (microservices and API schemas).",
                "Physical Cabling Architecture (data center rack diagrams).",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "In Enterprise Architecture (TOGAF/SABSA), Business Architecture ALWAYS comes first—it defines the "
                "enterprise's value streams and mission-critical processes that drive Data, Application, and Technology "
                "security requirements downstream."
            ),
            "distractor_analysis": {
                "0": "Bottom-up technology focus misses business criticality and risks misallocating security spend.",
                "2": "Application architecture is derived from Business Architecture capabilities.",
                "3": "Low-level physical infrastructure does not capture strategic business value.",
            },
            "official_citation": "ISACA CISM 2026 ECO D1 — Enterprise Architecture; TOGAF ADM Phase B (Business Architecture)",
            "community_trap_warning": (
                "Technical candidates routinely pick Technology or Data Architecture first. Under both TOGAF and "
                "ISACA's top-down philosophy, Business Architecture ALWAYS anchors the stack."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D1", "FIRST", "2026-ECO", "business-architecture", "TOGAF"],
        },
        {
            "id": "CISM-D1-025",
            "domain_id": "D1",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an international expansion, an enterprise's global Information Security Policy conflicts "
                "with a stricter local data-localization statute in a host country. What is the BEST course of action?"
            ),
            "options": [
                "Enforce the global corporate policy uniformly and ignore the local statute.",
                "Comply with the stricter local legal requirement while updating regional standards/addenda with Legal Counsel approval.",
                "Cease all operations in the parent country until global laws harmonize.",
                "Ask the local IT manager to hide customer data in an offshore cloud region.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Statutory law always supersedes internal corporate policy. When local regulations are stricter than "
                "the corporate baseline, the enterprise must comply with the stricter legal mandate and document "
                "regional compliance standards with Legal Counsel."
            ),
            "distractor_analysis": {
                "0": "Violating local statutory law exposes executives and the firm to criminal/civil sanctions.",
                "2": "Disproportionate business disruption when regional addenda solve compliance cleanly.",
                "3": "Deliberate regulatory evasion is illegal and violates ISACA's Code of Professional Ethics.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 1 — Cross-Border Legal & Regulatory Compliance)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D1", "BEST", "data-localization", "jurisdiction"],
        },
    ]


def _build_questions_d2() -> list[dict[str, Any]]:
    """Domain 2: Information Security Risk Management (28 questions = 20.0% of 140, matching 20% 2026 ECO)."""
    return [
        {
            "id": "CISM-D2-001",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Before conducting an enterprise-wide information security risk assessment, what is the FIRST "
                "foundational prerequisite the organization must establish?"
            ),
            "options": [
                "Deploy automated vulnerability scanners across every subnet.",
                "Identify, inventory, and determine the business value/classification of information assets.",
                "Purchase cyber liability insurance matching the enterprise's annual revenue.",
                "Negotiate risk acceptance signatures with all department heads.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "You cannot evaluate risk impact without knowing what assets exist and what they are worth to the "
                "business. Asset identification, inventory, and owner-assigned valuation/classification always come FIRST."
            ),
            "distractor_analysis": {
                "0": "Scanning without asset inventory and business value yields unprioritized technical noise.",
                "2": "Risk transfer is a treatment step that occurs AFTER risk assessment, not before.",
                "3": "Risk acceptance cannot occur before risks are identified and analyzed.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Identification); ISO/IEC 27005:2022",
            "community_trap_warning": (
                "Many operational candidates choose vulnerability scanning first. ISACA always requires asset "
                "identification and valuation BEFORE vulnerability or threat analysis."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "FIRST", "asset-inventory", "valuation"],
        },
        {
            "id": "CISM-D2-002",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An e-commerce database valued at $1,200,000 faces a ransomware scenario with an Exposure Factor (EF) "
                "of 40% and an Annualized Rate of Occurrence (ARO) of 0.25 (once every four years). A proposed "
                "immutable backup and EDR solution reduces the EF to 10% and costs $75,000 annually. What should the "
                "ISM advise based strictly on quantitative cost-benefit analysis?"
            ),
            "options": [
                "Reject the control because its annual cost ($75,000) exceeds ALE after implementation ($30,000).",
                "Reject the control because the $75,000 cost is compared only against SLE ($480,000) without ARO.",
                "Implement the control because ALE drops from $120,000 to $30,000 (saving $90,000/yr) for a $75,000/yr cost — a net annual benefit of $15,000.",
                "Reject the control because ALE before ($120,000) is lower than the $1,200,000 asset value.",
            ],
            "correct_indices": [2],
            "explanation_right": (
                "Calculate step by step: SLE_before = $1,200,000 × 0.40 = $480,000; ALE_before = $480,000 × 0.25 = $120,000. "
                "SLE_after = $1,200,000 × 0.10 = $120,000; ALE_after = $120,000 × 0.25 = $30,000. "
                "Risk reduction = $120,000 − $30,000 = $90,000/yr. Net safeguard value = $90,000 − $75,000 = +$15,000/yr."
            ),
            "distractor_analysis": {
                "0": "Wrong formula: safeguard cost is compared against the ALE REDUCTION ($90,000), not ALE_after ($30,000).",
                "1": "Incorrect math: SLE ignores event frequency (ARO); annual safeguard cost must be compared to annualized loss reduction.",
                "3": "Invalid logic: cost-benefit compares ALE reduction to Annual Cost of Safeguard, not ALE to AV.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Quantitative Risk Analysis & Safeguard Value)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D2", "risk-math", "SLE", "ALE", "ARO", "safeguard-value"],
        },
        {
            "id": "CISM-D2-003",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "After implementing a new Web Application Firewall (WAF) and API gateway, a risk assessment shows "
                "that residual risk on an internet-facing loan portal STILL exceeds the Board's risk appetite. "
                "Who has the authority to formally accept this excess residual risk?"
            ),
            "options": [
                "The Information Security Manager, after documenting compensating controls.",
                "Senior Management / the accountable Business Risk Owner with appropriate delegated Board authority.",
                "The Lead Application Security Architect who designed the WAF rules.",
                "The External Penetration Testing Firm that validated the portal.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Only Senior Management / the designated Business Risk Owner (or the Board when risk exceeds executive "
                "delegated thresholds) can formally accept residual risk. The ISM advises and documents, never accepts."
            ),
            "distractor_analysis": {
                "0": "Classic CISM trap: the ISM NEVER accepts business risk on behalf of the organization.",
                "2": "Technical architects implement safeguards; they hold zero authority to accept business risk.",
                "3": "External testers provide point-in-time findings, never governance risk acceptance.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Ownership & Acceptance); ISO/IEC 27005:2022",
            "community_trap_warning": (
                "A top community exam trap is choosing the CISO/ISM to sign off on residual risk acceptance. "
                "In ISACA's governance model, the Business Risk Owner / Senior Management ALWAYS signs risk acceptance."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "risk-owner", "residual-risk", "risk-acceptance"],
        },
        {
            "id": "CISM-D2-004",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization relies on a single identity provider (IdP) for 42 internal and SaaS applications. "
                "Individual application risk assessments each rated IdP outage risk as 'Low.' However, an enterprise "
                "review discovers that an IdP failure halts all 42 apps simultaneously, causing catastrophic revenue loss. "
                "What risk phenomenon does this BEST illustrate?"
            ),
            "options": [
                "Risk Transference",
                "Risk Aggregation",
                "Risk Avoidance",
                "Control Attenuation",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Risk Aggregation occurs when multiple individually low or moderate risks accumulate on a shared "
                "dependency (like an IdP, cloud region, or common vendor) to create an enterprise-level exposure "
                "exceeding risk appetite."
            ),
            "distractor_analysis": {
                "0": "Risk transference shifts financial impact to a third party (e.g., insurance).",
                "2": "Risk avoidance eliminates the activity generating the risk.",
                "3": "Not a recognized ISACA risk aggregation concept.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Aggregation & Interdependencies)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D2", "BEST", "risk-aggregation", "single-point-of-failure"],
        },
        {
            "id": "CISM-D2-005",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following metrics is the BEST example of a Key Risk Indicator (KRI) for an "
                "enterprise vulnerability management program?"
            ),
            "options": [
                "Percentage of employees who completed annual security awareness training (98%).",
                "Rising percentage of critical internet-facing vulnerabilities remaining unpatched beyond 14 days (up from 3% to 19%).",
                "Total number of vulnerability scans executed this quarter (1,450).",
                "Zero regulatory enforcement fines incurred in the previous fiscal year.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A KRI is a leading early-warning indicator showing that risk exposure is trending upward toward "
                "or past risk tolerance—enabling proactive management intervention before a breach occurs."
            ),
            "distractor_analysis": {
                "0": "KPI measuring training process completion, not a direct early warning of imminent risk.",
                "2": "Activity/vanity volume metric showing effort rather than risk exposure.",
                "3": "KGI (lagging outcome indicator) verifying whether a past compliance goal was met.",
            },
            "official_citation": "ISACA Risk IT Framework; ISACA CISM Review Manual (Ch. 2 — KRI Monitoring)",
            "community_trap_warning": (
                "Candidates often confuse KPIs (operational efficiency) with KRIs (early warning of rising risk). "
                "Look for forward-looking trend thresholds approaching tolerance."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "BEST", "KRI", "metrics"],
        },
        {
            "id": "CISM-D2-006",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A Chief Financial Officer argues that because the company purchased a $25 million cyber insurance "
                "policy, the enterprise no longer needs to invest in endpoint detection and multi-factor "
                "authentication. What is the MOST accurate executive response from the ISM?"
            ),
            "options": [
                "Agree, because cyber insurance transfers both risk and regulatory liability to the carrier.",
                "Explain that cyber insurance only transfers partial financial loss—it never eliminates operational disruption, reputational damage, regulatory accountability, or policy exclusion risk if baseline controls like MFA are absent.",
                "Recommend doubling the insurance coverage to $50 million to cover reputation.",
                "Escalate directly to external auditors to force the CFO to approve MFA.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Cyber insurance is a risk transference mechanism that offsets financial costs only; it cannot transfer "
                "accountability, brand trust, or operational survival, and insurers routinely deny claims or refuse "
                "underwriting without baseline controls like MFA."
            ),
            "distractor_analysis": {
                "0": "False; regulatory accountability and brand reputation can never be transferred.",
                "2": "Higher limits cannot buy back lost customer trust or waive underwriting control warranties.",
                "3": "Escalating to external audit bypasses internal executive governance dialogue.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Treatment: Transference)",
            "community_trap_warning": (
                "Many test-takers misread Risk Transference as offloading legal/regulatory accountability to the insurer. "
                "Cyber insurance ONLY offsets partial financial cost—never accountability, brand trust, or MFA warranties."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D2", "MOST", "risk-transference", "cyber-insurance"],
        },
        {
            "id": "CISM-D2-007",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization lacks reliable historical breach loss data for a brand-new generative AI customer "
                "service platform, yet leadership needs a risk ranking within two weeks to decide launch readiness. "
                "Which risk analysis methodology is MOST appropriate?"
            ),
            "options": [
                "Pure quantitative Monte Carlo modeling requiring five years of actuarial loss history.",
                "Qualitative risk analysis leveraging structured expert judgment and business impact scenarios.",
                "Annualized Loss Expectancy (ALE) calculation using guessed dollar amounts.",
                "Skipping risk analysis until six months of production incident logs accumulate.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Qualitative risk analysis is FAST, captures intangible harms (reputation, hallucination liability, "
                "regulatory scrutiny), and excels when reliable historical quantitative statistics do not yet exist."
            ),
            "distractor_analysis": {
                "0": "Impossible without credible historical data and violates the two-week executive deadline.",
                "2": "Fabricating arbitrary dollar inputs produces false precision ('garbage in, garbage out').",
                "3": "Launching without any risk assessment violates due diligence and risk governance.",
            },
            "official_citation": "NIST SP 800-30r1 (Guide for Conducting Risk Assessments); ISACA CISM Review Manual Ch. 2",
            "community_trap_warning": (
                "Some candidates believe Quantitative is ALWAYS superior to Qualitative. ISACA specifically tests when "
                "Qualitative is superior: emerging tech, tight timelines, intangible impacts, or scarce historical data."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D2", "MOST", "qualitative-risk", "emerging-tech", "AI"],
        },
        {
            "id": "CISM-D2-008",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following BEST explains the relationship between Risk Appetite and Risk Tolerance?"
            ),
            "options": [
                "Risk Appetite is set by IT administrators; Risk Tolerance is set by the Board.",
                "Risk Appetite is the broad amount of risk the enterprise is willing to pursue/retain; Risk Tolerance is the specific, measurable acceptable deviation from that appetite.",
                "Risk Tolerance is always zero for cybersecurity; Risk Appetite applies only to finance.",
                "They are interchangeable synonyms used identically across ISO and COBIT.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Risk Appetite defines the broad strategic willingness to accept risk in pursuit of value; Risk Tolerance "
                "sets the concrete, measurable upper/lower variance boundaries around that appetite (monitored via KRIs)."
            ),
            "distractor_analysis": {
                "0": "Both originate from executive/Board governance—never from IT administrators.",
                "2": "Zero risk is impossible in any operating business; risk appetite covers cyber and operational domains.",
                "3": "ISACA explicitly distinguishes strategic appetite from operational tolerance boundaries.",
            },
            "official_citation": "ISACA Risk IT Framework; ISO 31000:2018; ISACA CISM Review Manual Ch. 2",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "BEST", "risk-appetite", "risk-tolerance"],
        },
        {
            "id": "CISM-D2-009",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Employees in the marketing department begin uploading proprietary customer segments into an "
                "unapproved public generative AI tool ('Shadow AI') to speed up campaign copywriting. What should "
                "the ISM do FIRST?"
            ),
            "options": [
                "Recommend immediate termination of every marketing employee who accessed the AI website.",
                "Assess the scope of data exposure and business risk while engaging Marketing leadership to understand the business driver.",
                "Wait until the annual penetration test to evaluate AI data leakage.",
                "Re-architect the corporate firewall without documenting the risk in the Risk Register.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Shadow IT/AI signals an unmet business need. The ISM's FIRST action is to assess the risk and data "
                "sensitivity exposed, log it in the Risk Register, and engage business leadership to deliver a governed, "
                "safe enterprise AI alternative rather than blindly punishing staff."
            ),
            "distractor_analysis": {
                "0": "Punitive overreaction before assessing actual data exposure drives future shadow IT further underground.",
                "2": "Waiting months allows ongoing confidential data leakage.",
                "3": "Tactical blocking without business engagement or risk-register documentation violates governance.",
            },
            "official_citation": "ISACA CISM 2026 ECO D2 — Emerging Threats & Risk Assessment",
            "community_trap_warning": (
                "Technical forums almost always choose 'block the URL on the web proxy immediately.' ISACA tests whether "
                "you first assess exposure/impact and address the underlying business need with the department leader."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D2", "FIRST", "shadow-AI", "emerging-threats"],
        },
        {
            "id": "CISM-D2-010",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A legacy manufacturing control application generates $40,000/year in profit, runs on an unsupported "
                "operating system, and poses a high ransomware risk to the entire corporate ERP network ($15M value). "
                "Remediation/replacement costs $500,000. Which risk treatment option is MOST appropriate?"
            ),
            "options": [
                "Risk Mitigation by spending $500,000 to rewrite the legacy application.",
                "Risk Avoidance by decommissioning the low-margin legacy application or discontinuing the unprofitable process.",
                "Risk Acceptance without compensating controls because the app generates profit.",
                "Risk Transference by outsourcing the factory network to a third party.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "When the cost of mitigating a severe risk ($500,000) vastly exceeds the business value of the activity "
                "($40,000/yr) while endangering a $15M enterprise asset, Risk Avoidance (decommissioning/terminating the "
                "activity) is the most cost-effective executive treatment."
            ),
            "distractor_analysis": {
                "0": "Spending $500,000 to protect $40,000/yr profit violates cost-effectiveness (negative ROI).",
                "2": "Leaving a high-risk bridge into a $15M ERP network unmitigated exceeds enterprise risk appetite.",
                "3": "Outsourcing does not remove the systemic ransomware propagation path or accountability.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Treatment Selection)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D2", "MOST", "risk-avoidance", "cost-benefit"],
        },
        {
            "id": "CISM-D2-011",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An audit reveals that 18 risk acceptance waivers signed two years ago have never been reviewed, "
                "even though two of those applications were recently exposed to the public internet. What is the "
                "PRIMARY deficiency in the organization's risk acceptance process?"
            ),
            "options": [
                "The waivers were signed by business owners instead of the CISO.",
                "Risk acceptances were not time-bound, periodically re-evaluated, or triggered for review upon major environmental changes.",
                "Risk acceptances should never be permitted under ISO/IEC 27001.",
                "The Risk Register was stored in a GRC platform instead of a spreadsheet.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Formal risk acceptance is NEVER permanent. Every accepted risk must include an expiration date, "
                "periodic reassessment schedule, and mandatory re-evaluation whenever significant architectural, "
                "threat, or business changes occur (such as internet exposure)."
            ),
            "distractor_analysis": {
                "0": "Business owners SHOULD sign risk acceptances—not the CISO.",
                "2": "ISO/IEC 27001 explicitly permits documented risk acceptance by risk owners.",
                "3": "Storage format is irrelevant to governance lifecycle enforcement.",
            },
            "official_citation": "ISO/IEC 27005:2022; ISACA CISM Review Manual (Ch. 2 — Managing Accepted Risk)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "PRIMARY", "risk-acceptance", "time-bound"],
        },
        {
            "id": "CISM-D2-012",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When evaluating a control that is formally documented in policy and properly designed on paper, "
                "an ISM discovers that privileged user access reviews have not actually been performed for nine "
                "months due to staff turnover. How should this be classified in the risk assessment?"
            ),
            "options": [
                "Inherent Risk Elimination",
                "Operating Effectiveness Control Deficiency",
                "Design Effectiveness Failure Only",
                "Acceptable Residual Risk",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Because the control is well-designed on paper but failed to operate consistently in practice, it is "
                "an Operating Effectiveness Control Deficiency—which directly increases actual residual risk."
            ),
            "distractor_analysis": {
                "0": "Inherent risk cannot be eliminated by a non-operating control.",
                "2": "The design itself is sound; the breakdown is in operational execution.",
                "3": "An unmitigated control failure cannot be labeled acceptable without formal reassessment.",
            },
            "official_citation": "ISACA CISM 2026 ECO Task 2.2 — Vulnerability & Control Deficiency Identification",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D2", "control-deficiency", "operating-effectiveness"],
        },
        {
            "id": "CISM-D2-013",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "HOTSPOT",
            "stem": (
                "HOTSPOT — Risk Register Accountability: An enterprise Risk Register lists an unmitigated API "
                "authentication gap on the retail mobile banking app. Which role MUST be recorded as the "
                "accountable Risk Owner?"
            ),
            "options": [
                "VP of Retail Digital Banking (Business Process Owner)",
                "Senior DevSecOps Engineer",
                "Information Security Manager (CISM)",
                "Internal Audit Director",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "The Risk Owner must be a senior business executive (VP of Retail Digital Banking) who owns the "
                "business process, controls the funding, and has authority to approve treatment or accept residual risk."
            ),
            "distractor_analysis": {
                "1": "Custodian/technical implementer; lacks executive budget and business risk acceptance authority.",
                "2": "The ISM facilitates the risk management process and advises, but does NOT own business unit risks.",
                "3": "Internal Audit must remain independent and can never own operational/business risks.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Ownership)",
            "community_trap_warning": (
                "Candidates frequently assign Risk Ownership to the CISO/ISM. ISACA strictly assigns Risk Ownership "
                "to the Business Executive/Process Owner with budget and decision authority."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D2", "HOTSPOT", "risk-owner", "accountability"],
        },
        {
            "id": "CISM-D2-014",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "What is the PRIMARY purpose of maintaining a centralized Enterprise Risk Register?"
            ),
            "options": [
                "To store raw firewall deny logs for seven years.",
                "To provide a single authoritative repository tracking identified risks, owners, severity, treatment plans, residual risk, and review dates.",
                "To replace the Incident Response Plan during cyber crises.",
                "To document employee disciplinary infractions for Human Resources.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The Risk Register is the single source of truth enabling transparent tracking of risk ownership, "
                "inherent/residual ratings, treatment actions, target remediation dates, and executive reporting."
            ),
            "distractor_analysis": {
                "0": "Log retention belongs in SIEM/logging archives, not a Risk Register.",
                "2": "Incident execution relies on the IRP/playbooks, not the Risk Register.",
                "3": "HR disciplinary files are separate personnel records.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Register); ISO/IEC 27005:2022",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D2", "PRIMARY", "risk-register"],
        },
        {
            "id": "CISM-D2-015",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A vulnerability scanner reports 12,000 'Critical' CVEs across the enterprise. The security team is "
                "overwhelmed and remediation has stalled. What is the BEST risk-based approach to prioritize remediation?"
            ),
            "options": [
                "Patch vulnerabilities strictly in alphabetical order by server hostname.",
                "Prioritize by combining asset business criticality, active exploitability/threat intelligence (e.g., CISA KEV), internet exposure, and existing compensating controls.",
                "Patch only vulnerabilities with CVSS v3.1 base score of 10.0 regardless of asset value.",
                "Defer all patching until the next annual operating system upgrade.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Pure CVSS base scores ignore business context and compensating controls. Risk-based vulnerability "
                "management prioritizes by real-world business risk: asset value + exposure + active exploitation "
                "likelihood + absence of mitigating controls."
            ),
            "distractor_analysis": {
                "0": "Alphabetical ordering completely ignores business impact and threat likelihood.",
                "2": "A CVSS 10.0 on an isolated sandbox test server poses far lower business risk than an actively exploited CVSS 8.1 on a public payment gateway.",
                "3": "Deferring remediation indefinitely leaves critical exposures open to active compromise.",
            },
            "official_citation": "NIST SP 800-30r1; ISACA CISM Review Manual (Ch. 2 — Risk-Based Prioritization)",
            "community_trap_warning": (
                "Technician trap: choosing pure CVSS 10.0 sorting. CISM ALWAYS favors business-context + exploitability + "
                "compensating-control prioritization over raw technical severity scores."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D2", "BEST", "vulnerability-prioritization", "CVSS-trap"],
        },
        {
            "id": "CISM-D2-016",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When should an organization re-evaluate its information security risk assessment?"
            ),
            "options": [
                "Only once every three years when ISO 27001 recertification occurs.",
                "Continuously / periodically AND whenever significant changes occur in business processes, architecture, threat landscape, or regulations.",
                "Only after a reportable data breach has occurred.",
                "Whenever a security vendor releases a new product datasheet.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Risk is dynamic, not static. ISACA requires ongoing monitoring, periodic formal reassessment (at least "
                "annually), AND event-driven reassessment upon major business, architectural, regulatory, or threat changes."
            ),
            "distractor_analysis": {
                "0": "Three-year intervals leave the organization blind to rapid operational and threat changes.",
                "2": "Reactive assessment after a breach fails preventive risk governance.",
                "3": "Vendor marketing is not a risk assessment trigger.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Continuous Risk Monitoring); ISO/IEC 27001 Clause 8.2",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D2", "risk-reassessment", "continuous-monitoring"],
        },
        {
            "id": "CISM-D2-017",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During risk treatment planning, an ISM notices that implementing a strict USB port-blocking "
                "control on factory-floor diagnostic laptops prevents engineers from updating critical PLC firmware, "
                "causing production halts. What concept does this BEST demonstrate?"
            ),
            "options": [
                "Secondary Risk (risk introduced by the risk treatment itself).",
                "Inherent Risk Elimination.",
                "Risk Transference Failure.",
                "Exposure Factor Normalization.",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "A Secondary Risk is a new risk created directly by implementing a control or treatment option. "
                "ISMs must evaluate secondary operational/availability risks before rolling out technical restrictions."
            ),
            "distractor_analysis": {
                "1": "Inherent risk is pre-control risk, not a new operational risk caused by a control.",
                "2": "No third party or insurer is involved.",
                "3": "Not a standard ISACA risk management concept.",
            },
            "official_citation": "ISO 31000:2018; ISACA CISM Review Manual (Ch. 2 — Secondary Risk in Treatment)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D2", "BEST", "secondary-risk", "OT-security"],
        },
        {
            "id": "CISM-D2-018",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "DRAG_DROP",
            "stem": (
                "Order the four core stages of the ISACA Information Security Risk Management Lifecycle from "
                "FIRST to LAST:"
            ),
            "options": [
                "Risk Treatment (Mitigate, Avoid, Transfer, or Formally Accept)",
                "Risk Identification (Assets, Threats, Vulnerabilities, Control Deficiencies)",
                "Continuous Risk Monitoring, KRI Tracking, and Executive Reporting",
                "Risk Analysis & Evaluation (Likelihood, Impact, Inherent vs. Residual Risk against Appetite)",
            ],
            "correct_indices": [1, 3, 0, 2],
            "explanation_right": (
                "The canonical ISACA / ISO 27005 risk lifecycle executes in strict order: (1) Risk Identification → "
                "(2) Risk Analysis & Evaluation → (3) Risk Treatment → (4) Continuous Monitoring & Reporting."
            ),
            "distractor_analysis": {
                "0": "Step 3: Treatment options can only be selected after risks are analyzed against appetite.",
                "1": "Step 1: You must identify assets, threats, and vulnerabilities first.",
                "2": "Step 4: Ongoing KRI monitoring verifies treatment effectiveness and detects new shifts.",
                "3": "Step 2: Analysis quantifies/qualifies likelihood and impact of identified risks.",
            },
            "official_citation": "ISO/IEC 27005:2022; ISACA CISM Review Manual (Ch. 2 — Risk Management Lifecycle)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "DRAG_DROP", "risk-lifecycle"],
        },
        {
            "id": "CISM-D2-019",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization's Risk Register shows a high risk of credential stuffing against its consumer portal. "
                "The business owner approves deploying bot management and MFA. After deployment, what MUST the "
                "ISM do to complete the risk management cycle?"
            ),
            "options": [
                "Delete the risk entry permanently from the Risk Register.",
                "Validate control operating effectiveness, recalculate residual risk, verify it is within risk appetite, and establish ongoing KRI monitoring.",
                "Transfer ownership of the portal to the Information Security department.",
                "Assume residual risk is zero because MFA is deployed.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Deploying a control does NOT automatically eliminate risk. The ISM must test operating effectiveness, "
                "re-measure residual risk against risk appetite, update the Risk Register, and monitor KRIs continuously."
            ),
            "distractor_analysis": {
                "0": "Never delete risks; retain residual risk tracking in the register for ongoing governance.",
                "2": "The business unit retains asset/risk ownership.",
                "3": "Residual risk is NEVER zero (e.g., MFA fatigue, SIM swapping, session hijacking remain).",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Residual Risk Verification); NIST SP 800-30r1",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "residual-risk", "control-validation"],
        },
        {
            "id": "CISM-D2-020",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A data center housing $10,000,000 in equipment is located in a flood zone where a severe flood "
                "occurs once every 20 years (ARO = 0.05) and destroys 60% of the equipment (EF = 0.60). What is "
                "the Annualized Loss Expectancy (ALE)?"
            ),
            "options": [
                "$6,000,000",
                "$300,000",
                "$500,000",
                "$1,200,000",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "SLE = AV × EF = $10,000,000 × 0.60 = $6,000,000. "
                "ALE = SLE × ARO = $6,000,000 × 0.05 = $300,000 per year."
            ),
            "distractor_analysis": {
                "0": "$6,000,000 is the Single Loss Expectancy (SLE), forgetting to multiply by ARO (0.05).",
                "2": "$500,000 = $10,000,000 × 0.05, forgetting to apply the 60% Exposure Factor.",
                "3": "Incorrect arithmetic (used ARO = 0.20 instead of 1/20 = 0.05).",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Quantitative Risk Formulas)",
            "community_trap_warning": (
                "Watch the 'once every N years' ARO conversion: once every 20 years = 1/20 = 0.05 (NOT 0.20), "
                "and never stop at SLE when the question asks for ALE!"
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D2", "risk-math", "ALE", "SLE", "ARO"],
        },
        {
            "id": "CISM-D2-021",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following is the GREATEST challenge when relying exclusively on a qualitative "
                "risk assessment methodology to justify major capital security expenditures?"
            ),
            "options": [
                "It requires massive statistical datasets that small companies lack.",
                "Its subjective ratings (High/Medium/Low) make it difficult to perform rigorous financial cost-benefit (ROI) justification for executives.",
                "It cannot capture reputational or regulatory impacts.",
                "It takes significantly longer to execute than full Monte Carlo quantitative modeling.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Qualitative ratings are inherently subjective and non-monetary, making precise ROI and cost-benefit "
                "comparisons difficult when requesting major capital funding from a CFO or Board."
            ),
            "distractor_analysis": {
                "0": "That is a weakness of quantitative analysis, not qualitative.",
                "2": "Qualitative actually excels at capturing intangible reputational harm.",
                "3": "Qualitative is faster than quantitative modeling, not slower.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Comparing Risk Assessment Approaches)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "GREATEST", "qualitative-limitations", "ROI"],
        },
        {
            "id": "CISM-D2-022",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A business unit plans to retire an older payment gateway that has three open 'High' risks on the "
                "Risk Register within 60 days. The ISM recommends deploying interim enhanced SIEM monitoring until "
                "decommissioning rather than buying a $200,000 appliance. What risk management principle is this?"
            ),
            "options": [
                "Applying cost-effective compensating controls aligned with the asset's remaining lifecycle and business risk.",
                "Ignoring high risks to reduce IT expenditure.",
                "Violating due care by avoiding permanent mitigation.",
                "Executing risk transference via SIEM alerting.",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "Controls must always be proportional and cost-effective over the asset's lifecycle. Pairing short-term "
                "compensating detective controls with a firm decommissioning date (risk avoidance in 60 days) and "
                "formal Risk Owner sign-off exemplifies mature ISACA risk management."
            ),
            "distractor_analysis": {
                "1": "The risk is not ignored; interim compensating monitoring mitigates exposure until retirement.",
                "2": "Due care requires reasonable, proportional safeguards—not wasteful spending on an expiring asset.",
                "3": "SIEM monitoring is a detective compensating control, not risk transference.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Cost-Effective Risk Treatment)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D2", "compensating-controls", "lifecycle", "cost-effective"],
        },
        {
            "id": "CISM-D2-023",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MULTI_SELECT",
            "stem": (
                "Which TWO factors are essential to define an effective Key Risk Indicator (KRI) threshold "
                "that drives timely executive action?"
            ),
            "options": [
                "Direct correlation to an enterprise risk scenario and defined risk tolerance boundary.",
                "Exclusive reliance on raw packet counts from perimeter firewalls.",
                "Pre-defined trigger thresholds (Green/Amber/Red) tied to accountable escalation actions.",
                "Annual calculation frequency only so trends appear smoother.",
                "Removal of all business context so only IT understands the metric.",
            ],
            "correct_indices": [0, 2],
            "explanation_right": (
                "Effective KRIs must strongly correlate to a material risk scenario within Board risk tolerance AND "
                "have explicit trigger thresholds linked to pre-agreed management escalation actions."
            ),
            "distractor_analysis": {
                "1": "Raw packet counts are vanity noise, not meaningful risk indicators.",
                "3": "Annual measurement is far too slow to serve as an early-warning indicator.",
                "4": "KRIs must be intelligible to business executives, not obfuscated in IT jargon.",
            },
            "official_citation": "ISACA Risk IT Practitioner Guide — KRI Design",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 3,
            "tags": ["D2", "MULTI_SELECT", "KRI", "thresholds"],
        },
        {
            "id": "CISM-D2-024",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization integrates its information security risk management process into the broader "
                "Enterprise Risk Management (ERM) framework. What is the PRIMARY strategic benefit of this integration?"
            ),
            "options": [
                "It allows the CISO to report directly to the Help Desk Manager.",
                "It enables senior management to evaluate cyber risks alongside financial, operational, and strategic risks using a common risk language for capital allocation.",
                "It eliminates the need for technical vulnerability assessments.",
                "It transfers cyber risk responsibility exclusively to the Finance department.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Integrating security risk into ERM aligns risk scoring, taxonomy, and Board reporting so executives "
                "can compare cyber exposures directly against credit, legal, and operational risks when allocating resources."
            ),
            "distractor_analysis": {
                "0": "ERM integration elevates visibility to executive/CRO/Board level, never down to Help Desk.",
                "2": "Technical assessments still feed vital likelihood/vulnerability data into ERM.",
                "3": "ERM shares enterprise governance visibility without stripping security oversight from the ISM.",
            },
            "official_citation": "COSO ERM; ISO 31000:2018; ISACA CISM Review Manual (Ch. 2 — ERM Integration)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "PRIMARY", "ERM-integration", "enterprise-risk"],
        },
        {
            "id": "CISM-D2-025",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an acquisition of a fintech startup, an ISM discovers that a critical open-source "
                "cryptographic library used across 14 microservices is unmaintained and contains a known flaw. "
                "What is the BEST first step in managing this emerging supply-chain risk?"
            ),
            "options": [
                "Publicly disclose the flaw on social media to pressure maintainers.",
                "Assess exploitability, business impact, and exposure across the 14 microservices via SBOM inventory to prioritize mitigation or compensating controls.",
                "Immediately shut down all 14 production microservices without notifying product owners.",
                "Ask the startup's founders to sign an informal email accepting the risk.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Using the Software Bill of Materials (SBOM) to assess actual reachability, business impact, and "
                "exposure across the 14 services enables risk-based remediation or interim compensating controls "
                "(e.g., WAF/isolation) without reckless downtime."
            ),
            "distractor_analysis": {
                "0": "Reckless public disclosure invites active exploitation of your own production systems.",
                "2": "Unilateral production shutdown without BIA/owner consultation causes avoidable revenue loss.",
                "3": "Informal emails are invalid governance; risk acceptance requires formal assessment and Risk Owner approval.",
            },
            "official_citation": "ISACA CISM 2026 ECO Task 2.1 & 2.2 — Emerging Threats & Supply-Chain Vulnerabilities",
            "community_trap_warning": (
                "Avoid the reflex to shut down production immediately when a vulnerability (not an active breach) is found—assess first!"
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D2", "BEST", "SBOM", "supply-chain-risk"],
        },
        {
            "id": "CISM-D2-026",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "HOTSPOT",
            "stem": (
                "HOTSPOT — Metric Classification: A CISO reports to the Audit Committee: 'Zero unapproved "
                "privileged accounts existed during the annual SOX audit cycle.' Classify this metric."
            ),
            "options": [
                "Key Goal Indicator (KGI)",
                "Key Risk Indicator (KRI)",
                "Key Performance Indicator (KPI)",
                "Exposure Factor (EF)",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "This is a lagging outcome confirmation verifying whether an end-state compliance/security goal "
                "was achieved—making it a Key Goal Indicator (KGI)."
            ),
            "distractor_analysis": {
                "1": "A KRI would be a leading early-warning trend (e.g., spike in overdue access revocations).",
                "2": "A KPI measures process efficiency (e.g., average hours to deprovision terminated accounts).",
                "3": "Exposure Factor is the percentage of asset value lost from a specific threat event.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 & Ch. 3 — KGI vs. KPI vs. KRI)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D2", "HOTSPOT", "KGI", "metrics"],
        },
        {
            "id": "CISM-D2-027",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A threat modeling workshop uses the Delphi method to estimate the likelihood of a novel "
                "nation-state supply-chain attack. What is the PRIMARY advantage of the Delphi method in "
                "qualitative risk assessment?"
            ),
            "options": [
                "It eliminates the need for business stakeholders in risk analysis.",
                "It gathers anonymous, iterative expert consensus while minimizing groupthink and dominance by senior personalities.",
                "It automatically calculates exact actuarial ALE dollar figures.",
                "It legally certifies compliance with ISO/IEC 27005.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The Delphi technique uses anonymous, iterative rounds of expert feedback to converge on consensus "
                "estimates without senior executives or vocal individuals intimidating or biasing junior experts."
            ),
            "distractor_analysis": {
                "0": "Business experts are routinely included on the Delphi panel.",
                "2": "Delphi is a structured qualitative/consensus technique, not an actuarial formula.",
                "3": "Delphi is an estimation method, not a certification.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Risk Analysis Techniques); ISO/IEC 31010",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D2", "PRIMARY", "Delphi-method", "qualitative-risk"],
        },
        {
            "id": "CISM-D2-028",
            "domain_id": "D2",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A risk assessment calculates Inherent Risk = Critical (25/25) and Residual Risk = Low (4/25) "
                "based on five preventive controls. Six months later, one of those five controls is silently "
                "disabled during an IT upgrade. What happens to the asset's risk profile?"
            ),
            "options": [
                "Inherent Risk increases while Residual Risk stays Low.",
                "Inherent Risk remains unchanged, while Residual Risk increases because control effectiveness degraded.",
                "Both Inherent Risk and Residual Risk drop to zero.",
                "Risk Appetite automatically expands to match the new exposure.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Inherent Risk is the raw risk BEFORE any controls exist—disabling a control does not change Inherent "
                "Risk, but it directly elevates Residual Risk (the risk remaining after controls)."
            ),
            "distractor_analysis": {
                "0": "Reversed: Inherent risk is independent of controls; Residual risk moves when controls fail.",
                "2": "Disabling controls increases risk; it never lowers it.",
                "3": "Risk appetite is a Board strategic boundary and never expands silently on its own.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 2 — Inherent vs. Residual Risk)",
            "community_trap_warning": (
                "Common exam confusion: changing controls ONLY alters Residual Risk—never Inherent Risk!"
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D2", "inherent-vs-residual", "control-drift"],
        },
    ]



def _build_questions_d3_a() -> list[dict[str, Any]]:
    """Domain 3 Part A: Security Program, Policy Stack & 2026 Information Security Architecture (23 items)."""
    return [
        {
            "id": "CISM-D3-001",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Under the 2026 CISM Exam Content Outline, an organization is building a unified Information "
                "Security Architecture to replace dozens of siloed point tools. Using SABSA, what should the "
                "Information Security Manager establish FIRST?"
            ),
            "options": [
                "Select a single next-generation firewall vendor across all regional offices.",
                "Define the Contextual and Conceptual business attributes and protection requirements traceable to organizational goals.",
                "Write Linux kernel hardening scripts for production Kubernetes nodes.",
                "Negotiate enterprise SIEM ingestion discounts with cloud providers.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "SABSA is strictly top-down and business-driven: Contextual (business view) and Conceptual (business "
                "attributes & trust architecture) layers MUST precede Logical, Physical, and Component vendor choices."
            ),
            "distractor_analysis": {
                "0": "Component-layer vendor selection before defining business attributes violates SABSA traceability.",
                "2": "Physical/Operational hardening belongs downstream after Logical architecture is defined.",
                "3": "Commercial procurement comes after architectural requirements are established.",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Information Security Architecture; SABSA Enterprise Security Architecture",
            "community_trap_warning": (
                "Engineers frequently jump straight to component/tool standardization (firewalls, SIEM). Under 2026 ECO "
                "and SABSA, Contextual/Conceptual business requirements ALWAYS come first."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D3", "FIRST", "2026-ECO", "SABSA", "security-architecture"],
        },
        {
            "id": "CISM-D3-002",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Why should specific cryptographic algorithms (such as AES-256 and TLS 1.3) be documented in "
                "Information Security Standards rather than in the Board-approved Information Security Policy?"
            ),
            "options": [
                "Because standards are optional while policies are legally binding.",
                "Because policies should remain high-level, stable expressions of management intent, whereas standards can be updated rapidly as technology evolves without requiring full Board re-approval.",
                "Because external auditors only review policies and ignore standards.",
                "Because standards apply exclusively to third-party vendors.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Policies articulate enduring strategic intent and rarely change; Standards supply mandatory, "
                "measurable technical specifications that can evolve agilely as cryptographic guidance shifts."
            ),
            "distractor_analysis": {
                "0": "False! Standards are MANDATORY (only Guidelines are optional).",
                "2": "Auditors test compliance against both policies AND mandatory standards/procedures.",
                "3": "Standards govern internal systems, staff, and vendors alike.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Policy, Standards, Procedures & Guidelines)",
            "community_trap_warning": (
                "Watch for the classic trap confusing Standards (mandatory) with Guidelines (optional)."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "policy-hierarchy", "standards"],
        },
        {
            "id": "CISM-D3-003",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization is transitioning from a flat perimeter-based corporate network to a Zero Trust "
                "Architecture (NIST SP 800-207) under the 2026 CISM Security Architecture domain. Which core "
                "principle BEST defines Zero Trust?"
            ),
            "options": [
                "Eliminating all firewalls and relying exclusively on endpoint antivirus.",
                "Never granting implicit trust based on network location; continuously authenticating, authorizing, and enforcing least-privilege access per session/resource.",
                "Requiring all remote employees to tunnel traffic through a single legacy corporate VPN concentrator.",
                "Disabling internal east-west encryption to simplify packet inspection.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "NIST SP 800-207 Zero Trust removes implicit network-location trust, enforcing dynamic per-session "
                "verification through a Policy Engine (PE), Policy Administrator (PA), and Policy Enforcement Point (PEP) "
                "with microsegmentation and least privilege."
            ),
            "distractor_analysis": {
                "0": "Zero Trust augments segmentation and identity verification; it does not abolish network controls.",
                "2": "Legacy VPN backhauling reinforces obsolete perimeter trust rather than Zero Trust.",
                "3": "Zero Trust requires ubiquitous encryption in transit, including east-west traffic.",
            },
            "official_citation": "NIST SP 800-207 (Zero Trust Architecture); ISACA CISM 2026 ECO D3 — Information Security Architecture",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "BEST", "2026-ECO", "zero-trust", "NIST-800-207"],
        },
        {
            "id": "CISM-D3-004",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "What is the PRIMARY purpose of an Information Asset Classification Scheme within an Information "
                "Security Program?"
            ),
            "options": [
                "To classify all corporate data at the highest restriction tier so nothing is overlooked.",
                "To apply cost-effective, commensurate security controls proportional to each asset's business value, sensitivity, and regulatory requirements.",
                "To shift data ownership from business units to the IT database team.",
                "To satisfy firewall logging retention limits.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Asset classification prevents both under-protection of crown-jewel assets and wasteful over-protection "
                "of public/low-value data, ensuring proportional, cost-effective safeguards across the data lifecycle."
            ),
            "distractor_analysis": {
                "0": "Over-classification wastes massive security budget and cripples business productivity.",
                "2": "Business/Data Owners ALWAYS retain ownership; IT acts strictly as Custodian.",
                "3": "Log retention is a downstream compliance control derived from classification, not its primary purpose.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Information Asset Classification); ISO/IEC 27002:2022 5.12",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "PRIMARY", "asset-classification", "cost-effective"],
        },
        {
            "id": "CISM-D3-005",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A hospital operates an FDA-certified MRI imaging workstation running an end-of-life operating "
                "system that cannot be patched without voiding medical safety certification. What is the BEST "
                "control strategy for the Information Security Manager to recommend?"
            ),
            "options": [
                "Force-install OS patches anyway to satisfy vulnerability SLA metrics.",
                "Implement compensating controls (strict network microsegmentation/VLAN isolation, allowlisting, dedicated monitoring) and obtain formal Risk Owner approval for residual risk.",
                "Decommission the MRI machine immediately without clinical consultation.",
                "Ignore the workstation because medical devices are exempt from security programs.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "When a primary control (OS patching) cannot be implemented due to safety/regulatory constraints, "
                "the textbook ISACA solution is layered **compensating controls** combined with formal Risk Owner "
                "acceptance of the residual risk."
            ),
            "distractor_analysis": {
                "0": "Technician trap: voiding FDA safety certification directly endangers human life (violating Rule #1).",
                "2": "Halting life-critical patient care without clinical authority causes catastrophic impact.",
                "3": "Unpatched medical devices are prime ransomware pivots and must be governed via compensating controls.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Compensating Controls); ISO/IEC 27002:2022",
            "community_trap_warning": (
                "Community forums sometimes debate force-patching vs isolating. Remember ISACA's hierarchy: human safety "
                "and business mission come first; compensating controls + Risk Owner sign-off is ALWAYS the CISM gold answer."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "BEST", "compensating-controls", "legacy-systems"],
        },
        {
            "id": "CISM-D3-006",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A business unit requests an exception to the Enterprise Encryption Standard for a 90-day pilot "
                "analytics project. Which set of elements MUST be present before an exception can be granted?"
            ),
            "options": [
                "A verbal agreement from the IT Director and an email to the SOC.",
                "Documented business justification, risk assessment, compensating controls, explicit expiration date, and accountable Risk Owner sign-off.",
                "A signed statement by the ISM absorbing all liability for the pilot.",
                "Approval from the external penetration testing vendor.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Policy/standard exceptions must be governed rigorously: business justification, risk analysis, "
                "compensating controls, firm expiration date (never indefinite), and formal Risk Owner signature."
            ),
            "distractor_analysis": {
                "0": "Informal verbal waivers break auditability and accountability.",
                "2": "The ISM advises on risk and tracks exceptions; the ISM NEVER absorbs business risk liability.",
                "3": "External vendors hold zero internal governance authority.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Policy Exceptions & Waivers)",
            "community_trap_warning": (
                "Watch for distractors letting the CISO/ISM sign off on policy waivers solo. Every exception requires "
                "risk assessment, compensating controls, an expiration date, and Business Risk Owner sign-off."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "policy-exception", "compensating-controls"],
        },
        {
            "id": "CISM-D3-007",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization has completed 100% annual security awareness video training for three consecutive "
                "years, yet employee click rates on phishing simulations remain above 28%. What is the BEST "
                "action for the Information Security Manager to take?"
            ),
            "options": [
                "Lengthen the annual compliance video from 30 minutes to 2 hours.",
                "Redesign the awareness program around continuous, role-based, interactive micro-learning tailored to job-specific threats and track behavioral metrics (report rate vs. click rate).",
                "Fine every employee $250 who clicks a simulated phishing link.",
                "Eliminate awareness training because humans cannot be trained.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Annual generic checkbox videos fail to change behavior. Effective awareness programs are role-based, "
                "continuous, practical, and evaluated on behavioral outcomes (phishing reporting rate, incident reduction)."
            ),
            "distractor_analysis": {
                "0": "Longer generic videos worsen learner fatigue and reduce retention.",
                "2": "Purely punitive fines foster fear and discourage staff from reporting genuine breaches.",
                "3": "Awareness is a mandatory administrative control required by ISO 27001 and regulatory mandates.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Security Awareness & Training); NIST SP 800-50r1",
            "community_trap_warning": (
                "Watch out for 'make training longer' or 'punish clickers.' ISACA emphasizes role-based, continuous, "
                "behavior-measured awareness reinforced by leadership."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "BEST", "security-awareness", "behavioral-metrics"],
        },
        {
            "id": "CISM-D3-008",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which document provides the Information Security Manager with formal organizational authority, "
                "scope, mission, and executive sponsorship to build and operate the Information Security Program?"
            ),
            "options": [
                "The Standard Operating Procedure (SOP) Manual",
                "The Senior-Management-Approved Information Security Program Charter",
                "The Annual Vulnerability Scan Summary",
                "The IT Service Desk Escalation Matrix",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The Information Security Program Charter, sponsored and approved by Senior Management/Board, formally "
                "establishes the program's mandate, authority, boundaries, and governance accountability."
            ),
            "distractor_analysis": {
                "0": "SOPs detail operational execution steps, not executive authority.",
                "2": "Vulnerability scans provide technical telemetry, not governance authority.",
                "3": "Escalation matrices support operational triage, not enterprise program mandate.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Information Security Program Charter)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "program-charter", "authority"],
        },
        {
            "id": "CISM-D3-009",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "In the 2026 CISM Information Security Architecture model, a security architect embeds standardized "
                "cloud landing zones (pre-configured IAM guardrails, KMS encryption, immutable logging, egress "
                "filtering) as reusable blueprints for all product teams. What is the PRIMARY program advantage?"
            ),
            "options": [
                "Developers no longer require security code reviews.",
                "Consistent, repeatable secure-by-design enforcement at scale that reduces misconfiguration risk and lowers operational support costs.",
                "Elimination of all third-party cloud vendor dependencies.",
                "Automatic compliance with every international privacy law without Legal review.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Reusable Security Reference Architectures (like paved cloud landing zones) bake controls into "
                "infrastructure-as-code blueprints—reducing drift, preventing misconfigurations early, and optimizing program resources."
            ),
            "distractor_analysis": {
                "0": "Application logic flaws still require secure SDLC / code reviews.",
                "2": "Landing zones govern cloud usage; they do not eliminate hyperscaler dependencies.",
                "3": "Privacy compliance requires legal governance and data-handling controls beyond infrastructure blueprints.",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Information Security Architecture & Reference Architectures",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D3", "PRIMARY", "2026-ECO", "reference-architecture", "landing-zones"],
        },
        {
            "id": "CISM-D3-010",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an SDLC review, the ISM discovers that security testing only occurs two days before "
                "production release, frequently forcing costly last-minute delays or risky unpatched launches. "
                "What is the BEST long-term solution?"
            ),
            "options": [
                "Hire double the number of external penetration testers to work weekends before release.",
                "Integrate security architecture reviews, threat modeling, and automated SAST/DAST/SCA gates early across every phase of the SDLC (Shift-Left / DevSecOps).",
                "Exempt urgent revenue releases from all security testing.",
                "Require developers to sign liability waivers for production bugs.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Remediation costs rise exponentially the later a flaw is discovered in the SDLC. Embedding security "
                "requirements, threat modeling, architecture review, and automated testing from design onward fixes "
                "flaws cheaply and prevents release bottlenecks."
            ),
            "distractor_analysis": {
                "0": "Throwing weekend contractors at late-stage defects treats the symptom at huge expense.",
                "2": "Skipping security for revenue apps exposes critical business assets to breach.",
                "3": "Developer liability waivers are unenforceable and destroy engineering culture.",
            },
            "official_citation": "NIST SP 800-218 (SSDF); ISACA CISM Review Manual (Ch. 3 — Integrating Security into SDLC)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "BEST", "SDLC", "DevSecOps", "shift-left"],
        },
        {
            "id": "CISM-D3-011",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "HOTSPOT",
            "stem": (
                "HOTSPOT — Role Boundary Check: A bank's Chief Credit Officer decides that loan underwriting files "
                "must be labeled 'Confidential' and retained for 7 years; the Database Administrator configures TDE "
                "encryption and automated archival backups. Which role is the Database Administrator fulfilling?"
            ),
            "options": [
                "Data Custodian",
                "Data Owner",
                "Risk Owner",
                "Governance Steering Chair",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "The Data Custodian (IT/DBA) implements, operates, and maintains the technical safeguards, backups, "
                "and access controls strictly according to the classification and rules set by the Data Owner (Chief Credit Officer)."
            ),
            "distractor_analysis": {
                "1": "The Chief Credit Officer is the Data Owner (determines classification and access rules).",
                "2": "The Risk Owner is the business executive accountable for risk decisions.",
                "3": "Steering Chair oversees cross-functional governance alignment.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Data Owner vs. Data Custodian)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D3", "HOTSPOT", "custodian", "data-owner"],
        },
        {
            "id": "CISM-D3-012",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization adopts a Single Sign-On (SSO) portal and deploys a SIEM that triggers an alert "
                "whenever an administrator creates a new privileged role, paired with an automated playbook that "
                "suspends unauthorized accounts. How are the SIEM alert and automated suspension classified?"
            ),
            "options": [
                "Deterrent and Preventive",
                "Detective (SIEM alert) and Corrective (automated suspension)",
                "Compensating and Physical",
                "Preventive and Deterrent",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The SIEM alert detects the event after/during occurrence (Detective control), while the automated "
                "account suspension remedies and restores the compliant state (Corrective control)."
            ),
            "distractor_analysis": {
                "0": "Neither warns the user beforehand (deterrent) nor stops the initial account creation (preventive).",
                "2": "Both are logical/technical controls, not physical.",
                "3": "The unauthorized creation already occurred before detection and remediation.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Security Control Categories & Functions)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "control-types", "detective", "corrective"],
        },
        {
            "id": "CISM-D3-013",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following is the MOST reliable method to verify that deployed security controls are "
                "operating effectively against realistic adversarial tactics (not merely configured properly on paper)?"
            ),
            "options": [
                "Reviewing vendor marketing whitepapers.",
                "Conducting periodic red-team exercises, adversary emulation / penetration tests, and continuous Breach & Attack Simulation (BAS).",
                "Asking system administrators to complete an annual self-attestation checkbox.",
                "Checking that security software licenses have not expired.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Realistic adversary testing (penetration testing, red teaming, BAS) validates real-world operating "
                "effectiveness across people, processes, and technology—far exceeding paper reviews or self-attestations."
            ),
            "distractor_analysis": {
                "0": "Marketing collateral proves zero operational efficacy in your environment.",
                "2": "Self-attestations suffer from bias and blind spots.",
                "3": "Active licenses confirm billing, not effective configuration or detection.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Control Effectiveness Testing); NIST SP 800-53A",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "MOST", "control-testing", "red-team", "BAS"],
        },
        {
            "id": "CISM-D3-014",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A small finance team has only two staff members, making strict Separation of Duties (SoD) between "
                "invoice entry and wire-transfer approval impossible without hiring additional headcount. What is "
                "the BEST CISM recommendation?"
            ),
            "options": [
                "Eliminate invoice approvals to accelerate vendor payments.",
                "Implement compensating detective controls such as mandatory independent supervisory review, automated dual-control alerts, and periodic audit log reconciliation.",
                "Hire two full-time accountants regardless of budget constraints.",
                "Transfer wire-transfer operations to an unvetted offshore freelancer.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "When staffing limits make strict preventive SoD impractical, compensating detective controls "
                "(independent supervisory reconciliation, immutable transaction audit logs, automated anomaly alerts) "
                "mitigate fraud risk cost-effectively."
            ),
            "distractor_analysis": {
                "0": "Removing approvals dramatically escalates internal fraud exposure.",
                "2": "Ignoring budget constraints violates cost-effectiveness when compensating controls suffice.",
                "3": "Unvetted outsourcing introduces severe third-party and fraud risks.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Separation of Duties & Compensating Controls)",
            "community_trap_warning": (
                "Classic ISACA small-team SoD scenario: ALWAYS pair infeasible SoD with independent supervisory review / "
                "audit trail reconciliation as compensating controls."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "BEST", "separation-of-duties", "compensating-controls"],
        },
        {
            "id": "CISM-D3-015",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An enterprise is migrating sensitive R&D data to a Software-as-a-Service (SaaS) platform. Under "
                "the Cloud Shared Responsibility Model, which security obligation ALWAYS remains the responsibility "
                "of the customer organization—even in SaaS?"
            ),
            "options": [
                "Physical perimeter security of the hyperscaler's data center.",
                "Hypervisor and host operating system patching.",
                "Data classification, user identity/access governance, endpoint security, and compliance accountability.",
                "Replacing failed storage drives inside the SaaS vendor's server racks.",
            ],
            "correct_indices": [2],
            "explanation_right": (
                "Across IaaS, PaaS, and SaaS, the customer ALWAYS retains responsibility for its own Data, "
                "Identity & Access governance, client endpoints, configuration choices, and regulatory accountability."
            ),
            "distractor_analysis": {
                "0": "Physical data center security is the Cloud Service Provider's responsibility.",
                "1": "Host OS and hypervisor patching belong to the SaaS provider.",
                "3": "Physical hardware maintenance belongs exclusively to the provider.",
            },
            "official_citation": "ISACA Cloud Security Governance; ISO/IEC 27017; ISACA CISM 2026 ECO D3",
            "community_trap_warning": (
                "Many candidates assume SaaS transfers data/IAM responsibility to the cloud vendor. Under every cloud "
                "model (IaaS, PaaS, SaaS), the customer ALWAYS owns Data, Identity/Access governance, and compliance."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "cloud-shared-responsibility", "SaaS"],
        },
        {
            "id": "CISM-D3-016",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization's Change Management process allows emergency security patches to be deployed to "
                "production without prior Change Advisory Board (CAB) meetings during an active zero-day exploitation. "
                "What governance requirement MUST still be enforced for emergency changes?"
            ),
            "options": [
                "No documentation is required because it was an emergency.",
                "Pre-authorized emergency approval, rapid impact/rollback planning, and mandatory post-implementation review and documentation.",
                "Wait 14 days for the next routine CAB meeting regardless of active exploitation.",
                "Allow any junior developer to push emergency patches directly without logging.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Emergency changes bypass standard scheduling lead times, NEVER governance accountability. They require "
                "expedited authorized approval, rollback readiness, and mandatory retroactive CAB documentation and review."
            ),
            "distractor_analysis": {
                "0": "Undocumented emergency changes create audit failures, config drift, and outage blind spots.",
                "2": "Waiting 14 days during active exploitation leaves critical assets exposed to breach.",
                "3": "Unlogged, unauthorized pushes violate change control and segregation of duties.",
            },
            "official_citation": "COBIT 2019 BAI06 (Managed IT Changes); ISACA CISM Review Manual Ch. 3",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "change-management", "emergency-change"],
        },
        {
            "id": "CISM-D3-017",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When retiring and disposing of enterprise storage arrays that previously held Restricted patient "
                "health records, what is the MOST important factor determining the media sanitization method?"
            ),
            "options": [
                "The resale value of the used hard drives on secondary markets.",
                "The highest classification level of data ever stored on the media and applicable legal/regulatory sanitization standards (e.g., NIST SP 800-88 Purge/Destroy).",
                "The personal preference of the warehouse logistics coordinator.",
                "Simply executing a quick file-system format so drives can be donated.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Media sanitization (Clear, Purge, or Destroy per NIST SP 800-88r1) is dictated strictly by the highest "
                "data classification ever stored on the media plus regulatory retention/destruction rules—backed by a "
                "Certificate of Destruction."
            ),
            "distractor_analysis": {
                "0": "Resale revenue never outweighs the risk of unrecoverable data breach fines.",
                "2": "Discretionary handling violates mandatory data lifecycle standards.",
                "3": "Quick formatting leaves recoverable raw data blocks intact (forensically trivial to recover).",
            },
            "official_citation": "NIST SP 800-88r1 (Guidelines for Media Sanitization); ISACA CISM Review Manual Ch. 3",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "MOST", "data-lifecycle", "media-sanitization"],
        },
        {
            "id": "CISM-D3-018",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A Chief Information Security Officer discovers that three business units independently bought "
                "overlapping vulnerability scanners and threat-intelligence feeds, wasting $600,000 annually. "
                "What is the BEST program management remedy?"
            ),
            "options": [
                "Cancel all security vendor contracts immediately.",
                "Perform a security capability and architecture rationalization review to consolidate overlapping tools into shared enterprise services aligned with Security Architecture.",
                "Allow each business unit to keep its tools so they stay happy.",
                "Transfer the $600,000 overspend into the IT Help Desk budget.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Resource optimization is a core ISACA program objective. Consolidating redundant point tools into "
                "shared architectural capabilities eliminates waste, improves telemetry correlation, and reduces staff overhead."
            ),
            "distractor_analysis": {
                "0": "Canceling contracts without transition leaves visibility gaps.",
                "2": "Tolerating redundant spend violates governance resource optimization.",
                "3": "Accounting reclassification fails to resolve architectural fragmentation.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Security Program Resource Management); COBIT 2019 APO06",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 2,
            "tags": ["D3", "BEST", "resource-optimization", "tool-rationalization"],
        },
        {
            "id": "CISM-D3-019",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "In SABSA Information Security Architecture (2026 ECO), which architectural layer bridges abstract "
                "business protection attributes (Conceptual) and concrete vendor/platform builds (Physical) by "
                "defining vendor-neutral security services such as identity federation, encryption services, and "
                "audit logging?"
            ),
            "options": [
                "Contextual Security Architecture",
                "Logical Security Architecture",
                "Component Security Architecture",
                "Operational Security Architecture",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The Logical Security Architecture (Designer's View) defines vendor-neutral security services, "
                "domain boundaries, entity schemas, and processing flows—translating Conceptual attributes into "
                "blueprints ready for Physical implementation."
            ),
            "distractor_analysis": {
                "0": "Contextual is Layer 1 (Business View — assets and business drivers).",
                "2": "Component is Layer 5 (Tradesman's View — specific vendor products/SDKs).",
                "3": "Operational is Layer 6 (Service Manager's View — ongoing operations and assurance).",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Information Security Architecture; SABSA Matrix",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 4,
            "tags": ["D3", "2026-ECO", "SABSA", "logical-architecture"],
        },
        {
            "id": "CISM-D3-020",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "DRAG_DROP",
            "stem": (
                "Arrange the four levels of the ISACA Governance Documentation Hierarchy from HIGHEST strategic "
                "level (broadest/most stable) to MOST granular/advisory:"
            ),
            "options": [
                "Procedures (Mandatory step-by-step operational instructions)",
                "Guidelines (Optional best-practice recommendations)",
                "Policies (Mandatory high-level statements of senior management intent)",
                "Standards (Mandatory specific, measurable rules/configurations)",
            ],
            "correct_indices": [2, 3, 0, 1],
            "explanation_right": (
                "ISACA's governance documentation hierarchy flows top-down: Policies (highest/broadest mandatory) → "
                "Standards (mandatory technical/operational baselines) → Procedures (mandatory step-by-step execution) → "
                "Guidelines (optional advisory recommendations)."
            ),
            "distractor_analysis": {
                "0": "Level 3: Operational step-by-step instructions implementing policies and standards.",
                "1": "Level 4: Advisory/optional best practices when no strict standard mandates one path.",
                "2": "Level 1: Senior management's high-level strategic mandate.",
                "3": "Level 2: Specific mandatory requirements supporting policy enforcement.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Policy Hierarchy)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D3", "DRAG_DROP", "policy-hierarchy"],
        },
        {
            "id": "CISM-D3-021",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization's Identity and Access Management (IAM) review finds that 14% of employees who "
                "transferred departments over the past year still retain elevated access from their former roles "
                "('privilege creep'). Which control is MOST effective at preventing privilege creep systemically?"
            ),
            "options": [
                "Sending quarterly reminder emails asking staff to voluntarily surrender old permissions.",
                "Integrating HR lifecycle events (Joiner-Mover-Leaver) with Role-Based Access Control (RBAC) and automated periodic access recertification by data owners.",
                "Requiring all employees to change passwords every 30 days.",
                "Deploying a network intrusion detection system (IDS).",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Automating HR Joiner-Mover-Leaver workflows coupled with RBAC prevents old permissions from lingering "
                "during transfers, while periodic owner recertification catches residual exceptions."
            ),
            "distractor_analysis": {
                "0": "Voluntary self-removal is unreliable and non-auditable.",
                "2": "Password rotation does nothing to revoke excessive role permissions.",
                "3": "IDS inspects network traffic and cannot prevent authorized-but-excessive privilege creep.",
            },
            "official_citation": "ISO/IEC 27002:2022 Controls 5.15–5.18; ISACA CISM Review Manual Ch. 3",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "MOST", "IAM", "privilege-creep", "RBAC"],
        },
        {
            "id": "CISM-D3-022",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A security team is short-staffed and unable to maintain 24×7 SOC monitoring internally. What "
                "should the ISM do FIRST before signing a contract with a Managed Detection and Response (MDR) provider?"
            ),
            "options": [
                "Grant the MDR provider domain-administrator rights immediately for a live trial.",
                "Perform a make-vs-buy business case, define clear security/SLA requirements, and conduct formal vendor due diligence (including SOC 2 Type II review).",
                "Select the lowest-cost vendor to maximize short-term budget savings.",
                "Dissolve the internal security team completely to eliminate payroll cost.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Before engaging any security service provider, the ISM must justify the decision (business case/TCO), "
                "define measurable SLAs and security requirements, and execute thorough due diligence."
            ),
            "distractor_analysis": {
                "0": "Granting domain admin before contracting/due diligence violates least privilege and governance.",
                "2": "Lowest price often sacrifices coverage, response SLAs, and maturity.",
                "3": "Internal security governance and oversight roles must ALWAYS be retained—accountability cannot be outsourced.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Outsourcing & Third-Party Service Providers)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "FIRST", "MDR", "due-diligence", "outsourcing"],
        },
        {
            "id": "CISM-D3-023",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "What is the PRIMARY purpose of Defense-in-Depth within an enterprise Information Security "
                "Architecture (2026 ECO)?"
            ),
            "options": [
                "Buying the single most expensive perimeter firewall available.",
                "Layering independent, complementary preventive, detective, and corrective controls so the failure of any single safeguard does not result in full compromise.",
                "Obscuring internal IP addresses through security-by-obscurity alone.",
                "Slowing down authorized business users to prevent mistakes.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Defense-in-Depth layers diverse, independent controls across identity, endpoint, network, application, "
                "and data tiers so no single point of failure yields catastrophic breach."
            ),
            "distractor_analysis": {
                "0": "Relying on a single perimeter device is a classic single point of failure.",
                "2": "Security-by-obscurity is fragile and never substitutes for layered controls.",
                "3": "Good architecture balances security with business usability.",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Information Security Architecture; NIST SP 800-160",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D3", "PRIMARY", "2026-ECO", "defense-in-depth"],
        },
    ]


def _build_questions_d3_b() -> list[dict[str, Any]]:
    """Domain 3 Part B: Third-Party/Nth-Party, Metrics, Data Protection & Program Operations (23 items)."""
    return [
        {
            "id": "CISM-D3-024",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization is finalizing a five-year contract with a cloud payroll processor handling "
                "sensitive employee PII. Which independent assurance artifact provides the GREATEST confidence "
                "that the vendor's security controls operate effectively over time?"
            ),
            "options": [
                "A vendor-completed self-assessment questionnaire (SIG Lite).",
                "A recent independent SOC 2 Type II report covering relevant Trust Services Criteria with clean opinion and reviewed complementary user entity controls (CUECs).",
                "A SOC 2 Type I report dated 18 months ago.",
                "A marketing brochure stating 'military-grade encryption.'",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A SOC 2 Type II report is issued by an independent CPA firm and tests both control design AND "
                "operating effectiveness across an observation window (typically 6–12 months). Reviewing CUECs also "
                "ensures the customer implements its own required side of controls."
            ),
            "distractor_analysis": {
                "0": "Self-assessments lack independent verification.",
                "2": "SOC 2 Type I only assesses design at a single point in time (and 18 months old is stale).",
                "3": "Marketing claims provide zero audit assurance.",
            },
            "official_citation": "AICPA Trust Services Criteria; ISACA CISM Review Manual (Ch. 3 — Third-Party Assurance)",
            "community_trap_warning": (
                "Always distinguish SOC 1 (financial reporting) vs SOC 2 (security/availability/confidentiality/privacy) "
                "AND Type I (point-in-time design) vs Type II (operating effectiveness over time)."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "GREATEST", "SOC2-Type-II", "third-party"],
        },
        {
            "id": "CISM-D3-025",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A critical SaaS vendor quietly subcontracts database hosting and customer-support analytics to "
                "an unvetted fourth-party sub-processor located in a high-risk jurisdiction. Which contractual "
                "clause should the ISM ensure is included in all future vendor agreements to govern nth-party risk?"
            ),
            "options": [
                "A clause banning the vendor from using any software libraries.",
                "Mandatory prior written disclosure/approval of fourth-party sub-processors, contractual flow-down of equivalent security controls, and right-to-audit/termination rights.",
                "A requirement that the vendor's CEO attend quarterly internal staff meetings.",
                "A waiver relieving the vendor of liability for subcontractor breaches.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Governing fourth- and nth-party supply chains requires contractual visibility (sub-processor disclosure "
                "and objection/approval rights), mandatory flow-down of security/privacy obligations, and enforceable "
                "audit/exit rights."
            ),
            "distractor_analysis": {
                "0": "Unrealistic and unworkable in modern software ecosystems.",
                "2": "Attending meetings does not create enforceable subcontractor governance.",
                "3": "Waiving vendor liability for subcontractors transfers catastrophic unmitigated risk onto you.",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Third-Party & Nth-Party Management; GDPR Art. 28",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D3", "nth-party", "fourth-party", "contract-clauses"],
        },
        {
            "id": "CISM-D3-026",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A critical cloud vendor announces an abrupt 400% price hike and simultaneously suffers repeated "
                "availability outages, but the enterprise cannot leave because its data is trapped in a proprietary "
                "format with no migration plan. What third-party governance artifact was MISSING before onboarding?"
            ),
            "options": [
                "A Penetration Test Rules of Engagement document.",
                "A documented Vendor Exit Strategy and contractual data-portability / termination-assistance clauses.",
                "A physical site visit checklist.",
                "An employee Acceptable Use Policy (AUP).",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Third-party risk management spans the entire lifecycle—including offboarding. A pre-planned Exit "
                "Strategy with contractual data portability, transition assistance, and certified data destruction "
                "prevents dangerous vendor lock-in."
            ),
            "distractor_analysis": {
                "0": "Pen test ROE addresses security testing scope, not commercial/operational exit.",
                "2": "Physical site visits do not mitigate proprietary format lock-in.",
                "3": "Internal AUPs govern employees, not SaaS vendor termination.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Third-Party Lifecycle & Offboarding); EU DORA Art. 28",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D3", "vendor-exit-strategy", "lock-in", "third-party"],
        },
        {
            "id": "CISM-D3-027",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An Information Security Manager presents a quarterly dashboard to the Board of Directors containing "
                "40 pages of raw IDS signatures triggered, TCP ports scanned, and antivirus quarantines. Board "
                "members express frustration that they cannot tell if the company is safer. What is the BEST improvement?"
            ),
            "options": [
                "Add 20 more pages of packet capture graphs for completeness.",
                "Reframe the Board report into concise, business-aligned KGIs, KPIs, and KRIs showing risk posture trends against Board risk appetite and strategic goals.",
                "Stop reporting security metrics to the Board entirely.",
                "Require Board members to take a network engineering bootcamp.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Executive metrics must be meaningful to the target audience: concise, trend-oriented, tied to "
                "enterprise risk appetite and business goals—never raw operational vanity counts."
            ),
            "distractor_analysis": {
                "0": "More technical noise worsens executive disengagement.",
                "2": "Withholding reporting violates governance transparency and Board fiduciary oversight.",
                "3": "Security leadership must speak the language of the business, not force the Board to learn packet analysis.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Security Metrics & Reporting); COBIT 2019",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "BEST", "board-reporting", "metrics"],
        },
        {
            "id": "CISM-D3-028",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When negotiating a Service Level Agreement (SLA) with an outsourced cloud service provider handling "
                "EU customer records, why MUST the vendor's breach notification SLA (e.g., 24 hours) be strictly "
                "shorter than the regulatory reporting window (e.g., GDPR's 72 hours)?"
            ),
            "options": [
                "So the vendor can charge higher emergency fees.",
                "To give the contracting organization adequate time to validate scope, consult Legal Counsel, and submit accurate regulatory notifications within the statutory 72-hour deadline.",
                "Because GDPR requires vendors to notify regulators directly without telling the customer.",
                "To prevent the SOC from having to preserve forensic logs.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The Data Controller (your organization) owns the 72-hour regulatory clock. If the vendor waits 72 hours "
                "to notify you, you automatically miss the statutory deadline without time to investigate or consult Legal."
            ),
            "distractor_analysis": {
                "0": "Commercial fee structures are irrelevant to compliance timing.",
                "2": "Under GDPR Art. 33, the processor notifies the controller without undue delay, and the controller notifies the supervisory authority.",
                "3": "Forensic logging remains mandatory regardless of notification timing.",
            },
            "official_citation": "GDPR Art. 33(2); ISACA CISM Review Manual (Ch. 3 — Vendor SLAs)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "SLA", "breach-notification", "GDPR"],
        },
        {
            "id": "CISM-D3-029",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A global conglomerate acquires a mid-sized logistics company whose IT environment uses completely "
                "different identity stores, network trust zones, and logging standards. Under the 2026 ECO "
                "Information Security Architecture domain, what should the ISM do FIRST before connecting the "
                "acquired network to the parent corporate backbone?"
            ),
            "options": [
                "Establish a direct site-to-site VPN tunnel immediately so employees can share files on Day 1.",
                "Keep the networks segmented/quarantined while conducting an architectural, risk, and threat assessment to harmonize security baselines before integration.",
                "Format and reimage every laptop in the acquired company on Day 1.",
                "Wait until the acquired firm's existing antivirus licenses expire in 18 months.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "M&A network interconnection is a top lateral-movement vector (many acquired firms carry undisclosed "
                "compromises). Maintain strict boundary segmentation while assessing architecture, threats, and control "
                "gaps before permitting trusted interconnection."
            ),
            "distractor_analysis": {
                "0": "Technician/business-pressure trap: blind Day-1 network peering lets latent ransomware spread straight into the parent network.",
                "2": "Mass reimaging halts acquired business operations unnecessarily before assessment.",
                "3": "Waiting 18 months leaves governance and visibility fragmented.",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Information Security Architecture & M&A Integration",
            "community_trap_warning": (
                "Never connect an acquired company's network directly to the parent backbone on Day 1! Always isolate/segment "
                "first and perform a security architecture & risk assessment."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D3", "FIRST", "2026-ECO", "M&A", "segmentation"],
        },
        {
            "id": "CISM-D3-030",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following is the MOST critical prerequisite before deploying an enterprise Data Loss "
                "Prevention (DLP) solution across email, endpoints, and cloud storage?"
            ),
            "options": [
                "Blocking all outbound HTTPS traffic for 30 days.",
                "Establishing an enterprise data classification policy, inventory of sensitive data repositories, and data-owner handling rules.",
                "Configuring DLP in hard-block mode on Day 1 without a baseline.",
                "Purchasing maximum storage capacity for raw packet captures.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "DLP policies are meaningless unless the enterprise first knows WHAT sensitive data exists, WHERE it "
                "resides, HOW it is classified, and WHAT handling rules Data Owners authorize. (And always deploy in "
                "monitor/audit mode first before enforcing blocks!)"
            ),
            "distractor_analysis": {
                "0": "Blocking outbound HTTPS breaks modern enterprise operations immediately.",
                "2": "Day-1 hard-blocking without tuning generates massive false positives and halts legitimate business.",
                "3": "Storage sizing is secondary to classification and policy definition.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Data Classification & DLP Implementation)",
            "community_trap_warning": (
                "Community trap: turning on DLP blocking immediately. ISACA ALWAYS requires data classification & discovery "
                "first, followed by monitor-only baselining before enforcement."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "MOST", "DLP", "data-classification"],
        },
        {
            "id": "CISM-D3-031",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MULTI_SELECT",
            "stem": (
                "Which TWO characteristics are essential when designing security program metrics (KPIs/KGIs/KRIs) "
                "for continuous executive oversight?"
            ),
            "options": [
                "Repeatable, objective measurement methodology tied to clear business or security objectives.",
                "As many metrics as possible (100+ charts) so nothing is omitted from Board slides.",
                "Actionable trend tracking against pre-defined targets or tolerance thresholds.",
                "Changing metric formulas every quarter to make results appear positive.",
                "Collecting data exclusively through manual ad-hoc interviews.",
            ],
            "correct_indices": [0, 2],
            "explanation_right": (
                "ISACA emphasizes SMART, repeatable, objective metrics aligned to goals that reveal actionable trends "
                "against clear target/tolerance thresholds."
            ),
            "distractor_analysis": {
                "1": "Metric overload obscures strategic insight and wastes Board attention.",
                "3": "Altering formulas breaks trend comparability and violates professional ethics.",
                "4": "Manual ad-hoc interviews are subjective, expensive, and non-repeatable.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Designing Effective Security Metrics); NIST SP 800-55",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "MULTI_SELECT", "SMART-metrics"],
        },
        {
            "id": "CISM-D3-032",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A newly implemented security control requires employees to re-authenticate every 5 minutes while "
                "entering warehouse orders. Within two weeks, staff start taping shared passwords onto monitors. "
                "What security program design principle was violated?"
            ),
            "options": [
                "Defense-in-Depth",
                "Usability / Business-Process Alignment (excessive friction causing control circumvention)",
                "Separation of Duties",
                "Non-Repudiation",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Overly restrictive controls that impede legitimate job workflows predictably trigger user workarounds "
                "and shadow IT, actually DECREASING real-world security. Controls must balance protection with usability."
            ),
            "distractor_analysis": {
                "0": "Adding friction is not layered independent defense.",
                "2": "SoD prevents one person from controlling conflicting transaction steps.",
                "3": "Non-repudiation is broken as a symptom of password sharing, but the root design failure is poor usability/alignment.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Balancing Security Controls and Business Operations)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "usability", "control-circumvention", "culture"],
        },
        {
            "id": "CISM-D3-033",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization decides to implement an Information Security Management System (ISMS) aligned with "
                "ISO/IEC 27001:2022. What is the FIRST step in establishing the ISMS?"
            ),
            "options": [
                "Implement all 93 controls listed in Annex A unconditionally.",
                "Determine the organizational context, stakeholder requirements, and the formal Scope of the ISMS.",
                "Hire an accredited registrar to issue the certificate immediately.",
                "Purchase an automated GRC compliance portal.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Per ISO/IEC 27001:2022 Clauses 4.1–4.3, establishing organizational context, interested parties' "
                "requirements, and the ISMS Scope ALWAYS precedes risk assessment and Statement of Applicability (SoA) "
                "control selection."
            ),
            "distractor_analysis": {
                "0": "Annex A controls are selected based on risk assessment and documented in the SoA—not blindly mandated.",
                "2": "Certification audit occurs only after the ISMS is established, operated, internally audited, and management-reviewed.",
                "3": "Tooling never precedes governance scope definition.",
            },
            "official_citation": "ISO/IEC 27001:2022 Clauses 4.1–4.3; ISACA CISM Review Manual Ch. 3",
            "community_trap_warning": (
                "Common ISO 27001 misconception: you do NOT have to implement all 93 Annex A controls; you select "
                "controls based on risk assessment and justify inclusions/exclusions in the Statement of Applicability (SoA)."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D3", "FIRST", "ISO-27001", "ISMS-scope", "SoA"],
        },
        {
            "id": "CISM-D3-034",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an external ISO/IEC 27001 audit, what is the PRIMARY function of the Statement of "
                "Applicability (SoA)?"
            ),
            "options": [
                "To serve as the enterprise Incident Response Playbook.",
                "To document which Annex A controls are selected or excluded, the risk-based justification for each decision, and their implementation status.",
                "To list every employee's salary and security clearance.",
                "To replace the Enterprise Risk Register.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Clause 6.1.3(d) of ISO/IEC 27001 mandates the SoA as the authoritative link between Risk Treatment "
                "and Annex A controls, recording selection, exclusion justifications, and implementation status."
            ),
            "distractor_analysis": {
                "0": "Incident playbooks reside in operational Domain 4 documentation.",
                "2": "HR compensation data is unrelated to the SoA.",
                "3": "The SoA complements the Risk Register; it does not replace risk tracking.",
            },
            "official_citation": "ISO/IEC 27001:2022 Clause 6.1.3(d)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "PRIMARY", "SoA", "ISO-27001"],
        },
        {
            "id": "CISM-D3-035",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A Chief Financial Officer requests a 'zero-based budget' for next year's Information Security Program. "
                "What does this require the Information Security Manager to do?"
            ),
            "options": [
                "Automatically increase last year's security budget by 10% for inflation.",
                "Justify every proposed security line item and resource from a base of zero based on current risk reduction and strategic value rather than prior-year spending.",
                "Cut security spending to zero dollars for one fiscal quarter.",
                "Spend only on compliance audits and freeze all engineering tools.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Zero-based budgeting (ZBB) requires justifying every expense afresh from zero each cycle based on "
                "business value, alignment, and risk reduction—preventing legacy 'shelfware' tools from auto-renewing."
            ),
            "distractor_analysis": {
                "0": "That describes incremental budgeting, the opposite of zero-based budgeting.",
                "2": "ZBB means starting justification from zero, not allocating zero dollars.",
                "3": "Arbitrarily freezing engineering controls undermines risk mitigation.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Security Program Budgeting & Resource Management)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "zero-based-budgeting", "program-budget"],
        },
        {
            "id": "CISM-D3-036",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following is the BEST metric to evaluate the operational efficiency (KPI) of an "
                "enterprise Vulnerability Management Program?"
            ),
            "options": [
                "Total number of PDF scan reports exported this year.",
                "Mean Time to Remediate (MTTR) critical vulnerabilities compared against policy SLA targets.",
                "Number of security staff holding industry certifications.",
                "Total gigabytes of firewall logs archived.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Mean Time to Remediate (MTTR) measured against risk-tiered SLA targets directly tracks how efficiently "
                "the vulnerability management process closes exposures—making it a classic KPI."
            ),
            "distractor_analysis": {
                "0": "Export count is a meaningless vanity/activity count.",
                "2": "Staff certifications are a capability/learning metric, not vulnerability process efficiency.",
                "3": "Log volume measures storage consumption, not remediation effectiveness.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — KPI Selection); NIST SP 800-55",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "BEST", "KPI", "MTTR", "vulnerability-management"],
        },
        {
            "id": "CISM-D3-037",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization relies on four different SaaS vendors for HR, CRM, billing, and customer support. "
                "During a third-party resilience review, the ISM discovers that all four SaaS vendors host their "
                "primary databases in the exact same single cloud region of one hyperscaler. What risk has the ISM uncovered?"
            ),
            "options": [
                "Separation of Duties conflict",
                "Fourth-party / nth-party Concentration Risk",
                "Cryptographic key collision",
                "Privileged credential stuffing",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Concentration risk occurs when seemingly diversified third-party vendors share a common hidden "
                "fourth-party single point of failure (such as one cloud region or CDN), creating correlated systemic outage risk."
            ),
            "distractor_analysis": {
                "0": "SoD applies to conflicting internal user duties, not vendor cloud hosting.",
                "2": "Cryptographic key collision is unrelated to regional infrastructure concentration.",
                "3": "Credential stuffing is an authentication attack, not supply-chain concentration.",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Nth-Party Supply Chain Risk; EU DORA Concentration Risk",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D3", "concentration-risk", "nth-party", "resilience"],
        },
        {
            "id": "CISM-D3-038",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "In a Zero Trust Information Security Architecture (NIST SP 800-207, 2026 ECO), which logical "
                "component makes the dynamic decision to grant, deny, or revoke access to a protected resource "
                "based on identity, device posture, and threat telemetry?"
            ),
            "options": [
                "Policy Enforcement Point (PEP)",
                "Policy Engine (PE)",
                "Demilitarized Zone (DMZ) Router",
                "Static Access Control List (ACL)",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Under NIST SP 800-207, the Policy Engine (PE) evaluates trust algorithms and makes the ultimate "
                "access decision; the Policy Administrator (PA) establishes/tears down the session path; and the "
                "Policy Enforcement Point (PEP) enables/monitors/terminates the connection."
            ),
            "distractor_analysis": {
                "0": "The PEP enforces the decision handed down by the PE/PA—it does not compute the trust policy decision itself.",
                "2": "DMZ routers are legacy perimeter architecture constructs.",
                "3": "Static ACLs lack continuous risk-adaptive session evaluation.",
            },
            "official_citation": "NIST SP 800-207 Section 3.1 (Core Zero Trust Logical Components); ISACA CISM 2026 ECO D3",
            "community_trap_warning": (
                "Don't mix up PE vs PEP! Policy Engine (PE) = brain that DECIDES; Policy Enforcement Point (PEP) = gate that ENFORCES."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 4,
            "tags": ["D3", "2026-ECO", "zero-trust", "policy-engine"],
        },
        {
            "id": "CISM-D3-039",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization's executive team wants to allow employees to use personal smartphones to access "
                "corporate email and CRM data (BYOD). What is the BEST combination of administrative and technical "
                "controls to govern BYOD without violating employee privacy?"
            ),
            "options": [
                "Allow unrestricted personal phone access with no device controls to keep IT costs low.",
                "Implement a formal BYOD Policy/AUP paired with Mobile Application Management (MAM) containerization allowing selective corporate data wipe without touching personal photos/apps.",
                "Require full-device wipes of personal data whenever an employee misses a software update.",
                "Confiscate personal devices at the end of every shift.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "BYOD governance balances corporate data protection with employee personal privacy: formal AUP consent "
                "plus MAM/containerization protects and selectively wipes corporate data only."
            ),
            "distractor_analysis": {
                "0": "Uncontrolled BYOD exposes Confidential data to theft, malware, and unmanaged loss.",
                "2": "Wiping personal data without consent triggers severe privacy/HR legal disputes.",
                "3": "Confiscating personal property is impractical and legally untenable.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Endpoint & Mobile Security Governance)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "BEST", "BYOD", "MAM", "privacy"],
        },
        {
            "id": "CISM-D3-040",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An internal audit finds that contractors retain active VPN accounts for an average of 45 days "
                "after their project ends. What is the MOST effective root-cause fix?"
            ),
            "options": [
                "Manually audit VPN logs once a year.",
                "Establish automated time-bound contractor account expiration linked to Procurement/HR contract end dates with mandatory sponsor renewal.",
                "Increase VPN password complexity to 20 characters.",
                "Send an annual email reminding contractors to log out permanently.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Time-bound contractor provisioning automatically tied to contract termination dates in HR/Procurement "
                "eliminates orphaned accounts preventively at the source."
            ),
            "distractor_analysis": {
                "0": "Annual reviews leave orphaned contractor accounts active for up to 365 days.",
                "2": "Longer passwords do nothing when the ex-contractor still knows their valid password.",
                "3": "Relying on former contractors' voluntary compliance is ineffective.",
            },
            "official_citation": "ISO/IEC 27002:2022 Control 5.18 (Access Rights); ISACA CISM Review Manual Ch. 3",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "MOST", "contractor-offboarding", "IAM"],
        },
        {
            "id": "CISM-D3-041",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Why is integrating Information Security Architecture reviews into the Project Management Office "
                "(PMO) stage-gate lifecycle considered a BEST practice in Domain 3?"
            ),
            "options": [
                "It allows the ISM to manage project construction timelines.",
                "It ensures security requirements, architecture compliance, and funding are embedded before projects advance past initiation/design gates—avoiding costly post-launch rework.",
                "It shifts project delivery delays entirely onto the security budget.",
                "It replaces the need for vulnerability scanning after deployment.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "PMO stage-gate integration prevents shadow launches and guarantees every new system has budgeted "
                "security architecture alignment before code or infrastructure is built."
            ),
            "distractor_analysis": {
                "0": "The PMO manages schedules; Security governs risk/architecture gates.",
                "2": "Security costs should be funded within the sponsoring business project's budget.",
                "3": "Pre-launch architecture review complements, never replaces, post-deployment monitoring.",
            },
            "official_citation": "ISACA CISM 2026 ECO D3 — Integrating Security into Project & Architecture Lifecycles",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "BEST", "PMO-integration", "2026-ECO"],
        },
        {
            "id": "CISM-D3-042",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "HOTSPOT",
            "stem": (
                "HOTSPOT — Control Type Selection: To prevent unauthorized tailgating into a Tier-3 data center "
                "housing core HSM cryptographic appliances, management installs an interlocking dual-door mantrap "
                "with biometric badge authentication. Identify the PRIMARY control category and function."
            ),
            "options": [
                "Physical — Preventive",
                "Technical — Detective",
                "Administrative — Deterrent",
                "Physical — Corrective",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "A biometric mantrap is a Physical control whose primary function is Preventive—physically stopping "
                "unauthorized individuals from entering the restricted facility before access occurs."
            ),
            "distractor_analysis": {
                "1": "CCTV or motion alarms are detective; a locked mantrap actively prevents entry.",
                "2": "Policies/signage are administrative/deterrent, not physical mantraps.",
                "3": "Corrective physical controls restore conditions after an event (e.g., fire suppression).",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Physical & Environmental Security Controls)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D3", "HOTSPOT", "physical-security", "preventive"],
        },
        {
            "id": "CISM-D3-043",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A global bank must protect payment card data during third-party analytics testing. The analytics "
                "vendor does not need real customer card numbers to test schema performance. What is the BEST "
                "data-protection architectural technique?"
            ),
            "options": [
                "Grant the vendor read-only production database credentials over VPN.",
                "Apply data anonymization, synthetic data generation, or format-preserving tokenization/masking before provisioning test datasets.",
                "Email an unencrypted CSV of production data with a confidentiality footer.",
                "Require the vendor to promise verbally not to copy production records.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Never use live sensitive production data in non-production/test environments. Synthetic data, "
                "anonymization, or irreversible masking removes sensitive exposure entirely while preserving test fidelity."
            ),
            "distractor_analysis": {
                "0": "Exposes live production PII/PCI data to an external test environment unnecessarily.",
                "2": "Email footers provide zero technical protection against data interception or breach.",
                "3": "Verbal promises fail regulatory compliance (PCI DSS / GDPR) and risk governance.",
            },
            "official_citation": "ISO/IEC 27002:2022 Control 8.11 (Data Masking) & 8.33 (Test Information); PCI DSS",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D3", "BEST", "data-masking", "test-data"],
        },
        {
            "id": "CISM-D3-044",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A rapidly growing SaaS firm hires an external Managed Security Service Provider (MSSP) to monitor "
                "alerts, yet six months later the MSSP fails to escalate three high-severity intrusions within the "
                "promised 15-minute window. What is the BEST governance mechanism to prevent and remediate this?"
            ),
            "options": [
                "Wait until the three-year contract ends to complain.",
                "Enforce measurable contractual Service Level Agreements (SLAs) with defined response-time KPIs, regular service reviews, penalty/remediation clauses, and termination-for-cause rights.",
                "Stop sending logs to the MSSP so no missed alerts appear in reports.",
                "Ask the MSSP engineers informally to try harder next month.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Ongoing third-party governance requires tracking vendor performance against objective contractual SLAs, "
                "holding formal governance reviews, enforcing remediation/service credits, and exercising exit rights if "
                "material breaches persist."
            ),
            "distractor_analysis": {
                "0": "Ignoring SLA breaches for years leaves the enterprise exposed to undetected intrusions.",
                "2": "Cutting off telemetry destroys detection visibility.",
                "3": "Informal requests lack contractual enforceability.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Third-Party SLA Monitoring)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "BEST", "MSSP", "SLA-enforcement"],
        },
        {
            "id": "CISM-D3-045",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which of the following BEST explains why Security Awareness training for senior executives "
                "should differ from training delivered to software developers?"
            ),
            "options": [
                "Senior executives do not need phishing education.",
                "Role-based training aligns content directly with each group's unique threat surface and governance responsibilities (e.g., BEC/whaling and risk governance for executives; OWASP/secure coding for developers).",
                "Developers should not be taught corporate acceptable use policies.",
                "Executive training is legally required to be shorter than five minutes.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Tailoring training by role maximizes relevance, engagement, and risk reduction—addressing the specific "
                "attack vectors and responsibilities each audience actually faces."
            ),
            "distractor_analysis": {
                "0": "Executives are prime targets for Business Email Compromise (BEC) and whaling attacks.",
                "2": "All personnel—including developers—must follow core AUP and general security awareness.",
                "3": "No law caps executive training at five minutes; relevance drives format.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 3 — Role-Based Security Awareness & Training)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D3", "BEST", "role-based-training", "awareness"],
        },
        {
            "id": "CISM-D3-046",
            "domain_id": "D3",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization adopts a Security Balanced Scorecard to oversee its Information Security Program. "
                "What is the PRIMARY benefit of using a Balanced Scorecard over purely technical operational KPIs?"
            ),
            "options": [
                "It automatically fixes cloud misconfigurations.",
                "It provides a holistic executive view across Financial/Value, Stakeholder, Internal Process, and Learning/Growth dimensions to ensure balanced program maturity.",
                "It eliminates the need for internal security audits.",
                "It replaces risk assessments with fixed quarterly budgets.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A Balanced Scorecard prevents tunnel vision on technical widgets by measuring financial value, "
                "stakeholder satisfaction, operational execution, and team capability growth simultaneously."
            ),
            "distractor_analysis": {
                "0": "It is a management performance framework, not an automated remediation tool.",
                "2": "Independent assurance remains mandatory.",
                "3": "Risk assessments remain foundational to program priorities.",
            },
            "official_citation": "ISACA COBIT 2019 & CISM Review Manual (Ch. 3 — Security Balanced Scorecard)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D3", "PRIMARY", "balanced-scorecard", "program-metrics"],
        },
    ]


def _build_questions_d3() -> list[dict[str, Any]]:
    return _build_questions_d3_a() + _build_questions_d3_b()



def _build_questions_d4_a() -> list[dict[str, Any]]:
    """Domain 4 Part A: Incident Readiness, BIA, BCP/DRP Metrics & Testing Ladder (21 items)."""
    return [
        {
            "id": "CISM-D4-001",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization wants to build a formal Business Continuity Plan (BCP) and Disaster Recovery "
                "Plan (DRP) for its global order-fulfillment operations. What MUST the ISM ensure is completed FIRST?"
            ),
            "options": [
                "Sign a three-year lease on a commercial Hot Site in another state.",
                "Conduct a comprehensive Business Impact Analysis (BIA) to identify critical processes, dependencies, MTD, RTO, and RPO.",
                "Purchase enterprise tape-backup appliances for every branch office.",
                "Schedule a full-interruption disaster recovery failover test.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The Business Impact Analysis (BIA) is ALWAYS the mandatory FIRST step before designing BCP/DRP "
                "strategies or selecting alternate sites—it defines which processes are critical and sets MTD, RTO, and RPO."
            ),
            "distractor_analysis": {
                "0": "Leasing an expensive Hot Site before BIA risks massive overspending if MTD allows a Warm/Cold site.",
                "2": "Backup media must match BIA-derived RPO requirements.",
                "3": "You cannot test a plan that has not yet been designed from a BIA.",
            },
            "official_citation": "ISO 22301:2019 Clause 8.2.2; NIST SP 800-34r1; ISACA CISM Review Manual Ch. 4",
            "community_trap_warning": (
                "Always anchor BCP/DRP questions on BIA FIRST—never jump to buying Hot Sites, backups, or running DR tests."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "FIRST", "BIA", "BCP", "DRP"],
        },
        {
            "id": "CISM-D4-002",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A Business Impact Analysis establishes that a hospital's electronic prescribing system has a "
                "Maximum Tolerable Downtime (MTD) of 6 hours, and clinical staff require 90 minutes (1.5 hours) "
                "to validate database integrity and re-enter queued prescriptions (WRT) once IT brings servers online. "
                "What is the MAXIMUM permissible Recovery Time Objective (RTO)?"
            ),
            "options": [
                "6.0 hours",
                "4.5 hours",
                "7.5 hours",
                "1.5 hours",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Under ISACA/ISO 22301 continuity math, RTO + WRT MUST be less than or equal to MTD. "
                "Therefore, Max RTO = MTD − WRT = 6.0 hours − 1.5 hours = 4.5 hours."
            ),
            "distractor_analysis": {
                "0": "Setting RTO = 6.0 hours makes total downtime 7.5 hours (6.0 + 1.5), breaching the 6-hour MTD!",
                "2": "Adding WRT to MTD violates survival limits.",
                "3": "1.5 hours is the WRT, unnecessarily over-constraining IT recovery cost when 4.5 hours is permissible.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Recovery Metrics: MTD, RTO, WRT, RPO); ISO 22301",
            "community_trap_warning": (
                "Classic exam math trap: setting RTO equal to MTD forgets Work Recovery Time (WRT)! Always enforce RTO + WRT <= MTD."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D4", "RTO", "WRT", "MTD", "BIA-math"],
        },
        {
            "id": "CISM-D4-003",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During a severe earthquake at a regional corporate headquarters where servers and staff are both "
                "located, what MUST be the Incident Commander's ABSOLUTE FIRST priority?"
            ),
            "options": [
                "Initiate immediate database replication failover to the secondary cloud region.",
                "Ensure human life safety, evacuation, and personnel accountability.",
                "Preserve volatile RAM forensic evidence on financial servers.",
                "Notify the cyber insurance carrier and external media.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Human life and physical safety ALWAYS override data, hardware, recovery objectives, forensics, and "
                "public relations—without exception."
            ),
            "distractor_analysis": {
                "0": "IT failover is strictly secondary to human evacuation and safety.",
                "2": "Forensics never precedes life safety.",
                "3": "External notifications come only after personnel safety is assured.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Emergency Response & Life Safety Priority)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D4", "FIRST", "life-safety", "crisis-management"],
        },
        {
            "id": "CISM-D4-004",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A payment clearinghouse has a Recovery Point Objective (RPO) of 5 minutes for its core settlement "
                "ledger. Currently, IT performs daily encrypted full backups at 02:00 UTC. What does this reveal?"
            ),
            "options": [
                "The current backup architecture exceeds the RPO requirement.",
                "A critical BIA-to-DRP gap exists because nightly backups expose up to 24 hours of data loss, vastly violating the 5-minute RPO—requiring continuous/near-synchronous replication.",
                "RPO only governs server restoration speed, not backup frequency.",
                "The settlement team should accept 24 hours of lost trades without updating the BIA.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "RPO defines maximum tolerable data loss measured backward in time and directly dictates backup/replication "
                "frequency. Nightly backups yield a 24-hour RPO, failing a 5-minute RPO by nearly 300×."
            ),
            "distractor_analysis": {
                "0": "Opposite of reality: 24-hour potential data loss catastrophically violates a 5-minute RPO.",
                "2": "RTO governs restoration speed; RPO governs data-loss age / replication cadence.",
                "3": "Unilaterally ignoring a verified BIA RPO without executive approval violates continuity governance.",
            },
            "official_citation": "NIST SP 800-34r1 (Contingency Planning Guide); ISACA CISM Review Manual Ch. 4",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "RPO", "backup-replication", "BIA-alignment"],
        },
        {
            "id": "CISM-D4-005",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which disaster recovery test provides the HIGHEST level of technical assurance that an alternate "
                "recovery site can actually process production workloads WITHOUT risking disruption to the live "
                "primary production environment?"
            ),
            "options": [
                "Checklist Review",
                "Tabletop Exercise",
                "Parallel Test",
                "Full Interruption Test",
            ],
            "correct_indices": [2],
            "explanation_right": (
                "A Parallel Test brings the alternate recovery site online and processes live or mirrored transactions "
                "simultaneously alongside the primary site—proving full technical viability with zero primary outage risk."
            ),
            "distractor_analysis": {
                "0": "Paper review only; provides lowest technical assurance.",
                "1": "Discussion-based exercise; validates roles and decisions, not live infrastructure throughput.",
                "3": "Full Interruption shuts down primary production, creating the HIGHEST operational disruption risk.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Testing BCP/DRP Plans); NIST SP 800-84",
            "community_trap_warning": (
                "Frequent exam trap: candidates pick 'Full Interruption' whenever they see 'HIGHEST assurance'—missing "
                "the qualifier 'WITHOUT disrupting primary production,' which ALWAYS points to Parallel Test."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "HIGHEST", "parallel-test", "DRP-testing"],
        },
        {
            "id": "CISM-D4-006",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A VP of Sales demands a 'zero-second RTO and zero-second RPO' for the internal sales training "
                "wiki, which is used twice a month by onboarding staff. What is the BEST response from the ISM?"
            ),
            "options": [
                "Provision an active-active multi-region Hot Site immediately to satisfy the stakeholder.",
                "Facilitate an objective BIA and cost-benefit review showing the exponential cost of active-active recovery versus the low financial impact of downtime on a training wiki.",
                "Deny all backups for the sales training wiki to teach cost discipline.",
                "Sign a reciprocal agreement with a competitor to host the wiki.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Business units often inflate RTO/RPO expectations until they see the financial cost of achieving them. "
                "The ISM pairs BIA impact analysis with recovery-tier TCO so leadership selects a cost-justified tier."
            ),
            "distractor_analysis": {
                "0": "Spending hundreds of thousands of dollars on an active-active wiki violates cost-effectiveness.",
                "2": "Denying reasonable low-cost backups is punitive and unprofessional.",
                "3": "Reciprocal agreements with competitors create confidentiality and enforceability risks.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Balancing Recovery Cost vs. Downtime Cost)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "BEST", "BIA", "cost-of-recovery"],
        },
        {
            "id": "CISM-D4-007",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which alternate recovery facility option carries the LOWEST fixed standby cost, the LONGEST "
                "recovery time (days to weeks), and provides only physical space, power, cooling, and basic "
                "telecommunications without pre-installed servers?"
            ),
            "options": [
                "Hot Site",
                "Warm Site",
                "Cold Site",
                "Mirrored Active-Active Cloud Site",
            ],
            "correct_indices": [2],
            "explanation_right": (
                "A Cold Site provides an empty conditioned facility (power, HVAC, raised floor, connectivity) at the "
                "lowest ongoing fee, but requires procuring, installing, and configuring hardware plus restoring data—yielding the longest RTO."
            ),
            "distractor_analysis": {
                "0": "Hot Site has fully configured hardware and live/near-live data (highest cost, shortest RTO).",
                "1": "Warm Site has hardware and network links installed, needing only data restore and app startup.",
                "3": "Mirrored Active-Active has near-zero RTO and highest operating cost.",
            },
            "official_citation": "NIST SP 800-34r1; ISACA CISM Review Manual (Ch. 4 — Recovery Site Options)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D4", "cold-site", "alternate-sites"],
        },
        {
            "id": "CISM-D4-008",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Why are Reciprocal Agreements between two organizations generally considered the LEAST reliable "
                "disaster recovery option for mission-critical systems?"
            ),
            "options": [
                "They cost significantly more than dedicated Hot Sites.",
                "They are difficult to legally enforce, often suffer hardware/software incompatibility, lack testing capacity, and both parties may be hit by the same regional disaster.",
                "They violate ISO/IEC 27001 cryptographic standards.",
                "They always achieve RPO = 0.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Reciprocal agreements sound cheap on paper but routinely fail in real disasters due to unenforceability, "
                "configuration drift, insufficient spare capacity, confidentiality friction, and shared geographic exposure."
            ),
            "distractor_analysis": {
                "0": "They are inexpensive—their flaw is high operational/legal unreliability, not cost.",
                "2": "They are a continuity strategy issue, not a cryptographic standard violation.",
                "3": "They rarely provide real-time replication or RPO = 0.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Reciprocal Agreements)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "LEAST", "reciprocal-agreement", "DRP"],
        },
        {
            "id": "CISM-D4-009",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A help desk technician notices unusually high outbound DNS traffic from an accounting workstation "
                "and calls the Incident Response Team. What should the Incident Response Team do FIRST?"
            ),
            "options": [
                "Issue a public press release warning customers of a confirmed data breach.",
                "Perform triage and verification to confirm whether the anomaly is a legitimate security incident and classify its severity and scope.",
                "Reformat the accounting workstation's hard drive immediately.",
                "Invoke the full enterprise Disaster Recovery Plan and fail over to the Hot Site.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "An unverified anomaly is an *event*, not yet a confirmed *incident*. Triage, validation, and severity "
                "classification ALWAYS come first before containment/escalation or external communications."
            ),
            "distractor_analysis": {
                "0": "Premature public notification before confirming a breach causes severe unnecessary brand/stock damage.",
                "2": "Reformatting immediately destroys all forensic evidence and leaves root cause/lateral movement unknown.",
                "3": "Invoking enterprise DRP for a single suspicious workstation is a catastrophic overreaction.",
            },
            "official_citation": "NIST SP 800-61r2/r3 (Detection & Analysis); ISACA CISM Review Manual Ch. 4",
            "community_trap_warning": (
                "Never jump to reimaging or public press releases on an unverified alert! Confirm/triage and classify FIRST."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "FIRST", "triage", "event-vs-incident"],
        },
        {
            "id": "CISM-D4-010",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A multinational enterprise with autonomous subsidiaries across 18 countries spanning diverse "
                "languages, time zones, and privacy laws needs to structure its Computer Security Incident "
                "Response Team (CSIRT). Which CSIRT model is MOST effective?"
            ),
            "options": [
                "A single centralized five-person team operating strictly 09:00–17:00 at headquarters.",
                "A Distributed (or Hybrid Coordinating) CSIRT model combining local regional response teams with a central coordinating governance hub.",
                "No formal CSIRT; rely on local IT help desks to improvise.",
                "Outsource all executive crisis decision-making to a local ISP.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Distributed or Coordinating CSIRT models match global footprints with diverse time zones, cultures, "
                "and jurisdictional laws—providing rapid local response guided by unified global playbooks and oversight."
            ),
            "distractor_analysis": {
                "0": "Business-hours-only HQ response leaves international regions blind for 16 hours/day.",
                "2": "Ad-hoc improvisation during crises guarantees inconsistent containment and legal failures.",
                "3": "ISPs cannot make internal executive crisis or regulatory decisions.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — CSIRT Organizational Models)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "MOST", "CSIRT-models", "global-governance"],
        },
        {
            "id": "CISM-D4-011",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization completes a major cloud migration moving its ERP from an on-premises data center "
                "to AWS. Its Disaster Recovery Plan passed an annual test four months earlier. What should the ISM do?"
            ),
            "options": [
                "Wait eight more months until the next scheduled annual DRP test.",
                "Update the BIA, BCP, and DRP to reflect the new cloud architecture and retest the updated plans promptly.",
                "Retire the DRP completely because cloud providers never experience outages.",
                "Keep the old on-premises DRP binders unchanged for audit consistency.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "BCP/DRP plans must be updated and retested not only on a periodic cadence, but immediately following "
                "any **major infrastructure, architectural, application, or organizational change**."
            ),
            "distractor_analysis": {
                "0": "The four-month-old test validated an obsolete on-premises topology and gives zero assurance for AWS.",
                "2": "Cloud regions suffer outages, misconfigurations, and ransomware—DRP remains mandatory.",
                "3": "Stale binders cause catastrophic failure during a real cloud disruption.",
            },
            "official_citation": "ISO 22301:2019 Clause 8.5; ISACA CISM Review Manual (Ch. 4 — Maintaining & Updating Plans)",
            "community_trap_warning": (
                "Do not fall for 'already tested this year' when a major cloud migration occurred—major architectural "
                "changes ALWAYS trigger immediate BIA/BCP/DRP update and retesting."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "DRP-maintenance", "cloud-migration", "retesting"],
        },
        {
            "id": "CISM-D4-012",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "What does the continuity metric Service Delivery Objective (SDO) define during a disaster?"
            ),
            "options": [
                "The maximum time allowed to locate backup tapes.",
                "The minimum acceptable level of business services and operational capacity required during alternate/degraded recovery mode until normal operations resume.",
                "The exact dollar payout of a cyber insurance policy.",
                "The average number of minutes a SOC analyst takes to close a ticket.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "SDO specifies the minimum baseline of business service performance (e.g., processing 60% of peak "
                "payments via manual/alternate workflows) necessary to sustain the enterprise during degraded DR operations."
            ),
            "distractor_analysis": {
                "0": "Tape retrieval time is a sub-component of RTO, not SDO.",
                "2": "Insurance limits are financial risk-transfer terms.",
                "3": "SOC ticket closure time is an operational KPI (MTTR).",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — BIA & Continuity Metrics: SDO / MBCO)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D4", "SDO", "continuity-metrics", "BCP"],
        },
        {
            "id": "CISM-D4-013",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "DRAG_DROP",
            "stem": (
                "Order the following BCP/DRP testing methods along the ISACA Testing Escalation Ladder from "
                "LOWEST operational disruption/realism to HIGHEST operational disruption/realism:"
            ),
            "options": [
                "Full Interruption Test",
                "Checklist / Desk Review",
                "Parallel Test",
                "Tabletop Exercise (Discussion-Based)",
            ],
            "correct_indices": [1, 3, 2, 0],
            "explanation_right": (
                "The testing maturity ladder progresses cleanly from Checklist Review (1) → Tabletop Exercise (2) → "
                "Parallel Test (3) → Full Interruption Test (4), building confidence before risking live production."
            ),
            "distractor_analysis": {
                "0": "Step 4 (Highest realism and highest operational risk—shuts down primary site).",
                "1": "Step 1 (Lowest cost, zero disruption, individual paper review).",
                "2": "Step 3 (Live/mirrored execution on alternate site without interrupting primary site).",
                "3": "Step 2 (Facilitated executive/team scenario walkthrough without touching live systems).",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Plan Testing Progression); NIST SP 800-84",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "DRAG_DROP", "testing-ladder", "BCP-DRP"],
        },
        {
            "id": "CISM-D4-014",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A newly drafted executive Incident Response Plan needs to be validated with the CEO, General "
                "Counsel, Corporate Communications, and CISO to verify decision authority and regulatory escalation "
                "workflows with minimal cost and zero operational disruption. Which test is BEST?"
            ),
            "options": [
                "Full Interruption Test",
                "Facilitated Tabletop Exercise (TTX)",
                "Unannounced production server power-pull",
                "Automated port scan",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A facilitated Tabletop Exercise (TTX) is the BEST low-cost, zero-disruption exercise for validating "
                "executive decision-making, legal escalation, crisis communications, and role clarity."
            ),
            "distractor_analysis": {
                "0": "Massive operational risk and inappropriate for testing an unvalidated executive IRP.",
                "2": "Reckless outage risk that tests IT hardware failover, not executive governance.",
                "3": "Port scanning is a technical vulnerability check, not an IRP exercise.",
            },
            "official_citation": "NIST SP 800-84; ISACA CISM Review Manual (Ch. 4 — Tabletop Exercises)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "BEST", "tabletop-exercise", "IRP-testing"],
        },
        {
            "id": "CISM-D4-015",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "What is the PRIMARY reason an Incident Response Plan (IRP) must be tightly integrated with "
                "the organization's Business Continuity Plan (BCP) and Disaster Recovery Plan (DRP)?"
            ),
            "options": [
                "To reduce the total word count of IT binders.",
                "Because severe cyber incidents (such as destructive ransomware) frequently escalate into prolonged operational disruptions requiring seamless handoff to BCP/DRP recovery teams.",
                "So that SOC analysts can manage physical facility HVAC units.",
                "To eliminate the need for a Business Impact Analysis.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Modern cyberattacks (ransomware, wipers, cloud account lockouts) routinely cross the threshold from "
                "security incident into enterprise business disruption. Seamless IRP–BCP–DRP integration ensures unified "
                "command, clean recovery from uncontaminated backups, and met RTO/RPO targets."
            ),
            "distractor_analysis": {
                "0": "Document length is trivial compared to operational resilience.",
                "2": "Facilities engineers remain responsible for HVAC systems.",
                "3": "BIA remains the essential foundation for all three plans.",
            },
            "official_citation": "ISACA CISM 2026 ECO D4 — Integrating IRP, BCP, and DRP",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "PRIMARY", "IRP-BCP-DRP-integration"],
        },
        {
            "id": "CISM-D4-016",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an active enterprise-wide ransomware outbreak, a backup administrator reports that online "
                "network-attached backups were also encrypted by the attacker. Which architectural preparedness "
                "control would have MOST effectively protected recovery capability?"
            ),
            "options": [
                "Storing backups on the same Active Directory domain with shared admin credentials.",
                "Maintaining offline, air-gapped, or cryptographically immutable backups (e.g., 3-2-1-1-0 rule) isolated from production identity planes and tested regularly for clean restoration.",
                "Running nightly backups without ever testing restore integrity.",
                "Deleting old backups after 24 hours to save disk cost.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Ransomware actors explicitly target online backups and Domain Admin backup consoles. Immutable/air-gapped "
                "backups with separate identity authentication—regularly restore-tested—are the gold standard for resilience."
            ),
            "distractor_analysis": {
                "0": "Shared Active Directory credentials let attackers wipe backups immediately upon AD compromise.",
                "2": "Untested backups often fail or contain latent malware when needed most.",
                "3": "24-hour retention fails against adversaries with multi-week dwell times.",
            },
            "official_citation": "NIST SP 800-34r1; CISA Ransomware Readiness; ISACA CISM 2026 ECO D4",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "MOST", "immutable-backups", "ransomware"],
        },
        {
            "id": "CISM-D4-017",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An IT Operations Manager proposes running an unannounced Full Interruption DR test on the live "
                "primary banking core this Friday afternoon to 'test real pressure.' What should the ISM advise?"
            ),
            "options": [
                "Approve immediately because surprise tests are the most realistic.",
                "Strongly oppose unannounced production shutdown; insist on progressive testing (Tabletop → Simulation → Parallel) and formal Senior Management/Business Owner authorization before any scheduled Full Interruption.",
                "Allow the shutdown only if the IT Manager verbally promises to restore within an hour.",
                "Cancel all DR testing permanently due to risk.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "An unannounced Full Interruption test on live core banking can trigger a self-inflicted catastrophic "
                "outage. ISACA mandates progressive maturity testing culminating in Parallel validation, with explicit "
                "executive/business owner approval and rollback planning before any Full Interruption."
            ),
            "distractor_analysis": {
                "0": "Technician bravado trap: self-inflicted production outages violate due care and business continuity.",
                "2": "Verbal promises provide zero operational or governance protection.",
                "3": "Eliminating all testing leaves the enterprise blind during real disasters.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Managing DRP Testing Risks)",
            "community_trap_warning": (
                "Never endorse unannounced Full Interruption tests on live critical systems! Progressive testing + executive approval is mandatory."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D4", "full-interruption-trap", "DRP-testing"],
        },
        {
            "id": "CISM-D4-018",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When locating a physical Warm or Hot disaster recovery data center, what is the PRIMARY "
                "geographic selection criterion?"
            ),
            "options": [
                "Across the street from headquarters so staff can walk there in 2 minutes.",
                "Sufficiently distant to avoid sharing the same regional hazard zone (earthquake, hurricane, power grid, telecom backbone) while remaining accessible enough to meet RTO.",
                "In a different country with incompatible data residency laws.",
                "In the lowest-rent basement regardless of flood plains.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "The alternate site MUST be outside the primary site's common-mode hazard radius (power grid, flood "
                "plain, weather/seismic zone) while still supporting latency, staffing, and legal/residency constraints."
            ),
            "distractor_analysis": {
                "0": "Across the street fails during the exact same regional power outage, fire, or storm.",
                "2": "Cross-border transfers without legal vetting can violate GDPR/data localization statutes.",
                "3": "Placing DR infrastructure in a flood plain destroys recovery reliability.",
            },
            "official_citation": "NIST SP 800-34r1; ISACA CISM Review Manual (Ch. 4 — Alternate Site Selection)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "PRIMARY", "alternate-site-location", "DRP"],
        },
        {
            "id": "CISM-D4-019",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "What is the PRIMARY difference between a Business Continuity Plan (BCP) and a Disaster Recovery "
                "Plan (DRP) in ISACA terminology?"
            ),
            "options": [
                "BCP applies only to fires; DRP applies only to ransomware.",
                "BCP is the overarching business-level plan to maintain critical business functions during/after disruption; DRP is the IT-focused subset dedicated to restoring technology infrastructure and data.",
                "DRP is owned by the CEO; BCP is owned by network engineers.",
                "They are identical documents with different titles.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "BCP addresses enterprise-wide survival of critical business processes (people, facilities, manual "
                "workarounds, supply chain); DRP is the technology recovery component nested underneath BCP."
            ),
            "distractor_analysis": {
                "0": "Both address all-hazards disruptions across natural, technical, and human events.",
                "2": "Reversed: business leadership owns BCP; IT/DR coordinators execute DRP aligned to BIA targets.",
                "3": "ISACA clearly differentiates holistic business continuity (BCP) from IT recovery (DRP).",
            },
            "official_citation": "ISO 22301:2019; ISACA CISM Review Manual (Ch. 4 — BCP vs. DRP)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D4", "PRIMARY", "BCP-vs-DRP"],
        },
        {
            "id": "CISM-D4-020",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MULTI_SELECT",
            "stem": (
                "Which TWO outputs MUST be produced by a Business Impact Analysis (BIA) to enable accurate "
                "BCP and DRP design?"
            ),
            "options": [
                "Prioritized list of critical business processes and their upstream/downstream dependencies.",
                "Exact firewall ACL port numbers for branch printers.",
                "Recovery objectives (MTD/MTPD, RTO, RPO, and SDO) aligned with financial and operational impact over time.",
                "Individual employee annual performance reviews.",
                "Source code static analysis defect counts.",
            ],
            "correct_indices": [0, 2],
            "explanation_right": (
                "A BIA identifies and ranks critical business functions, maps interdependencies, quantifies escalating "
                "downtime impact over time, and establishes authoritative MTD, RTO, RPO, and SDO targets."
            ),
            "distractor_analysis": {
                "1": "Low-level network configuration, not a BIA output.",
                "3": "HR personnel records unrelated to continuity planning.",
                "4": "SDLC code quality telemetry, not BIA deliverables.",
            },
            "official_citation": "ISO 22301:2019 Clause 8.2.2; NIST SP 800-34r1",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "MULTI_SELECT", "BIA-outputs"],
        },
        {
            "id": "CISM-D4-021",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Why should an enterprise maintain an out-of-band (OOB) crisis communication channel (e.g., "
                "dedicated encrypted mobile messaging/bridge independent of corporate Active Directory and email) "
                "as part of Incident Management readiness?"
            ),
            "options": [
                "To avoid archiving any executive incident records.",
                "Because adversaries frequently compromise corporate email, SSO, and chat platforms—using compromised channels alerts the attacker and fails if IT infrastructure is down.",
                "Because standard corporate email cannot send attachments.",
                "To bypass Legal Counsel oversight during incidents.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "In sophisticated intrusions (especially BEC and ransomware), attackers monitor corporate email/Slack/Teams "
                "or encrypt primary IT infrastructure. Independent OOB channels protect response confidentiality and availability."
            ),
            "distractor_analysis": {
                "0": "OOB channels are for confidentiality/resilience, not evading legal record retention.",
                "2": "Attachment support is irrelevant.",
                "3": "Legal Counsel MUST be included on the OOB crisis bridge.",
            },
            "official_citation": "NIST SP 800-61r2/r3 (Preparation — Out-of-Band Communications); ISACA CISM Ch. 4",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "out-of-band-comms", "readiness"],
        },
    ]


def _build_questions_d4_b() -> list[dict[str, Any]]:
    """Domain 4 Part B: Forensics, Chain of Custody, Containment, Eradication, Comms & PIR (20 items)."""
    return [
        {
            "id": "CISM-D4-022",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An intrusion analyst confirms that an attacker has active root access on a finance server and "
                "Legal Counsel indicates criminal prosecution is likely. An engineer recommends pulling the power "
                "cord immediately. What should the Information Security Manager direct INSTEAD?"
            ),
            "options": [
                "Pull the power cord immediately to save electricity.",
                "Isolate the server from the network (e.g., disable switch port / EDR network containment) while keeping power on to capture volatile memory (RAM) and live state per Order of Volatility before imaging disk.",
                "Allow the server to remain fully connected to the internet for two weeks to watch the attacker.",
                "Reboot the server three times to flush malware from memory.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Pulling the power cord destroys volatile memory (RAM, encryption keys, active C2 sockets, fileless "
                "malware). Network isolation achieves containment while preserving volatile forensic evidence per RFC 3227."
            ),
            "distractor_analysis": {
                "0": "Classic forensic trap: powering off destroys critical volatile RAM evidence.",
                "2": "Leaving a finance server exposed risks massive data exfiltration and liability ('entrapment/negligence' risk).",
                "3": "Rebooting wipes RAM and triggers persistence hooks, destroying forensic evidence.",
            },
            "official_citation": "RFC 3227 (Order of Volatility); NIST SP 800-86; ISACA CISM Review Manual Ch. 4",
            "community_trap_warning": (
                "Top community trap: voting 'unplug power immediately' on a live compromise when prosecution/forensics "
                "is required. ALWAYS isolate network + capture volatile RAM first!"
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D4", "forensics", "order-of-volatility", "containment"],
        },
        {
            "id": "CISM-D4-023",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "What is the PRIMARY purpose of maintaining an unbroken Chain of Custody during a digital "
                "forensic investigation?"
            ),
            "options": [
                "To speed up server reimaging times.",
                "To establish legal admissibility in court by proving evidence integrity and documenting every person who collected, handled, transferred, or stored the evidence.",
                "To assign blame to the SOC analyst who noticed the alert.",
                "To satisfy firewall uptime SLAs.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Without an unbroken Chain of Custody backed by cryptographic hashes (e.g., SHA-256) and working strictly "
                "on bit-stream copies, opposing counsel can challenge evidence authenticity and have it ruled inadmissible."
            ),
            "distractor_analysis": {
                "0": "Forensic rigor intentionally prioritizes integrity over raw rebuild speed.",
                "2": "Chain of custody tracks evidence provenance, not blame.",
                "3": "Unrelated to firewall availability metrics.",
            },
            "official_citation": "NIST SP 800-86 (Forensic Techniques); ISACA CISM Review Manual (Ch. 4 — Evidence Handling)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "PRIMARY", "chain-of-custody", "forensics"],
        },
        {
            "id": "CISM-D4-024",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A forensic investigator acquires a compromised workstation's hard drive suspected in an insider "
                "IP theft case. Which practice is MANDATORY before beginning keyword searches or timeline analysis?"
            ),
            "options": [
                "Boot the original hard drive directly and run Windows Search.",
                "Create a write-blocked bit-stream forensic image, generate cryptographic hashes (SHA-256) to verify integrity, secure the original in evidence storage, and analyze ONLY the verified copy.",
                "Copy user folders onto a shared network drive using drag-and-drop.",
                "Install antivirus software onto the suspect drive and run a full cleanup scan.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Never alter original forensic media. Use a hardware/software write-blocker to acquire a bit-stream "
                "image, hash both original and copy (SHA-256), lock away the original, and perform all analysis on the working copy."
            ),
            "distractor_analysis": {
                "0": "Booting the original drive modifies hundreds of timestamps, logs, and swap files, contaminating evidence.",
                "2": "File-level drag-and-drop misses unallocated space/deleted files and alters MAC timestamps.",
                "3": "Installing/cleaning malware on the original drive destroys forensic proof.",
            },
            "official_citation": "NIST SP 800-86; ISO/IEC 27037 (Digital Evidence Identification & Acquisition)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "bit-stream-image", "write-blocker", "forensics"],
        },
        {
            "id": "CISM-D4-025",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an active ransomware breach affecting EU customer records, a reporter from a major news "
                "outlet calls the SOC Manager directly asking for comment. What MUST the SOC Manager do?"
            ),
            "options": [
                "Share preliminary technical IOCs transparently so the press stays friendly.",
                "Decline to comment and immediately route the inquiry to the pre-designated Corporate Communications spokesperson and Legal Counsel per the Crisis Communications Plan.",
                "Deny categorically that any incident is happening even though systems are encrypted.",
                "Post an informal status update on personal LinkedIn.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "All external media, customer, and regulatory communications MUST be channeled exclusively through "
                "designated Corporate Communications and Legal Counsel to prevent inaccurate statements, legal liability, "
                "or breach of regulatory disclosure rules."
            ),
            "distractor_analysis": {
                "0": "Unvetted technical disclosures create massive legal/stock liability and help attackers.",
                "2": "Issuing false denials destroys public trust and triggers regulatory/SEC enforcement sanctions.",
                "3": "Personal social media posts violate crisis governance and confidentiality.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Crisis Communications); NIST SP 800-61r2",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D4", "crisis-communications", "spokesperson"],
        },
        {
            "id": "CISM-D4-026",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "After isolating compromised web servers during an attack, the IT Director demands restoring backups "
                "and reconnecting the servers to the internet immediately to resume sales—skipping root-cause "
                "identification. What is the GREATEST risk of skipping the Eradication phase?"
            ),
            "options": [
                "Backup restoration will run 10% slower.",
                "The attacker's persistence mechanisms, backdoors, stolen credentials, or unpatched initial entry vector remain intact—leading to immediate re-compromise.",
                "Firewall logs will rotate too quickly.",
                "The Post-Incident Review will be shorter.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Restoring directly onto unpatched systems or before removing attacker persistence/stolen keys invites "
                "rapid re-infection—turning a contained incident into a prolonged, cascading crisis."
            ),
            "distractor_analysis": {
                "0": "Restore speed is irrelevant compared to immediate re-compromise.",
                "2": "Log rotation is minor compared to persistent attacker access.",
                "3": "A repeat breach creates a far worse post-incident crisis.",
            },
            "official_citation": "NIST SP 800-61r2 (Containment, Eradication, and Recovery); ISACA CISM Review Manual Ch. 4",
            "community_trap_warning": (
                "Never jump from Containment straight to Recovery under business pressure—Eradication of root cause and "
                "persistence MUST occur before returning systems to production."
            ),
            "community_key_corrected": True,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "GREATEST", "eradication", "recovery"],
        },
        {
            "id": "CISM-D4-027",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization operating in the EU confirms unauthorized exfiltration of unencrypted customer "
                "personal data at 14:00 Monday. Under GDPR Article 33, what is the statutory deadline to notify "
                "the lead supervisory authority (unless the breach is unlikely to result in a risk to individuals' rights)?"
            ),
            "options": [
                "Within 24 hours of system recovery.",
                "Without undue delay and, where feasible, not later than 72 hours after becoming aware of the breach.",
                "Within 30 calendar days after completing full forensic attribution.",
                "Only at the end of the fiscal year in the annual report.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "GDPR Article 33 mandates notification to the supervisory authority without undue delay and not later "
                "than 72 hours after becoming aware—allowing phased updates if full investigation is still ongoing."
            ),
            "distractor_analysis": {
                "0": "24 hours is often a contractual vendor-to-controller SLA, whereas GDPR's statutory controller clock is 72 hours.",
                "2": "Waiting 30 days for full attribution violates GDPR Art. 33 (phased reporting is permitted).",
                "3": "Annual reporting is wildly non-compliant with breach notification statutes.",
            },
            "official_citation": "EU GDPR Article 33; ISACA CISM Review Manual (Ch. 4 — Regulatory Notification)",
            "community_trap_warning": (
                "Do NOT wait for a 100% finished forensic report before meeting GDPR's 72-hour clock—GDPR explicitly "
                "allows phased disclosures through Legal Counsel!"
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "GDPR", "72-hours", "breach-notification"],
        },
        {
            "id": "CISM-D4-028",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Why should an enterprise engage external incident response forensic retainers THROUGH External "
                "Legal Counsel rather than contracting them directly from the IT department during a severe breach?"
            ),
            "options": [
                "Because Legal Counsel pays lower hourly consulting rates.",
                "To help establish and protect attorney-client privilege / work-product doctrine over sensitive forensic findings and legal risk assessments (subject to jurisdictional law).",
                "So the IT department does not have to share system logs.",
                "To avoid ever notifying regulators.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Engaging third-party forensic investigators under the direction of Legal Counsel helps preserve "
                "attorney-client privilege and work-product protection over investigative drafts in anticipation of litigation."
            ),
            "distractor_analysis": {
                "0": "Hourly billing rates are not the legal rationale.",
                "2": "Forensic firms still require complete IT logs to investigate.",
                "3": "Privilege never excuses mandatory statutory breach notifications; it protects privileged legal advice.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Legal Coordination & Forensic Retainers)",
            "community_trap_warning": (
                "IT managers often hire DFIR firms directly from the IT budget—forfeiting attorney-client privilege "
                "protections in subsequent breach litigation. Always coordinate DFIR retainers through Legal Counsel."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D4", "legal-privilege", "forensic-retainer"],
        },
        {
            "id": "CISM-D4-029",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Two weeks after resolving a major business email compromise (BEC) incident, the Information "
                "Security Manager convenes a Post-Incident Review (PIR). What is the MOST important goal of this meeting?"
            ),
            "options": [
                "Publicly identify and reprimand the employee who clicked the initial phishing email.",
                "Conduct a blameless Root Cause Analysis (RCA) to identify control, detection, and IRP gaps and assign tracked corrective action owners to prevent recurrence.",
                "Archive incident notes without changing existing security policies.",
                "Calculate bonuses for the IT help desk.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A blameless Post-Incident Review (Lessons Learned) drives continuous improvement: identifying root "
                "causes, fixing systemic control/detection gaps, updating playbooks/IRP, and tracking remediation."
            ),
            "distractor_analysis": {
                "0": "Blame cultures suppress future incident reporting and miss systemic control weaknesses.",
                "2": "Failing to remediate gaps guarantees repeat incidents.",
                "3": "Compensation reviews are unrelated to PIR objectives.",
            },
            "official_citation": "NIST SP 800-61r2 (Post-Incident Activity); ISACA CISM Review Manual Ch. 4",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "MOST", "post-incident-review", "RCA"],
        },
        {
            "id": "CISM-D4-030",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "DRAG_DROP",
            "stem": (
                "Sequence the six core Incident Response Lifecycle phases (ISACA / NIST SP 800-61) in the "
                "CORRECT operational order from FIRST to LAST:"
            ),
            "options": [
                "Eradication (Remove root cause, malware, and attacker persistence)",
                "Preparation (IRP, playbooks, tooling, retainers, training)",
                "Post-Incident Review / Lessons Learned (RCA, control & IRP updates)",
                "Containment (Isolate affected assets and halt spread)",
                "Detection & Analysis (Triage, confirm incident, classify severity/scope)",
                "Recovery (Rebuild/restore clean systems, validate integrity, monitor)",
            ],
            "correct_indices": [1, 4, 3, 0, 5, 2],
            "explanation_right": (
                "The canonical incident lifecycle flows: (1) Preparation → (2) Detection & Analysis → (3) Containment → "
                "(4) Eradication → (5) Recovery → (6) Post-Incident Review (feeding improvements back into Preparation)."
            ),
            "distractor_analysis": {
                "0": "Step 4: Eradication removes root cause after containment and before recovery.",
                "1": "Step 1: Readiness always precedes incident detection.",
                "2": "Step 6: Lessons learned closes the loop after safe recovery.",
                "3": "Step 3: Containment stops active spread once triage confirms an incident.",
                "4": "Step 2: Detection & Analysis verifies and classifies the incident.",
                "5": "Step 5: Recovery restores trusted operations only after eradication.",
            },
            "official_citation": "NIST SP 800-61r2/r3; ISACA CISM Review Manual (Ch. 4 — Incident Response Phases)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "DRAG_DROP", "incident-lifecycle", "NIST-800-61"],
        },
        {
            "id": "CISM-D4-031",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an insider fraud investigation involving a senior payroll manager, HR asks the ISM to notify "
                "the suspect immediately while IT collects logs. What is the BEST advice from the ISM?"
            ),
            "options": [
                "Notify the payroll manager right away out of transparency.",
                "Maintain strict confidentiality (need-to-know) with HR and Legal Counsel while quietly preserving forensic evidence and preparing coordinated access revocation to prevent evidence destruction or retaliation.",
                "Post the investigation details in the all-hands company Slack channel.",
                "Delete the payroll manager's account three days before HR schedules the termination meeting.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Insider investigations require tight need-to-know coordination between Security, HR, and Legal: preserve "
                "immutable evidence quietly first, then synchronize credential revocation at the exact moment HR acts."
            ),
            "distractor_analysis": {
                "0": "Tipping off an insider allows them to wipe logs, sabotage payroll, or exfiltrate more data.",
                "2": "Public disclosure creates defamation risk and destroys investigative integrity.",
                "3": "Revoking access days early tips off the insider before HR/Legal are ready.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Insider Threat Investigations & Legal Coordination)",
            "community_trap_warning": (
                "Insider investigation timing trap: NEVER revoke access days early OR tip off the suspect—coordinate "
                "evidence preservation quietly and synchronize access revocation with HR/Legal."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 3,
            "tags": ["D4", "BEST", "insider-threat", "HR-legal-coordination"],
        },
        {
            "id": "CISM-D4-032",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A ransomware group demands $4 million in cryptocurrency to provide a decryption key and refrain "
                "from publishing stolen R&D files. Who has the authority to decide whether to pay or refuse ransom, "
                "and what MUST be verified before any payment could even be considered?"
            ),
            "options": [
                "The SOC Tier-2 analyst decides immediately to minimize downtime.",
                "Senior Management / the Board decides in consultation with Legal Counsel and law enforcement, after verifying sanctions compliance (e.g., OFAC) and evaluating that payment offers no guarantee of decryption or non-disclosure.",
                "The CISO pays directly using the IT procurement credit card.",
                "The cyber insurance adjuster forces payment without executive approval.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Ransom decisions are strategic legal/executive determinations owned by Senior Management/Board—never "
                "unilateral IT choices—and require Legal/OFAC sanctions checks plus recognition that criminals often fail "
                "to honor non-publication promises."
            ),
            "distractor_analysis": {
                "0": "Operational staff have zero authority to authorize ransom payments.",
                "2": "Paying ransom unilaterally risks federal sanctions violations (OFAC) and fiduciary breach.",
                "3": "Insurers advise on coverage terms, but the insured organization's executives make the decision.",
            },
            "official_citation": "ISACA CISM 2026 ECO D4 — Executive Ransomware Governance; CISA / OFAC Advisory",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D4", "ransomware", "OFAC", "board-decision"],
        },
        {
            "id": "CISM-D4-033",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "When establishing an Incident Severity Classification Matrix (e.g., P1 Critical through P4 Low), "
                "which criterion should carry the GREATEST weight?"
            ),
            "options": [
                "The technical sophistication of the malware binary.",
                "Actual or potential business impact (safety, critical service disruption, sensitive data exposure, regulatory/financial harm).",
                "The total number of SIEM log lines generated.",
                "Whether the incident occurred during business hours or on a weekend.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Incident severity MUST be anchored in business impact (CIA impact on mission-critical processes, "
                "safety, legal/regulatory harm), not technical novelty or alert volume."
            ),
            "distractor_analysis": {
                "0": "A simple credential reuse attack on the core payment gateway has vastly higher severity than an exotic zero-day on a guest Wi-Fi kiosk.",
                "2": "Log volume often reflects noisy scans with low business impact.",
                "3": "Time of day does not change business severity.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Incident Classification & Triage)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "GREATEST", "incident-classification", "business-impact"],
        },
        {
            "id": "CISM-D4-034",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization's CSIRT successfully restores an ERP cluster after a malware outbreak. Before "
                "declaring the Recovery phase complete and handing systems back to business users, what MUST occur?"
            ),
            "options": [
                "Disable SIEM alerting so the SOC can rest.",
                "Validate system/data integrity and business functionality with the Business/System Owner and maintain heightened post-recovery monitoring for signs of re-compromise.",
                "Delete all incident tickets to clean the queue.",
                "Immediately launch a new cloud migration project.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Recovery requires formal integrity and functional validation signed off by the Business Owner, paired "
                "with heightened monitoring to catch latent attacker re-entry."
            ),
            "distractor_analysis": {
                "0": "Post-recovery is a prime window for attacker re-entry—monitoring must increase, never decrease.",
                "2": "Incident records are essential for PIR, audits, and legal defense.",
                "3": "Major architectural changes should wait until stabilization and PIR are complete.",
            },
            "official_citation": "NIST SP 800-61r2 (Recovery Phase); ISACA CISM Review Manual Ch. 4",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 2,
            "tags": ["D4", "recovery-validation", "monitoring"],
        },
        {
            "id": "CISM-D4-035",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "Which metric BEST measures how quickly an enterprise's security monitoring program identifies "
                "that an adversary has breached the environment?"
            ),
            "options": [
                "Recovery Point Objective (RPO)",
                "Mean Time to Detect (MTTD) / Dwell Time",
                "Annualized Rate of Occurrence (ARO)",
                "Maximum Tolerable Downtime (MTD)",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Mean Time to Detect (MTTD) — closely related to adversary Dwell Time — directly measures detection "
                "capability speed from initial compromise to confirmed identification."
            ),
            "distractor_analysis": {
                "0": "RPO measures acceptable data loss age in DRP.",
                "2": "ARO is a quantitative risk frequency input.",
                "3": "MTD is the maximum survival downtime threshold in BIA.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Incident Management Metrics)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D4", "BEST", "MTTD", "dwell-time", "IR-metrics"],
        },
        {
            "id": "CISM-D4-036",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "An organization discovers that a critical fourth-party file-transfer library used by its payroll "
                "SaaS vendor has a zero-day exploit actively abused in the wild, and the payroll vendor confirms "
                "unauthorized data access. What should the ISM do FIRST?"
            ),
            "options": [
                "Wait passively until the payroll vendor finishes its internal investigation next month.",
                "Activate the Incident Response Plan, assess what corporate/employee data is exposed, coordinate with the vendor/Legal Counsel on containment and regulatory clocks, and disable compromised API/SFTP integrations if needed.",
                "Immediately sue the software library's open-source authors.",
                "Delete all internal copies of payroll records.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Because accountability never transfers to a vendor, a confirmed vendor breach impacting your data IS "
                "your incident. Activate your IRP immediately, scope exposed data, contain integrations, and coordinate "
                "with Legal Counsel on regulatory notification clocks."
            ),
            "distractor_analysis": {
                "0": "Passive waiting blows statutory breach notification deadlines (e.g., 72-hour GDPR).",
                "2": "Litigation does not contain active data exposure or satisfy regulatory timelines.",
                "3": "Deleting internal records destroys evidence and violates statutory payroll retention laws.",
            },
            "official_citation": "ISACA CISM 2026 ECO D4 — Third-Party Incident Coordination",
            "community_trap_warning": (
                "Never treat a third-party/SaaS breach as 'the vendor's problem.' Because your organization owns "
                "accountability for its data, you MUST invoke your own IRP immediately."
            ),
            "community_key_corrected": True,
            "provenance": "BLUEPRINT_SCENARIO",
            "difficulty": 3,
            "tags": ["D4", "FIRST", "third-party-breach", "IRP"],
        },
        {
            "id": "CISM-D4-037",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "HOTSPOT",
            "stem": (
                "HOTSPOT — Order of Volatility (RFC 3227): A forensic responder arrives at a compromised Linux "
                "application server suspected of hosting fileless in-memory malware. Which artifact MUST be "
                "collected FIRST before anything else?"
            ),
            "options": [
                "System RAM / Running Processes / Active Network Connections",
                "Local SSD File System & Disk Image",
                "Off-site Monthly Archival Backup Tapes",
                "Printed Paper Firewall Change Logs",
            ],
            "correct_indices": [0],
            "explanation_right": (
                "Per RFC 3227 Order of Volatility, the most volatile evidence (CPU registers/cache → RAM, active "
                "processes, kernel routing/socket tables) disappears instantly on reboot or power loss and MUST be "
                "captured FIRST."
            ),
            "distractor_analysis": {
                "1": "Persistent disk storage is far less volatile than RAM.",
                "2": "Off-site archival tapes are stable long-term storage.",
                "3": "Paper logs are physical and non-volatile.",
            },
            "official_citation": "RFC 3227 (Guidelines for Evidence Collection and Archiving); ISACA CISM Ch. 4",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "HOTSPOT", "order-of-volatility", "forensics"],
        },
        {
            "id": "CISM-D4-038",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an extended five-day cyber crisis, the Incident Commander notices key CSIRT engineers have "
                "worked 38 hours straight and are making configuration mistakes. What is the BEST leadership action?"
            ),
            "options": [
                "Order the engineers to stay awake until the crisis is completely over.",
                "Activate pre-planned shift rotations, cross-trained backup responders, or external IR retainer surge support to prevent burnout and critical errors.",
                "Shut down the incident war room overnight and resume tomorrow morning.",
                "Hand root passwords to untrained interns.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Sustained crises quickly degrade human judgment. Mature Incident Management readiness plans for "
                "shift handovers, cross-trained alternates, and external IR retainer surge capacity to keep decisions sharp."
            ),
            "distractor_analysis": {
                "0": "Exhausted responders commit catastrophic containment and recovery errors.",
                "2": "Abandoning an active attack overnight gives adversaries free reign.",
                "3": "Untrained personnel with root privileges amplify operational and security damage.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Managing Incident Response Personnel & Fatigue)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "BEST", "responder-fatigue", "IR-management"],
        },
        {
            "id": "CISM-D4-039",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A legal hold notice is issued by General Counsel during an active security breach investigation. "
                "What does this require from IT and Security Operations?"
            ),
            "options": [
                "Accelerate automated log deletion to save cloud storage costs.",
                "Immediately suspend routine automated deletion, rotation, or overwriting of all potentially relevant logs, emails, backups, and forensic artifacts.",
                "Publish all forensic logs publicly to prove transparency.",
                "Freeze all containment actions until a judge signs a warrant.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "A Legal Hold (Litigation Hold) legally mandates suspending routine retention/deletion schedules for "
                "in-scope records so potential evidence is not destroyed ('spoliation of evidence' incurs severe court sanctions)."
            ),
            "distractor_analysis": {
                "0": "Destroying relevant records after a legal hold constitutes illegal spoliation.",
                "2": "Records must be preserved confidentially for counsel, not published.",
                "3": "Active containment still proceeds—simply while preserving relevant logs/evidence.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Legal Hold & Evidence Preservation)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "legal-hold", "spoliation", "evidence"],
        },
        {
            "id": "CISM-D4-040",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "During an annual DRP audit, the auditor notes that the company's backup tapes are stored in a "
                "fireproof safe located inside the same primary data center building. Why is this a MAJOR finding?"
            ),
            "options": [
                "Fireproof safes are too expensive.",
                "A single site-wide catastrophe (building collapse, major flood, prolonged fire, civil exclusion zone) could destroy or cut off access to BOTH production servers and backups simultaneously.",
                "Tapes must always be stored unencrypted.",
                "Off-site storage reduces RTO to zero.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Keeping backups solely on-site creates a single point of geographic failure. Resilient backup strategy "
                "(e.g., 3-2-1-1-0) mandates geographically separated off-site / immutable cloud copies outside the primary hazard zone."
            ),
            "distractor_analysis": {
                "0": "Cost is not the continuity failure; co-location risk is.",
                "2": "Backups holding sensitive data must ALWAYS be encrypted.",
                "3": "Off-site storage ensures survivability, not zero RTO.",
            },
            "official_citation": "NIST SP 800-34r1; ISACA CISM Review Manual (Ch. 4 — Off-Site Backup Strategy)",
            "community_trap_warning": "",
            "community_key_corrected": False,
            "provenance": "OFFICIAL_SAMPLE",
            "difficulty": 1,
            "tags": ["D4", "MAJOR", "off-site-backups", "single-point-of-failure"],
        },
        {
            "id": "CISM-D4-041",
            "domain_id": "D4",
            "track": "ISACA CISM 2026",
            "paper_code": "CISM-2026",
            "item_type": "MCQ",
            "stem": (
                "A Post-Incident Review (PIR) identifies that delayed escalation occurred because front-line "
                "employees did not know how or where to report suspected phishing and suspicious workstation "
                "behavior. What is the BEST corrective measure?"
            ),
            "options": [
                "Publish a complex 50-page forensic SOP for every non-technical employee.",
                "Establish a simple, highly publicized single reporting channel (e.g., one-click phishing button and 24×7 security hotline) reinforced through ongoing security awareness.",
                "Penalize employees who report false positives so the SOC gets fewer tickets.",
                "Disable employee email reporting and rely exclusively on perimeter firewalls.",
            ],
            "correct_indices": [1],
            "explanation_right": (
                "Removing friction from incident reporting (simple, well-known single point of contact + positive "
                "reinforcement) turns the entire workforce into an effective early-detection sensor."
            ),
            "distractor_analysis": {
                "0": "Complex forensic SOPs overwhelm general employees and reduce reporting rates.",
                "2": "Punishing false positives terrifies staff into staying silent during real attacks!",
                "3": "Perimeter firewalls miss phishing, social engineering, and insider indicators.",
            },
            "official_citation": "ISACA CISM Review Manual (Ch. 4 — Incident Reporting & Escalation Channels)",
            "community_trap_warning": (
                "NEVER punish staff for reporting false-positive suspicions! ISACA emphasizes encouraging rapid, "
                "frictionless reporting so real breaches are caught early."
            ),
            "community_key_corrected": True,
            "provenance": "PUBLIC_WEB_VERIFIED",
            "difficulty": 2,
            "tags": ["D4", "BEST", "incident-reporting", "PIR"],
        },
    ]


def _build_questions_d4() -> list[dict[str, Any]]:
    return _build_questions_d4_a() + _build_questions_d4_b()



def _build_labs_part1() -> list[dict[str, Any]]:
    """Branching Executive Tabletop & Governance Decision Labs (1–10 of 20)."""
    return [
        {
            "id": "CISM-LAB-01",
            "domain_id": "D4",
            "title": "Ransomware Containment vs. Forensic Evidence Preservation",
            "scenario_type": "CRISIS_SIMULATION",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "At 03:15 UTC, EDR detects active double-extortion ransomware encrypting file shares in your "
                "European finance division while exfiltrating payroll databases. General Counsel warns criminal "
                "prosecution and GDPR 72-hour reporting are imminent. IT wants to yank power cables immediately."
            ),
            "initial_state": {
                "board_confidence": 80,
                "evidence_integrity": "INTACT",
                "lateral_spread": "ACTIVE",
                "regulatory_clock_hours": 72,
                "stakeholders": ["CISO", "General Counsel", "IT Ops VP", "Corporate Comms"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "IT Operations asks for permission to immediately cut power to the three active finance servers to stop encryption. What do you direct FIRST?",
                    "expected_pattern": "network_isolate_preserve_ram",
                    "hint": "Balance stopping active spread against RFC 3227 Order of Volatility.",
                    "points": 30,
                    "choices": [
                        "Approve cutting physical power immediately across the rack.",
                        "Execute immediate network isolation (EDR containment / switch port disable) while keeping hosts powered on to capture volatile RAM and active sockets.",
                        "Leave the servers fully connected for 24 hours to observe attacker TTPs.",
                        "Reimage the servers immediately from last night's snapshot.",
                    ],
                    "best_choice": 1,
                    "rationale": "Network isolation halts lateral movement and exfiltration immediately while preserving volatile memory (RAM, encryption keys, C2 sessions) for forensic admissibility.",
                },
                {
                    "step_num": 2,
                    "instruction": "An external investigative journalist calls the SOC desk asking to confirm the ransomware attack. How do you direct crisis communications?",
                    "expected_pattern": "route_to_comms_and_legal",
                    "hint": "Who is authorized to speak externally during an active breach?",
                    "points": 35,
                    "choices": [
                        "Have the SOC Lead share preliminary IOCs transparently on the phone.",
                        "Instruct all technical teams to decline comment and route inquiries exclusively to the designated Corporate Communications spokesperson and Legal Counsel.",
                        "Tell the reporter flatly that no incident occurred.",
                        "Publish an unvetted blog post from the CISO account.",
                    ],
                    "best_choice": 1,
                    "rationale": "Single-voice governance via Corporate Comms + Legal prevents inaccurate disclosures, preserves privilege, and ensures regulatory alignment.",
                },
                {
                    "step_num": 3,
                    "instruction": "The Finance VP demands restoring backups onto the isolated servers immediately so month-end close completes by noon, before root cause is identified. What is your decision?",
                    "expected_pattern": "eradicate_root_cause_before_recovery",
                    "hint": "What happens if Recovery precedes Eradication?",
                    "points": 35,
                    "choices": [
                        "Restore backups immediately onto the existing OS instances to satisfy Finance.",
                        "Enforce Eradication first (verify initial entry vector, revoke compromised AD/service credentials, rebuild from clean golden images, restore verified immutable backups) while activating BCP manual workarounds.",
                        "Pay the ransom immediately to speed up decryption.",
                        "Decommission the finance division permanently.",
                    ],
                    "best_choice": 1,
                    "rationale": "Skipping Eradication leaves backdoors and stolen credentials intact, causing rapid re-encryption; BCP workarounds bridge business continuity safely.",
                },
            ],
            "expected_rules": [
                "Network isolation beats power-pull when preserving volatile forensic evidence.",
                "External crisis comms flow exclusively through Legal Counsel and designated spokesperson.",
                "Eradication of root cause and persistence MUST precede Recovery.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "1. **Containment + Forensics:** Isolate via network/EDR to halt spread while capturing RAM (RFC 3227) and maintaining Chain of Custody.\n"
                "2. **Crisis Comms:** Centralize through Corporate Comms + Legal Counsel; initiate out-of-band executive bridge.\n"
                "3. **Eradication → Recovery:** Never restore onto compromised infrastructure. Rebuild clean, validate immutable backups, rotate credentials, and hold a blameless PIR."
            ),
            "official_citation": "NIST SP 800-61r2; RFC 3227; ISACA CISM Review Manual Ch. 4",
        },
        {
            "id": "CISM-LAB-02",
            "domain_id": "D2",
            "title": "Board Risk-Appetite Clash on Unpatched Legacy ERP",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "A critical ERP generating $80M/year runs on an end-of-life OS with a publicly exploited RCE flaw. "
                "Upgrading takes 9 months ($2.4M). The COO wants to 'just accept the risk' verbally so quarterly "
                "shipment targets are not delayed, even though residual exposure breaches Board risk appetite."
            ),
            "initial_state": {
                "residual_risk": "CRITICAL",
                "board_risk_appetite": "MODERATE",
                "erp_revenue_usd": 80000000,
                "stakeholders": ["CISO", "COO", "CFO", "Board Risk Committee"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "The COO tells you in a hallway conversation, 'I accept the risk—close the ticket.' What MUST you do FIRST?",
                    "expected_pattern": "document_risk_and_check_authority",
                    "hint": "Can verbal acceptance override Board risk appetite?",
                    "points": 35,
                    "choices": [
                        "Close the ticket because the COO is a senior executive.",
                        "Quantify business exposure (ALE/impact), document the risk in the Enterprise Risk Register, and verify that risks exceeding delegated appetite require formal Board/Risk Committee escalation—not verbal acceptance.",
                        "Patch the ERP over the weekend without telling the COO.",
                        "Sign the risk acceptance form yourself as CISO.",
                    ],
                    "best_choice": 1,
                    "rationale": "Verbal waivers are invalid; risks exceeding delegated appetite MUST be formally documented and escalated to the appropriate governance tier (Board Risk Committee).",
                },
                {
                    "step_num": 2,
                    "instruction": "During the 9-month upgrade window, how do you bring interim residual risk down toward Board tolerance?",
                    "expected_pattern": "layered_compensating_controls",
                    "hint": "What control type bridges infeasible primary patching?",
                    "points": 35,
                    "choices": [
                        "Wait passively until the 9-month upgrade finishes.",
                        "Deploy time-bound compensating controls (WAF/virtual patching, strict network microsegmentation, privileged access isolation, heightened 24×7 SIEM/EDR monitoring) and recalculate residual risk.",
                        "Cancel the ERP upgrade because compensating controls last forever.",
                        "Buy extra office insurance covering fire damage.",
                    ],
                    "best_choice": 1,
                    "rationale": "Compensating controls lower interim likelihood/impact while the permanent strategic upgrade proceeds.",
                },
                {
                    "step_num": 3,
                    "instruction": "What governance condition MUST accompany the temporary risk acceptance waiver for the 9-month transition?",
                    "expected_pattern": "time_bound_kri_monitored_waiver",
                    "hint": "Is risk acceptance ever permanent?",
                    "points": 30,
                    "choices": [
                        "Make the waiver permanent so the COO is not bothered again.",
                        "Set a strict 9-month expiration date, tie it to tracked upgrade milestones, attach active KRI thresholds, and require formal Risk Owner + Board Risk Committee sign-off.",
                        "Delete the item from the Risk Register once compensating controls are turned on.",
                        "Have the junior DBA co-sign the waiver.",
                    ],
                    "best_choice": 1,
                    "rationale": "All risk acceptances must be formal, time-bound, monitored via KRIs, and signed by properly authorized Risk Owners/Board.",
                },
            ],
            "expected_rules": [
                "Risks exceeding executive appetite escalate to the Board Risk Committee.",
                "Compensating controls bridge unavoidable remediation windows.",
                "Risk acceptance is ALWAYS documented, time-bound, and KRI-monitored.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Verbal risk acceptance is a major audit and governance failure. The ISM quantifies exposure, deploys "
                "compensating controls, logs residual risk in the Risk Register, and escalates above-appetite exposure "
                "with a time-bound waiver and KRI guardrails to the Board Risk Committee."
            ),
            "official_citation": "ISACA CISM Review Manual Ch. 2; COBIT 2019 EDM03 (Ensured Risk Optimization)",
        },
        {
            "id": "CISM-LAB-03",
            "domain_id": "D3",
            "title": "Nth-Party SaaS Sub-Processor Supply Chain Breach",
            "scenario_type": "EXECUTIVE_TABLETOP",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "Your third-party HR benefits SaaS vendor discloses that its unapproved fourth-party analytics "
                "sub-processor suffered an S3 bucket leak exposing 45,000 of your employees' SSNs and health elections. "
                "The HR vendor claims 'not our fault—it was our subcontractor.'"
            ),
            "initial_state": {
                "exposed_records": 45000,
                "vendor_posture": "DEFLECTING",
                "regulatory_exposure": "CRITICAL",
                "stakeholders": ["CISO", "Chief People Officer", "General Counsel", "Procurement VP"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "The HR SaaS vendor tells you to wait 30 days while they dispute liability with their fourth-party sub-processor. What is your FIRST action?",
                    "expected_pattern": "invoke_internal_irp_and_legal",
                    "hint": "Does outsourcing transfer accountability for your employee PII?",
                    "points": 35,
                    "choices": [
                        "Wait 30 days because the fourth-party subcontractor holds legal accountability.",
                        "Activate your own Incident Response Plan immediately, notify General Counsel/HR, scope exact employee data exposed, and enforce contractual breach-cooperation SLAs—because your organization retains ultimate accountability.",
                        "Terminate the HR SaaS API connection immediately without warning HR during open enrollment.",
                        "Send an informal warning email to the fourth-party sub-processor.",
                    ],
                    "best_choice": 1,
                    "rationale": "Accountability never transfers to third or fourth parties. Invoke your own IRP and legal notification clocks immediately.",
                },
                {
                    "step_num": 2,
                    "instruction": "Reviewing the HR vendor contract reveals zero restrictions on fourth-party sub-processors. What systemic Third-Party Risk Management (TPRM) remediation do you institute across Procurement?",
                    "expected_pattern": "fourth_party_flowdown_and_soc2",
                    "hint": "How do you govern nth-party supply chains contractually?",
                    "points": 35,
                    "choices": [
                        "Ban all SaaS usage across the enterprise permanently.",
                        "Mandate contractual sub-processor disclosure/prior approval, mandatory security flow-down clauses, 24-hour breach SLAs, annual SOC 2 Type II + Right-to-Audit, and documented Exit Strategies.",
                        "Rely exclusively on annual self-attestation emails from vendor sales reps.",
                        "Shift all vendor contracting to IT system administrators.",
                    ],
                    "best_choice": 1,
                    "rationale": "Strong TPRM embeds sub-processor transparency, equivalent control flow-downs, short notification SLAs, independent SOC 2 Type II assurance, and exit portability.",
                },
                {
                    "step_num": 3,
                    "instruction": "How should you prevent hidden fourth-party concentration risk across all critical SaaS providers going forward?",
                    "expected_pattern": "nth_party_dependency_mapping",
                    "hint": "What happens when multiple vendors share one sub-processor or cloud region?",
                    "points": 30,
                    "choices": [
                        "Only review Tier-1 direct vendors and ignore subcontractors.",
                        "Maintain a critical-vendor dependency register mapping fourth/nth-party sub-processors, SBOMs, and concentration risks tied to BIA continuity plans.",
                        "Require all vendors to use identical software stacks.",
                        "Ask vendors not to mention subcontractors in reports.",
                    ],
                    "best_choice": 1,
                    "rationale": "Mapping fourth-party dependencies and concentration risks reveals correlated failure modes before a single sub-processor takes down multiple business units.",
                },
            ],
            "expected_rules": [
                "Accountability NEVER transfers to third or fourth parties.",
                "Vendor breach impacting your data triggers YOUR Incident Response Plan immediately.",
                "Enforce contractual sub-processor approval, flow-down clauses, SOC 2 Type II, and exit plans.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "An nth-party leak of your employee PII is legally YOUR incident. Activate IRP + Legal immediately, "
                "hold the Tier-1 vendor contractually accountable, and upgrade TPRM contracts with sub-processor approval, "
                "control flow-downs, 24-hour breach SLAs, SOC 2 Type II verification, and concentration-risk mapping."
            ),
            "official_citation": "ISACA CISM 2026 ECO D3 (Third-Party/Nth-Party); GDPR Art. 28 & 33",
        },
        {
            "id": "CISM-LAB-04",
            "domain_id": "D4",
            "title": "BIA-to-DRP Alignment: Sales Claims 15-Min RTO vs. 12-Hour Backup",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "During an annual resilience review, the VP of Sales claims the CRM needs a 15-minute RTO and "
                "5-minute RPO. Infrastructure currently runs nightly off-site backups yielding a 12-hour RTO and "
                "24-hour RPO. Active-active failover would cost $1.4M/year."
            ),
            "initial_state": {
                "claimed_rto_min": 15,
                "actual_rto_hours": 12,
                "actual_rpo_hours": 24,
                "active_active_cost_usd": 1400000,
                "stakeholders": ["CISO", "VP Sales", "CFO", "Infrastructure Director"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What MUST you do FIRST before requesting $1.4M for active-active CRM infrastructure?",
                    "expected_pattern": "conduct_objective_bia",
                    "hint": "Never buy recovery tiers based on unvalidated stakeholder wishes.",
                    "points": 35,
                    "choices": [
                        "Purchase the $1.4M active-active cloud cluster immediately.",
                        "Conduct a formal, objective Business Impact Analysis (BIA) with Sales and Finance to quantify true hourly downtime revenue loss, MTD, WRT, and SDO.",
                        "Tell the VP of Sales that 12 hours is good enough without analysis.",
                        "Switch to an unverified reciprocal agreement.",
                    ],
                    "best_choice": 1,
                    "rationale": "An objective BIA anchors recovery targets in real financial/operational impact rather than anecdotal preferences.",
                },
                {
                    "step_num": 2,
                    "instruction": "The BIA reveals true MTD = 8 hours, WRT = 2 hours, and acceptable data loss = 1 hour (RPO = 1h), with downtime costing $25,000/hour. What is the maximum permissible RTO and best-fit recovery tier?",
                    "expected_pattern": "rto_6h_warm_site_hourly_replication",
                    "hint": "Remember RTO + WRT <= MTD!",
                    "points": 35,
                    "choices": [
                        "RTO = 8 hours with nightly tape backups.",
                        "RTO <= 6 hours (8h MTD − 2h WRT) paired with hourly replication (meeting 1h RPO) via a cost-effective Warm Site / Pilot-Light Cloud DR tier.",
                        "RTO = 10 hours using a Cold Site.",
                        "RTO = 0 seconds active-active costing $1.4M/year.",
                    ],
                    "best_choice": 1,
                    "rationale": "Max RTO = MTD (8h) − WRT (2h) = 6h, and 1h RPO requires hourly replication. A Warm/Pilot-Light cloud tier satisfies BIA targets at a fraction of $1.4M.",
                },
                {
                    "step_num": 3,
                    "instruction": "Once the new Warm Cloud DR architecture is built, which test BEST proves that 6-hour RTO and 1-hour RPO are achievable without disrupting live sales operations?",
                    "expected_pattern": "parallel_dr_test",
                    "hint": "Maximum technical validation with zero primary outage.",
                    "points": 30,
                    "choices": [
                        "Checklist desk review only.",
                        "Parallel DR test restoring replicated CRM workloads into the alternate cloud region and validating transaction accuracy alongside live primary operations.",
                        "Unannounced Full Interruption shutdown during end-of-quarter close.",
                        "Verbal confirmation from the backup vendor.",
                    ],
                    "best_choice": 1,
                    "rationale": "Parallel testing measures actual restore duration and data integrity against RTO/RPO targets with zero production interruption.",
                },
            ],
            "expected_rules": [
                "BIA always precedes recovery architecture spending.",
                "RTO + WRT <= MTD; RPO dictates replication cadence.",
                "Parallel testing validates technical RTO/RPO without live disruption.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Always replace subjective 'zero-downtime' demands with an objective BIA showing the cost-of-downtime "
                "curve vs. cost-of-recovery curve. Here, `RTO <= 6h` (`8h MTD - 2h WRT`) and `RPO = 1h` justify a "
                "cost-effective Warm/Pilot-Light cloud tier verified via Parallel Testing."
            ),
            "official_citation": "ISO 22301:2019; NIST SP 800-34r1; ISACA CISM Review Manual Ch. 4",
        },
        {
            "id": "CISM-LAB-05",
            "domain_id": "D1",
            "title": "[2026 ECO] Enterprise Architecture Cloud Migration Governance Gate",
            "scenario_type": "ARCHITECTURE_REVIEW",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "Your enterprise launches a 3-year Enterprise Architecture modernization migrating 120 core apps to "
                "hybrid cloud. Business leaders bypassed Security during Phase A (Architecture Vision) and already "
                "shortlisted two cloud vendors with conflicting identity models."
            ),
            "initial_state": {
                "ea_phase": "PHASE_A_VISION",
                "arb_security_seat": False,
                "apps_in_scope": 120,
                "stakeholders": ["CISO", "Chief Enterprise Architect", "CIO", "Steering Committee"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What is your FIRST governance action to embed security systematically into this Enterprise Architecture transformation?",
                    "expected_pattern": "secure_arb_voting_seat_and_principles",
                    "hint": "Leverage executive governance structures rather than blocking engineers ad hoc.",
                    "points": 35,
                    "choices": [
                        "Send angry emails to cloud engineers telling them to stop building.",
                        "Escalate through the Information Security Steering Committee / executive sponsor to establish a mandatory security seat on the Enterprise Architecture Review Board (ARB) and publish binding EA security principles.",
                        "Wait until Phase G (Implementation) and run penetration tests.",
                        "Allow each of the 120 app teams to choose its own identity provider.",
                    ],
                    "best_choice": 1,
                    "rationale": "Under the 2026 CISM D1 ECO, embedding security governance into the ARB at the earliest Architecture Vision phase ensures consistent, cost-effective security-by-design across all 120 apps.",
                },
                {
                    "step_num": 2,
                    "instruction": "Which TOGAF Enterprise Architecture domain should you review FIRST with the Chief Architect to prioritize security investments?",
                    "expected_pattern": "business_architecture_first",
                    "hint": "Top-down alignment always starts with value streams.",
                    "points": 35,
                    "choices": [
                        "Technology Architecture (network switches and hypervisors).",
                        "Business Architecture (critical value streams, regulatory scope, and mission-critical capabilities) followed by Data Architecture.",
                        "Physical Rack Architecture.",
                        "Endpoint Antivirus Configuration.",
                    ],
                    "best_choice": 1,
                    "rationale": "Business Architecture establishes business criticality and compliance boundaries, which then govern Data, Application, and Technology security blueprints.",
                },
                {
                    "step_num": 3,
                    "instruction": "Two divisions want completely separate Identity Providers to move faster. What EA governance principle should you enforce?",
                    "expected_pattern": "standardized_reusable_building_blocks",
                    "hint": "Why does EA standardization reduce risk and TCO?",
                    "points": 30,
                    "choices": [
                        "Approve separate IdPs for every division to avoid political friction.",
                        "Enforce a standardized Enterprise Identity Architecture building block (federated enterprise IdP + MFA) to reduce attack surface, eliminate duplication, and simplify auditability—requiring formal exception review for any deviation.",
                        "Eliminate authentication on internal cloud apps.",
                        "Outsource identity governance without SLAs.",
                    ],
                    "best_choice": 1,
                    "rationale": "Reusable EA security building blocks eliminate fragmented identity silos, shrink attack surface, and optimize enterprise resource usage.",
                },
            ],
            "expected_rules": [
                "Security MUST sit on the Enterprise Architecture Review Board (ARB) from Phase A.",
                "Business Architecture anchors Data, Application, and Technology security decisions.",
                "Standardized reusable EA building blocks reduce complexity, risk, and TCO.",
            ],
            "solution_md": (
                "### Executive Debrief (2026 ECO D1 Focus)\n"
                "Enterprise Architecture governance prevents expensive post-hoc security retrofits. Establish a formal "
                "ARB mandate via the Steering Committee, review Business & Data Architecture first, and standardize "
                "reusable security building blocks across the 120-app portfolio."
            ),
            "official_citation": "ISACA CISM 2026 ECO D1 — Enterprise Architecture; TOGAF 10th Ed.; COBIT 2019 APO03",
        },
        {
            "id": "CISM-LAB-06",
            "domain_id": "D3",
            "title": "[2026 ECO] SABSA Information Security Architecture Harmonization in M&A",
            "scenario_type": "ARCHITECTURE_REVIEW",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "Your company acquires a high-growth SaaS competitor. The M&A integration lead demands interconnecting "
                "both corporate networks on Day 1 so sales teams share CRM pipelines. You have zero visibility into "
                "the acquired firm's security architecture or active compromises."
            ),
            "initial_state": {
                "day_1_network_link": "REQUESTED",
                "target_visibility": "UNKNOWN",
                "stakeholders": ["CISO", "M&A Integration VP", "Chief Architect", "General Counsel"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What is your FIRST architectural decision regarding Day-1 network interconnection?",
                    "expected_pattern": "quarantine_segment_before_connect",
                    "hint": "Never assume an acquired network is clean.",
                    "points": 35,
                    "choices": [
                        "Approve full site-to-site VPN peering on Day 1 to please the M&A VP.",
                        "Maintain strict network quarantine/segmentation (allowing only tightly brokered, zero-trust SaaS/identity-federated app access if needed) until a threat hunt, risk assessment, and security architecture baseline are completed.",
                        "Shut down the acquired company's customer portal permanently.",
                        "Copy all acquired source code onto parent servers immediately.",
                    ],
                    "best_choice": 1,
                    "rationale": "Maintaining segmentation protects the parent network from latent compromises while enabling safe brokered collaboration.",
                },
                {
                    "step_num": 2,
                    "instruction": "To harmonize both firms' disparate security tools into one cohesive Information Security Architecture using SABSA, where do you begin?",
                    "expected_pattern": "sabsa_contextual_conceptual_first",
                    "hint": "SABSA builds top-down from business attributes, not bottom-up from tools.",
                    "points": 35,
                    "choices": [
                        "Immediately rip out all firewalls and replace them with parent-brand hardware.",
                        "Map Contextual and Conceptual business protection attributes across the combined enterprise, then define a unified Logical Security Architecture before rationalizing Physical/Component tools.",
                        "Keep both redundant security stacks permanently.",
                        "Skip architecture design and rely solely on written policies.",
                    ],
                    "best_choice": 1,
                    "rationale": "SABSA top-down traceability aligns combined business drivers to logical security services before rationalizing vendor components.",
                },
                {
                    "step_num": 3,
                    "instruction": "How do you ensure newly developed combined-company features adhere to the harmonized Information Security Architecture?",
                    "expected_pattern": "paved_reference_architecture_devsecops",
                    "hint": "Embed architecture guardrails directly into delivery lifecycles.",
                    "points": 30,
                    "choices": [
                        "Audit applications once every three years.",
                        "Publish standardized Security Reference Architectures (cloud landing zones, Zero Trust identity patterns) and integrate automated architecture/SDLC stage-gate reviews.",
                        "Rely on developers remembering policy PDFs.",
                        "Allow unrestricted self-provisioning without guardrails.",
                    ],
                    "best_choice": 1,
                    "rationale": "Paved reference architectures plus SDLC/PMO stage-gates enforce consistent secure-by-design at scale.",
                },
            ],
            "expected_rules": [
                "Never blindly peer an acquired network on Day 1—segment and assess first.",
                "Apply SABSA top-down (Contextual → Conceptual → Logical → Physical → Component).",
                "Standardize reusable reference architectures embedded in SDLC/PMO gates.",
            ],
            "solution_md": (
                "### Executive Debrief (2026 ECO D3 Focus)\n"
                "Quarantine acquired networks until assessed, harmonize disparate controls via SABSA top-down layers "
                "(business attributes → logical services → rationalized components), and enforce reference architectures "
                "through DevSecOps and PMO stage gates."
            ),
            "official_citation": "ISACA CISM 2026 ECO D3 — Information Security Architecture; SABSA",
        },
        {
            "id": "CISM-LAB-07",
            "domain_id": "D2",
            "title": "Shadow Generative AI Adoption & Risk Acceptance Governance",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "CASB telemetry reveals 340 employees—including R&D and Legal staff—are pasting confidential source "
                "code and draft M&A term sheets into consumer public GenAI chatbots that train on user prompts."
            ),
            "initial_state": {
                "shadow_ai_users": 340,
                "sensitive_data_exposed": True,
                "approved_enterprise_ai": False,
                "stakeholders": ["CISO", "General Counsel", "Chief Innovation Officer", "R&D VP"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What should you do FIRST upon confirming confidential data uploads to public GenAI?",
                    "expected_pattern": "assess_exposure_engage_legal_and_business",
                    "hint": "Assess impact/exposure and address the business driver rather than purely punishing staff.",
                    "points": 35,
                    "choices": [
                        "Terminate all 340 employees immediately for policy violation.",
                        "Assess the classification/scope of exposed data with Legal Counsel, log the emerging risk in the Risk Register, and engage business leaders to understand productivity drivers.",
                        "Ignore the telemetry because AI boosts productivity.",
                        "Turn off internet access for the entire R&D department.",
                    ],
                    "best_choice": 1,
                    "rationale": "Assess legal/IP exposure first, record risk formally, and collaborate with business leaders so governance enables safe innovation.",
                },
                {
                    "step_num": 2,
                    "instruction": "What is the BEST sustainable combination of governance and technical controls to resolve Shadow AI?",
                    "expected_pattern": "governed_enterprise_ai_plus_policy_dlp",
                    "hint": "Security enables business safely: offer a secure paved path plus guardrails.",
                    "points": 35,
                    "choices": [
                        "Block all AI websites permanently without providing any approved alternative.",
                        "Issue an Acceptable Use Policy/Standard for AI, provision a vetted enterprise GenAI instance (zero-data-retention contract, SSO, logging), deliver role-based awareness, and apply CASB/DLP guardrails against unapproved consumer tools.",
                        "Ask staff verbally to avoid pasting secrets.",
                        "Let every department sign its own consumer AI subscriptions.",
                    ],
                    "best_choice": 1,
                    "rationale": "Providing a secure, contractually protected enterprise AI platform eliminates the incentive for Shadow AI while DLP/policy enforces boundaries.",
                },
                {
                    "step_num": 3,
                    "instruction": "The Chief Innovation Officer asks to upload Restricted customer PII to an experimental beta AI plugin that lacks SOC 2 certification. Who can authorize any exception, and under what conditions?",
                    "expected_pattern": "risk_owner_board_with_legal_privacy_check",
                    "hint": "Can anyone accept a violation of statutory privacy law?",
                    "points": 30,
                    "choices": [
                        "The CISO can grant a verbal 2-year waiver.",
                        "First verify Legal/Privacy statutory compliance (non-negotiable); if legally permissible, require formal risk assessment, compensating controls (anonymization/synthetic data), expiration date, and accountable Business Risk Owner/Executive sign-off.",
                        "The AI plugin vendor can sign an email waiver.",
                        "No review is needed for beta pilots.",
                    ],
                    "best_choice": 1,
                    "rationale": "Statutory privacy rules cannot be waived by internal risk acceptance; substituting anonymized/synthetic data mitigates risk while enabling innovation.",
                },
            ],
            "expected_rules": [
                "Assess data/legal exposure first before punitive action.",
                "Solve Shadow AI by pairing a governed enterprise AI alternative with policy, awareness, and DLP.",
                "Never accept illegal privacy exposure; anonymize/mask data for pilots.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Shadow AI thrives when security only says 'No.' Assess exposure with Legal, register the risk, launch a "
                "contractually safe enterprise GenAI platform with clear AI AUP + DLP guardrails, and use anonymized data for pilots."
            ),
            "official_citation": "ISACA CISM 2026 ECO D2 (Emerging Threats) & D3 (Data Protection / Policy)",
        },
        {
            "id": "CISM-LAB-08",
            "domain_id": "D4",
            "title": "GDPR 72-Hour Supervisory Notification vs. Legal Hold & Investigation",
            "scenario_type": "CRISIS_SIMULATION",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "At Hour 48 after confirming unauthorized access to an EU customer database, forensics has confirmed "
                "exfiltration of 12,000 customer names and emails, but has NOT yet determined whether encrypted payment "
                "tokens were also cracked. Engineering wants to wait 10 days for 100% certainty before telling regulators."
            ),
            "initial_state": {
                "hours_elapsed": 48,
                "gdpr_deadline_hours": 72,
                "forensics_complete": False,
                "legal_hold_active": False,
                "stakeholders": ["CISO", "Data Protection Officer (DPO)", "General Counsel", "Lead Forensics"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "Engineering urges delaying supervisory authority notification past Hour 72 until forensics finishes next week. What MUST you advise Legal Counsel and the DPO?",
                    "expected_pattern": "phased_gdpr_notification_within_72h",
                    "hint": "Does GDPR Art. 33 allow phased notifications?",
                    "points": 35,
                    "choices": [
                        "Wait 10 days until every forensic detail is 100% finalized.",
                        "Submit an initial phased notification to the EU supervisory authority via Legal Counsel/DPO within the 72-hour window with verified facts, committing to supplemental updates as forensics progresses.",
                        "Skip notification entirely because payment tokens might still be encrypted.",
                        "Have the SOC analyst email the EU regulator directly without Legal review.",
                    ],
                    "best_choice": 1,
                    "rationale": "GDPR Art. 33(4) explicitly permits phased reporting; missing the 72-hour deadline waiting for perfection violates statutory law.",
                },
                {
                    "step_num": 2,
                    "instruction": "SIEM logs are set to auto-purge after 30 days, and an active class-action litigation threat has surfaced. What action MUST General Counsel and IT execute immediately?",
                    "expected_pattern": "issue_formal_legal_hold",
                    "hint": "Prevent spoliation of evidence.",
                    "points": 35,
                    "choices": [
                        "Let routine 30-day log purging proceed to minimize discoverable records.",
                        "Issue and enforce a formal Legal Hold immediately suspending all automated log, email, backup, and image deletion for in-scope systems while maintaining Chain of Custody.",
                        "Manually edit timestamps to simplify the timeline.",
                        "Archive logs onto an unencrypted personal USB drive.",
                    ],
                    "best_choice": 1,
                    "rationale": "A Legal Hold prevents illegal spoliation of evidence and protects organizational legal defense.",
                },
                {
                    "step_num": 3,
                    "instruction": "To protect sensitive draft forensic root-cause reports during anticipated litigation, how should external forensic consultants be contracted?",
                    "expected_pattern": "engage_via_external_legal_counsel",
                    "hint": "Attorney-client privilege / work-product doctrine.",
                    "points": 30,
                    "choices": [
                        "Contract directly through the IT Help Desk purchase order.",
                        "Engage and direct external forensic investigators through External Legal Counsel to help maintain legal privilege over investigative work product (subject to local jurisdiction).",
                        "Post forensic findings on a public GitHub issue.",
                        "Avoid writing any incident documentation at all.",
                    ],
                    "best_choice": 1,
                    "rationale": "Counsel-directed forensic retainers establish legal privilege guardrails while still supporting accurate statutory disclosures.",
                },
            ],
            "expected_rules": [
                "Meet GDPR 72-hour deadline using phased disclosures—never wait weeks for 100% completion.",
                "Enforce immediate Legal Hold to prevent spoliation of evidence.",
                "Engage external forensic retainers via Legal Counsel for privilege.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Coordinate tightly with the DPO and General Counsel to file a timely phased GDPR Art. 33 notification "
                "within 72 hours, immediately issue a Legal Hold across logs/backups, and channel external forensics "
                "under Legal Counsel privilege."
            ),
            "official_citation": "EU GDPR Art. 33(1) & 33(4); ISACA CISM Review Manual Ch. 4",
        },
        {
            "id": "CISM-LAB-09",
            "domain_id": "D1",
            "title": "Security Steering Committee Charter & Competing Business Unit Priorities",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "You inherit a fragmented security program where the Retail VP, Manufacturing VP, and CIO publicly "
                "fight over security priorities and routinely ignore corporate policies because they feel 'Security "
                "imposes arbitrary rules without understanding our P&L.'"
            ),
            "initial_state": {
                "executive_alignment": "LOW",
                "steering_committee_exists": False,
                "policy_bypass_rate": "HIGH",
                "stakeholders": ["CISO", "CEO", "Retail VP", "Manufacturing VP", "CIO", "General Counsel"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What governance structure is the MOST effective mechanism to establish cross-enterprise buy-in and mediate conflicting business unit priorities?",
                    "expected_pattern": "establish_steering_committee",
                    "hint": "ISACA's #1 cross-functional executive alignment body.",
                    "points": 35,
                    "choices": [
                        "Issue stricter disciplinary memos directly from the SOC.",
                        "Charter a cross-functional Information Security Steering Committee sponsored by the CEO/Executive team with voting leaders from Retail, Manufacturing, Finance, Legal, HR, IT, and Security.",
                        "Move the CISO under the Retail VP.",
                        "Allow each business unit to opt out of security policies.",
                    ],
                    "best_choice": 1,
                    "rationale": "A formal executive Steering Committee ensures shared ownership, transparent priority tradeoffs, and enterprise-wide alignment.",
                },
                {
                    "step_num": 2,
                    "instruction": "The CIO demands that the CISO report to the VP of IT Infrastructure 'to keep IT unified.' How should you address this governance concern with the CEO/Audit Committee?",
                    "expected_pattern": "preserve_reporting_independence",
                    "hint": "Conflict of interest between IT delivery and security oversight.",
                    "points": 35,
                    "choices": [
                        "Agree immediately to report under IT Infrastructure.",
                        "Explain the governance conflict of interest (IT Ops prioritizes speed/uptime while Security must independently challenge risk) and recommend reporting to the CEO, CRO, or General Counsel with dotted-line access to the Board Audit/Risk Committee.",
                        "Quit without presenting governance options.",
                        "Ask Internal Audit to run the Security Operations Center.",
                    ],
                    "best_choice": 1,
                    "rationale": "Independent reporting prevents operational delivery pressures from suppressing material cyber risk reporting to the Board.",
                },
                {
                    "step_num": 3,
                    "instruction": "What metric framework should you introduce to the Steering Committee so all VPs evaluate security in business terms?",
                    "expected_pattern": "business_aligned_balanced_scorecard",
                    "hint": "Speak P&L, risk appetite, and business value—not packet counts.",
                    "points": 30,
                    "choices": [
                        "Weekly raw firewall drop counts per subnet.",
                        "A Security Balanced Scorecard featuring business-aligned KGIs, KPIs, and KRIs mapped to each business unit's critical value streams and risk appetite.",
                        "Lists of unpatched software version numbers.",
                        "Individual employee login timestamps.",
                    ],
                    "best_choice": 1,
                    "rationale": "Business-aligned Balanced Scorecards and KRIs translate security performance into executive risk and value decisions.",
                },
            ],
            "expected_rules": [
                "Charter a cross-functional Information Security Steering Committee for alignment.",
                "Protect CISO independence from IT delivery conflicts of interest.",
                "Report business-aligned KGIs/KPIs/KRIs via a Balanced Scorecard.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Eliminate turf wars by chartering a CEO-sponsored Information Security Steering Committee, protecting "
                "CISO reporting independence (with Board committee visibility), and shifting reporting to business-aligned "
                "Balanced Scorecard metrics."
            ),
            "official_citation": "COBIT 2019 EDM01; ISACA CISM Review Manual Ch. 1",
        },
        {
            "id": "CISM-LAB-10",
            "domain_id": "D2",
            "title": "Quantitative Risk Business Case (SLE/ALE/ROI) Rejected by CFO",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "The CFO rejected your $450,000/year request for automated API abuse protection, saying 'Your slide "
                "deck only showed red heat-map boxes—prove the financial ROI!' Asset value = $6,000,000; current "
                "EF = 20%; ARO = 0.5/yr. The control cuts EF to 5%."
            ),
            "initial_state": {
                "asset_value_usd": 6000000,
                "ef_before": 0.20,
                "ef_after": 0.05,
                "aro": 0.5,
                "acs_usd": 450000,
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "Compute ALE_before, ALE_after, and annual risk reduction. Is the $450,000/yr control financially justified on pure ALE math?",
                    "expected_pattern": "ale_reduction_450k_breaks_even",
                    "hint": "SLE = AV × EF; ALE = SLE × ARO.",
                    "points": 35,
                    "choices": [
                        "ALE_before = $1,200,000; ALE_after = $300,000; savings = $900,000/yr → huge profit.",
                        "SLE_before = $1.2M → ALE_before = $600k; SLE_after = $300k → ALE_after = $150k; savings = $450k/yr vs. $450k/yr cost (Net = $0 break-even).",
                        "ALE_before = $60,000; control wastes $390,000/yr.",
                        "Quantitative math cannot be calculated without qualitative heat maps.",
                    ],
                    "best_choice": 1,
                    "rationale": "SLE_before = $6M × 0.20 = $1.2M; ALE_before = $1.2M × 0.5 = $600k. SLE_after = $6M × 0.05 = $300k; ALE_after = $300k × 0.5 = $150k. Reduction = $450k = ACS ($450k) → break-even ($0 net).",
                },
                {
                    "step_num": 2,
                    "instruction": "Because the $450k vendor proposal merely breaks even ($0 net value), what is the BEST executive action to bring back to the CFO?",
                    "expected_pattern": "evaluate_cost_effective_alternatives",
                    "hint": "Every business case must evaluate alternatives and TCO!",
                    "points": 35,
                    "choices": [
                        "Inflate ARO artificially from 0.5 to 2.0 so ROI looks positive.",
                        "Evaluate more cost-effective alternatives (e.g., native API gateway rate-limiting + OAuth hardening costing $180k/yr achieving similar ALE reduction -> +$270k net benefit) AND quantify regulatory/reputational avoidance.",
                        "Give up on protecting the $6M API entirely.",
                        "Buy the $450k tool anyway without CFO approval.",
                    ],
                    "best_choice": 1,
                    "rationale": "Never fabricate risk math! Optimizing control selection to lower TCO while preserving risk reduction delivers genuine positive ROI and earns CFO trust.",
                },
                {
                    "step_num": 3,
                    "instruction": "What if a mandatory financial regulation legally required this API control even when ACS slightly exceeded direct ALE?",
                    "expected_pattern": "regulatory_mandate_overrides_pure_ale",
                    "hint": "Two exceptions override strict Cost < ALE.",
                    "points": 30,
                    "choices": [
                        "Skip the control because Cost > ALE.",
                        "Proceed with the most cost-effective compliant design because statutory/regulatory mandates (and human life safety) supersede pure direct-ALE math—noting avoided regulatory penalties and license loss in the business case.",
                        "Wait for a regulator to fine the firm first.",
                        "Hide the API from auditors.",
                    ],
                    "best_choice": 1,
                    "rationale": "Regulatory compliance and life safety override narrow direct-loss ALE formulas; include avoided statutory fines in full business-case analysis.",
                },
            ],
            "expected_rules": [
                "Never falsify quantitative risk inputs to force budget approval.",
                "Compare multiple cost-effective alternatives in every business case (TCO/ROI).",
                "Regulatory mandates and human life safety override pure direct-ALE math.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Verify exact math (`ALE_before = $600k`, `ALE_after = $150k`, savings `$450k` = break-even). Instead of "
                "fudging numbers, present lower-TCO alternatives delivering positive net safeguard value, and clearly note "
                "any mandatory regulatory obligations."
            ),
            "official_citation": "ISACA CISM Review Manual Ch. 1 (Business Case) & Ch. 2 (Quantitative Risk Math)",
        },
    ]



def _build_labs_part2() -> list[dict[str, Any]]:
    """Branching Executive Tabletop & Governance Decision Labs (11–20 of 20)."""
    return [
        {
            "id": "CISM-LAB-11",
            "domain_id": "D3",
            "title": "[2026 ECO] Zero Trust Architecture Modernization vs. Operational Disruption",
            "scenario_type": "ARCHITECTURE_REVIEW",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "After a peer company suffers a flat-network ransomware wipe, your CEO demands 'Zero Trust across "
                "every server by next quarter.' Your enterprise runs 200 legacy and cloud apps with undocumented "
                "east-west dependencies."
            ),
            "initial_state": {
                "network_topology": "FLAT_PERIMETER",
                "apps_documented_pct": 25,
                "ceo_urgency": "VERY_HIGH",
                "stakeholders": ["CISO", "CEO", "Network Director", "Business Unit Heads"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What MUST you do FIRST before enforcing Zero Trust deny-all microsegmentation across 200 applications?",
                    "expected_pattern": "discover_classify_crown_jewels_and_flows",
                    "hint": "Enforcing blind deny-all breaks undocumented critical workflows.",
                    "points": 35,
                    "choices": [
                        "Enable strict deny-all microsegmentation across all 200 apps on Monday morning.",
                        "Inventory and classify crown-jewel assets/data flows (NIST SP 800-207 protect surface), run passive telemetry discovery, and design a phased roadmap starting with highest-risk assets.",
                        "Tell the CEO Zero Trust is impossible on legacy networks.",
                        "Purchase three competing Zero Trust vendor platforms simultaneously.",
                    ],
                    "best_choice": 1,
                    "rationale": "Mapping the protect surface, business dependencies, and traffic flows in monitor mode prevents catastrophic self-inflicted outages while targeting crown jewels first.",
                },
                {
                    "step_num": 2,
                    "instruction": "Which Zero Trust logical triad (NIST SP 800-207) should your Security Architecture blueprint standardize?",
                    "expected_pattern": "pe_pa_pep_architecture",
                    "hint": "Control plane vs. data plane enforcement.",
                    "points": 35,
                    "choices": [
                        "Static perimeter VLAN ACLs and shared VPN passwords.",
                        "Decoupled Policy Engine (PE) for dynamic risk decisions, Policy Administrator (PA) for session brokerage, and Policy Enforcement Point (PEP) for resource gating backed by phishing-resistant MFA and device posture.",
                        "Single castle-and-moat firewall with implicit internal trust.",
                        "Manual spreadsheet access lists updated annually.",
                    ],
                    "best_choice": 1,
                    "rationale": "NIST SP 800-207 PE/PA/PEP decouples continuous trust evaluation from enforcement, removing implicit network-location trust.",
                },
                {
                    "step_num": 3,
                    "instruction": "How do you manage executive expectations while delivering rapid risk reduction within the CEO's quarter?",
                    "expected_pattern": "phased_quick_wins_and_kpi_reporting",
                    "hint": "Pair immediate high-impact wins with multi-year architectural maturity.",
                    "points": 30,
                    "choices": [
                        "Promise 100% enterprise Zero Trust completion in 90 days.",
                        "Present a realistic phased roadmap delivering immediate 90-day quick wins (phishing-resistant MFA, privileged tier isolation, crown-jewel protect surface) while tracking multi-quarter architecture milestones via Steering Committee KPIs.",
                        "Stop communicating with the CEO until year three.",
                        "Rebrand the existing perimeter firewall as 'Zero Trust.'",
                    ],
                    "best_choice": 1,
                    "rationale": "Transparent executive governance pairs rapid high-impact risk reduction with realistic multi-phase architecture execution.",
                },
            ],
            "expected_rules": [
                "Map protect surface and baseline traffic before enforcing microsegmentation.",
                "Align to NIST SP 800-207 PE/PA/PEP dynamic verification.",
                "Deliver phased quick wins without breaking business operations.",
            ],
            "solution_md": (
                "### Executive Debrief (2026 ECO D3 Focus)\n"
                "Zero Trust is a phased architectural journey, not a single-switch toggle. Start by classifying crown-jewel "
                "protect surfaces, baseline flows in monitor mode, deploy NIST SP 800-207 PE/PA/PEP controls in phases, "
                "and report honest milestone KPIs to leadership."
            ),
            "official_citation": "NIST SP 800-207; ISACA CISM 2026 ECO D3 — Information Security Architecture",
        },
        {
            "id": "CISM-LAB-12",
            "domain_id": "D4",
            "title": "Full-Interruption DR Test Proposal on Live Production Payment Rail",
            "scenario_type": "EXECUTIVE_TABLETOP",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "An external regulator demands proof that your real-time payment switch can recover within its 2-hour "
                "RTO. An eager Infrastructure VP proposes pulling power on the primary payment data center on Tuesday "
                "at 10:00 AM without prior lower-tier testing."
            ),
            "initial_state": {
                "prior_dr_tests": "CHECKLIST_ONLY",
                "target_rto_hours": 2,
                "proposed_test": "UNANNOUNCED_FULL_INTERRUPTION",
                "stakeholders": ["CISO", "Infrastructure VP", "COO", "Chief Compliance Officer"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "How do you respond to the Infrastructure VP's Tuesday 10:00 AM Full Interruption proposal?",
                    "expected_pattern": "reject_premature_full_interruption",
                    "hint": "Only a Checklist review has ever been performed!",
                    "points": 35,
                    "choices": [
                        "Approve the Tuesday shutdown immediately to impress the regulator.",
                        "Reject jumping directly from Checklist to live Full Interruption; escalate to the COO/Steering Committee citing unacceptable risk of a self-inflicted payment outage and propose progressive testing.",
                        "Allow the test only if the SOC does not watch.",
                        "Tell the regulator that DR testing is unnecessary.",
                    ],
                    "best_choice": 1,
                    "rationale": "Jumping from Checklist straight to peak-hours Full Interruption invites catastrophic business failure; ISACA mandates ascending the testing ladder methodically.",
                },
                {
                    "step_num": 2,
                    "instruction": "Which testing progression satisfies the regulator's demand for technical proof while protecting live payment processing?",
                    "expected_pattern": "walkthrough_tabletop_simulation_parallel",
                    "hint": "Climb the ladder up to Parallel Test first!",
                    "points": 35,
                    "choices": [
                        "Checklist → Verbal Attestation.",
                        "Structured Walkthrough → Tabletop Exercise → Simulation → Parallel Test (running mirrored/synthetic payment workloads concurrently on the DR switch to prove <2h RTO with zero primary outage).",
                        "Repeat Checklist reviews four times.",
                        "Skip directly to Full Interruption on Friday night instead.",
                    ],
                    "best_choice": 1,
                    "rationale": "Parallel testing proves real infrastructure recovery time and transaction integrity without taking down primary production.",
                },
                {
                    "step_num": 3,
                    "instruction": "If Senior Management later authorizes a scheduled Full Interruption test after two flawless Parallel Tests, what safeguards MUST be in place?",
                    "expected_pattern": "maintenance_window_rollback_exec_signoff",
                    "hint": "Pre-approved window, rollback criteria, executive sign-off, and customer notice.",
                    "points": 30,
                    "choices": [
                        "Keep it secret from all recovery engineers.",
                        "Formal Senior Management/Business Owner sign-off, scheduled low-volume maintenance window, pre-defined abort/rollback triggers, stakeholder notification, and formal post-test gap remediation.",
                        "Disable monitoring alerts during failover.",
                        "Skip documenting any failures discovered during the test.",
                    ],
                    "best_choice": 1,
                    "rationale": "Controlled Full Interruption requires executive sign-off, low-impact scheduling, explicit abort/rollback criteria, and rigorous documentation of lessons learned.",
                },
            ],
            "expected_rules": [
                "Never jump from Checklist straight to Full Interruption on live critical systems.",
                "Use Parallel Testing for highest technical proof with zero primary outage.",
                "Full Interruption requires prior Parallel success, executive sign-off, and rollback criteria.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Protect production stability by climbing the testing ladder: Walkthrough → Tabletop → Simulation → "
                "Parallel Test. Only consider a scheduled, rollback-protected Full Interruption after Parallel success "
                "and formal executive authorization."
            ),
            "official_citation": "ISACA CISM Review Manual Ch. 4; NIST SP 800-84; ISO 22301",
        },
        {
            "id": "CISM-LAB-13",
            "domain_id": "D1",
            "title": "Security Policy Violation by Chief Revenue Officer (Executive Exception Governance)",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "DLP alerts show the Chief Revenue Officer (CRO) disabled laptop disk encryption via an old admin "
                "bypass and routinely emails unencrypted confidential customer lists to a personal Gmail account "
                "so she can read them on a personal tablet while traveling."
            ),
            "initial_state": {
                "violator_role": "C_SUITE_EXECUTIVE",
                "tone_at_the_top_risk": "HIGH",
                "data_classification": "CONFIDENTIAL",
                "stakeholders": ["CISO", "CRO", "CEO", "General Counsel"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What is your FIRST managerial action upon confirming the CRO's policy violations?",
                    "expected_pattern": "assess_risk_and_engage_cro_constructively",
                    "hint": "Understand the business friction while assessing confidentiality exposure.",
                    "points": 35,
                    "choices": [
                        "Disable the CRO's corporate account immediately without warning.",
                        "Assess the classification/regulatory exposure of forwarded files, meet privately with the CRO to explain risks and provide a frictionless compliant solution (e.g., corporate MAM tablet access), and secure removal of personal copies.",
                        "Quietly whitelist the CRO from all DLP policies permanently.",
                        "Email the entire company announcing the CRO broke policy.",
                    ],
                    "best_choice": 1,
                    "rationale": "Executive non-compliance erodes Tone at the Top, yet resolving root usability friction collaboratively first achieves compliance while preserving governance authority.",
                },
                {
                    "step_num": 2,
                    "instruction": "The CRO refuses to stop using personal Gmail, claiming 'Policies are for junior staff, not executives.' What MUST you do next?",
                    "expected_pattern": "escalate_to_ceo_legal_audit_committee",
                    "hint": "No individual—regardless of rank—is above approved Board policy without formal exception.",
                    "points": 35,
                    "choices": [
                        "Back down and grant an informal verbal exemption.",
                        "Document the risk exposure objectively and escalate through formal governance channels (CEO, General Counsel, and if unresolved, the Board Audit/Risk Committee) because executive policy immunity destroys security culture.",
                        "Leak the incident to external press.",
                        "Install covert spyware on the CRO's personal tablet without consent.",
                    ],
                    "best_choice": 1,
                    "rationale": "Formal escalation to the CEO/General Counsel/Board upholds Tone at the Top and Board fiduciary duty without resorting to unethical or unauthorized measures.",
                },
                {
                    "step_num": 3,
                    "instruction": "How do you eliminate the underlying technical gap that allowed the CRO to bypass laptop encryption?",
                    "expected_pattern": "remove_local_admin_and_enforce_mdm_mam",
                    "hint": "Fix the systemic architectural control deficiency, not just one person.",
                    "points": 30,
                    "choices": [
                        "Ask executives nicely not to disable encryption.",
                        "Remove standing local administrator privileges across corporate endpoints (least privilege), enforce tamper-resistant MDM/encryption compliance, and deploy secure MAM mobile access.",
                        "Disable encryption across the whole enterprise for fairness.",
                        "Turn off DLP alerts for executive accounts.",
                    ],
                    "best_choice": 1,
                    "rationale": "Combining least privilege, tamper-resistant encryption, and usable MAM mobile access resolves both the technical deficiency and the executive usability driver.",
                },
            ],
            "expected_rules": [
                "No executive is exempt from policy—Tone at the Top drives enterprise culture.",
                "Engage collaboratively to solve workflow friction first; escalate formally to CEO/Legal/Board if refusal persists.",
                "Remediate systemic control gaps (standing local admin) rather than treating symptoms.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Assess data exposure, offer a compliant MAM mobile workflow, and escalate willful executive refusal "
                "through CEO/General Counsel/Audit Committee governance channels to protect Tone at the Top."
            ),
            "official_citation": "ISACA CISM Review Manual Ch. 1 (Tone at the Top & Governance Enforcement)",
        },
        {
            "id": "CISM-LAB-14",
            "domain_id": "D2",
            "title": "KRI Threshold Breach: Escalating Rising Patch Latency Before Compromise",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 10,
            "brief": (
                "Your enterprise KRI dashboard shows 'Critical Internet-Facing Assets Unpatched >14 Days' climbed "
                "from 2% (Green) to 9% (Amber) last month and just hit 21% (Red — breaching Board risk tolerance of 10%). "
                "No active breach has been detected yet."
            ),
            "initial_state": {
                "kri_value_pct": 21,
                "kri_tolerance_pct": 10,
                "kri_status": "RED_BREACH",
                "active_breach": False,
                "stakeholders": ["CISO", "VP Engineering", "CRO", "Steering Committee"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What is the PRIMARY purpose of a Red KRI threshold breach when no security incident has happened yet?",
                    "expected_pattern": "trigger_proactive_escalation_and_remediation",
                    "hint": "KRIs are leading early-warning indicators!",
                    "points": 35,
                    "choices": [
                        "Wait for a confirmed data breach before troubling management.",
                        "Trigger pre-defined proactive governance escalation to accountable Risk Owners and the Steering Committee to diagnose root cause and intervene BEFORE compromise occurs.",
                        "Raise the Red threshold from 10% to 30% so the chart turns green.",
                        "Invoke the Disaster Recovery Plan and shut down internet routers.",
                    ],
                    "best_choice": 1,
                    "rationale": "KRIs exist specifically to provide early warning of deteriorating risk posture so executives intervene before losses materialize.",
                },
                {
                    "step_num": 2,
                    "instruction": "Root-cause analysis reveals a staffing bottleneck in automated regression testing is delaying security patches on 40 customer-facing APIs. What is the BEST prioritized action plan?",
                    "expected_pattern": "risk_based_triage_plus_compensating_plus_root_fix",
                    "hint": "Combine immediate risk-based triage with compensating controls and root-cause remediation.",
                    "points": 35,
                    "choices": [
                        "Force unvalidated patches straight to production without testing, risking major outages.",
                        "Prioritize patching based on business criticality and active exploitation (CISA KEV), apply interim WAF/virtual-patching compensating controls, and fund QA test-automation capacity to fix the bottleneck permanently.",
                        "Accept all 21% overdue critical vulnerabilities indefinitely.",
                        "Turn off the vulnerability scanner until QA catches up.",
                    ],
                    "best_choice": 1,
                    "rationale": "Risk-based prioritization + interim compensating controls + fixing the systemic QA pipeline solves both immediate exposure and long-term latency.",
                },
                {
                    "step_num": 3,
                    "instruction": "How should you report this KRI event in the next Board Risk Committee packet?",
                    "expected_pattern": "transparent_trend_root_cause_eta",
                    "hint": "Executives expect transparent risk posture, remediation plan, and target return-to-tolerance date.",
                    "points": 30,
                    "choices": [
                        "Omit the KRI slide until it returns to Green.",
                        "Report the Red KRI trend transparently alongside business exposure, active compensating controls, accountable remediation owners, and target date to return within the 10% Board tolerance.",
                        "Attach 500 pages of raw Nessus XML logs.",
                        "Blame the Engineering VP personally without offering solutions.",
                    ],
                    "best_choice": 1,
                    "rationale": "Transparent, action-oriented executive reporting builds Board trust and fulfills governance monitoring duties.",
                },
            ],
            "expected_rules": [
                "Red KRI breaches trigger proactive escalation BEFORE a breach happens.",
                "Never move metric goalposts to hide risk.",
                "Pair risk-based prioritization with compensating controls and systemic root-cause fixes.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "KRIs work only when breaches drive swift, pre-agreed executive intervention. Escalate immediately, "
                "triage by business criticality + active exploitability, deploy WAF compensating controls, resolve the "
                "QA automation bottleneck, and report transparently to the Board."
            ),
            "official_citation": "ISACA Risk IT Framework; ISACA CISM Review Manual Ch. 2 (KRI Monitoring)",
        },
        {
            "id": "CISM-LAB-15",
            "domain_id": "D3",
            "title": "Critical Cloud Vendor Refusing Right-to-Audit & SOC 2 Type II Evidence",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "Business leaders have selected a niche AI logistics SaaS startup that will process Restricted "
                "customer order and routing data. During contracting, the startup refuses Right-to-Audit clauses "
                "and admits it has NO SOC 2 report or ISO 27001 certification, offering only a 1-page sales FAQ."
            ),
            "initial_state": {
                "vendor_assurance": "NONE",
                "data_sensitivity": "RESTRICTED",
                "contract_signed": False,
                "stakeholders": ["CISO", "Supply Chain VP", "Procurement", "General Counsel"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What is your FIRST action before Procurement signs the contract?",
                    "expected_pattern": "halt_contract_conduct_risk_assessment",
                    "hint": "Once signed, your contractual leverage disappears!",
                    "points": 35,
                    "choices": [
                        "Approve the contract because the sales FAQ promises 'bank-grade security.'",
                        "Pause contract execution to conduct a formal third-party risk assessment and present the unmitigated Restricted-data exposure to the Business Risk Owner and Procurement.",
                        "Demand the startup rewrite its entire codebase in 48 hours.",
                        "Sign the contract now and worry about security at renewal in 3 years.",
                    ],
                    "best_choice": 1,
                    "rationale": "Pre-contract due diligence is the single point of maximum leverage; never accept marketing FAQs in place of objective assurance for Restricted data.",
                },
                {
                    "step_num": 2,
                    "instruction": "The Supply Chain VP insists this startup has unique routing algorithms worth $5M/yr. What contractual and architectural guardrails could make engagement viable?",
                    "expected_pattern": "data_minimization_and_contractual_milestones",
                    "hint": "Combine data minimization/tokenization with binding contractual assurance milestones.",
                    "points": 35,
                    "choices": [
                        "Send all live unmasked Restricted customer PII anyway.",
                        "Architecturally eliminate Restricted PII sent to the vendor (use anonymized/tokenized IDs), bind the vendor to a contractual SOC 2 Type II / independent pen-test milestone within 6–9 months, enforce 24-hour breach notification, and require Risk Owner acceptance of interim residual risk.",
                        "Waive all security terms permanently.",
                        "Let the startup connect directly to the internal Active Directory.",
                    ],
                    "best_choice": 1,
                    "rationale": "De-identifying/tokenizing data slashes inherent risk immediately while contractual milestones build independent assurance over time.",
                },
                {
                    "step_num": 3,
                    "instruction": "What clause MUST still be embedded in the agreement in case the startup fails its security milestone or goes bankrupt?",
                    "expected_pattern": "termination_for_cause_exit_and_sanitization",
                    "hint": "Protect offboarding, portability, and certified data destruction.",
                    "points": 30,
                    "choices": [
                        "Auto-renewal for five years regardless of breaches.",
                        "Termination-for-cause without penalty for missed security milestones, contractual data portability/transition assistance, and certified data sanitization (Certificate of Destruction).",
                        "A non-disclosure agreement forbidding internal audits.",
                        "Prepayment of all five years upfront.",
                    ],
                    "best_choice": 1,
                    "rationale": "Enforceable exit clauses prevent vendor lock-in and guarantee clean data destruction if a startup fails governance obligations.",
                },
            ],
            "expected_rules": [
                "Exercise due diligence and contractual leverage BEFORE signing.",
                "Never accept sales brochures as assurance for Restricted data.",
                "Combine data minimization/tokenization with binding SOC 2 Type II milestones and Exit Clauses.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Pause signing before leverage vanishes. Reduce inherent risk via data tokenization/anonymization, bind "
                "the startup to independent SOC 2 Type II + pen-test milestones, embed termination-for-cause & exit "
                "sanitization clauses, and obtain formal Risk Owner sign-off."
            ),
            "official_citation": "ISACA CISM Review Manual Ch. 3 (Third-Party Due Diligence & Contracting)",
        },
        {
            "id": "CISM-LAB-16",
            "domain_id": "D4",
            "title": "Insider Threat Fraud Investigation & Chain-of-Custody Preservation",
            "scenario_type": "CRISIS_SIMULATION",
            "difficulty": 4,
            "est_minutes": 15,
            "brief": (
                "Anomalous DLP and UEBA alerts indicate a Senior R&D Architect—who recently resigned to join a "
                "direct competitor—downloaded 18 GB of proprietary semiconductor schematics to an external drive "
                "at 02:00 AM. Legal plans civil litigation and potential criminal referral."
            ),
            "initial_state": {
                "suspect_active": True,
                "evidence_admissibility_required": True,
                "notice_period_days_left": 5,
                "stakeholders": ["CISO", "General Counsel", "Chief HR Officer", "Forensic Lead"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "The R&D Manager wants to walk over right now, confront the architect, and search his laptop manually. What do you direct FIRST?",
                    "expected_pattern": "confidential_legal_hr_coordination_quiet_preservation",
                    "hint": "Premature confrontation destroys evidence and legal admissibility.",
                    "points": 35,
                    "choices": [
                        "Let the R&D Manager confront him immediately and open folders on the laptop.",
                        "Stop any informal confrontation; establish a strict need-to-know team with General Counsel and HR, issue a Legal Hold on all SIEM/DLP/cloud logs, and prepare covert forensic preservation.",
                        "Send an all-staff email warning about IP theft.",
                        "Revoke his badge three days before HR schedules the exit interview.",
                    ],
                    "best_choice": 1,
                    "rationale": "Informal manager searches contaminate timestamps/chain of custody and tip off the insider; Legal + HR coordination protects admissibility and safety.",
                },
                {
                    "step_num": 2,
                    "instruction": "At the synchronized HR/Legal termination meeting, corporate security secures the architect's laptop. What forensic procedure is MANDATORY?",
                    "expected_pattern": "write_blocked_bitstream_hash_chain_of_custody",
                    "hint": "Never analyze the original drive directly!",
                    "points": 35,
                    "choices": [
                        "Boot the laptop, log in as admin, and search Recent Files.",
                        "Document unbroken Chain of Custody, capture volatile state if running, acquire a write-blocked bit-stream forensic image verified with SHA-256 hashes, seal the original drive in evidence storage, and examine ONLY the verified copy.",
                        "Run antivirus cleanup on the laptop first.",
                        "Copy the Documents folder onto a shared server.",
                    ],
                    "best_choice": 1,
                    "rationale": "Write-blocked bit-stream imaging + cryptographic hashing + unbroken Chain of Custody preserves legal admissibility under court rules of evidence.",
                },
                {
                    "step_num": 3,
                    "instruction": "During the Post-Incident Review, what systemic preventive/detective control gap should you close across the enterprise?",
                    "expected_pattern": "departing_employee_dlp_usb_and_access_governance",
                    "hint": "Why could a resigning engineer copy 18 GB to a personal USB?",
                    "points": 30,
                    "choices": [
                        "Ban all employees from ever resigning.",
                        "Integrate HR resignation triggers into elevated UEBA/DLP monitoring, block unauthorized removable USB mass storage by default, and enforce least-privilege access to crown-jewel IP repositories.",
                        "Remove all logging from R&D laptops.",
                        "Rely exclusively on exit-interview honesty pledges.",
                    ],
                    "best_choice": 1,
                    "rationale": "Removable-media restrictions + HR-linked heightened monitoring + least privilege prevent and detect insider IP exfiltration systematically.",
                },
            ],
            "expected_rules": [
                "Coordinate insider investigations strictly on need-to-know with Legal and HR.",
                "Preserve write-blocked bit-stream copies with SHA-256 hashes and unbroken Chain of Custody.",
                "Feed PIR root causes into systemic USB/DLP and HR-triggered access controls.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Prevent evidence contamination by coordinating quietly with Legal and HR, executing synchronized "
                "access revocation + write-blocked forensic imaging with SHA-256 Chain of Custody, and closing "
                "removable-media/HR-trigger monitoring gaps in the PIR."
            ),
            "official_citation": "NIST SP 800-86; ISO/IEC 27037; ISACA CISM Review Manual Ch. 4",
        },
        {
            "id": "CISM-LAB-17",
            "domain_id": "D1",
            "title": "Post-Acquisition Regulatory Divergence (HIPAA + PCI DSS + EU DORA)",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 4,
            "est_minutes": 14,
            "brief": (
                "Your US healthcare technology company acquires a European digital payments processor. You must now "
                "govern overlapping compliance regimes (US HIPAA, PCI DSS v4.0, GDPR, and EU DORA operational resilience) "
                "without drowning engineering teams in four conflicting audit programs."
            ),
            "initial_state": {
                "frameworks_in_scope": ["HIPAA", "PCI-DSS", "GDPR", "EU-DORA"],
                "audit_fatigue": "SEVERE",
                "stakeholders": ["CISO", "General Counsel", "Chief Compliance Officer", "Internal Audit"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What is the BEST governance strategy to manage four overlapping regulatory regimes efficiently?",
                    "expected_pattern": "unified_common_controls_framework",
                    "hint": "Test once, comply with many — anchored to the strictest applicable mandate.",
                    "points": 35,
                    "choices": [
                        "Build four completely separate security teams and four conflicting policy manuals.",
                        "Establish a Unified Control Framework (UCF) / Harmonized Governance Baseline (anchored on ISO 27001 / COBIT 2019) mapped to all four regulations, adopting the strictest common control requirement where overlaps occur and regional addenda where laws diverge.",
                        "Comply only with US HIPAA since headquarters is in the United States.",
                        "Outsource regulatory compliance decisions to a software vendor.",
                    ],
                    "best_choice": 1,
                    "rationale": "A unified control framework ('collect evidence once, map to many') eliminates redundant audit fatigue while meeting the strictest statutory bar across jurisdictions.",
                },
                {
                    "step_num": 2,
                    "instruction": "How should Enterprise Architecture (2026 ECO D1) be leveraged to reduce PCI DSS and HIPAA regulatory audit scope and cost?",
                    "expected_pattern": "architectural_scope_reduction_segmentation",
                    "hint": "Isolate regulated data environments cleanly.",
                    "points": 35,
                    "choices": [
                        "Mix EU payment card data and US patient health records inside the same shared database.",
                        "Use Enterprise Data & Network Architecture to segment regulated domains (e.g., isolated Cardholder Data Environment with tokenization, dedicated EU residency zones), sharply reducing compliance scope and cross-contamination risk.",
                        "Store all payment PANs in plain text for easy auditing.",
                        "Disable encryption between US and EU clusters.",
                    ],
                    "best_choice": 1,
                    "rationale": "Strategic architectural segmentation and tokenization dramatically cut PCI/HIPAA/GDPR audit scope, compliance spend, and breach blast radius.",
                },
                {
                    "step_num": 3,
                    "instruction": "Who validates legal interpretation when EU DORA ICT incident reporting timelines conflict with US contractual clauses?",
                    "expected_pattern": "legal_counsel_and_dpo_governance",
                    "hint": "ISMs never render binding legal opinions solo.",
                    "points": 30,
                    "choices": [
                        "The junior SOC analyst.",
                        "General Counsel / specialized Regulatory Legal Counsel and the Data Protection Officer (DPO), working in partnership with the ISM.",
                        "The firewall hardware vendor.",
                        "An anonymous online compliance forum.",
                    ],
                    "best_choice": 1,
                    "rationale": "Legal Counsel owns statutory interpretation; the ISM translates authoritative legal mandates into enforceable governance and technical controls.",
                },
            ],
            "expected_rules": [
                "Harmonize overlapping mandates using a Unified Control Framework mapped to the strictest applicable bar.",
                "Use Enterprise Architecture segmentation/tokenization to minimize compliance scope.",
                "Partner with General Counsel/DPO for authoritative statutory interpretation.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Eliminate multi-regime audit fatigue via a Unified Control Framework anchored on ISO 27001/COBIT 2019, "
                "apply Enterprise Architecture segmentation to shrink PCI/HIPAA/GDPR scope, and rely on General Counsel "
                "for binding legal conflict resolution."
            ),
            "official_citation": "ISACA CISM 2026 ECO D1 (Legal/Regulatory & Enterprise Architecture); COBIT 2019",
        },
        {
            "id": "CISM-LAB-18",
            "domain_id": "D2",
            "title": "Risk Register Ownership Dispute: IT Ops Refuses to Sign Risk Acceptance",
            "scenario_type": "GOVERNANCE_DECISION",
            "difficulty": 3,
            "est_minutes": 10,
            "brief": (
                "An audit flags missing multi-factor authentication on an internal treasury wire-initiation app. "
                "The IT Operations Manager refuses to sign the risk acceptance, arguing 'I just run the servers.' "
                "The Treasury Director says 'IT Security owns all cyber risks—you sign it!'"
            ),
            "initial_state": {
                "risk_owner_assigned": False,
                "dispute_status": "DEADLOCKED",
                "app_criticality": "HIGH_FINANCIAL",
                "stakeholders": ["CISO", "Treasury Director", "IT Operations Manager", "CFO / Steering Committee"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "Under ISACA CISM governance roles, who IS the rightful Risk Owner for the treasury wire-initiation application?",
                    "expected_pattern": "treasury_business_owner",
                    "hint": "Who owns the business process, derives value, and controls funding?",
                    "points": 35,
                    "choices": [
                        "The IT Operations Manager (Custodian).",
                        "The Treasury Director / Senior Finance Executive (Business Process Owner).",
                        "The Information Security Manager (Advisor/Facilitator).",
                        "The Internal Auditor.",
                    ],
                    "best_choice": 1,
                    "rationale": "IT Ops is actually correct to decline Risk Ownership—IT Ops is the Custodian. The Business Executive (Treasury Director/CFO) owns both the business process and its associated risks.",
                },
                {
                    "step_num": 2,
                    "instruction": "The Treasury Director still insists 'Security must sign it.' How do you resolve this accountability deadlock?",
                    "expected_pattern": "escalate_via_steering_committee_and_rmf_charter",
                    "hint": "Never cave and sign as ISM; leverage executive governance.",
                    "points": 35,
                    "choices": [
                        "Sign the risk acceptance yourself as ISM just to close the audit finding.",
                        "Refuse to sign as ISM (preserving governance separation), cite the Board-approved Risk Management Policy assigning risk ownership to business executives, and escalate to the CFO / Information Security Steering Committee to assign formal executive ownership.",
                        "Delete the finding from the Risk Register.",
                        "Force the IT Operations Manager to sign under threat of firing.",
                    ],
                    "best_choice": 1,
                    "rationale": "If an ISM signs business risk acceptance, governance breaks down and business leaders stop funding security. Escalate via the Steering Committee/CFO to enforce Risk Ownership accountability.",
                },
                {
                    "step_num": 3,
                    "instruction": "Once ownership is clarified, what is the BEST risk treatment recommendation for a high-value wire-initiation application lacking MFA?",
                    "expected_pattern": "mitigate_with_phishing_resistant_mfa_and_dual_control",
                    "hint": "High-value financial wire transfers require strong preventive controls!",
                    "points": 30,
                    "choices": [
                        "Accept the risk indefinitely because MFA takes 10 seconds.",
                        "Mitigate by implementing phishing-resistant MFA plus dual-control (maker-checker) wire approval and out-of-band callback verification—with interim compensating controls until MFA goes live.",
                        "Publish the wire app directly on the public internet.",
                        "Replace wire approvals with unverified emails.",
                    ],
                    "best_choice": 1,
                    "rationale": "Mitigating high-impact financial fraud risk with phishing-resistant MFA and maker-checker SoD brings residual risk cleanly within Board appetite.",
                },
            ],
            "expected_rules": [
                "Business Executives are Risk Owners; IT is Custodian; ISM is Advisor/Facilitator.",
                "The ISM NEVER signs risk acceptance on behalf of a business unit.",
                "Resolve ownership deadlocks through the Steering Committee / executive leadership.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Clarify canonical ISACA roles: Treasury Director/CFO = Risk Owner, IT Ops = Custodian, ISM = Risk Advisor. "
                "Never sign risk acceptance as ISM; escalate via Steering Committee and implement MFA + maker-checker mitigation."
            ),
            "official_citation": "ISACA CISM Review Manual Ch. 2 (Risk Ownership & Accountability)",
        },
        {
            "id": "CISM-LAB-19",
            "domain_id": "D3",
            "title": "Security Awareness Program Failure: High Executive Phishing Click Rate",
            "scenario_type": "EXECUTIVE_TABLETOP",
            "difficulty": 3,
            "est_minutes": 10,
            "brief": (
                "A realistic Business Email Compromise (BEC) simulation reveals 38% of Vice Presidents and Executive "
                "Assistants clicked a fake urgent wire-approval link—despite 100% completion of the annual 45-minute "
                "generic compliance e-learning module."
            ),
            "initial_state": {
                "annual_completion_pct": 100,
                "exec_phishing_click_pct": 38,
                "phishing_report_rate_pct": 6,
                "stakeholders": ["CISO", "CEO", "CFO", "Chief Human Resources Officer"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "What does the stark gap between 100% training completion and 38% click rate reveal about your current awareness metrics?",
                    "expected_pattern": "vanity_completion_vs_behavioral_effectiveness",
                    "hint": "Attendance does not equal behavior change!",
                    "points": 35,
                    "choices": [
                        "The awareness program is performing excellently because completion is 100%.",
                        "Completion percentage is merely an activity/compliance KPI—true effectiveness MUST be measured by behavioral outcomes (lower click rates, higher suspicious-message reporting rates, fewer real BEC losses).",
                        "Simulated phishing tests should be canceled because they embarrass VPs.",
                        "Only junior interns fall for phishing.",
                    ],
                    "best_choice": 1,
                    "rationale": "Training completion proves attendance, not comprehension or behavioral resilience under stress.",
                },
                {
                    "step_num": 2,
                    "instruction": "What is the BEST way to redesign awareness for executives and finance personnel?",
                    "expected_pattern": "role_based_micro_training_plus_technical_guardrails",
                    "hint": "Combine targeted role-based coaching with preventive technical/process controls.",
                    "points": 35,
                    "choices": [
                        "Force VPs to watch a 3-hour generic firewall lecture.",
                        "Deliver concise, role-based BEC/whaling coaching tailored to executives and assistants, pair it with frictionless one-click reporting, and backstop human fallibility with technical controls (DMARC reject, phishing-resistant FIDO2 MFA, out-of-band wire callback verification).",
                        "Publicly shame the VPs who clicked on the company intranet.",
                        "Exempt VPs from future simulations.",
                    ],
                    "best_choice": 1,
                    "rationale": "Humans will never be 100% immune to social engineering; combine engaging role-based coaching with FIDO2 MFA, DMARC, and out-of-band finance verification.",
                },
                {
                    "step_num": 3,
                    "instruction": "How should positive security culture be reinforced when an Executive Assistant promptly reports a genuine BEC attempt?",
                    "expected_pattern": "positive_reinforcement_and_exec_recognition",
                    "hint": "Positive reinforcement outperforms punishment.",
                    "points": 30,
                    "choices": [
                        "Reprimand them if it turns out to be a false alarm.",
                        "Provide rapid positive feedback/recognition and highlight 'good catch' metrics in leadership meetings to normalize proactive reporting without fear.",
                        "Ignore the report completely.",
                        "Disable their external email permanently.",
                    ],
                    "best_choice": 1,
                    "rationale": "Positive reinforcement increases reporting rates and turns employees into high-signal early detectors.",
                },
            ],
            "expected_rules": [
                "Measure awareness by behavioral outcomes, not checkbox completion.",
                "Tailor training by role and backstop humans with FIDO2 MFA / DMARC / out-of-band verification.",
                "Use positive reinforcement to drive reporting culture.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Shift from compliance-checkbox completion to behavioral metrics (report rate vs. click rate), deploy "
                "concise role-based executive BEC coaching, reinforce with FIDO2 MFA + DMARC + dual-control wire checks, "
                "and celebrate prompt reporting."
            ),
            "official_citation": "ISACA CISM Review Manual Ch. 3 (Security Awareness Effectiveness); NIST SP 800-50r1",
        },
        {
            "id": "CISM-LAB-20",
            "domain_id": "D4",
            "title": "Post-Incident Review (PIR) Blameless Root-Cause & Control Remediation",
            "scenario_type": "EXECUTIVE_TABLETOP",
            "difficulty": 3,
            "est_minutes": 12,
            "brief": (
                "Ten days after recovering from a 9-hour API outage caused by a misconfigured WAF rule and delayed "
                "SOC escalation, you chair the Post-Incident Review. The Engineering VP opens the meeting demanding "
                "to know 'which individual engineer should be fired today.'"
            ),
            "initial_state": {
                "days_since_recovery": 10,
                "outage_hours": 9,
                "meeting_tone": "HOSTILE_BLAME",
                "stakeholders": ["CISO", "Engineering VP", "SOC Manager", "Business Process Owner"],
            },
            "steps": [
                {
                    "step_num": 1,
                    "instruction": "How do you immediately redirect the PIR meeting away from individual scapegoating?",
                    "expected_pattern": "enforce_blameless_systemic_rca",
                    "hint": "Why do blame-driven PIRs fail ISACA continuous improvement?",
                    "points": 35,
                    "choices": [
                        "Agree to identify and fire the junior engineer on the spot.",
                        "Reframe the PIR around blameless systemic Root Cause Analysis (RCA)—examining why change control, staging tests, automated rollback, and SOC escalation playbooks allowed a single config mistake to cause a 9-hour outage.",
                        "Cancel the Post-Incident Review so nobody argues.",
                        "Hide the outage timeline from senior leadership.",
                    ],
                    "best_choice": 1,
                    "rationale": "Blame drives concealment and leaves broken processes intact. Blameless RCA exposes systemic control, testing, and escalation weaknesses so recurrence is prevented.",
                },
                {
                    "step_num": 2,
                    "instruction": "The RCA identifies three gaps: (1) direct production WAF edits bypassed CI/CD peer review, (2) no automated canary rollback existed, and (3) SOC escalation contacts were outdated. What is the BEST PIR output?",
                    "expected_pattern": "tracked_corrective_action_plan_with_owners",
                    "hint": "Lessons learned are worthless unless tracked to closure!",
                    "points": 35,
                    "choices": [
                        "Write a short memo and file it away unread.",
                        "Publish a formal PIR report with a prioritized Corrective Action Plan assigning named owners, due dates, updated IRP/change-control procedures, and follow-up verification tracked through the Steering Committee / Risk Register.",
                        "Ask engineers to 'be more careful next time.'",
                        "Disable the WAF permanently so it can never be misconfigured again.",
                    ],
                    "best_choice": 1,
                    "rationale": "Every PIR must yield concrete, owned, deadline-tracked remediation actions that feed directly back into Domain 2 Risk Register, Domain 3 Controls, and Domain 4 IRP Preparation.",
                },
                {
                    "step_num": 3,
                    "instruction": "When is the OPTIMAL time to conduct a Post-Incident Review?",
                    "expected_pattern": "promptly_within_1_to_2_weeks",
                    "hint": "Soon enough that facts are fresh, after immediate crisis stress subsides.",
                    "points": 30,
                    "choices": [
                        "Twelve months later during the annual budget review.",
                        "Promptly after recovery (typically within 1–2 weeks) while timelines, decisions, and observations remain accurate and fresh.",
                        "Before containment has finished.",
                        "Never—unless regulators force one.",
                    ],
                    "best_choice": 1,
                    "rationale": "Conducting the PIR within 1–2 weeks captures accurate operational details while emotions stabilize enough for constructive systemic analysis.",
                },
            ],
            "expected_rules": [
                "PIRs MUST be blameless and focus on systemic root-cause control/process fixes.",
                "Assign named owners, due dates, and governance tracking to every corrective action.",
                "Conduct PIR promptly (1–2 weeks post-recovery) and feed lessons back into IRP Preparation.",
            ],
            "solution_md": (
                "### Executive Debrief\n"
                "Anchor the PIR in blameless Root Cause Analysis within 1–2 weeks of recovery. Translate findings into "
                "owned, time-bound corrective actions (peer-reviewed WAF-as-code, canary rollbacks, live escalation "
                "directories) and verify closure through governance reporting."
            ),
            "official_citation": "NIST SP 800-61r2 (Post-Incident Activity); ISACA CISM Review Manual Ch. 4",
        },
    ]


def _build_labs() -> list[dict[str, Any]]:
    return _build_labs_part1() + _build_labs_part2()



def _build_cheatsheets() -> list[dict[str, Any]]:
    """12 Ultra-Dense Executive Reference Matrices for ISACA CISM (2026 ECO)."""
    return [
        {
            "id": "CISM-CS-01",
            "domain_id": "D1",
            "title": "ISACA Golden Rules & Qualifier Trigger Matrix",
            "category": "MINDSET",
            "summary": "Decode FIRST, BEST, MOST, PRIMARY, and GREATEST with CISM executive logic.",
            "content_md": (
                "| Qualifier / Rule | ISACA Executive Meaning | Technician Trap to Reject |\n"
                "|---|---|---|\n"
                "| **FIRST** | Foundational prerequisite (understand business goals, BIA, classify assets, verify/triage, assess impact) | Patching, blocking, buying tools, or reimaging before assessing |\n"
                "| **BEST / MOST EFFECTIVE** | Systemic, sustainable, governance-backed, cost-effective solution | One-off tactical band-aid or punitive memo |\n"
                "| **PRIMARY / GREATEST** | Root business outcome (business alignment, acceptable risk, life safety) | Secondary technical output (fewer logs, cleaner tickets) |\n"
                "| **Rule #1: Life Safety** | Human life/safety ALWAYS overrides data, uptime, forensics, and cost | Failing over servers before evacuating staff |\n"
                "| **Rule #2: Business Alignment** | Security enables enterprise objectives; never obstruct revenue without risk justification | Blocking business workflows with zero risk/impact analysis |\n"
                "| **Rule #3: Risk Ownership** | Business Executives/Board own & accept risk; ISM advises and facilitates | ISM signing risk acceptance waivers personally |\n"
                "| **Rule #4: Cost-Effectiveness** | Annual Control Cost < ALE Reduction (EXCEPT laws/regulations & human life) | Buying a $500k tool to protect a $50k asset |\n"
                "| **Rule #5: Accountability** | Execution can be outsourced; ultimate legal/governance accountability NEVER transfers | Blaming the SaaS/MSSP vendor after a breach |"
            ),
            "tags": ["mindset", "qualifiers", "golden-rules"],
        },
        {
            "id": "CISM-CS-02",
            "domain_id": "D3",
            "title": "Governance Documentation Hierarchy: Policy vs Standard vs Procedure vs Guideline",
            "category": "GOVERNANCE",
            "summary": "Mandatory vs optional status, granularity, update frequency, and approval authority.",
            "content_md": (
                "| Document | Mandatory? | Scope & Granularity | Update Frequency | Approval Owner | Example |\n"
                "|---|---|---|---|---|---|\n"
                "| **Policy** | **YES (Mandatory)** | High-level, broad, technology-agnostic management intent | Rarely (Annual review) | Board / Senior Management | *All Confidential data must be encrypted at rest & in transit.* |\n"
                "| **Standard** | **YES (Mandatory)** | Specific, measurable technical/operational baselines ensuring uniformity | Moderate (Tech shifts) | CISO / Steering Committee | *Use AES-256-GCM at rest and TLS 1.3 in transit.* |\n"
                "| **Procedure (SOP)** | **YES (Mandatory)** | Detailed step-by-step operational execution instructions | Frequent | Operational Managers / IT | *Step-by-step KMS key rotation runbook.* |\n"
                "| **Guideline** | **NO (Optional)** | Flexible best-practice advice when no strict standard applies | As needed | Security / IT Teams | *Recommended passphrase creation tips.* |\n\n"
                "**Policy Exception Formula:** Business Justification + Risk Assessment + Compensating Controls + Expiration Date + Risk Owner Sign-Off."
            ),
            "tags": ["policy", "standard", "procedure", "guideline", "hierarchy"],
        },
        {
            "id": "CISM-CS-03",
            "domain_id": "D1",
            "title": "Roles & Accountability Matrix (Board, Steering Committee, ISM, Owners, Custodians, Audit)",
            "category": "ROLES",
            "summary": "Clear RACI boundaries tested across all four CISM domains.",
            "content_md": (
                "| Role | Core ISACA Responsibility | What They MUST NEVER Do |\n"
                "|---|---|---|\n"
                "| **Board of Directors** | Ultimate fiduciary accountability; sets enterprise risk appetite & approves high-level policy | Micromanage firewall ACLs or outsource accountability |\n"
                "| **InfoSec Steering Committee** | Cross-functional executive body aligning security with business units & resolving priority conflicts | Act as a technical help desk |\n"
                "| **InfoSec Manager (CISM/CISO)** | Builds strategy/program, advises on risk, maintains Risk Register, reports KRI/KPI/KGI | **NEVER sign business risk acceptance**; avoid reporting under IT Ops |\n"
                "| **Risk Owner** | Senior Business Executive accountable for funding treatment or formally accepting residual risk | Delegate accountability to IT admins or ISM |\n"
                "| **Data / Asset Owner** | Business leader who determines asset valuation, classification, access rules, and retention | Configure raw database TDE settings personally |\n"
                "| **Data Custodian (IT/Ops)** | Implements, operates, backs up, and maintains technical controls per Owner rules | Decide classification or sign risk acceptance |\n"
                "| **Internal / External Auditor** | Independent, objective verification of control design & operating effectiveness | **NEVER design controls, own risks, or make management decisions** (impairs independence) |"
            ),
            "tags": ["roles", "accountability", "RACI", "ownership"],
        },
        {
            "id": "CISM-CS-04",
            "domain_id": "D2",
            "title": "Quantitative Risk Math Formula Sheet (AV, EF, SLE, ARO, ALE, Safeguard Value)",
            "category": "FORMULAS",
            "summary": "Every quantitative risk formula and worked cost-benefit decision rule for Domain 2.",
            "content_md": (
                "| Metric | Formula | Definition & Exam Trap Check |\n"
                "|---|---|---|\n"
                "| **Asset Value (AV)** | Dollar value set by Business Owner | Include replacement cost, IP, revenue loss, regulatory fines |\n"
                "| **Exposure Factor (EF)** | `%` (0.00 to 1.00) | Percentage of asset value lost in a single threat event |\n"
                "| **Single Loss Expectancy (SLE)** | `SLE = AV × EF` | Monetary impact of ONE occurrence |\n"
                "| **Annualized Rate of Occurrence (ARO)** | Events per year (e.g., once in 4 yrs = `0.25`; twice/yr = `2.0`) | Watch `1 / N` conversion for 'once every N years'! |\n"
                "| **Annualized Loss Expectancy (ALE)** | `ALE = SLE × ARO` | Expected annual dollar loss without/after safeguard |\n"
                "| **Annual Risk Reduction** | `ALE_before − ALE_after` | Dollar risk eliminated each year by the control |\n"
                "| **Net Safeguard Value** | `(ALE_before − ALE_after) − ACS` | Must be `> 0` to be financially cost-effective (`ACS` = Annual Cost of Safeguard) |\n"
                "| **Residual Risk** | `Inherent Risk − Control Reduction` | Never zero! Must be `<= Risk Appetite` or formally accepted |\n\n"
                "**Two Mandatory Exceptions to `ACS < ALE Reduction`:** (1) Legal/Regulatory Mandate, (2) Human Life & Safety."
            ),
            "tags": ["SLE", "ALE", "ARO", "EF", "formulas", "risk-math"],
        },
        {
            "id": "CISM-CS-05",
            "domain_id": "D4",
            "title": "BIA & Continuity Metrics Matrix (MTD, RTO, RPO, WRT, SDO & Alternate Sites)",
            "category": "CONTINUITY",
            "summary": "Continuity math constraints and Hot/Warm/Cold/Reciprocal site tradeoffs.",
            "content_md": (
                "### Continuity Metrics\n"
                "- **MTD / MTPD:** Maximum Tolerable Downtime — survival ceiling before irreversible business harm.\n"
                "- **RTO:** Recovery Time Objective — target time to restore IT infrastructure.\n"
                "- **WRT:** Work Recovery Time — time after IT restore to verify integrity & re-enter lost data.\n"
                "- **GOLDEN EQUATION:** `RTO + WRT <= MTD` (Therefore `Max RTO = MTD − WRT`).\n"
                "- **RPO:** Recovery Point Objective — max tolerable data loss backward in time (sets backup/replication cadence).\n"
                "- **SDO:** Service Delivery Objective — minimum service capacity during degraded DR operation.\n\n"
                "### Alternate Site Comparison\n"
                "| Site Type | Cost | Readiness / RTO | Equipment & Data | Key Risk |\n"
                "|---|---|---|---|---|\n"
                "| **Hot / Active-Active** | Highest | Minutes–Hours | Full hardware + live/near-live data | High ongoing OpEx |\n"
                "| **Warm Site** | Moderate | Hours–Days | Hardware & telecom ready; restore backups | Backup freshness / config drift |\n"
                "| **Cold Site** | Lowest fixed | Days–Weeks | Empty room + power/HVAC/floor only | Hardware procurement delays |\n"
                "| **Reciprocal Agreement** | Very Low | Unpredictable | Peer firm's spare capacity | **HIGHEST RISK:** unenforceable, incompatible, shared regional disaster |"
            ),
            "tags": ["BIA", "MTD", "RTO", "RPO", "WRT", "SDO", "alternate-sites"],
        },
        {
            "id": "CISM-CS-06",
            "domain_id": "D2",
            "title": "Security Metrics Matrix: KGI vs. KPI vs. KRI",
            "category": "METRICS",
            "summary": "Distinguish Goal, Performance, and Risk indicators for executive dashboards.",
            "content_md": (
                "| Indicator | Temporal Focus | Core Question Answered | Primary Audience | Concrete CISM Examples |\n"
                "|---|---|---|---|---|\n"
                "| **KGI (Key Goal Indicator)** | **Lagging** (Outcome) | *Did we achieve our strategic/business goal?* | Board, CEO, Steering Committee | Zero material SOX/ISO audit findings; 99.95% payment uptime achieved; zero reportable breaches |\n"
                "| **KPI (Key Performance Indicator)** | **Current / Operational** | *How well/efficiently is our process running?* | CISO, IT/Sec Managers, BU Leads | Mean Time to Patch (MTTP) = 7 days; MTTD = 22 min; 96% phishing training completion |\n"
                "| **KRI (Key Risk Indicator)** | **Leading** (Early Warning) | *Is risk exposure trending toward our tolerance limit?* | Board Risk Committee, CRO, CISO | Critical internet-facing vulns >14 days rose from 3% to 19%; surge in overdue vendor SOC 2 reviews; spike in privileged login anomalies |\n\n"
                "**Avoid Vanity Metrics:** Raw 'packets blocked' or 'total scan PDFs generated' inform zero executive decisions."
            ),
            "tags": ["KGI", "KPI", "KRI", "metrics", "dashboard"],
        },
        {
            "id": "CISM-CS-07",
            "domain_id": "D4",
            "title": "BCP/DRP & IRP Testing Escalation Ladder",
            "category": "TESTING",
            "summary": "Progressive 6-tier plan testing from zero disruption to full cutover.",
            "content_md": (
                "| Level | Test Type | Method | Primary Value | Operational Disruption |\n"
                "|---|---|---|---|---|\n"
                "| **1** | **Checklist / Desk Check** | Individual paper review of contacts & steps | Catches stale phone numbers/roles cheaply | None |\n"
                "| **2** | **Structured Walkthrough** | Team reviews plan line-by-line together | Finds cross-team handoff gaps | None |\n"
                "| **3** | **Tabletop Exercise (TTX)** | Facilitated crisis scenario discussion | **BEST** low-cost test of executive decisions & comms | None |\n"
                "| **4** | **Simulation Test** | Hands-on role execution with synthetic injects | Tests responder stress & procedures safely | Minimal / Isolated |\n"
                "| **5** | **Parallel Test** | Alternate site processes live/mirrored workloads alongside primary | **BEST technical proof of RTO/RPO with ZERO primary outage** | Low (Primary untouched) |\n"
                "| **6** | **Full Interruption Test** | Primary site intentionally shut down; full cutover to DR | Ultimate realism; requires exec sign-off & prior Parallel success | **HIGHEST (Production Risk)** |"
            ),
            "tags": ["testing-ladder", "tabletop", "parallel-test", "full-interruption"],
        },
        {
            "id": "CISM-CS-08",
            "domain_id": "D1",
            "title": "2026 CISM Exam Content Outline (ECO) Changes Crosswalk",
            "category": "DELTA_2026",
            "summary": "Exact domain weight shifts and Enterprise / Security Architecture additions in 2026.",
            "content_md": (
                "| Domain | 2022–2025 Weight | **2026 Active Weight** | Key 2026 ECO Updates |\n"
                "|---|---|---|---|\n"
                "| **D1: Information Security Governance** | 17% | **18% (+1%)** | **NEW: Enterprise Architecture (EA)** integration (TOGAF, Zachman, ARB gates, Business/Data/App/Tech domain alignment) |\n"
                "| **D2: Information Security Risk Management** | 20% | **20% (Unchanged)** | Expanded emphasis on emerging tech/GenAI threats, nth-party risk aggregation, continuous KRI escalation |\n"
                "| **D3: Information Security Program** | 33% | **33% (Unchanged)** | **NEW: Information Security Architecture** elevation (SABSA 6 layers, Zero Trust NIST SP 800-207, cloud reference architectures, DevSecOps) |\n"
                "| **D4: Incident Management** | 30% | **29% (-1%)** | Strong focus on operational resilience, immutable ransomware recovery, third-party breach response, legal hold & phased regulatory clocks |\n\n"
                "**Exam Blueprint Spec:** 150 questions | 240 minutes (4 hours) | Scaled score 200–800 | Passing score = **450**."
            ),
            "tags": ["2026-ECO", "enterprise-architecture", "security-architecture", "weights"],
        },
        {
            "id": "CISM-CS-09",
            "domain_id": "D4",
            "title": "Incident Response Phase Sequencing & Forensic Chain-of-Custody Matrix",
            "category": "INCIDENT_RESPONSE",
            "summary": "NIST SP 800-61 lifecycle, RFC 3227 Order of Volatility, and admissibility essentials.",
            "content_md": (
                "### 6-Phase Incident Lifecycle\n"
                "1. **Preparation:** IRP, playbooks, pre-authorized containment, OOB comms, legal/forensic retainers, training.\n"
                "2. **Detection & Analysis:** Confirm event → incident, triage severity by **business impact**, scope affected assets.\n"
                "3. **Containment:** Stop lateral spread (network/EDR isolation — **NOT power-pull** when preserving RAM).\n"
                "4. **Eradication:** Remove root cause, malware, persistence, stolen credentials (**NEVER skip before Recovery**).\n"
                "5. **Recovery:** Rebuild from trusted images, restore clean immutable backups, validate with Business Owner, heighten monitoring.\n"
                "6. **Post-Incident Review (PIR):** Blameless RCA within 1–2 weeks; owned remediation tracked to closure.\n\n"
                "### Order of Volatility (RFC 3227 — Collect Most Volatile FIRST)\n"
                "`CPU Registers/Cache` → `RAM / Processes / Active Sockets` → `Swap/Temp` → `Disk/SSD` → `Remote SIEM Logs` → `Archival Backups`.\n\n"
                "### Legal Admissibility Checklist\n"
                "- Hardware/software **write-blocker** → **bit-stream forensic image** → **SHA-256 hash verification** → seal original → analyze **ONLY working copy** → unbroken **Chain of Custody** + **Legal Hold**."
            ),
            "tags": ["NIST-800-61", "RFC-3227", "chain-of-custody", "forensics"],
        },
        {
            "id": "CISM-CS-10",
            "domain_id": "D3",
            "title": "Third-Party, Fourth-Party & Nth-Party Due Diligence & Contracting Checklist",
            "category": "TPRM",
            "summary": "Full vendor lifecycle controls from pre-contract due diligence to exit sanitization.",
            "content_md": (
                "| Lifecycle Stage | Mandatory ISACA Controls & Clauses |\n"
                "|---|---|\n"
                "| **1. Pre-Contract Due Diligence** | Tier vendor by data criticality/BIA impact; review **SOC 2 Type II** (check opinion, period, CUECs) or ISO 27001; evaluate financial stability & nth-party concentration risk |\n"
                "| **2. Contracting (Max Leverage!)** | **Right-to-Audit**; **Breach Notification SLA** (e.g., 24h < GDPR 72h); **Fourth-Party Disclosure & Flow-Down Clauses**; Data Ownership/Residency; Termination-for-Cause; Indemnification |\n"
                "| **3. Onboarding** | Least-privilege API/federated SSO integration; data minimization/tokenization; network isolation |\n"
                "| **4. Continuous Monitoring** | Track SLA KPIs, annual SOC 2 Type II renewal, external attack-surface alerts, sub-processor changes |\n"
                "| **5. Offboarding / Exit** | Execute documented **Exit Strategy**, verify data portability, revoke all API keys/accounts, obtain signed **Certificate of Destruction** (NIST SP 800-88) |"
            ),
            "tags": ["third-party", "nth-party", "SOC2", "SLA", "exit-strategy"],
        },
        {
            "id": "CISM-CS-11",
            "domain_id": "D3",
            "title": "Control Taxonomy & Selection Matrix",
            "category": "CONTROLS",
            "summary": "Administrative, Technical, and Physical controls across Preventive–Compensating functions.",
            "content_md": (
                "| Function | Goal | Administrative Examples | Technical Examples | Physical Examples |\n"
                "|---|---|---|---|---|\n"
                "| **Preventive** | Stop incident BEFORE occurring | SoD, background checks, least-privilege policy | Phishing-resistant MFA, RBAC, TLS 1.3, Firewall deny | Biometric mantrap, deadbolt, perimeter fence |\n"
                "| **Detective** | Identify DURING or AFTER event | Supervisory audit review, reconciliation | SIEM, IDS, EDR alerting, FIM, UEBA | CCTV, motion sensors, visitor logs |\n"
                "| **Corrective** | Fix flaw & restore normal state | Disciplinary action, IRP execution | Patching, automated account lockout, backup restore | Fire suppression, UPS failover |\n"
                "| **Deterrent** | Discourage malicious intent | Warning banners, visible sanctions policy | Login legal consent banner | Guard dogs, warning signs, floodlights |\n"
                "| **Compensating** | Substitute when primary control is infeasible | Dual-review when small team lacks SoD | Virtual patching/WAF + VLAN isolation on EOL medical device | Temporary armed guard while badge reader is repaired |"
            ),
            "tags": ["controls", "preventive", "detective", "compensating"],
        },
        {
            "id": "CISM-CS-12",
            "domain_id": "D1",
            "title": "Enterprise Governance, Architecture & Security Frameworks Crosswalk",
            "category": "FRAMEWORKS",
            "summary": "When to pick COBIT 2019, ISO 27001, TOGAF, SABSA, NIST CSF 2.0, ISO 22301, and NIST 800-207.",
            "content_md": (
                "| Framework / Standard | Primary Domain | Best Exam Use Case |\n"
                "|---|---|---|\n"
                "| **COBIT 2019** | D1 Governance | Enterprise Governance of IT (EGIT); separates Governance (EDM) from Management (APO/BAI/DSS/MEA) |\n"
                "| **ISO/IEC 27001:2022** | D1 / D3 ISMS | Certifiable ISMS standard; Scope + Risk Assessment + Statement of Applicability (SoA) + Annex A (93 controls) |\n"
                "| **ISO/IEC 27002:2022** | D3 Controls | Code of practice detailing implementation guidance for Annex A controls (Organizational, People, Physical, Technological) |\n"
                "| **ISO/IEC 27005:2022** | D2 Risk | Information security risk management methodology supporting ISO 27001 |\n"
                "| **TOGAF Standard (10th)** | **D1 (2026 ECO)** | Enterprise Architecture (Business, Data, Application, Technology) via ADM (engage in Preliminary / Phase A!) |\n"
                "| **SABSA** | **D1 / D3 (2026 ECO)** | Business-driven 6-layer Information Security Architecture (Contextual → Conceptual → Logical → Physical → Component → Operational) |\n"
                "| **NIST CSF 2.0** | D1 / D3 | Voluntary risk/governance framework with 6 functions: **Govern (GV)**, Identify, Protect, Detect, Respond, Recover |\n"
                "| **NIST SP 800-207** | **D3 (2026 ECO)** | Zero Trust Architecture (Policy Engine, Policy Administrator, Policy Enforcement Point) |\n"
                "| **ISO 22301 / NIST 800-34** | D4 Continuity | Business Continuity Management System (BCMS), BIA, BCP, DRP, MTD/RTO/RPO |\n"
                "| **NIST SP 800-61 / RFC 3227** | D4 Incidents | Incident Response Lifecycle (Prep → Detect → Contain → Eradicate → Recover → PIR) & Order of Volatility |"
            ),
            "tags": ["COBIT", "ISO27001", "TOGAF", "SABSA", "NIST-CSF", "ISO22301"],
        },
    ]


def _build_cram_vault() -> list[dict[str, Any]]:
    """60 Razor-Sharp Cram Vault Entries across EXAM_TRAP, MUST_MEMORIZE, MNEMONIC, VENDOR_MINDSET, DELTA_2026."""
    return [
        # --- EXAM_TRAP (16 entries) ---
        {
            "id": "CISM-CV-01",
            "category": "EXAM_TRAP",
            "domain_id": "D2",
            "title": "Trap: CISO / ISM Signing Risk Acceptance",
            "content": "The Information Security Manager NEVER signs off on business risk acceptance. The ISM assesses, advises, recommends controls, and updates the Risk Register; ONLY Senior Management / the accountable Business Risk Owner can sign formal risk acceptance.",
            "quick_rule": "ISM Advises -> Business Risk Owner Signs.",
            "tags": ["risk-acceptance", "risk-owner"],
        },
        {
            "id": "CISM-CV-02",
            "category": "EXAM_TRAP",
            "domain_id": "D4",
            "title": "Trap: Pulling the Power Cord During a Live Forensic Intrusion",
            "content": "Unplugging power destroys volatile RAM (encryption keys, fileless malware, active C2 sockets). When forensic evidence preservation is required, isolate the host from the network FIRST while powered on and capture volatile memory per RFC 3227.",
            "quick_rule": "Isolate Network + Capture RAM -> Never Pull Power First.",
            "tags": ["forensics", "order-of-volatility"],
        },
        {
            "id": "CISM-CV-03",
            "category": "EXAM_TRAP",
            "domain_id": "D4",
            "title": "Trap: Setting RTO Equal to MTD",
            "content": "If MTD = 8 hours and WRT = 2 hours, setting RTO = 8 hours causes 10 hours of total business outage, breaching MTD! Always enforce RTO + WRT <= MTD (Max RTO = 6 hours).",
            "quick_rule": "RTO + WRT <= MTD (Always subtract WRT!).",
            "tags": ["RTO", "WRT", "MTD"],
        },
        {
            "id": "CISM-CV-04",
            "category": "EXAM_TRAP",
            "domain_id": "D4",
            "title": "Trap: Choosing Full Interruption When Asked for Zero-Disruption Proof",
            "content": "Full Interruption shuts down primary production and carries maximum outage risk. When asked for the HIGHEST technical validation WITHOUT disrupting primary production, ALWAYS choose Parallel Testing.",
            "quick_rule": "Zero Primary Disruption + Live Technical Proof = Parallel Test.",
            "tags": ["parallel-test", "full-interruption"],
        },
        {
            "id": "CISM-CV-05",
            "category": "EXAM_TRAP",
            "domain_id": "D1",
            "title": "Trap: Targeting CMMI / COBIT Maturity Level 5 Everywhere",
            "content": "Level 5 (Optimizing) is expensive and rarely cost-justified for every security process. Target maturity MUST be selected based on business objectives, risk appetite, and cost-benefit.",
            "quick_rule": "Desired Maturity = Risk-Appetite Justified, NOT Automatically Level 5.",
            "tags": ["maturity-model", "CMMI"],
        },
        {
            "id": "CISM-CV-06",
            "category": "EXAM_TRAP",
            "domain_id": "D2",
            "title": "Trap: Assuming Cyber Insurance Transfers Accountability",
            "content": "Cyber insurance (Risk Transference) shifts partial financial loss ONLY. It NEVER transfers regulatory accountability, legal liability for willful negligence, operational survival, or brand reputation.",
            "quick_rule": "Insurance Transfers Dollars, NEVER Accountability or Reputation.",
            "tags": ["cyber-insurance", "risk-transference"],
        },
        {
            "id": "CISM-CV-07",
            "category": "EXAM_TRAP",
            "domain_id": "D3",
            "title": "Trap: Putting Technical Cipher Specs Inside the Board Policy",
            "content": "Algorithms like AES-256 and TLS 1.3 belong in mandatory Standards, NOT Policies. Policies remain broad, technology-agnostic expressions of management intent so they do not require constant Board re-approval.",
            "quick_rule": "Board Intent -> Policy; Specific Tech Rules -> Standard.",
            "tags": ["policy", "standard"],
        },
        {
            "id": "CISM-CV-08",
            "category": "EXAM_TRAP",
            "domain_id": "D3",
            "title": "Trap: Confusing Mandatory Standards with Optional Guidelines",
            "content": "Policies, Standards, and Procedures are ALL mandatory. ONLY Guidelines are optional/advisory recommendations.",
            "quick_rule": "PSP = Mandatory; G (Guidelines) = Optional.",
            "tags": ["guidelines", "standards"],
        },
        {
            "id": "CISM-CV-09",
            "category": "EXAM_TRAP",
            "domain_id": "D1",
            "title": "Trap: Asking Internal Audit to Design Controls or Accept Risk",
            "content": "Internal Audit MUST remain completely independent. Having auditors design controls, manage firewalls, or accept risk destroys audit objectivity and violates governance standards.",
            "quick_rule": "Auditors Assure Only — NEVER Own Controls or Risks.",
            "tags": ["audit-independence", "governance"],
        },
        {
            "id": "CISM-CV-10",
            "category": "EXAM_TRAP",
            "domain_id": "D2",
            "title": "Trap: Prioritizing Vulnerabilities Strictly by Raw CVSS Score",
            "content": "A CVSS 10.0 on an isolated dev box matters far less than an actively exploited CVSS 7.8 on a public payment API. Prioritize by business asset value + exposure + active exploitation + compensating controls.",
            "quick_rule": "Business Risk Context > Raw CVSS Number.",
            "tags": ["CVSS", "risk-based-patching"],
        },
        {
            "id": "CISM-CV-11",
            "category": "EXAM_TRAP",
            "domain_id": "D3",
            "title": "Trap: Accepting SOC 2 Type I Over SOC 2 Type II",
            "content": "SOC 2 Type I checks control design at ONE point in time. SOC 2 Type II proves operating effectiveness over an extended period (6–12 months) and is always superior for ongoing vendor assurance.",
            "quick_rule": "Type I = Design Snapshot; Type II = Operating Effectiveness Over Time.",
            "tags": ["SOC2", "third-party"],
        },
        {
            "id": "CISM-CV-12",
            "category": "EXAM_TRAP",
            "domain_id": "D4",
            "title": "Trap: Waiting for 100% Completed Forensics Past GDPR's 72-Hour Clock",
            "content": "GDPR Art. 33 allows phased disclosures. Submit an initial verified notification through Legal/DPO within 72 hours of awareness and supply supplemental forensic findings later.",
            "quick_rule": "Phased GDPR Notice <= 72h > Waiting Weeks for Perfection.",
            "tags": ["GDPR", "72-hours"],
        },
        {
            "id": "CISM-CV-13",
            "category": "EXAM_TRAP",
            "domain_id": "D4",
            "title": "Trap: Jumping Directly from Containment to Recovery",
            "content": "Restoring backups before Eradication leaves malware persistence, rogue accounts, and the initial vulnerability intact—causing immediate re-infection.",
            "quick_rule": "Contain -> ERADICATE Root Cause -> Recover.",
            "tags": ["eradication", "recovery"],
        },
        {
            "id": "CISM-CV-14",
            "category": "EXAM_TRAP",
            "domain_id": "D2",
            "title": "Trap: Thinking Controls Reduce Inherent Risk",
            "content": "Inherent Risk is the raw risk BEFORE controls exist. Adding or removing controls changes ONLY Residual Risk—Inherent Risk stays unchanged.",
            "quick_rule": "Controls Change Residual Risk Only, Never Inherent Risk.",
            "tags": ["inherent-risk", "residual-risk"],
        },
        {
            "id": "CISM-CV-15",
            "category": "EXAM_TRAP",
            "domain_id": "D3",
            "title": "Trap: Turning On DLP in Hard-Block Mode on Day 1",
            "content": "Before enforcing DLP blocks, you MUST classify data, map sensitive repositories with Data Owners, and run DLP in monitor/audit mode to tune false positives so legitimate business doesn't halt.",
            "quick_rule": "Classify -> Discover -> Monitor/Tune -> Enforce.",
            "tags": ["DLP", "data-classification"],
        },
        {
            "id": "CISM-CV-16",
            "category": "EXAM_TRAP",
            "domain_id": "D3",
            "title": "Trap: Assuming ISO/IEC 27001 Requires All 93 Annex A Controls",
            "content": "ISO/IEC 27001 requires selecting Annex A controls based on risk assessment and justifying inclusions and exclusions in the Statement of Applicability (SoA)—NOT blindly implementing all 93.",
            "quick_rule": "ISO 27001 Controls = Risk-Driven via SoA, Not Blind 93/93.",
            "tags": ["ISO27001", "SoA"],
        },
        # --- MUST_MEMORIZE (14 entries) ---
        {
            "id": "CISM-CV-17",
            "category": "MUST_MEMORIZE",
            "domain_id": "D1",
            "title": "2026 CISM Domain Weights & Exam Specs",
            "content": "D1 Governance = 18% | D2 Risk Management = 20% | D3 Security Program = 33% | D4 Incident Management = 29% (Total 100%). 150 questions, 240 min (4 hrs), 200–800 scale, 450 passing.",
            "quick_rule": "18 / 20 / 33 / 29 | 150 Qs | 240 Min | 450 Pass.",
            "tags": ["weights", "exam-specs", "2026-ECO"],
        },
        {
            "id": "CISM-CV-18",
            "category": "MUST_MEMORIZE",
            "domain_id": "D2",
            "title": "SLE, ALE, ARO & Safeguard Net Benefit Formulas",
            "content": "SLE = AV × EF | ALE = SLE × ARO | Net Safeguard Value = (ALE_before − ALE_after) − Annual Cost of Safeguard (ACS). Justified if Net Value > 0 (unless law or life safety mandates it).",
            "quick_rule": "SLE = AV×EF | ALE = SLE×ARO | Savings > ACS.",
            "tags": ["SLE", "ALE", "ARO", "formulas"],
        },
        {
            "id": "CISM-CV-19",
            "category": "MUST_MEMORIZE",
            "domain_id": "D4",
            "title": "Continuity Equation: RTO + WRT <= MTD",
            "content": "MTD (Maximum Tolerable Downtime) is the business survival limit. IT recovery (RTO) plus business data validation/resumption (WRT) MUST NOT exceed MTD. RPO measures max tolerable data loss backward in time.",
            "quick_rule": "RTO + WRT <= MTD; RPO = Max Data Loss Age.",
            "tags": ["MTD", "RTO", "WRT", "RPO"],
        },
        {
            "id": "CISM-CV-20",
            "category": "MUST_MEMORIZE",
            "domain_id": "D4",
            "title": "RFC 3227 Order of Volatility",
            "content": "Collect from MOST volatile to LEAST volatile: (1) CPU registers & cache → (2) RAM, running processes, active network sockets → (3) Swap/temp files → (4) Disk/SSD → (5) Remote logs → (6) Archival backups.",
            "quick_rule": "Registers -> RAM -> Swap -> Disk -> Remote Logs -> Backups.",
            "tags": ["RFC-3227", "volatility", "forensics"],
        },
        {
            "id": "CISM-CV-21",
            "category": "MUST_MEMORIZE",
            "domain_id": "D1",
            "title": "COBIT 2019 Governance vs. Management Domains",
            "content": "Governance (Board): EDM (Evaluate, Direct, Monitor). Management (Executives): APO (Align, Plan, Organize), BAI (Build, Acquire, Implement), DSS (Deliver, Service, Support), MEA (Monitor, Evaluate, Assess).",
            "quick_rule": "Board = EDM | Management = APO / BAI / DSS / MEA.",
            "tags": ["COBIT-2019", "EDM"],
        },
        {
            "id": "CISM-CV-22",
            "category": "MUST_MEMORIZE",
            "domain_id": "D1",
            "title": "Six Outcomes of Information Security Governance",
            "content": "ISACA's 6 Governance Outcomes: (1) Strategic Alignment, (2) Risk Management, (3) Value Delivery, (4) Resource Optimization, (5) Performance Measurement, (6) Assurance Process Integration.",
            "quick_rule": "Align, Manage Risk, Deliver Value, Optimize Resources, Measure, Assure.",
            "tags": ["governance-outcomes"],
        },
        {
            "id": "CISM-CV-23",
            "category": "MUST_MEMORIZE",
            "domain_id": "D1",
            "title": "NIST CSF 2.0 Six Core Functions",
            "content": "NIST CSF 2.0 added Govern (GV) at the center: Govern (GV), Identify (ID), Protect (PR), Detect (DE), Respond (RS), Recover (RC).",
            "quick_rule": "GV + ID-PR-DE-RS-RC.",
            "tags": ["NIST-CSF-2.0"],
        },
        {
            "id": "CISM-CV-24",
            "category": "MUST_MEMORIZE",
            "domain_id": "D2",
            "title": "The Four Risk Treatment Options",
            "content": "Mitigate (Reduce via controls), Avoid (Terminate activity), Transfer (Share financial impact via insurance/contracts — never accountability), Accept (Formal, documented, time-bound Risk Owner sign-off).",
            "quick_rule": "Mitigate, Avoid, Transfer ($$ only), Accept (formal + time-bound).",
            "tags": ["risk-treatment"],
        },
        {
            "id": "CISM-CV-25",
            "category": "MUST_MEMORIZE",
            "domain_id": "D2",
            "title": "KGI vs. KPI vs. KRI Speed Key",
            "content": "KGI = Lagging goal achieved? | KPI = Current process efficiency? | KRI = Leading early warning of rising risk approaching tolerance.",
            "quick_rule": "KGI (Past Goal) | KPI (Process Speed) | KRI (Future Danger).",
            "tags": ["KGI", "KPI", "KRI"],
        },
        {
            "id": "CISM-CV-26",
            "category": "MUST_MEMORIZE",
            "domain_id": "D4",
            "title": "Six-Tier BCP/DRP Testing Escalation Ladder",
            "content": "1. Checklist → 2. Walkthrough → 3. Tabletop (best low-cost exec test) → 4. Simulation → 5. Parallel (best zero-outage live tech proof) → 6. Full Interruption (highest risk, exec approval required).",
            "quick_rule": "Checklist -> Walkthrough -> Tabletop -> Simulation -> Parallel -> Full.",
            "tags": ["testing-ladder"],
        },
        {
            "id": "CISM-CV-27",
            "category": "MUST_MEMORIZE",
            "domain_id": "D3",
            "title": "Five Mandatory Elements of a Policy Exception",
            "content": "Every policy/standard waiver requires: (1) Business justification, (2) Risk assessment, (3) Compensating controls, (4) Firm expiration date, (5) Accountable Risk Owner sign-off.",
            "quick_rule": "Justify + Assess + Compensate + Expire + Risk Owner Sign.",
            "tags": ["policy-exception"],
        },
        {
            "id": "CISM-CV-28",
            "category": "MUST_MEMORIZE",
            "domain_id": "D4",
            "title": "GDPR Article 33 Breach Notification Clock",
            "content": "Data Controller must notify the EU Supervisory Authority without undue delay and where feasible within 72 hours of becoming aware (phased updates allowed). Processor notifies Controller without undue delay (enforce 24h SLA!).",
            "quick_rule": "Vendor SLA <= 24h -> Controller GDPR Notice <= 72h.",
            "tags": ["GDPR", "72-hours"],
        },
        {
            "id": "CISM-CV-29",
            "category": "MUST_MEMORIZE",
            "domain_id": "D3",
            "title": "NIST SP 800-88 Media Sanitization Tiers",
            "content": "Clear (logical overwrite, reusable internally), Purge (cryptographic erase / degauss — infeasible lab recovery), Destroy (shred/incinerate/pulverize — highest sensitivity + Certificate of Destruction).",
            "quick_rule": "Clear (Reuse) < Purge (Crypto-Erase/Degauss) < Destroy (Shred).",
            "tags": ["NIST-800-88", "sanitization"],
        },
        {
            "id": "CISM-CV-30",
            "category": "MUST_MEMORIZE",
            "domain_id": "D1",
            "title": "Four TOGAF Enterprise Architecture Domains",
            "content": "BDAT: Business Architecture (ALWAYS FIRST), Data Architecture, Application Architecture, Technology Architecture.",
            "quick_rule": "B-D-A-T (Business -> Data -> Application -> Technology).",
            "tags": ["TOGAF", "BDAT", "2026-ECO"],
        },
        # --- MNEMONIC (10 entries) ---
        {
            "id": "CISM-CV-31",
            "category": "MNEMONIC",
            "domain_id": "D4",
            "title": "PICERL — Incident Response Lifecycle",
            "content": "Preparation -> Identification (Detection & Analysis) -> Containment -> Eradication -> Recovery -> Lessons Learned (PIR).",
            "quick_rule": "P-I-C-E-R-L (Never skip E before R!).",
            "tags": ["PICERL", "incident-lifecycle"],
        },
        {
            "id": "CISM-CV-32",
            "category": "MNEMONIC",
            "domain_id": "D3",
            "title": "PSPG — Policy Document Hierarchy",
            "content": "Policies (Mandatory Intent) -> Standards (Mandatory Specifics) -> Procedures (Mandatory Steps) -> Guidelines (Optional Advice).",
            "quick_rule": "P-S-P Mandatory | G Optional.",
            "tags": ["PSPG", "policy-hierarchy"],
        },
        {
            "id": "CISM-CV-33",
            "category": "MNEMONIC",
            "domain_id": "D2",
            "title": "MATA — Four Risk Treatment Options",
            "content": "Mitigate (controls), Avoid (stop activity), Transfer (insurance/contract — dollars only), Accept (formal Risk Owner sign-off).",
            "quick_rule": "M-A-T-A.",
            "tags": ["MATA", "risk-treatment"],
        },
        {
            "id": "CISM-CV-34",
            "category": "MNEMONIC",
            "domain_id": "D3",
            "title": "CCL-PCO — SABSA Six Architecture Layers",
            "content": "Contextual (Business) -> Conceptual (Architect) -> Logical (Designer) -> Physical (Builder) -> Component (Tradesman) -> Operational (Service Manager).",
            "quick_rule": "C-C-L-P-C-O (Top-Down Business to Operations).",
            "tags": ["SABSA", "2026-ECO"],
        },
        {
            "id": "CISM-CV-35",
            "category": "MNEMONIC",
            "domain_id": "D4",
            "title": "CWTSPF — BCP/DRP Testing Escalation Ladder",
            "content": "Checklist -> Walkthrough -> Tabletop -> Simulation -> Parallel -> Full Interruption ('Can We Test Safely Prior to Failover?').",
            "quick_rule": "C-W-T-S-P-F.",
            "tags": ["testing-ladder", "mnemonic"],
        },
        {
            "id": "CISM-CV-36",
            "category": "MNEMONIC",
            "domain_id": "D1",
            "title": "BDAT — TOGAF Enterprise Architecture Domains",
            "content": "Business -> Data -> Application -> Technology ('Business Drives All Tech'). Always start security governance at Business!",
            "quick_rule": "Business Drives All Tech (B-D-A-T).",
            "tags": ["TOGAF", "BDAT"],
        },
        {
            "id": "CISM-CV-37",
            "category": "MNEMONIC",
            "domain_id": "D4",
            "title": "3-2-1-1-0 — Ransomware-Resilient Backup Rule",
            "content": "3 copies of data, 2 different media types, 1 off-site copy, 1 offline/air-gapped/immutable copy, 0 restore verification errors.",
            "quick_rule": "3-2-1-1-0 (Immutable + Tested = Ransomware Survival).",
            "tags": ["backups", "ransomware"],
        },
        {
            "id": "CISM-CV-38",
            "category": "MNEMONIC",
            "domain_id": "D3",
            "title": "SMART — Characteristics of Good Security Metrics",
            "content": "Specific, Measurable, Achievable, Relevant (to business goals), Time-bound.",
            "quick_rule": "S-M-A-R-T Metrics Drive Decisions.",
            "tags": ["SMART", "metrics"],
        },
        {
            "id": "CISM-CV-39",
            "category": "MNEMONIC",
            "domain_id": "D1",
            "title": "EDM — Board Governance Under COBIT 2019",
            "content": "Evaluate stakeholder needs -> Direct via strategy & policy -> Monitor compliance & performance.",
            "quick_rule": "Board = E-D-M.",
            "tags": ["COBIT-2019", "EDM"],
        },
        {
            "id": "CISM-CV-40",
            "category": "MNEMONIC",
            "domain_id": "D4",
            "title": "H-I-W-C — Forensic Evidence Integrity Steps",
            "content": "Hold (Legal Hold) -> Isolate (Network, not power) -> Write-block & Bit-stream Image -> Cryptographic Hash & Chain of Custody.",
            "quick_rule": "H-I-W-C Protects Court Admissibility.",
            "tags": ["forensics", "chain-of-custody"],
        },
        # --- VENDOR_MINDSET (10 entries) ---
        {
            "id": "CISM-CV-41",
            "category": "VENDOR_MINDSET",
            "domain_id": "D1",
            "title": "ISACA Mindset: You Are a Manager, Not a Firewall Engineer",
            "content": "On CISM, stop fixing technical configs in your head. Ask: What is the business impact? Who owns the risk? Does this align with corporate strategy and risk appetite?",
            "quick_rule": "Think Like a CISO Advising the Board.",
            "tags": ["mindset", "CISO"],
        },
        {
            "id": "CISM-CV-42",
            "category": "VENDOR_MINDSET",
            "domain_id": "D1",
            "title": "ISACA Mindset: Security Enables Business Safely",
            "content": "Security is never the 'Department of No.' If Shadow AI or cloud adoption appears, assess risk and build a governed, secure paved path that lets the business win safely.",
            "quick_rule": "Enable Business Safely > Blindly Blocking.",
            "tags": ["business-enablement"],
        },
        {
            "id": "CISM-CV-43",
            "category": "VENDOR_MINDSET",
            "domain_id": "D1",
            "title": "ISACA Mindset: Steering Committee Solves Alignment Friction",
            "content": "Whenever departments clash over security priorities, budgets, or policies, ISACA's golden answer is leveraging a cross-functional Information Security Steering Committee.",
            "quick_rule": "Cross-Unit Friction -> Steering Committee.",
            "tags": ["steering-committee"],
        },
        {
            "id": "CISM-CV-44",
            "category": "VENDOR_MINDSET",
            "domain_id": "D2",
            "title": "ISACA Mindset: Assess Before Buying, Patching, or Rewriting",
            "content": "Except during active life-safety emergencies or confirmed spreading attacks, ALWAYS assess risk/business impact BEFORE implementing controls or purchasing technology.",
            "quick_rule": "Assess Impact First -> Select Proportionate Treatment.",
            "tags": ["assess-first"],
        },
        {
            "id": "CISM-CV-45",
            "category": "VENDOR_MINDSET",
            "domain_id": "D1",
            "title": "ISACA Mindset: Tone at the Top Beats Punitive Memos",
            "content": "Culture flows from visible executive sponsorship and leadership compliance. Punishing employees for honest mistakes or false-positive phishing reports drives risks underground.",
            "quick_rule": "Visible Executive Sponsorship > Punitive Threats.",
            "tags": ["culture", "tone-at-the-top"],
        },
        {
            "id": "CISM-CV-46",
            "category": "VENDOR_MINDSET",
            "domain_id": "D3",
            "title": "ISACA Mindset: Compensating Controls Over Reckless Outages",
            "content": "When a primary control (patching an FDA device, SoD in a 2-person team) is infeasible, recommend layered compensating controls plus Risk Owner sign-off—never reckless disruption.",
            "quick_rule": "Infeasible Primary Control -> Compensating Control + Risk Owner Approval.",
            "tags": ["compensating-controls"],
        },
        {
            "id": "CISM-CV-47",
            "category": "VENDOR_MINDSET",
            "domain_id": "D3",
            "title": "ISACA Mindset: Measure Outcomes & Behavior, Not Activity",
            "content": "ISACA dislikes vanity counts ('1M packets blocked', '100% watched video'). Prefer outcome/behavioral metrics ('phishing report rate rose 40%', 'critical exposure fell within tolerance').",
            "quick_rule": "Behavioral & Risk Outcomes > Raw Activity Counts.",
            "tags": ["metrics", "outcomes"],
        },
        {
            "id": "CISM-CV-48",
            "category": "VENDOR_MINDSET",
            "domain_id": "D4",
            "title": "ISACA Mindset: BIA Drives Everything in Continuity",
            "content": "Never pick recovery sites, backup cadences, or failover budgets before completing an objective Business Impact Analysis (BIA) with business process owners.",
            "quick_rule": "No BIA -> No BCP/DRP Spending.",
            "tags": ["BIA", "continuity"],
        },
        {
            "id": "CISM-CV-49",
            "category": "VENDOR_MINDSET",
            "domain_id": "D4",
            "title": "ISACA Mindset: Blameless Post-Incident Reviews",
            "content": "PIRs exist to fix systemic process, detection, and control weaknesses—never to scapegoat individuals.",
            "quick_rule": "Fix Broken Systems, Not Blame People.",
            "tags": ["PIR", "blameless"],
        },
        {
            "id": "CISM-CV-50",
            "category": "VENDOR_MINDSET",
            "domain_id": "D1",
            "title": "ISACA Mindset: Independent Reporting Protects Objectivity",
            "content": "Reporting the CISO under IT Operations or Infrastructure creates a conflict of interest. Prefer CEO, CRO, General Counsel, or dotted-line to the Board Audit/Risk Committee.",
            "quick_rule": "Independent CISO Reporting = Unfiltered Risk Truth.",
            "tags": ["reporting-line", "independence"],
        },
        # --- DELTA_2026 (10 entries) ---
        {
            "id": "CISM-CV-51",
            "category": "DELTA_2026",
            "domain_id": "D1",
            "title": "2026 ECO Shift: D1 Expands to 18% (+1%) & D4 Adjusts to 29% (-1%)",
            "content": "ISACA shifted 1% weight from Incident Management (30%→29%) into Information Security Governance (17%→18%) to reflect elevated executive governance over Enterprise Architecture.",
            "quick_rule": "2026 Weights: D1=18%, D2=20%, D3=33%, D4=29%.",
            "tags": ["2026-ECO", "weights"],
        },
        {
            "id": "CISM-CV-52",
            "category": "DELTA_2026",
            "domain_id": "D1",
            "title": "2026 Addition (D1): Enterprise Architecture Governance",
            "content": "Domain 1 explicitly tests aligning Information Security Governance with Enterprise Architecture (TOGAF, Zachman, SABSA) across Business, Data, Application, and Technology domains.",
            "quick_rule": "D1 = Enterprise Architecture Governance & Strategy Alignment.",
            "tags": ["2026-ECO", "enterprise-architecture"],
        },
        {
            "id": "CISM-CV-53",
            "category": "DELTA_2026",
            "domain_id": "D1",
            "title": "2026 Addition (D1): Security Seat on Architecture Review Board (ARB)",
            "content": "To prevent costly architectural retrofits, the ISM must hold a formal voting/advisory role on the Enterprise Architecture Review Board starting at Preliminary Phase / Phase A (Architecture Vision).",
            "quick_rule": "Join ARB at Phase A — Never Wait Until Phase G!",
            "tags": ["2026-ECO", "ARB", "TOGAF"],
        },
        {
            "id": "CISM-CV-54",
            "category": "DELTA_2026",
            "domain_id": "D3",
            "title": "2026 Addition (D3): Information Security Architecture Elevation",
            "content": "Domain 3 elevates Information Security Architecture as a core program pillar—translating D1 Enterprise Architecture into SABSA blueprints, Zero Trust (NIST SP 800-207), Defense-in-Depth, and reusable cloud landing zones.",
            "quick_rule": "D1 = Enterprise Arch | D3 = Information Security Arch.",
            "tags": ["2026-ECO", "security-architecture"],
        },
        {
            "id": "CISM-CV-55",
            "category": "DELTA_2026",
            "domain_id": "D3",
            "title": "2026 Focus (D3): Zero Trust PE / PA / PEP Logical Components",
            "content": "Under NIST SP 800-207: Policy Engine (PE) makes dynamic trust decisions; Policy Administrator (PA) sets up/tears down access paths; Policy Enforcement Point (PEP) gates traffic.",
            "quick_rule": "PE Decides -> PA Brokers -> PEP Enforces.",
            "tags": ["2026-ECO", "zero-trust", "NIST-800-207"],
        },
        {
            "id": "CISM-CV-56",
            "category": "DELTA_2026",
            "domain_id": "D3",
            "title": "2026 Focus (D3): SABSA Two-Way Business Traceability",
            "content": "SABSA's 6 layers ensure every technical security component (Layer 5) traces directly back to business attributes (Layers 1–2 Contextual/Conceptual), eliminating unjustifiable shelfware.",
            "quick_rule": "Every Tool Must Trace Up to a SABSA Business Attribute.",
            "tags": ["2026-ECO", "SABSA"],
        },
        {
            "id": "CISM-CV-57",
            "category": "DELTA_2026",
            "domain_id": "D2",
            "title": "2026 Focus (D2): Emerging Generative AI & Shadow AI Risk Governance",
            "content": "Treat Shadow AI as an unmet business productivity need: assess exposed data/IP with Legal, register the risk, launch a contractually safe enterprise AI platform, and pair AI AUP with CASB/DLP.",
            "quick_rule": "Shadow AI -> Assess + Governed Enterprise AI + AUP/DLP.",
            "tags": ["2026-ECO", "AI-risk", "shadow-AI"],
        },
        {
            "id": "CISM-CV-58",
            "category": "DELTA_2026",
            "domain_id": "D3",
            "title": "2026 Focus (D3): Fourth-Party & Nth-Party Concentration Risk",
            "content": "Modern TPRM extends beyond Tier-1 vendors to sub-processors, SBOM dependencies, and shared hyperscaler regions. Require contractual sub-processor approval, flow-down clauses, and exit strategies.",
            "quick_rule": "Map Nth-Party Dependencies + Flow-Down Clauses + Exit Plans.",
            "tags": ["2026-ECO", "nth-party", "concentration-risk"],
        },
        {
            "id": "CISM-CV-59",
            "category": "DELTA_2026",
            "domain_id": "D1",
            "title": "2026 Focus (D1): NIST CSF 2.0 'Govern (GV)' Integration",
            "content": "NIST CSF 2.0 elevated Govern (GV) as its central overarching function spanning Organizational Context, Risk Management Strategy, Roles/Responsibilities, Policy, Oversight, and Supply Chain Risk.",
            "quick_rule": "NIST CSF 2.0 Put 'Govern (GV)' at the Center.",
            "tags": ["2026-ECO", "NIST-CSF-2.0"],
        },
        {
            "id": "CISM-CV-60",
            "category": "DELTA_2026",
            "domain_id": "D4",
            "title": "2026 Focus (D4): Operational Resilience & Immutable Ransomware Recovery",
            "content": "Domain 4 integrates cyber incident response with business operational resilience (aligned with ISO 22301 & DORA): OOB crisis comms, air-gapped/immutable backups, legal/OFAC governance, and third-party breach coordination.",
            "quick_rule": "Resilience = OOB Comms + Immutable Backups + Seamless IRP/BCP/DRP.",
            "tags": ["2026-ECO", "operational-resilience", "ransomware"],
        },
    ]



def _make_deck_cards(
    prefix: str,
    domain_id: str,
    deck_name: str,
    rows: list[tuple[str, str, str, str, list[str]]],
) -> list[dict[str, Any]]:
    cards: list[dict[str, Any]] = []
    for idx, (card_type, front, back, hint, tags) in enumerate(rows, start=1):
        cards.append(
            {
                "id": f"{prefix}-{idx:03d}",
                "domain_id": domain_id,
                "deck_name": deck_name,
                "card_type": card_type,
                "front": front,
                "back": back,
                "hint": hint,
                "tags": tags,
            }
        )
    return cards


def _build_flashcards_part1() -> list[dict[str, Any]]:
    """Decks 1–3 (240 unique FSRS flashcards)."""
    deck1_mindset: list[tuple[str, str, str, str, list[str]]] = [
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' in a governance or strategy question", "Look for the foundational prerequisite: understand business objectives, risk appetite, BIA, asset classification, or executive sponsorship before taking technical action.", "Assess before acting", ["mindset", "FIRST"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' or 'MOST EFFECTIVE' in a CISM scenario", "Select the sustainable, systemic, governance-aligned, cost-effective managerial solution rather than a tactical one-off patch.", "Systemic > band-aid", ["mindset", "BEST"]),
        ("TRIGGER_WORD", "ISACA trigger: 'PRIMARY' or 'GREATEST' objective", "Choose the ultimate business outcome: aligning security with corporate objectives, reducing risk to acceptable levels, or protecting human life.", "Root business outcome", ["mindset", "PRIMARY"]),
        ("TRIGGER_WORD", "ISACA trigger: 'MOST IMPORTANT' when presenting to the Board", "Aligning security posture and metrics directly to business objectives, risk appetite, and executive decision-making.", "Speak business, not packets", ["mindset", "board"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' during a physical emergency (fire/earthquake)", "Protect human life and safety above all systems, data, forensics, and uptime.", "Rule #1: Life safety", ["mindset", "life-safety"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' when an unverified security alert arrives", "Triage, validate, and classify whether the event is a confirmed security incident and assess its business impact before escalation.", "Verify before invoking crisis", ["mindset", "triage"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' when developing a security strategy", "Understand the organization's business goals, strategic mission, and risk appetite.", "Business goals anchor strategy", ["mindset", "strategy"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' before building a BCP or DRP", "Conduct a Business Impact Analysis (BIA) to identify critical processes, dependencies, MTD, RTO, and RPO.", "No BIA = no DRP", ["mindset", "BIA"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' before performing a risk assessment", "Identify, inventory, and determine business value/classification of information assets.", "Know what you protect", ["mindset", "risk"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' before deploying Data Loss Prevention (DLP)", "Establish data classification, inventory sensitive data stores, and define Data Owner handling rules (then baseline in monitor mode).", "Classify before blocking", ["mindset", "DLP"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' mechanism to align competing business units", "Establish or leverage a cross-functional Information Security Steering Committee.", "Steering Committee = alignment", ["mindset", "steering-committee"]),
        ("TRIGGER_WORD", "ISACA trigger: 'GREATEST' driver of positive security culture", "Visible executive leadership support and personal compliance ('Tone at the Top').", "Culture flows from executives", ["mindset", "culture"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' assurance over a SaaS vendor's ongoing controls", "Review an independent SOC 2 Type II report (including CUECs) or exercise contractual Right-to-Audit.", "Type II = over time", ["mindset", "SOC2"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' control when primary patching is infeasible (e.g., EOL medical device)", "Deploy layered compensating controls (segmentation, virtual patching, monitoring) with formal Risk Owner acceptance.", "Compensating + Owner sign-off", ["mindset", "compensating"]),
        ("TRIGGER_WORD", "ISACA trigger: 'MOST' thorough DR test with ZERO primary production disruption", "Parallel Test (alternate site runs live/mirrored workloads concurrently with primary).", "Parallel = live proof, zero outage", ["mindset", "parallel-test"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' low-cost test for executive incident roles & comms", "Facilitated Tabletop Exercise (TTX).", "Tabletop = exec decision test", ["mindset", "tabletop"]),
        ("TRIGGER_WORD", "ISACA trigger: 'WHO' signs formal acceptance of residual risk?", "The accountable Business Risk Owner / Senior Management (or Board if above executive appetite) — NEVER the ISM/CISO.", "ISM advises; Owner signs", ["mindset", "risk-owner"]),
        ("TRIGGER_WORD", "ISACA trigger: 'WHO' determines asset classification and valuation?", "The Data / Asset Owner (senior business leader), NOT IT administrators or security staff.", "Business owns data value", ["mindset", "data-owner"]),
        ("TRIGGER_WORD", "ISACA trigger: 'WHO' holds ultimate accountability when IT is outsourced?", "The contracting enterprise's Board of Directors and Senior Management — accountability NEVER transfers.", "Delegate work, never accountability", ["mindset", "accountability"]),
        ("TRIGGER_WORD", "ISACA trigger: 'WHO' speaks to the press during a cyber breach?", "The pre-designated Corporate Communications spokesperson in coordination with Legal Counsel.", "Single authorized voice", ["mindset", "crisis-comms"]),
        ("SYMPTOM_CAUSE", "Symptom: Employees tape passwords to monitors after 5-minute idle lockouts are enforced.", "Cause: Poor control usability / misalignment with business workflows driving control circumvention.", "Friction causes bypasses", ["mindset", "usability"]),
        ("SYMPTOM_CAUSE", "Symptom: Business units adopt Shadow AI and unauthorized SaaS tools.", "Cause: Unmet business productivity needs combined with overly slow or rigid security governance.", "Enable safely via paved paths", ["mindset", "shadow-IT"]),
        ("SYMPTOM_CAUSE", "Symptom: CISO's risk warnings are downplayed before reaching the Board.", "Cause: Conflict of interest caused by CISO reporting under IT Operations / Infrastructure.", "Independent reporting line", ["mindset", "reporting-line"]),
        ("SYMPTOM_CAUSE", "Symptom: Zero policy exception requests filed all year despite legacy tech debt.", "Cause: Staff are bypassing security informally (shadow compliance) rather than following governance.", "Zero waivers = red flag", ["mindset", "exceptions"]),
        ("SYMPTOM_CAUSE", "Symptom: Board rejects security budget citing 'too much technical jargon.'", "Cause: Lack of a business-aligned Business Case (ROI, TCO, risk reduction tied to corporate strategy).", "Speak financial value", ["mindset", "business-case"]),
        ("SYMPTOM_CAUSE", "Symptom: 100% training completion yet 35% phishing simulation click rate.", "Cause: Generic checkbox annual videos instead of continuous, role-based, behavior-measured awareness.", "Completion != effectiveness", ["mindset", "awareness"]),
        ("SYMPTOM_CAUSE", "Symptom: Recovered servers get re-encrypted by ransomware within 48 hours.", "Cause: Skipping Eradication (root cause, backdoors, stolen credentials) before jumping to Recovery.", "Always eradicate first", ["mindset", "eradication"]),
        ("SYMPTOM_CAUSE", "Symptom: Forensic evidence thrown out by the court during insider litigation.", "Cause: Broken Chain of Custody, analyzing original drive directly, or failing to capture cryptographic hashes.", "Preserve integrity + CoC", ["mindset", "forensics"]),
        ("SYMPTOM_CAUSE", "Symptom: Employees hide accidental data leaks instead of alerting the SOC.", "Cause: Punitive blame culture that punishes mistakes and false-positive incident reports.", "Blameless reporting culture", ["mindset", "culture"]),
        ("SYMPTOM_CAUSE", "Symptom: Multiple 'Low' app risks combine into a catastrophic enterprise outage.", "Cause: Risk Aggregation on a shared single point of failure (e.g., IdP or shared cloud region).", "Shared dependencies aggregate risk", ["mindset", "aggregation"]),
        ("SYMPTOM_CAUSE", "Symptom: Acquired company's ransomware spreads into parent corporate network on Day 1.", "Cause: Interconnecting M&A networks before maintaining quarantine and completing risk/architecture assessment.", "Segment before M&A peering", ["mindset", "M&A"]),
        ("SYMPTOM_CAUSE", "Symptom: Company misses GDPR 72-hour breach reporting clock after a SaaS breach.", "Cause: Vendor contract lacked a short breach notification SLA (e.g., 24 hours) and IRP waited passively on the vendor.", "Vendor SLA < statutory clock", ["mindset", "GDPR"]),
        ("SYMPTOM_CAUSE", "Symptom: Auditors issue an independence violation against Internal Audit.", "Cause: Internal auditors designed security controls, configured firewalls, or accepted operational risk.", "Audit assures only", ["mindset", "audit"]),
        ("SYMPTOM_CAUSE", "Symptom: Security standards require Board meetings every time a cipher is deprecated.", "Cause: Technical specifications (AES-256, TLS 1.3) were wrongly hardcoded inside high-level Policies instead of Standards.", "Tech rules -> Standards", ["mindset", "policy-stack"]),
        ("SYMPTOM_CAUSE", "Symptom: Disaster recovery finishes IT server restore within RTO, yet business still breaches MTD.", "Cause: Recovery plan ignored Work Recovery Time (WRT) needed to validate integrity and resume transactions.", "RTO + WRT <= MTD", ["mindset", "WRT"]),
        ("SYMPTOM_CAUSE", "Symptom: Enterprise suffers simultaneous failure of 4 different SaaS apps during one AWS region outage.", "Cause: Hidden fourth-party / nth-party Concentration Risk not mapped during TPRM.", "Map 4th-party concentration", ["mindset", "concentration"]),
        ("SYMPTOM_CAUSE", "Symptom: Security team cannot migrate away from a failing cloud vendor raising prices 300%.", "Cause: No pre-contract Vendor Exit Strategy or data portability clause.", "Plan exit before onboarding", ["mindset", "exit-strategy"]),
        ("SYMPTOM_CAUSE", "Symptom: Former contractors still access corporate VPN 60 days post-project.", "Cause: Missing automated time-bound account expiration tied to HR/Procurement contract dates.", "Automate JML offboarding", ["mindset", "IAM"]),
        ("SYMPTOM_CAUSE", "Symptom: Production outage occurs immediately after an undocumented Friday night security patch.", "Cause: Emergency change bypassed pre-authorized impact/rollback review and post-implementation CAB tracking.", "Govern emergency changes", ["mindset", "change-mgmt"]),
        ("SYMPTOM_CAUSE", "Symptom: External pen test uncovers severe design flaws two days before product launch.", "Cause: Security was bolted on at release instead of integrated early into SDLC / Architecture Review.", "Shift-left + ARB gates", ["mindset", "SDLC"]),
        ("CLOZE", "In ISACA's risk rule, a security control should NEVER cost more than the {{ALE reduction}} it delivers—except for {{legal/regulatory mandates}} or {{human life safety}}.", "ALE reduction | legal/regulatory mandates | human life safety", "Two exceptions override ALE math", ["mindset", "cost-benefit"]),
        ("CLOZE", "Under COBIT 2019, the Board performs {{Governance (EDM)}} while executive teams execute {{Management (APO, BAI, DSS, MEA)}}.", "Governance (EDM) | Management (APO, BAI, DSS, MEA)", "Governance vs Management split", ["mindset", "COBIT"]),
        ("CLOZE", "In ISACA governance, operational responsibility may be {{delegated or outsourced}}, but ultimate accountability {{always remains with the Board/Senior Management}}.", "delegated or outsourced | always remains with the Board/Senior Management", "Accountability never transfers", ["mindset", "accountability"]),
        ("CLOZE", "When evaluating a legacy system that cannot be patched, the ISM recommends {{compensating controls}} paired with formal {{Risk Owner}} sign-off.", "compensating controls | Risk Owner", "Legacy patching rule", ["mindset", "compensating"]),
        ("CLOZE", "A Post-Incident Review (PIR) must be {{blameless}} and focus on systemic {{root cause analysis and control remediation}}.", "blameless | root cause analysis and control remediation", "Fix systems, not scapegoats", ["mindset", "PIR"]),
        ("CLOZE", "Adding or disabling security controls changes {{Residual Risk}}, while {{Inherent Risk}} remains unchanged.", "Residual Risk | Inherent Risk", "Inherent is pre-control", ["mindset", "risk"]),
        ("CLOZE", "Every approved policy exception MUST include business justification, risk assessment, compensating controls, {{an expiration date}}, and {{Risk Owner approval}}.", "an expiration date | Risk Owner approval", "Never permanent or informal", ["mindset", "exceptions"]),
        ("CLOZE", "Cyber insurance transfers {{financial loss}} only; it NEVER transfers {{accountability or reputational damage}}.", "financial loss | accountability or reputational damage", "Insurance limits", ["mindset", "insurance"]),
        ("CLOZE", "During a forensic investigation, analysts must work exclusively on a {{write-blocked bit-stream copy}} verified by {{cryptographic hashes (SHA-256)}}.", "write-blocked bit-stream copy | cryptographic hashes (SHA-256)", "Never alter original media", ["mindset", "forensics"]),
        ("CLOZE", "In Enterprise Architecture (2026 ECO), security must engage at {{Phase A / Architecture Vision}} via the {{Architecture Review Board (ARB)}}.", "Phase A / Architecture Vision | Architecture Review Board (ARB)", "Earliest EA engagement", ["mindset", "2026-ECO"]),
        ("DEFINITION", "Manager vs. Technician Reflex (CISM Core)", "Managers evaluate business impact, governance authority, cost-effectiveness, and risk appetite; technicians immediately tweak configs or buy tools.", "Think CISO, not sysadmin", ["mindset"]),
        ("DEFINITION", "Due Care vs. Due Diligence", "Due Diligence = investigating and understanding risks (doing homework); Due Care = taking reasonable, prudent protective actions based on that knowledge (doing the right thing).", "Diligence = know; Care = act", ["mindset", "due-care"]),
        ("DEFINITION", "Business Enablement Principle", "Security's mission is to help the enterprise achieve business objectives safely within risk appetite—never to obstruct operations arbitrarily.", "Enable safely", ["mindset"]),
        ("DEFINITION", "Risk-Based Decision Making", "Allocating security resources proportionally to business criticality, threat likelihood, and impact rather than uniform one-size-fits-all mandates.", "Proportional protection", ["mindset"]),
        ("DEFINITION", "Independence & Objectivity (CISO)", "Structuring the CISO reporting line (CEO, CRO, General Counsel, Board Audit/Risk Committee) outside IT Operations to avoid operational conflicts of interest.", "Avoid IT Ops conflict", ["mindset"]),
        ("DEFINITION", "Vanity Metric (ISACA Anti-Pattern)", "Raw operational activity counts (e.g., '1.2M firewall drops') that sound impressive but provide zero executive risk insight or decision value.", "Noise without insight", ["mindset", "metrics"]),
        ("DEFINITION", "Target Maturity Selection", "Choosing a process maturity level (CMMI 1–5) justified by business risk appetite and cost-benefit—explicitly rejecting 'Level 5 everywhere.'", "Optimal != Maximum", ["mindset", "maturity"]),
        ("DEFINITION", "Fiduciary Duty of the Board", "Legal and ethical obligation of corporate directors to exercise due care and due diligence in overseeing enterprise assets and cyber risk.", "Board ultimate duty", ["mindset", "board"]),
        ("DEFINITION", "Proportionality in Security Controls", "Matching safeguard strength and cost directly to asset classification and business exposure to avoid wasteful over-securing.", "Right-size controls", ["mindset"]),
        ("DEFINITION", "Single-Voice Crisis Communications", "Directing all external media, customer, and regulator statements exclusively through Legal Counsel and designated Corporate Communications.", "Prevent conflicting leaks", ["mindset", "comms"]),
        ("TRIGGER_WORD", "ISACA trigger: 'LEAST' reliable disaster recovery site option", "Reciprocal Agreement (unenforceable, config drift, shared regional hazard).", "Peer handshake fails", ["mindset", "DRP"]),
        ("TRIGGER_WORD", "ISACA trigger: 'MOST' persuasive element in a security funding business case", "Clear alignment with business goals backed by ROI, TCO, and measurable risk reduction.", "ROI + strategy alignment", ["mindset", "business-case"]),
        ("TRIGGER_WORD", "ISACA trigger: 'WHEN' should a security strategy or risk assessment be updated?", "Periodically (at least annually) AND immediately upon major business, architectural, regulatory, or threat changes.", "Periodic + event-driven", ["mindset", "review-trigger"]),
        ("TRIGGER_WORD", "ISACA trigger: 'WHEN' should a BCP/DRP be retested?", "Periodically (annually) AND immediately after major infrastructure, cloud migration, or organizational changes.", "Retest after big change", ["mindset", "DRP"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' indicator of security awareness program effectiveness", "Measurable positive behavioral change (reduced human-error incidents, higher phishing report rates, lower click rates).", "Behavior > attendance", ["mindset", "awareness"]),
        ("TRIGGER_WORD", "ISACA trigger: 'PRIMARY' purpose of an Information Security Program Charter", "Formally grants the ISM executive sponsorship, authority, scope, and mandate to run the security program.", "Charter = formal authority", ["mindset", "charter"]),
        ("TRIGGER_WORD", "ISACA trigger: 'MOST' objective verification of security program compliance", "An independent internal or external audit (free of self-review bias).", "Independence = objectivity", ["mindset", "audit"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' action when local host-country law is stricter than corporate policy", "Comply with the stricter statutory law and issue regional standards/addenda with Legal Counsel.", "Law beats internal policy", ["mindset", "jurisdiction"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' way to reduce regulatory compliance audit scope (e.g., PCI DSS)", "Architectural network/data segmentation and tokenization isolating regulated environments.", "Segment to shrink scope", ["mindset", "segmentation"]),
        ("TRIGGER_WORD", "ISACA trigger: 'PRIMARY' risk of using live production data in dev/test environments", "Unauthorized exposure of Confidential/PII data in weakly controlled non-production systems (use synthetic/masked data instead).", "Never test on live PII", ["mindset", "test-data"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' way to handle an executive refusing to follow security policy", "Assess exposure, offer a frictionless compliant workflow first, and escalate formally via CEO/Legal/Audit Committee if willful refusal persists.", "Enable first, escalate formally", ["mindset", "exec-compliance"]),
        ("TRIGGER_WORD", "ISACA trigger: 'PRIMARY' reason to engage forensic retainers via External Legal Counsel", "Help preserve attorney-client privilege and work-product protection over sensitive investigative findings.", "Privilege protection", ["mindset", "legal"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' step when an insider IP theft suspect is identified", "Maintain strict need-to-know with HR and Legal Counsel, preserve evidence quietly under Legal Hold, and synchronize access revocation with HR.", "Never tip off insider early", ["mindset", "insider"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' way to prevent hidden third-party breach delays", "Embed contractual breach notification SLAs strictly shorter than statutory clocks (e.g., 24h vendor SLA for 72h GDPR).", "Contract SLA < statutory clock", ["mindset", "SLA"]),
        ("TRIGGER_WORD", "ISACA trigger: 'PRIMARY' goal of Incident Management", "Minimize business impact and restore normal operations rapidly while preserving evidence and meeting legal obligations.", "Minimize business impact", ["mindset", "IR-goal"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' time to hold a Post-Incident Review (PIR)", "Promptly after recovery (typically within 1–2 weeks) while timelines and observations are still fresh.", "1–2 weeks post-recovery", ["mindset", "PIR"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' Enterprise Architecture domain to examine for security alignment (2026 ECO)", "Business Architecture (core value streams and mission-critical capabilities) before Data, Application, or Technology.", "Business drives B-D-A-T", ["mindset", "2026-ECO"]),
        ("TRIGGER_WORD", "ISACA trigger: 'FIRST' SABSA layer when designing Information Security Architecture (2026 ECO)", "Contextual Security Architecture (Business View — assets, drivers, risks).", "SABSA starts at business", ["mindset", "2026-ECO"]),
        ("TRIGGER_WORD", "ISACA trigger: 'PRIMARY' goal of Information Asset Classification", "Ensure cost-effective, commensurate security protection proportional to business value and sensitivity.", "Prevent over- & under-securing", ["mindset", "classification"]),
        ("TRIGGER_WORD", "ISACA trigger: 'BEST' risk response when mitigation cost far exceeds business value of a legacy app", "Risk Avoidance (decommission/terminate the unprofitable high-risk activity).", "Terminate unprofitable high risk", ["mindset", "avoidance"]),
    ]

    deck2_d1: list[tuple[str, str, str, str, list[str]]] = [
        ("DEFINITION", "Information Security Governance", "Subset of corporate governance providing strategic direction, ensuring objectives are achieved, managing risk appropriately, and verifying responsible resource use.", "Board-owned oversight", ["D1", "governance"]),
        ("DEFINITION", "Six Outcomes of Information Security Governance", "Strategic Alignment, Risk Management, Value Delivery, Resource Optimization, Performance Measurement, Assurance Process Integration.", "ISACA canonical 6 outcomes", ["D1", "outcomes"]),
        ("DEFINITION", "Enterprise Architecture (EA) [2026 ECO D1]", "Holistic blueprint aligning Business, Data, Application, and Technology domains to corporate strategy so systems evolve coherently and securely.", "2026 D1 addition", ["D1", "2026-ECO", "EA"]),
        ("DEFINITION", "Enterprise Architecture Review Board (ARB)", "Formal cross-functional governance committee reviewing proposed technology/business designs for alignment with EA and security principles before funding.", "Prevent costly retrofits", ["D1", "2026-ECO", "ARB"]),
        ("DEFINITION", "TOGAF Standard (10th Edition)", "Leading Enterprise Architecture framework centered on the Architecture Development Method (ADM) across Business, Data, Application, and Technology domains.", "BDAT + ADM", ["D1", "2026-ECO", "TOGAF"]),
        ("DEFINITION", "TOGAF ADM Preliminary Phase & Phase A", "Earliest EA phases defining governance principles and Architecture Vision—the MANDATORY entry point for Information Security Governance.", "Engage before design/procurement", ["D1", "2026-ECO", "TOGAF"]),
        ("DEFINITION", "Zachman Framework", "6×6 Enterprise Architecture ontology mapping What, How, Where, Who, When, Why across six stakeholder perspectives for complete traceability.", "Ontology, not methodology", ["D1", "2026-ECO", "Zachman"]),
        ("DEFINITION", "Business Architecture (TOGAF)", "Top EA domain defining enterprise strategy, governance, organizational structure, value streams, and key business processes.", "First domain in B-D-A-T", ["D1", "2026-ECO", "EA"]),
        ("DEFINITION", "Data Architecture (TOGAF)", "EA domain describing logical and physical data assets, classification taxonomy, lineage, residency, and data management resources.", "Second domain in B-D-A-T", ["D1", "2026-ECO", "EA"]),
        ("DEFINITION", "Application Architecture (TOGAF)", "EA domain mapping individual applications, APIs, integrations, and their relationships to core business processes.", "Third domain in B-D-A-T", ["D1", "2026-ECO", "EA"]),
        ("DEFINITION", "Technology Architecture (TOGAF)", "EA domain defining cloud, compute, network, identity infrastructure, and hardware platforms supporting applications and data.", "Fourth domain in B-D-A-T", ["D1", "2026-ECO", "EA"]),
        ("DEFINITION", "Information Security Strategy", "Multi-year strategic roadmap defining how an organization transitions from its current security state to its desired target state aligned with business goals.", "Current -> Desired state", ["D1", "strategy"]),
        ("DEFINITION", "Gap Analysis (Strategy)", "Structured comparison between current security capability maturity and the business-justified desired target state to prioritize roadmap initiatives.", "Current vs. Target", ["D1", "gap-analysis"]),
        ("DEFINITION", "Information Security Steering Committee", "Cross-functional executive governance body (Business Units, Legal, HR, Finance, IT, Security) ensuring alignment, sponsorship, and conflict resolution.", "Best cross-unit governance", ["D1", "steering-committee"]),
        ("DEFINITION", "Tone at the Top", "Visible executive commitment, funding, and personal adherence to security policies that shapes enterprise-wide cultural norms.", "Greatest cultural driver", ["D1", "culture"]),
        ("DEFINITION", "Executive Business Case", "Decision document justifying a security investment via business alignment, alternatives analyzed (including do-nothing), TCO/ROI, and risk reduction.", "Justify capital spend", ["D1", "business-case"]),
        ("DEFINITION", "Total Cost of Ownership (TCO)", "Complete lifecycle cost of a security solution including purchase/licensing, implementation, integration, staffing, training, maintenance, and decommissioning.", "Not just purchase price", ["D1", "TCO"]),
        ("DEFINITION", "Return on Investment (ROI) / ROSI", "Financial ratio comparing net monetary benefit (e.g., risk loss avoided minus control cost) to total investment cost.", "Value justification", ["D1", "ROI"]),
        ("DEFINITION", "COBIT 2019 EDM01", "Ensured Governance Framework Setting and Maintenance — Board governance objective establishing enterprise IT/security governance structures.", "Evaluate-Direct-Monitor", ["D1", "COBIT"]),
        ("DEFINITION", "COBIT 2019 EDM03", "Ensured Risk Optimization — Board objective ensuring enterprise risk appetite and tolerance are understood, articulated, and communicated.", "Board risk oversight", ["D1", "COBIT"]),
        ("DEFINITION", "COBIT 2019 APO03", "Managed Enterprise Architecture — Management objective establishing common EA building blocks across Business, Data, Application, and Technology.", "EA alignment in COBIT", ["D1", "COBIT", "2026-ECO"]),
        ("DEFINITION", "COBIT 2019 APO13", "Managed Security — Management objective defining, operating, and monitoring the Information Security Management System.", "COBIT security management", ["D1", "COBIT"]),
        ("DEFINITION", "COBIT 2019 DSS05", "Managed Security Services — Operational protection of enterprise information against threats across endpoints, networks, and identity.", "Operational delivery", ["D1", "COBIT"]),
        ("DEFINITION", "COBIT 2019 MEA02 / MEA03", "MEA02 = Managed System of Internal Control; MEA03 = Managed Compliance with External Requirements.", "Monitor-Evaluate-Assess", ["D1", "COBIT"]),
        ("DEFINITION", "Capability Maturity Model (CMMI Levels 0–5)", "0 Incomplete, 1 Initial, 2 Managed, 3 Defined, 4 Quantitative, 5 Optimizing — used to benchmark current vs. desired security capability.", "Level 5 not always target", ["D1", "CMMI"]),
        ("DEFINITION", "Conflict of Interest in CISO Reporting", "Impairment of independence when Security reports under IT Operations/Infrastructure, whose incentives favor rapid delivery and uptime over risk challenge.", "Report to CEO/CRO/GC/Board", ["D1", "reporting-line"]),
        ("DEFINITION", "Dotted-Line Reporting to Audit Committee", "Direct, unfiltered executive access for the CISO to brief the Board's Audit/Risk Committee without intermediate management censoring material risks.", "Unfiltered Board visibility", ["D1", "board"]),
        ("DEFINITION", "Strategic Alignment", "Ensuring information security objectives, architecture, and investments directly support corporate business goals and value streams.", "Core governance outcome", ["D1", "alignment"]),
        ("DEFINITION", "Value Delivery (Governance)", "Optimizing security investments so controls deliver promised risk reduction and business enablement on time and within budget.", "Value for money", ["D1", "value-delivery"]),
        ("DEFINITION", "Resource Optimization (Governance)", "Eliminating redundant tools/silos and allocating budget, staff, and architecture efficiently across highest-priority enterprise risks.", "Consolidate & optimize", ["D1", "resources"]),
        ("DEFINITION", "Assurance Process Integration", "Coordinating independent assurance providers (Internal Audit, External Audit, Compliance, Risk) to eliminate audit fatigue and blind spots.", "Combined assurance", ["D1", "assurance"]),
        ("DEFINITION", "Three Lines Model (IIA)", "1st Line: Business/IT Operations (own & manage risk); 2nd Line: Risk/Security/Compliance (oversight & guidance); 3rd Line: Internal Audit (independent assurance).", "Never mix 3rd line into 1st/2nd", ["D1", "three-lines"]),
        ("DEFINITION", "Unified Control Framework (UCF) / Harmonization", "Mapping overlapping regulations (HIPAA, PCI DSS, GDPR, DORA) to a single harmonized control baseline ('test once, comply with many').", "Eliminate audit fatigue", ["D1", "compliance"]),
        ("DEFINITION", "Jurisdictional Data Localization", "Statutory requirement mandating citizen or regulated data be stored/processed within specific national/regional borders.", "Law overrides corporate policy", ["D1", "jurisdiction"]),
        ("DEFINITION", "EU GDPR (General Data Protection Regulation)", "EU statutory privacy law governing personal data rights, lawful processing, Data Protection Officers (DPO), Art. 28 processors, and Art. 33 72-hour breach reporting.", "Global extraterritorial reach", ["D1", "GDPR"]),
        ("DEFINITION", "EU DORA (Digital Operational Resilience Act)", "EU financial sector regulation enforcing ICT risk governance, operational resilience testing, incident reporting, and critical third-party/concentration risk oversight.", "Financial operational resilience", ["D1", "DORA"]),
        ("DEFINITION", "US HIPAA (Health Insurance Portability & Accountability Act)", "US federal statute safeguarding Protected Health Information (PHI) across covered entities and business associates via Privacy, Security, and Breach Notification Rules.", "Healthcare PHI mandate", ["D1", "HIPAA"]),
        ("DEFINITION", "PCI DSS (Payment Card Industry Data Security Standard)", "Contractual global industry standard protecting cardholder data across any entity storing, processing, or transmitting payment cards.", "Contractual, not statutory law", ["D1", "PCI-DSS"]),
        ("DEFINITION", "Sarbanes-Oxley Act (SOX)", "US federal law mandating executive certification and strict IT General Controls (ITGCs) over financial reporting systems for public companies.", "Financial reporting controls", ["D1", "SOX"]),
        ("DEFINITION", "CCPA / CPRA (California Privacy)", "California statutory consumer privacy framework granting data access, deletion, opt-out rights, and statutory breach penalties.", "US state privacy baseline", ["D1", "CCPA"]),
        ("DEFINITION", "ISACA Code of Professional Ethics", "Mandatory professional code requiring CISMs to support standards, serve stakeholders diligently, maintain competence, protect confidentiality, and disclose conflicts transparently.", "Ethics > convenience", ["D1", "ethics"]),
        ("DEFINITION", "Organizational Culture Assessment", "Evaluating power distance, risk tolerance, communication norms, and regional privacy expectations before rolling out global security policies.", "Tailor rollout to culture", ["D1", "culture"]),
        ("DEFINITION", "Security Charter", "Executive-signed mandate formally defining the mission, scope, authority, independence, and responsibilities of the Information Security function.", "Establishes formal mandate", ["D1", "charter"]),
        ("DEFINITION", "Enterprise Architecture Principles", "Binding high-level rules (e.g., 'Single Enterprise IdP', 'Zero Trust Default', 'Data Residency by Design') guiding all technology investments.", "Reusable EA guardrails", ["D1", "2026-ECO", "EA"]),
        ("DEFINITION", "Architecture Building Blocks (ABBs) vs Solution Building Blocks (SBBs)", "In TOGAF, ABBs define vendor-neutral required capabilities; SBBs are concrete vendor/product implementations fulfilling those ABBs.", "Neutral capability vs product", ["D1", "2026-ECO", "TOGAF"]),
        ("DEFINITION", "Board Risk Appetite Statement", "Formal Board-approved articulation of the types and amounts of risk the enterprise is willing to accept while pursuing strategic goals.", "Strategic risk ceiling", ["D1", "risk-appetite"]),
        ("DEFINITION", "Legal Counsel Role in Security Governance", "Provides binding interpretation of statutory/regulatory mandates, contract liability, privacy obligations, and breach disclosure laws.", "ISM never practices law solo", ["D1", "legal"]),
        ("DEFINITION", "Privacy by Design (PbD)", "Embedding data minimization, purpose limitation, consent, and privacy controls into Enterprise & Application Architecture from initial concept.", "Proactive privacy architecture", ["D1", "privacy"]),
        ("DEFINITION", "M&A Pre-Acquisition Security Due Diligence", "Evaluating an acquisition target's cyber risks, regulatory liabilities, hidden breaches, and architecture compatibility BEFORE deal valuation/close.", "Uncover hidden cyber debt", ["D1", "M&A"]),
        ("DEFINITION", "Governance vs. Compliance", "Compliance meets minimum statutory/contractual checklists; Governance aligns holistic security risk with strategic business value beyond bare compliance.", "Compliant != Secure", ["D1", "compliance"]),
        ("ACRONYM", "EGIT", "Enterprise Governance of Information and Technology (core domain of COBIT 2019).", "COBIT 2019 umbrella", ["D1", "COBIT"]),
        ("ACRONYM", "EDM (COBIT 2019)", "Evaluate, Direct, Monitor — the Board-level Governance domain.", "Board governance verbs", ["D1", "COBIT"]),
        ("ACRONYM", "APO / BAI / DSS / MEA (COBIT 2019)", "Align-Plan-Organize | Build-Acquire-Implement | Deliver-Service-Support | Monitor-Evaluate-Assess (Management domains).", "4 management domains", ["D1", "COBIT"]),
        ("ACRONYM", "ARB", "Architecture Review Board — governance gate embedding security into Enterprise Architecture.", "2026 ECO D1 gatekeeper", ["D1", "2026-ECO"]),
        ("ACRONYM", "TOGAF", "The Open Group Architecture Framework (ADM + BDAT domains).", "Enterprise Architecture standard", ["D1", "2026-ECO"]),
        ("ACRONYM", "BDAT", "Business, Data, Application, Technology — the four TOGAF Enterprise Architecture domains.", "Business Drives All Tech", ["D1", "2026-ECO"]),
        ("ACRONYM", "ADM (TOGAF)", "Architecture Development Method — iterative lifecycle for building and governing Enterprise Architecture.", "Start security in Preliminary/Phase A", ["D1", "2026-ECO"]),
        ("ACRONYM", "ISMS", "Information Security Management System (certifiable under ISO/IEC 27001:2022).", "Plan-Do-Check-Act system", ["D1", "ISO27001"]),
        ("ACRONYM", "DPO", "Data Protection Officer — independent statutory privacy oversight role required under GDPR.", "Privacy governance partner", ["D1", "GDPR"]),
        ("ACRONYM", "CISO / ISM", "Chief Information Security Officer / Information Security Manager — executive leader translating strategy into security program execution.", "Advisor & program leader", ["D1", "roles"]),
        ("ACRONYM", "CRO", "Chief Risk Officer — enterprise risk executive overseeing ERM (an ideal independent reporting line for the CISO).", "ERM leader", ["D1", "roles"]),
        ("ACRONYM", "TCO", "Total Cost of Ownership — full multi-year acquisition, operational, and retirement cost.", "Business case input", ["D1", "finance"]),
        ("ACRONYM", "ROI / ROSI", "Return on Investment / Return on Security Investment.", "Business case financial metric", ["D1", "finance"]),
        ("ACRONYM", "NPV", "Net Present Value — time-value-of-money calculation comparing discounted future benefits to upfront capital outlay.", "Capital budgeting metric", ["D1", "finance"]),
        ("ACRONYM", "CMMI", "Capability Maturity Model Integration (Levels 0–5 used to benchmark process maturity).", "Maturity baseline", ["D1", "CMMI"]),
        ("CLOZE", "In the 2026 CISM Exam Content Outline, Domain 1 weight increased from 17% to {{18%}} with the formal addition of {{Enterprise Architecture}}.", "18% | Enterprise Architecture", "2026 ECO weight shift", ["D1", "2026-ECO"]),
        ("CLOZE", "In the IIA Three Lines Model, Information Security operates primarily in the {{2nd Line}}, while Internal Audit operates independently in the {{3rd Line}}.", "2nd Line | 3rd Line", "Independence boundary", ["D1", "three-lines"]),
        ("CLOZE", "A security strategy must be reviewed periodically (at least annually) AND immediately upon {{major changes in business strategy, architecture, regulations, or threats}}.", "major changes in business strategy, architecture, regulations, or threats", "Living strategic artifact", ["D1", "strategy"]),
        ("CLOZE", "When corporate policy conflicts with a stricter host-country data privacy statute, the organization MUST follow {{the stricter statutory law}}.", "the stricter statutory law", "Statute supersedes policy", ["D1", "jurisdiction"]),
        ("CLOZE", "Under NIST CSF 2.0, the overarching governance function added at the center of the framework is {{Govern (GV)}}.", "Govern (GV)", "CSF 2.0 core update", ["D1", "NIST-CSF"]),
        ("CLOZE", "Standardizing Enterprise Architecture building blocks reduces {{complexity and attack surface}} while optimizing {{total security spend}}.", "complexity and attack surface | total security spend", "Why EA matters to CISM", ["D1", "2026-ECO"]),
        ("CLOZE", "In COBIT 2019, stakeholder drivers cascade into Enterprise Goals -> Alignment Goals -> {{Governance and Management Objectives}}.", "Governance and Management Objectives", "COBIT Goals Cascade", ["D1", "COBIT"]),
        ("CLOZE", "An Information Security Steering Committee should be chaired/sponsored by {{Senior Management}} and include {{cross-functional business unit executives}}.", "Senior Management | cross-functional business unit executives", "Cross-enterprise consensus", ["D1", "steering-committee"]),
        ("SYNTAX", "COBIT Goals Cascade Formula", "Stakeholder Drivers -> Stakeholder Needs -> Enterprise Goals -> Alignment Goals -> Governance (EDM) & Management (APO/BAI/DSS/MEA) Objectives.", "Top-down value cascade", ["D1", "COBIT"]),
        ("SYNTAX", "Security Strategy Development Sequence", "1. Business Objectives & Risk Appetite -> 2. Target Desired State -> 3. Gap Analysis vs. Current State -> 4. Prioritized Roadmap & Business Case.", "Exact ISACA 4-step sequence", ["D1", "strategy"]),
        ("SYNTAX", "ROI / ROSI Formula", "ROSI = ((ALE_before − ALE_after) − Annual_Control_Cost) / Annual_Control_Cost × 100%.", "Security investment return", ["D1", "finance"]),
        ("SYNTAX", "TOGAF Security Integration Gate", "Preliminary Phase (Principles) -> Phase A (Vision & Risk Boundaries) -> Phase B-D (BDAT Security Designs) -> Phase G (Compliance Governance).", "Security embedded across ADM", ["D1", "2026-ECO"]),
        ("PROTOCOL_PORT", "GDPR Extraterritorial Scope Trigger", "Applies to ANY global organization offering goods/services to or monitoring behavior of individuals inside the EU/EEA (regardless of HQ location).", "Jurisdictional trigger", ["D1", "GDPR"]),
        ("PROTOCOL_PORT", "SOX Section 404 Governance Scope", "Requires management assessment and external auditor attestation over Internal Controls over Financial Reporting (ICFR) including ITGCs.", "Public company statutory rule", ["D1", "SOX"]),
        ("PROTOCOL_PORT", "PCI DSS Scope Reduction Mechanism", "Network segmentation + point-to-point encryption (P2PE) + tokenization isolating the Cardholder Data Environment (CDE).", "Architectural scope reduction", ["D1", "PCI-DSS"]),
    ]

    deck3_d2: list[tuple[str, str, str, str, list[str]]] = [
        ("DEFINITION", "Information Security Risk", "The potential that a given threat will exploit vulnerabilities of an asset or group of assets and thereby cause harm to the organization (Likelihood × Impact).", "Threat × Vulnerability × Impact", ["D2", "risk"]),
        ("DEFINITION", "Threat vs. Threat Agent (Actor)", "A Threat is any potential adverse event or circumstance (e.g., ransomware, flood); a Threat Agent is the entity/force carrying it out (nation-state, insider, nature).", "Event vs. Actor", ["D2", "threats"]),
        ("DEFINITION", "Vulnerability vs. Control Deficiency", "A vulnerability is a flaw/weakness in an asset; a control deficiency is a missing, poorly designed, or non-operating safeguard.", "Flaw vs. broken safeguard", ["D2", "vulnerabilities"]),
        ("DEFINITION", "Asset Valuation", "Determining an asset's full business worth—replacement cost, revenue generation, IP value, CIA sensitivity, regulatory fines, and reputational impact—set by the Asset Owner.", "Owner assigns value", ["D2", "valuation"]),
        ("DEFINITION", "Inherent Risk", "Raw level of risk before any security controls or risk treatments are applied.", "Pre-control risk", ["D2", "inherent-risk"]),
        ("DEFINITION", "Residual Risk", "Level of risk remaining AFTER security controls are implemented. Must be at or below risk appetite or formally accepted by Risk Owner.", "Post-control risk (never zero)", ["D2", "residual-risk"]),
        ("DEFINITION", "Secondary Risk", "A new risk introduced directly as a consequence of implementing a risk treatment or security control (e.g., blocking USB ports halting factory PLC updates).", "Risk caused by a control", ["D2", "secondary-risk"]),
        ("DEFINITION", "Risk Appetite", "Broad executive/Board statement of the total amount and type of risk the enterprise is willing to pursue or retain in achieving objectives.", "Strategic boundary", ["D2", "risk-appetite"]),
        ("DEFINITION", "Risk Tolerance", "Specific, measurable acceptable deviation/variance around risk appetite thresholds—monitored operationally via KRIs.", "Measurable variance band", ["D2", "risk-tolerance"]),
        ("DEFINITION", "Risk Capacity", "Absolute maximum amount of risk an organization can absorb before facing insolvency, regulatory shutdown, or existential failure.", "Hard survival ceiling", ["D2", "risk-capacity"]),
        ("DEFINITION", "Qualitative Risk Analysis", "Uses descriptive scales (High/Medium/Low, 1–5), scenarios, and expert consensus (Delphi). Fast; captures intangibles; subjective for ROI.", "Fast + intangibles", ["D2", "qualitative"]),
        ("DEFINITION", "Quantitative Risk Analysis", "Assigns objective monetary values and statistical frequencies (SLE, ALE, FAIR, Monte Carlo). Ideal for ROI; requires reliable data and time.", "Monetary + precise ROI", ["D2", "quantitative"]),
        ("DEFINITION", "Semi-Quantitative (Hybrid) Risk Analysis", "Uses qualitative triage first to screen critical risks, then applies quantitative monetary modeling to top exposures for capital budgeting.", "Best practical blend", ["D2", "hybrid"]),
        ("DEFINITION", "Delphi Method", "Anonymous, iterative expert-consensus estimation technique that eliminates groupthink and prevents senior executives from dominating risk estimates.", "Bias-free expert consensus", ["D2", "Delphi"]),
        ("DEFINITION", "FAIR (Factor Analysis of Information Risk)", "Quantitative cyber risk taxonomy modeling Loss Event Frequency (LEF) × Loss Magnitude (LM) via probabilistic distributions (e.g., Monte Carlo).", "Quantitative cyber risk standard", ["D2", "FAIR"]),
        ("DEFINITION", "Monte Carlo Simulation", "Computational technique running thousands of randomized iterations over probability ranges to produce risk-loss exceedance curves.", "Probabilistic quantitative modeling", ["D2", "quantitative"]),
        ("DEFINITION", "Asset Value (AV)", "Total financial worth of an information asset assigned by the business owner.", "Input to SLE", ["D2", "formulas"]),
        ("DEFINITION", "Exposure Factor (EF)", "Percentage (0%–100%) of an asset's value expected to be lost from a single occurrence of a specific threat.", "Percentage loss per hit", ["D2", "formulas"]),
        ("DEFINITION", "Single Loss Expectancy (SLE)", "Expected monetary loss from a single occurrence of a threat event (`SLE = AV × EF`).", "Cost of ONE hit", ["D2", "formulas"]),
        ("DEFINITION", "Annualized Rate of Occurrence (ARO)", "Estimated frequency per year a threat event is expected to happen (e.g., once every 5 years = `0.20`; twice/year = `2.0`).", "Hits per year", ["D2", "formulas"]),
        ("DEFINITION", "Annualized Loss Expectancy (ALE)", "Expected yearly monetary loss from a risk scenario (`ALE = SLE × ARO`).", "Annualized dollar risk", ["D2", "formulas"]),
        ("DEFINITION", "Annual Cost of Safeguard (ACS)", "Total annualized expenditure to acquire, operate, and maintain a security control.", "Compare against ALE reduction", ["D2", "formulas"]),
        ("DEFINITION", "Safeguard Net Value (Cost-Benefit)", "Annual net monetary benefit: `(ALE_before − ALE_after) − ACS`. Control is financially justified when > $0.", "Must beat ACS", ["D2", "formulas"]),
        ("DEFINITION", "Risk Mitigation (Reduction)", "Implementing administrative, technical, or physical controls to reduce likelihood and/or impact within risk appetite.", "Controls reduce risk", ["D2", "treatment"]),
        ("DEFINITION", "Risk Avoidance (Termination)", "Discontinuing the business activity, retiring a legacy app, or exiting a risky market when cost/risk exceeds value.", "Stop the risky activity", ["D2", "treatment"]),
        ("DEFINITION", "Risk Transference (Sharing)", "Shifting financial impact to a third party via cyber insurance, contractual indemnification, or outsourcing (NEVER transfers accountability).", "Share financial burden only", ["D2", "treatment"]),
        ("DEFINITION", "Risk Acceptance (Retention)", "Formal, documented, time-bound, periodically reviewed decision by the accountable Risk Owner to retain residual risk.", "Formal + time-bound + signed", ["D2", "treatment"]),
        ("DEFINITION", "Risk Register", "Central authoritative repository tracking risk ID, description, Risk Owner, inherent/residual score, treatment plan, due date, and review cadence.", "Single source of risk truth", ["D2", "risk-register"]),
        ("DEFINITION", "Risk Owner", "Senior Business Executive possessing accountability, decision authority, and budget to treat or formally accept a specific business risk.", "NEVER the ISM/CISO", ["D2", "risk-owner"]),
        ("DEFINITION", "Control Owner", "Individual/manager responsible for designing, operating, maintaining, and evidencing a specific security safeguard.", "Operates the control", ["D2", "control-owner"]),
        ("DEFINITION", "Risk Aggregation", "Accumulation of multiple individually Low/Medium risks on a shared asset or dependency that collectively breach enterprise risk appetite.", "Sum exceeds appetite", ["D2", "aggregation"]),
        ("DEFINITION", "Risk Propagation (Cascading Risk)", "Chain-reaction failure where compromise or outage of one interconnected system/vendor triggers failures across downstream processes.", "Domino effect", ["D2", "propagation"]),
        ("DEFINITION", "Key Risk Indicator (KRI)", "Leading early-warning metric calibrated with thresholds signaling that risk exposure is trending toward unacceptable tolerance.", "Leading danger signal", ["D2", "KRI"]),
        ("DEFINITION", "Key Performance Indicator (KPI)", "Operational metric measuring how efficiently or effectively a security process or control is performing (e.g., MTTP, MTTR).", "Process efficiency", ["D2", "KPI"]),
        ("DEFINITION", "Key Goal Indicator (KGI)", "Lagging outcome metric confirming whether a strategic business or security objective was achieved (e.g., zero material audit findings).", "Lagging goal check", ["D2", "KGI"]),
        ("DEFINITION", "Enterprise Risk Management (ERM)", "Holistic corporate risk governance framework (COSO ERM / ISO 31000) integrating cyber, financial, strategic, and operational risks.", "Common executive risk language", ["D2", "ERM"]),
        ("DEFINITION", "Threat Intelligence (CTI)", "Actionable, evidence-based context on threat actors, TTPs, and active exploitation (e.g., CISA KEV, MITRE ATT&CK) refining risk likelihood.", "Sharpens likelihood estimates", ["D2", "CTI"]),
        ("DEFINITION", "Control Design Effectiveness", "Whether a control, if operated as written, is structurally capable of mitigating the target risk.", "Works on paper?", ["D2", "controls"]),
        ("DEFINITION", "Control Operating Effectiveness", "Whether a properly designed control actually runs consistently over time in live operations.", "Works in reality?", ["D2", "controls"]),
        ("DEFINITION", "Risk-Based Vulnerability Management (RBVM)", "Prioritizing patching by combining asset business criticality, internet exposure, active exploitation (KEV), and compensating controls—not raw CVSS.", "Business risk > raw CVSS", ["D2", "RBVM"]),
        ("DEFINITION", "Shadow AI Risk", "Unauthorized employee upload of confidential IP/PII into public consumer generative AI tools that may retain or train on prompt data.", "Emerging 2026 threat", ["D2", "AI-risk"]),
        ("DEFINITION", "Software Bill of Materials (SBOM)", "Machine-readable inventory of all open-source and third-party software components/libraries inside an application enabling rapid supply-chain risk triage.", "Supply-chain transparency", ["D2", "SBOM"]),
        ("DEFINITION", "Supply-Chain Dependency Poisoning", "Emerging threat where attackers inject malicious code into upstream open-source packages, build pipelines, or vendor software updates.", "High-impact emerging threat", ["D2", "supply-chain"]),
        ("DEFINITION", "Deepfake Executive Impersonation (BEC 2.0)", "AI-synthesized voice/video spoofing executives to bypass verbal wire-transfer checks (mitigated by out-of-band multi-party verification).", "Emerging social engineering", ["D2", "emerging-threats"]),
        ("DEFINITION", "Harvest-Now, Decrypt-Later (Quantum Threat)", "Adversaries capturing long-lived encrypted confidential data today to decrypt once cryptographically relevant quantum computers mature (mitigate via crypto-agility/PQC).", "Long-horizon emerging risk", ["D2", "quantum"]),
        ("DEFINITION", "Risk Profile", "Overall snapshot of an enterprise's current exposure across all threat scenarios, control maturity, and residual risks compared to risk appetite.", "Enterprise risk posture", ["D2", "risk-profile"]),
        ("DEFINITION", "Risk Velocity", "Speed at which a risk event impacts the enterprise after occurring (e.g., automated ransomware has extreme velocity vs. slow compliance drift).", "Speed to impact", ["D2", "velocity"]),
        ("DEFINITION", "Control Gap Analysis", "Comparing existing safeguards against required risk-treatment controls to identify missing or deficient protections.", "Identify control deficiencies", ["D2", "gap"]),
        ("DEFINITION", "Continuous Risk Monitoring", "Ongoing telemetry, KRI alerting, and event-driven reassessment ensuring risk decisions stay accurate as threats and architecture change.", "Dynamic, not once-a-year", ["D2", "monitoring"]),
        ("DEFINITION", "Risk Communication & Reporting", "Tailoring risk register summaries, KRI trends, and residual exposures into clear business terms for Board, Steering Committee, and Risk Owners.", "Actionable executive insight", ["D2", "reporting"]),
        ("SYNTAX", "Single Loss Expectancy (SLE) Formula", "SLE = Asset Value (AV) × Exposure Factor (EF)", "AV × EF", ["D2", "math"]),
        ("SYNTAX", "Annualized Loss Expectancy (ALE) Formula", "ALE = SLE × ARO = AV × EF × ARO", "SLE × ARO", ["D2", "math"]),
        ("SYNTAX", "ARO Conversion ('Once every N years')", "ARO = 1 / N (e.g., once every 4 years = 0.25; once every 20 years = 0.05; twice per year = 2.0).", "Watch 1/N carefully!", ["D2", "math"]),
        ("SYNTAX", "Annual Net Safeguard Benefit Formula", "Net Benefit = (ALE_before − ALE_after) − Annual Cost of Safeguard (ACS). Implement if > $0.", "Risk reduction minus ACS", ["D2", "math"]),
        ("SYNTAX", "Worked Risk Math: AV=$1M, EF=30%, ARO=0.5", "SLE = $1,000,000 × 0.30 = $300,000; ALE = $300,000 × 0.5 = $150,000/yr.", "Practice drill", ["D2", "math"]),
        ("SYNTAX", "Worked Risk Math: AV=$500k, EF=40%, once every 5 yrs", "ARO = 1/5 = 0.20; SLE = $500k × 0.40 = $200k; ALE = $200k × 0.20 = $40,000/yr.", "Practice drill", ["D2", "math"]),
        ("SYNTAX", "Worked Safeguard Check: ALE drops $200k->$50k, ACS=$120k", "Risk reduction = $150k/yr; Net Benefit = $150k − $120k = +$30k/yr -> Cost-effective!", "Compare to reduction, not ALE_after", ["D2", "math"]),
        ("SYNTAX", "Worked Safeguard Check: ALE drops $100k->$40k, ACS=$80k", "Risk reduction = $60k/yr; Net Benefit = $60k − $80k = -$20k/yr -> NOT cost-effective (unless legally mandated).", "Reject overpriced control", ["D2", "math"]),
        ("SYNTAX", "ISACA Risk Lifecycle Sequence", "1. Risk Identification -> 2. Risk Analysis & Evaluation -> 3. Risk Treatment (MATA) -> 4. Continuous Monitoring & Reporting.", "4-step risk lifecycle", ["D2", "lifecycle"]),
        ("ACRONYM", "AV / EF / SLE / ARO / ALE / ACS", "Asset Value | Exposure Factor | Single Loss Expectancy | Annualized Rate of Occurrence | Annualized Loss Expectancy | Annual Cost of Safeguard.", "6 core risk math variables", ["D2", "acronyms"]),
        ("ACRONYM", "KRI / KPI / KGI", "Key Risk Indicator (leading) | Key Performance Indicator (process) | Key Goal Indicator (lagging outcome).", "Metrics triad", ["D2", "metrics"]),
        ("ACRONYM", "ERM", "Enterprise Risk Management — unified risk governance across cyber, financial, legal, and operational domains.", "Enterprise-wide risk", ["D2", "ERM"]),
        ("ACRONYM", "FAIR", "Factor Analysis of Information Risk — quantitative probabilistic cyber risk model.", "Quantitative framework", ["D2", "FAIR"]),
        ("ACRONYM", "KEV (CISA)", "Known Exploited Vulnerabilities catalog — tracks CVEs under active real-world exploitation for risk-based patching.", "Exploitability signal", ["D2", "RBVM"]),
        ("ACRONYM", "CVSS", "Common Vulnerability Scoring System — technical severity score that lacks business asset context on its own.", "Never use CVSS alone", ["D2", "CVSS"]),
        ("ACRONYM", "SBOM", "Software Bill of Materials — structured inventory of software components and dependencies.", "Software supply chain", ["D2", "SBOM"]),
        ("ACRONYM", "MATA", "Mitigate, Avoid, Transfer, Accept — the four canonical risk treatment options.", "4 risk treatments", ["D2", "treatment"]),
        ("CLOZE", "A KRI is a {{leading}} indicator that warns leadership BEFORE {{risk tolerance}} is breached.", "leading | risk tolerance", "Proactive warning", ["D2", "KRI"]),
        ("CLOZE", "Risk {{Appetite}} is the broad strategic willingness to accept risk; Risk {{Tolerance}} is the measurable acceptable deviation.", "Appetite | Tolerance", "Appetite vs Tolerance", ["D2", "risk-appetite"]),
        ("CLOZE", "When historical breach loss statistics are unavailable for emerging technology, {{Qualitative}} risk analysis is preferred over pure {{Quantitative}} modeling.", "Qualitative | Quantitative", "Avoid garbage-in math", ["D2", "qualitative"]),
        ("CLOZE", "An acceptable risk waiver must NEVER be permanent—it requires an {{expiration date}}, periodic review, and reassessment upon {{major environmental changes}}.", "expiration date | major environmental changes", "Time-bound governance", ["D2", "acceptance"]),
        ("CLOZE", "If a policy mandates quarterly access reviews but IT skipped them for 9 months, this is an {{Operating Effectiveness}} control deficiency.", "Operating Effectiveness", "Design ok, execution broken", ["D2", "deficiency"]),
        ("CLOZE", "Integrating security risk management into {{Enterprise Risk Management (ERM)}} allows executives to compare cyber risk directly with financial and operational risks.", "Enterprise Risk Management (ERM)", "Common risk language", ["D2", "ERM"]),
        ("CLOZE", "A control costing more than ALE reduction should still be implemented ONLY if required by {{law/regulation}} or to protect {{human life/safety}}.", "law/regulation | human life/safety", "2 mandatory exceptions", ["D2", "cost-benefit"]),
        ("CLOZE", "Multiple 'Low' risks sharing a single identity provider can combine via {{Risk Aggregation}} to breach enterprise risk appetite.", "Risk Aggregation", "Shared SPOF accumulation", ["D2", "aggregation"]),
        ("CLOZE", "The {{Delphi Method}} gathers anonymous, iterative expert risk estimates to eliminate {{groupthink and executive dominance}}.", "Delphi Method | groupthink and executive dominance", "Unbiased consensus", ["D2", "Delphi"]),
        ("CLOZE", "Never delete a mitigated risk from the {{Risk Register}}; instead, verify operating effectiveness and record the updated {{Residual Risk}}.", "Risk Register | Residual Risk", "Retain audit trail", ["D2", "risk-register"]),
        ("PROTOCOL_PORT", "KRI Threshold Trigger Zones (RAG)", "Green = Within Tolerance | Amber = Approaching Limit (Monitor/Plan) | Red = Breached Tolerance (Mandatory Executive Escalation & Remediation).", "Actionable KRI bands", ["D2", "KRI"]),
        ("PROTOCOL_PORT", "Risk Acceptance Escalation Rule", "Within BU Delegated Threshold -> Business Risk Owner signs | Exceeding Executive Threshold -> Escalate to Board Risk Committee.", "Authority tiers", ["D2", "risk-owner"]),
        ("PROTOCOL_PORT", "NIST SP 800-30r1 Core Scope", "Guide for Conducting Risk Assessments — defines threat sources, threat events, vulnerabilities, predisposing conditions, likelihood, and impact.", "Authoritative risk standard", ["D2", "NIST"]),
    ]

    return (
        _make_deck_cards("CISM-FC-M", "D1", "ISACA Golden Mindset & Triggers", deck1_mindset)
        + _make_deck_cards("CISM-FC-D1", "D1", "D1 Governance & Enterprise Arch", deck2_d1)
        + _make_deck_cards("CISM-FC-D2", "D2", "D2 Risk Math & Ownership", deck3_d2)
    )



def _build_flashcards_part2() -> list[dict[str, Any]]:
    """Decks 4–5 (180 unique FSRS flashcards: D3 Sec Program & Sec Arch + D4 Incident & BIA/BCP/DRP)."""
    deck4_d3: list[tuple[str, str, str, str, list[str]]] = [
        ("DEFINITION", "Information Security Program", "Operational execution of the information security strategy across people, processes, architecture, controls, vendors, and metrics to protect enterprise assets.", "Turns strategy into action", ["D3", "program"]),
        ("DEFINITION", "Information Security Program Charter", "Senior-management-approved document granting formal scope, mandate, authority, budget governance, and sponsorship to the ISM.", "Formal program mandate", ["D3", "charter"]),
        ("DEFINITION", "Information Security Architecture [2026 ECO D3]", "Cohesive, reusable blueprint translating business protection requirements and Enterprise Architecture into layered, standardized security controls across the enterprise.", "2026 D3 elevation", ["D3", "2026-ECO", "sec-arch"]),
        ("DEFINITION", "SABSA (Sherwood Applied Business Security Architecture)", "Business-driven 6-layer security architecture framework ensuring complete vertical traceability from business attributes down to operational controls.", "Top-down business traceability", ["D3", "2026-ECO", "SABSA"]),
        ("DEFINITION", "SABSA Layer 1: Contextual Security Architecture", "Business View — identifies business assets, drivers, risks, organizational relationships, and compliance boundaries.", "Layer 1 (Business)", ["D3", "2026-ECO", "SABSA"]),
        ("DEFINITION", "SABSA Layer 2: Conceptual Security Architecture", "Architect's View — defines SABSA Business Attributes, control objectives, trust models, and security domain policies.", "Layer 2 (Architect)", ["D3", "2026-ECO", "SABSA"]),
        ("DEFINITION", "SABSA Layer 3: Logical Security Architecture", "Designer's View — specifies vendor-neutral security services (IAM, PKI, encryption, segmentation, logging) and entity schemas.", "Layer 3 (Designer)", ["D3", "2026-ECO", "SABSA"]),
        ("DEFINITION", "SABSA Layer 4: Physical Security Architecture", "Builder's View — translates logical services into concrete platforms, cryptographic algorithms, cloud constructs, and network mechanisms.", "Layer 4 (Builder)", ["D3", "2026-ECO", "SABSA"]),
        ("DEFINITION", "SABSA Layer 5: Component Security Architecture", "Tradesman's View — selects specific vendor products, HSM hardware, SDKs, standards, and tool implementations.", "Layer 5 (Products)", ["D3", "2026-ECO", "SABSA"]),
        ("DEFINITION", "SABSA Layer 6: Operational Security Architecture", "Service Manager's View — governs day-to-day security operations, SOC monitoring, change management, patching, and assurance.", "Layer 6 (Operations)", ["D3", "2026-ECO", "SABSA"]),
        ("DEFINITION", "Zero Trust Architecture (NIST SP 800-207) [2026 ECO]", "Security architecture model eliminating implicit network-location trust; enforces continuous per-session verification, least privilege, and microsegmentation.", "Never trust, always verify", ["D3", "2026-ECO", "zero-trust"]),
        ("DEFINITION", "Zero Trust Policy Engine (PE)", "Core NIST SP 800-207 brain evaluating identity, device health, and threat intelligence via trust algorithms to grant, deny, or revoke resource access.", "PE = Decides", ["D3", "2026-ECO", "zero-trust"]),
        ("DEFINITION", "Zero Trust Policy Administrator (PA)", "Control-plane broker establishing or tearing down communication paths between subject and resource according to Policy Engine decisions.", "PA = Brokers session", ["D3", "2026-ECO", "zero-trust"]),
        ("DEFINITION", "Zero Trust Policy Enforcement Point (PEP)", "Data-plane gatekeeper enabling, monitoring, and terminating connections between subjects and enterprise resources.", "PEP = Enforces gate", ["D3", "2026-ECO", "zero-trust"]),
        ("DEFINITION", "Security Reference Architecture (Cloud Landing Zones)", "Pre-built, repeatable, hardened infrastructure-as-code blueprints embedding IAM guardrails, encryption, egress controls, and immutable logging.", "Paved secure path at scale", ["D3", "2026-ECO", "sec-arch"]),
        ("DEFINITION", "Defense-in-Depth", "Layering independent, complementary controls across identity, endpoint, network, application, and data tiers so no single failure causes total breach.", "No single point of failure", ["D3", "2026-ECO", "defense-in-depth"]),
        ("DEFINITION", "Information Security Policy", "High-level, mandatory, technology-agnostic statement of Senior Management's strategic security expectations; updated infrequently.", "Broad mandatory intent", ["D3", "policy"]),
        ("DEFINITION", "Information Security Standard", "Mandatory, specific, measurable technical or operational requirement enforcing a Policy (e.g., AES-256, TLS 1.3, 14-char passphrases).", "Specific mandatory baseline", ["D3", "standard"]),
        ("DEFINITION", "Standard Operating Procedure (SOP / Procedure)", "Mandatory, detailed step-by-step operational instructions showing staff exactly how to execute tasks compliant with Policies and Standards.", "Step-by-step mandatory how-to", ["D3", "procedure"]),
        ("DEFINITION", "Security Guideline", "Optional, advisory best-practice recommendation offering flexibility when no strict mandatory standard applies.", "ONLY optional tier in PSPG", ["D3", "guideline"]),
        ("DEFINITION", "Acceptable Use Policy (AUP)", "Mandatory policy defining permitted and prohibited employee/contractor usage of corporate IT assets, networks, email, and AI tools.", "Employee behavioral baseline", ["D3", "AUP"]),
        ("DEFINITION", "Policy Exception (Waiver) Governance", "Formal approval workflow requiring business justification, risk assessment, compensating controls, expiration date, and Risk Owner sign-off.", "Never verbal or permanent", ["D3", "exception"]),
        ("DEFINITION", "Information Asset Classification", "Categorizing data (Public, Internal, Confidential, Restricted) to apply commensurate, cost-effective safeguards across the full data lifecycle.", "Right-sized protection", ["D3", "classification"]),
        ("DEFINITION", "Data Lifecycle Stages", "Create -> Store -> Use -> Share/Transmit -> Archive -> Destroy/Sanitize (controls must cover every stage).", "Cradle-to-grave protection", ["D3", "data-lifecycle"]),
        ("DEFINITION", "Data Owner vs. Data Custodian", "Data Owner (Business Leader) sets classification, access rules, and retention; Data Custodian (IT/DBA) implements technical safeguards and backups.", "Business decides; IT operates", ["D3", "roles"]),
        ("DEFINITION", "Preventive Control", "Safeguard designed to stop an unauthorized event or error BEFORE it occurs (MFA, RBAC, firewall deny, biometric mantrap, SoD).", "Stop before it happens", ["D3", "controls"]),
        ("DEFINITION", "Detective Control", "Safeguard identifying an event DURING or AFTER occurrence (SIEM, IDS, EDR alerts, audit logs, CCTV, reconciliations).", "Spot it when/after it happens", ["D3", "controls"]),
        ("DEFINITION", "Corrective Control", "Safeguard restoring systems or fixing flaws after detection (patching, automated account disablement, backup restore, fire suppression).", "Fix and restore", ["D3", "controls"]),
        ("DEFINITION", "Deterrent Control", "Safeguard discouraging potential attackers or insiders from attempting violations (login warning banners, visible guards, sanctions policy).", "Discourage attempt", ["D3", "controls"]),
        ("DEFINITION", "Compensating Control", "Alternative control offsetting a primary control that is technically or operationally infeasible (e.g., WAF + VLAN isolation on unpatchable legacy device).", "Bridge infeasible primary control", ["D3", "controls"]),
        ("DEFINITION", "Administrative vs. Technical vs. Physical Controls", "Administrative = policies/training/SoD; Technical = MFA/encryption/SIEM; Physical = fences/mantraps/CCTV/HVAC.", "Three control natures", ["D3", "controls"]),
        ("DEFINITION", "Separation of Duties (SoD)", "Preventive administrative control splitting critical tasks across two or more individuals so no single person can commit and conceal fraud.", "Prevents unilateral fraud", ["D3", "SoD"]),
        ("DEFINITION", "Least Privilege Principle", "Granting users, services, and APIs only the bare minimum permissions strictly needed to perform authorized tasks (just-in-time/just-enough).", "Minimize blast radius", ["D3", "IAM"]),
        ("DEFINITION", "Privilege Creep", "Gradual accumulation of excessive permissions when employees change roles or projects without revoking old entitlements.", "Fix via HR JML + recertification", ["D3", "IAM"]),
        ("DEFINITION", "Joiner-Mover-Leaver (JML) Lifecycle", "Automated IAM provisioning, role transfer update, and immediate offboarding synchronized with authoritative HR/Procurement records.", "Eliminates orphaned accounts", ["D3", "IAM"]),
        ("DEFINITION", "Role-Based Access Control (RBAC) vs. ABAC", "RBAC assigns permissions by job role; ABAC (Attribute-Based) evaluates dynamic attributes (user, device health, location, resource sensitivity, time).", "ABAC powers Zero Trust", ["D3", "IAM"]),
        ("DEFINITION", "Privileged Access Management (PAM)", "Vaulting, session recording, credential rotation, and just-in-time (JIT) elevation for high-risk administrator accounts.", "Protects crown-jewel keys", ["D3", "PAM"]),
        ("DEFINITION", "Data Loss Prevention (DLP)", "Detective/preventive controls monitoring and blocking unauthorized exfiltration of classified data across endpoints, email, and cloud—deployed in monitor mode first.", "Classify + monitor before block", ["D3", "DLP"]),
        ("DEFINITION", "Data Masking / Tokenization / Synthetic Data", "Techniques removing real sensitive PII/PCI values from non-production/analytics environments while preserving schema utility.", "Never use live PII in test", ["D3", "data-protection"]),
        ("DEFINITION", "NIST SP 800-88 Sanitization (Clear / Purge / Destroy)", "Clear = logical overwrite; Purge = cryptographic erase/degauss; Destroy = physical shredding/incineration (with Certificate of Destruction).", "Match highest data class ever stored", ["D3", "sanitization"]),
        ("DEFINITION", "Secure SDLC / DevSecOps (Shift-Left)", "Embedding security architecture review, threat modeling, SAST, DAST, SCA, and IaC scanning early across development to fix flaws cheaply.", "Early fix = 10-100x cheaper", ["D3", "SDLC"]),
        ("DEFINITION", "PMO Stage-Gate Security Integration", "Requiring formal security architecture sign-off at project initiation/design gates before capital funds or release approvals advance.", "Prevents shadow launches", ["D3", "PMO"]),
        ("DEFINITION", "Change Management & Emergency Changes", "Governing production changes via impact assessment, testing, CAB approval, and rollback—emergency changes still require authorized approval and retroactive CAB review.", "Never skip post-change review", ["D3", "change-mgmt"]),
        ("DEFINITION", "Configuration Management & Hardening Baselines", "Maintaining standardized secure baselines (e.g., CIS Benchmarks) with continuous drift detection to eliminate default insecure settings.", "Stop configuration drift", ["D3", "hardening"]),
        ("DEFINITION", "Cloud Shared Responsibility Model (IaaS / PaaS / SaaS)", "Cloud provider secures OF the cloud (physical/hardware); customer ALWAYS retains responsibility for Data, Identity/Access, Configuration, and Compliance.", "Data & IAM always yours", ["D3", "cloud"]),
        ("DEFINITION", "BYOD Governance & MAM Containerization", "Mobile Application Management (MAM) isolates and selectively wipes corporate data on personal devices while respecting employee personal privacy.", "Selective wipe > full personal wipe", ["D3", "BYOD"]),
        ("DEFINITION", "Role-Based Security Awareness & Training", "Continuous, tailored education aligned to job threats (BEC for execs, OWASP for devs, wire fraud for finance) measured by behavioral improvement.", "Behavior change > completion %", ["D3", "awareness"]),
        ("DEFINITION", "Penetration Testing vs. Red Teaming vs. BAS", "Pen Test = point-in-time vulnerability exploitation; Red Team = stealthy full-scope adversary emulation testing SOC detection; BAS = automated continuous control validation.", "Verify operating effectiveness", ["D3", "testing"]),
        ("DEFINITION", "Third-Party Risk Management (TPRM) Lifecycle", "Five stages: Pre-Contract Due Diligence -> Contracting/SLAs -> Onboarding -> Continuous Monitoring -> Offboarding/Exit Strategy.", "Full vendor lifecycle", ["D3", "TPRM"]),
        ("DEFINITION", "SOC 1 vs. SOC 2 (Type I vs. Type II)", "SOC 1 covers financial reporting (ICFR); SOC 2 covers Trust Services Criteria (Security/Availability/Confidentiality/etc.). Type I = snapshot design; Type II = operating effectiveness over 6–12 months.", "Always prefer SOC 2 Type II", ["D3", "SOC2"]),
        ("DEFINITION", "Complementary User Entity Controls (CUECs)", "Controls listed inside a vendor's SOC 2 report that YOU (the customer) must implement for the vendor's control environment to achieve its objectives.", "Read CUECs inside SOC 2!", ["D3", "SOC2"]),
        ("DEFINITION", "Right-to-Audit Contractual Clause", "Legal provision granting the contracting enterprise (or its independent auditor) authority to inspect vendor security controls and compliance evidence.", "Embed BEFORE contract signing", ["D3", "TPRM"]),
        ("DEFINITION", "Fourth-Party / Nth-Party Flow-Down Clauses", "Contractual mandate requiring Tier-1 vendors to disclose sub-processors, get prior approval, and bind subcontractors to equal or stricter security controls.", "Govern supply-chain depth", ["D3", "nth-party"]),
        ("DEFINITION", "Vendor Concentration Risk", "Systemic vulnerability arising when multiple critical business processes or SaaS vendors depend on a single shared fourth-party cloud region, CDN, or library.", "Hidden shared SPOF", ["D3", "concentration"]),
        ("DEFINITION", "Vendor Exit Strategy", "Pre-contracted operational and legal plan ensuring data portability, transition assistance, credential revocation, and certified data destruction upon termination.", "Prevent vendor lock-in", ["D3", "exit-strategy"]),
        ("DEFINITION", "Service Level Agreement (SLA) Security Clauses", "Measurable contractual commitments covering uptime, patch timelines, incident response speed, and breach notification windows (e.g., <= 24 hours).", "Enforceable metrics + remedies", ["D3", "SLA"]),
        ("DEFINITION", "Zero-Based Budgeting (ZBB)", "Budgeting method requiring every security expense and tool renewal to be justified afresh from zero based on current risk reduction and value.", "Eliminates security shelfware", ["D3", "budget"]),
        ("DEFINITION", "Security Tool Rationalization", "Consolidating redundant, siloed departmental security products into shared architectural enterprise capabilities to cut TCO and improve visibility.", "Optimize program resources", ["D3", "resources"]),
        ("DEFINITION", "Security Balanced Scorecard", "Executive performance framework tracking four balanced dimensions: Financial/Value, Stakeholder, Internal Process, and Learning/Growth.", "Holistic program reporting", ["D3", "scorecard"]),
        ("DEFINITION", "ISO/IEC 27001 Statement of Applicability (SoA)", "Mandatory ISMS document listing all 93 Annex A controls, whether each is included or excluded, risk-based justification, and implementation status.", "Links Risk Treatment to Annex A", ["D3", "ISO27001"]),
        ("DEFINITION", "ISO/IEC 27002:2022 Control Themes", "Four control themes replacing older 14 domains: Organizational (37), People (8), Physical (14), and Technological (34) = 93 controls total.", "93 controls across 4 themes", ["D3", "ISO27002"]),
        ("DEFINITION", "Managed Security Service Provider (MSSP) / MDR", "Outsourced 24×7 monitoring/detection capability—requires clear SLAs, due diligence, and retained internal governance oversight.", "Outsource ops, retain oversight", ["D3", "MSSP"]),
        ("DEFINITION", "Certificate of Destruction", "Signed, auditable attestation from a vendor or disposal partner certifying media/data sanitization per NIST SP 800-88 standards.", "Audit proof of data disposal", ["D3", "sanitization"]),
        ("DEFINITION", "Non-Repudiation", "Cryptographic assurance (via digital signatures/PKI and immutable audit logs) that a sender/actor cannot falsely deny executing a transaction.", "Digital signatures + immutable logs", ["D3", "crypto"]),
        ("DEFINITION", "Hardware Security Module (HSM)", "Tamper-resistant physical cryptographic appliance safeguarding root keys and high-assurance signing/encryption operations.", "High-assurance key protection", ["D3", "crypto"]),
        ("DEFINITION", "Microsegmentation", "Granular Zero Trust network/workload isolation restricting east-west traffic between applications to block attacker lateral movement.", "Limits breach blast radius", ["D3", "2026-ECO", "zero-trust"]),
        ("DEFINITION", "M&A Security Architecture Quarantine", "Keeping an acquired company's network segmented from the parent corporate backbone until threat hunting, risk assessment, and architecture alignment complete.", "Never peer blindly on Day 1", ["D3", "2026-ECO", "M&A"]),
        ("ACRONYM", "SABSA", "Sherwood Applied Business Security Architecture (6 layers: Contextual, Conceptual, Logical, Physical, Component, Operational).", "2026 D3 core framework", ["D3", "2026-ECO"]),
        ("ACRONYM", "ZTA (NIST SP 800-207)", "Zero Trust Architecture (Policy Engine, Policy Administrator, Policy Enforcement Point).", "2026 D3 core architecture", ["D3", "2026-ECO"]),
        ("ACRONYM", "PE / PA / PEP", "Policy Engine (decides) | Policy Administrator (brokers) | Policy Enforcement Point (enforces).", "Zero Trust logical triad", ["D3", "2026-ECO"]),
        ("ACRONYM", "SoA (ISO 27001)", "Statement of Applicability — risk-justified catalog of Annex A control inclusions/exclusions.", "ISO 27001 Clause 6.1.3(d)", ["D3", "ISO27001"]),
        ("ACRONYM", "TPRM", "Third-Party Risk Management — governing vendors, fourth parties, and nth-party supply chains.", "Vendor risk lifecycle", ["D3", "TPRM"]),
        ("ACRONYM", "CUEC", "Complementary User Entity Control — customer-side safeguards required inside a vendor's SOC 2 report.", "Don't ignore SOC 2 CUECs", ["D3", "SOC2"]),
        ("ACRONYM", "SoD", "Separation of Duties — splitting sensitive workflow steps to prevent unilateral fraud.", "Compensate via review if small team", ["D3", "SoD"]),
        ("ACRONYM", "RBAC / ABAC / PAM", "Role-Based Access Control | Attribute-Based Access Control | Privileged Access Management.", "IAM pillars", ["D3", "IAM"]),
        ("ACRONYM", "DLP / CASB / MAM", "Data Loss Prevention | Cloud Access Security Broker | Mobile Application Management.", "Data & endpoint governance", ["D3", "DLP"]),
        ("ACRONYM", "SAST / DAST / SCA", "Static Application Security Testing | Dynamic AST | Software Composition Analysis (open-source dependencies).", "DevSecOps pipeline gates", ["D3", "SDLC"]),
        ("ACRONYM", "BAS", "Breach and Attack Simulation — automated continuous adversarial validation of security control operating effectiveness.", "Continuous control testing", ["D3", "testing"]),
        ("ACRONYM", "ZBB", "Zero-Based Budgeting — justifying every program budget line item fresh from zero each fiscal cycle.", "Prevents shelfware auto-renewal", ["D3", "budget"]),
        ("CLOZE", "In the 2026 CISM ECO, Domain 3 retains {{33%}} weight and explicitly elevates {{Information Security Architecture}}.", "33% | Information Security Architecture", "Largest CISM domain", ["D3", "2026-ECO"]),
        ("CLOZE", "In SABSA, the {{Logical}} Security Architecture layer defines vendor-neutral security services bridging {{Conceptual}} attributes and {{Physical}} builds.", "Logical | Conceptual | Physical", "Layer 3 bridges 2 and 4", ["D3", "2026-ECO"]),
        ("CLOZE", "A {{SOC 2 Type II}} report tests both control design AND {{operating effectiveness over an observation period}}.", "SOC 2 Type II | operating effectiveness over an observation period", "Superior to Type I", ["D3", "SOC2"]),
        ("CLOZE", "When staffing limits make preventive Separation of Duties impossible, implement {{independent supervisory review and audit log reconciliation}} as compensating controls.", "independent supervisory review and audit log reconciliation", "Small-team SoD solution", ["D3", "SoD"]),
        ("CLOZE", "Under the Cloud Shared Responsibility Model, even in SaaS the customer ALWAYS retains ownership of {{data, identity/access governance, and compliance accountability}}.", "data, identity/access governance, and compliance accountability", "SaaS customer duties", ["D3", "cloud"]),
        ("CLOZE", "The FIRST step in establishing an ISO/IEC 27001 ISMS is defining organizational context, stakeholder requirements, and the {{ISMS Scope}}.", "ISMS Scope", "Clauses 4.1–4.3 before Annex A", ["D3", "ISO27001"]),
        ("SYNTAX", "PSPG Policy Hierarchy Order", "1. Policy (Mandatory Intent) -> 2. Standard (Mandatory Specifics) -> 3. Procedure (Mandatory Steps) -> 4. Guideline (Optional Advice).", "Top-down mandatory -> optional", ["D3", "policy"]),
        ("SYNTAX", "SABSA 6-Layer Stack (Top to Bottom)", "Contextual -> Conceptual -> Logical -> Physical -> Component -> Operational (CCL-PCO).", "Two-way business traceability", ["D3", "2026-ECO"]),
        ("PROTOCOL_PORT", "TLS 1.3 (TCP/443) & Syslog over TLS (TCP/6514)", "Standard encrypted transport protocols mandated in Security Standards to protect data and SIEM telemetry in transit.", "Mandatory standard baseline", ["D3", "standards"]),
        ("PROTOCOL_PORT", "LDAPS (TCP/636) & SSH (TCP/22)", "Encrypted directory authentication and administrative management protocols replacing cleartext LDAP (389) and Telnet (23).", "Eliminate cleartext admin protocols", ["D3", "standards"]),
        ("PROTOCOL_PORT", "DMARC (p=reject) + SPF + DKIM", "Email authentication triad mitigating domain spoofing and executive Business Email Compromise (BEC) alongside awareness training.", "Backstop human phishing defense", ["D3", "controls"]),
    ]

    deck5_d4: list[tuple[str, str, str, str, list[str]]] = [
        ("DEFINITION", "Event vs. Adverse Event vs. Security Incident", "Event = any observable occurrence; Adverse Event = negative consequence; Security Incident = confirmed/imminent violation of security policies impacting CIA.", "Triage confirms event -> incident", ["D4", "triage"]),
        ("DEFINITION", "Primary Goal of Incident Management", "Minimize business impact and restore normal operations quickly while preserving forensic evidence and satisfying legal/regulatory obligations.", "Minimize business impact", ["D4", "IR"]),
        ("DEFINITION", "Absolute Priority #1 in Any Crisis", "Human life and physical safety ALWAYS supersede data, servers, business continuity, forensics, and cost.", "Life safety first always", ["D4", "life-safety"]),
        ("DEFINITION", "Incident Response Plan (IRP)", "Executive-approved governance plan establishing CSIRT authority, severity tiers, escalation paths, containment permissions, legal/comms workflows, and recovery coordination.", "Preparedness backbone", ["D4", "IRP"]),
        ("DEFINITION", "Pre-Authorized Containment Authority", "Delegation embedded in the IRP empowering the Incident Commander to isolate compromised systems immediately without waiting hours for executive sign-off.", "Eliminates crisis bottlenecks", ["D4", "containment"]),
        ("DEFINITION", "Centralized CSIRT Model", "Single enterprise-wide team handling all security incidents (ideal for unified organizations needing consistent procedures).", "Unified HQ response", ["D4", "CSIRT"]),
        ("DEFINITION", "Distributed CSIRT Model", "Autonomous regional or business-unit teams handling local incidents (ideal for large global enterprises spanning time zones, languages, and laws).", "Global regional agility", ["D4", "CSIRT"]),
        ("DEFINITION", "Coordinating CSIRT Model", "Central advisory/governance team setting enterprise standards and coordinating multiple local/regional CSIRTs.", "Hybrid global governance", ["D4", "CSIRT"]),
        ("DEFINITION", "Out-of-Band (OOB) Crisis Communications", "Dedicated encrypted communication channel completely independent of corporate AD/email/chat so attackers cannot eavesdrop and comms survive IT outages.", "Independent crisis bridge", ["D4", "comms"]),
        ("DEFINITION", "Business Impact Analysis (BIA)", "Mandatory foundational study identifying critical business processes, dependencies, financial/operational loss curves over time, and MTD, RTO, RPO, and SDO targets.", "ALWAYS precedes BCP/DRP", ["D4", "BIA"]),
        ("DEFINITION", "Business Continuity Plan (BCP)", "Overarching business-level plan sustaining critical enterprise processes (people, facilities, supply chain, manual workarounds) during and after disruption.", "Business survival umbrella", ["D4", "BCP"]),
        ("DEFINITION", "Disaster Recovery Plan (DRP)", "IT-focused subset of BCP dedicated to restoring technology infrastructure, networks, applications, and data within BIA-mandated RTO and RPO.", "IT recovery subset of BCP", ["D4", "DRP"]),
        ("DEFINITION", "Maximum Tolerable Downtime (MTD / MTPD)", "Absolute longest duration a critical business process can remain disrupted before suffering irreversible harm or existential failure.", "Hard survival ceiling", ["D4", "MTD"]),
        ("DEFINITION", "Recovery Time Objective (RTO)", "Target elapsed time to restore IT infrastructure and applications after a disruption (`RTO + WRT <= MTD`).", "IT restore speed target", ["D4", "RTO"]),
        ("DEFINITION", "Work Recovery Time (WRT)", "Time needed AFTER IT systems come back online to verify data integrity, re-enter lost transactions, and resume full business operations.", "Don't forget WRT in MTD!", ["D4", "WRT"]),
        ("DEFINITION", "Recovery Point Objective (RPO)", "Maximum acceptable data loss measured backward in time from disruption—dictates backup/replication cadence (e.g., 15-min RPO requires <=15-min replication).", "Data-loss age -> backup cadence", ["D4", "RPO"]),
        ("DEFINITION", "Service Delivery Objective (SDO)", "Minimum acceptable level of business service capacity required during alternate/degraded DR operating mode until normal restoration.", "Degraded mode capacity floor", ["D4", "SDO"]),
        ("DEFINITION", "Hot Site / Active-Active Cloud Recovery", "Fully equipped, configured facility/cloud region with live or near-real-time data sync. Shortest RTO/RPO (minutes); highest ongoing cost.", "Fastest, most expensive", ["D4", "sites"]),
        ("DEFINITION", "Warm Site / Pilot-Light Cloud", "Facility/region with hardware and connectivity ready, requiring backup restoration and application activation. Moderate RTO (hours–days) and moderate cost.", "Balanced RTO and cost", ["D4", "sites"]),
        ("DEFINITION", "Cold Site", "Empty conditioned facility providing only floor space, power, cooling, and basic telecom. Lowest fixed fee; longest RTO (days–weeks).", "Cheapest standby, slowest RTO", ["D4", "sites"]),
        ("DEFINITION", "Mobile Recovery Site", "Self-contained trailer/containerized data center or office module transported on-demand to a disaster zone.", "Portable physical recovery", ["D4", "sites"]),
        ("DEFINITION", "Reciprocal Agreement", "Mutual disaster-hosting pact with a peer organization — low cost but LEAST reliable due to unenforceability, config drift, capacity clashes, and shared regional hazard.", "Highest failure risk", ["D4", "sites"]),
        ("DEFINITION", "Alternate Site Geographic Selection Rule", "Must sit far enough from primary site to avoid common-mode regional disasters (power grid, seismic/flood zone) while meeting latency, staffing, and residency laws.", "Avoid shared hazard zone", ["D4", "sites"]),
        ("DEFINITION", "Immutable / Air-Gapped Backups (3-2-1-1-0)", "3 copies, 2 media types, 1 off-site, 1 offline/immutable isolated from production AD credentials, 0 restore errors — essential for ransomware survival.", "Ransomware survival backbone", ["D4", "backups"]),
        ("DEFINITION", "Full vs. Incremental vs. Differential Backups", "Full = slowest backup, fastest single-set restore; Incremental = fastest backup, slowest chained restore; Differential = medium backup, 2-step restore (last Full + latest Diff).", "Backup/restore speed tradeoff", ["D4", "backups"]),
        ("DEFINITION", "Checklist / Desk Review (Test Level 1)", "Individual stakeholders read plan copies to verify contacts, roles, and steps. Zero disruption, lowest assurance.", "Ladder Step 1", ["D4", "testing"]),
        ("DEFINITION", "Structured Walkthrough (Test Level 2)", "Response team meets to trace the plan step-by-step together, spotting cross-team conflicts and gaps.", "Ladder Step 2", ["D4", "testing"]),
        ("DEFINITION", "Tabletop Exercise / TTX (Test Level 3)", "Facilitated discussion-based crisis simulation testing executive decision-making, legal escalation, and comms with zero disruption.", "BEST low-cost executive test", ["D4", "testing"]),
        ("DEFINITION", "Simulation Test (Test Level 4)", "Hands-on operational execution of incident/recovery procedures using realistic synthetic injects without disrupting live production.", "Ladder Step 4", ["D4", "testing"]),
        ("DEFINITION", "Parallel Test (Test Level 5)", "Alternate DR site is brought online to process live or mirrored production transactions concurrently alongside primary site — HIGHEST technical proof with zero primary outage.", "Best zero-outage live proof", ["D4", "testing"]),
        ("DEFINITION", "Full Interruption Test (Test Level 6)", "Primary production site intentionally shut down with complete cutover to DR — highest realism AND highest outage risk (requires prior Parallel success & executive sign-off).", "Highest operational risk", ["D4", "testing"]),
        ("DEFINITION", "NIST SP 800-61 Preparation Phase", "Building IRP, playbooks, logging/EDR telemetry, OOB comms, legal/forensic retainers, and testing before incidents occur.", "Phase 1 of 6", ["D4", "lifecycle"]),
        ("DEFINITION", "NIST SP 800-61 Detection & Analysis Phase", "Monitoring alerts, validating event -> incident, assessing scope, classifying severity by business impact, and triggering escalation.", "Phase 2 of 6", ["D4", "lifecycle"]),
        ("DEFINITION", "NIST SP 800-61 Containment Phase", "Halting active lateral spread and data exfiltration (network/EDR isolation, credential revocation) while balancing business impact and evidence preservation.", "Phase 3 of 6", ["D4", "lifecycle"]),
        ("DEFINITION", "NIST SP 800-61 Eradication Phase", "Completely removing root cause, malware, backdoors, rogue accounts, and initial entry vulnerability BEFORE restoring systems.", "Phase 4 of 6 (Never skip!)", ["D4", "lifecycle"]),
        ("DEFINITION", "NIST SP 800-61 Recovery Phase", "Rebuilding from trusted golden images, restoring clean immutable backups, obtaining Business Owner validation, and elevating post-recovery monitoring.", "Phase 5 of 6", ["D4", "lifecycle"]),
        ("DEFINITION", "Post-Incident Review (PIR / Lessons Learned)", "Blameless root-cause review conducted within 1–2 weeks post-recovery to remediate systemic control/IRP gaps with tracked action owners.", "Phase 6 of 6", ["D4", "PIR"]),
        ("DEFINITION", "Order of Volatility (RFC 3227)", "Forensic collection priority from most fleeting to most persistent: CPU cache/registers -> RAM/processes/sockets -> swap -> disk -> remote logs -> archival backups.", "Capture RAM before power-off!", ["D4", "forensics"]),
        ("DEFINITION", "Chain of Custody (CoC)", "Unbroken chronological log proving evidence authenticity and court admissibility (who collected, when, where, hash values, storage, every transfer).", "Protects legal admissibility", ["D4", "forensics"]),
        ("DEFINITION", "Write-Blocker & Bit-Stream Forensic Imaging", "Hardware/software mechanism preventing writes to suspect media while copying every raw sector (including deleted/unallocated blocks), verified via SHA-256 hashes.", "Analyze ONLY the verified copy", ["D4", "forensics"]),
        ("DEFINITION", "Legal Hold (Litigation Hold)", "Directive from Legal Counsel suspending automated deletion/rotation of logs, emails, and backups relevant to an incident or dispute to prevent spoliation.", "Prevents illegal spoliation", ["D4", "legal"]),
        ("DEFINITION", "Attorney-Client Privilege in Forensic Retainers", "Contracting external DFIR consultants through External Legal Counsel to help protect draft investigative analyses under legal privilege/work-product rules.", "Engage DFIR via Legal", ["D4", "legal"]),
        ("DEFINITION", "Crisis Communications Plan", "Pre-approved plan defining designated spokespersons, legal review gates, regulator/customer templates, and internal updates during major breaches.", "Corporate Comms + Legal only", ["D4", "comms"]),
        ("DEFINITION", "Incident Severity Classification Matrix", "Tiered triage criteria (P1 Critical to P4 Low) weighted primarily by business impact, data sensitivity, safety, and regulatory scope—not malware novelty.", "Business impact drives P1-P4", ["D4", "classification"]),
        ("DEFINITION", "Mean Time to Detect (MTTD) / Dwell Time", "Average elapsed time from initial adversary compromise to confirmed detection by security monitoring.", "Key detection KPI", ["D4", "metrics"]),
        ("DEFINITION", "Mean Time to Respond / Contain (MTTC)", "Average time from incident confirmation to successful isolation/containment halting further damage.", "Key containment KPI", ["D4", "metrics"]),
        ("DEFINITION", "Mean Time to Recover (MTTR)", "Average elapsed time to fully eradicate root cause and restore validated business operations.", "Key recovery KPI", ["D4", "metrics"]),
        ("DEFINITION", "Ransomware Payment Governance (OFAC)", "Paying ransom is strictly a Board/Senior Management decision (never IT), requiring Legal/law-enforcement/OFAC sanctions checks and noting zero guarantee of decryption or silence.", "Board + Legal + OFAC check", ["D4", "ransomware"]),
        ("DEFINITION", "Insider Threat Investigation Protocol", "Strict need-to-know coordination with HR and Legal Counsel, covert evidence preservation under Legal Hold, and synchronized credential revocation at HR action.", "Never tip off suspect early", ["D4", "insider"]),
        ("DEFINITION", "Third-Party Breach Response Rule", "A breach at a SaaS/fourth-party vendor exposing your data IS your incident—activate your own IRP and legal notification clocks immediately.", "Never wait passively on vendor", ["D4", "third-party"]),
        ("DEFINITION", "Responder Fatigue Management", "Pre-planned shift rotations, cross-trained alternates, and external DFIR retainer surge support preventing exhausted staff from making catastrophic errors.", "Protect crisis judgment", ["D4", "IR-ops"]),
        ("DEFINITION", "Root Cause Analysis (RCA — 5 Whys / Fishbone)", "Structured blameless investigation during PIR uncovering systemic control, architecture, or process weaknesses beneath surface symptoms.", "Fix root cause, not symptoms", ["D4", "PIR"]),
        ("DEFINITION", "Plan Maintenance & Retesting Triggers", "Update and retest IRP, BCP, and DRP periodically (at least annually) AND immediately after major IT migrations, architecture changes, M&A, or real incidents.", "Periodic + major-change trigger", ["D4", "maintenance"]),
        ("DEFINITION", "Failover vs. Failback", "Failover shifts production to the alternate DR site during disaster; Failback restores operations back to the repaired/clean primary site (equally risky — must be tested!).", "Test failback too!", ["D4", "DRP"]),
        ("DEFINITION", "Cold / Warm / Hot Standby Cost-vs-Downtime Curve", "Optimal recovery tier sits at the intersection minimizing Total Cost = Cost of Downtime + Cost of Recovery Infrastructure.", "Cost-effective continuity", ["D4", "BIA"]),
        ("DEFINITION", "Incident Reporting Culture (Low Friction)", "Providing one-click phishing reporting and 24×7 hotlines with positive reinforcement—NEVER punishing employees for false-positive reports.", "Encourage early reporting", ["D4", "reporting"]),
        ("DEFINITION", "IOC vs. TTP", "IOC (Indicator of Compromise) = atomic forensic artifact (IP, hash, domain); TTP (Tactics, Techniques, Procedures) = adversary behavioral patterns (harder for attackers to change).", "TTPs endure longer than IOCs", ["D4", "threat-intel"]),
        ("DEFINITION", "SOAR (Security Orchestration, Automation & Response)", "Platform automating repetitive triage, enrichment, and pre-approved containment playbooks to shrink MTTC and reduce analyst fatigue.", "Accelerates consistent containment", ["D4", "SOAR"]),
        ("DEFINITION", "Regulatory Phased Breach Disclosure", "Submitting verified initial breach facts within tight statutory clocks (e.g., GDPR 72h) and providing follow-up forensic updates as investigation completes.", "Beat the statutory clock", ["D4", "GDPR"]),
        ("DEFINITION", "Operational Resilience (2026 ECO D4)", "Enterprise-wide capability to anticipate, withstand, recover from, and adapt to severe cyber or operational disruptions while sustaining critical business services.", "Holistic IRP + BCP + DRP", ["D4", "2026-ECO"]),
        ("SYNTAX", "Golden Continuity Math Constraint", "RTO + WRT <= MTD (Therefore: Max Permissible RTO = MTD − WRT).", "Subtract WRT from MTD!", ["D4", "math"]),
        ("SYNTAX", "Worked BIA Math: MTD=10h, WRT=2.5h", "Max Permissible RTO = 10.0h − 2.5h = 7.5 hours.", "Practice drill", ["D4", "math"]),
        ("SYNTAX", "Worked BIA Math: RPO=15 min vs Nightly Backup", "Nightly backup = 24h potential data loss -> FAILS 15-min RPO! Requires <=15-min synchronous/near-synchronous replication.", "RPO drives replication cadence", ["D4", "math"]),
        ("SYNTAX", "Incident Response 6-Phase Order (PICERL)", "1. Preparation -> 2. Detection & Analysis (Identification) -> 3. Containment -> 4. Eradication -> 5. Recovery -> 6. Post-Incident Review (Lessons Learned).", "Exact NIST/ISACA order", ["D4", "lifecycle"]),
        ("SYNTAX", "Testing Ladder Order (Lowest to Highest Disruption)", "1. Checklist -> 2. Walkthrough -> 3. Tabletop -> 4. Simulation -> 5. Parallel -> 6. Full Interruption (CWTSPF).", "Progress step by step", ["D4", "testing"]),
        ("SYNTAX", "RFC 3227 Order of Volatility Sequence", "CPU Registers/Cache -> RAM/Processes/Sockets -> Swap/Temp -> Disk/SSD -> Remote SIEM Logs -> Off-Site Archival Backups.", "Most volatile FIRST", ["D4", "forensics"]),
        ("ACRONYM", "BIA / BCP / DRP / IRP", "Business Impact Analysis | Business Continuity Plan | Disaster Recovery Plan | Incident Response Plan.", "4 core continuity/IR plans", ["D4", "acronyms"]),
        ("ACRONYM", "MTD / MTPD", "Maximum Tolerable Downtime / Maximum Tolerable Period of Disruption — hard survival ceiling.", "RTO + WRT <= MTD", ["D4", "acronyms"]),
        ("ACRONYM", "RTO / RPO / WRT / SDO", "Recovery Time Objective | Recovery Point Objective | Work Recovery Time | Service Delivery Objective.", "4 core BIA metrics", ["D4", "acronyms"]),
        ("ACRONYM", "CSIRT / CERT", "Computer Security Incident Response Team / Computer Emergency Response Team.", "Response org unit", ["D4", "acronyms"]),
        ("ACRONYM", "MTTD / MTTC / MTTR", "Mean Time to Detect | Mean Time to Contain | Mean Time to Recover.", "IR performance KPIs", ["D4", "acronyms"]),
        ("ACRONYM", "PIR / RCA", "Post-Incident Review | Root Cause Analysis.", "Blameless continuous improvement", ["D4", "acronyms"]),
        ("ACRONYM", "CoC / DFIR", "Chain of Custody | Digital Forensics and Incident Response.", "Admissibility & investigation", ["D4", "acronyms"]),
        ("ACRONYM", "OOB", "Out-of-Band (communications channel independent of compromised primary IT).", "Crisis confidentiality/availability", ["D4", "acronyms"]),
        ("ACRONYM", "TTX", "Tabletop Exercise — discussion-based scenario test for executives and cross-functional teams.", "Best low-cost exec test", ["D4", "acronyms"]),
        ("ACRONYM", "OFAC", "Office of Foreign Assets Control — US Treasury sanctions regime governing prohibited ransomware payments.", "Mandatory legal check", ["D4", "acronyms"]),
        ("CLOZE", "In the 2026 CISM ECO, Domain 4 (Incident Management) weight is {{29%}} (adjusted from 30% as D1 grew to 18%).", "29%", "2026 ECO D4 weight", ["D4", "2026-ECO"]),
        ("CLOZE", "Under ISACA continuity rules, {{RTO}} plus {{WRT}} must NEVER exceed {{MTD}}.", "RTO | WRT | MTD", "Continuity inequality", ["D4", "math"]),
        ("CLOZE", "To preserve volatile RAM evidence while stopping active ransomware spread, execute {{network isolation}} instead of {{pulling the power cord}}.", "network isolation | pulling the power cord", "Containment + forensics balance", ["D4", "forensics"]),
        ("CLOZE", "A {{Parallel Test}} proves alternate DR site transaction processing with {{zero disruption to primary production}}.", "Parallel Test | zero disruption to primary production", "Best safe technical proof", ["D4", "testing"]),
        ("CLOZE", "Never jump from Containment directly to {{Recovery}}—you MUST complete {{Eradication}} of root cause and persistence first.", "Recovery | Eradication", "Prevent rapid re-infection", ["D4", "lifecycle"]),
        ("CLOZE", "During a legal dispute or breach, General Counsel issues a {{Legal Hold}} to suspend routine log/email deletion and prevent {{spoliation of evidence}}.", "Legal Hold | spoliation of evidence", "Preserve evidence lawfully", ["D4", "legal"]),
        ("CLOZE", "Before declaring Recovery complete, obtain {{Business Owner integrity validation}} and maintain {{heightened monitoring}} for attacker re-entry.", "Business Owner integrity validation | heightened monitoring", "Safe production return", ["D4", "recovery"]),
        ("CLOZE", "Storing backup media in a fireproof safe inside the primary data center creates a {{single point of geographic failure}}.", "single point of geographic failure", "Always store copies off-site", ["D4", "backups"]),
        ("CLOZE", "An IRP, BCP, or DRP must be retested annually AND immediately after {{major architectural, cloud, or organizational changes}}.", "major architectural, cloud, or organizational changes", "Avoid stale plans", ["D4", "testing"]),
        ("CLOZE", "Incident severity tiers (P1–P4) must be prioritized primarily by {{business impact and data sensitivity}}, not technical malware novelty.", "business impact and data sensitivity", "Business-driven triage", ["D4", "triage"]),
        ("PROTOCOL_PORT", "GDPR Art. 33 Breach Notification Clock", "72 hours from becoming aware (Controller -> Supervisory Authority); phased reporting allowed.", "Statutory clock", ["D4", "GDPR"]),
        ("PROTOCOL_PORT", "SEC 8-K Material Cybersecurity Incident Rule (US Public Firms)", "4 business days after determining a cybersecurity incident is material (coordinated via Legal/Disclosure Committee).", "Public company disclosure clock", ["D4", "regulatory"]),
        ("PROTOCOL_PORT", "NTP / Synchronized Time (UDP/123) in Forensics", "Accurate, synchronized UTC timestamps across SIEM, firewalls, endpoints, and cloud logs are vital for legally defensible forensic timeline reconstruction.", "Forensic timeline integrity", ["D4", "forensics"]),
        ("PROTOCOL_PORT", "WORM / Immutable Object Lock Storage", "Write-Once-Read-Many storage preventing ransomware or compromised admins from deleting/encrypting backups and audit logs during retention periods.", "Protects logs & backups", ["D4", "backups"]),
    ]

    return (
        _make_deck_cards("CISM-FC-D3", "D3", "D3 Sec Program & Sec Arch", deck4_d3)
        + _make_deck_cards("CISM-FC-D4", "D4", "D4 Incident & BIA/BCP/DRP", deck5_d4)
    )



def _build_flashcards_part3() -> list[dict[str, Any]]:
    """Deck 6: Frameworks & Metrics (60 unique FSRS flashcards)."""
    deck6_fw: list[tuple[str, str, str, str, list[str]]] = [
        ("DEFINITION", "COBIT 2019 (ISACA)", "Enterprise Governance of IT (EGIT) framework separating Board Governance (EDM) from Management (APO, BAI, DSS, MEA) via a 40-objective Goals Cascade.", "Premier ISACA governance framework", ["frameworks", "COBIT"]),
        ("DEFINITION", "ISO/IEC 27001:2022", "Internationally certifiable Information Security Management System (ISMS) standard (Clauses 4–10 + 93 risk-selected Annex A controls via SoA).", "Certifiable ISMS standard", ["frameworks", "ISO27001"]),
        ("DEFINITION", "ISO/IEC 27002:2022", "Code of practice providing detailed implementation guidance for ISO 27001 Annex A controls across Organizational, People, Physical, and Technological themes.", "Control guidance (non-certifiable)", ["frameworks", "ISO27002"]),
        ("DEFINITION", "ISO/IEC 27005:2022", "Information security risk management methodology supporting ISO/IEC 27001 ISMS risk assessments and risk treatment.", "Risk management standard", ["frameworks", "ISO27005"]),
        ("DEFINITION", "ISO/IEC 27017 & ISO/IEC 27018", "27017 = Cloud-specific security controls (shared responsibility); 27018 = Protection of PII inside public cloud processors.", "Cloud & cloud-privacy ISO pair", ["frameworks", "cloud"]),
        ("DEFINITION", "ISO/IEC 27035", "International standard for Information Security Incident Management (plan/prepare, detect/report, assess/decide, respond, lessons learned).", "ISO incident management", ["frameworks", "IR"]),
        ("DEFINITION", "ISO/IEC 27037", "Guidelines for identification, collection, acquisition, and preservation of digital forensic evidence.", "ISO digital forensics", ["frameworks", "forensics"]),
        ("DEFINITION", "ISO 22301:2019", "Certifiable international standard for Business Continuity Management Systems (BCMS), BIA, continuity strategies, and exercise programs.", "Gold-standard BCMS", ["frameworks", "ISO22301"]),
        ("DEFINITION", "ISO 31000:2018", "Enterprise-wide generic Risk Management guidelines harmonizing risk vocabulary, appetite, tolerance, and ERM integration.", "Enterprise risk standard", ["frameworks", "ISO31000"]),
        ("DEFINITION", "ISO/IEC 31010", "Catalog of risk assessment techniques (Delphi, Bow-Tie, FMEA, Fault Tree, Monte Carlo, Scenario Analysis).", "Risk assessment toolbox", ["frameworks", "ISO31010"]),
        ("DEFINITION", "NIST Cybersecurity Framework (CSF) 2.0", "Voluntary enterprise cybersecurity governance & risk framework featuring six functions: Govern (GV), Identify (ID), Protect (PR), Detect (DE), Respond (RS), Recover (RC).", "CSF 2.0 elevated Govern (GV)", ["frameworks", "NIST-CSF"]),
        ("DEFINITION", "NIST SP 800-30 Rev. 1", "Guide for Conducting Risk Assessments — authoritative methodology for threat, vulnerability, likelihood, and impact analysis.", "NIST risk assessment guide", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-34 Rev. 1", "Contingency Planning Guide for Federal Information Systems — BIA, MTD, RTO, RPO, alternate sites, and DRP testing.", "NIST BCP/DRP guide", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-37 Rev. 2 (RMF)", "Risk Management Framework: Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor.", "7-step NIST RMF", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-50 Rev. 1", "Building a Cybersecurity and Privacy Learning Program — designing role-based awareness, training, and behavioral effectiveness metrics.", "NIST awareness guide", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-53 Rev. 5 & SP 800-53A", "800-53 = comprehensive security & privacy control catalog; 800-53A = procedures for assessing control design & operating effectiveness.", "Catalog + assessment guide", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-55", "Measurement Guide for Information Security — designing SMART implementation, effectiveness, and impact security metrics.", "NIST security metrics guide", ["frameworks", "metrics"]),
        ("DEFINITION", "NIST SP 800-61 Rev. 2 / Rev. 3", "Computer Security Incident Handling Guide — Preparation, Detection & Analysis, Containment/Eradication/Recovery, Post-Incident Activity.", "Canonical IR lifecycle", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-84", "Guide to Test, Training, and Exercise Programs for IT Plans and Capabilities (Tabletop, Functional/Simulation, Full-Scale).", "NIST testing guide", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-86", "Guide to Integrating Forensic Techniques into Incident Response (collection, examination, analysis, reporting).", "NIST digital forensics", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-88 Rev. 1", "Guidelines for Media Sanitization (Clear, Purge, Destroy + Certificates of Destruction).", "Media disposal standard", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-160", "Systems Security Engineering — engineering trustworthy, resilient, secure-by-design systems across lifecycles.", "Systems security engineering", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST SP 800-207 (Zero Trust Architecture)", "Authoritative Zero Trust blueprint defining PE, PA, PEP, continuous per-session verification, and elimination of implicit network trust.", "2026 ECO D3 anchor", ["frameworks", "2026-ECO"]),
        ("DEFINITION", "NIST SP 800-218 (SSDF)", "Secure Software Development Framework — shift-left SDLC/DevSecOps governance practices.", "Secure SDLC framework", ["frameworks", "NIST"]),
        ("DEFINITION", "NIST AI Risk Management Framework (AI RMF 1.0)", "Voluntary governance framework for trustworthy AI structured around Govern, Map, Measure, and Manage.", "Emerging AI risk governance", ["frameworks", "AI"]),
        ("DEFINITION", "COSO ERM Framework", "Enterprise Risk Management framework integrating governance, culture, strategy, performance, and risk across corporate boards.", "Board-level ERM standard", ["frameworks", "ERM"]),
        ("DEFINITION", "ITIL 4 (IT Service Management)", "Best-practice framework for IT service delivery including Incident Management, Problem Management (root cause), and Change Enablement (CAB).", "ITSM change & problem mgmt", ["frameworks", "ITIL"]),
        ("DEFINITION", "CIS Critical Security Controls (v8)", "Prioritized set of 18 actionable cyber defense safeguards tiered into Implementation Groups (IG1–IG3) plus CIS Hardening Benchmarks.", "Actionable baseline controls", ["frameworks", "CIS"]),
        ("DEFINITION", "MITRE ATT&CK Framework", "Globally accessible adversary knowledge base cataloging real-world Tactics, Techniques, and Procedures (TTPs) for threat modeling and detection mapping.", "Adversary TTP matrix", ["frameworks", "MITRE"]),
        ("DEFINITION", "OWASP ASVS & OWASP Top 10", "Authoritative application security verification standard and top web/API/LLM vulnerability awareness baselines for SDLC governance.", "AppSec developer standards", ["frameworks", "OWASP"]),
        ("DEFINITION", "AICPA Trust Services Criteria (SOC 2)", "Five criteria for independent SaaS/vendor assurance: Security (Common Criteria — mandatory), Availability, Processing Integrity, Confidentiality, Privacy.", "Basis of SOC 2 Type II", ["frameworks", "SOC2"]),
        ("DEFINITION", "RFC 3227 (Order of Volatility)", "IETF guidelines for digital evidence collection prioritizing most volatile data (registers, RAM, sockets) before persistent media.", "Forensic capture sequence", ["frameworks", "RFC-3227"]),
        ("DEFINITION", "Leading vs. Lagging Security Metrics", "Leading metrics (KRIs) predict emerging danger before losses happen; Lagging metrics (KGIs) verify whether past goals were met.", "Forward warning vs backward proof", ["metrics"]),
        ("DEFINITION", "KGI Example (Domain 1 Governance)", "100% of Tier-1 business projects passed Architecture Review Board (ARB) security gates this fiscal year.", "Goal achieved? -> KGI", ["metrics", "KGI"]),
        ("DEFINITION", "KPI Example (Domain 3 Operations)", "Mean Time to Deprovision (MTTD) terminated employee access = 1.8 hours (Target <= 4 hours).", "Process efficiency -> KPI", ["metrics", "KPI"]),
        ("DEFINITION", "KRI Example (Domain 2 Risk)", "Percentage of critical internet-facing assets with known-exploited CVEs >14 days rose from 1% to 16% (Tolerance = 5%).", "Approaching danger -> KRI", ["metrics", "KRI"]),
        ("DEFINITION", "SMART Metric Criteria", "Specific, Measurable, Achievable, Relevant (to business objectives), Time-bound.", "Metric quality checklist", ["metrics", "SMART"]),
        ("DEFINITION", "Strategic vs. Tactical vs. Operational Metrics", "Strategic (Board: risk appetite, KGI/KRI, ROI) | Tactical (BU/CISO: program KPIs, exception aging) | Operational (SOC/IT: MTTD, alert queue, patch latency).", "Tailor metrics to audience", ["metrics"]),
        ("DEFINITION", "Control Coverage vs. Control Effectiveness Metric", "Coverage = % of assets with EDR installed (implementation); Effectiveness = % of simulated attacks detected & blocked (real performance).", "Installed != Effective", ["metrics"]),
        ("DEFINITION", "Phishing Resilience Ratio (Behavioral Metric)", "Ratio of employees actively reporting simulated phishing emails versus employees clicking malicious links — measures real cultural change.", "Best awareness metric", ["metrics", "awareness"]),
        ("DEFINITION", "Exception Aging Metric (KRI)", "Number/percentage of expired or repeatedly renewed policy exceptions — leading indicator of accumulating unmitigated risk debt.", "Governance drift KRI", ["metrics", "KRI"]),
        ("DEFINITION", "Third-Party Assurance Currency Metric (KPI/KRI)", "Percentage of Tier-1 critical vendors with current (<12 months) clean SOC 2 Type II reports and verified CUECs.", "TPRM governance metric", ["metrics", "TPRM"]),
        ("DEFINITION", "Dwell Time Metric", "Elapsed days between initial adversary compromise and detection (lower dwell time directly reduces breach severity and cost).", "Detection maturity gauge", ["metrics", "IR"]),
        ("DEFINITION", "Cost of Security as % of IT Spend (Benchmark)", "Contextual financial benchmark useful for Board discussion—never a standalone substitute for risk-based budgeting.", "Context, not sole target", ["metrics", "finance"]),
        ("DEFINITION", "ITIL Incident vs. Problem Management", "Incident Management restores normal service quickly (workaround); Problem Management investigates and eliminates underlying root cause permanently.", "Restore fast vs fix root cause", ["frameworks", "ITIL"]),
        ("ACRONYM", "ISMS / BCMS", "Information Security Management System (ISO 27001) | Business Continuity Management System (ISO 22301).", "Certifiable ISO systems", ["frameworks"]),
        ("ACRONYM", "PDCA (Deming Cycle)", "Plan-Do-Check-Act — continuous improvement engine underpinning ISO 27001 and ISO 22301 management systems.", "Continuous improvement loop", ["frameworks"]),
        ("ACRONYM", "RMF (NIST SP 800-37)", "Risk Management Framework (Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor).", "Lifecycle risk authorization", ["frameworks"]),
        ("ACRONYM", "SSDF (NIST SP 800-218)", "Secure Software Development Framework.", "DevSecOps guidance", ["frameworks"]),
        ("ACRONYM", "AI RMF (NIST)", "Artificial Intelligence Risk Management Framework (Govern, Map, Measure, Manage).", "2026 emerging tech governance", ["frameworks", "AI"]),
        ("ACRONYM", "UCF", "Unified Control Framework — harmonizing multiple regulatory compliance mandates into one shared control baseline.", "Test once, comply many", ["frameworks"]),
        ("ACRONYM", "ITGC", "IT General Controls (access, change management, operations) audited under SOX Section 404.", "Financial audit foundation", ["frameworks", "SOX"]),
        ("CLOZE", "ISO/IEC 27001 is {{certifiable}} (management system requirements), whereas ISO/IEC 27002 is a {{non-certifiable code of practice}} providing control guidance.", "certifiable | non-certifiable code of practice", "27001 vs 27002", ["frameworks", "ISO27001"]),
        ("CLOZE", "In NIST CSF 2.0, the six functions are {{Govern}}, Identify, Protect, Detect, Respond, and Recover.", "Govern", "CSF 2.0 centerpiece", ["frameworks", "NIST-CSF"]),
        ("CLOZE", "Under the AICPA Trust Services Criteria for SOC 2, {{Security (Common Criteria)}} is mandatory while Availability, Confidentiality, Processing Integrity, and Privacy are optional based on scope.", "Security (Common Criteria)", "SOC 2 scope rule", ["frameworks", "SOC2"]),
        ("CLOZE", "In ITIL, {{Incident Management}} restores service as fast as possible, whereas {{Problem Management}} removes the underlying root cause.", "Incident Management | Problem Management", "ITIL distinction", ["frameworks", "ITIL"]),
        ("CLOZE", "The four perspectives of a Security Balanced Scorecard are Financial/Value, {{Stakeholder}}, Internal Process, and {{Learning & Growth}}.", "Stakeholder | Learning & Growth", "Balanced program view", ["metrics", "scorecard"]),
        ("SYNTAX", "PDCA Continuous Improvement Mapping to ISO 27001", "Plan (Context, Risk Assessment, SoA) -> Do (Implement Controls & Awareness) -> Check (Monitoring, Internal Audit, Mgmt Review) -> Act (Corrective Action).", "ISO management engine", ["frameworks", "PDCA"]),
        ("SYNTAX", "Metric Selection Rule for Executive Reporting", "Business Objective -> Risk Scenario -> KGI (Goal Met?) + KPI (Process Speed) + KRI (Early Danger Warning) -> Actionable Threshold.", "End-to-end metric design", ["metrics"]),
        ("PROTOCOL_PORT", "ISO/IEC 27001 Recertification & Surveillance Cadence", "Full certification audit every 3 years with mandatory annual surveillance audits and management reviews (plus continuous internal audits).", "ISMS assurance cadence", ["frameworks", "ISO27001"]),
    ]

    return _make_deck_cards("CISM-FC-FW", "D1", "Frameworks & Metrics", deck6_fw)


def _build_flashcards() -> list[dict[str, Any]]:
    return _build_flashcards_part1() + _build_flashcards_part2() + _build_flashcards_part3()


def get_bundle() -> dict[str, Any]:
    """Return the complete, verified CismCommand (ISACA CISM 2026 Active Outline) content bundle."""
    questions = (
        _build_questions_d1()
        + _build_questions_d2()
        + _build_questions_d3()
        + _build_questions_d4()
    )
    meta = _build_meta()
    return {
        "schema_version": meta["schema_version"],
        "exam_code": meta["exam_code"],
        "pack_name": meta["pack_name"],
        "author": meta["author"],
        "meta": meta,
        "domains": _build_domains(),
        "lessons": _build_lessons(),
        "questions": questions,
        "labs": _build_labs(),
        "cheatsheets": _build_cheatsheets(),
        "flashcards": _build_flashcards(),
        "cram_vault": _build_cram_vault(),
    }
