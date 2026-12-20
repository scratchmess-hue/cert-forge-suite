package com.certforge.hcip5gcore.engine

data class FiveQiProfile(
    val fiveQi: Int,
    val resourceType: String,
    val defaultPriority: Int,
    val packetDelayBudgetMs: Int,
    val packetErrorRate: String,
    val maxDataBurstBytes: String,
    val exampleService: String,
)

data class SnssaiDecoded(
    val sst: Int,
    val sstName: String,
    val sdHex: String,
    val sdDecimal: Long,
    val canonicalString: String,
    val valid: Boolean,
    val notes: String,
)

data class SupiSuciDecoded(
    val type: String,
    val mcc: String,
    val mnc: String,
    val routingIndicator: String,
    val protectionScheme: String,
    val homeNetworkKeyId: String,
    val schemeOutput: String,
    val valid: Boolean,
)

data class GuamiTaiDecoded(
    val plmn: String,
    val amfRegionId: String,
    val amfSetId: String,
    val amfPointer: String,
    val tacHex: String,
    val tacDec: Long,
    val summary: String,
)

/**
 * 3GPP TS 23.501 / TS 23.003 Deterministic 5GC Math & Identifier Calculators.
 */
object TelecomCalculators {
    val fiveQiTable: List<FiveQiProfile> = listOf(
        FiveQiProfile(1, "GBR", 20, 100, "10^-2", "N/A", "Conversational Voice (VoNR / Vo5G)"),
        FiveQiProfile(2, "GBR", 40, 150, "10^-3", "N/A", "Conversational Video (Live Streaming)"),
        FiveQiProfile(3, "GBR", 30, 50, "10^-3", "N/A", "Real Time Gaming, V2X Messages"),
        FiveQiProfile(4, "GBR", 50, 300, "10^-6", "N/A", "Non-Conversational Video (Buffered)"),
        FiveQiProfile(5, "Non-GBR", 10, 100, "10^-6", "N/A", "IMS Signalling (SIP / VoNR Control)"),
        FiveQiProfile(6, "Non-GBR", 60, 300, "10^-6", "N/A", "Video (Buffered), TCP-based (WWW, email)"),
        FiveQiProfile(7, "Non-GBR", 70, 100, "10^-3", "N/A", "Voice, Video (Live), Interactive Gaming"),
        FiveQiProfile(8, "Non-GBR", 80, 300, "10^-6", "N/A", "Premium eMBB Video / TCP Default"),
        FiveQiProfile(9, "Non-GBR", 90, 300, "10^-6", "N/A", "Default Internet eMBB Best-Effort"),
        FiveQiProfile(65, "GBR", 7, 75, "10^-2", "N/A", "Mission Critical PTT Voice"),
        FiveQiProfile(69, "Non-GBR", 5, 60, "10^-6", "N/A", "Mission Critical Delay-Sensitive Signalling"),
        FiveQiProfile(79, "Non-GBR", 65, 50, "10^-2", "N/A", "V2X Messages"),
        FiveQiProfile(80, "Non-GBR", 68, 10, "10^-6", "N/A", "Low Latency eMBB / AR"),
        FiveQiProfile(82, "Delay-Critical GBR", 19, 10, "10^-4", "255 B", "Discrete Automation (URLLC)"),
        FiveQiProfile(83, "Delay-Critical GBR", 22, 10, "10^-4", "1354 B", "Discrete Automation (Large Packets)"),
        FiveQiProfile(84, "Delay-Critical GBR", 24, 30, "10^-5", "1354 B", "Intelligent Transport Systems"),
        FiveQiProfile(85, "Delay-Critical GBR", 21, 5, "10^-5", "255 B", "Electricity Distribution High-Voltage"),
    )

    fun lookup5Qi(fiveQi: Int): FiveQiProfile? = fiveQiTable.firstOrNull { it.fiveQi == fiveQi }

    fun effectiveRanPdbMs(fiveQi: Int, coreNetworkDelayMs: Int = 20): Int {
        val p = lookup5Qi(fiveQi) ?: return 0
        return (p.packetDelayBudgetMs - coreNetworkDelayMs).coerceAtLeast(1)
    }

