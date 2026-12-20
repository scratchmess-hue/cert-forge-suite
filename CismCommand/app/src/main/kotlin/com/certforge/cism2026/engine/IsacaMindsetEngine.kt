package com.certforge.cism2026.engine

data class QualifierHit(
    val keyword: String,
    val ruleGuidance: String,
)

data class ManagerVsTechCase(
    val id: String,
    val scenario: String,
    val technicianTrap: String,
    val managerAnswer: String,
    val isacaPrinciple: String,
)

/**
 * ISACA CISM Mindset & Qualifier Detection Engine.
 * Flags FIRST / BEST / MOST / PRIMARY / GREATEST triggers and drives Manager-vs-Technician drills.
 */
object IsacaMindsetEngine {
    private val qualifierRules = linkedMapOf(
        "FIRST" to "Sequencing Trigger: Do NOT jump to remediation! Assess risk, verify/triage, or establish governance/BIA before execution.",
        "BEST" to "Strategic Alignment Trigger: Pick the option that aligns with business objectives, senior management governance, or systemic architecture—not a point tool.",
        "MOST" to "Dominant Factor Trigger: Several choices may be valid; choose the overarching governance, risk-based, or executive-sponsorship driver.",
        "PRIMARY" to "Root Purpose Trigger: Focus on why the control/program exists (protecting business value, enabling risk-informed decisions).",
        "GREATEST" to "Maximum Risk/Impact Trigger: Identify the highest enterprise exposure (e.g., lack of executive support, unowned risk, single point of failure).",
        "LEAST" to "Reverse Polarity Trigger: Read carefully! Three answers are good manager actions; pick the weak, reactive, or technical one.",
    )

    fun detectQualifiers(stem: String): List<QualifierHit> {
        val hits = mutableListOf<QualifierHit>()
        qualifierRules.forEach { (kw, guide) ->
            if (Regex("\\b$kw\\b").containsMatchIn(stem)) {
                hits.add(QualifierHit(kw, guide))
            }
        }
        return hits
    }

    /** ISACA CISM scaled score (200–800; passing = 450). */
    fun computeScaledScore(correct: Int, total: Int): Int {
        if (total <= 0) return 200
        val ratio = (correct.toDouble() / total.toDouble()).coerceIn(0.0, 1.0)
        return (200.0 + ratio * 600.0).toInt().coerceIn(200, 800)
    }

    val managerVsTechDrills: List<ManagerVsTechCase> = listOf(
        ManagerVsTechCase(
            "MT1",
            "A zero-day vulnerability is announced affecting the enterprise's ERP servers.",
            "Immediately push an emergency patch to all production ERP servers tonight.",
            "Assess business risk, verify asset exposure/compensating controls, and follow change management with the business owner.",
            "CISM Domain 2: Risk assessment & change control always precede unvetted technical changes.",
        ),
        ManagerVsTechCase(
            "MT2",
            "Business units are deploying conflicting security tools across cloud workloads (2026 ECO).",
            "Mandate one SIEM and firewall vendor across every business unit immediately.",
            "Establish and align with an Information Security Architecture blueprint derived from Enterprise Architecture.",
            "CISM 2026 Domain 1 & Domain 3: Security architecture harmonizes controls at design time.",
        ),
        ManagerVsTechCase(
            "MT3",
            "A SOC analyst reports suspected ransomware encryption spreading on a finance subnet.",
            "Immediately re-image infected machines to restore Finance uptime quickly.",
            "Verify/confirm incident classification, contain lateral spread per IRP while preserving forensic evidence (volatile RAM/logs).",
            "CISM Domain 4: Containment & evidence preservation precede eradication and recovery.",
        ),
        ManagerVsTechCase(
            "MT4",
            "A vendor's SaaS tool fails an internal security review, but the VP of Sales wants to deploy it anyway.",
            "Block the vendor domain at the corporate proxy to enforce policy.",
            "Document the residual risk, quantify business impact, and escalate to the Risk Owner / Senior Management for formal risk acceptance.",
            "CISM Domain 2: Security managers advise; Business/Risk Owners formally accept residual risk.",
        ),
        ManagerVsTechCase(
            "MT5",
            "Leadership asks you to build a Disaster Recovery Plan (DRP) for a newly acquired subsidiary.",
            "Provision a hot standby data center in a secondary cloud region first.",
            "Conduct a Business Impact Analysis (BIA) to determine critical processes, MTD, RTO, and RPO first.",
            "CISM Domain 4: BIA ALWAYS precedes BCP/DRP design and alternate-site selection.",
        ),
        ManagerVsTechCase(
            "MT6",
            "A CISO is creating the enterprise Information Security Strategy.",
            "Adopt ISO/IEC 27001 Annex A controls word-for-word as the strategy.",
            "Align security strategy objectives directly with enterprise business goals, culture, and risk appetite.",
            "CISM Domain 1: Business alignment is the #1 objective of information security governance.",
        ),
    )
}
