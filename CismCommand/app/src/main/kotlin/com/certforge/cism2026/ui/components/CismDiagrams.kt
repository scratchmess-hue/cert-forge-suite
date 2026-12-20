package com.certforge.cism2026.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.cism2026.engine.BiaTimelineAudit
import com.certforge.cism2026.ui.theme.*

private data class ExecTier(val label: String, val role: String, val rule: String)

private fun tiersForDiagram(type: String): Pair<String, List<ExecTier>> = when (type.uppercase()) {
    "EA_SEC_ARCH" -> "2026 ECO: Enterprise Architecture (D1) -> Security Architecture (D3)" to listOf(
        ExecTier("1. Business Strategy & Risk Appetite", "Board / Executive", "Sets value drivers, legal constraints, and acceptable risk boundary."),
        ExecTier("2. Enterprise Architecture (2026 D1)", "EA Board + CISO", "Aligns business, data, application, and technology blueprints (TOGAF)."),
        ExecTier("3. Info Security Architecture (2026 D3)", "Security Architect", "Translates business attributes into reusable security services (SABSA / Zero Trust)."),
        ExecTier("4. Harmonized Technical Controls", "Engineering / Ops", "Eliminates redundant point tools across cloud & hybrid estates."),
    )
    "RISK_LIFECYCLE" -> "ISACA Risk Management Lifecycle (Domain 2 — 20%)" to listOf(
        ExecTier("1. Asset & Threat Identification", "Risk & Asset Owners", "Inventory business-critical assets and emerging threat vectors."),
        ExecTier("2. Risk Assessment (Qual / Quant)", "InfoSec Manager", "Calculate SLE/ALE/ARO or likelihood x impact BEFORE treatment."),
        ExecTier("3. Risk Treatment Selection", "Risk Owner", "Avoid, Mitigate (cost-effective), Transfer (insurance), or Formally Accept."),
        ExecTier("4. Continuous KRI Monitoring", "CISO -> Board", "Report residual risk vs. risk appetite & trigger threshold alerts."),
    )
    "BIA_RTO_RPO_MTD" -> "BIA -> BCP -> DRP Recovery Timeline (Domain 4 — 29%)" to listOf(
        ExecTier("1. Business Impact Analysis (FIRST)", "Business + InfoSec", "Determines critical processes, financial/reputational impact, MTD, RTO, RPO."),
        ExecTier("2. RPO (Pre-Disaster Data Window)", "Data Owner", "Maximum tolerable data loss measured backward from outage."),
        ExecTier("3. RTO + WRT <= MTD (Hard Invariant)", "DRP Lead", "System restoration (RTO) + verification/backlog (WRT) must not exceed MTD."),
        ExecTier("4. Testing Escalation Ladder", "BCP Coordinator", "Checklist -> Walkthrough -> Tabletop -> Simulation -> Parallel -> Full Interruption."),
    )
    "INCIDENT_LIFECYCLE" -> "Incident Response Sequencing (ISACA Golden Order)" to listOf(
        ExecTier("1. Preparation & Classification", "IR Manager", "IRP aligned to business criticality, playbooks, call trees, and authority."),
        ExecTier("2. Detection, Triage & Verification", "SOC -> IR Lead", "Verify true positive & classify severity BEFORE notifying regulators/media."),
        ExecTier("3. Containment & Chain of Custody", "IR + Forensics", "Stop lateral spread while preserving volatile RAM/disk evidence (RFC 3227)."),
        ExecTier("4. Eradication, Recovery & Blameless PIR", "IR + Ops + Legal", "Remove root cause, validate clean restore, run Post-Incident Review."),
    )
    "NTH_PARTY_RISK" -> "Third-Party & Nth-Party Supply Chain Governance (D3)" to listOf(
        ExecTier("1. Pre-Contract Due Diligence", "InfoSec + Legal", "SOC 2 Type II, ISO 27001, Right-to-Audit, SLA, breach-notification clause."),
        ExecTier("2. Subprocessor (4th/Nth-Party) Flow-Down", "Vendor Mgmt", "Contractual obligation to disclose & bind downstream cloud/AI subprocessors."),
        ExecTier("3. Continuous SLA & KRI Assurance", "Vendor Risk", "Monitor uptime, breach notices, pen-test reports; accountability NEVER transfers."),
        ExecTier("4. Exit & Data Sanitization Clause", "Legal + Risk Owner", "Verified cryptographic erasure / return of enterprise data on termination."),
    )
    else -> "ISACA Governance Hierarchy (Domain 1 — 18%)" to listOf(
        ExecTier("1. Board of Directors", "Ultimate Accountability", "Sets enterprise risk appetite & approves security governance charter."),
        ExecTier("2. Information Security Steering Committee", "Cross-Functional Execs", "Aligns security strategy with business units; resolves resource conflicts."),
        ExecTier("3. Policy (High-Level Mandatory Intent)", "Senior Management", "Rarely changes; states management's strategic security mandate."),
        ExecTier("4. Standards (Mandatory Baselines) & Procedures", "InfoSec + Custodians", "Standards = mandatory specs; Procedures = step-by-step; Guidelines = discretionary."),
    )
}