    fun decodeSnssai(sstInput: String, sdInput: String): SnssaiDecoded {
        val sst = sstInput.trim().toIntOrNull()
        if (sst == null || sst !in 0..255) {
            return SnssaiDecoded(-1, "Invalid SST", "", 0, "", false, "SST must be an 8-bit integer (0–255) per 3GPP TS 23.501 §5.15.2.2.")
        }
        val sstName = when (sst) {
            1 -> "eMBB (Enhanced Mobile Broadband)"
            2 -> "URLLC (Ultra-Reliable Low-Latency)"
            3 -> "MIoT (Massive IoT)"
            4 -> "V2X (Vehicle-to-Everything)"
            5 -> "HMTC (High-Performance Machine-Type)"
            6 -> "HDLLC (High Data Rate Low Latency)"
            in 128..255 -> "Operator-Specific Slice Type"
            else -> "Standardized Reserved SST"
        }
        val cleanSd = sdInput.trim().removePrefix("0x").removePrefix("0X").uppercase()
        if (cleanSd.isEmpty()) {
            return SnssaiDecoded(sst, sstName, "NONE", 0L, "SST=$sst (No SD)", true, "Valid 8-bit SST-only S-NSSAI.")
        }
        if (cleanSd.length > 6 || !cleanSd.matches(Regex("[0-9A-F]{1,6}"))) {
            return SnssaiDecoded(sst, sstName, cleanSd, 0L, "", false, "SD must be up to 6 hex chars (24-bit Slice Differentiator, 000000–FFFFFF).")
        }
        val padded = cleanSd.padStart(6, '0')
        val dec = padded.toLong(16)
        return SnssaiDecoded(
            sst = sst,
            sstName = sstName,
            sdHex = "0x$padded",
            sdDecimal = dec,
            canonicalString = "$sst-$padded",
            valid = true,
            notes = "3GPP TS 23.501: 8-bit SST ($sst) + 24-bit SD (0x$padded) = 32-bit S-NSSAI.",
        )
    }

    fun decodeSupiOrSuci(raw: String): SupiSuciDecoded {
        val s = raw.trim().lowercase()
        if (s.startsWith("imsi-")) {
            val digits = s.removePrefix("imsi-")
            if (digits.length in 14..15 && digits.all { it.isDigit() }) {
                val mcc = digits.substring(0, 3)
                val mnc = digits.substring(3, 5)
                val msin = digits.substring(5)
                return SupiSuciDecoded("SUPI (IMSI)", mcc, mnc, "N/A", "Cleartext (Never sent over 5G air!)", "0", msin, true)
            }
        }
        if (s.startsWith("suci-")) {
            // suci-<supiType>-<mcc>-<mnc>-<routingInd>-<scheme>-<hnKeyId>-<schemeOutput>
            val parts = s.split('-')
            if (parts.size >= 8) {
                val schemeName = when (parts[5]) {
                    "0" -> "Null-Scheme (0) — Unconcealed MSIN"
                    "1" -> "Profile A (1) — Curve25519 ECIES"
                    "2" -> "Profile B (2) — secp256r1 (P-256) ECIES"
                    else -> "Operator Scheme (${parts[5]})"
                }
                return SupiSuciDecoded(
                    type = "SUCI (Type ${parts[1]} = ${if (parts[1] == "0") "IMSI" else "NAI"})",
                    mcc = parts[2],
                    mnc = parts[3],
                    routingIndicator = parts[4],
                    protectionScheme = schemeName,
                    homeNetworkKeyId = parts[6],
                    schemeOutput = parts.drop(7).joinToString("-"),
                    valid = true,
                )
            }
        }
        return SupiSuciDecoded("Unknown", "-", "-", "-", "Invalid format. Try imsi-460001234567890 or suci-0-460-00-0001-1-27-a1b2c3d4", "-", "-", false)
    }

    fun decodeGuamiTai(mcc: String, mnc: String, regionId: String, setId: String, pointer: String, tacHex: String): GuamiTaiDecoded {
        val plmn = "${mcc.trim()}-${mnc.trim()}"
        val cleanTac = tacHex.trim().removePrefix("0x").uppercase().padStart(6, '0')
        val tacDec = cleanTac.toLongOrNull(16) ?: 0L
        return GuamiTaiDecoded(
            plmn = plmn,
            amfRegionId = regionId.trim().ifEmpty { "01" },
            amfSetId = setId.trim().ifEmpty { "001" },
            amfPointer = pointer.trim().ifEmpty { "01" },
            tacHex = "0x$cleanTac",
            tacDec = tacDec,
            summary = "GUAMI = PLMN($plmn) + AMF-Region(${regionId.ifEmpty { "01" }}, 8b) + AMF-Set(${setId.ifEmpty { "001" }}, 10b) + AMF-Pointer(${pointer.ifEmpty { "01" }}, 6b) | TAI = PLMN($plmn) + TAC(0x$cleanTac / $tacDec, 24b)",
        )
    }
}
