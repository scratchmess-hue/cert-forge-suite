package com.certforge.ccnpnexus.engine

import kotlin.math.log10
import kotlin.math.max
import kotlin.math.pow

data class SubnetResult(
    val valid: Boolean,
    val cidr: String,
    val network: String,
    val broadcast: String,
    val firstHost: String,
    val lastHost: String,
    val usableHosts: Long,
    val subnetMask: String,
    val wildcardMask: String,
    val error: String = "",
)

data class RoutingMetricResult(
    val ospfCost: Long,
    val eigrpClassicMetric: Long,
    val eigrpFeasibleSuccessor: Boolean,
    val notes: String,
)

data class QosTokenBucketResult(
    val tcMs: Double,
    val bcBits: Long,
    val cirBps: Long,
    val summary: String,
)

data class RfCalcResult(
    val powerMw: Double,
    val eirpDbm: Double,
    val fsplDb: Double,
    val snrDb: Double,
    val wifiVerdict: String,
)

/**
 * Cisco CCNP Deterministic Network, Routing, QoS Token Bucket & Wireless RF Math Suite.
 */
object NetworkMathEngine {

    fun calculateIpv4Subnet(cidrInput: String): SubnetResult {
        val parts = cidrInput.trim().split('/')
        if (parts.size != 2) return invalidSubnet("Use CIDR notation, e.g. 192.168.10.45/26")
        val prefix = parts[1].toIntOrNull() ?: return invalidSubnet("Invalid prefix length.")
        if (prefix !in 0..32) return invalidSubnet("Prefix must be 0..32.")
        val ip = parseIpv4(parts[0]) ?: return invalidSubnet("Invalid IPv4 octets.")

        val mask = if (prefix == 0) 0L else (0xFFFFFFFFL shl (32 - prefix)) and 0xFFFFFFFFL
        val wildcard = mask xor 0xFFFFFFFFL
        val net = ip and mask
        val bcast = net or wildcard
        val usable = when {
            prefix == 32 -> 1L
            prefix == 31 -> 2L
            else -> ((1L shl (32 - prefix)) - 2L).coerceAtLeast(0L)
        }
        val first = if (prefix >= 31) net else net + 1L
        val last = if (prefix >= 31) bcast else bcast - 1L
        return SubnetResult(
            valid = true,
            cidr = "${formatIpv4(net)}/$prefix",
            network = formatIpv4(net),
            broadcast = formatIpv4(bcast),
            firstHost = formatIpv4(first),
            lastHost = formatIpv4(last),
            usableHosts = usable,
            subnetMask = formatIpv4(mask),
            wildcardMask = formatIpv4(wildcard),
        )
    }

    fun summarizeIpv4Prefixes(cidrs: List<String>): String {
        val ips = cidrs.mapNotNull { parseIpv4(it.trim().substringBefore('/')) }
        if (ips.isEmpty()) return "Enter comma-separated IPv4 prefixes (e.g. 10.10.4.0/24, 10.10.5.0/24, 10.10.6.0/24, 10.10.7.0/24)"
        val minIp = ips.min()
        val maxIp = ips.max()
        val diff = minIp xor maxIp
        var commonBits = 32
        var d = diff
        while (d != 0L) {
            commonBits--
            d = d ushr 1
        }
        val mask = if (commonBits == 0) 0L else (0xFFFFFFFFL shl (32 - commonBits)) and 0xFFFFFFFFL
        return "${formatIpv4(minIp and mask)}/$commonBits (Mask ${formatIpv4(mask)}, Wildcard ${formatIpv4(mask xor 0xFFFFFFFFL)})"
    }

    fun computeOspfAndEigrp(
        refBwMbps: Long,
        ifaceBwMbps: Long,
        eigrpMinBwKbps: Long,
        eigrpSumDelayTensUs: Long,
        reportedAd: Long,
        successorFd: Long,
    ): RoutingMetricResult {
        val ospf = max(1L, refBwMbps / max(1L, ifaceBwMbps))
        val eigrpClassic = ((10_000_000L / max(1L, eigrpMinBwKbps)) + eigrpSumDelayTensUs) * 256L
        // Classic Cisco Exam Trap: Feasibility Condition is STRICTLY AD < FD (NOT <=)!
        val isFs = reportedAd < successorFd
        val notes = "OSPF Cost=max(1, RefBW/BW)=$ospf | EIGRP Classic=256*(10^7/minBW + sumDLY)=$eigrpClassic | FC: AD($reportedAd) < FD($successorFd) => ${if (isFs) "FEASIBLE SUCCESSOR" else "NOT FEASIBLE (must be strictly < FD)"}"
        return RoutingMetricResult(ospf, eigrpClassic, isFs, notes)
    }

    fun computeTokenBucket(cirBps: Long, bcBits: Long): QosTokenBucketResult {
        val safeCir = max(1L, cirBps)
        val tcMs = (bcBits.toDouble() / safeCir.toDouble()) * 1000.0
        val summary = "Tc = Bc / CIR = $bcBits / $safeCir = ${"%.2f".format(tcMs)} ms (RFC 2697/2698 Traffic Shaping Interval)"
        return QosTokenBucketResult(tcMs, bcBits, safeCir, summary)
    }

    fun computeRf(
        txPowerDbm: Double,
        cableLossDb: Double,
        antennaGainDbi: Double,
        distanceKm: Double,
        freqMhz: Double,
        rssiDbm: Double,
        noiseFloorDbm: Double,
    ): RfCalcResult {
        val mw = 10.0.pow(txPowerDbm / 10.0)
        val eirp = txPowerDbm - cableLossDb + antennaGainDbi
        val fspl = 32.44 + 20.0 * log10(max(0.001, distanceKm)) + 20.0 * log10(max(1.0, freqMhz))
        val snr = rssiDbm - noiseFloorDbm
        val verdict = when {
            snr >= 35.0 -> "EXCELLENT (Wi-Fi 6E/7 1024/4096-QAM capable)"
            snr >= 25.0 -> "GOOD Enterprise Voice/Video Design (>=25 dB SNR)"
            snr >= 15.0 -> "MARGINAL Data Only — risk of high retries / lower MCS"
            else -> "POOR (<15 dB SNR) — co-channel interference or coverage hole"
        }
        return RfCalcResult(mw, eirp, fspl, snr, verdict)
    }

    private fun parseIpv4(ip: String): Long? {
        val octs = ip.trim().split('.')
        if (octs.size != 4) return null
        var res = 0L
        for (o in octs) {
            val v = o.toIntOrNull() ?: return null
            if (v !in 0..255) return null
            res = (res shl 8) or v.toLong()
        }
        return res
    }

    private fun formatIpv4(v: Long): String =
        "${(v ushr 24) and 255}.${(v ushr 16) and 255}.${(v ushr 8) and 255}.${v and 255}"

    private fun invalidSubnet(err: String) = SubnetResult(false, "", "", "", "", "", 0, "", "", err)
}
