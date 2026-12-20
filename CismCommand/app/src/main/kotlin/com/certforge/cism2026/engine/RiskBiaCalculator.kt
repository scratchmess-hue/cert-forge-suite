package com.certforge.cism2026.engine

import kotlin.math.roundToLong

data class QuantitativeRiskResult(
    val sle: Double,
    val aleBefore: Double,
    val aleAfter: Double,
    val safeguardRoi: Double,
    val justified: Boolean,
    val executiveVerdict: String,
)

data class BiaTimelineAudit(
    val rpoHours: Double,
    val rtoHours: Double,
    val wrtHours: Double,
    val mtdHours: Double,
    val totalRecoveryHours: Double,
    val compliant: Boolean,
    val recommendedSite: String,
    val auditMessage: String,
)

data class MetricDrillItem(
    val statement: String,
    val correctType: String, // KRI | KPI | KGI
    val rationale: String,
)

/**
 * ISACA CISM Risk Math (SLE/ALE/ARO/ROI), BIA Timeline (RTO+WRT <= MTD), & KRI/KPI/KGI Engine.
 */
object RiskBiaCalculator {
    fun computeRiskRoi(
        assetValue: Double,
        exposureFactorBefore: Double,
        aroBefore: Double,
        exposureFactorAfter: Double,
        aroAfter: Double,
        annualControlCost: Double,
    ): QuantitativeRiskResult {
        val ef1 = exposureFactorBefore.coerceIn(0.0, 1.0)
        val ef2 = exposureFactorAfter.coerceIn(0.0, 1.0)
        val sle = assetValue * ef1
        val aleBefore = sle * aroBefore.coerceAtLeast(0.0)
        val aleAfter = (assetValue * ef2) * aroAfter.coerceAtLeast(0.0)
        val roi = aleBefore - aleAfter - annualControlCost
        val ok = roi > 0.0
        val verdict = if (ok) {
            "COST-EFFECTIVE SAFEGUARD: Net annual risk reduction saves $${roi.roundToLong()}/yr."
        } else {
            "REJECT / RE-SCOPE: Annual Control Cost ($${annualControlCost.roundToLong()}) exceeds risk reduction value (Net $${roi.roundToLong()}/yr)."
        }
        return QuantitativeRiskResult(sle, aleBefore, aleAfter, roi, ok, verdict)
    }

    fun auditBiaTimeline(rpoHours: Double, rtoHours: Double, wrtHours: Double, mtdHours: Double): BiaTimelineAudit {
        val rpo = rpoHours.coerceAtLeast(0.0)
        val rto = rtoHours.coerceAtLeast(0.0)
        val wrt = wrtHours.coerceAtLeast(0.0)
        val mtd = mtdHours.coerceAtLeast(0.5)
        val total = rto + wrt
        val compliant = total <= mtd
        val site = when {
            rto <= 1.0 && rpo <= 0.25 -> "Active-Active / Mirrored Site (Near-Zero RPO/RTO)"
            rto <= 8.0 -> "Hot Site (Pre-configured hardware & live/frequent data sync)"
            rto <= 48.0 -> "Warm Site (Hardware ready; backups restored on declaration)"
            else -> "Cold Site (Shell facility + power/HVAC; lowest cost, longest RTO)"
        }
        val msg = if (compliant) {
            "COMPLIANT: RTO (${rto}h) + WRT (${wrt}h) = ${total}h <= MTD (${mtd}h). Margin: ${"%.1f".format(mtd - total)}h."
        } else {
            "VIOLATION: RTO (${rto}h) + WRT (${wrt}h) = ${total}h EXCEEDS MTD (${mtd}h) by ${"%.1f".format(total - mtd)}h! Business viability threatened."
        }
        return BiaTimelineAudit(rpo, rto, wrt, mtd, total, compliant, site, msg)
    }

    val metricDrills: List<MetricDrillItem> = listOf(
        MetricDrillItem("Number of critical internet-facing vulnerabilities unpatched beyond 14-day SLA approaching risk tolerance.", "KRI", "KRI (Key Risk Indicator): Leading/early-warning signal that risk exposure is approaching or breaching enterprise risk appetite."),
        MetricDrillItem("Percentage of security incidents contained within the 2-hour target SLA this quarter.", "KPI", "KPI (Key Performance Indicator): Measures operational efficiency/execution of a security process."),
        MetricDrillItem("Zero regulatory fines or material customer data breaches over the fiscal year.", "KGI", "KGI (Key Goal Indicator): Lagging measure confirming whether an overarching business/governance goal was achieved."),
        MetricDrillItem("Spike in third-party SaaS subprocessor critical CVEs affecting core payment workflows.", "KRI", "KRI: Forward-looking threat/exposure metric indicating heightened nth-party supply-chain risk."),
        MetricDrillItem("95% of employees completed annual phishing awareness training before Q3 deadline.", "KPI", "KPI: Measures how well the awareness program process is performing against operational targets."),
        MetricDrillItem("100% of business units aligned to the 2026 Enterprise Security Architecture baseline by year-end.", "KGI", "KGI: Strategic outcome indicator tracking achievement of the governance mandate."),
        MetricDrillItem("Rising rate of privileged service accounts lacking MFA across hybrid-cloud subscriptions.", "KRI", "KRI: Signals escalating likelihood of credential compromise crossing risk threshold."),
        MetricDrillItem("Mean Time to Detect (MTTD) reduced from 18 hours to 45 minutes.", "KPI", "KPI: Operational process performance measurement of SOC detection capability."),
    )
}