@Composable
fun ExecutiveArchitectureDiagram(diagramType: String) {
    val (title, tiers) = remember(diagramType) { tiersForDiagram(diagramType) }
    var selectedIdx by remember(diagramType) { mutableIntStateOf(0) }

    Card(
        colors = CardDefaults.cardColors(containerColor = ExecCard),
        modifier = Modifier.fillMaxWidth().border(1.dp, ExecGold.copy(alpha = 0.5f), RoundedCornerShape(12.dp)),
        shape = RoundedCornerShape(12.dp),
    ) {
        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Text(title, color = ExecGold, fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 14.sp)
            tiers.forEachIndexed { idx, t ->
                val active = idx == selectedIdx
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(if (active) ExecNavy else ExecCharcoal, RoundedCornerShape(8.dp))
                        .border(1.5.dp, if (active) ExecGold else ExecNavy, RoundedCornerShape(8.dp))
                        .clickable { selectedIdx = idx }
                        .padding(10.dp),
                    horizontalArrangement = Arrangement.SpaceBetween,
                ) {
                    Column(Modifier.weight(1f)) {
                        Text(t.label, color = if (active) ExecSoftGold else ExecIvory, fontWeight = FontWeight.SemiBold, fontSize = 13.sp)
                        if (active) {
                            Spacer(Modifier.height(3.dp))
                            Text(t.rule, color = ExecMuted, fontSize = 12.sp)
                        }
                    }
                    Text(t.role, color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                }
            }
        }
    }
}

@Composable
fun BiaTimelineCanvas(audit: BiaTimelineAudit) {
    Card(
        colors = CardDefaults.cardColors(containerColor = ExecNavy),
        modifier = Modifier.fillMaxWidth().border(1.dp, if (audit.compliant) ExecEmerald else ExecCrimson, RoundedCornerShape(10.dp)),
    ) {
        Column(Modifier.padding(12.dp)) {
            Text("BIA VISUAL TIMELINE (RPO | DISASTER | RTO + WRT vs MTD)", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
            Spacer(Modifier.height(8.dp))
            Canvas(modifier = Modifier.fillMaxWidth().height(92.dp).background(ExecCharcoal, RoundedCornerShape(8.dp))) {
                val maxSpan = maxOf(audit.mtdHours, audit.totalRecoveryHours, 1.0)
                val disasterX = size.width * 0.25f
                val rightW = size.width * 0.70f

                // RPO bar (left of disaster)
                val rpoW = ((audit.rpoHours / maxOf(audit.rpoHours + 4.0, 12.0)) * (size.width * 0.22f)).toFloat()
                drawRoundRect(
                    color = Color(0xFF38BDF8),
                    topLeft = Offset(disasterX - rpoW, 24f),
                    size = Size(rpoW, 24f),
                    cornerRadius = CornerRadius(4f, 4f),
                )

                // RTO bar
                val rtoW = ((audit.rtoHours / maxSpan) * rightW).toFloat().coerceAtMost(rightW)
                drawRoundRect(
                    color = ExecGold,
                    topLeft = Offset(disasterX, 24f),
                    size = Size(rtoW, 24f),
                    cornerRadius = CornerRadius(4f, 4f),
                )

                // WRT bar
                val wrtW = ((audit.wrtHours / maxSpan) * rightW).toFloat().coerceAtMost((rightW - rtoW).coerceAtLeast(0f))
                drawRoundRect(
                    color = if (audit.compliant) ExecEmerald else ExecCrimson,
                    topLeft = Offset(disasterX + rtoW, 24f),
                    size = Size(wrtW, 24f),
                    cornerRadius = CornerRadius(4f, 4f),
                )

                // MTD boundary line
                val mtdX = disasterX + ((audit.mtdHours / maxSpan) * rightW).toFloat()
                drawLine(color = ExecCrimson, start = Offset(mtdX, 10f), end = Offset(mtdX, 78f), strokeWidth = 4f)
                // Disaster vertical line
                drawLine(color = ExecIvory, start = Offset(disasterX, 10f), end = Offset(disasterX, 78f), strokeWidth = 3f)

                // Baseline
                drawLine(color = ExecMuted, start = Offset(12f, 64f), end = Offset(size.width - 12f, 64f), strokeWidth = 2f)
            }
            Spacer(Modifier.height(6.dp))
            Text("Cyan=RPO (${audit.rpoHours}h) | Gold=RTO (${audit.rtoHours}h) | Green/Red=WRT (${audit.wrtHours}h) | Red Line=MTD (${audit.mtdHours}h)", color = ExecMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
            Spacer(Modifier.height(4.dp))
            Text(audit.auditMessage, color = if (audit.compliant) ExecEmerald else ExecCrimson, fontWeight = FontWeight.Bold, fontSize = 12.sp)
            Text("Recommended Alternate Site: ${audit.recommendedSite}", color = ExecSoftGold, fontSize = 12.sp)
        }
    }
}
